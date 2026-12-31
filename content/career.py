"""Builds src/data/career/{lang}.json from the text tables and checks that every language is complete."""
import json, pathlib
root = pathlib.Path(__file__).parent
LANGS = 'en ru kk zh es ar hi fr pt ko'.split()
ids = {e['id'] for e in json.load(open(root.parent / 'src/data/catalog.json'))}
sect, name = {}, None
for line in (root / 'career/items.txt').read_text().splitlines():
    if line.startswith('#') or not line.strip(): continue
    if line.startswith('@'): name = line[1:]; sect[name] = []; continue
    sect[name].append([c.strip() for c in line.split('|')])
jobs = []
for line in (root / 'career/jobs.txt').read_text().splitlines():
    if line.startswith('#') or not line.strip(): continue
    code, poles, need, names = line.split(';')
    names = names.split('|'); assert len(names) == 10, line
    for c in need.split(','): assert c in ids, (c, line)
    jobs.append((code, poles, need.split(','), names))
axes = sect['axes']; assert len(axes) == 40
for i in range(0, 40, 2):
    a, b = axes[i], axes[i + 1]
    assert a[0][:2] == b[0][:2] and a[0].endswith('a') and b[0].endswith('b') and len(a) == len(b) == 11, a
assert len(sect['riasec']) == 24 and all(len(r) == 11 for r in sect['riasec'])
assert all(len(r) == 21 for r in sect['poles']), [r for r in sect['poles'] if len(r) != 21]
assert len(sect['interests']) == 6 and all(len(r) == 11 for r in sect['interests'])
out = root.parent / 'public/data/career'; out.mkdir(parents=True, exist_ok=True)
for k, lang in enumerate(LANGS):
    pairs = [[axes[i][0][:2], axes[i][k + 1], axes[i + 1][k + 1]] for i in range(0, 40, 2)]
    order = [pairs[a * 5 + q] for q in range(5) for a in range(4)]  # mix the four scales
    data = dict(pairs=order, tasks=[[r[0], r[k + 1]] for r in sect['riasec']],
                poles={r[0]: [r[k + 1], r[k + 11]] for r in sect['poles']}, interests={r[0]: r[k + 1] for r in sect['interests']},
                jobs=[[c, p, need, names[k]] for c, p, need, names in jobs])
    (out / f'{lang}.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
print(len(jobs), 'professions, 20 pairs, 24 tasks,', len(LANGS), 'languages')
