# christhomas.co.uk — FastHTML + MonsterUI Static Site Starter

A minimal Python static site generator built with **FastHTML** and **MonsterUI**, ready for GitHub Pages and Antigravity.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python build.py
python -m http.server -d dist 8000
```

Open `http://localhost:8000` in your browser.

## Deploying to GitHub Pages

1. Push this repository to GitHub.
2. Go to **Settings → Pages → Build and deployment**.
3. Set **Source** to **GitHub Actions**.
4. Every push to `main` will run `python build.py` and publish `dist/`.
