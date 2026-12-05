"""Build the slide-only reading view for local files and GitHub Pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLISH = ROOT.parent / "elbow-classroom-publish"
TITLES = [
    "The Elbow", "Two paths to elbow injury", "Anatomy that matters",
    "A focused elbow assessment", "When to stop the exam", "Special tests are clues",
    "The injury spectrum", "Lateral vs medial elbow pain", "Young throwers need special protection",
    "Dislocation and fracture", "Rehabilitation follows healing", "Return to sport",
    "Chapter 23 review", "Cubital tunnel syndrome", "Tommy John surgery",
]

CSS = """*{box-sizing:border-box}
html{scroll-behavior:auto}
body{margin:0;background:#dfe1dc;font-family:Arial,'Microsoft JhengHei',sans-serif}
a:focus-visible,button:focus-visible{outline:3px solid #9b6d72;outline-offset:2px}
.page-nav{position:fixed;left:0;top:0;bottom:0;z-index:5;width:76px;padding:12px 9px;display:flex;flex-direction:column;align-items:stretch;gap:10px;background:#f8f8f5;border-right:1px solid #c7ccc7;box-shadow:2px 0 12px #26352d12}
.fullscreen-toggle{min-height:48px;border:1px solid #bbc4be;border-radius:5px;background:#fff;color:#34453d;cursor:pointer;font:700 11px/1.2 Arial,'Microsoft JhengHei',sans-serif}
.fullscreen-toggle:hover{background:#e9efea}
.fullscreen-icon{display:block;font-size:20px;line-height:1.1}
.page-links{min-height:0;overflow-y:auto;scrollbar-width:thin;display:flex;flex-direction:column;gap:3px}
.page-links a{display:grid;place-items:center;flex:none;min-height:36px;border-radius:5px;color:#46534c;text-decoration:none;font-size:13px;font-weight:700}
.page-links a:hover{background:#e7ece8}
.page-links a[aria-current="page"]{background:#596961;color:#fff}
.document{width:min(1280px,calc(100% - 112px));margin:22px auto 44px;position:relative;left:38px;display:grid;gap:24px}
.page{margin:0;background:#f4f0e9;box-shadow:0 6px 24px #26352d30}
.page img{display:block;width:100%;height:auto;aspect-ratio:16/9}
@media(max-width:700px){.page-nav{width:54px;padding:6px 5px;gap:5px}.fullscreen-toggle{min-height:38px}.control-label{display:none}.page-links a{min-height:32px;font-size:12px}.document{width:calc(100% - 64px);left:27px;margin:6px auto 24px;gap:10px}}
:fullscreen body{background:#202622}
:fullscreen .document{width:min(1600px,calc(100% - 94px));margin:0 auto;left:38px;gap:4px}
:fullscreen .page{box-shadow:none}
:fullscreen .page img{max-height:100vh;object-fit:contain}
@media print{@page{size:landscape;margin:0}body{background:white}.page-nav{display:none}.document{width:100%;margin:0;left:0;display:block}.page{box-shadow:none;break-after:page;page-break-after:always}.page img{width:100%;height:100vh;object-fit:contain}}
"""

SCRIPT = """const button = document.getElementById('fullscreen-toggle');
const links = [...document.querySelectorAll('.page-links a')];
const slides = [...document.querySelectorAll('.page')];
function updateFullscreen() {
  const active = Boolean(document.fullscreenElement);
  button.setAttribute('aria-pressed', String(active));
  button.setAttribute('aria-label', active ? '退出全螢幕' : '全螢幕');
  button.title = active ? '退出全螢幕' : '全螢幕';
  button.querySelector('.control-label').textContent = active ? '退出' : '全螢幕';
}
button.addEventListener('click', async () => {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else await document.documentElement.requestFullscreen();
  } catch (error) {
    button.title = '此瀏覽器無法進入全螢幕';
  }
});
document.addEventListener('fullscreenchange', updateFullscreen);
function updateCurrent() {
  const target = window.innerHeight * .38;
  let current = 0;
  for (let i = 0; i < slides.length; i++) {
    const rect = slides[i].getBoundingClientRect();
    if (rect.top <= target) current = i;
  }
  links.forEach((link, index) => {
    if (index === current) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  });
}
let scheduled = false;
window.addEventListener('scroll', () => {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(() => { updateCurrent(); scheduled = false; });
}, { passive: true });
window.addEventListener('resize', updateCurrent);
updateCurrent();
"""


def html_for(prefix: str) -> str:
    figures = "\n".join(
        f'<figure class="page" id="slide-{n:02d}"><img src="{prefix}slide-{n:02d}.png" '
        f'alt="Elbow classroom presentation, slide {n} of 15" width="1280" height="720" '
        f'loading="{"eager" if n == 1 else "lazy"}"></figure>'
        for n in range(1, 16)
    )
    links = "\n".join(
        f'<a href="#slide-{n:02d}" title="{title}" aria-label="第 {n} 頁：{title}">{n:02d}</a>'
        for n, title in enumerate(TITLES, 1)
    )
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#dfe1dc"><title>The Elbow — Chapter 23</title><link rel="stylesheet" href="styles.css"><script src="app.js" defer></script></head>
<body><aside class="page-nav" aria-label="投影片快速導覽"><button id="fullscreen-toggle" class="fullscreen-toggle" type="button" aria-label="全螢幕" aria-pressed="false" title="全螢幕"><span class="fullscreen-icon" aria-hidden="true">⛶</span><span class="control-label">全螢幕</span></button><nav class="page-links" aria-label="快速跳頁">{links}</nav></aside>
<main class="document" aria-label="Elbow classroom presentation">{figures}</main></body></html>
'''


ROOT.joinpath("index.html").write_text(html_for("assets/slides/"), encoding="utf-8")
ROOT.joinpath("styles.css").write_text(CSS, encoding="utf-8")
ROOT.joinpath("app.js").write_text(SCRIPT, encoding="utf-8")
PUBLISH.joinpath("index.html").write_text(html_for(""), encoding="utf-8")
PUBLISH.joinpath("styles.css").write_text(CSS, encoding="utf-8")
PUBLISH.joinpath("app.js").write_text(SCRIPT, encoding="utf-8")
print("Built slide pages with fullscreen and side navigation")

