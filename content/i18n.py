"""Builds src/i18n/*.json from content/i18n/*.txt.

Each text file has one line per string, in the order of src/i18n/en.json,
under a heading for the group. The script stops if a line or {place} is missing.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'src/i18n'
GROUPS = 'home dest learn courses course level topic q bank mock results adv career lib acc set join tour my ai mini path'.split()


def group(key):
    head = key.split('.')[0]
    return head if '.' in key and head in GROUPS else 'common'


en = json.loads((OUT / 'en.json').read_text())
order = {}
for key in en:
    order.setdefault(group(key), []).append(key)

bad = []
for file in sorted((ROOT / 'content/i18n').glob('*.txt')):
    lines, now = {}, None
    for line in file.read_text().splitlines():
        if line.startswith('# '):
            now = lines.setdefault(line[2:].strip(), [])
        elif line.strip():
            now.append(line.strip())
    out = {}
    for name, keys in order.items():
        if len(keys) != len(lines.get(name, [])):
            bad.append(f'{file.stem} {name}: {len(lines.get(name, []))} lines, {len(keys)} needed')
        for key, text in zip(keys, lines.get(name, [])):
            out[key] = text
            if sorted(re.findall(r'{\w+}', text)) != sorted(re.findall(r'{\w+}', en[key])):
                bad.append(f'{file.stem} {key}: {text}')
    (OUT / f'{file.stem}.json').write_text(json.dumps({k: out[k] for k in en if k in out}, ensure_ascii=False, indent=2) + '\n')

if bad:
    sys.exit('\n'.join(bad))
print(f'{len(en)} strings')
