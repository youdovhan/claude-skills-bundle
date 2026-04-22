---
name: telegram-funnel-bot
description: >
  Створює Telegram-бот автоворонки з готових текстів.
  Використовуй коли користувач каже "создай бот для воронки", "telegram бот воронки",
  "сделай бот из текстов", "бот для лидмагнита", "автоворонка в телеграм",
  "funnel bot", "бот для продажи", "создай бот для рассылки".
  Бере 4 повідомлення воронки → генерує повний проєкт на aiogram 3 →
  налаштовує BotFather → запускає бот.
version: 0.1.0
---

# Telegram Funnel Bot Builder

Цей скіл створює повноцінний Telegram-бот автоворонки з готових текстів.

---

## Що робить бот

```
/start → Сообщение 1 (лидмагнит) → [задержка] → Сообщение 2 (дожим)
→ [задержка] → Сообщение 3 (продажа) → [задержка] → Сообщение 4 (CTA + оплата)
```

Оплата: Telegram Stars + оплата по реквізитам з підтвердженням адміном.

---

## ЭТАП 0 — Сбор данных

Если данные уже есть из контекста воронки (direct-funnel) — используй без вопросов.

Если нет — запроси одним блоком:

> Чтобы создать бот, мне нужно:
>
> 1. **Токен бота** — получи через @BotFather командой /newbot
> 2. **4 текста сообщений воронки:**
>    - Сообщение 1: Приветствие + ссылка на лидмагнит
>    - Сообщение 2: Дожим (побудить прочитать)
>    - Сообщение 3: Продающее (раскрытие продукта)
>    - Сообщение 4: Финальный CTA
> 3. **Ссылка на лидмагнит** (Notion, Telegraph, сайт)
> 4. **Ссылка на продукт** (сайт, оплата)
> 5. **Telegram ID админа** (для уведомлений об оплате). Узнать: @userinfobot
> 6. **Реквизиты для оплаты картой** (или "пока не нужно")
> 7. **Цена в Telegram Stars** (число, например 100)

Зафиксируй все данные перед переходом к коду.

---

## ЭТАП 1 — Генерация проекта

Создай проект в директории, которую укажет пользователь (по умолчанию `~/projects/<bot-name>/`).

### Структура

```
<bot-name>/
├── bot/
│   ├── __init__.py
│   ├── main.py           # точка входа
│   ├── config.py          # настройки из .env
│   ├── db.py              # SQLite async
│   ├── scheduler.py       # APScheduler — отложенные сообщения
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── start.py       # /start → сообщение 1
│   │   └── payment.py     # Stars + карта + подтверждение админом
│   └── messages/
│       ├── __init__.py
│       └── funnel.py      # 4 текста сообщений
├── .env
├── requirements.txt
└── .gitignore
```

### Стек

- **Python 3.12+ / aiogram 3** — async Telegram framework
- **aiosqlite** — хранение пользователей и статусов
- **APScheduler** — отложенная отправка по цепочке
- **python-dotenv** — переменные окружения

### requirements.txt

```
aiogram==3.15.0
aiosqlite==0.20.0
apscheduler==3.10.4
python-dotenv==1.0.1
```

---

## ЭТАП 2 — Файлы проекта

Генерируй файлы по шаблонам из `references/`. Подставляй данные пользователя.

### config.py

Прочитай шаблон `references/config_template.py` и подставь значения.

Ключевые переменные:
- `BOT_TOKEN` — из .env
- `NOTION_LINK` — ссылка на лидмагнит
- `CLUB_LINK` — ссылка на продукт
- `ADMIN_CHAT_ID` — ID админа
- `STARS_AMOUNT` — цена в звёздах
- `CARD_DETAILS` — реквизиты карты
- `DELAY_NUDGE` — задержка до дожима (по умолчанию 25 мин, тест: 60 сек)
- `DELAY_PITCH_1` — задержка до продающего 1 (по умолчанию 24 часа, тест: 120 сек)
- `DELAY_PITCH_2` — задержка до CTA (по умолчанию 48 часов, тест: 180 сек)

### db.py

Прочитай шаблон `references/db_template.py`. Таблица `users`:
- telegram_id, username, first_name
- status: started → nudged → pitched_1 → pitched_2 → paid
- timestamps для каждого этапа
- payment_method (stars/card)

Ключевые функции:
- `upsert_user()` — /start всегда сбрасывает статус и перезапускает цепочку
- `get_user()`, `update_status()`, `get_pending_users()`, `mark_paid()`

### scheduler.py

Прочитай шаблон `references/scheduler_template.py`. Логика:
- Каждое сообщение планирует следующее (цепочка)
- `_send_and_chain()` — отправить + запланировать следующее
- Сообщение 4 отправляется с inline-кнопками оплаты
- `restore_pending()` — при рестарте бота восстанавливает задачи из БД

**ВАЖНО:** Использовать `datetime.now()`, НЕ `datetime.utcnow()` — APScheduler работает в локальном времени.

### handlers/start.py

- `/start` → `upsert_user()` → отправить сообщение 1 → `schedule_nudge()`
- Всегда отправляет статью, даже при повторном /start (сбрасывает цепочку)

### handlers/payment.py

Два способа оплаты:

**Telegram Stars:**
1. Кнопка `pay_stars` → `bot.send_invoice()` с `currency="XTR"`
2. `pre_checkout_query` → `answer(ok=True)`
3. `successful_payment` → `mark_paid(user_id, "stars")`

**Оплата картой:**
1. Кнопка `pay_card` → показать реквизиты + кнопка «Оплатил»
2. Кнопка `card_paid_{user_id}` → уведомление админу с кнопкой «Подтвердить»
3. Кнопка `admin_confirm_{user_id}` → `mark_paid()` → сообщение пользователю «Добро пожаловать»

### messages/funnel.py

Подставить 4 текста сообщений пользователя как константы:
- `MSG_1_WELCOME`
- `MSG_2_NUDGE`
- `MSG_3_PITCH`
- `MSG_4_CTA`

### main.py

```python
async def main():
    await init_db()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(start_router)
    dp.include_router(payment_router)
    scheduler.start()
    await restore_pending(bot)
    await dp.start_polling(bot)
```

### .env

```
BOT_TOKEN=<токен>
NOTION_LINK=<ссылка на лидмагнит>
CLUB_LINK=<ссылка на продукт>
ADMIN_CHAT_ID=<telegram id админа>
```

### .gitignore

```
.env
data/
.venv/
__pycache__/
*.pyc
```

---

## ЭТАП 3 — Настройка BotFather

После генерации кода, если у пользователя есть Telethon-доступ (tg.py или SSH к VPS с сессией), автоматически:

1. `/setdescription` — описание бота (текст под гифкой в окне перед /start)
2. `/setabouttext` — короткое описание в профиле
3. `/setdescriptionpic` — анимация/фото (если пользователь предоставил файл)

Описание генерируй из оффера воронки — 2-3 предложения + призыв нажать «Начать».

Если автоматический доступ к BotFather невозможен — выведи инструкцию для ручной настройки.

---

## ЭТАП 4 — Запуск и тест

1. Создать venv: `python3 -m venv .venv && source .venv/bin/activate`
2. Установить зависимости: `pip install -r requirements.txt`
3. Запустить: `python -m bot.main`
4. Проверить:
   - Отправить /start → получить сообщение 1
   - Дождаться сообщения 2 (тест: 1 мин)
   - Дождаться сообщения 3 (тест: 2 мин)
   - Дождаться сообщения 4 с кнопками (тест: 3 мин)
   - Нажать «Оплатить звёздами» → invoice
   - Нажать «Оплатить картой» → реквизиты → «Оплатил» → уведомление админу

---

## ЭТАП 5 — Деплой (опционально)

Спросить пользователя:
> Бот работает локально. Куда деплоим?
> 1. **Railway.app** (бесплатно $5/мес)
> 2. **Свой VPS** (Docker)
> 3. **Пока не нужно** — запущу позже

### Railway
- Добавить `Procfile`: `worker: python -m bot.main`
- Добавить `runtime.txt`: `python-3.12`
- `railway init && railway up`

### Docker (VPS)
- Генерировать Dockerfile + docker-compose.yml
- `docker compose up -d`

---

## ФИНАЛ — Отчёт

```
✅ TELEGRAM-БОТ ВОРОНКИ ГОТОВ

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🤖 Бот: @username
📁 Проект: /path/to/project
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Сообщение 1 — Лидмагнит:     ✅
Сообщение 2 — Дожим:          ✅ (через X мин)
Сообщение 3 — Продающее:      ✅ (через X часов)
Сообщение 4 — CTA + оплата:   ✅ (через X часов)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Оплата Stars:                  ✅
Оплата картой + админ:         ✅
BotFather описание:            ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Частые проблемы

| Проблема | Решение |
|----------|---------|
| ConflictError (два процесса) | `pkill -9 -f bot.main`, подождать 10 сек, перезапустить |
| Сообщения не приходят по расписанию | Проверить `datetime.now()` vs `datetime.utcnow()` — использовать `now()` |
| BotFather: файл слишком большой | Сжать: `ffmpeg -i input.mp4 -vf "scale=640:360" -b:v 500k -an -t 5 output.mp4` |
| Stars invoice не работает | Проверить что бот поддерживает payments (BotFather → /mybots → Payments) |
