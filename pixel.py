#!/usr/bin/env python3
"""Workshop-and-workbench pixel banner for Awesome Craft Steam. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Warm olive and copper workshop (original palette, not a product colourway)
wall = ["#14120e", "#1a1812", "#221e16", "#2a241a", "#322c20", "#3a3426", "#423c2c"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0e0c0a")
r(0, 28, W, 1, "#5a4830")

title = "CRAFT STEAM"
tx, ty = 28, 2

def glyph(ch, x, y, col="#efe6d2"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#efe6d2")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#d4a574", "#c4b070", "#8fbf90", "#c4b8a0"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#5a4a32")
r(2, 28, 96, 5, "#2a2218")
r(2, 28, 96, 1, "#7a6848")

# Left: a compatibility crate with stacked translation layers
r(5, 14, 16, 12, "#1c1810")
r(5, 14, 16, 1, "#d4a574")
r(7, 17, 12, 2, "#2a2418")
r(8, 17, 4, 1, "#d4a574", "led")
r(7, 20, 12, 2, "#243018")
r(8, 20, 6, 1, "#8fbf90", "led2")
r(13, 19, 1, 1, "#c4b070")
r(7, 23, 8, 1, "#4a4030")

# Centre: a generic handheld on a stand (original silhouette, not a product)
r(28, 22, 22, 4, "#2a2218")
r(30, 15, 18, 11, "#1a1610")
r(30, 15, 18, 1, "#c4b070")
r(32, 17, 14, 7, "#12100c")
r(33, 18, 12, 5, "#243018")
r(34, 19, 4, 1, "#8fbf90", "glow")
r(39, 20, 5, 1, "#d4a574", "glow2")
r(31, 23, 3, 2, "#3a3428")
r(44, 23, 3, 2, "#3a3428")
r(32, 24, 1, 1, "#c4b8a0", "led")
r(45, 24, 1, 1, "#c4b8a0", "led3")

# pipes from crate to handheld
r(21, 18, 7, 1, "#94a380")
r(26, 18, 1, 4, "#94a380")

# Right: a library shelf and a small overlay meter board
r(56, 14, 16, 12, "#1c1810")
r(56, 14, 16, 1, "#8fbf90")
r(58, 17, 5, 3, "#2a2018")
r(59, 18, 3, 1, "#d4a574", "glow")
r(64, 17, 6, 3, "#1c2418")
r(65, 18, 4, 1, "#8fbf90", "glow2")
r(58, 21, 12, 3, "#242018")
r(59, 22, 10, 1, "#c4b070", "pulse")

r(76, 13, 19, 13, "#18140e")
r(76, 13, 19, 1, "#c4b8a0")
r(78, 16, 15, 2, "#243018")
r(78, 16, 9, 2, "#8fbf90", "led")
r(78, 19, 15, 2, "#2a2418")
r(78, 19, 12, 2, "#d4a574", "led2")
r(78, 22, 15, 2, "#201c14")
r(78, 22, 6, 2, "#c4b070", "led3")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; prefix ready, overlay on"
    f'<tspan class="blink">_</tspan></text>'
)


svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-steam.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
