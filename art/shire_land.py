import numpy as np

GRASS = ['grass4', 'grass3', 'grass2', 'grass1', 'grass0']


def ridge(canvas, base, waves):
    return base + sum(height * np.sin(canvas.x / length + phase) for height, length, phase in waves)


def tufts(canvas, mask, count, light, dark):
    spots = np.argwhere(mask)
    for y, x in spots[canvas.rng.choice(len(spots), count, replace=False)]:
        for dx, dy, name in [(0, 0, light), (1, -1, light), (2, 0, light), (1, 0, dark)]:
            if 0 <= y + dy < canvas.height and x + dx < canvas.width and mask[y + dy, x + dx]:
                canvas.dot(x + dx, y + dy, name)


def small_tree(canvas, x, y, radius):
    canvas.paint(canvas.box(x, y - 2, 1, 4), 'wood1')
    crown = canvas.disc(x, y - radius - 1, radius, radius * 1.05)
    light = .5 + ((canvas.x - x) * .4 - (canvas.y - y + radius + 1) * .8) / radius / 2.2
    canvas.ramp(crown, np.clip(light, 0, .99), ['leaf3', 'leaf2', 'leaf1'], .7)


def hedge(canvas, start, end, sag):
    for x in range(start[0], end[0]):
        progress = (x - start[0]) / (end[0] - start[0])
        y = round(start[1] + (end[1] - start[1]) * progress + sag * np.sin(progress * np.pi))
        canvas.dot(x, y, 'leaf3' if x % 3 else 'leaf2')
        canvas.dot(x, y - 1, 'leaf2' if x % 5 else 'leaf1')


def draw_bridge(canvas):
    arch = canvas.disc(214, 153, 15, 11) & (canvas.y <= 151)
    opening = canvas.disc(214, 154, 8, 7)
    courses = (canvas.x + (canvas.y // 2 % 2) * 2) % 5 == 0
    canvas.paint(arch & ~opening, 'stone1')
    canvas.paint(arch & ~opening & courses, 'stone2')
    canvas.paint(arch & ~canvas.disc(214, 155, 15, 11), 'stone0')
    canvas.paint(canvas.disc(214, 154, 9.4, 8.4) & ~opening & (canvas.y <= 151), 'stone0')


def draw_stream(canvas):
    middle = 214 + 13 * np.sin((canvas.y - 151) / 9) + (canvas.y - 151) * .15
    width = np.where(canvas.y < 150, 1 + (canvas.y - 128) * .16, 4 + (canvas.y - 150) * .16)
    middle = np.where(canvas.y < 151, 214 + 16 * np.sin((151 - canvas.y) / 7), middle)
    water = (np.abs(canvas.x - middle) < width) & (canvas.y > 128)
    bank = (np.abs(canvas.x - middle) < width + 1.5) & (canvas.y > 132)
    canvas.paint(bank, 'grass4')
    canvas.paint(water, 'water1')
    canvas.paint(water & ((canvas.x + canvas.y * 3) % 11 < 4) & (canvas.y % 3 == 0), 'water0')


def draw_land(canvas):
    far = canvas.y > ridge(canvas, 113, [(5, 31, .6), (3, 13, 2)])
    canvas.ramp(far, np.clip((canvas.y - 105) / 20, 0, .99), ['far0', 'far1'], .7)
    mid_line = ridge(canvas, 124, [(5, 38, 3.4), (2, 15, 1)])
    mid = canvas.y > mid_line
    canvas.ramp(mid, np.clip((canvas.y - mid_line) / 26 + canvas.noise(14) * .3 - .1, 0, .99), ['mid0', 'mid1', 'mid2'], .6)
    field = mid & (canvas.x > 150) & (canvas.x < 186) & (canvas.y - mid_line > 3) & (canvas.y - mid_line < 11)
    canvas.paint(field & ((canvas.x + canvas.y) % 4 == 0), 'gold')
    hedge(canvas, (138, 131), (196, 134), 3)
    hedge(canvas, (236, 128), (318, 131), -2)
    for x, y, radius in [(146, 127, 4), (153, 128, 3), (172, 126, 3), (190, 129, 4), (237, 126, 3), (20, 122, 4), (8, 124, 3), (308, 126, 4)]:
        small_tree(canvas, x, y, radius)
    draw_far_burrow(canvas)
    near_line = ridge(canvas, 146, [(3, 44, 2.2), (1.2, 11, 0)])
    near = canvas.y > near_line
    depth = (canvas.y - near_line) / 62
    canvas.ramp(near, np.clip(.86 - depth * .75 + (canvas.noise(17) - .5) * .5, 0, .99), GRASS, .75)
    draw_stream(canvas)
    draw_bridge(canvas)
    tufts(canvas, near & (canvas.y > 158) & (np.abs(canvas.x - 214) > 22), 230, 'grass0', 'grass3')


def draw_far_burrow(canvas):
    mound = canvas.disc(216, 126, 19, 16) & (canvas.y <= 124)
    canvas.ramp(mound, np.clip((126 - canvas.y) / 17 + (canvas.x - 216) * -.012, 0, .99), ['mid2', 'grass2', 'grass1', 'grass0'], .7)
    canvas.paint(canvas.disc(210, 120, 4.2) & (canvas.y <= 124), 'stone0')
    canvas.paint(canvas.disc(210, 120, 3.1), 'blue')
    canvas.paint(canvas.disc(219, 119, 2.3), 'wood1')
    canvas.paint(canvas.disc(219, 119, 1.3), 'glass')
    canvas.paint(canvas.box(224, 107, 3, 7), 'brick0')
