"""Inline papers.json into template.html -> index.html (single self-contained page)."""
import json
from pathlib import Path

here = Path(__file__).parent
data = json.loads((here / "papers.json").read_text(encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = (here / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", blob)
(here / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("index.html", len(html.encode("utf-8")), "bytes")
