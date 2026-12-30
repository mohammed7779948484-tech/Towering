"""Builds the day-19 visuals (facility maintenance contracts, MNT-01).
- image-1200x628.html, image-1080x1080.html: Google image assets, no text, no logo, no price.
- linkedin-1200x627.html: LinkedIn-style static with text (use only if a real company page exists, C-12).
Nothing electrical drawn or written (R5), no emergency or 24-hour claim (W-03, W-14).
Run: python3 -I design/day-19/_build.py && node design/_render/render.mjs --batch design/day-19 --strict"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
N, O, W, G, M, F, S = "#14385C", "#DB5224", "#FFFFFF", "#C9D3DE", "#EEF2F6", "#DCE3EB", "#8E9DAD"

def tower(x, y, cols, rows, cw=64, ch=58, gap=22):
    """Mid-rise building, top-left at (x, y); returns (svg, width, height)."""
    w = cols * cw + (cols + 1) * gap; h = rows * ch + (rows + 1) * gap + 120
    win = "".join(f'<rect x="{gap + c*(cw+gap)}" y="{gap + r*(ch+gap)}" width="{cw}" height="{ch}" rx="8" fill="{M}"/>'
                  for r in range(rows) for c in range(cols))
    door_w = cw * 1.6
    svg = (f'<g transform="translate({x} {y})">'
           f'<rect x="-10" y="-16" width="{w+20}" height="22" rx="8" fill="{N}"/>'
           f'<rect width="{w}" height="{h}" rx="10" fill="{W}" stroke="{N}" stroke-width="8"/>{win}'
           f'<rect x="{w/2-door_w/2}" y="{h-104}" width="{door_w}" height="104" rx="8" fill="{N}"/>'
           f'<line x1="{w/2}" y1="{h-96}" x2="{w/2}" y2="{h}" stroke="{W}" stroke-width="5" opacity=".5"/>'
           f'<rect x="{w/2-door_w/2-24}" y="{h-122}" width="{door_w+48}" height="16" rx="6" fill="{O}"/>'
           '</g>')
    return svg, w, h

def roof_units(x, y, n, s=1.0):
    # rooftop AC condensers: box with a fan grille (mechanical only)
    out = []
    for i in range(n):
        out.append(f'<g transform="translate({x + i*96*s} {y}) scale({s})">'
                   f'<rect width="80" height="56" rx="8" fill="{W}" stroke="{N}" stroke-width="6"/>'
                   f'<circle cx="28" cy="28" r="17" fill="{G}"/><circle cx="28" cy="28" r="6" fill="{N}"/>'
                   f'<path d="M54 16 h16 M54 28 h16 M54 40 h16" stroke="{S}" stroke-width="4" stroke-linecap="round"/></g>')
    return "".join(out)

def clipboard(x, y, s=1.0):
    rows = "".join(f'<circle cx="54" cy="{86+i*44}" r="13" fill="{O if i < 2 else G}"/>'
                   f'<rect x="78" y="{80+i*44}" width="{86 - i*14}" height="12" rx="6" fill="{G}"/>' for i in range(3))
    ticks = "".join(f'<path d="M48 {86+i*44} l5 5 l10 -10" stroke="{W}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(2))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="20" y="24" width="172" height="216" rx="18" fill="{W}" stroke="{N}" stroke-width="8"/>'
            f'<rect x="70" y="10" width="72" height="30" rx="10" fill="{N}"/>{rows}{ticks}</g>')

def calendar(x, y, s=1.0):
    cells = "".join(f'<rect x="{50+c*36}" y="{110+r*30}" width="22" height="16" rx="4" fill="{G}"/>' for r in range(3) for c in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="30" y="40" width="180" height="176" rx="22" fill="{W}" stroke="{N}" stroke-width="6"/>'
            f'<path d="M30 62 a22 22 0 0 1 22 -22 h136 a22 22 0 0 1 22 22 v28 h-180z" fill="{O}"/>'
            f'<rect x="70" y="22" width="16" height="38" rx="8" fill="{N}"/><rect x="154" y="22" width="16" height="38" rx="8" fill="{N}"/>'
            f'{cells}<circle cx="{50+2*36+11}" cy="{110+1*30+8}" r="22" fill="none" stroke="{O}" stroke-width="7"/></g>')

def tree(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="-10" width="16" height="70" rx="6" fill="{N}"/>'
            f'<circle cx="0" cy="-50" r="52" fill="{N}" opacity=".85"/><circle cx="-30" cy="-20" r="34" fill="{N}" opacity=".6"/></g>')

def scene_svg(w, h, L):
    ground = h - L["ground"]
    t1, w1, h1 = tower(L["t1"][0], ground - L["t1h"], *L["t1"][1:])
    t2, w2, h2 = tower(L["t2"][0], ground - L["t2h"], *L["t2"][1:])
    b = [f'<rect width="{w}" height="{h}" fill="{L.get("bg", M)}"/>',
         f'<circle cx="{L["arc"][0]}" cy="{L["arc"][1]}" r="{L["arc"][2]}" fill="none" stroke="{O}" stroke-width="40" opacity=".12"/>',
         f'<rect y="{ground}" width="{w}" height="{h-ground}" fill="{F}"/>',
         f'<rect y="{ground-8}" width="{w}" height="8" fill="{N}" opacity=".12"/>',
         t2, t1,
         roof_units(L["t1"][0] + 30, ground - L["t1h"] - 16 - 56, L["units"], 1.0),
         tree(*L["tree"]), clipboard(*L["clip"]), calendar(*L["cal"])]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(b)}</svg>'

def page(w, h, inner, extra_css=""):
    return (f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="{w}x{h}">'
            f'<link rel="stylesheet" href="../_render/templates/brand.css">'
            f'<style>html,body{{margin:0}}svg{{display:block}}{extra_css}</style></head><body>{inner}</body></html>')

# t1/t2: (x, cols, rows); t1h/t2h: building heights (rows*(58+22)+22+120)
def H(rows): return rows * 80 + 22 + 120
L1 = dict(ground=96, arc=(1120, 40, 240), t1=(560, 4, 3), t1h=H(3), t2=(300, 3, 2), t2h=H(2), units=3,
          tree=(1110, 520), clip=(820, 270, 0.85), cal=(90, 300, 0.95))
L2 = dict(ground=170, arc=(980, 90, 300), t1=(470, 4, 6), t1h=H(6), t2=(150, 3, 3), t2h=H(3), units=3,
          tree=(110, 860), clip=(870, 520, 0.78), cal=(60, 200, 1.0))
(HERE / "image-1200x628.html").write_text(page(1200, 628, scene_svg(1200, 628, L1)), encoding="utf-8")
(HERE / "image-1080x1080.html").write_text(page(1080, 1080, scene_svg(1080, 1080, L2)), encoding="utf-8")

# LinkedIn-style static, 1200x627: illustration panel on the left, text on the right (RTL start).
L3 = dict(ground=70, arc=(30, 30, 200), t1=(150, 3, 4), t1h=H(4), t2=(-10, 2, 2), t2h=H(2), units=2,
          tree=(410, 560, 0.7), clip=(300, 170, 0.62), cal=(20, 120, 0.6), bg=M)
art = scene_svg(470, 627, L3)
css = """
.wrap{position:relative;width:1200px;height:627px;background:#fff;display:flex;flex-direction:row}
.txt{width:730px;padding:54px 60px 50px 40px;display:flex;flex-direction:column;justify-content:space-between}
.art{position:relative;width:470px;height:627px;overflow:hidden}
.art .logo{position:absolute;left:30px;bottom:18px;height:64px;width:auto;background:#fff;border-radius:12px;padding:8px 12px}
.pill{align-self:flex-start;padding:10px 24px;border-radius:999px;background:var(--orange);color:#fff;font-weight:600;font-size:30px;line-height:1.2}
h1{margin:0;font-weight:700;font-size:56px;line-height:1.32;color:var(--navy);max-height:160px}
h1 em{font-style:normal;color:var(--orange)}
ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}
li{display:flex;align-items:center;gap:16px;font-weight:500;font-size:34px;line-height:1.4;color:var(--ink)}
li i{flex:none;width:16px;height:16px;border-radius:50%;background:var(--orange)}
.cta{display:flex;align-items:center;gap:22px}
.btn{padding:14px 30px;border-radius:16px;background:var(--navy);color:#fff;font-weight:600;font-size:32px;line-height:1.2}
.cta .url{font-weight:500;font-size:28px;color:var(--muted)}
"""
inner = f"""<div class="wrap ar">
<div class="txt">
  <span class="pill">عقود صيانة المنشآت</span>
  <h1 data-fit>عقد صيانة لمبناك بالرياض…<br><em>بجدول ومتابعة موثّقة</em></h1>
  <ul>
    <li><i></i>زيارات مجدولة حول ساعات تشغيلكم</li>
    <li><i></i>نسجّل الملاحظات ونتابعها معكم</li>
    <li><i></i>أي شغل زيادة نشرحه، وما يتنفذ إلا بموافقتكم</li>
  </ul>
  <div class="cta"><span class="btn">اطلب عرض سعر لشركتك</span><span class="url en">towering.sa</span></div>
</div>
<div class="art">{art}<img class="logo" src="{{{{BRAND}}}}/towering-logo-color-cropped.png" alt=""></div>
</div>"""
(HERE / "linkedin-1200x627.html").write_text(page(1200, 627, inner, css), encoding="utf-8")
print("written")
