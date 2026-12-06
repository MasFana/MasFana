<p align="center">
  <img src="assets/hero.svg" alt="Printmaker plate for MasFana: 98 own repos, 121 public, 184 stars, 78 followers, with Go, Rust, Kotlin, TypeScript, SvelteKit, Laravel, Python, C++, and Cloudflare stack." width="840">
</p>

I am `MasFana`, a computer science student in Indonesia who spends most of the day inside a Linux terminal with Podman containers, keyboard-driven TUI tools, and small Alpine or Cloudflare Workers boxes. Since November 2023 I have started 98 repositories of my own (121 public with forks, 184 stars across them) and finished a few dozen that still solve something daily.

My GitHub bio is "I Like Learning Something New OwO", which is still the loop: pick up a language, runtime, or paper by shipping an end-to-end tool for an actual nuisance, alongside anime-inspired bots and class toys. Everything deployed lives on [masfana.github.io](https://masfana.github.io), Indonesian study notes on web backends, mobile UI, computer vision, and thesis ideas live on [fana.my.id](https://fana.my.id), and small browser utilities sit at [tools.fana.my.id](https://tools.fana.my.id).

## Shipped and running

| App | Problem | Built with | Where |
| --- | --- | --- | --- |
| [SvelteMark](https://github.com/MasFana/sveltemark) | Local-only markdown editor with CodeMirror, Mermaid, and KaTeX; notes stay in browser IndexedDB (76 stars, MIT) | SvelteKit, TypeScript | [sm.fana.my.id](https://sm.fana.my.id) |
| [FanaCumik](https://github.com/MasFana/fana-cumik) | Real-time manga aggregator that strips ads and trackers (19 stars), paired with [FanaCumik-App](https://github.com/MasFana/FanaCumik-App) for Android, desktop, and WebAssembly | SvelteKit, Hono, Kotlin Multiplatform | [fmo.qzz.io](https://fmo.qzz.io) · [Web/Desktop](https://masfana.github.io/FanaCumik-App/) · [APK](https://github.com/MasFana/FanaCumik-App/releases/latest/download/fana-cumik-android-release.apk) |
| [Buku Kost](https://github.com/MasFana/buku-kost) | Offline-first boarding-house rent ledger tracking rooms, partial payments, cash flow, and WhatsApp-ready bills | TypeScript, PWA, Cloudflare D1 | [buku-kost.pages.dev](https://buku-kost.pages.dev) |
| [PUPUKIN](https://github.com/MasFana/PUPUKIN_AKHIR) | Fertilizer subsidy tracker capping each farmer's quota by land size with admin tools for sellers | Web app | [Source](https://github.com/MasFana/PUPUKIN_AKHIR) |
| [Uangku](https://github.com/MasFana/uangku) | Rupiah wallets, transfers, analytics buckets, and CSV export backed by 232 tests | SvelteKit, Cloudflare Workers, D1, KV | [akularping.my.id](https://akularping.my.id) |
| [AnonChat](https://github.com/MasFana/AnonChat) | Account-free chat rooms and live polls served over SSE from one process | Go | [chat.fana.my.id](https://chat.fana.my.id) |
| [laravel-shortlink](https://github.com/MasFana/laravel-shortlink) | Short URL manager for links I keep pasting, with per-link click counts | PHP, Laravel | [s.fana.my.id](https://s.fana.my.id) |
| [IF-TABRAK](https://github.com/MasFana/IF-TABRAK) | Class schedule picker checking credit load and clashing hours as you tick courses | JavaScript | [masfana.github.io/IF-TABRAK](https://masfana.github.io/IF-TABRAK/) |
| [FanaGacha](https://github.com/MasFana/FanaGacha) | Class-group gacha toy with player balances, pull animation, and leaderboard | PHP, Laravel, SQLite | [gacha.fana.my.id](https://gacha.fana.my.id/) |

<p align="center">
  <img src="assets/stars.svg" alt="Bar chart of the eight most starred repositories I wrote, longest first: sveltemark 76, fana-cumik 19, then six between 4 and 8 stars." width="680">
</p>

## On the bench

### Audio & Systems

| Repo | What it does | Stack |
| --- | --- | --- |
| [pw-matrix-router](https://github.com/MasFana/pw-matrix-router) | Routes one stereo input to multiple PipeWire outputs at independent sample rates; attenuates a 23 kHz tone down to 96.6 dB instead of 3.1 dB | Rust, GPUI |
| [wasapi-router-go](https://github.com/MasFana/wasapi-router-go) | Windows counterpart to `pw-matrix-router` with a Bubble Tea spectrum TUI running on an MMCSS Pro Audio thread | Go |
| [rust-bench](https://github.com/MasFana/rust-bench) | HTTP load tester with closed and open models, coordinated-omission latency correction, and percentiles up to p99.99 | Rust |
| [FanCrypt](https://github.com/MasFana/FanCrypt) | AES-256-GCM directory encryption that deletes source files once encrypted | Systems |

### Terminal & Graph Storage

| Repo | What it does | Stack |
| --- | --- | --- |
| [FanaPod](https://github.com/MasFana/FanaPod) | Live Podman container stats and shell profiles on one terminal screen | Rust, Ratatui |
| [FanaBabel](https://github.com/MasFana/FanaBabel) | Offline dictionary with SQLite fuzzy search so looking up a word does not pull you off the page | Rust, SQLite |
| [fanapen](https://github.com/MasFana/fanapen) & [fanamd](https://github.com/MasFana/fanamd) | Two SurrealDB demos: a CodePen-style Monaco playground and a virtual file system built on graph edges | Svelte, SurrealDB |
| [pi-lsp](https://github.com/MasFana/pi-lsp) & [OMP](https://github.com/MasFana/OMP) | Language server and `ast-grep` tooling for the Pocket build I run daily | Tooling |

### Vision, Bot & Tooling

| Repo | What it does | Stack / Link |
| --- | --- | --- |
| [Chili leaf CNN](https://github.com/MasFana/Hybrid-CNN-VGG16-EfficientNetB0-dengan-CBAM) | VGG16 + EfficientNetB0 + CBAM channel attention rebuilt from a 2025 paper, trained weights included | Python · [Live demo](https://vecbam.streamlit.app) |
| [QT-U-NET-MobileNet-BGReplacer](https://github.com/MasFana/QT-U-NET-MobileNet-BGReplacer) | Live webcam background replacement running at 30 FPS on the USB 2.0 webcam I have | Python, Qt |
| [FanyaWaifuBot](https://github.com/MasFana/FanyaWaifuBot) | Telegram companion bot with SQLite FTS5 memory | SQLite FTS5 |
| [Al-Quran-Indonesia-Mod-Premium](https://github.com/MasFana/Al-Quran-Indonesia-Mod-Premium) | Writeup on a client-side premium bypass in an Android app from a reverse engineering course | Android RE |

<details>
<summary>Starter repos that keep getting forked and starred</summary>

- [Github-Image-Bucket-API](https://github.com/MasFana/Github-Image-Bucket-API): Express API that uploads, lists, and deletes images stored in a GitHub repository.
- [Nativewind-Starter](https://github.com/MasFana/Nativewind-Starter): Expo and NativeWind template for React Native apps styled with Tailwind classes.
- [masfana-mongodb-example-auth](https://github.com/MasFana/masfana-mongodb-example-auth): Hono auth example with register, login, cookie sessions, and protected routes backed by MongoDB on Cloudflare Workers.

</details>

<details>
<summary>Where to reach me</summary>

- Portfolio: [masfana.github.io](https://masfana.github.io)
- Study notes: [fana.my.id](https://fana.my.id)
- Browser utilities: [tools.fana.my.id](https://tools.fana.my.id)
- X: [@masfana_](https://x.com/masfana_)
- Email: [fanaapi425@gmail.com](mailto:fanaapi425@gmail.com)

</details>
