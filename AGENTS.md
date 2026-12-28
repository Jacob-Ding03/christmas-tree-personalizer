# AGENTS.md — Guide for AI coding agents

This repository contains a zero-dependency Python script that personalizes a
prebuilt 3D Christmas tree page (`christmas_tree_base.html`) and exports a
single self-contained HTML file.

## Repository layout

| Path | Purpose |
| --- | --- |
| `christmas_tree_personalizer.py` | Main script (single file, standard library only) |
| `christmas_tree_base.html` | Bundled 3D page; read-only template in normal work |
| `tests/test_generator.py` | Unit tests (`unittest`) |
| `docs/index.html` | Live demo served by GitHub Pages (generated output) |
| `docs/cover.jpg`, `docs/scene.jpg` | Real screenshots used in the README |
| `.github/workflows/ci.yml` | CI: unit tests on Python 3.8/3.12 + smoke test |

## Commands

```bash
# Unit tests
python -m unittest discover -s tests -v

# End-to-end smoke run (writes christmas_tree_Alex.html to ~/Desktop)
printf 'Alex\n' | python christmas_tree_personalizer.py --no-browser --no-offline
```

## Ground rules

- **English only.** Every file in this repository must stay in English,
  including the bundled base page UI text and code comments.
- **No personal data.** Never commit real names, private emails, tokens or
  local paths. Use the GitHub noreply address and generic example names such
  as `Alex` or `Dear Friend`.
- **Standard library only.** Do not add runtime dependencies.
- **Do not regenerate `christmas_tree_base.html`.** It is a bundled build
  artifact; edit it only with minimal, text-level changes and keep the
  existing structure intact.
- **Keep the four injection anchors unique.** If any base text changes,
  update the constants at the top of `christmas_tree_personalizer.py` and the
  tests in `tests/test_generator.py` in the same change.
- **Screenshots must stay real.** `docs/cover.jpg` and `docs/scene.jpg` are
  captured from the actual rendered page; do not fabricate or composite them.
- After changing the generator, run the unit tests and the smoke run above,
  and regenerate `docs/index.html` from the script if the output changed.
