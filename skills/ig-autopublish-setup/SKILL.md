---
name: ig-autopublish-setup
description: Повне налаштування Instagram автопостингу з нуля через Notion + Vercel + Meta API. Використовуй коли потрібно вперше налаштувати систему автопублікацій для Instagram.
user_invocable: true
---

# Instagram Автопостинг — Налаштування з нуля

> Цей скіл проведе тебе від нуля до повністю робочого автопостингу в Instagram.
> Кінцевий результат: додаєш пост у Notion → він автоматично публікується в Instagram у потрібний час.

---

## ЯК ЦЕ ПРАЦЮЄ (загальна схема)

```
Ти додаєш пост у Notion (Draft → Approved + дата)
         ↓
Scheduled trigger кожні 5 хв → Vercel API
         ↓
Vercel читає Notion → знаходить Approved пости з минулою датою
         ↓
Vercel викликає Instagram Graph API → публікує
         ↓
Vercel оновлює статус в Notion → Published
```

**Що тобі знадобиться:**
- Instagram акаунт (Business або Creator)
- Facebook сторінка (пов'язана з IG)
- Vercel акаунт (безкоштовний)
- Notion акаунт (безкоштовний)
- Claude з MCP Notion та Vercel підключеними

---

## ЧАСТИНА 1: META DEVELOPER APP (отримати Instagram API токен)

### 1.1 Підготовка Instagram

1. Зайди в Instagram Settings → Account type → переключи на **Professional (Business або Creator)**
2. Підключи Instagram акаунт до **Facebook Page** (якщо ще не):
   - Facebook → Settings → Linked accounts → Instagram
   - Або з Instagram: Settings → Account → Linked accounts → Facebook

### 1.2 Створити Meta App

1. Зайди на `developers.facebook.com`
2. **My Apps → Create App**
3. Тип: вибери **"Бизнес" (Business)** ← ВАЖЛИВО: не "Consumer", не "Gaming"
4. Назва: `MyApp Publisher` (будь-яка)
5. Business account: обери свій або створи новий

### 1.3 Додати Instagram Graph API

1. В дашборді App → **Add Product → Instagram**
2. Вибери **Instagram Graph API** (не Basic Display!)
3. Settings → Basic:
   - App Domains: `localhost`
   - Privacy Policy URL: будь-який валідний URL (можна `https://example.com/privacy`)
   - Terms of Service URL: будь-який валідний URL
4. **Save Changes**

### 1.4 Отримати токен

1. **Tools → Graph API Explorer** (в лівому меню)
2. Meta App: вибери свій додаток
3. User or Page → **Generate Access Token**
4. Permissions потрібні:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_read_engagement`
5. Generate → авторизуй через Facebook

Ти отримаєш **short-lived token** (~1 год). Конвертуємо в довгий.

### 1.5 Конвертувати в Long-Lived Token (60 днів)

Відкрий в браузері (підстав свої значення):
```
https://graph.facebook.com/v18.0/oauth/access_token?
  grant_type=fb_exchange_token&
  client_id=ВАШ_APP_ID&
  client_secret=ВАШ_APP_SECRET&
  fb_exchange_token=КОРОТКИЙ_ТОКЕН
```

- `APP_ID` і `APP_SECRET` → в дашборді App → Settings → Basic
- Отриманий токен зберігається ~60 днів

### 1.6 Знайти Instagram User ID

```
https://graph.instagram.com/me?fields=id,username&access_token=ТВІЙ_ТОКЕН
```

Збережи `id` — це твій **Instagram User ID**.

> ⚠️ **НАГАДУВАННЯ:** Токен потрібно оновлювати раз на ~60 днів. Постав нагадування в календарі!

---

## ЧАСТИНА 2: NOTION БАЗА ДАНИХ

### 2.1 Варіант A: Через Claude MCP (рекомендовано)

Попроси Claude:
> "Створи Notion базу даних 'Instagram Posts' з такими полями: Назва (Title), Caption (Rich Text), Image URL (URL), Images (Rich Text), Акаунт (Select з варіантами), Тип (Select: Post/Carousel/Stories/Reels), Статус (Select: Draft/Approved/Publishing/Published/Failed), Публікувати о (Date, datetime), Post ID (Rich Text), Помилка (Rich Text)"

**Обов'язково через Node.js або MCP — НЕ через bash heredoc з кирилицею** (проблема кодування на Windows).

### 2.2 Варіант B: Вручну в Notion

1. Notion → New Page → `/database` → Full page database
2. Назви: **Instagram Posts**
3. Додай поля (Properties):

| Назва поля | Тип |
|-----------|-----|
| `Назва` | Title (стандартне) |
| `Caption` | Text |
| `Image URL` | URL |
| `Images` | Text |
| `Акаунт` | Select |
| `Тип` | Select |
| `Статус` | Select |
| `Публікувати о` | Date |
| `Post ID` | Text |
| `Помилка` | Text |

4. В полі **Статус** додай варіанти: `Draft`, `Approved`, `Publishing`, `Published`, `Failed`
5. В полі **Тип** додай: `Post`, `Carousel`, `Stories`, `Reels`
6. В полі **Акаунт** додай твій Instagram handle (наприклад `my_account`)

### 2.3 Отримати Database ID

З URL бази: `https://notion.so/username/`**`DATABASE_ID`**`?v=...`

Або через Notion MCP:
```
notion-search: query = "Instagram Posts"
```
Знайди `id` бази — це і є Database ID.

### 2.4 Підключити Notion MCP до Claude

Якщо ще не підключено:
1. Claude Code Settings → MCP Servers
2. Додай Notion MCP з токеном
3. Або через `claude mcp add`

---

## ЧАСТИНА 3: VERCEL ПРОЕКТ

### 3.1 Підготовка файлів

Створи папку проекту і збережи ці файли:

**`package.json`:**
```json
{
  "name": "ig-publisher",
  "version": "1.0.0",
  "private": true
}
```

**`vercel.json`:**
```json
{
  "crons": []
}
```
> ⚠️ Vercel Hobby plan дозволяє cron тільки 1 раз на день — тому НЕ додаємо cron тут. Тригеримо через зовнішній сервіс (Claude Scheduled Tasks — частина 4).

**`api/instagram-publisher.js`:**

```javascript
const NOTION_TOKEN = process.env.NOTION_TOKEN;
const NOTION_DB_ID = process.env.NOTION_DB_ID;
const CRON_SECRET  = process.env.CRON_SECRET;

// Заповни назви акаунтів і відповідні env vars
const ACCOUNTS = {
  // Ключ = значення поля "Акаунт" в Notion
  my_account: {
    token:  process.env.IG_TOKEN,
    userId: process.env.IG_USER_ID,
  },
};

async function notionRequest(path, method = 'GET', body = null) {
  const res = await fetch(`https://api.notion.com/v1${path}`, {
    method,
    headers: {
      Authorization: `Bearer ${NOTION_TOKEN}`,
      'Notion-Version': '2022-06-28',
      'Content-Type': 'application/json',
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  return res.json();
}

async function getApprovedPosts() {
  const now = new Date().toISOString();
  const data = await notionRequest(`/databases/${NOTION_DB_ID}/query`, 'POST', {
    filter: {
      and: [
        { property: 'Статус',        select: { equals: 'Approved'    } },
        { property: 'Публікувати о', date:   { on_or_before: now     } },
      ],
    },
  });
  return data.results || [];
}

async function updatePage(pageId, status, postId = null, error = null) {
  const properties = { 'Статус': { select: { name: status } } };
  if (postId) properties['Post ID'] = { rich_text: [{ text: { content: String(postId) } }] };
  if (error)  properties['Помилка'] = { rich_text: [{ text: { content: String(error).substring(0, 2000) } }] };
  await notionRequest(`/pages/${pageId}`, 'PATCH', { properties });
}

async function igPost(path, params) {
  const res = await fetch(`https://graph.instagram.com${path}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams(params),
  });
  return res.json();
}

async function publishSingle(account, imageUrl, caption, contentType) {
  const { token, userId } = account;
  const params = { access_token: token, caption: caption || '' };

  if (contentType === 'Reels') {
    params.media_type = 'REELS';
    params.video_url  = imageUrl;
  } else if (contentType === 'Stories') {
    params.media_type = 'STORIES';
    params.image_url  = imageUrl;
  } else {
    params.image_url = imageUrl;
  }

  const container = await igPost(`/${userId}/media`, params);
  if (container.error) throw new Error(`Container: ${container.error.message}`);

  // КРИТИЧНО: 4 секунди паузи — Instagram обробляє контейнер
  await new Promise(r => setTimeout(r, 4000));

  const published = await igPost(`/${userId}/media_publish`, {
    creation_id:  container.id,
    access_token: token,
  });
  if (published.error) throw new Error(`Publish: ${published.error.message}`);
  return published.id;
}

async function publishCarousel(account, imageUrls, caption) {
  const { token, userId } = account;

  if (imageUrls.length < 2) throw new Error('Carousel: мінімум 2 зображення');
  if (imageUrls.length > 10) throw new Error('Carousel: максимум 10 зображень');

  const childIds = [];
  for (const url of imageUrls) {
    const child = await igPost(`/${userId}/media`, {
      access_token:     token,
      image_url:        url.trim(),
      is_carousel_item: 'true',
    });
    if (child.error) throw new Error(`Child (${url.trim()}): ${child.error.message}`);
    childIds.push(child.id);
  }

  const carousel = await igPost(`/${userId}/media`, {
    access_token: token,
    media_type:   'CAROUSEL',
    caption:      caption || '',
    children:     childIds.join(','),
  });
  if (carousel.error) throw new Error(`Carousel: ${carousel.error.message}`);

  // КРИТИЧНО: пауза перед publish
  await new Promise(r => setTimeout(r, 4000));

  const published = await igPost(`/${userId}/media_publish`, {
    creation_id:  carousel.id,
    access_token: token,
  });
  if (published.error) throw new Error(`Publish: ${published.error.message}`);
  return published.id;
}

module.exports = async function handler(req, res) {
  const isCron = req.headers['x-vercel-cron'] === '1';
  const authOk = !CRON_SECRET || req.headers['authorization'] === `Bearer ${CRON_SECRET}`;

  if (!isCron && !authOk) return res.status(401).json({ error: 'Unauthorized' });
  if (!NOTION_TOKEN)       return res.status(500).json({ error: 'NOTION_TOKEN not set' });

  try {
    const posts = await getApprovedPosts();
    if (!posts.length) return res.status(200).json({ message: 'Nothing to publish', count: 0 });

    const results = [];

    for (const post of posts) {
      const props       = post.properties;
      const title       = props['Назва']?.title?.[0]?.plain_text || 'Untitled';
      const accountName = props['Акаунт']?.select?.name;
      const imageUrl    = props['Image URL']?.url;
      const imagesText  = props['Images']?.rich_text?.[0]?.plain_text || '';
      const caption     = props['Caption']?.rich_text?.[0]?.plain_text || '';
      const contentType = props['Тип']?.select?.name || 'Post';

      const effectiveUrl = (contentType === 'Carousel' && imagesText) ? imagesText : imageUrl;

      if (!accountName || !effectiveUrl) {
        const msg = `Missing: ${!accountName ? 'Account ' : ''}${!effectiveUrl ? 'Image URL' : ''}`.trim();
        await updatePage(post.id, 'Failed', null, msg);
        results.push({ title, status: 'failed', error: msg });
        continue;
      }

      const account = ACCOUNTS[accountName];
      if (!account?.token) {
        const msg = `Token not configured: ${accountName}`;
        await updatePage(post.id, 'Failed', null, msg);
        results.push({ title, status: 'failed', error: msg });
        continue;
      }

      await updatePage(post.id, 'Publishing');

      try {
        let postId;
        if (contentType === 'Carousel') {
          const urls = effectiveUrl.split(/[,\n]/).map(u => u.trim()).filter(Boolean);
          postId = await publishCarousel(account, urls, caption);
        } else {
          postId = await publishSingle(account, effectiveUrl, caption, contentType);
        }
        await updatePage(post.id, 'Published', postId);
        results.push({ title, status: 'published', postId });
      } catch (err) {
        await updatePage(post.id, 'Failed', null, err.message);
        results.push({ title, status: 'failed', error: err.message });
      }
    }

    return res.status(200).json({ processed: posts.length, results });
  } catch (err) {
    return res.status(500).json({ error: err.message });
  }
};
```

### 3.2 Деплой на Vercel

```bash
# Встанови Vercel CLI якщо ще нема:
npm i -g vercel

# В папці проекту:
vercel login
vercel --prod
```

Або через Vercel MCP якщо підключено до Claude.

Запам'ятай URL: `https://your-project.vercel.app`

### 3.3 Додати Environment Variables у Vercel

Йди на `vercel.com` → твій проект → Settings → Environment Variables.

Додай:

| Key | Value |
|-----|-------|
| `NOTION_TOKEN` | `secret_xxxxx` (Notion integration token) |
| `NOTION_DB_ID` | `xxxxxxxxxxxxxxxx` (ID бази з кроку 2.3) |
| `CRON_SECRET` | будь-який пароль, наприклад `my_secret_123` |
| `IG_TOKEN` | твій long-lived Instagram токен |
| `IG_USER_ID` | твій Instagram User ID |

> Якщо є кілька акаунтів — додай `IG_TOKEN_2`, `IG_USER_ID_2` і відповідно в коді в `ACCOUNTS`.

Після додавання змінних — **редеплой**: `vercel --prod`

---

## ЧАСТИНА 4: SCHEDULED TRIGGER (кожні 5 хвилин)

Оскільки Vercel Hobby не підтримує cron частіше 1 разу на день, використовуємо **Claude Scheduled Tasks**.

### Налаштування через Claude:

Скажи Claude:
> "Створи scheduled task що кожні 5 хвилин надсилає GET запит на `https://your-project.vercel.app/api/instagram-publisher` з заголовком `Authorization: Bearer my_secret_123`"

Або через `/schedule` скіл в Claude Code.

### Альтернатива (безкоштовно): cron-job.org

1. Зайди на `cron-job.org`
2. Create Cronjob:
   - URL: `https://your-project.vercel.app/api/instagram-publisher`
   - Headers: `Authorization: Bearer my_secret_123`
   - Schedule: `*/5 * * * *` (кожні 5 хвилин)

---

## ЧАСТИНА 5: ПЕРШИЙ ТЕСТ

### 5.1 Тест вручну

Після деплою перевір що API працює:

```bash
curl -s "https://your-project.vercel.app/api/instagram-publisher" \
  -H "Authorization: Bearer my_secret_123"
```

Відповідь: `{"message":"Nothing to publish","count":0}` — це нормально.

### 5.2 Тест з реальним постом

Через Notion MCP або вручну в Notion:

1. Додай новий запис:
   - **Назва:** `Тест`
   - **Caption:** `Тестовий пост #тест`
   - **Image URL:** будь-який публічний URL зображення (JPG/PNG)
   - **Акаунт:** `my_account` (як у коді)
   - **Тип:** `Post`
   - **Статус:** `Approved`
   - **Публікувати о:** дата в минулому (наприклад `2020-01-01`)

2. Запусти тригер вручну через curl вище

3. Перевір Notion — статус має змінитися на `Publishing` → `Published`

4. Перевір Instagram — пост має з'явитися

---

## ЯК ДОДАВАТИ ПОСТИ ЧЕРЕЗ CLAUDE MCP

Після налаштування — попроси Claude (або роби самостійно через Notion MCP):

### Звичайний пост:
```
notion-create-pages:
  parent: { "type": "database_id", "database_id": "ВАШ_DATABASE_ID" }
  pages: [{
    "properties": {
      "Назва": "Назва поста",
      "Caption": "Текст поста для Instagram\n\n#хештег1 #хештег2",
      "Акаунт": "my_account",
      "Тип": "Post",
      "Image URL": "https://example.com/photo.jpg",
      "Статус": "Approved",
      "date:Публікувати о:start": "2026-05-01T10:00:00+03:00",
      "date:Публікувати о:is_datetime": 1
    }
  }]
```

### Карусель (кілька фото):
```
"Тип": "Carousel",
"Images": "https://url1.jpg,https://url2.jpg,https://url3.jpg"
```
> ⚠️ Для каруселі — поле `Images` (через кому), НЕ `Image URL`!

### Опублікувати ЗАРАЗ:
Постав дату в минулому: `"2020-01-01T00:00:00+03:00"`

---

## ВАЖЛИВІ ПРАВИЛА ДЛЯ ЗОБРАЖЕНЬ

1. **URL повинен бути публічним** — відкривається без логіну в браузері
2. **Прямий URL на файл** — закінчується на `.jpg` або `.png`
3. **Мінімум 320px** — Instagram відхилить занадто маленькі
4. **Для каруселі: всі зображення одного розміру** (бажано 1080×1080)
5. **Не використовуй тимчасові посилання** — вони протухнуть

**Де безкоштовно хостити зображення:**
- Vercel: завантажити в папку `/public/img/` і задеплоїти → URL: `https://your-project.vercel.app/img/photo.jpg`
- GitHub: `raw.githubusercontent.com/user/repo/main/img/photo.jpg`
- Cloudinary (безкоштовний tier)

---

## ПОМИЛКИ І ЇХ ВИРІШЕННЯ

| Помилка | Причина | Рішення |
|---------|---------|---------|
| `"Media ID is not available"` | Instagram ще обробляє | Чекай 4+ сек перед publish (вже є в коді) |
| `"Missing: Image URL"` | Не заповнено поле | Post → `Image URL`, Carousel → `Images` |
| `"Token not configured"` | Env var не встановлена | Додай в Vercel Settings → Environment Variables |
| Пост не публікується | Дата або статус | Статус = `Approved`? Дата в минулому? |
| `"The user must be an Instagram Business"` | Акаунт Personal | Переключи на Business/Creator в IG Settings |
| `401 Unauthorized` | Неправильний CRON_SECRET | Перевір Authorization: Bearer ... |
| `"Invalid OAuth access token"` | Токен протух | Отримай новий Long-Lived Token (Частина 1.4–1.5) |

---

## ЧЕКЛИСТ ОНОВЛЕННЯ ТОКЕНА (раз на ~55 днів)

1. Зайди в Graph API Explorer
2. Generate Access Token → конвертуй в Long-Lived
3. Оновлення env var в Vercel: Settings → Environment Variables → `IG_TOKEN` → Edit
4. Vercel → Deployments → Redeploy (щоб підхопив нові env vars)

---

## ПІДСУМОК: ЩО ТИ МАЄШ ПІСЛЯ НАЛАШТУВАННЯ

- ✅ Notion база — черга публікацій
- ✅ Vercel API — автоматично публікує коли прийшов час
- ✅ Scheduled trigger — перевіряє кожні 5 хвилин
- ✅ Статуси в Notion: Draft → Approved → Published/Failed

**Звичайний флоу:**
1. Написав пост → додав в Notion → поставив Approved + дату
2. Забув → о вказаному часі вийшло в Instagram автоматично
