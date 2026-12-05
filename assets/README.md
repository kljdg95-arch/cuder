# CUDER website

Static site for GitHub Pages (domain `cuder.ir`). It needs no server, database, Node.js or npm. Upload the folder contents to the repository root.

## Deployment layout
The whole site is two HTML files and one folder. Upload exactly these to the repository root of GitHub Pages:

    index.html     home page (loads everything from assets/)
    404.html       not-found page; also forwards old URLs (/about.html, /bizflow/features.html, /bizflow/app/ ...) to /assets/...
    assets/        every other file (pages, css, js, apps, icons, docs, tools)

Public URLs: the home page is `https://cuder.ir/`; other pages live under `/assets/`, for example `/assets/about.html`, `/assets/bizflow/index.html`, `/assets/bizflow/app/index.html`. Old URLs without `/assets/` keep working through `404.html`, including Supabase email links (their `?query` and `#hash` are preserved), **but only if the repository root no longer contains the old files** (about.html, bizflow/, css/, js/ ...). Delete those once before uploading.
`assets/seo/` holds `robots.txt`, `sitemap.xml` and `CNAME`. GitHub Pages only reads them from the repository root, so copy them there if you want them (the custom domain is also set in Settings -> Pages).
PWA note: the apps moved to `/assets/bizflow/app/` and `/assets/downflow/app/`. Browsers treat this as a new app, so an already installed copy must be installed again.

## Structure (inside assets/)
- **Pages**: `products.html`, `compare.html`, `about.html`, `contact.html`, `support.html`, `faq.html`, `resources.html`, `roadmap.html`, `changelog.html`, `reviews.html`, `search.html`, `legal.html`, `account.html`, `login.html`, `signup.html`, `forgot.html` (the home page is the root `index.html`). Each is a thin HTML shell: title, description (with an English `data-en` variant), canonical, Open Graph/Twitter tags and a readable fallback `<h1>` with links. The real UI is rendered by JavaScript.
- **Products**: `bizflow/` and `downflow/` each have overview, features, pricing, download, docs, FAQ and changelog pages, plus an installable web app in `app/` (own data, logic, manifest and service worker) and an in-app guide (`app/guide.html`).
- **Config**: `js/config.js` holds the Supabase settings (accounts and BizFlow storage; publishable key only), the Cloudflare Worker URL and the verified contact links. See `docs/API.md`.
- **Content**: `js/data.js` holds projects, articles, guides, roadmap, changelog, legal text and the search function. `js/site-*.js` render each site's pages, `js/pages-extra.js` the shared pages, `js/core.js` the shared engine (header, footer, language, theme, effects, SEO sync). `js/legacy.js` forwards old URLs from 404.html.
- **Accounts**: `shared/cuder-auth.js` (official Supabase JS v2 client) and `shared/cuder-gate.js`. `bizflow/app/cloud.js` handles BizFlow sync. Email links still return to `https://cuder.ir/account.html`, which `404.html` forwards to `/assets/account.html`, so no Supabase change is needed.
- **Design**: `css/base.css` is the only stylesheet. Everything derives from three tokens (`--bg`, `--pr`, `--tx`), which the visitor's Settings can change. Palette: `#F6F5F1 #E8E5DE #252724 #526B5A #78917D #D5DED4`. Keep greens muted; `--fresh` is for tiny highlights only. `prefers-reduced-motion` is respected.
- **Fonts**: Inter and Vazirmatn load from Google Fonts through a `<link id="vzf">` in every page head, with system fallbacks (Segoe UI, Tahoma, Noto Sans Arabic).
- **Branding**: the logo lives in `js/core.js` (`LOGO`), `shared/logo.svg`, `shared/favicon.png`, `shared/icon-*.png`, `shared/og.png`, and the app sidebars (`bizflow/app/index.html`, `downflow/app/ui.js`). Keep them in sync.

## Build step (required after editing JavaScript)
The pages load one deferred bundle per site (`assets/js/bundle-*.js`, content-hashed). After editing any `assets/js/*.js` source file, run:

    python3 assets/tools/build-bundles.py   (run from the repository root)

It rebuilds the bundles and updates every HTML reference (root `index.html`, `404.html` and all pages in `assets/`). Commit the new bundles together with the sources. If app files change, also bump the cache name (`C=P+'vN'`) in that app's `sw.js`. Update `lastmod` in `assets/seo/sitemap.xml` when pages change.

## Accounts and access
Both BizFlow and DownFlow require a free CUDER account (Supabase email and password, email confirmation, password reset, display name). The gate is client-side (`shared/cuder-gate.js`); real data protection is Supabase row-level security. BizFlow data is kept in the browser and synced to the signed-in user's row in `public.bizflow_user_data`. DownFlow data never leaves the device. Setup and verification steps are in `docs/API.md`.

## Contact and reviews
Contact and support are only the verified Telegram Channel and Telegram Support links in `js/config.js`. There is no contact form, no `mailto:` and no email address. Reviews are saved privately in the visitor's browser and are never sent anywhere.

## Pricing
All Pro features are free for everyone during launch; no prices are shown (`pricing.show` in `js/config.js`).

## Security
Every page has a Content-Security-Policy meta tag (scripts from this site, cdnjs and jsDelivr; styles and fonts from Google Fonts; connections to https hosts for Supabase and the Worker). DownFlow's CSP also allows http(s) hosts because users download from arbitrary servers. Add real HTTP headers (for example via Cloudflare) if you move off GitHub Pages. No secret key is used in frontend files.

## Known limits
- Downloads in DownFlow do not survive closing or reloading the tab (parts are held in memory); files over 1.5 GB are refused; some servers block direct browser downloads (CORS).
- Multi-branch, approval workflows, multi-currency, cloud storage targets, LAN transfer, archive extraction and background downloads are listed as Planned on the Roadmap.
- No native installers exist; installation is the browser's PWA install.
- Legal texts describe current behavior and should get legal review before formal publication.

## Loading speed (important)
- Nothing external blocks rendering. The Google Fonts stylesheet is added after the page has loaded (`js/core.js` for pages, `shared/fonts.js` for the apps and guides); until then, and if that host is slow or blocked, system fonts are used. Never add a render-blocking `<link>` or `<script>` to an external host in a `<head>`.
- The Supabase library (jsDelivr) is only needed to sign in, sign up, reset a password, change account details or sync BizFlow. It loads in the background; login and account forms are usable immediately and wait for it only when submitted.
- `shared/cuder-gate.js`: with no stored session the visitor is sent to the login page at once; with one, the app opens immediately and the server confirms the session in the background (a rejected session signs the user out).
- The apps' service workers use stale-while-revalidate (cached files first, refreshed in the background). Bump the cache name (`C=P+'vN'`) whenever app files change.
