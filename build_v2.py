from __future__ import annotations

import html
import shutil
from pathlib import Path
import fitz

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

from content_v2 import BOOK, HOPKINS_CUBITAL, HOPKINS_TJ, HOPKINS_UCL, SECTIONS

ROOT = Path(__file__).resolve().parent
PUBLISH = ROOT.parent / "elbow-classroom-publish"
DECK_NAME = "Elbow_Chapter23_Detailed_Web_Synced.pptx"
INK = RGBColor(25, 43, 52)
TEAL = RGBColor(29, 106, 112)
MUTED = RGBColor(87, 103, 109)
PAPER = RGBColor(247, 248, 246)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def glossary_markup(s: str) -> str:
    """Keep bilingual term pairs together when the page wraps."""
    import re
    pieces = []
    last = 0
    for m in re.finditer(r"([A-Za-z][A-Za-z /,\-]*?)（([^）]+)）", s):
        pieces.append(esc(s[last:m.start()]))
        pieces.append(f'<span class="term">{esc(m.group(1))}<span lang="zh-Hant">（{esc(m.group(2))}）</span></span>')
        last = m.end()
    pieces.append(esc(s[last:]))
    return "".join(pieces)


def build_html() -> str:
    nav = "\n".join(
        f'<a href="#{esc(s["id"])}"><span>{i:02d}</span>{esc(s["title"])}<small lang="zh-Hant">{esc(s["zh"])}</small></a>'
        for i, s in enumerate(SECTIONS, 1)
    )
    articles = []
    for i, s in enumerate(SECTIONS, 1):
        supplement = s["chapter"].startswith("05")
        src = f'<a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["source"])}</a>' if s.get("url") else esc(s["source"])
        bullets = "\n".join(f"<li>{glossary_markup(x)}</li>" for x in s["points"])
        visual = ''
        if s['id'] == 'anatomy':
            visual = '<figure class="diagram"><img src="elbow-anatomy.svg" alt="Original simplified elbow anatomy diagram showing humerus, radius, ulna, medial and lateral sides"><figcaption>Orientation diagram · simplified, not to scale</figcaption></figure>'
        if s['id'] == 'tommy-john':
            visual = '<figure class="diagram"><img src="ucl-reconstruction.svg" alt="Original schematic of a tendon graft replacing the inner elbow UCL between humerus and ulna"><figcaption>UCL reconstruction concept · original schematic, not a surgical guide</figcaption></figure>'
        articles.append(f'''<article class="topic {'supplement' if supplement else ''}" id="{esc(s['id'])}">
          <div class="topic-kicker"><span>{esc(s['chapter'])}</span><span>{i:02d} / {len(SECTIONS):02d}</span></div>
          <h2>{esc(s['title'])}</h2><p class="zh-title" lang="zh-Hant">{esc(s['zh'])}</p>
          <p class="lead">{glossary_markup(s['detail'])}</p>
          {visual}
          <h3>What to remember</h3><ul class="evidence-list">{bullets}</ul>
          <p class="source-line">Source: {src}</p>
        </article>''')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <meta name="description" content="A detailed bilingual, textbook-led elbow injury report with accessible web content and two clinical supplements.">
    <title>The Elbow | Chapter 23 classroom report</title><link rel="stylesheet" href="styles.css"></head><body>
    <a class="skip" href="#main">Skip to report</a>
    <header class="masthead"><div class="brand"><span class="brand-mark">E</span><span>SPORTS HEALTH <small>CHAPTER 23</small></span></div>
      <a class="deck-link" href="{DECK_NAME}" download>Download editable PowerPoint</a></header>
    <div class="layout"><aside class="sidebar"><p class="nav-label">Contents</p><nav aria-label="Report sections">{nav}</nav></aside>
    <main id="main"><section class="hero"><p class="eyebrow">A classroom field guide · English with Traditional Chinese terms</p>
      <h1>The Elbow <span lang="zh-Hant">手肘</span></h1>
      <p class="hero-copy">Anatomy, assessment, injury patterns and rehabilitation from the supplied Chapter 23. Two clearly marked clinical supplements follow the textbook review.</p>
      <div class="hero-meta"><span>{len(SECTIONS)-2} textbook sections</span><span>2 supplements</span><span>Readable on phone and desktop</span></div>
    </section><div class="article-stack">{''.join(articles)}</div>
    <section class="references" id="references"><p class="eyebrow">Reading notes</p><h2>Sources &amp; scope</h2>
      <p>The main report summarizes the supplied <em>Sports Health</em> textbook, Chapter 23, “The Elbow,” printed pages 645–663. It is a study guide, not a reproduction of the scanned pages.</p>
      <p>The two end supplements use <a href="{HOPKINS_CUBITAL}">Johns Hopkins: Cubital Tunnel Syndrome</a>, <a href="{HOPKINS_UCL}">Johns Hopkins: UCL Injuries</a>, and <a href="{HOPKINS_TJ}">Johns Hopkins: Tommy John Surgery</a>. Clinical decisions require an individual assessment.</p>
    </section></main></div><footer>Chapter 23 classroom report · <a href="#main">Back to top</a></footer></body></html>'''


CSS = r'''@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap');
:root{color-scheme:light;--ink:#192b34;--teal:#1d6a70;--muted:#57676d;--line:#dce5e3;--paper:#f7f8f6;--white:#fff;--accent:#d8eae8}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 'DM Sans','Microsoft JhengHei',sans-serif}a{color:var(--teal)}.skip{position:absolute;left:-9999px}.skip:focus{left:1rem;top:1rem;background:white;padding:.5rem;z-index:10}.masthead{height:76px;border-bottom:1px solid var(--line);background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 clamp(20px,4vw,64px);gap:16px}.brand{display:flex;align-items:center;gap:12px;font-size:13px;font-weight:700;letter-spacing:.12em;line-height:1.2}.brand small{display:block;color:var(--muted);font-size:10px;letter-spacing:.17em}.brand-mark{display:grid;place-items:center;width:39px;height:39px;background:var(--teal);color:#fff;font:700 25px 'Source Serif 4',serif;border-radius:2px}.deck-link{border:1px solid var(--teal);border-radius:4px;padding:8px 14px;text-decoration:none;font-size:13px;font-weight:700;white-space:nowrap}.deck-link:hover{background:var(--teal);color:#fff}.layout{display:grid;grid-template-columns:270px minmax(0,1fr);max-width:1500px;margin:auto}.sidebar{padding:32px 16px 40px 26px;border-right:1px solid var(--line);align-self:start;position:sticky;top:0;max-height:100vh;overflow:auto}.nav-label,.eyebrow{color:var(--teal);font-size:12px;font-weight:700;letter-spacing:.15em;text-transform:uppercase}.sidebar nav{display:flex;flex-direction:column;gap:3px}.sidebar a{display:block;border-radius:4px;padding:7px 9px;text-decoration:none;color:var(--ink);font-size:13px;line-height:1.3}.sidebar a:hover,.sidebar a:focus{background:var(--accent)}.sidebar a span{color:var(--teal);font-size:11px;margin-right:9px}.sidebar a small{display:block;color:var(--muted);font-size:11px;margin-left:25px}.hero{background:#e4eeeb;padding:clamp(36px,6vw,82px) clamp(24px,6vw,92px) 50px;border-bottom:1px solid var(--line)}h1,h2,h3{line-height:1.16}h1,h2{font-family:'Source Serif 4','Noto Serif TC',serif}h1{font-size:clamp(46px,6vw,88px);letter-spacing:-.035em;margin:20px 0 16px}h1 span{display:block;font:400 clamp(22px,2.5vw,32px) 'DM Sans','Microsoft JhengHei',sans-serif;letter-spacing:0;color:var(--teal);margin-top:8px}.hero-copy{max-width:740px;font:clamp(19px,2vw,23px)/1.5 'Source Serif 4',serif;margin:0}.hero-meta{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}.hero-meta span{border-top:1px solid #94b8b5;padding-top:8px;font-size:12px;font-weight:700;color:var(--teal);min-width:150px}.article-stack{padding:20px clamp(18px,6vw,90px)}.topic{max-width:900px;margin:0 auto;padding:65px 0 70px;border-bottom:1px solid var(--line);scroll-margin-top:20px}.topic-kicker{display:flex;justify-content:space-between;color:var(--teal);font-size:12px;font-weight:700;letter-spacing:.13em;text-transform:uppercase}.topic h2{font-size:clamp(31px,3vw,46px);letter-spacing:-.025em;margin:18px 0 0}.zh-title{color:var(--teal);font-size:16px;margin:5px 0 24px}.lead{font:20px/1.7 'Source Serif 4','Microsoft JhengHei',serif;max-width:810px;margin:0 0 28px}.topic h3{font-size:13px;letter-spacing:.13em;text-transform:uppercase;color:var(--teal);margin:30px 0 12px}.evidence-list{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.evidence-list li{background:#fff;border:1px solid var(--line);border-left:3px solid var(--teal);padding:16px 18px;font-size:15px;line-height:1.55}.term{white-space:normal}.term [lang]{color:var(--teal);font-size:.9em}.source-line{font-size:12px;color:var(--muted);margin-top:26px}.supplement{border-left:4px solid var(--teal);padding-left:26px}.supplement .topic-kicker span:first-child{background:var(--teal);color:white;padding:3px 8px}.diagram{background:white;border:1px solid var(--line);padding:14px;margin:22px 0}.diagram img{display:block;width:100%;max-height:360px;object-fit:contain}.diagram figcaption{text-align:right;font-size:11px;color:var(--muted)}.references{max-width:900px;margin:0 auto;padding:50px 0 90px}.references h2{font-size:35px}.references p{max-width:780px}.layout main{min-width:0}footer{background:var(--ink);color:white;padding:24px 6vw;font-size:12px}footer a{color:#b9dedd}@media(max-width:900px){.layout{display:block}.sidebar{position:static;max-height:none;border:0;padding:15px 20px;border-bottom:1px solid var(--line)}.sidebar nav{display:flex;flex-direction:row;overflow:auto;gap:4px}.sidebar a{flex:0 0 160px}.sidebar a small{margin-left:0}.nav-label{margin:0 0 5px}.references{padding:40px 22px 70px}}@media(max-width:650px){body{font-size:16px}.masthead{height:auto;padding:14px 18px;align-items:flex-start}.deck-link{white-space:normal;text-align:center;line-height:1.2}.hero{padding:38px 22px}.article-stack{padding:0 21px}.topic{padding:46px 0}.evidence-list{grid-template-columns:1fr}.lead{font-size:18px}.supplement{padding-left:16px}.hero-meta span{min-width:110px}}@media print{.masthead,.sidebar,.deck-link,footer{display:none}.layout{display:block}.hero{background:white}.topic{break-inside:avoid;padding:25px 0}.evidence-list li{border:1px solid #ccc}.references{padding:20px 0}}'''

ANATOMY = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 360" role="img"><rect width="850" height="360" fill="#f5faf9"/><g stroke="#274e58" stroke-width="17" fill="none" stroke-linecap="round"><path d="M424 38 L424 160"/><path d="M424 160 Q402 184 387 216 L355 330"/><path d="M425 160 Q450 187 468 215 L505 330"/></g><g fill="#1d6a70"><circle cx="424" cy="164" r="18"/><circle cx="392" cy="207" r="11"/><circle cx="457" cy="207" r="11"/></g><g stroke="#b75d49" stroke-width="7" fill="none"><path d="M391 139 Q351 174 389 220"/></g><g fill="#192b34" font-family="Arial,sans-serif" font-size="18"><text x="455" y="67">Humerus · 肱骨</text><text x="510" y="290">Radius · 橈骨</text><text x="222" y="292">Ulna · 尺骨</text><text x="105" y="133">UCL · 尺側副韌帶</text><text x="105" y="160">medial / inner side</text></g><g stroke="#6e8e91" stroke-width="2"><path d="M310 139 L384 177"/><path d="M480 275 L470 258"/><path d="M337 275 L367 259"/></g></svg>'''
UCL = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 360" role="img"><rect width="850" height="360" fill="#f5faf9"/><g stroke="#274e58" stroke-width="26" fill="none" stroke-linecap="round"><path d="M480 45 L456 160"/><path d="M447 202 L380 315"/><path d="M480 210 L530 315"/></g><circle cx="455" cy="178" r="30" fill="#d1dfde" stroke="#274e58" stroke-width="5"/><path d="M407 144 C359 178 365 227 401 246" fill="none" stroke="#bb664c" stroke-width="9"/><circle cx="408" cy="145" r="8" fill="#bb664c"/><circle cx="399" cy="246" r="8" fill="#bb664c"/><g fill="#192b34" font-family="Arial,sans-serif" font-size="18"><text x="495" y="80">Humerus · 肱骨</text><text x="545" y="300">Radius · 橈骨</text><text x="255" y="300">Ulna · 尺骨</text><text x="86" y="115">Tendon graft · 肌腱移植物</text><text x="86" y="143">reconstructs the UCL</text></g><path d="M290 146 L392 169" stroke="#6e8e91" stroke-width="2"/></svg>'''


def box(slide, x, y, w, h, fill):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb = fill; shape.line.fill.background()
    return shape


def text(slide, value, x, y, w, h, size=18, color=INK, bold=False, font="Aptos", margin=0):
    sh = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.text = value; p.font.name = font; p.font.size = Pt(size); p.font.bold = bold; p.font.color.rgb = color
    return sh


def build_deck():
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    cover = prs.slides.add_slide(prs.slide_layouts[6]); box(cover,0,0,13.333,7.5,PAPER);box(cover,0,0,.18,7.5,TEAL)
    text(cover,"SPORTS HEALTH  /  CHAPTER 23",.8,.72,9,.4,14,TEAL,True)
    text(cover,"The Elbow",.8,1.65,11,1.0,52,INK,False,"Georgia")
    text(cover,"手肘：解剖、評估、傷害與復健",.84,2.78,11,.65,24,TEAL,False,"Microsoft JhengHei")
    text(cover,"A detailed textbook-led classroom report",.84,4.15,10,.45,23,INK)
    text(cover,"English with Traditional Chinese terminology · two clinical supplements at the end",.84,4.65,10,.85,18,MUTED)
    text(cover,"Source: supplied textbook, Chapter 23, pp. 645–663",.84,6.7,11,.3,12,MUTED)
    for i,s in enumerate(SECTIONS,1):
        slide=prs.slides.add_slide(prs.slide_layouts[6]);box(slide,0,0,13.333,7.5,PAPER);box(slide,0,0,.12,7.5,TEAL)
        text(slide,s['chapter'].upper(),.65,.34,8,.28,11,TEAL,True)
        text(slide,f"{i:02d} / {len(SECTIONS):02d}",11.6,.34,1.1,.28,11,MUTED,True)
        text(slide,s['title'],.65,.85,12.0,.65,32,INK,False,"Georgia")
        text(slide,s['zh'],.68,1.55,11,.4,17,TEAL,False,"Microsoft JhengHei")
        # Four substantial, readable points. The long explanation is also visible below them.
        for j,point in enumerate(s['points']):
            y=2.14+j*.88
            box(slide,.69,y+.11,.08,.08,TEAL)
            text(slide,point,.93,y,11.65,.79,17,INK)
        box(slide,.66,5.83,12.02,.015,RGBColor(211,224,222))
        detail=s['detail']
        text(slide,detail,.68,5.99,11.95,1.0,13,MUTED)
        text(slide,s['source'],.68,7.18,11.7,.18,10,TEAL,True)
        try:
            slide.notes_slide.notes_text_frame.text = s['detail'] + "\n\n" + s['source']
        except Exception:
            pass
    # A full-size diagram accompanies the supplement so the surgery is visible in class.
    png = ROOT / 'ucl-reconstruction.png'
    diagram=fitz.open(stream=UCL.encode('utf-8'),filetype='svg')
    diagram[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(str(png))
    slide=prs.slides.add_slide(prs.slide_layouts[6]);box(slide,0,0,13.333,7.5,PAPER);box(slide,0,0,.12,7.5,TEAL)
    text(slide,'05 / SUPPLEMENT',.65,.34,8,.28,11,TEAL,True)
    text(slide,'Tommy John: reconstruction concept',.65,.86,12,.65,31,INK,False,'Georgia')
    text(slide,'尺側副韌帶重建示意圖',.68,1.55,11,.4,17,TEAL,False,'Microsoft JhengHei')
    slide.shapes.add_picture(str(png), Inches(.82), Inches(2.08), width=Inches(11.5), height=Inches(4.27))
    text(slide,'A tendon graft replaces the injured UCL on the inner elbow. Diagram is simplified and not a surgical guide.',.68,6.48,11.9,.48,15,MUTED)
    text(slide,'Supplement · Johns Hopkins Medicine',.68,7.18,11.7,.18,10,TEAL,True)
    slide.notes_slide.notes_text_frame.text = SECTIONS[-1]['detail'] + '\n\n' + HOPKINS_TJ
    path=ROOT/DECK_NAME;prs.save(path);return path


def main():
    ROOT.joinpath('index.html').write_text(build_html(),encoding='utf-8')
    ROOT.joinpath('styles.css').write_text(CSS,encoding='utf-8')
    ROOT.joinpath('elbow-anatomy.svg').write_text(ANATOMY,encoding='utf-8')
    ROOT.joinpath('ucl-reconstruction.svg').write_text(UCL,encoding='utf-8')
    deck=build_deck()
    PUBLISH.mkdir(exist_ok=True)
    for name in ('index.html','styles.css','elbow-anatomy.svg','ucl-reconstruction.svg',DECK_NAME):
        shutil.copy2(ROOT/name,PUBLISH/name)
    PUBLISH.joinpath('README.md').write_text(
        '# The Elbow — Chapter 23\n\nA semantic, responsive classroom report and matching editable PowerPoint. '
        'The first 15 sections summarize the supplied textbook; cubital tunnel syndrome and Tommy John surgery are clearly marked supplements.\n\n'
        'Build from the shared source with `python elbow-classroom-site/build_v2.py`.\n',encoding='utf-8')
    print(f'Built {len(SECTIONS)} report sections and {len(SECTIONS)+2} editable slides: {deck}')


if __name__=='__main__': main()

