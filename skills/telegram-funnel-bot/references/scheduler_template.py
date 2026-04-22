import logging
from datetime import datetime, timedelta

from aiogram import Bot
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from bot.config import DELAY_NUDGE, DELAY_PITCH_1, DELAY_PITCH_2
from bot.db import get_user, update_status
from bot.messages.funnel import MSG_2_NUDGE, MSG_3_PITCH, MSG_4_CTA

log = logging.getLogger(__name__)
scheduler = AsyncIOScheduler()

PAYMENT_KB = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Оплатить звёздами", callback_data="pay_stars")],
    [InlineKeyboardButton(text="Оплатить картой", callback_data="pay_card")],
])


async def _send_and_chain(bot: Bot, telegram_id: int, expected_status: str, new_status: str, text: str, reply_markup=None):
    """Отправить сообщение и запланировать следующее в цепочке."""
    user = await get_user(telegram_id)
    if not user or user["status"] != expected_status:
        return
    try:
        await bot.send_message(telegram_id, text, reply_markup=reply_markup)
        await update_status(telegram_id, new_status)
        log.info("Sent %s to %s", new_status, telegram_id)
        if new_status == "nudged":
            schedule_pitch_1(bot, telegram_id)
        elif new_status == "pitched_1":
            schedule_pitch_2(bot, telegram_id)
    except Exception as e:
        log.error("Failed to send %s to %s: %s", new_status, telegram_id, e)


def schedule_nudge(bot: Bot, telegram_id: int, delay: int = DELAY_NUDGE):
    run_at = datetime.now() + timedelta(seconds=delay)
    scheduler.add_job(
        _send_and_chain, "date", run_date=run_at,
        args=[bot, telegram_id, "started", "nudged", MSG_2_NUDGE],
        id=f"nudge_{telegram_id}", replace_existing=True,
    )


def schedule_pitch_1(bot: Bot, telegram_id: int, delay: int = DELAY_PITCH_1):
    run_at = datetime.now() + timedelta(seconds=delay)
    scheduler.add_job(
        _send_and_chain, "date", run_date=run_at,
        args=[bot, telegram_id, "nudged", "pitched_1", MSG_3_PITCH],
        id=f"pitch1_{telegram_id}", replace_existing=True,
    )


def schedule_pitch_2(bot: Bot, telegram_id: int, delay: int = DELAY_PITCH_2):
    run_at = datetime.now() + timedelta(seconds=delay)
    scheduler.add_job(
        _send_and_chain, "date", run_date=run_at,
        args=[bot, telegram_id, "pitched_1", "pitched_2", MSG_4_CTA, PAYMENT_KB],
        id=f"pitch2_{telegram_id}", replace_existing=True,
    )


async def restore_pending(bot: Bot):
    """При рестарте бота — восстановить все незавершённые задачи из БД."""
    from bot.db import get_pending_users
    users = await get_pending_users()
    now = datetime.now()
    restored = 0
    for u in users:
        tid = u["telegram_id"]
        status = u["status"]
        if status == "started":
            started = datetime.fromisoformat(u["started_at"])
            delay = max(0, DELAY_NUDGE - (now - started).total_seconds())
            schedule_nudge(bot, tid, delay=int(delay))
            restored += 1
        elif status == "nudged":
            nudged = datetime.fromisoformat(u["nudged_at"])
            delay = max(0, DELAY_PITCH_1 - (now - nudged).total_seconds())
            schedule_pitch_1(bot, tid, delay=int(delay))
            restored += 1
        elif status == "pitched_1":
            pitched = datetime.fromisoformat(u["pitched_1_at"])
            delay = max(0, DELAY_PITCH_2 - (now - pitched).total_seconds())
            schedule_pitch_2(bot, tid, delay=int(delay))
            restored += 1
    log.info("Restored %d pending jobs", restored)
