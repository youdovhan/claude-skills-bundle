import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

BOT_TOKEN = os.environ["BOT_TOKEN"]
NOTION_LINK = os.environ.get("NOTION_LINK", "")
CLUB_LINK = os.environ.get("CLUB_LINK", "")
ADMIN_CHAT_ID = int(os.environ.get("ADMIN_CHAT_ID", "0"))

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "bot.db"

# Задержки между сообщениями (секунды)
# Тестовый режим:
DELAY_NUDGE = 60           # 1 минута (прод: 25 * 60)
DELAY_PITCH_1 = 120        # 2 минуты (прод: 24 * 60 * 60)
DELAY_PITCH_2 = 180        # 3 минуты (прод: 48 * 60 * 60)

# Оплата
STARS_AMOUNT = 1            # тестовая цена в звёздах
CARD_DETAILS = "Тестовые реквизиты"
