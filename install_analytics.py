"""Inject opt-in GA4 into the existing production HTML; no dependencies."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
out = root / "dist"
pages = sorted(out.rglob("*.html"))
if not pages or not (out / "index.html").is_file():
    sys.exit("No production HTML found")
tag = '<script defer src="/analytics-consent.js"></script>'
for page in pages:
    html = page.read_text(encoding="utf-8")
    if tag not in html:
        html, count = re.subn(r"</head\s*>", lambda m: tag + m.group(0), html, count=1, flags=re.I)
        if count != 1:
            sys.exit(f"Missing head: {page}")
        page.write_text(html, encoding="utf-8")
    if html.count(tag) != 1:
        sys.exit(f"Duplicate analytics loader: {page}")
(out / "analytics-consent.js").write_text((root / "site" / "analytics-consent.js").read_text(encoding="utf-8"), encoding="utf-8")
print(f"Verified one consent loader on each of {len(pages)} HTML pages.")
