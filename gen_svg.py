#!/usr/bin/env python3
"""Generate light_mode.svg + dark_mode.svg for the GitHub profile card.

Static identity card (no stats section). Layout rules:
  * generic `monospace` (the old ConsolasFallback @font-face fell back to a
    proportional font off-Windows -> keys drifted, dot-leaders misaligned).
  * every VALUE is pinned to absolute x=VAL so it forms one clean vertical
    column regardless of font metrics.
  * avatar is ASCII art generated from the real profile picture.
  * only the personal (icloud) email is shown -- no pro/pasteur address.
  * no GitHub Stats section.
"""

AVATAR = [
    "#*++#*##*###%####%###%%#*####**##+",
    "**+*##%*#######*+++++*%%%#%%***##+",
    "***#*%%*#%%#****+++++=:-+#%%%#**#+",
    "=*#*###%%%*++-::-+*++*.   -*%##*#*",
    "#++###%%+:        =+*-     .+%##*+",
    "%%#+##%#-        .+*+.     :++%##+",
    "*%%*+#%=..       =**+      :=:%%%+",
    "*+#%%*%- -       +=...     -- +%%+",
    "%%+*%%*: --        +.*-.   -: -*%*",
    "%%%**#+  .=       .+:.- =- * =*=%#",
    "%%%%*-.   -.     -=-++**##:-:=:-#*",
    "%%=*-: .  ..  :: =#####*+*  -. -- ",
    "=- -.::   .:   : =*+#*++#*-#%%-.:-",
    " . -..: .  .. .::     -%%%%%### ::",
    "  .- -. ::        ::. %%%%%%%%#= :",
    "   :..=:.:-=:   ...  :%%%%%%=*#-  ",
]

FS   = 14
CW   = 8.43
AV_FS = 13
AV_LH = 19
AV_X  = 22
AV_Y0 = 90
X    = 380
VAL  = 648
W, H = 985, 420

ROWS = [
    (52,  'name', 'Zakary Azmani'),
    (96,  'key',  ('OS', 'macOS, Linux')),
    (118, 'key',  ('Location', 'Paris, FR')),
    (140, 'key',  ('Role', 'AI / LLM Engineer')),
    (162, 'key',  ('IDE', 'VSCode')),
    (202, 'key',  ('Languages.Programming', 'Python, TypeScript, SQL')),
    (224, 'key',  ('Languages.Computer', 'HTML, CSS, YAML, JSON')),
    (246, 'key',  ('Languages.Human', 'French, English')),
    (286, 'key',  ('Hobbies.Software', 'LLM Engineering, Open Source')),
    (308, 'key',  ('Hobbies.Hardware', 'Homelab, Mechanical Keyboards')),
    (348, 'sec',  'Contact'),
    (374, 'key',  ('Email', 'zakary.azmani@icloud.com')),
    (396, 'key',  ('GitHub', 'ZakITx')),
]

THEMES = {
    'light_mode.svg': dict(bg='#f6f8fa', name='#24292f', cc='#c2cfde', key='#953800',
                           val='#0a3069'),
    'dark_mode.svg':  dict(bg='#161b22', name='#c9d1d9', cc='#484f58', key='#ffa657',
                           val='#a5d6ff'),
}

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def render(t):
    p = []
    p.append('<?xml version="1.0" encoding="UTF-8"?>')
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'font-family="monospace" font-size="{FS}">')
    p.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}" rx="15"/>')
    p.append(f'<text x="{AV_X}" y="{AV_Y0}" fill="{t["key"]}" font-size="{AV_FS}">')
    for i, line in enumerate(AVATAR):
        p.append(f'<tspan x="{AV_X}" dy="{AV_LH if i else 0}">{esc(line)}</tspan>')
    p.append('</text>')
    for y, kind, payload in ROWS:
        if kind == 'name':
            p.append(f'<text x="{X}" y="{y}" font-size="18" font-weight="bold" '
                     f'fill="{t["name"]}">{esc(payload)}</text>')
        elif kind == 'sec':
            p.append(f'<text x="{X}" y="{y}" font-weight="bold" fill="{t["name"]}">'
                     f'- {payload} -</text>')
        elif kind == 'key':
            key, val = payload
            ndots = max(2, int((VAL - (X + len(key) * CW + 4)) / CW))
            colon_x = int(X + 16 + len(key) * CW)
            p.append(f'<text x="{X}" y="{y}" fill="{t["cc"]}">. </text>'
                     f'<text x="{X+16}" y="{y}" fill="{t["key"]}">{esc(key)}</text>'
                     f'<text x="{colon_x}" y="{y}" fill="{t["cc"]}">:</text>'
                     f'<text x="{colon_x+6}" y="{y}" fill="{t["cc"]}">{"."*ndots}</text>'
                     f'<text x="{VAL}" y="{y}" fill="{t["val"]}">{esc(val)}</text>')
    p.append('</svg>')
    return '\n'.join(p)

import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for fname, t in THEMES.items():
    open(fname, 'w').write(render(t))
    print('wrote', fname)

def strip(p):
    return re.sub(r'#[0-9a-f]{6}', 'C', open(p).read())
assert strip('light_mode.svg') == strip('dark_mode.svg'), 'light/dark differ structurally'
assert 'pasteur.fr' not in open('light_mode.svg').read(), 'pro email leaked!'
print('light/dark structurally identical: OK')
print('no pro email: OK')
