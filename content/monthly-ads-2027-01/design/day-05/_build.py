"""Builds the day-05 Google image assets: one flat illustrated room, no text, no logo, no price.
image-1200x628.html (1.91:1 landscape) and image-1080x1080.html (1:1).
Run: python3 -I design/day-05/_build.py && node design/_render/render.mjs --batch design/day-05 --strict"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
N, O, W, G, M, F = "#14385C", "#DB5224", "#FFFFFF", "#C9D3DE", "#EEF2F6", "#DCE3EB"

def ac(x, y, w):
    h = w * 0.3
    return (f'<g transform="translate({x} {y})">'
            f'<rect width="{w}" height="{h}" rx="{h*0.24}" fill="{W}" stroke="{N}" stroke-width="9"/>'
            f'<rect x="{w*0.08}" y="{h*0.62}" width="{w*0.84}" height="{h*0.11}" rx="{h*0.05}" fill="{N}"/>'
            f'<circle cx="{w*0.9}" cy="{h*0.3}" r="{h*0.06}" fill="{O}"/>'
            + "".join(f'<path d="M{w*p} {h+26} q22 22 0 44" stroke="{O}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/>' for p in (0.25, 0.5, 0.75))
            + '</g>')

def vanity(x, y, w):
    # counter top at y; cabinet below; basin, faucet and mirror above
    ch = w * 0.42
    return (f'<g transform="translate({x} {y})">'
            f'<rect x="{w*0.3}" y="-290" width="{w*0.4}" height="150" rx="22" fill="{W}" stroke="{N}" stroke-width="7"/>'
            f'<path d="M{w*0.36} -262 l46 0" stroke="{G}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="{w*0.62}" y="-96" width="18" height="76" rx="7" fill="{N}"/>'
            f'<rect x="{w*0.62-26}" y="-108" width="70" height="14" rx="7" fill="{N}"/>'
            f'<rect x="{w*0.47}" y="-84" width="{w*0.15+18}" height="18" rx="9" fill="{N}"/>'
            f'<rect x="{w*0.47}" y="-84" width="18" height="34" rx="7" fill="{N}"/>'
            f'<path transform="translate({w*0.47+9} -30) scale(.62)" fill="{O}" d="M0 -26 C0 -26 -17 -3 -17 8 A17 17 0 0 0 17 8 C17 -3 0 -26 0 -26Z"/>'
            f'<path d="M{w*0.27} -14 h{w*0.46} a6 6 0 0 1 0 0 v6 a10 10 0 0 1 -10 10 h-{w*0.46-20} a10 10 0 0 1 -10 -10z" fill="{W}" stroke="{N}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="0" y="0" width="{w}" height="22" rx="8" fill="{N}"/>'
            f'<rect x="{w*0.04}" y="22" width="{w*0.92}" height="{ch}" rx="6" fill="{W}" stroke="{N}" stroke-width="7"/>'
            f'<line x1="{w/2}" y1="22" x2="{w/2}" y2="{22+ch}" stroke="{N}" stroke-width="6"/>'
            f'<rect x="{w/2-36}" y="{22+ch*0.3}" width="22" height="8" rx="4" fill="{N}"/>'
            f'<rect x="{w/2+14}" y="{22+ch*0.3}" width="22" height="8" rx="4" fill="{N}"/>'
            '</g>')

def door(x, y, w, h):
    return (f'<g transform="translate({x} {y})">'
            f'<rect x="-14" y="-14" width="{w+28}" height="{h+14}" rx="8" fill="{F}"/>'
            f'<rect width="{w}" height="{h}" rx="6" fill="{W}" stroke="{N}" stroke-width="8"/>'
            f'<rect x="{w*0.16}" y="{h*0.08}" width="{w*0.68}" height="{h*0.36}" rx="6" fill="none" stroke="{N}" stroke-width="5" opacity=".3"/>'
            f'<rect x="{w*0.16}" y="{h*0.52}" width="{w*0.68}" height="{h*0.4}" rx="6" fill="none" stroke="{N}" stroke-width="5" opacity=".3"/>'
            f'<rect x="{w*0.08}" y="{h*0.48}" width="{w*0.22}" height="14" rx="7" fill="{O}"/>'
            f'<rect x="{w-8}" y="{h*0.12}" width="16" height="40" rx="4" fill="{N}"/>'
            f'<rect x="{w-8}" y="{h*0.78}" width="16" height="40" rx="4" fill="{N}"/>'
            '</g>')

def toolbox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M40 0 v-26 a10 10 0 0 1 10 -10 h60 a10 10 0 0 1 10 10 v26" stroke="{O}" stroke-width="12" fill="none"/>'
            f'<rect x="0" y="0" width="160" height="90" rx="14" fill="{N}"/>'
            f'<rect x="0" y="30" width="160" height="10" fill="{W}" opacity=".18"/>'
            f'<rect x="66" y="22" width="28" height="22" rx="5" fill="{O}"/>'
            '</g>')

def plant(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M30 0 C 0 -40 10 -90 30 -110 C 50 -90 60 -40 30 0Z" fill="{N}" opacity=".85"/>'
            f'<path d="M30 0 C 60 -30 90 -40 100 -70 C 70 -72 40 -50 30 0Z" fill="{N}" opacity=".6"/>'
            f'<rect x="4" y="0" width="56" height="60" rx="10" fill="{O}"/>'
            '</g>')

def scene(w, h, layout):
    floor = h - layout["floor"]
    b = [f'<rect width="{w}" height="{h}" fill="{M}"/>',
         f'<rect y="{floor}" width="{w}" height="{h-floor}" fill="{F}"/>',
         f'<rect y="{floor-10}" width="{w}" height="10" fill="{N}" opacity=".12"/>',
         f'<circle cx="{layout["arc"][0]}" cy="{layout["arc"][1]}" r="{layout["arc"][2]}" fill="none" stroke="{O}" stroke-width="40" opacity=".12"/>']
    b.append(ac(*layout["ac"]))
    b.append(door(*layout["door"]))
    b.append(vanity(*layout["vanity"]))
    b.append(toolbox(*layout["toolbox"]))
    b.append(plant(*layout["plant"]))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(b)}</svg>'
    return (f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="render-size" content="{w}x{h}">'
            f'<style>html,body{{margin:0}}svg{{display:block}}</style></head><body>{svg}</body></html>')

L1 = dict(floor=118, arc=(1080, 60, 260), ac=(90, 70, 380), door=(880, 160, 190, 350), vanity=(500, 380, 300),
          toolbox=(140, 434, 0.9), plant=(1100, 450, 0.9))
L2 = dict(floor=200, arc=(980, 80, 300), ac=(150, 90, 470), door=(770, 430, 210, 450), vanity=(150, 660, 400),
          toolbox=(600, 790, 0.9), plant=(80, 820, 0.8))
(HERE / "image-1200x628.html").write_text(scene(1200, 628, L1), encoding="utf-8")
(HERE / "image-1080x1080.html").write_text(scene(1080, 1080, L2), encoding="utf-8")
print("written")
