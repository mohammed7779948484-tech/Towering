"""Builds the day-30 story poll set (1080x1920), before Ramadan.
poll-1-question: Instagram/Snapchat frame with an empty band for the poll sticker (4 options).
follow-N-*: one frame per poll option, pointing to the matching service, CTA «صوّره وأرسله لنا».
wa-*: WhatsApp Status versions (no poll or link sticker there): options numbered, reply with the number; WhatsApp number printed.
Run: python3 -I design/day-30/_build.py
then: node design/_render/render.mjs --batch design/day-30 --strict --guides
Safe zone: top 220, bottom 420, left 60, right 150. No price (R7), nothing electrical (R5), no concealed-cistern
promise (R6), no report promise (not confirmed for one-off jobs), no warranty, speed or 'best' claim."""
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
.content{margin:auto 0;display:flex;flex-direction:column;gap:28px}
.pill{align-self:flex-start;display:inline-flex;align-items:center;padding:14px 30px;border-radius:999px;background:var(--orange);color:#fff;font-weight:600;font-size:34px;line-height:1.2}
h1{margin:0;font-weight:700;font-size:96px;line-height:1.3;max-height:380px;text-wrap:balance}
h1.q{font-size:100px}
h1 em{font-style:normal;color:var(--orange)}
.sub{margin:0;font-weight:500;font-size:42px;line-height:1.55;color:rgba(255,255,255,.88);text-wrap:balance}
.slot{height:470px;display:flex;align-items:flex-start;justify-content:center}
.slot svg{opacity:.55}
.opts{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:16px}
.opts li{display:flex;align-items:center;gap:22px;background:#fff;color:var(--navy);border-radius:28px;padding:18px 26px;font-weight:700;font-size:44px;line-height:1.3}
.opts li b{flex:none;display:inline-flex;align-items:center;justify-content:center;width:68px;height:68px;border-radius:50%;background:var(--orange);color:#fff;font-size:38px}
.card{display:flex;align-items:center;gap:26px;background:#fff;border-radius:36px;padding:24px 30px}
.card .ico{flex:none;width:150px;height:150px}
.card span{font-weight:700;font-size:40px;line-height:1.35;color:var(--navy)}
.card small{display:block;font-weight:500;font-size:34px;color:var(--muted)}
.ans{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:20px}
.ans li span{text-wrap:balance}
.ans li{display:flex;gap:20px;align-items:flex-start;font-weight:500;font-size:40px;line-height:1.5;color:rgba(255,255,255,.92)}
.ans li i{flex:none;margin-top:24px;width:14px;height:14px;border-radius:50%;background:var(--orange)}
.cta{align-self:flex-start;display:flex;align-items:center;gap:18px;font-weight:600;font-size:36px;line-height:1.3;padding:18px 32px;border-radius:999px;border:3px solid var(--orange);background:rgba(255,255,255,.06)}
.cta .dot{width:18px;height:18px;border-radius:50%;background:var(--orange);flex:none}
.cta.num{background:var(--orange)}
.cta.num .dot{background:#fff}
.small{font-weight:500;font-size:34px;line-height:1.3;color:rgba(255,255,255,.75)}
.band{height:140px}
"""

def page(body):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="1080x1920">
<link rel="stylesheet" href="../_render/templates/brand.css"><style>{CSS}</style></head>
<body><div class="tw-canvas ar">
<div class="bars" data-allow-bleed><i style="right:180px;height:520px"></i><i style="right:280px;height:760px"></i><i style="right:380px;height:430px"></i></div>
<div class="arc" data-allow-bleed></div>
<div class="safe">{body}</div></div></body></html>"""

def head(tag="قبل رمضان"):
    return f'<div class="head"><img class="logo" src="{{{{BRAND}}}}/towering-monogram-on-navy.png" alt=""><span class="tag">{tag}</span></div>'

AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n): return "".join(AR[int(c)] for c in str(n))
OPTS = ["مكيفات المجلس", "الحنفيات والخلاطات", "الأبواب والجدران", "الرخام والقزاز"]
Q = 'وش أكثر شي ودّك<br><em>يخلص قبل رمضان؟</em>'
arrow = ('<svg width="110" height="130" viewBox="0 0 120 150" aria-hidden="true">'
         '<path d="M60 10 v110 M22 84 l38 40 l38 -40" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
LINK = '<div class="cta"><span class="dot"></span>زر الرابط: صوّره وأرسله لنا واتساب</div>'
NUM = '<div class="cta num"><span class="dot"></span>صوّره وأرسله لنا: واتساب <span class="en">053 996 3335</span></div>'
BI = '<span class="small">نرد عربي و<span class="en">English</span></span>'

out = {}
out["poll-1-question"] = page(head() + f"""
<div class="content">
  <span class="pill">صوّت</span>
  <h1 class="q" data-fit>{Q}</h1>
  <p class="sub">اختر من التصويت، وبعدها شوف وش نقدر نسوي فيه.</p>
  <div class="slot">{arrow}</div>
</div>""")
opts = "".join(f"<li><b>{ar(i)}</b>{t}</li>" for i, t in enumerate(OPTS, 1))
out["wa-poll-1-question"] = page(head() + f"""
<div class="content">
  <span class="pill">صوّت</span>
  <h1 class="q" data-fit>{Q}</h1>
  <ul class="opts">{opts}</ul>
  <p class="sub">رد على الحالة برقم اختيارك.</p>
  {BI}
</div>""")

FOLLOW = [
    ("ac", I.ac(150), "مكيفات المجلس", "خدمة صيانة التكييف",
     'نغسلها وهي مرتاحة،<br><em>قبل زحمة الضيوف</em>',
     ["غسيل وتنظيف المكيفات السبليت الجدارية.", "نتفق معك على العدد والسعر قبل نبدأ."]),
    ("taps", I.tap(150), "الحنفيات والخلاطات", "خدمة السباكة",
     'خلاط المطبخ ينقّط؟<br><em>خلّصه قبل العزايم</em>',
     ["نشوف تهريب الخلاط والحنفية والشطاف.", "القطعة ما تنركّب إلا بموافقتك المكتوبة."]),
    ("doors-walls", I.door(150, panel="#EEF2F6"), "الأبواب والجدران", "تشطيبات خفيفة",
     'باب يزيّق،<br><em>أو شق بالجدار؟</em>',
     ["مفصلات وأبواب وشقوق شعرية ولمسات دهان.", "الدهان قريب من لونك قدر الإمكان، ونتفق على الشغل قبل نبدأ."]),
    ("marble-glass", I.marble(150), "الرخام والقزاز", "تنظيف الأرضيات والزجاج",
     'رخام المجلس<br><em>وقزاز الشبابيك</em>',
     ["جلي وتلميع الرخام، وتنظيف القزاز والشبابيك.", "نختار الطريقة حسب نوع السطح، ومو كل أرضية تناسب الجلي."]),
]
for i, (slug, ico, opt, svc, h1, lines) in enumerate(FOLLOW, 1):
    lis = "".join(f"<li><i></i><span>{t}</span></li>" for t in lines)
    for kind, cta in (("follow", LINK + '<div class="band"></div>'), ("wa-follow", NUM)):
        out[f"{kind}-{i}-{slug}"] = page(head() + f"""
<div class="content">
  <span class="pill">اخترت: {opt}؟</span>
  <div class="card">{ico}<span>{svc}<small>تاورينج ستراكشر</small></span></div>
  <h1 data-fit>{h1}</h1>
  <ul class="ans">{lis}</ul>
  {cta}
</div>""")

for name, html in out.items():
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("\n".join(out))
