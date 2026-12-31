# The Vault

A tiny bank for board game nights (Monopoly, Oil for Us All, anything with a bank).

## Live

- 🇬🇧 **English:** https://tmr44.github.io/the-vault/
- 🇩🇪 **Deutsch:** https://tmr44.github.io/the-vault/de/

Both are installable PWAs.

## Install as an app

- **iPhone / iPad (Safari):** open the page → Share → *Add to Home Screen*
- **Android (Chrome):** open the page → menu ⋮ → *Install app* / *Add to Home screen*
- **Desktop (Chrome/Edge):** install icon in the address bar

After the first load the app works offline (manifest + service worker cache the app shell).

## Features

- Add players, edit names and balances
- Transfer money by tapping player → target, or by dragging one card onto another
- The bank has unlimited money
- Quick-amount buttons that add up, editable in **⚙ Amounts** with presets for Monopoly and Oil for Us All
- Undo, transfer history, new game
- Saves to localStorage, works on phone and desktop

## Files

- `index.html` – English app
- `de/index.html` – German app
- `manifest.webmanifest`, `de/manifest.webmanifest` – PWA manifests
- `sw.js` – service worker (offline cache)
- `icons/` – app icons (192/512, maskable, apple-touch, favicon)
