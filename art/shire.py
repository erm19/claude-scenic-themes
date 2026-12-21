import numpy as np

from palette import CLOUD_SHADES, SHADES, SKY, SMOKE_SHADES
from pixels import Canvas, palette_css
from shire_garden import draw_garden
from shire_home import draw_home, draw_smoke
from shire_land import draw_land
from shire_tree import LANTERNS, draw_tree

WIDTH, HEIGHT, HORIZON = 320, 200, 128


def sky_rows():
    rows = []
    for index in range(len(SKY)):
        top = 0 if index == 0 else round((index - .5) * HORIZON / (len(SKY) - 1))
        rows.append(f'<path class="k{index}f" d="M0 {top}H{WIDTH}V{HORIZON + 10}H0Z"/>')
    for y in range(HORIZON):
        position = y / HORIZON * (len(SKY) - 1)
        nearest = int(position + .5)
        distance = position - nearest
        neighbour = nearest + (1 if distance > 0 else -1)
        if not 0 <= neighbour < len(SKY):
            continue
        share = round(abs(distance) * 8)
        if share < 1 or (share < 3 and y % 2):
            continue
        gap = {1: 7, 2: 3, 3: 3, 4: 1}[share]
        rows.append(f'<path class="k{neighbour}" d="M{(y * 2 + y // 2) % (gap + 1)} {y}.5H{WIDTH}" stroke-dasharray="1 {gap}"/>')
    return ''.join(rows)


def cloud(canvas, left, base, lobes):
    shape = np.zeros_like(canvas.cells, dtype=bool)
    for offset, rise, radius in lobes:
        lobe = canvas.disc(left + offset, base - rise, radius, radius * .8) & (canvas.y <= base)
        light = ((canvas.x - left - offset) * .45 - (canvas.y - base + rise)) / radius
        canvas.ramp(lobe, np.clip(.5 + light * .55, 0, .99), ['low', 'body', 'body', 'top'], .8)
        rim = lobe & ~canvas.disc(left + offset - 1.2, base - rise + 1, radius, radius * .8)
        canvas.paint(rim & (canvas.x > left + offset - radius * .3), 'rim')
        shape |= lobe
    height = base - canvas.y
    canvas.ramp(shape & (height < 5), np.clip(height / 6, 0, .99), ['base', 'low', 'low'], .9)


CLOUD_BANKS = [
    [(26, 40, [(0, 5, 11), (16, 11, 15), (34, 14, 17), (52, 8, 13), (66, 3, 8)]), (232, 30, [(0, 3, 8), (13, 8, 12), (29, 10, 13), (44, 4, 9)])],
    [(140, 58, [(0, 3, 7), (12, 7, 10), (25, 5, 8), (35, 2, 5)]), (286, 72, [(0, 3, 7), (11, 6, 9), (24, 3, 7)]), (4, 78, [(0, 3, 7), (12, 5, 8), (22, 2, 5)])],
]


def clouds():
    groups = []
    for index, bank in enumerate(CLOUD_BANKS):
        canvas = Canvas(WIDTH, 90, CLOUD_SHADES, 3 + index)
        for left, base, lobes in bank:
            cloud(canvas, left, base, lobes)
        groups.append(f'<g class="cloud{index}">{canvas.tiles("c")}</g>')
    return ''.join(groups)


def night_lights():
    rng = np.random.default_rng(12)
    stars = ''.join(f'M{rng.integers(0, WIDTH)} {rng.integers(0, 105)}.5h1' for _ in range(110))
    flies = ''.join(f'<path class="fly" style="animation-delay:-{rng.integers(0, 24)}s" d="M{rng.integers(4, WIDTH)} {rng.integers(125, 192)}.5h1"/>' for _ in range(26))
    glows = [(66, 139, 15), (124, 139, 15), (96, 122, 9), (219, 119, 6)] + [(x, y, 9) for x, y in LANTERNS]
    lamps = ''.join(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="url(#lamp)" stroke="none"/>' for x, y, radius in glows)
    return f'<path class="night" d="{stars}" stroke="#f5eed2"/>', f'<g class="night" stroke="#f4ef9a">{lamps}{flies}</g>'


STYLE = ('<style>' + palette_css('p', SHADES.values(), 0) + palette_css('c', CLOUD_SHADES.values(), 0) + palette_css('s', SMOKE_SHADES.values(), 0)
         + palette_css('k', SKY, 0) + ''.join(f'.k{index}f{{fill:{day};stroke:none}}' for index, (day, _) in enumerate(SKY))
         + '.orb{fill:#fff6d6}.halo{fill:#fbe7b4}.night{display:none}'
         '.cloud0{animation:drift 150s ease-in-out infinite alternate}.cloud1{animation:drift 210s ease-in-out infinite alternate-reverse}'
         '.smoke{animation:waft 9s ease-in-out infinite alternate}.fly{animation:hover 12s ease-in-out infinite alternate}'
         '@keyframes drift{from{transform:translateX(-14px)}to{transform:translateX(20px)}}'
         '@keyframes waft{from{transform:translate(0,0);opacity:.95}to{transform:translate(2px,-3px);opacity:.7}}'
         '@keyframes hover{from{transform:translate(-3px,2px);opacity:.3}to{transform:translate(4px,-4px);opacity:1}}'
         '@media (prefers-color-scheme:dark){' + palette_css('p', SHADES.values(), 1) + palette_css('c', CLOUD_SHADES.values(), 1)
         + palette_css('s', SMOKE_SHADES.values(), 1) + palette_css('k', SKY, 1)
         + ''.join(f'.k{index}f{{fill:{night}}}' for index, (_, night) in enumerate(SKY))
         + '.orb{fill:#f1eedb}.halo{fill:#2c405c}.night{display:inline}}</style>')

land = Canvas(WIDTH, HEIGHT, SHADES, 21)
draw_land(land)
draw_home(land)
draw_garden(land)
draw_tree(land)
smoke = Canvas(WIDTH, 100, SMOKE_SHADES, 5)
draw_smoke(smoke)
stars, lights = night_lights()

ORB = '<path class="halo" d="M197 74h14v2h4v3h3v4h2v12h-2v4h-3v3h-4v2h-14v-2h-4v-3h-3v-4h-2v-12h2v-4h3v-3h4Z"/><path class="orb" d="M199 78h10v2h3v3h2v10h-2v3h-3v2h-10v-2h-3v-3h-2v-10h2v-3h3Z"/>'

SCENE = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" preserveAspectRatio="xMidYMax slice" shape-rendering="crispEdges" fill="none" stroke-width="1.04">'
         '<defs><radialGradient id="lamp"><stop stop-color="#ffc85a" stop-opacity=".6"/><stop offset="1" stop-color="#ffb02e" stop-opacity="0"/></radialGradient></defs>'
         + STYLE + sky_rows() + stars + ORB + clouds() + f'<g class="smoke">{smoke.tiles("s")}</g>' + land.tiles('p') + lights + '</svg>')
