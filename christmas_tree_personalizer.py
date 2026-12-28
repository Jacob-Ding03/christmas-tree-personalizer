#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Christmas Tree - Personalized Cover Generator (Merry Christmas {name})
======================================================================

Run this script (from PyCharm or a terminal):

    You will be prompted to enter a name, for example: Alex
    -> A personalized web page is generated whose cover shows:

          Merry Christmas
               Alex
          May tonight's starlight fall beside Alex.

    The page then opens in your browser automatically. Click anywhere
    to enter the sparkling Christmas tree scene.

Key points:
  * The base file "christmas_tree_base.html" is never modified.
  * Every run writes a new file to your Desktop:
    christmas_tree_{name}.html
  * Optional offline font packing (embeds the web fonts into the file)
    so the result looks perfect for friends with no internet access.

Command-line options:
  --no-browser    Do not open the browser automatically (useful for testing)
  --offline       Pack offline fonts without asking
  --no-offline    Skip offline font packing without asking
"""

import base64
import concurrent.futures
import html as html_lib
import re
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

# ---------------------------------------------------------------------------
# Injection points (each verified to be globally unique in the base file;
# if any of them is missing or duplicated, the script aborts safely)
# ---------------------------------------------------------------------------

# Anchor right after the cover title "Merry Christmas": insert a gold name line
INTRO_H1_ANCHOR = 'children:"Merry Christmas"}),re.jsx("p",{className:"m-0 mt-1.5"'

# Cover greeting: "May tonight's starlight fall beside you." -> beside {name}
GREETING_OLD = "May tonight's starlight fall beside you."
GREETING_NEW = "May tonight's starlight fall beside {name}."

# Scene subtitle: "Sparkling Christmas Tree · Light Up a Winter Wish"
HERO_OLD = "Sparkling Christmas Tree · Light Up a Winter Wish"
HERO_NEW = "Sparkling Christmas Tree · Lighting Up {name}'s Winter Wish"

# Browser tab title
TITLE_OLD = "<title>Sparkling Christmas Tree · Merry Christmas</title>"
TITLE_NEW = "<title>Sparkling Christmas Tree · {name} · Merry Christmas</title>"

# Cover name line style: gold, serif italic, soft breathing glow
NAME_LINE = (
    're.jsx("p",{{className:"m-0 mt-1 font-display italic shimmer",'
    'style:{{color:"#ffd98a",fontSize:"clamp(26px, 4.4vw, 58px)",'
    'letterSpacing:".06em",lineHeight:1.2,'
    'textShadow:"0 2px 12px rgba(255,205,110,.5), 0 0 32px rgba(255,190,90,.28)"}},'
    'children:"{name}"}}),'
)

# Browser user agent used when requesting Google Fonts (ensures woff2 responses)
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

# Characters that are not allowed in file names
BAD_FILENAME = re.compile(r'[\\/:*?"<>|\n\r\t]')


def find_html():
    """Locate the base file: script directory -> Desktop -> Desktop/christmas_tree."""
    candidates = [
        Path(__file__).resolve().parent / "christmas_tree_base.html",
        Path.home() / "Desktop" / "christmas_tree_base.html",
        Path.home() / "Desktop" / "christmas_tree" / "christmas_tree_base.html",
    ]
    for p in candidates:
        if p.is_file():
            return p
    print("ERROR: 'christmas_tree_base.html' was not found!")
    print("       Please place it next to this script, or on your Desktop.")
    sys.exit(1)


def clean_name(raw: str) -> str:
    """Sanitize the name: trim spaces, drop characters that could break the page."""
    name = "".join(ch for ch in raw.strip() if ch not in '"\\\n\r\t')
    # Capitalize ASCII words for a cleaner look (Chinese names are unaffected)
    name = " ".join(
        w[0].upper() + w[1:] if w.isascii() and w.isalpha() else w
        for w in name.split()
    )
    return name or "Dear Friend"


def js_escape(s: str) -> str:
    """Escape content so it is safe inside a double-quoted JS string."""
    return s.replace("\\", "\\\\").replace('"', '\\"')


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def inline_fonts(html_text):
    """Download the Google Fonts Latin files and inline them as data URIs.

    The large Chinese font (Noto Serif SC) is skipped on purpose: devices
    already render Chinese names beautifully with their built-in fonts.
    If the network fails, the original links are kept and the page still works.
    """
    link_re = re.compile(
        r'<link[^>]+href="(https://fonts\.googleapis\.com/css2[^"]+)"[^>]*/?>')
    links = link_re.findall(html_text)
    if not links:
        return html_text, False

    replaced = False
    styles = []
    for css_url in links:
        css = fetch(css_url).decode("utf-8")
        blocks = re.split(r"(?=/\*)", css)
        css = "".join(b for b in blocks if "'Noto Serif SC'" not in b)
        urls = sorted(set(re.findall(
            r"url\((https://fonts\.gstatic\.com/[^)]+)\)", css)))

        def dl(u):
            last = None
            for attempt in range(4):
                try:
                    b = fetch(u)
                    return u, "data:font/woff2;base64," + base64.b64encode(b).decode()
                except Exception as e:  # retry 3 times to survive transient failures
                    last = e
                    time.sleep(0.8 * (attempt + 1))
            return u, None

        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for u, rep in ex.map(dl, urls):
                if rep:
                    css = css.replace(u, rep)
                    replaced = True
        leftover = re.findall(r"url\(https://fonts\.gstatic\.com/[^)]+\)", css)
        for u in sorted(set(leftover)):
            try:
                b = fetch(u)
                css = css.replace(u, "data:font/woff2;base64," +
                                  base64.b64encode(b).decode())
                replaced = True
            except Exception:
                pass
        styles.append("<style>\n" + css + "\n</style>")

    if replaced:
        parts = iter(styles)
        html_text = link_re.sub(lambda _: next(parts, ""), html_text)
    return html_text, replaced


def personalize(data: str, name: str):
    """Inject the name into the cover and the scene, returning the new HTML."""
    escaped = js_escape(name)

    # Safety check: every anchor must appear exactly once
    anchors = [
        ("cover title anchor", INTRO_H1_ANCHOR),
        ("cover greeting", GREETING_OLD),
        ("scene subtitle", HERO_OLD),
        ("page title", TITLE_OLD),
    ]
    for label, anchor in anchors:
        n = data.count(anchor)
        if n != 1:
            print(f"WARNING: '{label}' appears {n} time(s) in the base file "
                  f"(expected exactly 1).")
            print("         Structure mismatch - aborted (base file untouched).")
            print("         Please make sure 'christmas_tree_base.html' is the "
                  "original, unmodified base.")
            sys.exit(1)

    # 1) Cover: insert the gold name line right under "Merry Christmas"
    h1_close = 'children:"Merry Christmas"}),'
    p_open = 're.jsx("p",{className:"m-0 mt-1.5"'
    data = data.replace(
        INTRO_H1_ANCHOR,
        h1_close + NAME_LINE.format(name=escaped) + p_open,
    )
    # 2) Cover greeting
    data = data.replace(GREETING_OLD, GREETING_NEW.format(name=escaped))
    # 3) Scene subtitle
    data = data.replace(HERO_OLD, HERO_NEW.format(name=escaped))
    # 4) Browser tab title (HTML context, so HTML-escape the name)
    data = data.replace(TITLE_OLD,
                        TITLE_NEW.format(name=html_lib.escape(name)))
    return data


def main():
    args = set(sys.argv[1:])
    html_path = find_html()

    print("=" * 58)
    print("  Christmas Tree - Personalized Cover Generator")
    print(f"  Base file: {html_path}")
    print("=" * 58)

    # ---- Ask for the name ----
    name = input("Enter a name (press Enter for 'Dear Friend'): ")
    name = clean_name(name)
    print(f"\n  Preview: Merry Christmas {name}")

    # ---- Generate the personalized page ----
    data = html_path.read_text(encoding="utf-8")
    data = personalize(data, name)
    print("  Name injected into the cover and the scene.")

    # ---- Optional: pack offline fonts ----
    if "--offline" in args:
        pack = True
    elif "--no-offline" in args:
        pack = False
    else:
        pack = input(
            "\nPack offline fonts? (Embed the web fonts into the file so it "
            "looks perfect for friends without internet; takes about 10-20 s)\n"
            "Type y to pack, or press Enter to skip: ").strip().lower() == "y"

    if pack:
        print("  Packing offline fonts...")
        try:
            data, ok = inline_fonts(data)
            print("  Fonts embedded - the output works fully offline." if ok else
                  "  Font download failed; keeping online font links "
                  "(the page still opens).")
        except Exception as e:
            print(f"  Font packing failed ({e}); keeping online font links.")

    # ---- Save the result ----
    safe = BAD_FILENAME.sub("", name) or "Friend"
    out_path = Path.home() / "Desktop" / f"christmas_tree_{safe}.html"
    out_path.write_text(data, encoding="utf-8")

    # ---- Open in the browser ----
    if "--no-browser" not in args:
        webbrowser.open(out_path.as_uri())

    print("=" * 58)
    print(f"  Saved to Desktop: {out_path.name}")
    if "--no-browser" not in args:
        print("  Opened in your browser: click anywhere to enter the scene.")
    print("  Tip: send the file via any chat app - no software needed "
          "(and with packed fonts, no internet needed either).")
    print("  Tip: run the script again to change the name; "
          "the base file is never modified.")


if __name__ == "__main__":
    main()
