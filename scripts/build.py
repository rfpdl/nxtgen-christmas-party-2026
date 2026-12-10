"""Build public/index.html from src/deck.html, adding the page head and share-preview tags.

Usage: SITE_URL=https://your-site.example python3 scripts/build.py
SITE_URL makes the preview image link absolute, which Facebook and LinkedIn need.
"""
import os
from pathlib import Path

root = Path(__file__).resolve().parent.parent
src = (root / "src" / "deck.html").read_text()
site = os.environ.get("SITE_URL", "").rstrip("/")

title = "Jesus, the Greatest Gift! | Nxtgen Christmas Celebration"
desc = "Nxtgen Christmas Celebration, Saturday 12 December, 1:00 to 3:00 pm. Program, teams and games."
image = f"{site}/og.png" if site else "/og.png"

meta = f"""<meta name="description" content="{desc}">
<meta name="theme-color" content="#0e1930">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpolygon fill='%23f4c24f' points='50,4 61,38 97,38 68,59 79,94 50,73 21,94 32,59 3,38 39,38'/%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nxtgen">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The star of Bethlehem shining over the town at night, with the title Jesus, the Greatest Gift!">
{f'<meta property="og:url" content="{site}/">' if site else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{image}">
"""

head, body = src.split("</style>", 1)
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
out = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    + meta + head + "body { margin: 0; }\n</style>\n</head>\n<body>\n" + body.lstrip("\n") + "\n</body>\n</html>\n"
)
(root / "public" / "index.html").write_text(out)
print("Wrote public/index.html", "with SITE_URL " + site if site else "(relative image URL; set SITE_URL for absolute)")
