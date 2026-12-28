# Christmas Tree · Personalized Cover Generator

> **Give someone a Christmas scene of their own.**
>
> Type a name, press Enter, and a sparkling 3D Christmas tree becomes *their* Christmas page — a gold shimmering name beneath *Merry Christmas*, a greeting written just for them, a winter wish signed with their name. Exported as one self-contained HTML file, ready to send to someone you love.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-success)
![Output](https://img.shields.io/badge/output-single%20HTML%20file-orange)
![License](https://img.shields.io/badge/license-MIT-green)

[![Live Demo](https://img.shields.io/badge/Live%20Demo-open%20the%20page-ff69b4)](https://jacob-ding03.github.io/christmas-tree-personalizer/)
[![CI](https://github.com/Jacob-Ding03/christmas-tree-personalizer/actions/workflows/ci.yml/badge.svg)](https://github.com/Jacob-Ding03/christmas-tree-personalizer/actions/workflows/ci.yml)

## Preview

| Cover | 3D Scene |
| :---: | :---: |
| ![Cover](docs/cover.jpg) | ![Scene](docs/scene.jpg) |

*Real screenshots: the cover with the default “Dear Friend”, and the 3D scene generated for the name “Alex”.*

## ✨ What makes it special

- **A name that glows.** The name appears under *Merry Christmas* in gold serif italic, wrapped in a soft breathing glow — the first thing they see when the page opens.
- **A greeting that is theirs.** The cover wish, the scene subtitle and even the browser tab title all carry their name.
- **A scene worth exploring.** Behind the cover waits an interactive 3D Christmas tree built with React Three Fiber / Three.js: drag to rotate, scroll to zoom, hold to make the starlight bloom. A countdown, gift boxes and ornaments, a reindeer pulling a sleigh, a memory album, local music and even camera-based gesture control are part of the experience.
- **A gift that travels lightly.** Everything ships in a single HTML file. Pack the fonts with `--offline` and it works without internet — on a laptop, a phone, anywhere. No install, no server, no account.
- **Built to behave.** Standard library only, safe unique-anchor injection, proper escaping, concurrent font downloads with retries and graceful fallbacks. It refuses to write a broken page rather than guess.

## 🎁 What the page can do

| | |
| --- | --- |
| **Cover** | Golden name line under *Merry Christmas*, personalized greeting, personal subtitle |
| **3D scene** | Sparkling Christmas tree, starlight particles, gift boxes & ornaments, countdown |
| **Play** | Drag to rotate · scroll to zoom · hold to make the stars bloom |
| **Extras** | Memory album (photos stay in your browser), local music, camera gesture control, reindeer & sleigh animation |
| **Modes** | Christmas Tree · Starlight Drift — switchable in Display Mode |
| **Sharing** | One self-contained HTML file; fully offline after `--offline` font packing |

## What it does

Run the script and enter a name (for example `Alex`). The generated page automatically personalizes **four places**:

| Location | Default | Personalized |
| --- | --- | --- |
| Under the cover title | *(none)* | Gold serif-italic name line `Alex` with a soft breathing glow |
| Cover greeting | May tonight's starlight fall beside you. | May tonight's starlight fall beside **Alex**. |
| Scene subtitle | Sparkling Christmas Tree · Light Up a Winter Wish | Sparkling Christmas Tree · Lighting Up **Alex**'s Winter Wish |
| Browser tab title | Sparkling Christmas Tree · Merry Christmas | Sparkling Christmas Tree · **Alex** · Merry Christmas |

The result is a **single self-contained HTML file**. Double-click to open it, or send it straight to a friend.

## Repository contents

| File | Description |
| --- | --- |
| `christmas_tree_personalizer.py` | Main script: injects the name, packs fonts, writes the output (the core code of this repo) |
| `christmas_tree_base.html` | The 3D Christmas tree base page (read-only template; **never modified**) |
| `docs/index.html` | Live demo page served by GitHub Pages (generated for “Dear Friend”) |
| `docs/cover.jpg`, `docs/scene.jpg` | Real screenshots of the generated page |
| `tests/test_generator.py` | Unit tests (standard-library `unittest`) |
| `.github/workflows/ci.yml` | CI: unit tests on Python 3.8 / 3.12 + end-to-end smoke test |
| `AGENTS.md` | Guide for AI coding agents |
| `SECURITY.md` | Security policy and reporting process |
| `LICENSE` | MIT license |

## Quick start

```bash
git clone https://github.com/Jacob-Ding03/christmas-tree-personalizer.git
cd christmas-tree-personalizer
python3 christmas_tree_personalizer.py
```

Enter a name when prompted (or press Enter for `Dear Friend`).

> No install? Open the [live demo](https://jacob-ding03.github.io/christmas-tree-personalizer/) in your browser to see the page first.

The output is saved to your **Desktop** as `christmas_tree_{name}.html` and opens in your browser for preview.

> The base file `christmas_tree_base.html` is never changed; every run creates a brand-new output file. Run again to change the name.

### Command-line options

| Option | Effect |
| --- | --- |
| `--no-browser` | Do not open the browser automatically (useful for testing) |
| `--offline` | Pack offline fonts without asking |
| `--no-offline` | Skip offline font packing without asking |

### Examples

```bash
# Fully offline output (spends ~10-20 s downloading and embedding fonts)
python3 christmas_tree_personalizer.py --offline

# Silent run: no browser, no font packing
python3 christmas_tree_personalizer.py --no-browser --no-offline
```

## Features

- **Zero dependencies**: Python standard library only, runs on Python 3.8+.
- **Safe injection**: all four injection points are verified to appear exactly once before writing; if the base structure does not match, the script aborts instead of producing a broken file.
- **Injection-proof escaping**: the name is escaped for JS strings (`\` and `"`) and HTML-escaped for the page title; illegal filename characters are stripped.
- **Offline font packing**: `--offline` downloads the Google Fonts Latin files and inlines them as base64 into the HTML. The huge Chinese font (Noto Serif SC) is skipped in favor of system fonts to keep the file small. If the network fails, it falls back to online font links automatically.
- **Concurrent downloads with retries**: fonts are fetched by a thread pool, with 3 retries and exponential backoff.
- **Nice details**: ASCII names are automatically capitalized; an empty name falls back to `Dear Friend`.
- **Tested**: unit tests plus an end-to-end smoke run on Python 3.8 and 3.12 through GitHub Actions.

## Requirements

- Python 3.8+
- No third-party packages
- Internet access (only needed to pack fonts; without packing, the page loads fonts online)

## How it works

1. Locate and read the base file `christmas_tree_base.html` (script directory, then Desktop).
2. Verify the four unique anchors and inject the name into the cover line, greeting, subtitle, and page title.
3. Optionally fetch the Google Fonts CSS and woff2 files and inline them as `data:` URIs.
4. Write the result to Desktop as `christmas_tree_{name}.html` and open it in the browser.

The base page is built with React Three Fiber / Three.js (bundled into a static page) and is shipped in this repository, so no Node.js environment is required.

## License

[MIT](./LICENSE) © Jacob-Ding03
