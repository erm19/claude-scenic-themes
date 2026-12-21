import numpy as np

LEAVES = ['leaf4', 'leaf3', 'leaf2', 'leaf1', 'leaf0']
LANTERNS = [(238, 124), (252, 129), (287, 128), (303, 122)]


def trunk(canvas):
    flare = np.where(canvas.y > 158, np.maximum(canvas.y - 158, 0) ** 1.6 * .24, 0) + np.where(canvas.y < 126, (126 - canvas.y) * .3, 0)
    centre = 271 + 2.5 * np.sin(canvas.y / 13)
    body = (np.abs(canvas.x - centre) < 8 + flare) & (canvas.y > 100) & (canvas.y < 171 + canvas.noise(3) * 3)
    bark = canvas.noise(3) * .5 + np.sin((canvas.x - centre) * 1.5 + np.sin(canvas.y / 7) * 1.5) * .18
    canvas.paint(canvas.disc(268, 172, 31, 4.5) & (canvas.y > 168), 'grass4')
    canvas.ramp(body, np.clip(.36 - (canvas.x - centre) / 26 + bark - .05, 0, .99), ['wood2', 'wood1', 'wood0'], .5)
    canvas.paint(canvas.disc(270, 146, 2.6, 3.6), 'wood2')


def clump(canvas, x, y, radius, texture):
    ragged = ((canvas.x - x) / radius) ** 2 + ((canvas.y - y) / (radius * .78)) ** 2 + (texture - .5) * .9
    light = .47 + (-(canvas.x - x) * .42 - (canvas.y - y) * .85) / radius * .42 + (texture - .5) * .55 - (y - 82) * .0045
    canvas.ramp(ragged < 1, np.clip(light, 0, .99), LEAVES, .55)


def draw_tree(canvas):
    trunk(canvas)
    texture = canvas.noise(2) * .55 + canvas.noise(4) * .45
    clumps = []
    for ring, count in [(1, 15), (.68, 11), (.32, 6)]:
        for index in range(count):
            angle = index / count * 2 * np.pi + ring * 2
            clumps.append((271 + 43 * ring * np.cos(angle), 84 + 30 * ring * np.sin(angle), 11 + canvas.rng.integers(0, 5)))
    for x, y, radius in sorted(clumps, key=lambda spot: -spot[1]):
        clump(canvas, x, y, radius, texture)
    for x, y in LANTERNS:
        canvas.paint(canvas.box(x, y - 14, 1, 11), 'wood2')
        canvas.paint(canvas.box(x - 2, y - 3, 5, 7), 'wood2')
        canvas.paint(canvas.box(x - 1, y - 2, 3, 5), 'lamp')
    bench(canvas)


def bench(canvas):
    canvas.paint(canvas.box(290, 163, 24, 2), 'wood0')
    canvas.paint(canvas.box(290, 165, 24, 1), 'wood2')
    for x in (292, 310):
        canvas.paint(canvas.box(x, 165, 2, 7), 'wood1')
    canvas.paint(canvas.box(299, 159, 5, 4), 'brick0')
    canvas.paint(canvas.box(299, 159, 5, 1), 'white')
