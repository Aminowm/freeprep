"""Builds public/data/videos/{course}.json from content/videos.txt and content/youtube.json.

youtube.json holds [title, channel, first video of a playlist] for each id, as YouTube pages gave them.
The script stops when an id is not there, so an address can never be typed from memory.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
exams = {e['id']: e for e in json.loads((ROOT / 'src/data/catalog.json').read_text())}
saved = json.loads((ROOT / 'content/youtube.json').read_text())
out, bad, course, usual, count = {}, [], '', '', 0


def known(key):
    if key == '*':
        return True
    unit, _, topic = key.partition('.')
    units = exams[course]['units']
    return 0 < int(unit) <= len(units) and (not topic or 0 < int(topic) <= len(units[int(unit) - 1]['topics']))


for number, line in enumerate((ROOT / 'content/videos.txt').read_text().splitlines(), 1):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    if line.startswith('='):
        course, usual = line[1:].split()
        if course not in exams or course in out:
            sys.exit(f'line {number}: course {course} is unknown or listed twice')
        out[course] = {}
        continue
    head, *own = [x.strip() for x in line.split(' | ')]
    key, *lang, id = head.split()
    if id not in saved or not known(key):
        bad.append(f'line {number}: {course} {line}')
        continue
    title, by, *first = saved[id]
    row = dict(id=id, title=own[0] if own else title, by=own[1] if len(own) > 1 else by, lang=lang[0] if lang else usual)
    # A playlist id is longer than the 11 characters of a video id.
    if len(id) > 11:
        row.update(id=first[0] if first else '', list=id)
    row['title'] = re.sub(r'\s+', ' ', row['title']).strip()
    if not row['title']:
        bad.append(f'line {number}: no title for {id}')
    items = out[course].setdefault(key, [])
    if row in items:
        bad.append(f'line {number}: listed twice')
    items.append(row)
    count += 1

if bad:
    sys.exit('\n'.join(bad))
unused = set(saved) - set(re.findall(r'[\w-]{11,}', (ROOT / 'content/videos.txt').read_text()))
if unused:
    print('not used:', *unused)
folder = ROOT / 'public/data/videos'
folder.mkdir(exist_ok=True)
for file in folder.glob('*.json'):
    file.unlink()
for id in exams:
    (folder / f'{id}.json').write_text(json.dumps(out.get(id, {}), ensure_ascii=False, separators=(',', ':')) + '\n')
topics = [(e['id'], f'{u + 1}.{t + 1}') for e in exams.values() for u, unit in enumerate(e['units']) for t, _ in enumerate(unit['topics'])]
own = sum(1 for c, t in topics if t in out.get(c, {}))
any_ = sum(1 for c, t in topics if {t, t.split('.')[0], '*'} & set(out.get(c, {})))
print(f'videos: {count} entries, {len(saved)} videos and playlists, {len(out)} courses; topics {own} own + {any_ - own} by unit or course, of {len(topics)}')
