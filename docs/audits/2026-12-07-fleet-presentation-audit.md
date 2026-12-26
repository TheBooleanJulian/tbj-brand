# Fleet presentation audit, 2026-12-07

Read-only snapshot of every **public** repo, taken before the presentation pass for the AI Lounge profile. Ordered worst-first by presentation gaps.

- **Licence**: checked against the `license` policy in [`repos.toml`](../../repos.toml) (`dual-agpl` = `LICENSE` with AGPLv3 + `COMMERCIAL-LICENSE.md`).
- **README**: 0–6 score: has intro, quick start/usage, stack, licence section, hero image, and is more than about 1.5 kB.
- **Hero**: an image in the first 25 lines of the README.
- **Meta gaps**: description, at least 3 topics, homepage matching `repos.toml`, no legacy `*.zeabur.app` / `*.vercel.app` homepage.
- **Broken links**: `../other-repo` relative links, which don't resolve on GitHub.
- **CI**: latest run per workflow on the default branch and `dev`.

Security and dependency findings are tracked privately and are deliberately not in this file.

| # | Repo | Status | Licence | README | Hero | Meta gaps | Broken links | CI | Open PRs/issues |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [google-reviews-proxy](https://github.com/TheBooleanJulian/google-reviews-proxy) | ? | ❌ none | ❌ missing | ❌ | legacy-host URL | – | – | – |
| 2 | [tideline](https://github.com/TheBooleanJulian/tideline) | ? | ❌ none | ❌ missing | ❌ | topics | – | – | – |
| 3 | [accurova-pixelrelay](https://github.com/TheBooleanJulian/accurova-pixelrelay) | ? | ❌ none | ❌ missing | ❌ | ✅ | – | ✅ | PR#2 |
| 4 | [youtube-thumbnail-getter](https://github.com/TheBooleanJulian/youtube-thumbnail-getter) | ? | ❌ none | ❌ missing | ❌ | ✅ | – | – | – |
| 5 | [accurova-bni](https://github.com/TheBooleanJulian/accurova-bni) | live | ❌ none | 3/6 | ❌ | homepage≠registry | `../xymiku-site` | – | – |
| 6 | [accurova-rhenium](https://github.com/TheBooleanJulian/accurova-rhenium) | live | ❌ none | 3/6 | ❌ | homepage≠registry | – | – | PR#20 PR#19 |
| 7 | [helloworld01](https://github.com/TheBooleanJulian/helloworld01) | ? | ❌ none | 1/6 | ❌ | topics | – | – | – |
| 8 | [invoice-forge](https://github.com/TheBooleanJulian/invoice-forge) | live | ❌ none | 3/6 | ❌ | no homepage | – | ✅ | – |
| 9 | [accurova-payment](https://github.com/TheBooleanJulian/accurova-payment) | live | ❌ none | 3/6 | ❌ | ✅ | – | – | – |
| 10 | [accurova-photobooth](https://github.com/TheBooleanJulian/accurova-photobooth) | ? | ❌ none | 3/6 | ❌ | ✅ | – | ✅ | – |
| 11 | [background-be-gone](https://github.com/TheBooleanJulian/background-be-gone) | ? | ❌ none | 3/6 | ❌ | ✅ | – | ✅ | – |
| 12 | [claude-ingest](https://github.com/TheBooleanJulian/claude-ingest) | ? | ❌ none | 2/6 | ❌ | ✅ | – | – | – |
| 13 | [educare4u-timesheet](https://github.com/TheBooleanJulian/educare4u-timesheet) | ? | ❌ none | 2/6 | ❌ | ✅ | – | – | – |
| 14 | [miku-keytar](https://github.com/TheBooleanJulian/miku-keytar) | live | ❌ none | 3/6 | ❌ | ✅ | – | – | – |
| 15 | [no-safe-orbit](https://github.com/TheBooleanJulian/no-safe-orbit) | ? | ❌ none | 3/6 | ❌ | ✅ | – | – | PR#86 PR#85 |
| 16 | [see-your-voice](https://github.com/TheBooleanJulian/see-your-voice) | live | ❌ none | 3/6 | ❌ | ✅ | – | – | – |
| 17 | [whatgrantleh](https://github.com/TheBooleanJulian/whatgrantleh) | not-deployed | ❌ none | 1/6 | ❌ | ✅ | – | – | – |
| 18 | [followtrain](https://github.com/TheBooleanJulian/followtrain) | ? | ❌ other | 6/6 | ✅ | ✅ | – | ❌ .github/workflows/deploy.yml | – |
| 19 | [accurova-graphene](https://github.com/TheBooleanJulian/accurova-graphene) | live | ❌ none | 4/6 | ❌ | homepage≠registry | – | ✅ | – |
| 20 | [luxsync](https://github.com/TheBooleanJulian/luxsync) | ? | ❌ none | 4/6 | ❌ | legacy-host URL | – | – | – |
| 21 | [accurova-imaginarium](https://github.com/TheBooleanJulian/accurova-imaginarium) | preview | ❌ none | 5/6 | ✅ | homepage≠registry | – | ✅ | – |
| 22 | [infinipixels](https://github.com/TheBooleanJulian/infinipixels) | live | ❌ none | 5/6 | ✅ | ✅ | – | – | – |
| 23 | [miku-figures](https://github.com/TheBooleanJulian/miku-figures) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ❌ Daily Figure Scrape | – |
| 24 | [thebooleanjulian-bot-core](https://github.com/TheBooleanJulian/thebooleanjulian-bot-core) | ? | ✅ AGPL-3.0 + commercial | 5/6 | ✅ | ✅ | – | ❌ Propagate to fleet | – |
| 25 | [web-search-ai-agent](https://github.com/TheBooleanJulian/web-search-ai-agent) | retired | ✅ MIT (policy: mit) | ❌ missing | ❌ | ✅ | – | – | – |
| 26 | [are-you-donkey](https://github.com/TheBooleanJulian/are-you-donkey) | live | ❌ other + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 27 | [bootstrap-devfolio-01](https://github.com/TheBooleanJulian/bootstrap-devfolio-01) | ? | ✅ MIT (policy: keep) | 1/6 | ❌ | ✅ | – | – | – |
| 28 | [xy-hairclip](https://github.com/TheBooleanJulian/xy-hairclip) | ? | ✅ AGPL-3.0 + commercial | 4/6 | ❌ | homepage≠registry | – | – | – |
| 29 | [followtrain-v2](https://github.com/TheBooleanJulian/followtrain-v2) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | homepage≠registry, legacy-host URL | – | ✅ | – |
| 30 | [accurova-workflow-dashboard](https://github.com/TheBooleanJulian/accurova-workflow-dashboard) | preview | ✅ AGPL-3.0 + commercial | 5/6 | ✅ | no homepage | `../accurova-photovault-tracker` | ✅ | – |
| 31 | [Julian97.github.io](https://github.com/TheBooleanJulian/Julian97.github.io) | ? | ✅ MIT (policy: keep) | 5/6 | ❌ | ✅ | – | – | – |
| 32 | [qr-forge](https://github.com/TheBooleanJulian/qr-forge) | ? | ✅ MIT (policy: mit) | 4/6 | ❌ | ✅ | – | – | – |
| 33 | [accurova-site](https://github.com/TheBooleanJulian/accurova-site) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | homepage≠registry | – | – | – |
| 34 | [blue-screen-effect-OpenCV](https://github.com/TheBooleanJulian/blue-screen-effect-OpenCV) | ? | ✅ AGPL-3.0 + commercial (policy: keep) | 6/6 | ✅ | topics | – | – | – |
| 35 | [deckmate](https://github.com/TheBooleanJulian/deckmate) | live | ✅ AGPL-3.0 + commercial | 5/6 | ✅ | no homepage | – | – | – |
| 36 | [freellmapi](https://github.com/TheBooleanJulian/freellmapi) | ? | ✅ MIT (policy: keep) | 5/6 | ✅ | topics | – | – | – |
| 37 | [mikew-gcal-v1](https://github.com/TheBooleanJulian/mikew-gcal-v1) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | `../mikew-gcal-v2`, `../mikew-gcal-v3` | – | – |
| 38 | [mikew-gcal-v2](https://github.com/TheBooleanJulian/mikew-gcal-v2) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | `../mikew-gcal-v1`, `../mikew-gcal-v3` | – | – |
| 39 | [mikew-gcal-v3](https://github.com/TheBooleanJulian/mikew-gcal-v3) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | `../mikew-gcal-v1`, `../mikew-gcal-v2` | – | – |
| 40 | [miku-singlish-word-of-the-day](https://github.com/TheBooleanJulian/miku-singlish-word-of-the-day) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | no homepage | – | – | – |
| 41 | [snake-game](https://github.com/TheBooleanJulian/snake-game) | ? | ✅ AGPL-3.0 + commercial (policy: keep) | 6/6 | ✅ | topics | – | – | – |
| 42 | [thebooleanjulian.github.io](https://github.com/TheBooleanJulian/thebooleanjulian.github.io) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | homepage≠registry | – | ✅ | – |
| 43 | [xymiku-site](https://github.com/TheBooleanJulian/xymiku-site) | preview | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | legacy-host URL | – | ✅ | – |
| 44 | [accurova-photovault-tracker](https://github.com/TheBooleanJulian/accurova-photovault-tracker) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | `../accurova-workflow-dashboard` | – | – |
| 45 | [3dp-tycoon](https://github.com/TheBooleanJulian/3dp-tycoon) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 46 | [accurova-card](https://github.com/TheBooleanJulian/accurova-card) | preview | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | PR#15 |
| 47 | [accurova-live-event](https://github.com/TheBooleanJulian/accurova-live-event) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 48 | [accurova-loyalty](https://github.com/TheBooleanJulian/accurova-loyalty) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 49 | [anydesk-reset](https://github.com/TheBooleanJulian/anydesk-reset) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 50 | [bot-core-canary](https://github.com/TheBooleanJulian/bot-core-canary) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 51 | [card-connect](https://github.com/TheBooleanJulian/card-connect) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 52 | [chuckleclips](https://github.com/TheBooleanJulian/chuckleclips) | live | ✅ AGPL-3.0 + commercial | 5/6 | ✅ | ✅ | – | – | – |
| 53 | [disk-diff](https://github.com/TheBooleanJulian/disk-diff) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 54 | [dontkenadoxx](https://github.com/TheBooleanJulian/dontkenadoxx) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 55 | [exifinator](https://github.com/TheBooleanJulian/exifinator) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 56 | [fishlens](https://github.com/TheBooleanJulian/fishlens) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 57 | [food-analyst-bot](https://github.com/TheBooleanJulian/food-analyst-bot) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 58 | [fortune-cookie-simulator](https://github.com/TheBooleanJulian/fortune-cookie-simulator) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 59 | [healthy-elf-wealthy-elf](https://github.com/TheBooleanJulian/healthy-elf-wealthy-elf) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 60 | [ig-uwu-bot](https://github.com/TheBooleanJulian/ig-uwu-bot) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 61 | [infinicanvas](https://github.com/TheBooleanJulian/infinicanvas) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 62 | [inner-constellation](https://github.com/TheBooleanJulian/inner-constellation) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 63 | [iq-aptitude-test](https://github.com/TheBooleanJulian/iq-aptitude-test) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 64 | [juliancheung-landing](https://github.com/TheBooleanJulian/juliancheung-landing) | live | ✅ AGPL-3.0 + commercial | 5/6 | ✅ | ✅ | – | – | – |
| 65 | [license-finder](https://github.com/TheBooleanJulian/license-finder) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 66 | [luxsync-v3](https://github.com/TheBooleanJulian/luxsync-v3) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 67 | [MacroPad](https://github.com/TheBooleanJulian/MacroPad) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 68 | [miku-bday](https://github.com/TheBooleanJulian/miku-bday) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 69 | [miku-kahoot](https://github.com/TheBooleanJulian/miku-kahoot) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 70 | [miku-monday](https://github.com/TheBooleanJulian/miku-monday) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 71 | [miku-ocr](https://github.com/TheBooleanJulian/miku-ocr) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 72 | [miku-watch](https://github.com/TheBooleanJulian/miku-watch) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 73 | [mikuquest](https://github.com/TheBooleanJulian/mikuquest) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 74 | [minutes-in-seconds](https://github.com/TheBooleanJulian/minutes-in-seconds) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 75 | [monitoring-miku](https://github.com/TheBooleanJulian/monitoring-miku) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 76 | [NumberGuessingGame](https://github.com/TheBooleanJulian/NumberGuessingGame) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 77 | [pixel-scout](https://github.com/TheBooleanJulian/pixel-scout) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 78 | [pixiv-organiser](https://github.com/TheBooleanJulian/pixiv-organiser) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 79 | [probe-seo-analyzer](https://github.com/TheBooleanJulian/probe-seo-analyzer) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 80 | [readme-forge](https://github.com/TheBooleanJulian/readme-forge) | live | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 81 | [rothko-cal](https://github.com/TheBooleanJulian/rothko-cal) | preview | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 82 | [stark-db](https://github.com/TheBooleanJulian/stark-db) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 83 | [stream-overlay-studio](https://github.com/TheBooleanJulian/stream-overlay-studio) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 84 | [Supercalifragilisticex](https://github.com/TheBooleanJulian/Supercalifragilisticex) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | ✅ | – |
| 85 | [thebooleanjulian-brand](https://github.com/TheBooleanJulian/thebooleanjulian-brand) | ? | ✅ AGPL-3.0 + commercial | 5/6 | ✅ | ✅ | – | ✅ | issue#5 |
| 86 | [tg-to-wa](https://github.com/TheBooleanJulian/tg-to-wa) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 87 | [transparent-bg](https://github.com/TheBooleanJulian/transparent-bg) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 88 | [vaultflow-ingest](https://github.com/TheBooleanJulian/vaultflow-ingest) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 89 | [whatsapp-linker](https://github.com/TheBooleanJulian/whatsapp-linker) | ? | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | – | – | – |
| 90 | [luxsync-v2](https://github.com/TheBooleanJulian/luxsync-v2) | retired | ✅ AGPL-3.0 + commercial | 6/6 | ✅ | ✅ | `../luxsync-v3` | – | – |
