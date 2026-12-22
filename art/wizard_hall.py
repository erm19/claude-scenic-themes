import numpy as np

from wizard_palette import COPPER, RUG, STONE

FOCAL, CENTRE_X, CENTRE_Y, EYE = 150, 160, 98, 1.6
HALF_WIDTH, SPRING, END = 3.0, 3.3, 19.5
BAY, FIRST_BAY = 3.4, 4.0
TORCHES = [(side * 2.65, 2.55, FIRST_BAY + BAY * (index + .5)) for side in (-1, 1) for index in range(-1, 5)]


def project(x, y, z):
    return CENTRE_X + x * FOCAL / z, CENTRE_Y - (y - EYE) * FOCAL / z


def cast_rays(canvas):
    dx, dy = (canvas.x + .5 - CENTRE_X) / FOCAL, (CENTRE_Y - canvas.y - .5) / FOCAL
    wall = HALF_WIDTH / np.maximum(np.abs(dx), 1e-6)
    floor = np.where(dy < 0, EYE / np.maximum(-dy, 1e-6), np.inf)
    rise = EYE - SPRING
    a, b, c = dx ** 2 + dy ** 2, 2 * dy * rise, rise ** 2 - HALF_WIDTH ** 2
    vault = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * np.maximum(a, 1e-9))
    side = np.where(EYE + dy * wall > SPRING, vault, wall)
    depth = np.minimum(np.minimum(side, floor), END)
    x, y = dx * depth, EYE + dy * depth
    kind = np.select([depth >= END, floor <= side, EYE + dy * wall > SPRING], ['end', 'floor', 'vault'], 'wall')
    return x, y, depth, kind


def arch(offset, height, half_width, sill, spring):
    return (np.abs(offset) < half_width) & (height > sill) & ((height < spring) | (offset ** 2 + (height - spring) ** 2 < half_width ** 2))


def light_level(x, y, z):
    glow = sum(1 / (1 + 1.15 * ((x - lx) ** 2 + (y - ly) ** 2 + (z - lz) ** 2)) for lx, ly, lz in TORCHES)
    return .13 + glow * .72 - np.clip(z - 8, 0, 12) * .006


def paint_view(canvas, mask):
    ridge = 92 + 7 * np.sin(canvas.x / 9) + 4 * np.sin(canvas.x / 3.7 + 1)
    canvas.ramp(mask, np.clip((canvas.y - 12) / 88, 0, .99), ['night0', 'night1', 'night2', 'night3'], .8)
    canvas.paint(mask & (canvas.rng.random(mask.shape) > .985) & (canvas.y < 75), 'snow0')
    canvas.paint(mask & (canvas.y > ridge), 'snow1')
    canvas.paint(mask & (canvas.y > ridge) & (canvas.y < ridge + 5), 'snow0')
    canvas.paint(mask & (canvas.y > ridge + 13), 'night2')


def draw_windows(canvas, offset, y, left):
    canvas.paint(left & arch(offset, y, 1.0, .85, 2.35), 'stone5')
    canvas.paint(left & arch(offset, y, .92, .92, 2.35), 'stone1')
    glass = left & arch(offset, y, .84, 1.0, 2.35)
    paint_view(canvas, glass)
    canvas.paint(glass & ((np.abs(offset) < .035) | (np.abs(np.mod(y - 1, .56)) < .035)), 'stone1')


def draw_banners(canvas, offset, y, right, level):
    tail = .95 + np.abs(offset) * .45
    cloth = right & (np.abs(offset) < .72) & (y < 3.02) & (y > tail)
    canvas.ramp(cloth, np.clip(level * .95 + .16 + np.sin(offset * 9) * .06, 0, .99), list(RUG)[1:], .5)
    edge = cloth & ((np.abs(offset) > .61) | (y < tail + .1) | (y > 2.92))
    canvas.ramp(edge, np.clip(level + .15, 0, .99), list(COPPER)[1:], .5)
    moon = (offset ** 2 + (y - 2.2) ** 2 < .15) & ((offset + .17) ** 2 + (y - 2.28) ** 2 > .115)
    star = np.abs(offset) ** .6 + np.abs(y - 1.52) ** .6 < .42
    canvas.paint(cloth & (moon | star), 'copper3')
    canvas.paint(right & (np.abs(offset) < .86) & (np.abs(y - 3.06) < .05), 'copper2')


def draw_floor(canvas, x, z, floor, level):
    tiles = (np.mod(z, 1.0) < .05) | (np.mod(x + .5, 1.0) < .035)
    canvas.ramp(floor, np.clip(level - .05 - (tiles & (z < 9)) * .13, 0, .99), list(STONE)[:7], .3)
    height = (x + HALF_WIDTH) * .8
    beam = np.mod(z - .3 * (x + HALF_WIDTH) - FIRST_BAY + BAY / 2, BAY) - BAY / 2
    moonlit = floor & arch(beam, height, .84, 1.0, 2.35) & (np.abs(beam) > .05)
    canvas.ramp(moonlit, np.clip(level + .1, 0, .99), ['moon0', 'moon1'], .35)
    rug = floor & (np.abs(x) < 1.05)
    canvas.ramp(rug, np.clip(level * 1.05 + .02, 0, .99), list(RUG), .4)
    canvas.ramp(rug & (np.abs(np.abs(x) - .9) < .06), np.clip(level + .1, 0, .99), list(COPPER), .4)
    diamond = np.abs(x) / .42 + np.abs(np.mod(z, 1.7) - .85) / .6
    canvas.paint(rug & (np.abs(diamond - .85) < .11) & (z < 11), 'copper1')


def draw_end(canvas, x, y, end):
    canvas.ramp(end, np.clip(.34 + y * .02, 0, .99), list(STONE)[:6], .4)
    canvas.paint(end & arch(x, y, 2.1, .9, 3.1), 'stone5')
    glass = end & arch(x, y, 1.85, 1.15, 3.1)
    canvas.ramp(glass, np.clip((4.9 - y) / 4, 0, .99), ['night1', 'night2', 'night3'], .7)
    canvas.paint(glass & ((x - .5) ** 2 + (y - 3.5) ** 2 < .42), 'snow0')
    canvas.paint(glass & (y < 1.8 + .4 * np.sin(x * 3)), 'snow1')
    canvas.paint(glass & (np.abs(np.abs(x) - .62) < .07), 'stone1')


def draw_hall(canvas):
    x, y, z, kind = cast_rays(canvas)
    level = light_level(x, y, z)
    offset = np.mod(z - FIRST_BAY + BAY / 2, BAY) - BAY / 2
    pillar = np.abs(offset) > BAY / 2 - .34
    masonry = np.isin(kind, ['wall', 'vault'])
    course = np.floor(y / .42)
    joints = (np.mod(y, .42) < .045) | (np.mod(z + course * .45, .9) < .05)
    grain = (canvas.noise(3) - .5) * .12
    canvas.ramp(masonry, np.clip(level + grain - (joints & (z < 9.5)) * .14 + pillar * .1, 0, .99), list(STONE), .32)
    rib = masonry & (np.abs(np.abs(offset) - (BAY / 2 - .34)) < .035)
    canvas.paint(rib, 'stone1')
    cornice = (kind == 'wall') & (np.abs(y - 3.24) < .06)
    canvas.ramp(cornice, np.clip(level + .15, 0, .99), list(STONE), .4)
    draw_windows(canvas, offset, y, (kind == 'wall') & (x < 0) & ~pillar)
    draw_banners(canvas, offset, y, (kind == 'wall') & (x > 0) & ~pillar, level)
    draw_floor(canvas, x, z, kind == 'floor', level)
    draw_end(canvas, x, y, kind == 'end')
