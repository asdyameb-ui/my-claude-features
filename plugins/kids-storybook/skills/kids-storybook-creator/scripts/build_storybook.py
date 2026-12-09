#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a print-ready Arabic (RTL) children's picture book as an A5 portrait PDF.

Usage:
  python3 build_storybook.py book.json out.pdf [--bleed 3] [--preview DIR]

book.json:
{
  "title": "...", "subtitle": "...", "author": "...",
  "theme": {"accent": "#E8A87C", "paper": "#FFF9F0", "text": "#3B2F2F"},   (optional)
  "pages": [
    {"type": "cover", "image": "img/cover.svg"},
    {"type": "story", "image": "img/p01.svg", "text": "..."},
    {"type": "text",  "text": "..."},                 (text-only page, e.g. dedication)
    {"type": "end",   "image": "img/end.svg", "text": "..."}
  ]
}
Images may be SVG, PNG or JPG. Paths are relative to book.json.
Text is never drawn inside images: it is typeset here, so Arabic spelling stays exact.

Needs: pip install weasyprint pypdf pypdfium2  (pypdfium2 only for --preview)
"""
import argparse, html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
A5_W, A5_H = 148.0, 210.0  # mm

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def esc(t):
    return html.escape(t or "").replace("\n", "<br/>")


def build_html(book, base, bleed):
    th = {"accent": "#E8A87C", "paper": "#FFF9F0", "text": "#3B2F2F", "soft": "#FBEFE3"}
    th.update(book.get("theme", {}))
    W, H = A5_W + 2 * bleed, A5_H + 2 * bleed
    safe = bleed + 10  # 10 mm safe margin inside trim
    font = lambda f: "file://" + os.path.join(FONTS, f)
    css = f"""
@font-face {{ font-family: Body; src: url('{font("Tajawal-Medium.ttf")}'); font-weight: 400; }}
@font-face {{ font-family: Body; src: url('{font("Tajawal-Bold.ttf")}'); font-weight: 700; }}
@font-face {{ font-family: Title; src: url('{font("BalooBhaijaan2.ttf")}'); }}
@page {{ size: {W}mm {H}mm; margin: 0; }}
* {{ box-sizing: border-box; }}
html {{ direction: rtl; }}
body {{ margin: 0; font-family: Body, sans-serif; color: {th['text']}; }}
.page {{ width: {W}mm; height: {H}mm; position: relative; overflow: hidden;
        page-break-after: always; background: {th['paper']}; }}
.page:last-child {{ page-break-after: auto; }}
.fill {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
.cover-band {{ position: absolute; left: {safe}mm; right: {safe}mm; top: {safe + 4}mm;
        background: rgba(255,255,255,.88); border-radius: 8mm; padding: 6mm 6mm 5mm; text-align: center; }}
.cover-band h1 {{ font-family: Title, Body; font-size: 30pt; line-height: 1.25; margin: 0; color: {th['text']}; }}
.cover-band .sub {{ font-size: 13pt; margin-top: 2mm; }}
.cover-author {{ position: absolute; left: {safe}mm; right: {safe}mm; bottom: {safe}mm; text-align: center;
        font-size: 12pt; font-weight: 700; background: rgba(255,255,255,.85); border-radius: 5mm; padding: 2mm; }}
.art {{ position: absolute; left: {safe}mm; right: {safe}mm; top: {safe}mm; height: {H * 0.56}mm;
        border-radius: 7mm; overflow: hidden; background: {th['soft']}; }}
.art img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.txt {{ position: absolute; left: {safe}mm; right: {safe}mm; top: {safe + H * 0.56 + 5}mm; bottom: {safe + 6}mm;
        display: table; width: {A5_W + 2 * bleed - 2 * safe}mm; }}
.txt .cell {{ display: table-cell; vertical-align: middle; text-align: center; }}
.txt p {{ margin: 0; font-size: 16pt; line-height: 1.9; }}
.txt.small p {{ font-size: 14pt; }}
.textonly {{ position: absolute; left: {safe}mm; right: {safe}mm; top: {safe}mm; bottom: {safe + 4}mm;
        border: 1.2mm dashed {th['accent']}; border-radius: 8mm; }}
.textonly .cell {{ position: absolute; left: 8mm; right: 8mm; top: 50%; transform: translateY(-50%); text-align: center; }}
.textonly p {{ font-size: 17pt; line-height: 1.9; margin: 0; }}
.num {{ position: absolute; bottom: {bleed + 3}mm; left: 0; right: 0; text-align: center;
        font-size: 10pt; color: {th['accent']}; font-weight: 700; }}
"""
    out = [f"<!DOCTYPE html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><style>{css}</style></head><body>"]
    n = 0
    for pg in book["pages"]:
        t = pg.get("type", "story")
        img = pg.get("image")
        src = "file://" + os.path.abspath(os.path.join(base, img)) if img else None
        if src and not os.path.exists(src[7:]):
            sys.exit(f"Missing image: {img}")
        if t == "cover":
            out.append(f"<section class='page'>{f'<img class=fill src={src!r}/>' if src else ''}"
                       f"<div class='cover-band'><h1>{esc(book['title'])}</h1>"
                       f"{'<div class=sub>' + esc(book.get('subtitle')) + '</div>' if book.get('subtitle') else ''}</div>"
                       f"{'<div class=cover-author>' + esc(book.get('author')) + '</div>' if book.get('author') else ''}</section>")
            continue
        n += 1
        num = f"<div class='num'>{str(n + 1).translate(AR_DIGITS)}</div>"
        if t == "text" or not src:
            out.append(f"<section class='page'><div class='textonly'><div class='cell'><p>{esc(pg.get('text'))}</p></div></div>{num}</section>")
        else:
            small = " small" if len(pg.get("text", "")) > 260 else ""
            out.append(f"<section class='page'><div class='art'><img src={src!r}/></div>"
                       f"<div class='txt{small}'><div class='cell'><p>{esc(pg.get('text'))}</p></div></div>{num}</section>")
    out.append("</body></html>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book"); ap.add_argument("out")
    ap.add_argument("--bleed", type=float, default=0.0, help="bleed in mm (use 3 for print shops)")
    ap.add_argument("--preview", help="folder to write PNG previews of every page")
    a = ap.parse_args()
    from weasyprint import HTML
    book = json.load(open(a.book, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(a.book))
    doc = build_html(book, base, a.bleed)
    open(os.path.splitext(a.out)[0] + ".html", "w", encoding="utf-8").write(doc)
    HTML(string=doc, base_url=base).write_pdf(a.out)

    from pypdf import PdfReader
    r = PdfReader(a.out)
    w = float(r.pages[0].mediabox.width) * 25.4 / 72
    h = float(r.pages[0].mediabox.height) * 25.4 / 72
    print(f"OK: {a.out} | pages={len(r.pages)} | size={w:.1f}x{h:.1f} mm | bleed={a.bleed} mm")
    if not 20 <= len(r.pages) <= 24:
        print("WARNING: page count is outside 20-24")
    if a.preview:
        import pypdfium2 as pdfium
        os.makedirs(a.preview, exist_ok=True)
        pdf = pdfium.PdfDocument(a.out)
        for i in range(len(pdf)):
            pdf[i].render(scale=1.2).to_pil().save(os.path.join(a.preview, f"page-{i + 1:02d}.png"))
        print(f"previews: {a.preview}")


if __name__ == "__main__":
    main()
