"""Render a README hero PNG (1280x640) from hero.html with a local Chromium (Edge or Chrome) in headless mode.

usage: python render_hero.py OUT.png --repo NAME --title TITLE --tagline TEXT --kicker TEXT --mark PATH [--invert-mark]
"""
import argparse, html, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).parent
BROWSERS = [
    os.environ.get("CHROME_PATH", ""),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    shutil.which("chromium") or "", shutil.which("google-chrome") or "", shutil.which("msedge") or "",
]


def browser():
    for b in BROWSERS:
        if b and Path(b).exists():
            return b
    sys.exit("No Chromium browser found; set CHROME_PATH.")


def render(out, repo, title, tagline, kicker, mark, invert=False):
    size = 104 if len(title) <= 16 else 88 if len(title) <= 22 else 72 if len(title) <= 30 else 60
    page = (HERE / "hero.html").read_text(encoding="utf-8")
    for k, v in {"TITLE": title, "TAGLINE": tagline, "KICKER": kicker, "REPO": repo,
                 "MARK": Path(mark).resolve().as_uri(), "MARK_CLASS": "invert" if invert else "",
                 "TITLE_SIZE": str(size)}.items():
        page = page.replace("{{" + k + "}}", v if k in ("MARK", "MARK_CLASS", "TITLE_SIZE") else html.escape(v))
    # Edge's launcher can return before the headless renderer finishes, so render from a
    # persistent folder and wait for the PNG instead of trusting the exit code.
    work = Path(tempfile.gettempdir()) / "tbj-hero"
    work.mkdir(exist_ok=True)
    src = work / f"{repo}.html"
    src.write_text(page, encoding="utf-8")
    out_path = Path(out).resolve()
    out_path.unlink(missing_ok=True)
    subprocess.run([browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--user-data-dir={work / 'profile'}", "--window-size=1280,640", "--virtual-time-budget=8000",
                    "--allow-file-access-from-files", f"--screenshot={out_path}", src.as_uri()],
                   check=True, capture_output=True, timeout=120)
    last = -1
    for _ in range(120):
        time.sleep(0.5)
        if out_path.exists():
            size = out_path.stat().st_size
            if size > 0 and size == last:
                break
            last = size
    else:
        sys.exit(f"render timed out: {out_path}")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("--repo", required=True); ap.add_argument("--title", required=True)
    ap.add_argument("--tagline", required=True); ap.add_argument("--kicker", default="TheBooleanJulian")
    ap.add_argument("--mark", required=True); ap.add_argument("--invert-mark", action="store_true")
    a = ap.parse_args()
    print(render(a.out, a.repo, a.title, a.tagline, a.kicker, a.mark, a.invert_mark))
