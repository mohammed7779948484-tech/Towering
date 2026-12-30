"""Builds the day-25 Google image assets (floor and glass, MNT-06, before Ramadan): one flat illustrated majlis,
no text, no logo, no price. Marble floor with veins and a polished band, a window with a squeegee wiping a clean
streak, a floor polishing machine, low majlis seating and a small lantern (فانوس) for the season. No people.
image-1200x628.html (1.91:1 landscape) and image-1080x1080.html (1:1).
Run: python3 -I design/day-25/_build.py && node design/_render/render.mjs --batch design/day-25 --strict"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
N, O, W, G, M, S, V = "#14385C", "#DB5224", "#FFFFFF", "#C9D3DE", "#EEF2F6", "#1E4A75", "#D6DEE7"

def marble_floor(w, top, h, step):
    # perspective-free tiles, soft veins, one polished band (white sheen) under the polisher
    out = [f'<rect x="0" y="{top}" width="{w}" height="{h}" fill="#F4F6F9"/>']
    for x in range(0, w + step, step):
        out.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top+h}" stroke="{V}" stroke-width="3"/>')
    for y in range(top, top + h, step // 2):
        out.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{V}" stroke-width="3"/>')
    for i, x in enumerate(range(20, w, step)):
        y = top + 18 + (i % 3) * 22
        out.append(f'<path d="M{x} {y} q{step*0.25} 14 {step*0.45} 6 q{step*0.2} -6 {step*0.4} 18" stroke="{G}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return "".join(out)

def window(x, y, w, h):
    # frame, four panes; dust haze on the left panes with a clean wiped arc and a squeegee at its end
    pw = (w - 30) / 2; ph = (h - 30) / 2
    sx, sy = pw * 0.86, ph * 0.55          # squeegee position, end of the wipe
    g = [f'<g transform="translate({x} {y})">',
         f'<rect x="-14" y="-14" width="{w+28}" height="{h+28}" rx="16" fill="{N}"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#BFD3E6"/>',
         f'<circle cx="{w*0.74}" cy="{h*0.24}" r="{h*0.1}" fill="{W}"/>',
         f'<circle cx="{w*0.74+h*0.045}" cy="{h*0.215}" r="{h*0.092}" fill="#BFD3E6"/>',
         # haze on the left column of panes
         f'<rect x="0" y="0" width="{pw}" height="{h}" fill="#E4D9C9"/>',
         "".join(f'<circle cx="{pw*a}" cy="{h*b}" r="5" fill="#CDBEA8"/>' for a, b in
                 [(.15,.1),(.4,.2),(.7,.12),(.25,.62),(.6,.7),(.85,.82),(.12,.88),(.45,.9),(.8,.6)]),
         # wiped arc: a thick clean band
         f'<path d="M{pw*0.1} {ph*0.9} Q{pw*0.45} {ph*0.15} {sx} {sy-ph*0.05}" stroke="#BFD3E6" stroke-width="{ph*0.32}" fill="none" stroke-linecap="round"/>',
         f'<rect x="{pw}" y="0" width="30" height="{h}" fill="{N}"/>',
         f'<rect x="0" y="{ph}" width="{w}" height="30" fill="{N}"/>',
         # squeegee: navy blade along the wipe edge, orange handle angled down-right
         f'<g transform="translate({sx} {sy}) rotate(28)">'
         f'<rect x="-10" y="-{ph*0.2}" width="20" height="{ph*0.4}" rx="8" fill="{N}"/>'
         f'<rect x="8" y="-8" width="{pw*0.32}" height="16" rx="8" fill="{O}"/></g>',
         # glints on the clean right panes
         f'<path d="M{pw+70} {ph+90} l{pw*0.25} -{pw*0.25} M{pw+100} {ph+140} l{pw*0.15} -{pw*0.15}" stroke="{W}" stroke-width="10" stroke-linecap="round" opacity=".8"/>',
         f'<rect x="-30" y="{h+14}" width="{w+60}" height="20" rx="8" fill="{N}"/>',
         '</g>']
    return "".join(g)

def seating(x, y, w, s=1.0):
    # low majlis cushions along the wall: base, back cushions, an orange armrest
    n = 3; cw = w / n
    out = [f'<g transform="translate({x} {y}) scale({s})">', f'<rect x="0" y="60" width="{w}" height="70" rx="20" fill="{S}"/>']
    for i in range(n):
        out.append(f'<rect x="{i*cw+10}" y="0" width="{cw-20}" height="80" rx="26" fill="{N}"/>')
    out.append(f'<rect x="-40" y="30" width="60" height="100" rx="24" fill="{O}"/>')
    out.append('</g>')
    return "".join(out)

def lantern(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-70" y="150" width="140" height="22" rx="8" fill="{N}"/>'
            f'<rect x="-10" y="-30" width="20" height="30" rx="8" fill="{N}"/>'
            f'<path d="M-40 0 h80 l-14 30 h-52z" fill="{N}"/>'
            f'<rect x="-34" y="30" width="68" height="100" rx="10" fill="#FBE3D6" stroke="{N}" stroke-width="8"/>'
            f'<path d="M0 50 c-14 18 -14 36 0 50 c14 -14 14 -32 0 -50z" fill="{O}"/>'
            f'<path d="M-44 130 h88 l-12 20 h-64z" fill="{N}"/>'
            '</g>')

def polisher(x, y, s=1.0):
    # rotary floor machine: round pad, motor housing, handle up and slightly right, orange grip bar at the top
    hx, hy = 60, -250
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="0" cy="40" rx="150" ry="26" fill="{W}" opacity=".9"/>'
            f'<ellipse cx="0" cy="22" rx="120" ry="30" fill="{N}"/>'
            f'<rect x="-120" y="-10" width="240" height="34" rx="14" fill="{S}"/>'
            f'<path d="M-70 -10 q70 -90 140 0z" fill="{N}"/>'
            f'<path d="M0 -40 L{hx} {hy}" stroke="{N}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M{hx-60} {hy+20} L{hx+50} {hy-30}" stroke="{O}" stroke-width="28" stroke-linecap="round"/>'
            '</g>')

def scene(w, h, L):
    wall_bottom = h - L["floor_h"]
    b = [f'<rect width="{w}" height="{h}" fill="{M}"/>',
         f'<rect x="0" y="{wall_bottom-24}" width="{w}" height="24" fill="{V}"/>',
         marble_floor(w, wall_bottom, L["floor_h"], L["tile"]),
         f'<path d="M{L["sheen"][0]} {wall_bottom+L["sheen"][1]} l{L["sheen"][2]} 0 l-60 {L["floor_h"]} l-{L["sheen"][2]} 0z" fill="{W}" opacity=".7"/>',
         f'<circle cx="{L["arc"][0]}" cy="{L["arc"][1]}" r="{L["arc"][2]}" fill="none" stroke="{O}" stroke-width="40" opacity=".10"/>',
         window(*L["window"]), seating(*L["seating"]), lantern(*L["lantern"]), polisher(*L["polisher"])]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(b)}</svg>'
    return (f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="{w}x{h}">'
            f'<style>html,body{{margin:0}}svg{{display:block}}</style></head><body>{svg}</body></html>')

L1 = dict(floor_h=190, tile=120, sheen=(700, 0, 220), arc=(80, 40, 230), window=(470, 60, 420, 300),
          seating=(70, 300, 330, 0.9), lantern=(1040, 230, 0.95), polisher=(850, 572, 0.7))
L2 = dict(floor_h=360, tile=135, sheen=(560, 0, 260), arc=(60, 60, 300), window=(330, 110, 500, 420),
          seating=(90, 470, 300, 0.85), lantern=(960, 520, 1.0), polisher=(720, 930, 0.95))
(HERE / "image-1200x628.html").write_text(scene(1200, 628, L1), encoding="utf-8")
(HERE / "image-1080x1080.html").write_text(scene(1080, 1080, L2), encoding="utf-8")
print("written")
