import json
import re
from pathlib import Path

import gotham
import shire
import wizard

ROOT = Path(__file__).resolve().parent.parent
SCENES, PREVIEWS = ROOT / 'hooks' / 'scenes', ROOT / 'docs'
DARK_QUERY = '@media (prefers-color-scheme:dark)'
STILL = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'


def compact(svg):
    return re.sub(r'\d+\.\d{3,}', lambda number: f'{float(number[0]):.1f}', svg)


def write_preview(name, svg):
    (PREVIEWS / f'{name}.svg').write_text(svg.replace('</style>', STILL, 1))


scenes = {'gotham': compact(gotham.SCENE), 'shire': compact(shire.SCENE), 'wizard': compact(wizard.SCENE)}

for name, svg in scenes.items():
    (SCENES / f'{name}.ts').write_text(f'export const {name.upper()}_SCENE =\n  {json.dumps(svg)}\n')
    print(name, len(svg))

PREVIEWS.mkdir(exist_ok=True)
write_preview('gotham', scenes['gotham'])
write_preview('wizard', scenes['wizard'])
write_preview('shire-day', scenes['shire'].replace(DARK_QUERY, '@media not all'))
write_preview('shire-night', scenes['shire'].replace(DARK_QUERY, '@media all'))
