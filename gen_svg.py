#!/usr/bin/env python3
"""Generate light_mode.svg + dark_mode.svg for the GitHub profile card.

Static identity card, no portrait (user dropped the ASCII art), no stats.
Layout rules:
  * generic `monospace` (the old ConsolasFallback @font-face fell back to a
    proportional font off-Windows -> keys drifted, dot-leaders misaligned).
  * a small layout engine picks X (key column) and VAL (value column) so the
    whole key/leader/value block is horizontally centered in the card, and
    every value shares one pinned x -> a clean vertical column.
  * only the personal (icloud) email is shown -- no pro/pasteur address.
"""

FS  = 14          # main font size
CW  = 8.43        # monospace char width at 14px (measured)
NAME_FS = 18      # title font
W   = 985         # card width (GitHub profile banner)

# logical rows: ('name'|'key'|'section'|'gap', text)
ROWS = [
    ('name',    'Zakary Azmani'),
    ('gap',     20),
    ('key',     ('OS', 'macOS, Linux')),
    ('key',     ('Location', 'Paris, FR')),
    ('key',     ('Role', 'AI / LLM Engineer')),
    ('key',     ('IDE', 'VSCode')),
    ('gap',     13),
    ('key',     ('Languages.Programming', 'Python, TypeScript, SQL')),
    ('key',     ('Languages.Computer', 'HTML, CSS, YAML, JSON')),
    ('key',     ('Languages.Human', 'French, English')),
    ('gap',     13),
    ('key',     ('Hobbies.Software', 'LLM Engineering, Open Source')),
    ('key',     ('Hobbies.Hardware', 'Homelab, Mechanical Keyboards')),
    ('key',     ('Hobbies.Music', 'Computer-Assisted Music Production, DJing')),
    ('gap',     18),
    ('section', 'Contact'),
    ('gap',     12),
    ('key',     ('Email', 'zakary.azmani@icloud.com')),
    ('key',     ('GitHub', 'ZakITx')),
]

STEP = 21         # vertical rhythm between rows

THEMES = {
    'light_mode.svg': dict(bg='#f6f8fa', name='#24292f', cc='#c2cfde', key='#953800',
                           val='#0a3069'),
    'dark_mode.svg':  dict(bg='#161b22', name='#c9d1d9', cc='#484f58', key='#ffa657',
                           val='#a5d6ff'),
}

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

# ---- layout engine --------------------------------------------------------
PREFIX = 2 * CW            # width of the ". " bullet at the row start
COLON  = CW                # width of the ":" drawn after each key
keys  = [p[0] for kind, p in ROWS if kind == 'key']
vals  = [p[1] for kind, p in ROWS if kind == 'key']
max_key_w = max(len(k) for k in keys) * CW          # widest key
max_val_w = max(len(v) for v in vals) * CW          # widest value
LEADER  = 26                                         # dot-leader width
key_col = PREFIX + max_key_w + COLON + LEADER        # bullet+key+colon+leader
content_w = key_col + max_val_w
X    = (W - content_w) / 2                           # center the block
VAL  = X + key_col
TOP  = 64                                            # first baseline (name)

# assign y per row
y = TOP
layout = []
for kind, p in ROWS:
    if kind == 'gap':
        y += p
        continue
    layout.append((kind, p, y))
    y += STEP
last_y = y - STEP                                   # baseline of the last row
H = int(last_y + 40)                                # top ~46px, bottom ~40px

def leaders(yv, key, t):
    key_x   = X + PREFIX                          # key starts after the ". " bullet
    colon_x = int(key_x + len(key) * CW)          # colon right after the key
    start   = int(colon_x + COLON + 2)            # dots start after the colon
    ndots   = max(2, int((VAL - start) / CW))
    return (f'<text x="{colon_x}" y="{yv}" fill="{t["cc"]}">:</text>'
            f'<text x="{start}" y="{yv}" fill="{t["cc"]}">{"."*ndots}</text>')

def render(t):
    p = []
    p.append('<?xml version="1.0" encoding="UTF-8"?>')
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'font-family="monospace" font-size="{FS}">')
    p.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}" rx="15"/>')
    for kind, payload, yv in layout:
        x = int(X)
        if kind == 'name':
            p.append(f'<text x="{x}" y="{yv}" font-size="{NAME_FS}" font-weight="bold" '
                     f'fill="{t["name"]}">{esc(payload)}</text>')
        elif kind == 'section':
            p.append(f'<text x="{x}" y="{yv}" font-weight="bold" fill="{t["name"]}">'
                     f'- {payload} -</text>')
        elif kind == 'key':
            key, val = payload
            key_x = int(X + PREFIX)
            p.append(f'<text x="{x}" y="{yv}" fill="{t["cc"]}">. </text>'
                     f'<text x="{key_x}" y="{yv}" fill="{t["key"]}">{esc(key)}</text>'
                     + leaders(yv, key, t)
                     + f'<text x="{int(VAL)}" y="{yv}" fill="{t["val"]}">{esc(val)}</text>')
    p.append('</svg>')
    return '\n'.join(p)

import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
print(f"layout: X={X:.0f} VAL={VAL:.0f} key_col={key_col:.0f} H={H}")
for fname, t in THEMES.items():
    open(fname, 'w').write(render(t))
    print('wrote', fname)

def strip(p):
    return re.sub(r'#[0-9a-f]{6}', 'C', open(p).read())
assert strip('light_mode.svg') == strip('dark_mode.svg'), 'light/dark differ structurally'
assert 'pasteur.fr' not in open('light_mode.svg').read(), 'pro email leaked!'
assert 'Computer-Assisted Music Production' in open('light_mode.svg').read(), 'MAO missing'
assert 'DJing' in open('light_mode.svg').read(), 'DJing missing'
print('light/dark structurally identical: OK')
print('no pro email / MAO / DJing present: OK')
