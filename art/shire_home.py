import numpy as np

from shire_land import GRASS, tufts

DOOR = (95, 137)


def round_window(canvas, cx, cy):
    canvas.paint(canvas.disc(cx, cy, 8.4), 'wood2')
    canvas.paint(canvas.disc(cx, cy, 7.4), 'wood0')
    pane = canvas.disc(cx, cy, 5.6)
    canvas.paint(pane, 'glass')
    canvas.paint(pane & (canvas.x + canvas.y - cx - cy < -4), 'shine')
    canvas.paint(pane & ((canvas.x == cx) | (canvas.y == cy)), 'wood1')
    canvas.paint(canvas.box(cx - 8, cy + 8, 17, 3), 'wood1')
    canvas.paint(canvas.box(cx - 8, cy + 8, 17, 1), 'wood0')
    for x in range(cx - 8, cx + 9):
        canvas.dot(x, cy + 7, 'leaf2' if x % 2 else 'leaf1')
        if x % 3 == 0:
            canvas.dot(x, cy + 6, ['coral', 'white', 'gold'][x // 3 % 3])


def door(canvas):
    cx, cy = DOOR
    ring = canvas.disc(cx, cy, 17.4) & ~canvas.disc(cx, cy, 13.4)
    angle = np.arctan2(canvas.y - cy, canvas.x - cx)
    canvas.paint(canvas.disc(cx, cy, 18.4), 'stone2')
    canvas.paint(ring, 'stone1')
    canvas.paint(ring & (canvas.y < cy) & (canvas.x > cx - 9), 'stone0')
    canvas.paint(ring & (np.mod(angle, np.pi / 9) < .075), 'stone2')
    canvas.paint(canvas.disc(cx, cy, 13.4), 'wood2')
    face = canvas.disc(cx, cy, 12.3)
    canvas.ramp(face, np.clip(.62 - (canvas.y - cy) / 36 + (canvas.x - cx) / 50, 0, .99), ['door1', 'door0'], .8)
    canvas.paint(face & ((canvas.x - cx) % 5 == 2), 'door1')
    canvas.paint(face & ((canvas.y == cy - 7) | (canvas.y == cy + 7)) & (canvas.x < cx + 4), 'wood2')
    canvas.paint(canvas.disc(cx, cy, 1.5), 'shine')


def facade(canvas):
    wall = canvas.disc(95, 158, 53, 42) & (canvas.y <= 154)
    canvas.paint(wall, 'wood2')
    inner = canvas.disc(95, 159, 50, 40) & (canvas.y <= 154)
    canvas.paint(canvas.disc(95, 158.5, 52, 41.5) & (canvas.y <= 154), 'wood0')
    canvas.paint(inner, 'wood1')
    plaster = canvas.disc(95, 160, 48.5, 39) & (canvas.y <= 154)
    canvas.ramp(plaster, np.clip((canvas.y - 121) / 14 + canvas.noise(9) * .3, 0, .99), ['plaster1', 'plaster0', 'plaster0'], .7)
    footing = plaster & (canvas.y > 148)
    canvas.paint(footing, 'stone1')
    canvas.paint(footing & (((canvas.x + (canvas.y // 3 % 2) * 3) % 7 == 0) | (canvas.y % 3 == 0)), 'stone2')
    for x in (52, 78, 112, 138):
        canvas.paint(plaster & canvas.box(x, 100, 2, 49), 'wood1')


def draw_home(canvas):
    mound = canvas.disc(95, 160, 92, 68) & (canvas.y <= 157)
    height = (158 - canvas.y) / 68
    slope = (canvas.x - 95) / 92
    light = .22 + height * .62 + slope * .2 + (canvas.noise(11) - .5) * .5
    canvas.ramp(mound, np.clip(light, 0, .99), GRASS, .8)
    tufts(canvas, mound & (canvas.y > 95), 150, 'grass0', 'grass3')
    facade(canvas)
    for x in range(44, 147):
        lip = 158 - 42 * np.sqrt(max(0, 1 - ((x - 95) / 53) ** 2))
        for drop in range(int(canvas.rng.integers(1, 5))):
            canvas.dot(x, min(lip - 1 + drop, 156), GRASS[max(0, 3 - drop)])
    door(canvas)
    round_window(canvas, 65, 139)
    round_window(canvas, 125, 139)
    chimney(canvas, 126, 80)
    canvas.paint(canvas.box(94, 118, 4, 5), 'wood2')
    canvas.paint(canvas.box(95, 119, 2, 3), 'lamp')


def chimney(canvas, x, y):
    stack = canvas.box(x, y, 11, 23)
    canvas.paint(stack, 'brick0')
    canvas.paint(stack & (canvas.x < x + 4), 'brick1')
    canvas.paint(stack & ((canvas.y - y) % 3 == 0), 'stone1')
    canvas.paint(stack & ((canvas.x + (canvas.y - y) // 3 % 2 * 2) % 4 == 0) & ((canvas.y - y) % 3 != 0), 'stone1')
    canvas.paint(canvas.box(x - 1, y - 2, 13, 3), 'stone0')
    canvas.paint(canvas.box(x - 1, y, 13, 1), 'stone2')
    for pot in (x + 1, x + 6):
        canvas.paint(canvas.box(pot, y - 6, 4, 4), 'brick0')
        canvas.paint(canvas.box(pot, y - 6, 1, 4), 'brick1')


def draw_smoke(canvas):
    rise = 73 - canvas.y
    centre = 129 + rise * .22 + np.sin(rise / 8) * (1 + rise * .06)
    spread = 1.5 + rise * .13
    edge = 1 - np.abs(canvas.x - centre) / spread
    density = edge * 1.5 + canvas.noise(4) * .9 - .35 - rise / 75
    plume = (rise > 0) & (edge > 0) & (density > canvas.bayer)
    canvas.paint(plume, 'smoke0')
    canvas.paint(plume & (canvas.x < centre) & (canvas.noise(3) > .45), 'smoke1')
