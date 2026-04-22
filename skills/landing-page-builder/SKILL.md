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

---
**Повна версія з прикладами і деталями → `./SKILL-full.md`**
