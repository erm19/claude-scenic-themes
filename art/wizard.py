import numpy as np

from pixels import Canvas, palette_css
from wizard_hall import TORCHES, draw_hall, project
from wizard_palette import SHADES
from wizard_props import SPELLBOOK, draw_props, stamp

WIDTH, HEIGHT = 320, 200
CANDLES = [(112, 34, 9, 0), (134, 58, 6, 1), (150, 22, 7, 2), (178, 44, 8, 1), (196, 20, 9, 0), (207, 66, 6, 2), (124, 84, 5, 2), (188, 82, 5, 0), (92, 14, 8, 1), (224, 40, 8, 2)]


def torch(x, y, z):
    left, top = (round(value) for value in project(x, y, z))
    size = max(1, round(9.5 / z * 1.6))
    flame = ''.join(f'<path d="M{left - half} {top - rise * size + size / 2}h{half * 2}" stroke="{color}" stroke-width="{size}"/>'
                    for rise, half, color in [(1, 2 * size, '#e8622c'), (2, 2 * size, '#ff9a3c'), (3, 1.5 * size, '#ffc35a'), (4, size, '#ff9a3c'), (5, .5 * size, '#e8622c'), (1.6, size, '#ffe9a0')])
    return (f'<circle cx="{left}" cy="{top - 2 * size}" r="{round(105 / z)}" fill="url(#fire)"/>'
            f'<path d="M{left} {top}v{4 * size}" stroke="#241826" stroke-width="{size * 2}"/><path d="M{left - 2 * size} {top + size / 2}h{4 * size}" stroke="#7a452c" stroke-width="{size}"/>'
            f'<g class="flame" style="transform-origin:{left}px {top}px;animation-delay:-{z:.1f}s">{flame}</g>')


def candle(x, y, height, group):
    return (f'<g class="float{group}"><circle cx="{x + 1.5}" cy="{y - 2}" r="11" fill="url(#candle)"/>'
            f'<path d="M{x + 1.5} {y}v{height}" stroke="#ead3a4" stroke-width="3"/><path d="M{x + 2.5} {y + 1}v{height - 1}" stroke="#a98a68" stroke-width="1"/>'
            f'<path d="M{x + 1.5} {y - 4}v4" stroke="#ff9a3c" stroke-width="2"/><path d="M{x + 1.5} {y - 3}v3" stroke="#fff0b8" stroke-width="1"/></g>')


def sparkles():
    rng = np.random.default_rng(4)
    spots = [(rng.integers(212, 262), rng.integers(108, 150)) for _ in range(12)] + [(rng.integers(136, 178), rng.integers(100, 132)) for _ in range(8)]
    return ''.join(f'<path class="spark" style="animation-delay:-{index * 1.3:.1f}s" d="M{x} {y}.5h1" stroke="{["#d7b5ff", "#f0b56b", "#7fe0d2"][index % 3]}"/>' for index, (x, y) in enumerate(spots))


hall = Canvas(WIDTH, HEIGHT, SHADES, 8)
draw_hall(hall)
draw_props(hall)
book = Canvas(20, 12, SHADES, 1)
stamp(book, SPELLBOOK, 0, 0)

STYLE = ('<style>' + palette_css('w', [(color,) for color in SHADES.values()], 0)
         + '.flame{animation:flicker 3.4s ease-in-out infinite alternate}.spark{animation:spark 8s ease-in-out infinite alternate}'
         '.float0{animation:bob 9s ease-in-out infinite alternate}.float1{animation:bob 12s ease-in-out infinite alternate-reverse}.float2{animation:bob 15s ease-in-out infinite alternate}'
         '.brew{animation:brew 7s ease-in-out infinite alternate}'
         '@keyframes flicker{from{transform:scale(1,.94)}to{transform:scale(.96,1.1)}}'
         '@keyframes bob{from{transform:translateY(-2px)}to{transform:translateY(4px)}}'
         '@keyframes spark{from{transform:translateY(5px);opacity:.25}to{transform:translateY(-7px);opacity:1}}'
         '@keyframes brew{from{opacity:.65}to{opacity:1}}</style>')


def glow(name, color, strength):
    return f'<radialGradient id="{name}"><stop stop-color="{color}" stop-opacity="{strength}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'


visible_torches = sorted((spot for spot in TORCHES if spot[2] > 3), key=lambda spot: -spot[2])

SCENE = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" preserveAspectRatio="xMidYMax slice" shape-rendering="crispEdges" fill="none" stroke-width="1.04">'
         '<defs>' + glow('fire', '#ff9a3c', .5) + glow('candle', '#ffc870', .42) + glow('brew', '#a56bff', .55) + '</defs>' + STYLE
         + hall.tiles('w') + ''.join(torch(*spot) for spot in visible_torches)
         + '<ellipse class="brew" cx="236" cy="146" rx="42" ry="30" fill="url(#brew)"/>'
         + ''.join(candle(*spot) for spot in CANDLES)
         + f'<g class="float1"><ellipse cx="157" cy="124" rx="24" ry="17" fill="url(#brew)"/><g transform="translate(147 118)">{book.tiles("w")}</g></g>'
         + sparkles() + '</svg>')
