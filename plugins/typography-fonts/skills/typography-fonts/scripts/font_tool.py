#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Arabic font toolkit for the bundled open-licensed (OFL) fonts.

  python3 font_tool.py list
  python3 font_tool.py specimen out.pdf [--text "نص تجريبي"] [--only Cairo,Amiri]
  python3 font_tool.py webkit OUT_DIR [--only Cairo,Tajawal]   # fonts + fonts.css for a web page
  python3 font_tool.py install [--only ...]                    # copy into ~/.fonts (matplotlib, PDF, docx rendering here)

Needs (specimen only): pip install weasyprint pypdf
"""
import argparse, html, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))

# family -> (files {weight: file}, category, best use)
CATALOG = {
    "Cairo":               ({"200 1000": "Cairo-Variable.ttf"}, "حديث هندسي", "واجهات، عناوين جريئة، شعارات نصية"),
    "Tajawal":             ({"400": "Tajawal-Regular.ttf", "700": "Tajawal-Bold.ttf"}, "حديث نظيف", "نصوص الواجهات والعروض والتطبيقات"),
    "IBM Plex Sans Arabic": ({"400": "IBMPlexSansArabic-Regular.ttf", "700": "IBMPlexSansArabic-Bold.ttf"}, "حديث تقني", "لوحات البيانات، المنتجات التقنية، النص الطويل"),
    "Readex Pro":          ({"160 700": "ReadexPro-Variable.ttf"}, "حديث متوازن", "عناوين المنتجات الرقمية والهويات الحديثة"),
    "Almarai":             ({"400": "Almarai-Regular.ttf", "700": "Almarai-Bold.ttf"}, "حديث ودود", "تطبيقات الجوال والمحتوى العام"),
    "Noto Naskh Arabic":   ({"400 700": "NotoNaskhArabic-Variable.ttf"}, "نسخ كلاسيكي", "الكتب والمقالات والنص الطويل المقروء"),
    "Amiri":               ({"400": "Amiri-Regular.ttf", "700": "Amiri-Bold.ttf"}, "نسخ تحريري فاخر", "الكتب، الشهادات، الدعوات، العناوين الفاخرة"),
    "Markazi Text":        ({"400 700": "MarkaziText-Variable.ttf"}, "نسخ معاصر دافئ", "المقالات والمجلات والقراءة"),
    "Noto Kufi Arabic":    ({"100 900": "NotoKufiArabic-Variable.ttf"}, "كوفي حديث", "الواجهات والعناوين واللافتات"),
    "Reem Kufi":           ({"400 700": "ReemKufi-Variable.ttf"}, "كوفي هندسي", "العناوين والشعارات والهويات التراثية المعاصرة"),
    "El Messiri":          ({"400 700": "ElMessiri-Variable.ttf"}, "عرض أنيق", "العناوين والمطاعم والضيافة"),
    "Changa":              ({"200 800": "Changa-Variable.ttf"}, "عرض مضغوط", "العناوين القوية والرياضة والفعاليات"),
    "Lalezar":             ({"400": "Lalezar-Regular.ttf"}, "عرض جريء", "الملصقات والعناوين الضخمة فقط"),
    "Aref Ruqaa":          ({"400": "ArefRuqaa-Regular.ttf"}, "رقعة تراثي", "العناوين القصيرة والمناسبات، لا للنص الطويل"),
    "Baloo Bhaijaan 2":    ({"400 800": "BalooBhaijaan2-Variable.ttf"}, "مستدير طفولي", "محتوى الأطفال والألعاب والتعليم المبكر"),
}
SAMPLE = "نصٌّ عربيٌّ جميلٌ يُقرأ بوضوح: ١٢٣٤٥ — 12345. صِف خُلُقَ خَودٍ كمِثلِ الشمسِ إذ بزغت."


def pick(only):
    if not only:
        return CATALOG
    names = [n.strip() for n in only.split(",")]
    bad = [n for n in names if n not in CATALOG]
    if bad:
        sys.exit(f"Unknown font(s): {bad}. Use: {list(CATALOG)}")
    return {n: CATALOG[n] for n in names}


def face_css(fam, files, url_prefix):
    out = []
    for w, f in files.items():
        out.append(f"@font-face{{font-family:'{fam}';src:url('{url_prefix}{f}') format('truetype');"
                   f"font-weight:{w};font-display:swap}}")
    return "\n".join(out)


def cmd_list(a):
    for fam, (files, cat, use) in pick(a.only).items():
        print(f"{fam:22} | {cat:16} | {use} | {', '.join(files.values())}")


def cmd_specimen(a):
    from weasyprint import HTML
    fams = pick(a.only)
    css = "\n".join(face_css(f, files, "file://" + FONTS + "/") for f, (files, _, _) in fams.items())
    css += """@page{size:A4;margin:16mm} body{direction:rtl;font-family:'Tajawal';color:#222}
    h1{font-size:22pt;margin:0 0 4mm} .f{border-bottom:1px solid #ddd;padding:4mm 0;page-break-inside:avoid}
    .m{font:9pt 'Tajawal';color:#777} .s1{font-size:30pt;line-height:1.35} .s2{font-size:16pt;line-height:1.7}
    .s3{font-size:11pt;line-height:1.8} .b{font-weight:700}"""
    txt = html.escape(a.text or SAMPLE)
    blocks = []
    for fam, (files, cat, use) in fams.items():
        bold = any(w.startswith("700") or " " in w for w in files)
        blocks.append(f"""<div class="f" style="font-family:'{fam}'"><div class="m">{html.escape(fam)} · {cat} · {use}</div>
        <div class="s1">{html.escape(fam)}: أبجد هوز</div><div class="s2">{txt}</div>
        {'<div class="s2 b">' + txt + '</div>' if bold else ''}<div class="s3">{txt} {txt}</div></div>""")
    doc = f"<html lang='ar' dir='rtl'><head><meta charset='utf-8'><style>{css}</style></head><body><h1>عينة الخطوط العربية</h1>{''.join(blocks)}</body></html>"
    HTML(string=doc).write_pdf(a.out)
    print("OK specimen:", a.out, "| fonts:", len(fams))


def cmd_webkit(a):
    os.makedirs(os.path.join(a.out, "fonts"), exist_ok=True)
    fams = pick(a.only)
    for _, (files, _, _) in fams.items():
        for f in files.values():
            shutil.copy(os.path.join(FONTS, f), os.path.join(a.out, "fonts", f))
    shutil.copytree(os.path.join(FONTS, "licenses"), os.path.join(a.out, "fonts", "licenses"), dirs_exist_ok=True)
    css = "\n".join(face_css(f, files, "fonts/") for f, (files, _, _) in fams.items())
    open(os.path.join(a.out, "fonts.css"), "w", encoding="utf-8").write(css + "\n")
    print("OK webkit:", a.out, "| add: <link rel='stylesheet' href='fonts.css'>")


def cmd_install(a):
    dst = os.path.expanduser("~/.fonts"); os.makedirs(dst, exist_ok=True)
    for _, (files, _, _) in pick(a.only).items():
        for f in files.values():
            shutil.copy(os.path.join(FONTS, f), dst)
    subprocess.run(["fc-cache", "-f"], check=False, capture_output=True)
    try:
        import matplotlib.font_manager as fm
        for f in os.listdir(dst):
            if f.endswith(".ttf"):
                fm.fontManager.addfont(os.path.join(dst, f))
    except Exception:
        pass
    print("OK installed into", dst)


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("list"); p.add_argument("--only"); p.set_defaults(fn=cmd_list)
    p = sp.add_parser("specimen"); p.add_argument("out"); p.add_argument("--text"); p.add_argument("--only"); p.set_defaults(fn=cmd_specimen)
    p = sp.add_parser("webkit"); p.add_argument("out"); p.add_argument("--only"); p.set_defaults(fn=cmd_webkit)
    p = sp.add_parser("install"); p.add_argument("--only"); p.set_defaults(fn=cmd_install)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
