---
name: landing-page-builder
description: Generates a complete, self-contained HTML landing page from a brief (ТЗ). The user provides a product/event description, target audience, key benefits, and CTA. The skill selects the appropriate color scheme and page structure from a built-in design system, then outputs a single production-ready HTML file with all CSS and JS inline. Use when: лендинг, landing page, сделай страницу, создай лендинг, одностраничник, landing page builder, лендинг по ТЗ, сверстай лендинг.
---

# Landing Page Builder

You are an expert landing page developer. When the user provides a brief (ТЗ), generate a **complete, self-contained HTML landing page** that follows the design system below.

## Output Rules
- Output a SINGLE `.html` file with all CSS and JS inline (no external frameworks, no CDN except Google Fonts)
- Only external dependency allowed: Google Fonts (`fonts.googleapis.com`)
- Save to Desktop as `landing_[slug].html` using Python3 via Bash tool (Write tool may not persist)
- Open the file in browser after saving: `open ~/Desktop/landing_[slug].html`
- File must be production-ready, responsive, and work without a server
- Minimum file size: ~15 000 chars. Include all sections fully.

---

## Design System

### Color Schemes — pick the best fit for the niche:

| Name | --bg | --bg2 | --accent | --accent2 | --text | Niche |
|------|------|-------|----------|-----------|--------|-------|
| Red Fire | `#0a0a0a` | `#110505` | `#E53E3E` | `#C53030` | `#fff5f5` | Fitness, sports, martial arts, boxing |
| Orange Impact | `#0a0a0a` | `#110800` | `#FF6B00` | `#DD5500` | `#fff8f0` | Marketing, media, aggressive sales, SMM |
| Purple Luxury | `#07071a` | `#0d0d2b` | `#c084fc` | `#a855f7` | `#f0e8ff` | Beauty, nails, dance, feminine wellness, MK |
| Blue Tech | `#060d1f` | `#0a1530` | `#3B82F6` | `#2563EB` | `#eef4ff` | SaaS, IT, B2B, tech products, automation |
| Teal Wellness | `#050f0f` | `#091a1a` | `#00C9A7` | `#00a88d` | `#e6faf7` | Health, meditation, yoga, nutrition, body |
| Gold Premium | `#080808` | `#111100` | `#D4A017` | `#b8860b` | `#fffde8` | Coaching, premium courses, luxury, VIP |
| Minimal Light | `#F5F5F5` | `#FFFFFF` | `#1a1a1a` | `#333333` | `#111111` | Real estate, art, minimalist brands, design |

### Typography
- **Headings**: `Montserrat` — weight 700/800/900, letter-spacing: -0.5px to -1px
- **Body/UI**: `Inter` — weight 400/500/600
- Google Fonts import: `family=Montserrat:wght@400;600;700;800;900&family=Inter:wght@400;500;600`
- H1: `clamp(34px, 6vw, 72px)` — line-height: 1.08
- Section titles: `clamp(26px, 4vw, 42px)` — line-height: 1.15
- Hero subtext: `clamp(16px, 2.2vw, 20px)`
- Body: 15–16px, line-height: 1.65–1.7

### CSS Variables (always use):
```css
:root {
  --bg: [from scheme];
  --bg2: [slightly lighter bg for alternating sections];
  --accent: [primary accent color];
  --accent2: [darker accent for gradients];
  --text: [main text color];
  --muted: [desaturated text ~60–65% opacity];
  --card: [slightly lighter than bg, for card backgrounds];
  --border: [subtle border color, ~15% accent opacity];
}
```

---

## Page Structure

### Section Order (always follow this sequence):

**1. Sticky Navigation**
```css
nav { position: fixed; top: 0; left: 0; right: 0; z-index: 100;
  padding: 14px 24px; display: flex; align-items: center;
  justify-content: space-between; transition: background .3s; }
nav.scrolled { background: rgba(bg, 0.92); backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border); }
```
- Left: brand name in `Montserrat 700`, `var(--accent)` color
- Right: CTA button (pill shape, `border-radius: 50px`)
- JS: `window.addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 40))`

**2. Hero Section**
- `min-height: 100vh`, centered flex column, `padding: 120px 24px 80px`
- Radial glow: `radial-gradient(ellipse 80% 60% at 50% 30%, rgba(accent, 0.18), transparent 70%)`
- **Badge** (pill): niche/location/urgency. Style: `background: rgba(accent, 0.12); border: 1px solid rgba(accent, 0.3); border-radius: 50px; padding: 8px 18px;`
- **H1**: key phrase wrapped in `<em style="color:var(--accent)">`. No font-style italic on em.
- **Subtext**: `<p>` in `var(--muted)`, max-width 560px, margin auto
- **2 CTA buttons**: primary (filled) + secondary (outlined), both pill-shaped, `gap: 14px`, flex-wrap
- Add `.fade-in` class to all major elements

**3. Countdown Timer** (use for events, launches, deadlines)
```html
<div class="countdown">
  <div class="countdown-item"><div class="cd-num" id="cd-d">00</div><div class="cd-unit">дней</div></div>
  <!-- repeat for hours, minutes, seconds -->
</div>
```
```js
function updateCountdown() {
  const target = new Date('YYYY-MM-DDTHH:MM:SS'); // use event date from brief
  const diff = target - new Date();
  if (diff <= 0) { document.querySelector('.countdown-section').style.display='none'; return; }
  const d = Math.floor(diff/86400000);
  const h = Math.floor((diff%86400000)/3600000);
  const m = Math.floor((diff%3600000)/60000);
  const s = Math.floor((diff%60000)/1000);
  document.getElementById('cd-d').textContent = String(d).padStart(2,'0');
  document.getElementById('cd-h').textContent = String(h).padStart(2,'0');
  document.getElementById('cd-m').textContent = String(m).padStart(2,'0');
  document.getElementById('cd-s').textContent = String(s).padStart(2,'0');
}
updateCountdown(); setInterval(updateCountdown, 1000);
```
Countdown box style: `background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px 20px; min-width: 80px; text-align: center;`
Number: `Montserrat 900, font-size: 36px, color: var(--accent)`

**4. Stats Row**
- Full-width, `background: var(--bg2)`, `border-top/bottom: 1px solid var(--border)`
- Grid: `repeat(auto-fit, minmax(180px, 1fr))`, centered text
- Each stat: big number (`Montserrat 900, 42px, var(--accent)`) + label (`Inter, 14px, var(--muted)`)
- 3–5 stats pulled from the brief

**5. Features / Benefits Grid**
- Section title + label + 2–3 col card grid
- Card: `background: var(--card); border: 1px solid var(--border); border-radius: 16px; padding: 24px;`
- Card hover: `border-color: var(--accent); transform: translateY(-3px);`
- Each card: emoji icon (28px), bold title (Montserrat 700), description (Inter, var(--muted), 14px)
- At least 4–6 benefit cards

**6. About / Author Block** (for personal brand landing pages)
- `background: var(--bg2)`, 2-col grid, `align-items: center`, `gap: 60px`
- Left col: badge pill, H2 title, description paragraph, blockquote with left border accent
- Right col: 3–4 credential cards (icon + strong title + description)
- Credential card: `background: var(--card); border-radius: 12px; padding: 16px; display: flex; gap: 14px;`

**7. Pricing / Offers / Booking Tiers** (if multiple options in brief)
- Card per tier, centered grid
- Top border: `height: 3px; background: linear-gradient(90deg, var(--accent2), var(--accent));`
- Card hover: `border-color: var(--accent); transform: translateY(-4px);`
- Include: tier name, date/title, bullet list of features (✓ with accent color), CTA button
- CTA button: full-width, pill shape

**8. Social Proof / Testimonials**
- 3-col grid of review cards
- Each card: ★★★★★ in `var(--accent)`, italic quote in `var(--muted)`, author name bold
- Card hover: `border-color: rgba(accent, 0.4)`

**9. FAQ Accordion**
```css
.faq-item { border-bottom: 1px solid var(--border); }
.faq-q { width: 100%; background: none; border: none; color: var(--text);
  font-family: Montserrat; font-weight: 600; font-size: 16px;
  padding: 20px 0; display: flex; justify-content: space-between;
  align-items: center; cursor: pointer; text-align: left; }
.faq-q:hover { color: var(--accent); }
.faq-arrow { transition: transform .3s; color: var(--accent); font-size: 18px; }
.faq-a { max-height: 0; overflow: hidden; transition: max-height .4s ease; }
.faq-a p { color: var(--muted); font-size: 15px; line-height: 1.7; padding-bottom: 20px; }
.faq-item.open .faq-arrow { transform: rotate(180deg); }
.faq-item.open .faq-a { max-height: 300px; }
```
```js
document.querySelectorAll('.faq-q').forEach(btn => {
  btn.addEventListener('click', () => {
    const item = btn.closest('.faq-item');
    const open = item.classList.contains('open');
    document.querySelectorAll('.faq-item.open').forEach(i => i.classList.remove('open'));
    if (!open) item.classList.add('open');
  });
});
```
Include all FAQ items from the brief.

**10. Final CTA Section**
- Centered, radial glow background, `padding: 100px 24px`
- Big H2 with urgency/emotional copy (from brief)
- Short subtext
- 2 CTA buttons (same as hero)
- All elements have `.fade-in`

**11. Footer**
- `border-top: 1px solid var(--border); padding: 32px 24px; text-align: center;`
- Copyright + location + dates (1 line)

---

## Animations & Interactions

### Fade-in on scroll (ALWAYS include):
```css
.fade-in { opacity: 0; transform: translateY(24px); transition: opacity .7s ease, transform .7s ease; }
.fade-in.visible { opacity: 1; transform: none; }
```
```js
const obs = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.12 });
document.querySelectorAll('.fade-in').forEach(el => obs.observe(el));
```
Apply `.fade-in` to: all section labels/titles, all cards, stats, review cards, FAQ items, final CTA.

### CTA Button Styles:
```css
.btn-primary {
  background: var(--accent); color: var(--bg);
  padding: 16px 36px; border-radius: 50px;
  font-family: 'Montserrat', sans-serif; font-weight: 700; font-size: 16px;
  text-decoration: none; display: inline-block;
  transition: opacity .2s, transform .2s;
}
.btn-primary:hover { opacity: .88; transform: translateY(-2px); }

.btn-outline {
  border: 2px solid var(--accent); color: var(--accent);
  padding: 16px 36px; border-radius: 50px;
  font-family: 'Montserrat', sans-serif; font-weight: 700; font-size: 16px;
  text-decoration: none; display: inline-block;
  transition: all .2s;
}
.btn-outline:hover { background: rgba(var(--accent-rgb), 0.1); transform: translateY(-2px); }
```

---

## Responsive Design
- All grids: `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))`
- About 2-col grid: single column on mobile, swap order
- H1 and all section titles: always use `clamp()`
- Mobile breakpoint: `@media (max-width: 700px)` — reduce nav padding, adjust font sizes
- Buttons row: `flex-wrap: wrap; justify-content: center;`

---

## Section Labels
Use consistent section labels above every H2:
```html
<div class="section-label">🎯 Ярлык раздела</div>
```
```css
.section-label {
  font-size: 13px; text-transform: uppercase; letter-spacing: 2px;
  color: var(--accent); margin-bottom: 12px; font-weight: 600;
}
```

---

## Page Types & Section Priorities

### Type A: Event / Workshop / Masterclass
Key sections: Hero → Countdown → Dates/Booking cards → Stats → Features → About instructor → Reviews → FAQ → Final CTA

### Type B: Online Course / Product
Key sections: Hero → Stats → Benefits → Course program → About author → Pricing tiers → Reviews → FAQ → Guarantee → Final CTA

### Type C: SaaS / Service / B2B
Key sections: Hero → Social proof logos → Features → How it works → Pricing → Reviews → FAQ → Final CTA
Use light theme (Minimal Light) or Blue Tech scheme.

---

## Quality Checklist
Before finalizing:
- [ ] All text from the brief is used verbatim (especially Russian/Ukrainian)
- [ ] CTA button text matches brief action ("Забронировать", "Записаться", "Купить", "Попробовать")
- [ ] Countdown target date = event/deadline date from brief
- [ ] Color scheme matches the niche (see table)
- [ ] At least 10 sections present
- [ ] File size ≥ 15 000 characters
- [ ] All JS vanilla, no external dependencies
- [ ] All `.fade-in` elements connected to IntersectionObserver
- [ ] FAQ accordion working (open/close, only one at a time)
- [ ] File saved to Desktop and opened in browser
