"""Builds the day-26 carousel (1080x1350) for compound and building managers: cover + 5 cards + closing card.
Facility contracts (MNT-01). No price, no emergency or standby teams (W-14), nothing electrical (R5),
no warranty, response-time or "best" claim. Closing card: quote request by WhatsApp or info@towering.sa.
Run: python3 -I design/day-26/_build.py
then: node design/_render/render.mjs --batch design/day-26 --strict"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import icons as I

CSS = """
.tw-canvas{background:#FFFFFF;color:var(--ink)}
.card{position:absolute;inset:0}
.top{position:absolute;top:72px;right:72px;left:72px;display:flex;align-items:center;justify-content:space-between}
.step{font-weight:600;font-size:30px;color:var(--navy);display:flex;align-items:center;gap:14px}
.step b{display:inline-flex;align-items:center;justify-content:center;min-width:64px;height:64px;padding:0 18px;border-radius:999px;background:var(--orange);color:#fff;font-weight:700;font-size:34px}
.save{display:flex;align-items:center;gap:10px;font-weight:600;font-size:28px;color:var(--muted)}
.save .bm{width:34px;height:34px}
.art{position:absolute;top:190px;right:72px;left:72px;height:600px;border-radius:40px;background:var(--mist);display:flex;align-items:center;justify-content:center;overflow:hidden}
.art .ico{width:460px;height:460px;position:relative}
.art .num{position:absolute;left:44px;bottom:-40px;font-weight:700;font-size:300px;line-height:1.3;color:#DDE4EC}
.txt{position:absolute;top:850px;right:72px;left:72px;display:flex;flex-direction:column;gap:22px}
.txt h2{margin:0;text-wrap:balance;font-weight:700;font-size:80px;line-height:1.3;color:var(--navy);max-height:220px}
.txt p{margin:0;text-wrap:balance;font-weight:400;font-size:40px;line-height:1.6;color:var(--muted);max-height:200px}
.foot{position:absolute;bottom:60px;right:72px;left:72px;display:flex;align-items:center;justify-content:space-between}
.dots{display:flex;gap:12px}
.dots i{display:block;width:14px;height:14px;border-radius:7px;background:#D3DBE4}
.dots i.on{width:44px;background:var(--orange)}
.logo{height:84px;width:auto}
/* navy cards */
.navy .tw-canvas,.tw-canvas.navy{background:radial-gradient(1100px 900px at 85% 0%, var(--navy-soft) 0%, var(--navy) 55%, var(--navy-deep) 100%);color:#fff}
.arc{position:absolute;width:760px;height:760px;left:-360px;bottom:-400px;border-radius:50%;border:52px solid var(--orange)}
.cover .safe{position:absolute;top:120px;right:84px;left:84px;bottom:200px;display:flex;flex-direction:column;justify-content:center;gap:30px}
.cover .big{font-weight:700;font-size:300px;line-height:1.2;color:var(--orange);margin:0}
.cover h1{margin:0;font-weight:700;font-size:96px;line-height:1.3;max-height:270px}
.cover .pill{align-self:flex-start;display:inline-flex;align-items:center;gap:14px;padding:14px 30px 14px 34px;border-radius:999px;background:#fff;color:var(--navy);font-weight:700;font-size:36px}
.cover .pill .bm{width:36px;height:36px}
.row{display:flex;gap:22px;margin-top:20px}
.row span{width:110px;height:110px;border-radius:28px;background:rgba(255,255,255,.08);display:flex;align-items:center;justify-content:center}
.row span .ico{width:80px;height:80px}
.cover .note{font-weight:500;font-size:32px;color:rgba(255,255,255,.75);margin:0}
.close .safe{position:absolute;top:150px;right:84px;left:84px;bottom:220px;display:flex;flex-direction:column;justify-content:center;gap:34px}
.close .ico{width:260px;height:260px}
.close h1{margin:0;font-weight:700;font-size:100px;line-height:1.3;max-height:270px}
.close h1 em{font-style:normal;color:var(--orange)}
.close p{margin:0;text-wrap:balance;font-weight:500;font-size:42px;line-height:1.6;color:rgba(255,255,255,.88);max-width:880px}
.close .cta{align-self:flex-start;display:inline-flex;align-items:center;gap:16px;padding:18px 34px;border-radius:999px;background:var(--orange);color:#fff;font-weight:700;font-size:38px}
.close .small{font-weight:500;font-size:30px;color:rgba(255,255,255,.7)}
.navy .foot .dots i{background:rgba(255,255,255,.25)}
.navy .foot .dots i.on{background:var(--orange)}
"""
CSS += """
.cover .kicker{align-self:flex-start;display:inline-flex;align-items:center;gap:14px;padding:14px 30px;border-radius:999px;background:#fff;color:var(--navy);font-weight:700;font-size:34px;line-height:1.2}
.cover h1 em{font-style:normal;color:var(--orange)}
.cover h1{font-size:104px;max-height:290px}
.cover .lead{margin:0;font-weight:600;font-size:52px;line-height:1.4;color:#fff}
.row span .ico{width:84px;height:84px}
.tagline{position:absolute;bottom:150px;right:84px;left:84px;font-weight:500;font-size:30px;line-height:1.3;color:rgba(255,255,255,.7)}
.close .mail{font-weight:600;font-size:38px;line-height:1.3;color:#fff;display:flex;align-items:center;gap:16px}
.close .mail i{display:block;width:16px;height:16px;border-radius:50%;background:var(--orange)}
.close .ico{width:220px;height:220px}
.close p{font-size:40px}
"""

def page(body, cls=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="1080x1350">
<link rel="stylesheet" href="../_render/templates/brand.css"><style>{CSS}</style></head>
<body class="{cls}"><div class="tw-canvas ar {cls}">{body}</div></body></html>"""

def dots(active, total=7):
    return '<div class="dots">' + "".join(f'<i class="{"on" if i == active else ""}"></i>' for i in range(total)) + "</div>"

AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n): return "".join(AR[int(c)] for c in str(n))

CARDS = [
    (I.glass(), "أرضيات وقزاز الممرات", "الممرات والمداخل والواجهات الزجاجية، بالطريقة اللي تناسب كل سطح، والواجهات العالية حسب الوصول الآمن."),
    (I.ac(), "تكييف المساحات المشتركة", "اللوبي والصالات والمصليات والمكاتب: نفحص المكيفات وننظفها حسب نوع كل وحدة."),
    (I.tap(), "السباكة في المرافق المشتركة", "دورات المياه وأماكن الوضوء والمغاسل: نفحص البنود المشمولة، ونرتب الإصلاح بدون ما يتعطل التشغيل."),
    (I.clock(), "جدول حول ساعات التشغيل", "نتفق معكم على مواعيد الزيارات قبل يبدأ العقد، على أوقات تناسب السكان والموظفين."),
    (I.report(), "ملاحظات مسجّلة ومتابعة", "نسجّل الملاحظات في كل زيارة ونتابعها معكم. وأي شغل زيادة نشرحه ونسعّره، وما يتنفذ إلا بموافقتكم."),
]

out = {}
icons_row = "".join(f"<span>{x}</span>" for x in (
    I.glass(84, ink='#FFFFFF', pane='#1E4A75'), I.ac(84, ink='#FFFFFF', body='#1E4A75'),
    I.tap(84, ink='#FFFFFF'), I.clock(84, ink='#FFFFFF', face='#1E4A75'), I.report(84, ink='#FFFFFF', paper='#1E4A75')))
out["card-01-cover"] = page(f"""
<div class="arc" data-allow-bleed></div>
<div class="cover"><div class="safe">
  <span class="kicker">لمديري المجمعات والمباني</span>
  <h1 data-fit>مجمعكم جاهز<br><em>لرمضان؟</em></h1>
  <p class="lead">الممرات، القزاز، والتكييف.</p>
  <p class="note">خمس نقاط نرتبها معكم قبل الشهر.</p>
  <div class="row">{icons_row}</div>
</div></div>
<div class="foot">{dots(0)}<img class="logo" src="{{{{BRAND}}}}/towering-logo-on-navy.png" alt=""></div>
""", "navy")

for i, (ico, title, body) in enumerate(CARDS, 1):
    out[f"card-{i+1:02d}-point-{i}"] = page(f"""
<div class="top"><div class="step"><b>{ar(i)}</b>من {ar(5)}</div><div class="save">{I.bookmark(34, '#5A6B7D')}احفظها</div></div>
<div class="art">{ico}</div>
<div class="txt"><h2 data-fit>{title}</h2><p data-fit>{body}</p></div>
<div class="foot">{dots(i)}<img class="logo" src="{{{{BRAND}}}}/towering-logo-color-cropped.png" alt=""></div>
""")

out["card-07-close"] = page(f"""
<div class="arc" data-allow-bleed></div>
<div class="close"><div class="safe">
  {I.building(220, ink='#FFFFFF', fill='#1E4A75')}
  <h1 data-fit>عقد على مقاس منشأتكم<br><em>اطلب عرض سعر لشركتك</em></h1>
  <p>العرض حسب نوع المنشأة وحجم الشغل.</p>
  <span class="cta">واتساب <span class="en">053 996 3335</span></span>
  <span class="mail"><i></i><span class="en">info@towering.sa</span></span>
  <span class="small">نرد عربي و<span class="en">English</span></span>
</div></div>
<div class="foot">{dots(6)}<img class="logo" src="{{{{BRAND}}}}/towering-logo-on-navy.png" alt=""></div>
""", "navy")

for name, html in out.items():
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("\n".join(out))
