# README hero template

A 1280×640 PNG hero for the top of a repo README (also the right size for GitHub's social preview), in Julian Unified UI: dark background, Chakra Petch title, IBM Plex Sans tagline, one cyan→magenta hairline, the synthwave floor from the TBJ hero loop, and the venture mark. No people, no generated imagery.

```bash
python templates/hero/render_hero.py ../my-repo/.github/assets/hero.png \
  --repo my-repo --title "My Repo" --tagline "One line on why it exists." \
  --kicker "TheBooleanJulian" --mark templates/hero/mark-tbj.png
# Accurova repos: --kicker Accurova --mark templates/hero/mark-accurova.png --invert-mark
```

Then put this first in the README:

```html
<p align="center"><img src=".github/assets/hero.png" alt="My Repo: one line on why it exists" width="100%"></p>
```

Needs a local Chromium (Edge or Chrome; set `CHROME_PATH` if it isn't found). Fonts load from Google Fonts at render time. Keep the PNG under `.github/assets/` so it isn't served by sites that publish the repo root.
