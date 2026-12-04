# Russell / Lean lecture decks: build notes
- Generator: `python3 lectures.py` (specs + captions), `core.py` (md parser, Lean highlighter, slide HTML), `svgs1.py`/`svgs2.py` (inline SVG diagrams).
- Lean code is pulled verbatim from /workspace/russell-likeness/articles/*.md (verified line-for-line).
- Verify: `venv/bin/python verify.py --shots` (headless /usr/bin/google-chrome via playwright; flags overflow), `venv/bin/python sheet.py` for contact sheets.
- Publish: copy `assets/` and the `NN-slug/` folders under the site's /slides/ (decks reference ../assets/). build-src, previews not needed.
