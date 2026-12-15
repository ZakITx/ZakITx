#!/usr/bin/env python3
"""Generate light_mode.svg + dark_mode.svg for the GitHub profile card.

Layout rules that fix the reported problems:
  * font-family is generic `monospace` (the old `ConsolasFallback` @font-face
    with font-display:swap silently fell back to a *proportional* font on
    non-Windows viewers -> keys drifted and dot-leaders never aligned).
  * every VALUE is pinned to an absolute x (VAL). Keys/colons end well before
    VAL, so values form a perfect vertical column no matter the font metrics.
  * the dotted leaders are kept as faint decoration but are NOT relied on for
    alignment; today.py only rewrites the text of the id'd value nodes.
  * avatar is ASCII art generated from the actual profile picture.
  * only the personal (icloud) email is shown -- no pro/pasteur address.

today.py is left untouched: its svg_overwrite() rewrites the id'd <text> nodes
(repo_data, star_data, ...) and no-ops on the missing *_dots ids.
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

FS   = 14     # main font size
CW   = 8.43    # monospace char width at 14px (measured)
AV_FS = 13     # avatar font size
AV_LH = 19     # avatar line height
AV_X  = 22     # avatar left
AV_Y0 = 106    # avatar first baseline
X    = 380     # key column
VAL  = 648     # pinned value column
W, H = 985, 530

# (y, kind, payload)
ROWS = [
    (44, 'name', 'Zakary Azmani'),
    (74,  'key', ('OS', 'macOS, Linux')),
    (92,  'key', ('Location', 'Paris, FR')),
    (110, 'key', ('Role', 'AI / LLM Engineer')),
    (128, 'key', ('IDE', 'VSCode')),
    (146, 'key', ('Languages.Programming', 'Python, TypeScript, SQL')),
    (164, 'key', ('Languages.Computer', 'HTML, CSS, YAML, JSON')),
    (182, 'key', ('Languages.Human', 'French, English')),
    (200, 'key', ('Hobbies.Software', 'LLM Engineering, Open Source')),
    (218, 'key', ('Hobbies.Hardware', 'Homelab, Mechanical Keyboards')),
    (250, 'sec', 'Contact'),
    (272, 'key', ('Email', 'zakary.azmani@icloud.com')),
    (290, 'key', ('GitHub', 'ZakITx')),
    (322, 'sec', 'GitHub Stats'),
    (344, 'stat', ('Repos', 'repo_data', '7')),
    (362, 'stat', ('Stars', 'star_data', '6')),
    (380, 'stat', ('Commits', 'commit_data', '62')),
    (398, 'stat', ('Contributed', 'contrib_data', '8')),
    (416, 'stat', ('Followers', 'follower_data', '2')),
    (434, 'stat', ('Lines of Code', 'loc_data', '17,688')),
]

# special loc row: loc_data pinned, then loc_add / loc_del after
THEMES = {
    'light_mode.svg': dict(bg='#f6f8fa', name='#24292f', cc='#c2cfde', key='#953800',
                           val='#0a3069', add='#1a7f37', delc='#cf222e'),
    'dark_mode.svg':  dict(bg='#161b22', name='#c9d1d9', cc='#484f58', key='#ffa657',
                           val='#a5d6ff', add='#3fb950', delc='#f85149'),
}

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def leaders(y, key, t, ndots):
    """faint dotted leader between the colon and the pinned value column"""
    colon_x = int(X + len(key) * CW + 4)
    ndots = max(2, ndots)
    return f'<text x="{colon_x}" y="{y}" fill="{t["cc"]}">{"." * ndots}</text>'

def render(t):
    p = []
    p.append('<?xml version="1.0" encoding="UTF-8"?>')
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'font-family="monospace" font-size="{FS}">')
    p.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}" rx="15"/>')
    # avatar art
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
            p.append(f'<text x="{X}" y="{y}" fill="{t["cc"]}">. </text>'
                     f'<text x="{X+16}" y="{y}" fill="{t["key"]}">{esc(key)}</text>'
                     f'<text x="{int(X+16+len(key)*CW)}" y="{y}" fill="{t["cc"]}">:</text>'
                     + leaders(y, key, t, ndots)
                     + f'<text x="{VAL}" y="{y}" fill="{t["val"]}">{esc(val)}</text>')
        elif kind == 'stat':
            key, vid, vdefault = payload
            ndots = max(2, int((VAL - (X + len(key) * CW + 4)) / CW))
            if vid == 'loc_data':
                # LOC row: pinned total, then (+added -del) as own nodes
                p.append(f'<text x="{X}" y="{y}" fill="{t["key"]}">{esc(key)}</text>'
                         f'<text x="{int(X+len(key)*CW)}" y="{y}" fill="{t["cc"]}">:</text>'
                         + leaders(y, key, t, ndots)
                         + f'<text x="{VAL}" y="{y}" fill="{t["val"]}" id="{vid}">'
                           f'{esc(vdefault)}</text>'
                           f'<text x="{VAL+58}" y="{y}" fill="{t["cc"]}">(+</text>'
                           f'<text x="{VAL+78}" y="{y}" fill="{t["add"]}" id="loc_add">20,751</text>'
                           f'<text x="{VAL+126}" y="{y}" fill="{t["cc"]}"> -</text>'
                           f'<text x="{VAL+146}" y="{y}" fill="{t["delc"]}" id="loc_del">3,063</text>'
                           f'<text x="{VAL+196}" y="{y}" fill="{t["cc"]}">)</text>')
                continue
            p.append(f'<text x="{X}" y="{y}" fill="{t["key"]}">{esc(key)}</text>'
                     f'<text x="{int(X+len(key)*CW)}" y="{y}" fill="{t["cc"]}">:</text>'
                     + leaders(y, key, t, ndots)
                     + f'<text x="{VAL}" y="{y}" fill="{t["val"]}" id="{vid}">'
                       f'{esc(vdefault)}</text>')
    p.append('</svg>')
    return '\n'.join(p)

import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for fname, t in THEMES.items():
    open(fname, 'w').write(render(t))
    print('wrote', fname)

def strip(p):
    s = open(p).read()
    return re.sub(r'#[0-9a-f]{6}', 'C', s)
assert strip('light_mode.svg') == strip('dark_mode.svg'), 'light/dark differ structurally'
print('light/dark structurally identical: OK')
