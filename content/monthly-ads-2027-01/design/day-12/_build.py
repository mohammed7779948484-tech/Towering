"""Builds the day-12 Google image assets (plumbing, MNT-03): one flat illustrated bathroom, no text, no logo, no price.
Water heater shown from the water side only: pipes and safety valve, no cable, plug or dial (R5).
image-1200x628.html (1.91:1 landscape) and image-1080x1080.html (1:1).
Run: python3 -I design/day-12/_build.py && node design/_render/render.mjs --batch design/day-12 --strict"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
N, O, W, G, M, F, T = "#14385C", "#DB5224", "#FFFFFF", "#C9D3DE", "#EEF2F6", "#DCE3EB", "#E3E9EF"

def drop(cx, cy, s=1.0, c=O):
    return f'<path transform="translate({cx} {cy}) scale({s})" fill="{c}" d="M0 -26 C0 -26 -17 -3 -17 8 A17 17 0 0 0 17 8 C17 -3 0 -26 0 -26Z"/>'

def tiles(w, top, bottom, step):
    out = []
    for x in range(step, w, step):
        out.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{bottom}" stroke="{W}" stroke-width="4"/>')
    for y in range(top + step, bottom, step):
        out.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{W}" stroke-width="4"/>')
    return f'<rect x="0" y="{top}" width="{w}" height="{bottom-top}" fill="{T}"/>' + "".join(out)

def heater(x, y, s=1.0):
    # vertical tank on two brackets; cold (navy) and hot (orange) pipes down; safety valve on the cold side
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="20" y="-14" width="20" height="40" rx="6" fill="{N}"/><rect x="160" y="-14" width="20" height="40" rx="6" fill="{N}"/>'
            f'<rect x="0" y="0" width="200" height="300" rx="100" fill="{W}" stroke="{N}" stroke-width="10"/>'
            f'<rect x="34" y="60" width="16" height="170" rx="8" fill="{G}"/>'
            f'<rect x="64" y="288" width="22" height="70" fill="{N}"/>'
            f'<rect x="114" y="288" width="22" height="200" fill="{O}"/>'
            f'<rect x="64" y="350" width="22" height="138" fill="{N}"/>'
            # safety valve: body + lever on the navy pipe
            f'<rect x="44" y="352" width="62" height="40" rx="10" fill="{N}"/>'
            f'<rect x="4" y="362" width="46" height="18" rx="9" fill="{O}"/>'
            f'<circle cx="75" cy="372" r="9" fill="{W}"/>'
            f'<rect x="52" y="484" width="46" height="18" rx="6" fill="{N}"/><rect x="102" y="484" width="46" height="18" rx="6" fill="{N}"/>'
            '</g>')

def basin(x, y, w):
    # wall basin: mirror above, single-lever mixer on the rim with a drip, trap and angle valves under it
    c = w * 0.5
    return (f'<g transform="translate({x} {y})">'
            f'<rect x="{w*0.12}" y="-330" width="{w*0.76}" height="170" rx="24" fill="{W}" stroke="{N}" stroke-width="8"/>'
            f'<path d="M{w*0.2} -308 l60 0" stroke="{G}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{c} -58 h-62 q-18 0 -18 18 v10" stroke="{N}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="{c-15}" y="-74" width="30" height="88" rx="9" fill="{N}"/>'
            f'<rect x="{c-6}" y="-90" width="66" height="15" rx="7" fill="{N}" transform="rotate(-18 {c} -82)"/>'
            f'<path d="M0 12 h{w} v18 a70 70 0 0 1 -70 70 h-{w-140} a70 70 0 0 1 -70 -70z" fill="{W}" stroke="{N}" stroke-width="8" stroke-linejoin="round"/>'
            + drop(c - 80, -4, 0.55) + drop(c - 80, 44, 0.4) +
            f'<path d="M{c} 100 v40 a30 30 0 0 0 60 0 v-10 M{c+60} 132 h90" stroke="{N}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<rect x="{c-40}" y="100" width="80" height="16" rx="6" fill="{N}"/>'
            f'<path d="M{w*0.22} 100 v60 h-50 M{w*0.78} 100 v60 h50" stroke="{G}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{w*0.22}" cy="160" r="16" fill="{O}"/><circle cx="{w*0.78}" cy="160" r="16" fill="{N}"/>'
            '</g>')

def shattaf(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-10" y="0" width="56" height="30" rx="10" fill="{N}"/>'
            f'<rect x="14" y="20" width="40" height="120" rx="18" fill="{W}" stroke="{N}" stroke-width="8" transform="rotate(12 30 30)"/>'
            f'<path d="M30 160 c-40 60 50 90 10 150 c-30 46 40 70 40 70" stroke="{N}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '</g>')

def wrench(x, y, s=1.0, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-14" y="0" width="28" height="200" rx="14" fill="{N}"/>'
            f'<path d="M-44 -50 a46 46 0 1 0 88 0 l-18 0 l0 34 l-52 0 l0 -34z" fill="{N}"/>'
            f'<circle cx="0" cy="170" r="8" fill="{W}"/>'
            '</g>')

def toolbox(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M40 0 v-26 a10 10 0 0 1 10 -10 h60 a10 10 0 0 1 10 10 v26" stroke="{O}" stroke-width="12" fill="none"/>'
            f'<rect x="0" y="0" width="160" height="90" rx="14" fill="{N}"/>'
            f'<rect x="0" y="30" width="160" height="10" fill="{W}" opacity=".18"/>'
            f'<rect x="66" y="22" width="28" height="22" rx="5" fill="{O}"/>'
            '</g>')

def scene(w, h, L):
    floor = h - L["floor"]
    b = [f'<rect width="{w}" height="{h}" fill="{M}"/>', tiles(w, L["tile_top"], floor - 10, L["tile"]),
         f'<rect y="{floor}" width="{w}" height="{h-floor}" fill="{F}"/>',
         f'<rect y="{floor-10}" width="{w}" height="10" fill="{N}" opacity=".12"/>',
         f'<circle cx="{L["arc"][0]}" cy="{L["arc"][1]}" r="{L["arc"][2]}" fill="none" stroke="{O}" stroke-width="40" opacity=".12"/>',
         heater(*L["heater"]), basin(*L["basin"]), shattaf(*L["shattaf"]), toolbox(*L["toolbox"]), wrench(*L["wrench"])]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(b)}</svg>'
    return (f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="{w}x{h}">'
            f'<style>html,body{{margin:0}}svg{{display:block}}</style></head><body>{svg}</body></html>')

L1 = dict(floor=110, tile_top=250, tile=96, arc=(1150, 40, 250), heater=(120, 40, 0.86), basin=(470, 360, 330),
          shattaf=(930, 200, 0.85), toolbox=(980, 442, 0.85), wrench=(300, 578, 0.5, -82))
L2 = dict(floor=170, tile_top=420, tile=108, arc=(1000, 60, 300), heater=(110, 110, 1.05), basin=(420, 660, 420),
          shattaf=(900, 420, 1.0), toolbox=(800, 822, 0.95), wrench=(150, 990, 0.6, -82))
(HERE / "image-1200x628.html").write_text(scene(1200, 628, L1), encoding="utf-8")
(HERE / "image-1080x1080.html").write_text(scene(1080, 1080, L2), encoding="utf-8")
print("written")
