# QuillPlay

Free mini-games + useful-tools platform. Built with AI, not about AI.
Static site: no backend, no accounts, no trackers, no external assets.
Scores/streaks live in the visitor's browser; image resizing and word
counting run locally on the visitor's device.

## Pages
- `/` home with daily challenge + streak
- Games: `/reaction-time-test/`, `/aim-trainer/`, `/typing-speed-test/`,
  `/memory-sequence-game/`
- Tools: `/face-stretcher/` (stretch/bloat/pinch/swirl photos locally),
  `/fullscreen-countdown-timer/`, `/image-resizer-no-upload/`,
  `/word-counter/`
- `/about/`, `/privacy/`, sitemap, robots, manifest, OG image

## Build & test
```bash
python3 build.py        # outputs dist/  (SITE_URL env sets canonical domain)
python3 test_site.py    # links, metadata, JSON-LD, JS syntax, sitemap, hooks
```

## Deploy
Vercel, free Hobby plan, project name `quillplay`, linked to the GitHub
repo so every push to `main` deploys production. Vercel runs
`python3 build.py` (stdlib only; Pillow used if present) and serves `dist/`.
If the canonical domain differs from quillplay.vercel.app, set
`SITE_URL=https://<actual-domain>` so canonical URLs, sitemap, and OG tags
match reality.

## Ads (later, gated)
- House-promo slots in the layout are marked `data-future-ad-slot`.
- Real ads only after: (1) a parent/guardian-owned ad account (AdSense
  requires 18+; a parent may sign up and receive payments), (2) site
  approval, (3) privacy policy + consent updated BEFORE ad code goes live,
  (4) `ads.txt` added with the real publisher ID (never a fake one).
- No hidden, shrunk, stacked, or disguised ads. Ever.

## SEO next steps
1. Verify the site in Google Search Console + Bing Webmaster Tools
   (parent account), submit `sitemap.xml`.
2. Share score-challenge links; post short clips of each game.
3. Add one new game/tool page per week; keep titles aimed at real searches.
4. Watch Search Console queries monthly; improve pages people almost click.
