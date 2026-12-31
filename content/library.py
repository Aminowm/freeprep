"""Builds src/data/library.json from content/library.txt and the tables below.

Every address was opened or found on an official index page in December 2026.
Addresses that only differ by course are listed as tables, not line by line.
"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
exams = {e['id']: e for e in json.loads((ROOT / 'src/data/catalog.json').read_text())}
tracks = {e['track'] for e in exams.values()}
TYPES = {'official', 'practice', 'video', 'text', 'tool', 'info'}
out = []


def add(type, title, by, url, who, lang='en', part=False):
    row = dict(title=title, url=url, type=type, lang=lang, by=by)
    row['for'] = who
    if part:
        row['part'] = 1
    out.append(row)


for line in (ROOT / 'content/library.txt').read_text().splitlines():
    if line.strip() and not line.startswith('#'):
        f = [x.strip() for x in line.split(' | ')]
        add(f[0], f[1], f[2], f[3], [x.strip() for x in f[4].split(',')], f[5], len(f) > 6)

# College Board pages, one or two for each AP course
AP = 'https://apcentral.collegeboard.org/courses/'
SLUG = {'ap-world-history-modern': 'ap-world-history', 'ap-business-with-personal-finance': 'ap-business-personal-finance'}
PORTFOLIO = {'ap-drawing', 'ap-2-d-art-and-design', 'ap-3-d-art-and-design'}
NO_PAPERS = {'ap-business-with-personal-finance', 'ap-cybersecurity'}
for id, e in exams.items():
    if e['track'] != 'AP':
        continue
    page = AP + SLUG.get(id, id)
    add('official', f"{e['title']}: course and exam", 'College Board', page, [id])
    if id in PORTFOLIO:
        add('official', f"{e['title']}: portfolio requirements", 'College Board', page + '/portfolio', [id])
    elif id not in NO_PAPERS:
        name = 'past tasks and samples' if id in ('ap-seminar', 'ap-research') else 'past free-response questions'
        add('official', f"{e['title']}: {name}", 'College Board', page + '/exam/past-exam-questions', [id])
add('official', 'AP Drawing: sample portfolios with scores', 'College Board', AP + 'ap-drawing/portfolio/past-exam-questions', ['ap-drawing'])

KHAN = {
    'math/ap-calculus-ab': ['ap-calculus-ab'], 'math/ap-calculus-bc': ['ap-calculus-bc'], 'math/ap-precalculus': ['ap-precalculus'],
    'math/ap-statistics': ['ap-statistics'], 'science/ap-biology': ['ap-biology'], 'science/ap-chemistry-beta': ['ap-chemistry'],
    'science/ap-college-environmental-science': ['ap-environmental-science'], 'science/ap-physics-2': ['ap-physics-2'],
    'science/ap-physics-c-mechanics': ['ap-physics-c-mechanics'], 'humanities/ap-us-history': ['ap-united-states-history'],
    'humanities/ap-art-history': ['ap-art-history'], 'humanities/world-history-project-ap': ['ap-world-history-modern'],
    'humanities/ap-us-government-and-politics': ['ap-united-states-government-and-politics'],
    'economics-finance-domain/ap-macroeconomics': ['ap-macroeconomics'], 'economics-finance-domain/ap-microeconomics': ['ap-microeconomics'],
    'computing/ap-computer-science-principles': ['ap-computer-science-principles'],
}
for path, who in KHAN.items():
    add('practice', f"{exams[who[0]]['title']}: lessons and exercises", 'Khan Academy', 'https://www.khanacademy.org/' + path, who)

FIVEABLE = {
    'ap-calc': ['ap-calculus-ab', 'ap-calculus-bc'], 'ap-pre-calc': ['ap-precalculus'], 'ap-stats': ['ap-statistics'], 'ap-bio': ['ap-biology'],
    'ap-chem': ['ap-chemistry'], 'ap-enviro': ['ap-environmental-science'], 'ap-physics-2': ['ap-physics-2'], 'ap-physics-1': ['ap-physics-1'], 'ap-physics-c-mechanics': ['ap-physics-c-mechanics'],
    'ap-physics-c-e-m': ['ap-physics-c-electricity-and-magnetism'], 'ap-world': ['ap-world-history-modern'], 'apush': ['ap-united-states-history'],
    'ap-gov': ['ap-united-states-government-and-politics'], 'ap-comp-gov': ['ap-comparative-government-and-politics'], 'ap-macro': ['ap-macroeconomics'],
    'ap-micro': ['ap-microeconomics'], 'ap-art-history': ['ap-art-history'], 'ap-music-theory': ['ap-music-theory'], 'ap-comp-sci-a': ['ap-computer-science-a'],
    'ap-comp-sci-p': ['ap-computer-science-principles'], 'ap-lang': ['ap-english-language-and-composition'], 'ap-lit': ['ap-english-literature-and-composition'],
    'ap-hug': ['ap-human-geography'], 'ap-euro': ['ap-european-history'], 'ap-psych': ['ap-psychology'], 'ap-seminar': ['ap-seminar'], 'ap-research': ['ap-research'],
}
for path, who in FIVEABLE.items():
    name = 'AP Calculus AB and BC' if path == 'ap-calc' else exams[who[0]]['title']
    add('text', f'{name}: study guides by unit', 'Fiveable', 'https://fiveable.me/' + path, who, part=True)

OPENSTAX = {
    'calculus-volume-1': ('Calculus Volume 1', 'ap-calculus-ab ap-calculus-bc'), 'calculus-volume-2': ('Calculus Volume 2', 'ap-calculus-bc'),
    'calculus-volume-3': ('Calculus Volume 3', 'ap-calculus-bc'), 'precalculus-2e': ('Precalculus', 'ap-precalculus csca-math ent-math'),
    'algebra-and-trigonometry-2e': ('Algebra and Trigonometry', 'sat-math ap-precalculus csca-math act'), 'college-algebra-2e': ('College Algebra', 'sat-math csca-math act'),
    'prealgebra-2e': ('Prealgebra', 'sat-math act'), 'elementary-algebra-2e': ('Elementary Algebra', 'sat-math act'), 'intermediate-algebra-2e': ('Intermediate Algebra', 'sat-math act'),
    'contemporary-mathematics': ('Contemporary Mathematics', 'ent-mathlit'), 'introductory-statistics-2e': ('Introductory Statistics', 'ap-statistics'), 'statistics': ('Statistics for high school', 'ap-statistics'),
    'biology-ap-courses': ('Biology for AP Courses', 'ap-biology'), 'biology-2e': ('Biology', 'ap-biology imat'), 'concepts-biology': ('Concepts of Biology', 'ent-biology imat'),
    'chemistry-2e': ('Chemistry', 'ap-chemistry csca-chemistry imat'), 'college-physics-ap-courses-2e': ('College Physics for AP Courses', 'ap-physics-1 ap-physics-2 csca-physics'),
    'physics': ('Physics for high school', 'csca-physics ent-physics ap-physics-1'), 'university-physics-volume-1': ('University Physics Volume 1: mechanics', 'ap-physics-c-mechanics esat'),
    'university-physics-volume-2': ('University Physics Volume 2: heat, electricity, magnetism', 'ap-physics-c-electricity-and-magnetism esat'), 'university-physics-volume-3': ('University Physics Volume 3: optics and modern physics', 'ap-physics-2 esat'),
    'psychology-2e': ('Psychology', 'ap-psychology'), 'principles-macroeconomics-3e': ('Principles of Macroeconomics', 'ap-macroeconomics'), 'principles-microeconomics-3e': ('Principles of Microeconomics', 'ap-microeconomics'),
    'us-history': ('U.S. History', 'ap-united-states-history'), 'world-history-volume-1': ('World History to 1500', 'ap-world-history-modern ent-world-history'), 'world-history-volume-2': ('World History from 1400', 'ap-world-history-modern ap-european-history ent-world-history'),
    'american-government-4e': ('American Government', 'ap-united-states-government-and-politics'), 'introduction-political-science': ('Introduction to Political Science', 'ap-comparative-government-and-politics'),
    'introduction-computer-science': ('Introduction to Computer Science', 'ap-computer-science-principles ap-computer-science-a ap-cybersecurity'), 'introduction-python-programming': ('Introduction to Python Programming', 'ap-computer-science-principles ent-informatics'),
    'writing-guide': ('Writing Guide with Handbook', 'ap-english-language-and-composition ap-seminar ap-research'), 'introduction-business': ('Introduction to Business', 'ap-business-with-personal-finance'),
    'entrepreneurship': ('Entrepreneurship', 'ap-business-with-personal-finance'), 'introduction-anthropology': ('Introduction to Anthropology', 'ap-human-geography'), 'introduction-sociology-3e': ('Introduction to Sociology', 'ap-human-geography'),
}
for path, (name, who) in OPENSTAX.items():
    add('text', f'{name}, full textbook', 'OpenStax', 'https://openstax.org/details/books/' + path, who.split())

CRASH = {
    'biology': ('Biology', 'ap-biology ent-biology imat'), 'chemistry': ('Chemistry', 'ap-chemistry csca-chemistry imat'), 'physics': ('Physics', 'ap-physics-1 ap-physics-2 csca-physics'),
    'psychology': ('Psychology', 'ap-psychology'), 'statistics': ('Statistics', 'ap-statistics'), 'ushistory': ('US History', 'ap-united-states-history'),
    'europeanhistory': ('European History', 'ap-european-history'), 'economics': ('Economics', 'ap-macroeconomics ap-microeconomics'), 'literature': ('Literature', 'ap-english-literature-and-composition'),
    'computerscience': ('Computer Science', 'ap-computer-science-principles ap-computer-science-a'), 'arthistory': ('Art History', 'ap-art-history'),
}
for path, (name, who) in CRASH.items():
    add('video', f'Crash Course {name}', 'Crash Course', f'https://thecrashcourse.com/topic/{path}/', who.split())

for year in range(2026, 2010, -1):
    add('official', f'IMAT {year}: official paper', 'MUR', f'https://accessoprogrammato.mur.gov.it/compiti/CompitoInglese{year}.pdf', ['imat'])

bad = [f'{r["title"]}: {w}' for r in out for w in r['for'] if w not in exams and w not in tracks]
bad += [f'type {r["type"]}: {r["title"]}' for r in out if r['type'] not in TYPES]
bad += [f'twice: {u}' for u, k in Counter(r['url'] for r in out).items() if k > 1]
bad += [f'not https: {r["url"]}' for r in out if not r['url'].startswith('https://')]
if bad:
    sys.exit('\n'.join(bad))
(ROOT / 'src/data/library.json').write_text('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in out) + '\n]\n')
count = {id: sum(id in r['for'] or e['track'] in r['for'] for r in out) for id, e in exams.items()}
print(len(out), dict(Counter(r['type'] for r in out)))
print('fewest:', sorted(count.items(), key=lambda x: x[1])[:12])
