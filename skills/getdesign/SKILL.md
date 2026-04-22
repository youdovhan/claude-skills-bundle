---
name: getdesign
description: Fetches a DESIGN.md file from getdesign.md and injects it into the current project context for UI generation. Use when: "getdesign", "дизайн-система", "зроби як Stripe", "стиль як Linear", "додай DESIGN.md", "візьми дизайн від", "fetch design system".
---

# getdesign — Design System Fetcher

Fetch a DESIGN.md from getdesign.md and use it for UI generation.

## SECURITY RULE (CRITICAL)
**NEVER run `npx getdesign@latest ...`** — that executes external npm code on the user's machine.
Instead, fetch content directly via Chrome MCP or WebFetch — safe, auditable, zero code execution.

## Fetch URL Pattern
```
https://getdesign.md/{slug}/design-md
```
Example: `https://getdesign.md/stripe/design-md`

## How to Fetch
1. Open tab → navigate to `https://getdesign.md/{slug}/design-md`
2. Click the "DESIGN.md" button (ref: button labeled "DESIGN.md" in preview section)
3. Execute JS: `document.querySelector('[class*="prose"],[class*="markdown"],[class*="content"],article').innerText`
4. Close tab
5. Use the fetched content as design context for the task

## Available Design Systems (69 total)

### Для landing pages / high-ticket продуктів:
| Slug | Стиль | Коли використовувати |
|------|-------|----------------------|
| `stripe` | Purple gradients, weight-300 elegance | High-ticket, fintech, premium |
| `framer` | Bold black+blue, motion-first | Agency, creative, product launch |
| `linear` | Ultra-minimal, purple accent | SaaS, B2B, productivity tools |
| `notion` | Warm minimalism, serif headings | Knowledge, course, coaching |
| `vercel` | Black+white precision | Dev tools, technical products |
| `claude` | Warm terracotta, editorial | AI products, coaching |
| `cursor` | Sleek dark, gradient accents | AI tools, dev products |
| `superhuman` | Premium dark, keyboard-first | High-end software |
| `raycast` | Dark chrome, vibrant gradients | Productivity, launcher |

### Automotive / Premium brands:
| Slug | Стиль |
|------|-------|
| `lamborghini` | True black, gold accent, dramatic uppercase |
| `ferrari` | Chiaroscuro, Ferrari Red |
| `bugatti` | Cinema-black, monochrome austerity |
| `bmw` | Dark premium, German engineering |
| `tesla` | Radical subtraction, full-viewport photography |

### Consumer / Media:
| Slug | Стиль |
|------|-------|
| `apple` | Premium white space, SF Pro |
| `spotify` | Green on dark, bold type |
| `nike` | Monochrome, massive uppercase |
| `airbnb` | Warm coral, photography-driven |

### Fintech:
| Slug | Стиль |
|------|-------|
| `revolut` | Sleek dark, gradient cards |
| `coinbase` | Clean blue, institutional |
| `wise` | Bright green, friendly |

### All slugs (full list):
`airbnb` `airtable` `apple` `binance` `bmw` `bugatti` `cal` `claude` `clay` `clickhouse` `cohere` `coinbase` `composio` `cursor` `elevenlabs` `expo` `ferrari` `figma` `framer` `hashicorp` `ibm` `intercom` `kraken` `lamborghini` `linear` `lovable` `mastercard` `meta` `minimax` `mintlify` `miro` `mistral` `mongodb` `nike` `notion` `nvidia` `ollama` `opencode` `pinterest` `posthog` `raycast` `renault` `replicate` `resend` `revolut` `runway` `sanity` `sentry` `shopify` `spacex` `spotify` `stripe` `supabase` `superhuman` `tesla` `together` `uber` `vercel` `vodafone` `voltagent` `warp` `webflow` `wise` `wired` `xai` `zapier` `playstation` `starbucks` `theverge`

## Usage in landing-page-builder workflow

When user says "зроби лендинг як Stripe" або "додай дизайн Linear":
1. Fetch the DESIGN.md content (steps above)
2. Prepend to the landing page prompt:
```
Use this design system:
[DESIGN.MD CONTENT]

Now build the landing page for: [USER BRIEF]
```

## Quick pick guide
- Coaching / психологи → `notion` або `claude`
- High-ticket B2B → `stripe` або `linear`
- AI продукти → `cursor` або `claude`
- Creative agency → `framer` або `clay`
- Масовий продукт → `spotify` або `airbnb`
- 369 Telegram Mini App → `linear` або `superhuman`
