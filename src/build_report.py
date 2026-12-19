# Renders a Markdown report to PDF: Markdown -> HTML (python-markdown) -> PDF (headless Chrome).
# Run from repo root: python src/build_report.py reports/raport_eda.md
# Output: the same path with .pdf. The intermediate .html sits next to it so relative image paths resolve.
import re, subprocess, sys
from pathlib import Path
import markdown

CHROME_PATHS = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
CHROME = next(p for p in CHROME_PATHS if Path(p).exists())
CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10.5pt;
       line-height: 1.45; color: #191919; max-width: 100%; }
h1 { font-size: 20pt; margin: 0 0 4pt; }
h2 { font-size: 14pt; margin: 18pt 0 6pt; padding-bottom: 3pt; border-bottom: 1px solid #ddd; break-after: avoid; }
p { margin: 5pt 0; }
ul, ol { margin: 4pt 0; padding-left: 18pt; }
li { margin: 2pt 0; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 9pt; break-inside: avoid; }
th, td { border: 1px solid #ddd; padding: 3pt 6pt; text-align: left; vertical-align: top; }
th { background: #f4f4f4; }
img { max-width: 100%; display: block; margin: 8pt auto; break-inside: avoid; }
blockquote { margin: 8pt 0; padding: 6pt 12pt; border-left: 3px solid #257de0; background: #f3f7fd; }
code { font-size: 9pt; background: #f4f4f4; padding: 0 2pt; }
"""

LIST_ITEM = re.compile(r"^\s*([-*]|\d+\.)\s")


def add_blank_before_lists(text):
    # python-markdown (unlike GitHub) needs an empty line between a paragraph and a list
    out = []
    for line in text.splitlines():
        if LIST_ITEM.match(line) and out and out[-1].strip() and not LIST_ITEM.match(out[-1]):
            out.append("")
        out.append(line)
    return "\n".join(out)


src = Path(sys.argv[1])
# nl2br keeps single line breaks (e.g. the title block); paragraphs are written as single lines
body = markdown.markdown(add_blank_before_lists(src.read_text(encoding="utf-8")), extensions=["tables", "nl2br"])
html = src.with_suffix(".html")
html.write_text(f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><style>{CSS}</style></head>'
                f"<body>{body}</body></html>", encoding="utf-8")
pdf = src.with_suffix(".pdf")
subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf.resolve()}", html.resolve().as_uri()], check=True, capture_output=True)
html.unlink()
print(f"written {pdf}")
