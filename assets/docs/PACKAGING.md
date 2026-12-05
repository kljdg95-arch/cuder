# Native installers for BizFlow and DownFlow — what exists and what is still needed

**Today (real, tested in a browser):** both apps are installable web apps (PWA): manifest with `id`, 192/512 and maskable icons, service worker, `display: standalone`. Users install them from Edge/Chrome (Windows, Android, Linux), Safari (iOS, macOS) — see each product's `download.html`. The apps also show an "Install app" button when the browser offers it (`shared/cuder-install.js`).

**Not built (cannot be built or signed in this environment):** a Windows installer (.exe/.msix) and an Android package (.apk/.aab). No download links for them exist on the site and none must be added until real files exist.

## Windows (.msix / .exe) — steps you must do
1. Easiest: open https://www.pwabuilder.com, enter `https://cuder.ir/assets/bizflow/app/` (and later `.../downflow/app/`), choose **Windows**, download the package.
2. To distribute outside the Microsoft Store you need a code-signing certificate (EV or OV) and to sign the MSIX; for the Store you need a Microsoft Partner Center account.
3. Alternative (full desktop app): wrap the app with Electron or Tauri. For DownFlow this is the real fix for CORS-blocked links, because a desktop app downloads from the main process, not from a web page; it needs new code (not part of this project).

## Android (.apk / .aab) — steps you must do
1. Use PWABuilder (Android) or Bubblewrap (`npm i -g @bubblewrap/cli`, `bubblewrap init --manifest https://cuder.ir/assets/bizflow/app/manifest.json`).
2. Create a signing key (keystore) and keep it safe; build the APK/AAB.
3. Publish the Digital Asset Links file `https://cuder.ir/.well-known/assetlinks.json (must be at the repository root, outside assets/)` with your package name and the signing-key SHA-256, otherwise the app shows a browser address bar.
4. For Google Play: a Play Console account (one-time fee).

## Before publishing any installer
Add the real file or store link to the product's `download.html` page (`window.CUDER_DL` in `js/product-extra.js`), change its card from "Not available yet" to "Available now", then run `python3 tools/build-bundles.py`.
