#!/usr/bin/env python3
"""Build the hosted demo (GitHub Pages, served from docs/).

    python tools/build_site.py

Writes docs/index.html (Northgate Office Campus) and docs/water.html (Riverside Water Network).
Run it after changing the studio template, the library or the examples.
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "skills" / "pointproof" / "scripts" / "build_studio.py"
SITES = [
    ("office-campus", "index.html", {
        "demo_text": "A fictional office building: 49 vendor-style tags, 13 requirements, already assessed.",
        "other": {"title": "Explore the water network demo", "href": "water.html",
                  "text": "A fictional water utility: 26 SCADA points, 7 requirements."}}),
    ("water-network", "water.html", {
        "demo_text": "A fictional water utility: 26 SCADA points, 7 requirements, already assessed.",
        "other": {"title": "Explore the office building demo", "href": "index.html",
                  "text": "A fictional office building: 49 vendor-style tags, 13 requirements."}}),
]
for ex, out, site in SITES:
    d = ROOT / "examples" / ex
    subprocess.run([sys.executable, str(BUILD), "--assessment", str(d / "assessment.json"), "--points", str(d / "points.json"),
                    "--site", json.dumps(site), "--out", str(ROOT / "docs" / out)], check=True)
(ROOT / "docs" / ".nojekyll").touch()
