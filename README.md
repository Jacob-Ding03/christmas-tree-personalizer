# Christmas Tree · Personalized Cover Generator

> Put someone's name into a sparkling 3D Christmas tree and generate a personalized `Merry Christmas {Name}` greeting page — a single HTML file you can send to friends on any chat app.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-success)
![License](https://img.shields.io/badge/license-MIT-green)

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
| `LICENSE` | MIT license |

## Quick start

```bash
git clone <your-repo-url>
cd christmas-tree-personalizer
python3 christmas_tree_personalizer.py
```

Enter a name when prompted (or press Enter for `Dear Friend`).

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
