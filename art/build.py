import json
import re
from pathlib import Path

import gotham
import shire

SCENES = Path(__file__).resolve().parent.parent / 'hooks' / 'scenes'

for name, svg in {'gotham': gotham.SCENE, 'shire': shire.SCENE}.items():
    compact = re.sub(r'\d+\.\d{3,}', lambda number: f'{float(number[0]):.1f}', svg)
    (SCENES / f'{name}.ts').write_text(f'export const {name.upper()}_SCENE =\n  {json.dumps(compact)}\n')
    print(name, len(compact))
