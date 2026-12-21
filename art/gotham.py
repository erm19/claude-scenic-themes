import random

random.seed(39)
GROUND = 1000
AMBER, TEAL, VIOLET = '#ffc04d', '#7ff0ea', '#a99bff'


def rect(x, y, w, h, fill, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'


def poly(points, fill):
    return f'<path d="M{" ".join(f"{x} {y}" for x, y in points)}Z" fill="{fill}"/>'


def window_pattern(name, color):
    cells = ''.join(
        rect(4 + 12 * col, 5 + 16 * row, 5, 9, color, f' opacity="{random.choice([.12, .5, .85, 1])}"')
        for row in range(5) for col in range(4))
    return f'<pattern id="{name}" width="48" height="80" patternUnits="userSpaceOnUse">{cells}</pattern>'


def far_skyline():
    x, outline = -20, 'M-20 1000'
    while x < 1620:
        width, top = random.randint(38, 84), random.randint(560, 730)
        step = width // 4
        outline += f'V{top + 26}H{x + step}V{top}H{x + width - step}V{top + 26}H{x + width}'
        x += width
    return f'<path d="{outline}V1000Z" fill="#2c070b"/>'


def tower(cx, top, width, body, glow, crown):
    left, half = cx - width / 2, width / 2
    parts = []
    if crown == 'spire':
        parts += [poly([(cx - 3, top - 70), (cx, top - 175), (cx + 3, top - 70)], '#c9c2b8'),
                  poly([(cx - half * .3, top - 45), (cx, top - 110), (cx + half * .3, top - 45)], '#6d6566'),
                  rect(cx - half * .45, top - 48, half * .9, 26, body), rect(cx - half * .72, top - 24, half * 1.44, 26, body)]
        beacon = top - 172
    elif crown == 'dome':
        parts += [poly([(cx - 3, top - half), (cx, top - half - 80), (cx + 3, top - half)], '#c9c2b8'),
                  f'<path d="M{left + 6} {top}A{half - 6} {half} 0 0 1 {cx + half - 6} {top}Z" fill="#5a5355"/>']
        parts += [f'<path d="M{cx} {top - half + 4}L{cx + offset} {top}" stroke="{glow}" stroke-width="2.5" opacity=".7"/>'
                  for offset in (-half * .6, -half * .3, 0, half * .3, half * .6)]
        beacon = top - half - 78
    else:
        parts += [rect(cx - half * scale, top - lift, half * 2 * scale, 24, body) for scale, lift in ((.8, 20), (.58, 40), (.34, 60))]
        beacon = top - 64
    parts += [rect(left, top, width, GROUND - top, body),
              rect(left, top, width * .14, GROUND - top, '#000', ' opacity=".28"'),
              rect(left - 7, top + 190, width + 14, GROUND - top, body),
              rect(left - 7, top + 190, width + 14, 5, '#fff', ' opacity=".12"')]
    shaft = {AMBER: 'shaftAmber', TEAL: 'shaftTeal', VIOLET: 'shaftViolet'}[glow]
    for index in range(4):
        parts.append(rect(round(left + width * (.2 + index * .17), 1), top + 18, round(width * .09, 1), 155, f'url(#{shaft})'))
    parts.append(rect(left + 6, top + 210, width - 12, 260, 'url(#winAmber)', ' opacity=".8"'))
    parts.append(f'<circle class="beacon" cx="{cx}" cy="{beacon}" r="5" fill="{glow}"/>')
    return ''.join(parts)


def low_rise(x, width, top, body, light):
    bays = max(2, width // 34)
    gap = width / bays
    doors = ''.join(f'<path d="M{x + gap * i + gap * .25:.0f} 985v-34a{gap * .25:.1f} {gap * .25:.1f} 0 0 1 {gap * .5:.1f} 0v34Z" fill="{light}"/>' for i in range(bays))
    return (rect(x, top, width, GROUND - top, body) + rect(x - 5, top - 8, width + 10, 10, '#a3927c')
            + rect(x + 8, top + 12, width - 16, 5, light, ' opacity=".6"') + doors)


def wheel(cx, cy, radius):
    spokes = ''.join(f'<path d="M{cx} {cy - radius}V{cy + radius}" transform="rotate({angle} {cx} {cy})"/>' for angle in range(0, 180, 18))
    return (f'<circle cx="{cx}" cy="{cy}" r="{radius + 14}" fill="url(#haloViolet)"/>'
            f'<path d="M{cx} {cy}L{cx - 45} 1000M{cx} {cy}L{cx + 45} 1000" stroke="#3a3350" stroke-width="7"/>'
            f'<g class="wheel" style="transform-origin:{cx}px {cy}px" stroke="#b9adff" stroke-width="2.5" fill="none">{spokes}'
            f'<circle cx="{cx}" cy="{cy}" r="{radius}" stroke-width="6"/><circle cx="{cx}" cy="{cy}" r="{radius * .55}"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="9" fill="#f1ecff"/>')


def airship(x, y, scale, name, sway):
    return (f'<g class="{name}"><g transform="translate({x} {y}) scale({scale})">'
            f'<g class="{sway}"><path d="M-5 24L-85 620H75L5 24Z" fill="url(#beam)"/></g>'
            '<path d="M50-8L88-30V30L50 8Z" fill="#5d6470"/><ellipse rx="74" ry="23" fill="#8d95a1"/>'
            '<path d="M-74 0A74 23 0 0 0 74 0Z" fill="#59606c"/><path d="M-66-8H60M-66 8H60" stroke="#444b56" stroke-width="1.5"/>'
            '<rect x="-20" y="20" width="36" height="10" rx="4" fill="#2f343c"/><circle cy="29" r="5" fill="#ffe2a0"/></g></g>')


def bat(x, y, scale):
    return (f'<path transform="translate({x} {y}) scale({scale})" d="M0 4C-8-6-20-10-34-6C-28-2-27 3-28 8C-22 4-17 5-14 10'
            'C-10 6-5 8 0 14C5 8 10 6 14 10C17 5 22 4 28 8C27 3 28-2 34-6C20-10 8-6 0 4Z" fill="#14060a"/>')


def shaft_gradient(name, color):
    return f'<linearGradient id="{name}" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".25" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity=".15"/></linearGradient>'


def halo(name, color, strength):
    return f'<radialGradient id="{name}"><stop offset=".55" stop-color="{color}" stop-opacity="{strength}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'


STYLE = '''<style>
.sway{animation:sway 26s ease-in-out infinite alternate}
.swayBack{animation:sway 34s ease-in-out infinite alternate-reverse}
.signal{transform-origin:640px 800px;animation:signal 40s ease-in-out infinite alternate}
.wheel{animation:turn 150s linear infinite}
.driftA{animation:drift 80s ease-in-out infinite alternate}
.driftB{animation:drift 110s ease-in-out infinite alternate-reverse}
.clouds{animation:clouds 120s ease-in-out infinite alternate}
.beacon{animation:beacon 7s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-7deg)}to{transform:rotate(9deg)}}
@keyframes signal{from{transform:rotate(-1.5deg)}to{transform:rotate(1.5deg)}}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes drift{from{transform:translateX(-50px)}to{transform:translateX(60px)}}
@keyframes clouds{from{transform:translateX(-45px)}to{transform:translateX(45px)}}
@keyframes beacon{from{opacity:.55}to{opacity:1}}
</style>'''

DEFS = ('<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#2b0408"/><stop offset=".35" stop-color="#7d0d13"/>'
        '<stop offset=".72" stop-color="#c02320"/><stop offset="1" stop-color="#6b0c12"/></linearGradient>'
        '<linearGradient id="beam" x2="0" y2="1"><stop stop-color="#ffc455" stop-opacity=".85"/><stop offset="1" stop-color="#ff9a2e" stop-opacity=".05"/></linearGradient>'
        '<linearGradient id="signalBeam" x2="0" y2="1"><stop stop-color="#ffc455" stop-opacity=".8"/><stop offset="1" stop-color="#ff9a2e" stop-opacity=".45"/></linearGradient>'
        '<linearGradient id="mist" x2="0" y2="1"><stop stop-color="#1a0609" stop-opacity="0"/><stop offset="1" stop-color="#1a0609" stop-opacity=".75"/></linearGradient>'
        '<linearGradient id="edges"><stop stop-opacity=".4"/><stop offset=".25" stop-opacity=".32"/><stop offset=".38" stop-opacity="0"/>'
        '<stop offset=".62" stop-opacity="0"/><stop offset=".75" stop-opacity=".32"/><stop offset="1" stop-opacity=".4"/></linearGradient>'
        + halo('haloAmber', '#ff9d2e', .75) + halo('haloMoon', '#cfe6ff', .45) + halo('haloViolet', '#8f7bff', .5)
        + shaft_gradient('shaftAmber', AMBER) + shaft_gradient('shaftTeal', TEAL) + shaft_gradient('shaftViolet', VIOLET)
        + '<pattern id="studs" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="11" r="6" fill="#000" opacity=".2"/><circle cx="10" cy="10" r="5.5" fill="#fff" opacity=".07"/></pattern>'
        + window_pattern('winAmber', AMBER) + '<clipPath id="moonDisc"><circle cx="1440" cy="455" r="69"/></clipPath></defs>')

CLOUDS = ('<g class="clouds"><path d="M-100 250C120 190 240 300 460 250S820 170 1010 240S1400 300 1700 210V290C1480 360 1240 300 1040 310S660 280 480 330S120 290-100 340Z" fill="#4d070d" opacity=".75"/>'
          '<path d="M-100 480C90 420 260 510 430 470S760 430 930 490S1300 540 1700 440V500C1420 590 1180 530 960 550S580 500 420 540S80 510-100 570Z" fill="#5c0910" opacity=".7"/>'
          '<path d="M1010 0C1080 90 1190 70 1260 150S1430 210 1480 280S1620 320 1700 330V0Z" fill="#a4605f" opacity=".5"/>'
          '<path d="M1230 0C1290 60 1370 60 1420 130S1580 190 1700 210V0Z" fill="#c08c86" opacity=".42"/></g>')

MOON = ('<circle cx="1440" cy="455" r="112" fill="url(#haloMoon)"/><circle cx="1440" cy="455" r="68" fill="#dcecf8"/>'
        '<g clip-path="url(#moonDisc)"><path d="M1350 440C1390 418 1420 452 1460 436S1500 424 1530 432C1500 450 1480 446 1455 456S1390 450 1350 462Z" fill="#8a1218"/>'
        '<path d="M1360 490C1400 476 1430 500 1470 486S1510 480 1525 486C1490 504 1470 500 1440 508S1390 500 1360 506Z" fill="#96161a"/></g>')

SIGNAL = ('<g class="signal"><path d="M318 385L640 800L690 780L440 290Z" fill="url(#signalBeam)"/><circle cx="375" cy="335" r="128" fill="url(#haloAmber)"/>'
          '<circle cx="375" cy="335" r="80" fill="#ffcf5c"/><circle cx="375" cy="335" r="68" fill="none" stroke="#e8951f" stroke-width="3"/></g>')

BATS = '<g class="driftA">' + bat(180, 420, 1.5) + bat(245, 385, .9) + bat(120, 375, .7) + bat(1130, 330, .8) + '</g>'

TOWERS = ''.join(tower(*spec) for spec in [
    (70, 700, 90, '#3f1a17', AMBER, 'step'), (225, 560, 118, '#343139', TEAL, 'dome'),
    (395, 640, 86, '#29222a', AMBER, 'step'), (520, 690, 92, '#5b241b', VIOLET, 'step'),
    (800, 520, 124, '#3a3436', AMBER, 'spire'), (665, 730, 96, '#4b2f2a', AMBER, 'dome'),
    (945, 720, 100, '#5e2318', AMBER, 'step'), (1085, 575, 112, '#363540', TEAL, 'dome'),
    (1255, 540, 118, '#3b3944', VIOLET, 'step'), (1385, 690, 88, '#54251c', AMBER, 'spire'),
    (1530, 730, 110, '#2f2024', AMBER, 'step')])

STREET = (low_rise(0, 150, 920, '#2d4a38', '#8dffb0') + low_rise(370, 130, 915, '#6e5b49', AMBER)
          + low_rise(515, 175, 930, '#80705c', '#ffb347') + low_rise(705, 190, 890, '#756b5c', '#ffd27a')
          + low_rise(910, 140, 925, '#5a3529', AMBER) + low_rise(1065, 185, 915, '#84745f', '#ff9a45')
          + low_rise(1265, 130, 935, '#4d4048', VIOLET) + low_rise(1410, 190, 920, '#33503d', '#ffc870') + wheel(260, 900, 78))

SCENE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice">' + STYLE + DEFS
         + rect(0, 0, 1600, 1000, 'url(#sky)') + CLOUDS + MOON + rect(0, 0, 1600, 1000, 'url(#studs)') + SIGNAL
         + airship(150, 250, .8, 'driftB', 'sway') + airship(1215, 300, .95, 'driftA', 'swayBack')
         + BATS + far_skyline() + rect(0, 600, 1600, 400, 'url(#mist)') + TOWERS + STREET + rect(0, 985, 1600, 15, '#0b0506')
         + rect(0, 0, 1600, 1000, 'url(#edges)') + '</svg>')
