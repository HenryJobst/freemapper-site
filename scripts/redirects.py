"""Writes a redirect page for every address of the former layout (German at the root, English under /en/) that no
page of the built site holds. GitHub Pages has no real redirects. Usage: redirects.py <public dir> <old urls file>."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

BASE = "https://freemapper.de"
ALIAS = re.compile(r'content="0; url=' + re.escape(BASE) + r'([^"]+)"')


def target(old: str, new: set[str]) -> str | None:
    """Where the former address `old` leads among the addresses `new`, or None when a page holds it. /en/x/ was
    English and is /x/ now, everything else was German and is under /de/. A page that is gone leads to its nearest
    parent."""
    if old in new:
        return None
    found = old[3:] if old.startswith("/en/") else "/de" + old
    while found not in new and found != "/":
        found = found.rstrip("/").rsplit("/", 1)[0] + "/"
    return found


def stub(to: str) -> str:
    lang = "de" if to.startswith("/de/") else "en"
    url = quote(to)
    # The script keeps query and anchor, which the refresh below drops.
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>freemapper</title>
<link rel="canonical" href="{BASE}{url}">
<script>location.replace({json.dumps(url)} + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body><a href="{url}">{BASE}{url}</a></body>
</html>
"""


def write(public: Path, old_urls: list[str]) -> int:
    """Writes the redirect pages into `public` and returns how many."""
    # Taken before the first stub, so that no redirect leads to another one.
    new = {"/" + "".join(p + "/" for p in f.parent.relative_to(public).parts) for f in public.rglob("index.html")}
    written = 0
    for old in old_urls:
        to = target(old, new)
        if to is None:
            continue
        # An alias page of Zola drops the query: lead to where it leads.
        alias = ALIAS.search((public / to.strip("/") / "index.html").read_text(encoding="utf-8"))
        if alias:
            to = alias[1]
        page = public / old.strip("/") / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(stub(to), encoding="utf-8")
        written += 1
    return written


if __name__ == "__main__":
    public, old = Path(sys.argv[1]), Path(sys.argv[2])
    print(f"redirects: {write(public, old.read_text(encoding='utf-8').split())}")
