#!/usr/bin/env python3
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text(encoding="utf-8")
assert '<html lang="en">' in html
for module in ("reflected", "stored", "dom", "guide"):
    assert f'id="{module}"' in html, f"Missing module: {module}"
assert 'sandbox="allow-scripts"' in html
assert "textContent" in html
assert "innerHTML" in html
assert "localStorage" in html
assert not re.search(r'<script[^>]+src=["\']https?://', html, re.I), "External script dependency found"
print("PASS: required modules, isolated previews, safe sink, local storage, and no external scripts.")
