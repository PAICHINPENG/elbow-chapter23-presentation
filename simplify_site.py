"""Build the slide-only reading view for local files and GitHub Pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLISH = ROOT.parent / "elbow-classroom-publish"
DECK = "Elbow_Chapter23_Bilingual_Terms_Final.pptx"

CSS = """*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:#dfe1dc;font-family:Arial,'Microsoft JhengHei',sans-serif}
a:focus-visible{outline:3px solid #9b6d72;outline-offset:3px}
.download{position:fixed;right:18px;top:18px;z-index:5;padding:9px 13px;background:#fff;color:#303a36;border:1px solid #aeb8b1;border-radius:4px;box-shadow:0 2px 12px #26352d22;font-size:13px;font-weight:700;text-decoration:none}
.download:hover{background:#f6f7f5}
.document{width:min(1280px,calc(100% - 36px));margin:22px auto 44px;display:grid;gap:24px}
.page{margin:0;background:#f4f0e9;box-shadow:0 6px 24px #26352d30}
.page img{display:block;width:100%;height:auto;aspect-ratio:16/9}
@media(max-width:700px){.document{width:calc(100% - 12px);margin:6px auto 24px;gap:10px}.download{right:10px;top:10px;padding:7px 9px;font-size:11px}}
@media print{@page{size:landscape;margin:0}body{background:white}.download{display:none}.document{width:100%;margin:0;display:block}.page{box-shadow:none;break-after:page;page-break-after:always}.page img{width:100%;height:100vh;object-fit:contain}}
"""


def html_for(prefix: str) -> str:
    figures = "\n".join(
        f'<figure class="page" id="slide-{n:02d}"><img src="{prefix}slide-{n:02d}.png" '
        f'alt="Elbow classroom presentation, slide {n} of 15" width="1280" height="720" '
        f'loading="{"eager" if n == 1 else "lazy"}"></figure>'
        for n in range(1, 16)
    )
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#dfe1dc"><title>The Elbow — Chapter 23</title><link rel="stylesheet" href="styles.css"></head>
<body><a class="download" href="{prefix}{DECK}" download>Download PowerPoint</a>
<main class="document" aria-label="Elbow classroom presentation">{figures}</main></body></html>
'''


ROOT.joinpath("index.html").write_text(html_for("assets/slides/").replace(
    "assets/slides/" + DECK, "assets/" + DECK), encoding="utf-8")
ROOT.joinpath("styles.css").write_text(CSS, encoding="utf-8")
PUBLISH.joinpath("index.html").write_text(html_for(""), encoding="utf-8")
PUBLISH.joinpath("styles.css").write_text(CSS, encoding="utf-8")
print("Built local and published slide-only pages")

