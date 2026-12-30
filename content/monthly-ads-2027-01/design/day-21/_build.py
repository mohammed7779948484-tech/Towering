"""Builds the day-21 expat-friendly story set (1080x1920): 3 frames, Arabic with one short English line each (R8).
Two versions of every frame: story-N-*.html (Instagram/Snapchat, link-sticker band under the CTA) and
wa-N-*.html (WhatsApp Status: no link sticker there, so the WhatsApp number is printed instead).
Run: python3 -I design/day-21/_build.py
then: node design/_render/render.mjs --batch design/day-21 --strict --guides
Safe zone: top 220, bottom 420, left 60, right 150. No price (R7), no 249 (visits end 21 Jan), nothing electrical (R5),
no report promise (photo reports not confirmed for one-off jobs), no warranty, speed or 'best' claim."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import icons as I

CSS = """
.tw-canvas{background:radial-gradient(1200px 900px at 85% 8%, var(--navy-soft) 0%, var(--navy) 55%, var(--navy-deep) 100%);color:#fff}
.arc{position:absolute;width:900px;height:900px;left:-430px;bottom:-470px;border-radius:50%;border:56px solid var(--orange)}
.bars{position:absolute;inset:0}
.bars i{position:absolute;bottom:0;width:70px;background:rgba(255,255,255,.045);border-radius:10px 10px 0 0}
.safe{position:absolute;top:220px;bottom:420px;left:60px;right:150px;display:flex;flex-direction:column}
.head{display:flex;align-items:center;justify-content:space-between}
.logo{height:100px;width:auto}
.tag{font-weight:600;font-size:30px;color:rgba(255,255,255,.7)}
.steps{display:flex;gap:10px;align-items:center}
.steps i{display:block;width:16px;height:16px;border-radius:8px;background:rgba(255,255,255,.25)}
.steps i.on{width:48px;background:var(--orange)}
.content{margin:auto 0;display:flex;flex-direction:column;gap:30px}

.pill{align-self:flex-start;display:inline-flex;align-items:center;padding:14px 30px;border-radius:999px;background:var(--orange);color:#fff;font-weight:600;font-size:32px;line-height:1.2}
h1{margin:0;font-weight:700;font-size:96px;line-height:1.3;max-height:380px;text-wrap:balance}
h1 em{font-style:normal;color:var(--orange)}
.sub{margin:0;font-weight:500;font-size:42px;line-height:1.55;color:rgba(255,255,255,.88);text-wrap:balance}
.enline{align-self:flex-start;display:flex;align-items:center;gap:16px;padding:16px 26px;border-radius:22px;background:rgba(255,255,255,.08);border:2px solid rgba(243,183,159,.5)}
.enline b{font-weight:700;font-size:26px;line-height:1.2;color:var(--navy);background:var(--orange-soft);border-radius:8px;padding:4px 10px}
.enline span{font-weight:500;font-size:40px;line-height:1.35;color:var(--orange-soft)}
.cta{align-self:flex-start;display:flex;align-items:center;gap:18px;font-weight:600;font-size:36px;line-height:1.3;margin-top:6px;padding:18px 32px;border-radius:999px;border:3px solid var(--orange);background:rgba(255,255,255,.06)}
.cta .dot{width:18px;height:18px;border-radius:50%;background:var(--orange);flex:none}
.cta.num{background:var(--orange);border-color:var(--orange)}
.cta.num .dot{background:#fff}
.band{height:150px;border:3px dashed rgba(255,255,255,.0)}
.small{font-weight:500;font-size:34px;line-height:1.3;color:rgba(255,255,255,.75)}
"""

def page(body):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="1080x1920">
<link rel="stylesheet" href="../_render/templates/brand.css"><style>{CSS}</style></head>
<body><div class="tw-canvas ar">
<div class="bars" data-allow-bleed><i style="right:180px;height:520px"></i><i style="right:280px;height:760px"></i><i style="right:380px;height:430px"></i></div>
<div class="arc" data-allow-bleed></div>
<div class="safe">{body}</div></div></body></html>"""

def head(n):
    st = "".join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, 4))
    return (f'<div class="head"><img class="logo" src="{{{{BRAND}}}}/towering-monogram-on-navy.png" alt="">'
            f'<div class="steps">{st}</div></div>')

def en(t):
    return f'<div class="enline"><b class="en">EN</b><span class="en">{t}</span></div>'

LINK = '<div class="cta"><span class="dot"></span>زر الرابط: أرسل الصورة واتساب</div>'
NUM = '<div class="cta num"><span class="dot"></span>واتساب <span class="en">053 996 3335</span></div>'
BI = '<span class="small">نرد عربي و<span class="en">English</span></span>'

FRAMES = [
    ("1-photo", I.phone_photo(210, ink="#FFFFFF", screen="#DCE4ED"), "نرد عربي و<span class=\"en\">English</span>",
     "شي يسرّب بالبيت؟<br><em>صوّره وأرسله لنا</em>",
     "خلاط، حنفية، شطاف أو باب…<br>صورة وحدة واسم حيّك تكفي عشان نبدأ.",
     "Send us a photo on WhatsApp.", True),
    ("2-agree", I.house_check(210, ink="#FFFFFF", fill="#1E4A75"), "قبل ما نلمس شي",
     "نتفق معك على الشغل<br><em>قبل نبدأ</em>",
     "تعرف وش بنسوي وسعره، وبعدها نبدأ.",
     "We agree the work before we start.", False),
    ("3-parts", I.wrench(210, ink="#FFFFFF", bg="#14385C"), "القطع",
     "القطعة ما تنركّب<br><em>إلا بموافقتك المكتوبة</em>",
     "نقول لك وش القطعة وسعرها أول، وتكون بفاتورة المحل.",
     "Parts only with your written approval.", True),
]

out = {}
for i, (slug, ico, pill, h1, sub, line, cta) in enumerate(FRAMES, 1):
    for kind, c in (("story", LINK), ("wa", NUM)):
        # IG/Snap: CTA (link sticker) on frames 1 and 3; WA Status: number on frames 1 and 3.
        # frame 1's pill already says it answers in Arabic and English, so no repeat line there.
        bi = "" if i == 1 else BI
        band = '<div class="band"></div>' if (cta and kind == "story") else ""  # empty band for the link sticker
        tail = (c + bi + band) if cta else bi
        out[f"{kind}-{slug}"] = page(head(i) + f"""
<div class="content">
  {ico}
  <span class="pill">{pill}</span>
  <h1 data-fit>{h1}</h1>
  <p class="sub">{sub}</p>
  {en(line)}
  {tail}
</div>""")

for name, html in out.items():
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("\n".join(out))
