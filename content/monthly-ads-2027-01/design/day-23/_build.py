"""Build day 23 carousel cards (card-01.html .. card-08.html) from one list.
Run from anywhere: python3 -I design/day-23/_build.py  (files starting with _ are skipped by the renderer's batch mode).
No price, nothing electrical, no gas. Checks are things the reader looks at at home; no promise beyond the scope-first line."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
N = 8

HEAD = """<!doctype html>
<!-- Day 23 carousel, card {n} of 8: {what}. Source for card-{nn}.png. Built by _build.py; edit there.
     No price, no offer, nothing electrical or gas. -->
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="1080x1350">
<link rel="stylesheet" href="../_render/templates/brand.css"><link rel="stylesheet" href="_carousel.css"></head>
<body><div class="tw-canvas ar">
"""
TAIL = "</div></body></html>\n"

BOOKMARK = '<svg viewBox="0 0 26 32" aria-hidden="true"><path d="M3 3 H23 V29 L13 21 L3 29 Z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/></svg>'
SHARE = '<svg viewBox="0 0 30 34" aria-hidden="true"><path d="M4 30 L26 17 L4 4 L8 17 Z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><path d="M8 17 H18" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/></svg>'

ICONS = {
    # split AC on the wall, air lines below
    "ac": """<rect x="26" y="52" width="188" height="78" rx="18" fill="#FFFFFF" stroke="#14385C" stroke-width="10"/>
      <path d="M48 108 H192" stroke="#14385C" stroke-width="8" stroke-linecap="round"/>
      <circle cx="186" cy="76" r="7" fill="#DB5224"/>
      <path d="M70 154 c-8 14 8 22 0 36 M120 154 c-8 14 8 22 0 36 M170 154 c-8 14 8 22 0 36" fill="none" stroke="#DB5224" stroke-width="8" stroke-linecap="round"/>""",
    # kitchen mixer over a sink, one drop
    "mixer": """<path d="M96 120 V70 a28 28 0 0 1 56 0 V84" fill="none" stroke="#14385C" stroke-width="12" stroke-linecap="round"/>
      <rect x="80" y="112" width="34" height="22" rx="6" fill="#14385C"/>
      <path d="M62 112 H86" stroke="#14385C" stroke-width="10" stroke-linecap="round"/>
      <path d="M152 96 c0 0 -9 11 -9 17 a9 9 0 0 0 18 0 c0 -6 -9 -17 -9 -17 Z" fill="#DB5224"/>
      <path d="M30 140 H210 V156 a40 40 0 0 1 -40 40 H70 a40 40 0 0 1 -40 -40 Z" fill="#FFFFFF" stroke="#14385C" stroke-width="10" stroke-linejoin="round"/>
      <path d="M120 196 V222" stroke="#14385C" stroke-width="10" stroke-linecap="round"/>""",
    # shattaf: hand sprayer, hose and wall valve
    "shattaf": """<rect x="150" y="40" width="44" height="40" rx="10" fill="#14385C"/>
      <path d="M172 80 C172 160 70 150 70 104" fill="none" stroke="#14385C" stroke-width="9" stroke-linecap="round"/>
      <g transform="rotate(-28 70 96)"><rect x="54" y="56" width="32" height="74" rx="14" fill="#FFFFFF" stroke="#14385C" stroke-width="9"/>
      <rect x="60" y="44" width="20" height="18" rx="5" fill="#DB5224"/></g>
      <path d="M44 168 l-8 14 M70 176 l-2 16 M96 172 l4 15" stroke="#DB5224" stroke-width="7" stroke-linecap="round"/>
      <path d="M30 214 H210" stroke="#D5DEE8" stroke-width="8" stroke-linecap="round"/>""",
    # door with lever handle and two hinges
    "door": """<rect x="62" y="22" width="116" height="196" rx="8" fill="#FFFFFF" stroke="#14385C" stroke-width="10"/>
      <rect x="54" y="50" width="16" height="30" rx="4" fill="#DB5224"/><rect x="54" y="160" width="16" height="30" rx="4" fill="#DB5224"/>
      <path d="M154 118 H126" stroke="#14385C" stroke-width="12" stroke-linecap="round"/>
      <circle cx="154" cy="118" r="10" fill="#14385C"/>
      <path d="M196 40 a24 24 0 0 1 0 34 M206 30 a38 38 0 0 1 0 54" fill="none" stroke="#DB5224" stroke-width="6" stroke-linecap="round"/>""",
    # wall with a hairline crack and a paint roller
    "wall": """<rect x="24" y="30" width="192" height="180" rx="14" fill="#FFFFFF" stroke="#D5DEE8" stroke-width="8"/>
      <path d="M64 56 l14 22 l-10 18 l16 24 l-8 16" fill="none" stroke="#14385C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="110" y="70" width="86" height="40" rx="12" fill="#DB5224"/>
      <path d="M196 90 H210 V136 H152 V160" fill="none" stroke="#14385C" stroke-width="9" stroke-linejoin="round"/>
      <rect x="142" y="158" width="20" height="50" rx="8" fill="#14385C"/>
      <path d="M110 120 H196" stroke="#DB5224" stroke-width="8" stroke-linecap="round" opacity=".45"/>""",
    # marble tiles with a shine, a window
    "marble": """<path d="M20 176 L120 136 L220 176 L120 216 Z" fill="#FFFFFF" stroke="#14385C" stroke-width="8" stroke-linejoin="round"/>
      <path d="M70 156 L170 196 M170 156 L70 196" stroke="#D5DEE8" stroke-width="6"/>
      <rect x="62" y="22" width="116" height="92" rx="8" fill="#FFFFFF" stroke="#14385C" stroke-width="9"/>
      <path d="M120 22 V114 M62 68 H178" stroke="#14385C" stroke-width="7"/>
      <path d="M190 40 v26 M177 53 h26" stroke="#DB5224" stroke-width="7" stroke-linecap="round"/>
      <path d="M132 160 v20 M122 170 h20" stroke="#DB5224" stroke-width="6" stroke-linecap="round"/>""",
}

ITEMS = [
    ("ac", "مكيفات المجلس", ["شغّله ربع ساعة: يبرد زين؟", "فيه ريحة أو غبار لما يشتغل؟", "يقطّر موية من الوحدة؟"],
     "ننظّف المكيفات السبليت الجدارية ونفحصها."),
    ("mixer", "خلاط المطبخ<br>والمغسلة", ["الخلاط ينقّط وهو مسكّر؟", "فيه رطوبة أو موية تحت المغسلة؟", "الليّات تحت المغسلة ناشفة؟"],
     "نشوف الخلاط والتسريب الظاهر تحت المغسلة."),
    ("shattaf", "الحمامات<br>والشطاف", ["الشطاف أو ليّه يسرّب؟", "الخلاطات والدش تنقّط؟", "السيفون يعبّي وما يوقف؟"],
     "نشوف الشطاف والخلاطات والدش والسيفون."),
    ("door", "مفصلات الأبواب<br>ومقابضها", ["الباب يزيّق أو يحك بالأرض؟", "المقبض رخو أو يعلّق؟", "الباب يتسكّر زين؟"],
     "نضبط مفصلات الأبواب ومقابضها."),
    ("wall", "لمسات<br>الجدران", ["فيه شقوق خفيفة بالدهان؟", "خدوش أو آثار من الأثاث؟", "زوايا تقشّر دهانها؟"],
     "نلمّس الدهان قريب من لونك قدر الإمكان."),
    ("marble", "الرخام<br>والزجاج", ["الرخام باهت أو فيه بقع؟", "الزجاج عليه غبار وآثار مطر؟", "زوايا الأرضية فيها أوساخ؟"],
     "نجلي ونلمّع حسب نوع الأرضية، وننظّف الزجاج."),
]


def prog(cur, all_done=False):
    out = []
    for i in range(1, 7):
        cls = "done" if all_done or i < cur else ("now" if i == cur else "")
        out.append(f'<b class="{cls}"></b>' if cls else "<b></b>")
    return '<div class="prog">' + "".join(out) + "</div>"


def ar(n):
    return str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))


def foot(cur, dark=False, all_done=False):
    logo = '<img class="logo mono" src="{{BRAND}}/towering-logo-on-navy.png" alt="">' if dark else \
           '<img class="logo" src="{{BRAND}}/towering-logo-color-cropped.png" alt="">'
    return (f'  <footer class="foot"><div class="r">{prog(cur, all_done)}<span class="save">{BOOKMARK}احفظها</span></div>{logo}</footer>\n')


def item_card(i, key, title, checks, note):
    n = i + 1
    lis = "".join(f"<li><i></i><span>{c}</span></li>" for c in checks)
    return (HEAD.format(n=n, nn=f"{n:02d}", what=f"checklist item {i} of 6") +
            '<div class="card mist">\n  <div class="board"></div><div class="sheet"></div><div class="clip"></div>\n'
            '  <div class="in">\n'
            f'    <header class="top"><span class="kicker">قائمة قبل رمضان</span><span class="count">{ar(n)} من ٨</span></header>\n'
            f'    <div class="head"><div class="t"><span class="no">{ar(i)} من ٦</span><h1 data-fit>{title}</h1></div>'
            f'<div class="icon"><svg viewBox="0 0 240 240" aria-hidden="true">{ICONS[key]}</svg></div></div>\n'
            '    <div class="rule"></div>\n'
            f'    <ul class="checks">{lis}</ul>\n'
            f'    <p class="note"><b>يبي له فني؟</b> {note}<br>صوّره وأرسله لنا واتساب.</p>\n'
            '  </div>\n' + foot(i) + '</div>\n' + TAIL)


COVER_ART = """<svg viewBox="0 0 400 400" aria-hidden="true">
      
      <rect x="70" y="80" width="230" height="290" rx="26" fill="#1E4A75"/>
      <rect x="88" y="104" width="194" height="250" rx="16" fill="#FFFFFF"/>
      <rect x="135" y="64" width="100" height="40" rx="12" fill="#0C2440"/>
      <g>
        <rect x="108" y="140" width="34" height="34" rx="8" fill="#14385C"/><path d="M116 157 l7 7 l13 -14" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="156" y="149" width="104" height="14" rx="7" fill="#14385C" opacity=".85"/>
        <rect x="108" y="196" width="34" height="34" rx="8" fill="#14385C"/><path d="M116 213 l7 7 l13 -14" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="156" y="205" width="84" height="14" rx="7" fill="#14385C" opacity=".85"/>
        <rect x="108" y="252" width="34" height="34" rx="8" fill="none" stroke="#DB5224" stroke-width="6"/>
        <rect x="156" y="261" width="96" height="14" rx="7" fill="#14385C" opacity=".35"/>
        <rect x="108" y="306" width="34" height="34" rx="8" fill="none" stroke="#14385C" stroke-width="5" opacity=".35"/>
        <rect x="156" y="315" width="70" height="14" rx="7" fill="#14385C" opacity=".2"/>
      </g>
      <defs><mask id="cres"><rect width="400" height="400" fill="#fff"/><circle cx="376" cy="76" r="44" fill="#000"/></mask></defs>
      <circle cx="350" cy="96" r="46" fill="#DB5224" mask="url(#cres)"/>
      <path d="M362 176 l5 12 l12 5 l-12 5 l-5 12 l-5 -12 l-12 -5 l12 -5 Z" fill="#F3B79F"/>
    </svg>"""

CLOSE_ART = """<svg viewBox="0 0 400 400" aria-hidden="true">
      <circle cx="200" cy="200" r="170" fill="#DB5224"/>
      <path d="M200 92 C134 92 86 134 86 190 c0 27 11 51 31 69 l-12 48 l52 -22 c14 5 28 7 43 7 c66 0 114 -44 114 -102 S266 92 200 92 Z" fill="#FFFFFF"/>
      <g>
        <rect x="140" y="140" width="30" height="30" rx="7" fill="#14385C"/><path d="M147 155 l6 6 l11 -12" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="182" y="148" width="86" height="13" rx="6.5" fill="#14385C" opacity=".8"/>
        <rect x="140" y="188" width="30" height="30" rx="7" fill="#14385C"/><path d="M147 203 l6 6 l11 -12" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="182" y="196" width="70" height="13" rx="6.5" fill="#14385C" opacity=".8"/>
        <rect x="140" y="236" width="30" height="30" rx="7" fill="#14385C"/><path d="M147 251 l6 6 l11 -12" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="182" y="244" width="78" height="13" rx="6.5" fill="#14385C" opacity=".8"/>
      </g>
    </svg>"""


def cover():
    return (HEAD.format(n=1, nn="01", what="cover") +
            '<div class="card dark">\n  <div class="wrap">\n'
            '    <header class="top"><span class="kicker">قبل رمضان</span><span class="count">١ من ٨</span></header>\n'
            f'    <div class="art">{COVER_ART}</div>\n'
            '    <div class="big">\n'
            '      <h1 data-fit>قائمة تجهيز البيت<br><em>قبل رمضان</em></h1>\n'
            '      <p class="lead">٦ أشياء تشيّكها بنفسك قبل العزايم،<br>وتعرف وش منها يبي له فني.</p>\n'
            f'      <div class="chips"><span class="chip">{BOOKMARK}احفظها</span><span class="chip">{SHARE}وأرسلها لأهلك</span></div>\n'
            '    </div>\n  </div>\n' + foot(0, dark=True).replace('<span class="save">' + BOOKMARK + 'احفظها</span>', '<span class="save">اسحب</span>') + '</div>\n' + TAIL)


def closing():
    return (HEAD.format(n=8, nn="08", what="closing CTA") +
            '<div class="card dark">\n  <div class="wrap">\n'
            '    <header class="top"><span class="kicker">خلصت القائمة؟</span><span class="count">٨ من ٨</span></header>\n'
            f'    <div class="art">{CLOSE_ART}</div>\n'
            '    <div class="big">\n'
            '      <h1 data-fit>احفظها، وأرسل لنا<br><em>اللي يبي له فني.</em></h1>\n'
            '      <p class="fine">صوّره وأرسله مع اسم حيّك،<br>ونتفق على الشغل وسعره قبل نبدأ.</p>\n'
            '      <span class="cta">راسلنا واتساب <small>· نرد عربي و<span class="en">English</span></small></span>\n'
            '    </div>\n  </div>\n' + foot(7, dark=True, all_done=True).replace('احفظها</span>', 'داخل مدينة الرياض</span>').replace(BOOKMARK, '') + '</div>\n' + TAIL)


def main():
    (HERE / "card-01.html").write_text(cover(), encoding="utf-8")
    for i, it in enumerate(ITEMS, start=1):
        (HERE / f"card-{i + 1:02d}.html").write_text(item_card(i, *it), encoding="utf-8")
    (HERE / "card-08.html").write_text(closing(), encoding="utf-8")


if __name__ == "__main__":
    main()
