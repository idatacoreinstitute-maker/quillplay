#!/usr/bin/env python3
"""Static checks for the built QuillPlay site in dist/."""
import json
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

DIST = Path(__file__).resolve().parent / "dist"
errors = []


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.title = ""
        self._in_title = False
        self.meta = {}
        self.scripts = []
        self._script = None
        self.jsonld = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        if tag == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("link", "script", "img") and (a.get("href") or a.get("src")):
            self.links.append(a.get("href") or a.get("src"))
        if tag == "script":
            self._script = {"type": a.get("type", ""), "src": a.get("src"), "code": ""}

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._script is not None:
            if self._script["type"] == "application/ld+json":
                self.jsonld.append(self._script["code"])
            elif not self._script["src"]:
                self.scripts.append(self._script["code"])
            self._script = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._script is not None:
            self._script["code"] += data


def resolve(href):
    path = href.split("#")[0].split("?")[0]
    if not path or path == "/":
        return DIST / "index.html"
    rel = path.lstrip("/")
    candidate = DIST / rel
    if candidate.is_dir():
        return candidate / "index.html"
    if (DIST / rel / "index.html").exists():
        return DIST / rel / "index.html"
    return candidate


titles, descriptions = {}, {}
pages = sorted(DIST.rglob("*.html"))
for page in pages:
    text = page.read_text(encoding="utf-8")
    p = Parser()
    p.feed(text)
    name = str(page.relative_to(DIST))
    if not p.title.strip():
        errors.append(f"{name}: missing title")
    if p.title in titles:
        errors.append(f"{name}: duplicate title with {titles[p.title]}")
    titles[p.title] = name
    desc = p.meta.get("description", "")
    if len(desc) < 70:
        errors.append(f"{name}: meta description too short ({len(desc)})")
    if desc in descriptions:
        errors.append(f"{name}: duplicate meta description")
    descriptions[desc] = name
    if "lorem" in text.lower() or "TODO" in text:
        errors.append(f"{name}: placeholder text found")
    for href in p.links:
        if href.startswith(("http://", "https://", "mailto:", "data:")):
            if "quillplay.vercel.app" not in href and "schema.org" not in href:
                errors.append(f"{name}: unexpected external link {href}")
            continue
        if href.startswith("#"):
            continue
        if not resolve(href).exists():
            errors.append(f"{name}: broken internal link {href}")
    for block in p.jsonld:
        try:
            json.loads(block)
        except json.JSONDecodeError as e:
            errors.append(f"{name}: invalid JSON-LD: {e}")
    for i, code in enumerate(p.scripts):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(code)
            tmp = f.name
        r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
        if r.returncode != 0:
            errors.append(f"{name}: inline script {i} syntax error: {r.stderr.strip()[:300]}")

# shared JS syntax
r = subprocess.run(["node", "--check", str(DIST / "assets/site.js")],
                   capture_output=True, text=True)
if r.returncode != 0:
    errors.append(f"site.js syntax error: {r.stderr.strip()[:300]}")

# sitemap covers every indexable page
sitemap = (DIST / "sitemap.xml").read_text()
for page in pages:
    if page.name == "404.html":
        continue
    slug = str(page.parent.relative_to(DIST))
    loc = "https://quillplay.vercel.app/" if slug == "." else \
        f"https://quillplay.vercel.app/{slug}/"
    if loc not in sitemap:
        errors.append(f"sitemap missing {loc}")

# every game/tool page has its interactive hooks
hooks = {
    "reaction-time-test": ["reactPanel"],
    "aim-trainer": ["arena", "target"],
    "typing-speed-test": ["sentence", "typeBox"],
    "memory-sequence-game": ["pad", "mStart"],
    "face-stretcher": ["warpCanvas", "warpModes", "warpDownload", "warpBrush"],
    "fullscreen-countdown-timer": ["clock", "tFull"],
    "image-resizer-no-upload": ["drop", "download"],
    "word-counter": ["wordBox", "wWords"],
}
for slug, ids in hooks.items():
    text = (DIST / slug / "index.html").read_text()
    for hook in ids:
        if hook not in text:
            errors.append(f"{slug}: missing hook {hook}")
    if "data-future-ad-slot" not in text:
        errors.append(f"{slug}: missing reserved ad slot")

if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"PASS: {len(pages)} pages, links/metadata/JSON-LD/JS syntax/sitemap/hooks OK")
