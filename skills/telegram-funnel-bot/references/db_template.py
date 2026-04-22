import aiosqlite
from datetime import datetime
from bot.config import DB_PATH

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                status TEXT DEFAULT 'started',
                started_at TEXT,
                nudged_at TEXT,
                pitched_1_at TEXT,
                pitched_2_at TEXT,
                paid_at TEXT,
                payment_method TEXT
            )
        """)
        await db.commit()


async def upsert_user(telegram_id: int, username: str | None, first_name: str | None):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """INSERT INTO users (telegram_id, username, first_name, status, started_at)
               VALUES (?, ?, ?, 'started', ?)
               ON CONFLICT(telegram_id) DO UPDATE SET status='started', started_at=?""",
            (telegram_id, username, first_name, datetime.now().isoformat(), datetime.now().isoformat()),
        )
        await db.commit()


async def get_user(telegram_id: int) -> dict | None:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("SELECT * FROM users WHERE telegram_id = ?", (telegram_id,)) as cursor:
            row = await cursor.fetchone()
            return dict(row) if row else None


async def update_status(telegram_id: int, status: str):
    ts_col = {
        "nudged": "nudged_at",
        "pitched_1": "pitched_1_at",
        "pitched_2": "pitched_2_at",
    }.get(status)
    async with aiosqlite.connect(DB_PATH) as db:
        if ts_col:
            await db.execute(
                f"UPDATE users SET status = ?, {ts_col} = ? WHERE telegram_id = ?",
                (status, datetime.now().isoformat(), telegram_id),
            )
        else:
            await db.execute(
                "UPDATE users SET status = ? WHERE telegram_id = ?",
                (status, telegram_id),
            )
        await db.commit()


async def get_pending_users() -> list[dict]:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("SELECT * FROM users WHERE status NOT IN ('pitched_2', 'paid')") as cursor:
            return [dict(row) async for row in cursor]


async def mark_paid(telegram_id: int, method: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE users SET status='paid', paid_at=?, payment_method=? WHERE telegram_id=?",
            (datetime.now().isoformat(), method, telegram_id),
        )
        await db.commit()
