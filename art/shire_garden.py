import numpy as np


def path_stones(canvas):
    for step in range(8):
        progress = step / 7
        y = round(157 + progress * 40)
        x = 95 + 34 * progress ** 1.3 + 7 * np.sin(progress * 5)
        width, height = 4.5 + progress * 4.5, 1.3 + progress * .9
        canvas.paint(canvas.disc(x, y + 1, width, height), 'grass4')
        canvas.paint(canvas.disc(x, y, width, height), 'stone1')
        canvas.paint(canvas.disc(x - .6, y - .6, width - 1.2, height - .4), 'stone0')


def fence(canvas, start, end, y):
    canvas.paint(canvas.box(start, y + 3, end - start, 1), 'wood1')
    canvas.paint(canvas.box(start, y + 7, end - start, 1), 'wood1')
    for x in range(start, end, 4):
        canvas.paint(canvas.box(x, y, 2, 11), 'wood0')
        canvas.paint(canvas.box(x + 1, y + 1, 1, 10), 'wood1')
        canvas.dot(x, y + 11, 'grass4')
        canvas.dot(x + 1, y + 11, 'grass4')


def vegetable_rows(canvas):
    for row in range(3):
        y = 164 + row * 5
        canvas.paint(canvas.box(20 - row * 3, y, 52, 2), 'wood2')
        for x in range(22 - row * 3, 70 - row * 3, 6):
            canvas.paint(canvas.disc(x, y - 1, 2.4, 2), 'leaf3')
            canvas.paint(canvas.disc(x, y - 2, 1.6, 1.2), 'leaf1')
            canvas.dot(x, y - 2, 'leaf0')
            canvas.dot(x - 1, y - 1, 'leaf1')
            if row == 1:
                canvas.dot(x + 1, y, 'coral')


def sunflower(canvas, x, y, height):
    canvas.paint(canvas.box(x, y - height, 1, height), 'leaf3')
    canvas.dot(x + 1, y - height // 2, 'leaf1')
    canvas.dot(x - 1, y - height // 2 + 2, 'leaf1')
    canvas.paint(canvas.disc(x, y - height, 2.3), 'gold')
    canvas.paint(canvas.disc(x, y - height, 1), 'wood2')


def meadow_flowers(canvas):
    for _ in range(150):
        x, y = canvas.rng.integers(0, canvas.width), canvas.rng.integers(162, 199)
        if canvas.names[canvas.cells[y, x]].startswith('grass'):
            canvas.dot(x, y, canvas.rng.choice(['white', 'white', 'coral', 'gold', 'lilac']))


def draw_garden(canvas):
    path_stones(canvas)
    vegetable_rows(canvas)
    for x, height in [(12, 17), (18, 21), (24, 16), (165, 14), (171, 18)]:
        sunflower(canvas, x, 162, height)
    fence(canvas, 0, 92, 178)
    fence(canvas, 142, 190, 172)
    meadow_flowers(canvas)
