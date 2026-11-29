# Project Rules — christhomas.co.uk

## Site Purpose & Positioning
- This is a **personal technical monograph, engineering portfolio, independent research, and writing site**—**NOT** a consulting or agency sales page.
- **Strictly banned consulting/sales framing:** Do not use "Consultant", "Consulting", "Advisory", "Solutions Developer", "Services", "Book a call", "Hire me", "Work with me", "Discuss a technical problem", "Solutions for your business", client logo/verification strips, or formal testimonial grids.
- Keep tone grounded, technical, and curiosity-led (focus on craft, experiments, papers, systems built, and writing).
- Avoid left-to-right arrows (`→`) and em-dashes (`—`) in homepage copy (prefer plain keyboard punctuation).

## Architecture
- Static site generator written in Python using **FastHTML** and **MonsterUI** (`Theme.stone`).
- Output directory is `dist/`, deployed to GitHub Pages via `.github/workflows/deploy.yml`.
- Do NOT introduce Node.js, npm, React, or a live backend database.
- Keep all content in `content/posts/` as Markdown with YAML frontmatter (`title`, `date`, `category`, `featured`, `summary`, optional `slug` and `canonical_url`).

## Client Anonymisation & NDA Rules
- **Never** name NDA-covered commercial clients or intermediary agencies anywhere in the repository, copy, metadata, or generated output (automotive OEMs, global banks, European IT services providers, UK medical diagnostics companies, or marketing/digital agencies).
- Always use these exact anonymised descriptions instead:
  - US automotive OEM: `a Fortune 50 US automotive manufacturer`
  - UK automotive OEM: `a major UK automotive manufacturer`
  - Global bank: `a FTSE 100 global bank`
  - European IT services firm: `a major European IT services provider`
  - UK medical diagnostics client: `a UK medical diagnostics company`
- **Explicitly allowed public entities:**
  - `Imagination Technologies` (Edge AI super-resolution & Global Edge AI university curriculum review)
  - `Springer/Apress` (*PyTorch Recipes*, 2nd edition technical review)
  - `UK Government` (`Department for Education`, `Food Standards Agency`)
  - `University of Birmingham` (BSc Hons Artificial Intelligence & Computer Science, 2000) & `MIAP`
  - `Guide Dogs UK` / `International Working Dog Conference 2025`
  - `SolveIt` / `fast.ai` (Jeremy Howard and Eric Ries mentions, Fashion-MNIST leaderboard)
- **Exclude from all public pages:** personal mobile phone numbers, LinkedIn/Medium follower counts, and internal client dysfunction details or internal reporting lines.

## Timeline Accuracy
- **Never** claim `"since 1999"` in headlines, eyebrows, or commercial tenure copy.
- Academic/origin milestones (1998 Prolog NLP, 1999 first neural network) belong only in a brief Foundations & History note, never as commercial tenure.
- Accurate positioning: AI & Computer Science graduate (2000), over two decades in commercial software engineering (including permanent Technical Director leadership), specialising in production AI, LLMs, and computer vision since 2018.

## Separate Microblog Architecture
- Do **not** migrate or merge `microblog.christhomas.co.uk` into this repository. It remains a separate "learning in public" notebook.
- The curated archive on this site lives at `/articles/` (while preserving legacy `/blog/YYYY/MM/DD/<slug>/` post permalinks for external backlinks).
- Link out cleanly to `https://microblog.christhomas.co.uk/` (`Lab Notes ↗`, `target="_blank" rel="noopener"`).
- Support optional `canonical_url` YAML frontmatter in `build.py` for essays adapted from or cross-published with the microblog.

## Design System ("Technical Editorial" / Anti-Hype)
- **Palette:** Warm paper background (`#FAF9F6`), deep charcoal ink (`#1C1917`), muted stone secondary text (`#57534E`), hairline borders (`#E7E5E4`).
- **Typography:** Newsreader (serif) for headings, Inter (sans) for body, JetBrains Mono for dates, metrics, and code.
- **Strictly banned:** Dark-mode SaaS themes, neon/purple gradients, glow effects, glassmorphism, decorative AI/robot stock art, and generic agency buzzwords.
- **Readability:** Keep article prose constrained to `68ch` max-width.

## MonsterUI Reference
- Before writing complex MonsterUI layouts, consult `https://monsterui.answer.ai/llms-ctx.txt` to avoid hallucinating component props.

## Local Preview & Visual QA
- Build and preview locally with:
  `python build.py && python -m http.server -d dist 8000`
- Visually verify both desktop (`1440px`) and mobile (`390px`) viewports for line length, code block overflow, and spacing.
