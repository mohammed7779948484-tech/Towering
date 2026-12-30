"""Builds the day-08 story frames (1080x1920). Run: python3 -I design/day-08/_build.py
then: node design/_render/render.mjs --batch design/day-08 --strict --guides
Safe zone: top 220, bottom 420, left 60, right 150. No price on any frame (R7)."""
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
.tag{font-weight:600;font-size:34px;color:rgba(255,255,255,.65)}
.content{margin:auto 0;display:flex;flex-direction:column;gap:34px}
.pill{align-self:flex-start;display:inline-flex;align-items:center;padding:14px 30px;border-radius:999px;background:var(--orange);color:#fff;font-weight:600;font-size:32px;line-height:1.2}
h1{margin:0;font-weight:700;font-size:112px;line-height:1.3;max-height:470px;text-wrap:balance}
h1 em{font-style:normal;color:var(--orange)}
.sub{margin:0;font-weight:500;font-size:42px;line-height:1.55;color:rgba(255,255,255,.88);text-wrap:balance}
.cta{display:flex;align-items:center;gap:18px;font-weight:600;font-size:34px}
.cta .dot{width:18px;height:18px;border-radius:50%;background:var(--orange);flex:none}
.cta small{font-weight:500;font-size:34px;color:rgba(255,255,255,.75);margin-inline-start:6px}
.hero{width:250px;height:250px}
.list{display:flex;flex-direction:column;gap:30px}
.it{display:flex;align-items:center;gap:30px}
.it .tile{flex:none;width:150px;height:150px;border-radius:36px;background:rgba(255,255,255,.08);display:flex;align-items:center;justify-content:center}
.it .tile .ico{width:110px;height:110px}
.it .t{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.it b{font-weight:700;font-size:50px;line-height:1.3}
.it span{font-weight:500;font-size:36px;line-height:1.45;color:rgba(255,255,255,.75)}
h2{margin:0;font-weight:700;font-size:92px;line-height:1.3}
h2 em{font-style:normal;color:var(--orange)}
.steps{display:flex;gap:12px;margin-top:6px}
.steps i{width:60px;height:8px;border-radius:4px;background:rgba(255,255,255,.25)}
.steps i.on{background:var(--orange)}
"""

def page(body):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="1080x1920">
<link rel="stylesheet" href="../_render/templates/brand.css"><style>{CSS}</style></head>
<body><div class="tw-canvas ar">
<div class="bars" data-allow-bleed><i style="right:180px;height:520px"></i><i style="right:280px;height:760px"></i><i style="right:380px;height:430px"></i></div>
<div class="arc" data-allow-bleed></div>
<div class="safe">{body}</div></div></body></html>"""

def head(n, total):
    steps = "".join(f'<i class="{"on" if i <= n else ""}"></i>' for i in range(1, total + 1))
    return f'<div class="head"><img class="logo" src="{{{{BRAND}}}}/towering-monogram-on-navy.png" alt=""><div class="steps">{steps}</div></div>'

W = "#FFFFFF"; S = "#1E4A75"
out = {}
out["frame-1-last-day"] = page(head(1, 3) + f"""
<div class="content">
  {I.calendar(250, label="٧")}
  <span class="pill">زيارة الشتاء</span>
  <h1 data-fit>اليوم آخر يوم<br><em>لحجز زيارة الشتاء</em></h1>
  <p class="sub">الحجز يقفل اليوم الخميس&nbsp;٧&nbsp;يناير، أو أول ما يكتمل العدد.</p>
  <div class="cta"><span class="dot"></span>زر الرابط: احجز اليوم واتساب</div>
</div>""")

items = [
    (I.wrench(110, ink=W, bg=S), "حتى ٣ إصلاحات صغيرة", "خلاط، سيفون، ليّ شطاف أو دش،<br>مفصلة أو مقبض باب"),
    (I.ac(110, ink=W, body=S, mesh="#3B6590"), "غسيل حتى ٤ مكيفات", "سبليت جدارية"),
    (I.heater(110, ink=W, hi=S), "فحص ظاهري للسباكة والسخان", "من جهة الموية"),
    (I.report(110, ink=W, paper=S), "تقرير بالصور", "يوصلك على واتساب"),
]
rows = "".join(f'<div class="it"><div class="tile">{ico}</div><div class="t"><b>{b}</b><span>{s}</span></div></div>' for ico, b, s in items)
out["frame-2-what-it-covers"] = page(head(2, 3) + f"""
<div class="content">
  <h2>وش تشمل <em>الزيارة؟</em></h2>
  <div class="list">{rows}</div>
</div>""")

out["frame-3-visits-until-21"] = page(head(3, 3) + f"""
<div class="content">
  {I.calendar(250, label="٢١")}
  <h1 data-fit>الزيارات تمتد<br><em>لين ٢١&nbsp;يناير</em></h1>
  <p class="sub">احجز اليوم، ونتفق معك على موعد يناسبك لين ٢١&nbsp;يناير.</p>
  <div class="cta"><span class="dot"></span>زر الرابط: أرسل صورك واسم حيّك<small>نرد عربي و<span class="en">English</span></small></div>
</div>""")

# Alternative if the 30 homes are reached (owner's log): no offer on either frame.
out["alt-1-thank-you"] = page(head(1, 2) + f"""
<div class="content">
  {I.house_heart(250, ink=W, fill=S)}
  <h1 data-fit>اكتمل العدد،<br><em>شكرًا لكم</em></h1>
  <p class="sub">اللي حجزوا: نشوفكم بالموعد اللي اتفقنا عليه.</p>
</div>""")

out["alt-2-still-here"] = page(head(2, 2) + f"""
<div class="content">
  {I.phone_photo(250, ink=W, screen="#DCE4ED")}
  <h1 data-fit>عندك عطل؟<br><em>صوّره وأرسله لنا</em></h1>
  <p class="sub">نتفق معك على الشغل وسعره قبل نبدأ، والقطعة ما تنركّب إلا بموافقتك المكتوبة.</p>
  <div class="cta"><span class="dot"></span>زر الرابط: واتساب<small>نرد عربي و<span class="en">English</span></small></div>
</div>""")

for name, html in out.items():
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("\n".join(out))
