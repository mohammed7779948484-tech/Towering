"""Builds the day-14 story set (1080x1920): question-sticker frame + prepared answer frames.
Run: python3 -I design/day-14/_build.py
then: node design/_render/render.mjs --batch design/day-14 --strict --guides
Safe zone: top 220, bottom 420, left 60, right 150. No price on any frame (R7), no diagnosis promise,
nothing electrical offered (R5): the out-of-scope frame says politely that we don't do electrical work."""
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
.content{margin:auto 0;display:flex;flex-direction:column;gap:30px}
.pill{align-self:flex-start;display:inline-flex;align-items:center;padding:14px 30px;border-radius:999px;background:var(--orange);color:#fff;font-weight:600;font-size:32px;line-height:1.2}
h1{margin:0;font-weight:700;font-size:104px;line-height:1.3;max-height:420px;text-wrap:balance}
h1 em{font-style:normal;color:var(--orange)}
.sub{margin:0;font-weight:500;font-size:42px;line-height:1.55;color:rgba(255,255,255,.88);text-wrap:balance}
.slot{height:400px;display:flex;align-items:flex-start;justify-content:center}
.slot svg{opacity:.55}
.chips{display:flex;flex-wrap:wrap;gap:14px}
.chips span{padding:10px 24px;border-radius:999px;border:3px solid rgba(255,255,255,.35);font-weight:500;font-size:34px;line-height:1.3;color:rgba(255,255,255,.9)}
.q{display:flex;align-items:center;gap:28px;background:#fff;color:var(--navy);border-radius:36px;padding:30px 34px}
.q .ico{flex:none;width:150px;height:150px}
.q p{margin:0;font-weight:700;font-size:54px;line-height:1.35;max-height:230px;text-wrap:balance}
.lbl{font-weight:700;font-size:40px;line-height:1.3;color:var(--orange)}
.ans{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:22px}
.ans li{display:flex;gap:20px;align-items:flex-start;font-weight:500;font-size:38px;line-height:1.5;color:rgba(255,255,255,.92);text-wrap:balance}
.ans li i{flex:none;margin-top:22px;width:14px;height:14px;border-radius:50%;background:var(--orange)}
.cta{align-self:flex-start;display:flex;align-items:center;gap:18px;font-weight:600;font-size:34px;line-height:1.3;margin-top:10px;padding:18px 32px;border-radius:999px;border:3px solid var(--orange);background:rgba(255,255,255,.06)}
.cta .dot{width:18px;height:18px;border-radius:50%;background:var(--orange);flex:none}
.cta small{font-weight:500;font-size:30px;color:rgba(255,255,255,.7);margin-inline-start:6px}
.hero{width:230px;height:230px}
"""

def page(body):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="1080x1920">
<link rel="stylesheet" href="../_render/templates/brand.css"><style>{CSS}</style></head>
<body><div class="tw-canvas ar">
<div class="bars" data-allow-bleed><i style="right:180px;height:520px"></i><i style="right:280px;height:760px"></i><i style="right:380px;height:430px"></i></div>
<div class="arc" data-allow-bleed></div>
<div class="safe">{body}</div></div></body></html>"""

def head(tag):
    return f'<div class="head"><img class="logo" src="{{{{BRAND}}}}/towering-monogram-on-navy.png" alt=""><span class="tag">{tag}</span></div>'

W = "#FFFFFF"; S = "#1E4A75"; NV = "#14385C"; MI = "#EEF2F6"
CTA = '<div class="cta"><span class="dot"></span>زر الرابط: صوّره وأرسله لنا واتساب</div>'
arrow = ('<svg width="120" height="150" viewBox="0 0 120 150" aria-hidden="true">'
         '<path d="M60 10 v110 M22 84 l38 40 l38 -40" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
out = {}
out["frame-1-question"] = page(head("سؤال وجواب") + f"""
<div class="content">
  <span class="pill">اسأل فنّينا</span>
  <h1 data-fit>وش الشي اللي<br><em>محيّرك بالبيت؟</em></h1>
  <p class="sub">اكتب سؤالك تحت، ونجاوبك بالستوري بكرة.</p>
  <div class="slot">{arrow}</div>
  <div class="chips"><span>سباكة</span><span>مكيفات</span><span>أبواب</span><span>تشطيبات خفيفة</span></div>
</div>""")

def answer(icon, q, lines):
    lis = "".join(f"<li><i></i><span>{t}</span></li>" for t in lines)
    return page(head("سؤال وجواب") + f"""
<div class="content">
  <span class="pill">سألتونا</span>
  <div class="q">{icon}<p data-fit>{q}</p></div>
  <div class="lbl">جواب فنّينا:</div>
  <ul class="ans">{lis}</ul>
  {CTA}
</div>""")

out["answer-1-mixer"] = answer(I.tap(150), "الخلاط ينقّط حتى وهو مسكّر، ليش؟", [
    "له أكثر من سبب، وأشهرها قطعة داخلية تعبت مع الوقت.",
    "ما نحكم من بعيد: صوّره وهو ينقّط وأرسله لنا.",
    "نتفق معك على الشغل وسعره قبل نبدأ، والقطعة ما تنركّب إلا بموافقتك المكتوبة.",
])
out["answer-2-heater"] = answer(I.heater(150, hi=NV), "فيه موية تحت السخان، وش أسوي؟", [
    "لا تفك شي، وإذا شفت شي يخوّف لا تقرّب منه وكلّم مختص.",
    "شوف من وين تنزل: الوصلات، المواسير أو صمام الأمان، وصوّرها.",
    "نفحص السخان من جهة الموية، ونقول لك وش يحتاج قبل نبدأ.",
])
out["answer-3-ac-smell"] = answer(I.ac(150), "شغّلت المكيف على الحار وطلعت ريحة، طبيعي؟", [
    "كثير يصير مع أول تشغيل بعد فترة، من الغبار اللي على الفلتر.",
    "إذا الريحة ريحة حريق أو بلاستيك، طفّه وكلّم مختص.",
    "نغسل المكيف السبليت، ونتفق معك على العدد والسعر قبل نبدأ.",
])
out["answer-4-door"] = answer(I.door(150, panel=MI), "باب الغرفة ما يتسكّر زين، وش السالفة؟", [
    "أحيانًا المفصلة ارتخت، وأحيانًا الباب نزل شوي أو اللسان ما يركب بمكانه.",
    "صوّره وهو يتسكّر: من جهة المفصلة ومن جهة القفل.",
    "نشوفه ونقول لك وش يحتاج وسعره قبل نبدأ.",
])
out["answer-5-out-of-scope"] = page(head("سؤال وجواب") + f"""
<div class="content">
  {I.house_heart(230, ink=W, fill=S)}
  <span class="pill">سؤال برّا شغلنا</span>
  <h1 data-fit>ما نشتغل كهرباء،<br><em>نعتذر</em></h1>
  <p class="sub">ننصحك تكلّم فني كهرباء مرخّص.<br>وأي سؤال بالسباكة أو المكيفات أو الأبواب، حيّاك.</p>
  <div class="cta"><span class="dot"></span>زر الرابط: اسألنا واتساب<small>نرد عربي و<span class="en">English</span></small></div>
</div>""")

for name, html in out.items():
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("\n".join(out))
