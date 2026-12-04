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
# Hook only successful user actions; leave automatic previews untracked.
rules = {
  "math.js": [
    [
      "e.preventDefault();generate()",
      "e.preventDefault();generate();window.msbTrack?.('worksheet_generated')"
    ],
    [
      "if(dirty)generate();window.print()",
      "if(dirty){generate();window.msbTrack?.('worksheet_generated')}window.msbTrack?.('print_clicked');window.print()"
    ]
  ],
  "handwriting.js": [
    [
      "e.preventDefault();generate()",
      "e.preventDefault();if(generate())window.msbTrack?.('worksheet_generated')"
    ],
    [
      "if(generate())window.print()",
      "if(generate()){window.msbTrack?.('print_clicked');window.print()}"
    ]
  ],
  "reading.js": [
    [
      "if(generate())dirty=false});$('print')",
      "if(generate()){dirty=false;window.msbTrack?.('worksheet_generated')}});$('print')"
    ],
    [
      "if(!dirty||generate()){dirty=false;window.print()}",
      "if(!dirty||generate()){if(dirty)window.msbTrack?.('worksheet_generated');dirty=false;window.msbTrack?.('print_clicked');window.print()}"
    ]
  ],
  "spelling-worksheet-generator/index.html": [
    [
      "e.preventDefault();generate()",
      "e.preventDefault();if(generate())window.msbTrack?.('worksheet_generated')"
    ],
    [
      "if(!dirty||generate())window.print()",
      "{const wasDirty=dirty;if(!dirty||generate()){if(wasDirty)window.msbTrack?.('worksheet_generated');window.msbTrack?.('print_clicked');window.print()}}"
    ]
  ],
  "expansion.js": [
    [
      "if(generate())dirty=false;});$('expand-print')",
      "if(generate()){dirty=false;window.msbTrack?.('worksheet_generated');}});$('expand-print')"
    ],
    [
      "if(!dirty||generate()){dirty=false;window.print();}",
      "if(!dirty||generate()){if(dirty)window.msbTrack?.('worksheet_generated');dirty=false;window.msbTrack?.('print_clicked');window.print();}"
    ],
    [
      "if(dirty&&!generate())return;dirty=false;let btn",
      "if(dirty){if(!generate())return;window.msbTrack?.('worksheet_generated');}dirty=false;let btn"
    ],
    [
      "a.click();a.remove();setTimeout",
      "a.click();window.msbTrack?.('pdf_download');a.remove();setTimeout"
    ]
  ]
}
for relative, replacements in rules.items():
    file = out / relative
    source = file.read_text(encoding="utf-8")
    for old, new in replacements:
        if source.count(old) != 1:
            sys.exit(f"Analytics hook mismatch: {relative}")
        source = source.replace(old, new, 1)
    file.write_text(source, encoding="utf-8")
print("Verified", sum(len(pairs) for pairs in rules.values()), "user-action hooks.")

