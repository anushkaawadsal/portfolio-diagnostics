# Product Portfolio Intelligence

## Final Answer
**Combined value (zombie drag + hidden gem uplift): ₹64,64,961.17 (₹6,464,961.17)**

- Total monthly zombie drag: ₹70,410.26 (29 SKUs)
- Total hidden gem uplift: ₹63,94,550.91 (24 SKUs)

## Files
- `index.html` — the full dashboard (single file, data embedded, no build step, no backend). Just open it or deploy it as-is.
- `analyze.py` — the Python script that reads `category_skus.json`, applies the zombie/gem rules, and prints/saves the results.
- `results.json` — full output: every zombie and gem SKU with its computed drag/uplift, plus all 600 raw records.

## How to deploy (2 minutes, no signup needed for the viewer)

### Option A — Vercel
1. Go to vercel.com → New Project → "Deploy without Git" / drag-and-drop.
2. Drag the `index.html` file (or this whole folder) into the upload box.
3. Deploy. You'll get a public `*.vercel.app` URL instantly.

### Option B — Netlify Drop (fastest, truly zero setup)
1. Go to https://app.netlify.com/drop
2. Drag this folder (or just `index.html`) onto the page.
3. It deploys immediately and gives you a public URL — no login required for the drop flow.

### Option C — Cloudflare Pages
1. Go to pages.cloudflare.com → Create a project → Upload assets.
2. Upload `index.html`.
3. Deploy — get a `*.pages.dev` URL.

## Putting it on GitHub
```
git init
git add index.html analyze.py results.json README.md
git commit -m "Product portfolio intelligence: zombie + hidden gem analysis"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```
Then connect that repo to Vercel/Netlify/Cloudflare Pages for auto-deploys on every push (optional — the drag-and-drop options above don't need this).

## Reproducing the numbers
```
python3 analyze.py
```
This reads `category_skus.json` (place it in the same folder), applies the rules exactly as specified, and prints the zombie/gem lists plus the combined total.
