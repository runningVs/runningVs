"""Draws the SVG pictures of the profile. Standard library only."""

CLAY, CLAY_DARK, LINE = "#b5452f", "#8f3322", "#f6e7d8"
SKY, PARTY = "#3f7fe0", "#1c8f82"
BOARD, LAMP, LAMP_OFF = "#14231d", "#ffc94a", "#1f3329"
FONT = "font-family=\"'Segoe UI',Helvetica,Arial,sans-serif\""

# 5x7 dot-matrix letters of the stadium board, one number per row.
GLYPHS = {
    "0": (14, 17, 19, 21, 25, 17, 14), "1": (4, 12, 4, 4, 4, 4, 14),
    "2": (14, 17, 1, 2, 4, 8, 31), "3": (31, 2, 4, 2, 1, 17, 14),
    "4": (2, 6, 10, 18, 31, 2, 2), "5": (31, 16, 30, 1, 1, 17, 14),
    "6": (6, 8, 16, 30, 17, 17, 14), "7": (31, 1, 2, 4, 8, 8, 8),
    "8": (14, 17, 17, 14, 17, 17, 14), "9": (14, 17, 17, 15, 1, 2, 12),
    "H": (17, 17, 17, 31, 17, 17, 17), "M": (17, 27, 21, 21, 17, 17, 17),
    "L": (16, 16, 16, 16, 16, 16, 31), "A": (14, 17, 17, 31, 17, 17, 17),
    "T": (31, 4, 4, 4, 4, 4, 4), "E": (31, 16, 16, 30, 16, 16, 31),
    "R": (30, 17, 17, 30, 20, 18, 17), "U": (17, 17, 17, 17, 17, 17, 14),
    "N": (17, 25, 21, 19, 17, 17, 17), "I": (14, 4, 4, 4, 4, 4, 14),
    "G": (14, 17, 16, 23, 17, 17, 14), "V": (17, 17, 17, 17, 17, 10, 4),
    "S": (15, 16, 16, 14, 1, 1, 30), "Y": (17, 17, 10, 4, 4, 4, 4),
}

# Vasily, pixel by pixel. o fur, s stripe, w white, k dark, r headband, p nose.
COLORS = {"o": "#f08a2c", "s": "#b9551a", "w": "#fff4e4", "k": "#2a1a14", "r": "#2f6fd6", "p": "#e8697a"}
BODY = """
...................o...o..
..................ooo.ooo.
oo................ooooooo.
.oo...............rrrrrrr.
..oo.............rookoookp
...oo..ososososooooowwwww.
....oooosososoooooowwwww..
.....oooosososoooooowww...
.....ooooooooooooooww.....
.....oooooooooooowww......
......ooowwwwwwwwww.......
"""
LEGS = (
    """
....oooo.........oooo.....
..ooo..............oooo...
.ww..................ooww.
..........................
""",
    """
.....oooo.......ooo.......
.....o..oo.....oo.oo......
....oo...ww...oo...ww.....
....ww........ww..........
""",
    """
......oooo.....ooo........
........ooo..ooo..........
.........oooooo...........
........ww..ww............
""",
    """
.....oooo.......oooo......
....oo.oo........o.oo.....
...oo...oo......oo..ww....
...ww....ww.....ww........
""",
)

# The crowd: a small head. f fur, e ears and mouth.
FAN = """
f.....f
ff...ff
fffffff
fkfffkf
fffefff
fffffff
ff...ff
"""
FURS = (("#f08a2c", "#7a3510"), ("#e9e2d6", "#d8838c"), ("#6d7f92", "#2c3844"),
        ("#f2c063", "#94591c"), ("#4b3f5c", "#e8a0b4"), ("#c9764f", "#5d2a16"))

# Vasily with his prize, seen from the front.
WINNER = """
.o.........o.
.oo.......oo.
.ooo.....ooo.
.ooooooooooo.
.rrrrrrrrrrr.
.ookoooookoo.
.ooowwpwwooo.
..oowwwwwoo..
...ooooooo...
..osowwwoso..
..ooowwwooo..
..osowwwoso..
..oowwwwwoo..
"""


def pixels(art, size, colors=COLORS):
    out = []
    for y, row in enumerate(art.strip("\n").split("\n")):
        x = 0
        while x < len(row):
            end = x
            while end < len(row) and row[end] == row[x]:
                end += 1
            if row[x] != ".":
                out.append(
                    f'<rect x="{x * size}" y="{y * size}" width="{(end - x) * size}" '
                    f'height="{size}" fill="{colors[row[x]]}"/>'
                )
            x = end
    return "".join(out)


def cat(size):
    legs = "".join(
        f'<g class="leg l{i}" transform="translate(0 {11 * size})">{pixels(art, size)}</g>'
        for i, art in enumerate(LEGS)
    )
    return f'<g shape-rendering="crispEdges">{legs}<g class="body">{pixels(BODY, size)}</g></g>'


def lamps(text, x, y, step, color=LAMP):
    """Dot-matrix text. Spaces are half a letter wide."""
    lit = []
    for char in text:
        if char == " ":
            x += step * 3
            continue
        for row, bits in enumerate(GLYPHS[char]):
            for col in range(5):
                if bits >> (4 - col) & 1:
                    lit.append(f"M{x + col * step:g} {y + row * step:g}h0")
        x += step * 6
    return f'<path d="{"".join(lit)}" stroke="{color}" stroke-width="{step * .82:g}" stroke-linecap="round"/>'


def lamps_width(text, step):
    return sum(step * (3 if char == " " else 6) for char in text) - 2 * step


def spell(minutes):
    return f"{minutes // 60} h {minutes % 60:02d} min"


def crowd(y, size, shift, count):
    """A row of cats. Every other one jumps on the opposite beat."""
    out = []
    gap = 800 / count
    for i in range(count):
        fur, detail = FURS[(i * 5 + shift) % len(FURS)]
        x = gap * i + (gap - 7 * size) / 2
        colors = {"f": fur, "e": detail, "k": "#17120f" if fur != "#4b3f5c" else "#ffd66b"}
        out.append(
            f'<g transform="translate({x:g} {y})"><g class="fan f{(i * 7 + shift) % 3}">'
            f'<path d="M0 {5 * size}h{7 * size}v{7 * size}h-{7 * size}z" fill="{fur}"/>{pixels(FAN, size, colors)}</g></g>'
        )
    return "".join(out)


def banner(late, alt):
    text = f"{late // 60}H {late % 60:02d}M LATE"
    step = 10
    left = (800 - lamps_width(text, step)) / 2
    name = "RUNNING VASILY"
    name_left = (800 - lamps_width(name, 5)) / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" role="img" aria-label="{alt}">
<style>
.leg{{opacity:0;animation:leg .44s steps(1) infinite}}
.l1{{animation-delay:-.33s}}.l2{{animation-delay:-.22s}}.l3{{animation-delay:-.11s}}
@keyframes leg{{0%{{opacity:1}}25%,100%{{opacity:0}}}}
.body{{animation:bob .44s steps(1) infinite}}
@keyframes bob{{0%,100%{{transform:none}}50%{{transform:translateY(7px)}}}}
.dash{{animation:run .6s linear infinite}}
@keyframes run{{to{{transform:translateX(-160px)}}}}
.fan{{animation:hop 1.2s steps(1) infinite}}
.f1{{animation-delay:-.4s}}.f2{{animation-delay:-.8s}}
@keyframes hop{{0%,100%{{transform:none}}30%{{transform:translateY(-8px)}}60%{{transform:none}}}}
@media (prefers-reduced-motion:reduce){{.leg,.body,.dash,.fan{{animation:none}}.l0{{opacity:1}}}}
</style>
<defs>
<pattern id="off" width="{step}" height="{step}" patternUnits="userSpaceOnUse" x="{left - step / 2:g}" y="{95 - step / 2:g}"><circle cx="{step / 2:g}" cy="{step / 2:g}" r="{step * .3:g}" fill="{LAMP_OFF}"/></pattern>
<clipPath id="frame"><rect width="800" height="500" rx="16"/></clipPath>
<clipPath id="stand"><rect width="800" height="308"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="800" height="500" fill="{SKY}"/>
<path d="M150 170V240M650 170V240" stroke="#1d3f86" stroke-width="16"/>
<rect x="34" y="18" width="732" height="168" rx="12" fill="{BOARD}"/>
{lamps(name, name_left, 36, 5, LINE)}
<rect x="50" y="90" width="700" height="80" fill="url(#off)"/>
{lamps(text, left, 95, step)}
<g clip-path="url(#stand)"><g shape-rendering="crispEdges">{crowd(206, 5, 0, 15)}</g>
<rect y="246" width="800" height="70" fill="#1d3f86"/>
<g shape-rendering="crispEdges">{crowd(256, 6, 2, 13)}</g></g>
<rect y="306" width="800" height="14" fill="{LINE}"/>
<rect y="320" width="800" height="180" fill="{CLAY}"/>
<path d="M0 336H800M0 488H800" stroke="{LINE}" stroke-width="3" opacity=".75"/>
<g class="dash" stroke="{CLAY_DARK}" stroke-width="6" stroke-linecap="round"><path d="M20 370h50M180 370h50M340 370h50M500 370h50M660 370h50M820 370h50M90 472h70M250 472h70M410 472h70M570 472h70M730 472h70M890 472h70"/></g>
<ellipse cx="400" cy="458" rx="92" ry="7" fill="{CLAY_DARK}"/>
<g transform="translate(309 352)">{cat(7)}</g>
</g>
</svg>
"""


def podium(best, alt):
    """The three smallest delays. The winner stands in the middle."""
    places = ((400, 212, "#ffc94a"), (160, 262, "#dfe6ee"), (640, 292, "#e39a5f"))
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 440" role="img" aria-label="{alt}">',
        '<style>.c{animation:fall 5s linear infinite}@keyframes fall{from{transform:translateY(-440px)}to{transform:none}}'
        '@media (prefers-reduced-motion:reduce){.c{animation:none}}</style>',
        f'<clipPath id="f"><rect width="800" height="440" rx="16"/></clipPath><g clip-path="url(#f)">'
        f'<rect width="800" height="440" fill="{PARTY}"/><g class="c">',
    ]
    confetti = (LAMP, "#ff7a59", LINE, "#7fd6a4")
    for i in range(44):  # two equal halves, so the loop has no jump
        n = i % 22
        x, y = n * 36 + n * n * 7 % 23, (n * n * 61 + n * 137) % 430 + 440 * (i // 22)
        out.append(f'<path d="M{x} {y}h9v14h-9z" fill="{confetti[n % 4]}" transform="rotate({n * 40} {x + 4} {y + 7})"/>')
    out.append(f'</g><g {FONT} text-anchor="middle" fill="{BOARD}">')
    for place, ((day, late), (x, y, color)) in enumerate(zip(best, places), 1):
        out.append(f'<g transform="translate({x - 65} {y - 130})" shape-rendering="crispEdges">{pixels(WINNER, 10)}</g>')
        out.append(f'<circle cx="{x}" cy="{y - 22}" r="17" fill="{color}" stroke="{BOARD}" stroke-width="3"/>')
        out.append(f'<text x="{x}" y="{y - 14}" font-size="22" font-weight="700">{place}</text>')
        out.append(f'<path d="M{x - 114} {y}h228V440h-228z" fill="{color}"/>')
        out.append(f'<text x="{x}" y="{y + 52}" font-size="34" font-weight="700">{spell(late)}</text>')
        out.append(f'<text x="{x}" y="{y + 86}" font-size="23">{day:%d %b %Y}</text>')
    out.append("</g></g></svg>\n")
    return "\n".join(out)


def track(runs, planned, alt):
    """One lane per run: the gun is on the left, the bar ends where the run really started."""
    row, top, x0, x1 = 34, 74, 128, 660
    height = top + row * len(runs) + 22
    best = min(late for _, late in runs)
    scale = (x1 - x0) / 1440
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {height}" role="img" aria-label="{alt}">',
        f'<rect width="800" height="{height}" rx="16" fill="{CLAY}"/><g {FONT} font-size="20" fill="{LINE}">',
    ]
    for hours in range(0, 25, 6):
        x = x0 + hours * 60 * scale
        label = planned if hours == 0 else f"+{hours} h"
        out.append(f'<text x="{x:g}" y="44" text-anchor="middle" font-weight="600">{label}</text>')
        out.append(f'<path d="M{x:g} 58V{height - 18}" stroke="{LINE}" stroke-width="{5 if hours == 0 else 1.5}" opacity="{1 if hours == 0 else .35}"/>')
    for index, (day, late) in enumerate(runs):
        y = top + row * index + row / 2
        end = x0 + late * scale
        color = LAMP if late == best else LINE
        weight = 700 if late == best else 400
        out.append(f'<text x="24" y="{y + 7:g}">{day:%d %b}</text>')
        out.append(f'<path d="M{x0} {y:g}H{end:g}" stroke="{color}" stroke-width="10"/>')
        out.append(f'<circle cx="{end:g}" cy="{y:g}" r="10" fill="{color}"/>')
        out.append(f'<text x="776" y="{y + 7:g}" text-anchor="end" fill="{color}" font-weight="{weight}">{late // 60}:{late % 60:02d}</text>')
    out.append("</g></svg>\n")
    return "\n".join(out)


# Race bibs: skill, what it is used for, colour of the strip.
SKILLS = (
    ("JavaScript", "no frameworks", "#ffc94a"),
    ("HTML, CSS", "light and dark themes", "#ff7a59"),
    ("PWA", "works offline", "#7fd6a4"),
    ("Node.js", "servers and tests", "#2fb7a3"),
    ("Python", "scripts and graphics", "#6fa8ff"),
    ("i18n", "EN, RU, ES", "#c79bf2"),
)


def skills(alt):
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 372" role="img" aria-label="{alt}">',
        f'<rect width="800" height="372" rx="16" fill="{SKY}"/><g {FONT} text-anchor="middle" fill="{BOARD}">',
    ]
    for i, (name, use, color) in enumerate(SKILLS):
        x, y = 24 + i % 3 * 256, 28 + i // 3 * 166
        tilt = (-1.5, 1, -.8, 1.2, -1, 1.6)[i]
        pins = "".join(f'<circle cx="{px}" cy="{py}" r="4.5" fill="{SKY}"/>' for px in (14, 226) for py in (14, 136))
        out.append(
            f'<g transform="translate({x} {y}) rotate({tilt} 120 75)"><rect width="240" height="150" rx="8" fill="#fffaf2"/>'
            f'<path d="M0 28V8a8 8 0 0 1 8-8h224a8 8 0 0 1 8 8v20z" fill="{color}"/>{pins}'
            f'<text x="120" y="83" font-size="35" font-weight="800">{name}</text>'
            f'<text x="120" y="116" font-size="20">{use}</text></g>'
        )
    out.append("</g></svg>\n")
    return "\n".join(out)
