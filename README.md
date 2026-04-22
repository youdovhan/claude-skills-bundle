# Claude Code Skills Bundle

Готовий набір з **33 скілів** для Claude Code — контент, продажі, воронки, дизайн, автоматизація.
Налаштовуй під себе.

---

## ⚡ Встановити однією командою

### Windows (PowerShell)
```powershell
iwr -useb https://raw.githubusercontent.com/youdovhan/claude-skills-bundle/main/quick-install.ps1 | iex
```

### macOS / Linux
```bash
curl -fsSL https://raw.githubusercontent.com/youdovhan/claude-skills-bundle/main/quick-install.sh | bash
```

Потрібен тільки встановлений `git`. Скрипт склонує репо, скопіює 33 скіла в `~/.claude/skills/`, і видалить тимчасову папку.

Перезапусти Claude Code — скіли підтягнуться автоматично.

---

## Що всередині

```
share-bundle/
├── README.md              ← цей файл
├── install.ps1            ← інсталятор для Windows (PowerShell)
├── install.sh             ← інсталятор для macOS / Linux / Git Bash
├── settings.sample.json   ← приклад settings.json (вставиш свої токени)
└── skills/                ← 33 скіли
```

---

## Швидкий старт

### Windows

1. Розпакуй `share-bundle.zip` у будь-яку зручну папку.
2. Правий клік по `install.ps1` → **Run with PowerShell**.
   Якщо PowerShell блокує — відкрий термінал і зроби:
   ```powershell
   pwsh -ExecutionPolicy Bypass -File install.ps1
   ```
3. Перезапусти Claude Code.
4. Перевір: у новій сесії напиши `/` — мають з'явитись всі 33 скіли.

### macOS / Linux / Git Bash

```bash
cd share-bundle
bash install.sh
```

Скіли копіюються в `~/.claude/skills/`. Існуючі скіли з таким самим ім'ям **не перезаписуються** (щоб не вбити твої правки) — видали вручну якщо треба перевстановити.

---

## Що за скіли (короткий опис)

### 📝 Контент — створення постів / каруселей / рілс
- **short-post-creator** — короткі віральні пости до 1000 знаків
- **long-post-creator** — довгі пости 2000–3000 знаків зі структурою
- **carousel-post-creator** — віральні каруселі для Instagram / LinkedIn
- **carousel-from-video** — карусель з відео-транскрипту
- **article-creator** — структурні статті за жанром
- **reels-creator / viral-reels** — сценарії Reels / TikTok / Shorts
- **viral-threads** — пости для Instagram Threads
- **stories-yasko** — сторис за методом Влада Яско (віральні)
- **stories-timochko** — сторис у стилі Мишi Тимочко (експертні прогріви)

### 💰 Продажі / воронки
- **sales-assistant** — асистент по продажах у переписці
- **direct-funnel** — побудова прямих воронок
- **telegram-funnel-bot** — Telegram-бот автоворонка
- **lead-magnet-writer** — створення лід-магнітів
- **quiz-funnel** — квіз-воронки (діагностика/скор/калькулятор)
- **vsl-high-ticket** — VSL-сценарії для high-ticket продуктів
- **offer-sharpener** — докрутка оферів
- **hunt-ladder** — стратегія запуску за методологією Ханта
- **client-dna-v2** — глибинний аналіз ЦА (методологія ДНК Клієнта)

### 🎨 Дизайн / генерація
- **landing-page-builder** — self-contained HTML лендинги з брифу
- **creative-ads** — рекламні креативи з AI-промптами (Midjourney тощо)
- **creative-director** — AI creative director
- **nbp-skill** — prompt engineering для Nano Banana Pro (Gemini 3 Pro Image)
- **getdesign** — інжекшн DESIGN.md у контекст проекту

### 📦 Контент-операції
- **content-pipeline** — автоматична обробка вихідного матеріалу в контент
- **humanizer-ru** — редактор RU-тексту (прибирає ознаки AI)
- **bot-sequence-writer** — тексти для ботів / бот-ланцюжки
- **manychat-builder** — автоматизації в ManyChat через браузер
- **ig-autopublish-setup** — методологія налаштування Instagram автопостингу з нуля (Notion + Vercel + Meta API). Реальних токенів немає — тільки схема як зробити свою.

### 🤖 Робота з моделями / аналітика
- **notebooklm** — Google NotebookLM з Claude Code
- **call-analysis** — розбір дзвінків і зустрічей
- **commitment-tracker** — трекер домовленостей
- **skill-conductor** — створення / редагування / оцінка скілів (meta-skill)

---

## Що потрібно додатково (необов'язково)

Більшість скілів працюють "з коробки" після встановлення. Декілька потребують зовнішніх сервісів — тримай під рукою якщо захочеш користуватись:

| Скіл | Що потрібно |
|------|-------------|
| `ig-autopublish-setup` | Meta Developer app, Notion integration, Vercel проект |
| `manychat-builder` | акаунт ManyChat + браузерний MCP (Claude-in-Chrome) |
| `notebooklm` | Google-акаунт з NotebookLM |
| `nbp-skill` | Gemini 3 Pro Image (Nano Banana Pro) доступ |
| `telegram-funnel-bot` | бот від `@BotFather` |
| Будь-які скіли з Notion | `@notionhq/notion-mcp-server` + свій Notion integration token |

### MCP-сервери (якщо потрібні)

Приклад `~/.claude/settings.json` лежить у `settings.sample.json`.

Мінімум для початку — просто встанови скіли і працюй. MCP-сервери підключай по мірі потреби.

---

## Що НЕ включено

- Персональні tone-of-voice скіли (свій TOV треба будувати самому — використай `skill-conductor` або `stories-yasko` як каркас).
- Готові Notion/Meta/Vercel токени — підключиш свої.
- Брендові дизайн-системи — бери `landing-page-builder` / `creative-director` і роби під свій бренд.

---

## Оновлення / видалення

**Переставити скіл:**
```bash
rm -rf ~/.claude/skills/<skill-name>
# потім знов install.sh / install.ps1
```

**Видалити все:**
```bash
rm -rf ~/.claude/skills/
```

---

## Питання

Скіли — це просто markdown-файли в `~/.claude/skills/<name>/SKILL.md`. Відкривай, читай, редагуй під себе. Claude Code підхоплює зміни автоматично при старті нової сесії.

Щасти. 🚀
