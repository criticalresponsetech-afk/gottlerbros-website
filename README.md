# Gottler Bros. website

Static site. Every page is plain HTML and can go on any static host (Netlify, Cloudflare Pages, GitHub Pages, cPanel).

## Preview

    python3 -m http.server 8000

Then open http://localhost:8000. Links use clean URLs like `/about/`, so open the site through a server rather than double-clicking the files.

## Edit content

All page text lives in `build.py`. Change it there, then run:

    python3 build.py

This rewrites every `index.html` with the shared header and footer.

- Styles: `assets/site.css`
- Menu and photo viewer: `assets/site.js`
- Photos: `images/` (gallery thumbnails in `images/thumb/`)

## Old URLs

`/portfollio`, `/ourcompany` and `/services` redirect to `/portfolio/`, `/core-values/` and `/railway/`, so old links keep working.
