CAT = '''
..k.......k.......
..kk.....kk.......
..kkkkkkkkk.......
..kkkkkkkkk.......
..kGkkkkGkk.......
..kkkkkkkkk.......
...kkkpkkk........
....kkkkk.........
...kkkkkkk........
..kkkkkkkkk.......
..kkkkkkkkkk......
..kkkkkkkkkkk.....
..kkkkkkkkkkk.....
..kkkkkkkkkkkk....
..kkkkkkkkkkkk..kk
..kkkkkkkkkkkk...k
...kkkkkkkkkkk..kk
..kkk.kkkkkkkkkkk.
'''
SPELLBOOK = '''
..cccccc...cccccc..
.cCCCCCCc.cCCCCCCc.
.cCppppCCcCCppppCc.
.cCCCCCCCcCCCCCCCc.
.cCpppCCCcCCCpppCc.
.cCCCCCCCcCCCCCCCc.
.cCppppCCcCCppppCc.
.cCCCCCCCcCCCCCCCc.
.oCCCCCCCcCCCCCCCo.
.oocccccCcCcccccoo.
..ooooooocooooooo..
'''
SPRITE_NAMES = {'k': 'ink', 'G': 'teal', 'p': 'cream1', 'c': 'cream1', 'C': 'cream0', 'o': 'copper1'}


def stamp(canvas, sprite, left, top, scale=1):
    for row, line in enumerate(sprite.strip('\n').split('\n')):
        for column, letter in enumerate(line):
            if letter != '.':
                canvas.paint(canvas.box(left + column * scale, top + row * scale, scale, scale), SPRITE_NAMES[letter])


def draw_books(canvas, left, top):
    for index, (indent, width, name) in enumerate([(2, 30, 'rug3'), (0, 35, 'copper1'), (3, 29, 'potion1'), (1, 36, 'moon1')]):
        y = top + index * 6
        canvas.paint(canvas.box(left + indent, y, width, 6), 'ink')
        canvas.paint(canvas.box(left + indent, y, width - 1, 5), name)
        canvas.paint(canvas.box(left + indent + width - 5, y + 1, 5, 3), 'cream1')
        canvas.paint(canvas.box(left + indent + 5, y, 2, 5), 'copper2')


def draw_cauldron(canvas, cx, cy):
    canvas.paint(canvas.disc(cx, cy + 21, 28, 4), 'stone0')
    for x in (cx - 15, cx + 12):
        canvas.paint(canvas.box(x, cy + 14, 4, 8), 'ink')
    belly = canvas.disc(cx, cy + 4, 22, 15)
    canvas.paint(belly, 'ink')
    canvas.paint(canvas.disc(cx - 1, cy + 3, 19, 12), 'iron')
    canvas.paint(canvas.disc(cx - 10, cy + 2, 4, 6) & belly, 'steel')
    canvas.paint(canvas.disc(cx, cy - 8, 22, 5), 'steel')
    canvas.paint(canvas.disc(cx, cy - 8, 20, 4), 'ink')
    canvas.paint(canvas.disc(cx, cy - 8, 18, 3), 'potion1')
    for dx, dy, radius in [(-9, -9, 3), (2, -10, 4), (10, -8, 2.4), (-3, -7, 2)]:
        canvas.paint(canvas.disc(cx + dx, cy + dy, radius), 'potion0')
        canvas.dot(cx + dx - 1, cy + dy - 1, 'snow0')


def draw_bottles(canvas, x, y):
    for offset, name, height in [(0, 'teal', 7), (9, 'potion0', 9), (18, 'copper2', 6)]:
        canvas.paint(canvas.disc(x + offset, y - 3, 4, 4), 'ink')
        canvas.paint(canvas.disc(x + offset, y - 3, 3, 3), name)
        canvas.paint(canvas.box(x + offset - 1, y - height - 3, 3, height - 3), 'steel')
        canvas.paint(canvas.box(x + offset - 1, y - height - 4, 3, 2), 'cream1')
        canvas.dot(x + offset - 1, y - 4, 'snow0')


def draw_props(canvas):
    draw_books(canvas, 66, 158)
    stamp(canvas, CAT, 72, 140)
    draw_cauldron(canvas, 236, 162)
    draw_bottles(canvas, 270, 184)
