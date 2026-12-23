#!/usr/bin/env python3
"""Fills deck/template.html from deck/data.json, then prints deck/pitch_deck.pdf with Chrome."""
import html, json, pathlib, subprocess, tempfile
D = pathlib.Path(__file__).resolve().parent.parent / "deck"
page = (D / "template.html").read_text()
for k, v in json.loads((D / "data.json").read_text()).items():
    page = page.replace("{{%s}}" % k, html.escape(v))
assert "{{" not in page, "unfilled placeholder"
(D / "index.html").write_text(page)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", f"--user-data-dir={t}",
        "--no-pdf-header-footer", "--virtual-time-budget=6000", f"--print-to-pdf={D/'pitch_deck.pdf'}", (D / "index.html").as_uri()],
        check=True, capture_output=True, timeout=90)
print("ok")
