"""Flat SVG icons for Towering ad visuals (drawn for days 05, 08, 10; copied per folder, here for day 26).
Each function returns an <svg> string, viewBox 0 0 240 240. Colours: navy, orange, white, grey.
No electrical symbols anywhere (rule R5)."""
N, O, W, G, M = "#14385C", "#DB5224", "#FFFFFF", "#C9D3DE", "#EEF2F6"

def _svg(body, size=240, cls=""):
    return f'<svg class="ico {cls}" width="{size}" height="{size}" viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}</svg>'

def drop(cx, cy, s=1.0, c=O):
    return (f'<path transform="translate({cx} {cy}) scale({s})" fill="{c}" '
            'd="M0 -26 C0 -26 -17 -3 -17 8 A17 17 0 0 0 17 8 C17 -3 0 -26 0 -26Z"/>')

def tap(size=240, ink=N, base=G):
    b = (f'<rect x="40" y="204" width="160" height="14" rx="7" fill="{base}"/>'
         f'<rect x="150" y="62" width="46" height="74" rx="12" fill="{ink}"/>'
         f'<rect x="58" y="82" width="104" height="30" rx="15" fill="{ink}"/>'
         f'<rect x="58" y="82" width="30" height="62" rx="12" fill="{ink}"/>'
         f'<rect x="164" y="36" width="18" height="34" rx="6" fill="{ink}"/>'
         f'<rect x="136" y="26" width="74" height="18" rx="9" fill="{ink}"/>'
         + drop(73, 178, 1.0))
    return _svg(b, size)

def heater(size=240, ink=N, base=G, hi=W):
    b = (f'<ellipse cx="120" cy="214" rx="78" ry="11" fill="{O}" opacity=".9"/>'
         f'<rect x="92" y="168" width="14" height="40" rx="5" fill="{ink}"/>'
         f'<rect x="134" y="168" width="14" height="40" rx="5" fill="{ink}"/>'
         f'<rect x="66" y="18" width="108" height="160" rx="54" fill="{ink}"/>'
         f'<rect x="84" y="46" width="12" height="100" rx="6" fill="{hi}" opacity=".22"/>'
         
         + drop(188, 170, 0.8))
    return _svg(b, size)

def ac(size=240, ink=N, body=W, mesh=G):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#8E9DAD"/>' for x, y in
                   [(58, 84), (92, 96), (130, 80), (168, 94), (196, 82), (76, 104), (150, 106), (112, 102)])
    b = (f'<rect x="18" y="52" width="204" height="96" rx="22" fill="{body}" stroke="{ink}" stroke-width="8"/>'
         f'<rect x="40" y="72" width="160" height="40" rx="8" fill="{mesh}"/>'
         + "".join(f'<line x1="{x}" y1="74" x2="{x}" y2="110" stroke="#AEBBC9" stroke-width="3"/>' for x in range(56, 200, 16))
         + dots +
         f'<rect x="40" y="124" width="160" height="10" rx="5" fill="{ink}"/>'
         f'<path d="M60 170 q16 14 0 28 M120 170 q16 14 0 28 M180 170 q16 14 0 28" stroke="{O}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return _svg(b, size)

def door(size=240, ink=N, panel=M):
    b = (f'<rect x="66" y="16" width="124" height="208" rx="8" fill="{panel}" stroke="{ink}" stroke-width="8"/>'
         f'<rect x="88" y="40" width="80" height="66" rx="6" fill="none" stroke="{ink}" stroke-width="5" opacity=".35"/>'
         f'<rect x="88" y="128" width="80" height="72" rx="6" fill="none" stroke="{ink}" stroke-width="5" opacity=".35"/>'
         f'<rect x="150" y="116" width="30" height="12" rx="6" fill="{ink}"/>'
         f'<rect x="56" y="44" width="20" height="36" rx="4" fill="{ink}"/>'
         f'<rect x="56" y="160" width="20" height="36" rx="4" fill="{ink}"/>'
         f'<path d="M40 40 q-14 22 0 44 M22 30 q-20 32 0 64" stroke="{O}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return _svg(b, size)

def crack(size=240, ink=N, wall=M):
    b = (f'<rect x="18" y="22" width="204" height="196" rx="18" fill="{wall}" stroke="{ink}" stroke-width="8"/>'
         f'<rect x="40" y="44" width="70" height="80" rx="6" fill="none" stroke="{ink}" stroke-width="6" opacity=".3"/>'
         f'<path d="M150 40 l-16 34 l20 24 l-22 32 l16 28 l-12 38" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="M154 98 l18 10 M138 158 l-16 8" stroke="{O}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return _svg(b, size)

def wrench(size=240, ink=N, bg=W):
    b = (f'<g transform="rotate(-40 120 120)">'
         f'<rect x="106" y="88" width="28" height="140" rx="14" fill="{ink}"/>'
         f'<circle cx="120" cy="66" r="46" fill="{ink}"/>'
         f'<rect x="104" y="6" width="32" height="56" rx="6" fill="{bg}"/>'
         f'</g><circle cx="186" cy="186" r="18" fill="{O}"/>')
    return _svg(b, size)

def report(size=240, ink=N, paper=W):
    b = (f'<rect x="44" y="26" width="152" height="196" rx="18" fill="{paper}" stroke="{ink}" stroke-width="8"/>'
         f'<rect x="92" y="14" width="56" height="26" rx="10" fill="{ink}"/>'
         f'<rect x="68" y="62" width="104" height="70" rx="8" fill="{G}"/>'
         f'<circle cx="96" cy="86" r="10" fill="{W}"/>'
         f'<path d="M72 128 l30 -26 l22 18 l18 -14 l26 22 z" fill="#8E9DAD"/>'
         f'<rect x="68" y="150" width="104" height="10" rx="5" fill="{G}"/>'
         f'<rect x="68" y="172" width="70" height="10" rx="5" fill="{G}"/>'
         f'<circle cx="182" cy="190" r="30" fill="{O}"/>'
         f'<path d="M168 190 l10 10 l20 -20" stroke="{W}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return _svg(b, size)

def calendar(size=240, ink=N, paper=W, mark=None, label=None):
    cells = "".join(f'<rect x="{50+c*36}" y="{110+r*30}" width="22" height="16" rx="4" fill="{G}"/>'
                    for r in range(3) for c in range(4))
    b = (f'<rect x="30" y="40" width="180" height="176" rx="22" fill="{paper}"/>'
         f'<path d="M30 62 a22 22 0 0 1 22 -22 h136 a22 22 0 0 1 22 22 v28 h-180z" fill="{O}"/>'
         f'<rect x="70" y="22" width="16" height="38" rx="8" fill="{ink}"/>'
         f'<rect x="154" y="22" width="16" height="38" rx="8" fill="{ink}"/>'
         + (f'<text x="120" y="196" text-anchor="middle" font-family="IBM Plex Sans Arabic" font-weight="700" font-size="104" fill="{ink}">{label}</text>' if label else cells) +
         (f'<circle cx="{50+3*36+11}" cy="{110+2*30+8}" r="22" fill="none" stroke="{O}" stroke-width="7"/>' if mark and not label else ""))
    return _svg(b, size)

def house_check(size=240, ink=N, fill=W):
    b = (f'<path d="M120 28 L212 104 V206 a12 12 0 0 1 -12 12 H40 a12 12 0 0 1 -12 -12 V104 Z" fill="{fill}" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M84 134 l26 26 l50 -52" stroke="{O}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return _svg(b, size)

def house_heart(size=240, ink=N, fill=W):
    b = (f'<path d="M120 28 L212 104 V206 a12 12 0 0 1 -12 12 H40 a12 12 0 0 1 -12 -12 V104 Z" fill="{fill}" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M120 186 C 70 152 72 112 98 108 C 110 106 118 114 120 122 C 122 114 130 106 142 108 C 168 112 170 152 120 186Z" fill="{O}"/>')
    return _svg(b, size)

def phone_photo(size=240, ink=N, screen=W):
    b = (f'<rect x="58" y="14" width="124" height="212" rx="24" fill="{ink}"/>'
         f'<rect x="70" y="40" width="100" height="150" rx="10" fill="{screen}"/>'
         f'<rect x="80" y="54" width="80" height="60" rx="6" fill="{G}"/>'
         f'<path d="M84 110 l24 -22 l18 14 l14 -10 l20 18 z" fill="#8E9DAD"/>'
         f'<rect x="104" y="202" width="32" height="8" rx="4" fill="{screen}" opacity=".5"/>'
         f'<path d="M150 124 h56 a14 14 0 0 1 14 14 v30 a14 14 0 0 1 -14 14 h-30 l-18 16 v-16 h-8 a14 14 0 0 1 -14 -14 v-30 a14 14 0 0 1 14 -14z" fill="{O}"/>'
         f'<circle cx="164" cy="153" r="5" fill="{W}"/><circle cx="178" cy="153" r="5" fill="{W}"/><circle cx="192" cy="153" r="5" fill="{W}"/>')
    return _svg(b, size)

def bookmark(size=60, c=O):
    return f'<svg class="bm" width="{size}" height="{size}" viewBox="0 0 60 60"><path d="M14 6 h32 a4 4 0 0 1 4 4 v44 l-20 -14 l-20 14 v-44 a4 4 0 0 1 4 -4z" fill="{c}"/></svg>'

# Added for days 26 and 30 (copied per folder): floor + glass, building, clock, tools.
def glass(size=240, ink=N, pane=M):
    # window with four panes, a squeegee wiping a clean streak, marble floor line below
    b = (f'<rect x="34" y="20" width="172" height="150" rx="10" fill="{pane}" stroke="{ink}" stroke-width="8"/>'
         f'<line x1="120" y1="22" x2="120" y2="168" stroke="{ink}" stroke-width="6"/>'
         f'<line x1="36" y1="95" x2="204" y2="95" stroke="{ink}" stroke-width="6"/>'
         f'<path d="M54 40 l40 -0 M54 52 l24 0" stroke="{W}" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M136 110 q30 -8 56 6 v40 h-56z" fill="{W}" opacity=".9"/>'
         f'<rect x="150" y="104" width="54" height="14" rx="6" fill="{O}" transform="rotate(-12 177 111)"/>'
         f'<rect x="172" y="114" width="12" height="54" rx="6" fill="{ink}" transform="rotate(-12 177 111)"/>'
         f'<rect x="14" y="196" width="212" height="24" rx="6" fill="{G}"/>'
         f'<path d="M40 208 h40 M110 208 h20 M160 208 h46" stroke="{W}" stroke-width="5" stroke-linecap="round"/>')
    return _svg(b, size)

def marble(size=240, ink=N, tile=W):
    # 2x2 marble tiles with veins and a shine sparkle
    b = (f'<rect x="20" y="40" width="200" height="180" rx="16" fill="{tile}" stroke="{ink}" stroke-width="8"/>'
         f'<line x1="120" y1="42" x2="120" y2="218" stroke="{ink}" stroke-width="5" opacity=".5"/>'
         f'<line x1="22" y1="130" x2="218" y2="130" stroke="{ink}" stroke-width="5" opacity=".5"/>'
         f'<path d="M34 70 q30 10 40 40 q8 14 30 16 M140 150 q20 8 30 30 q10 16 34 22 M150 60 q12 30 50 40" stroke="{G}" stroke-width="5" fill="none" stroke-linecap="round"/>'
         f'<path d="M188 14 l8 22 l22 8 l-22 8 l-8 22 l-8 -22 l-22 -8 l22 -8z" fill="{O}"/>')
    return _svg(b, size)

def building(size=240, ink=N, fill=W):
    wins = "".join(f'<rect x="{62+c*44}" y="{58+r*40}" width="26" height="24" rx="4" fill="{G}"/>' for r in range(3) for c in range(3))
    b = (f'<rect x="44" y="30" width="152" height="190" rx="10" fill="{fill}" stroke="{ink}" stroke-width="8"/>'
         + wins +
         f'<rect x="100" y="178" width="40" height="42" rx="4" fill="{O}"/>'
         f'<rect x="14" y="212" width="212" height="10" rx="5" fill="{ink}"/>')
    return _svg(b, size)

def clock(size=240, ink=N, face=W):
    b = (f'<circle cx="120" cy="124" r="92" fill="{face}" stroke="{ink}" stroke-width="10"/>'
         + "".join(f'<rect x="116" y="42" width="8" height="18" rx="4" fill="{ink}" transform="rotate({a} 120 124)"/>' for a in range(0, 360, 30)) +
         f'<path d="M120 124 V70" stroke="{ink}" stroke-width="12" stroke-linecap="round"/>'
         f'<path d="M120 124 L160 146" stroke="{O}" stroke-width="12" stroke-linecap="round"/>'
         f'<circle cx="120" cy="124" r="10" fill="{O}"/>')
    return _svg(b, size)
