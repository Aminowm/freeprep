"""Helpers for biology: one table of facts in English, Russian, and Kazakh gives several kinds of questions."""
import re
from .core import *
from .chem import T3, deck, truth, chem
from .phys import n_, m_, ok, an

up = lambda s: s[:1].upper() + s[1:]
UP = lambda x: L(*map(up, x.v))
def tri(line, sep="||"):
    p = [x.strip() for x in line.split(sep)]; assert len(p) == 3 and all(p), line[:120]; return p
TERMS, SETS, TRUE, FALSE = {}, {}, {}, {}
S1 = L("Which term fits this description: {}?", "Какому понятию подходит описание: {}?", "Мына сипаттама қай ұғымға сәйкес келеді: {}?")
S2 = L("Which description fits the term “{}”?", "Какое описание подходит понятию «{}»?", "«{}» ұғымына қай сипаттама сәйкес келеді?")
def put(s, x): return L(*[a.replace("{}", b) for a, b in zip(s.v, x.v)])

def terms(name, level, text, s1=S1, s2=S2):
    """Lines "term = description || the same in Russian || in Kazakh". Asks for the term and for the description."""
    rows = []
    for line in text.strip().splitlines():
        if not line.strip(): continue
        p = [x.split(" = ") for x in tri(line)]; assert all(len(x) == 2 for x in p), line[:120]
        rows.append((T3(*[x[0].strip() for x in p]), T3(*[x[1].strip() for x in p])))
    assert len(rows) >= 6 and len({r[0] for r in rows}) == len({r[1] for r in rows}) == len(rows), name
    TERMS[name] = rows
    @tpl(name, level)
    def _(R):
        i, w = R.randrange(len(rows)), R.choice([0, 1]); a, b = rows[i]; o = R.sample([r for r in rows if r[0] != a], min(6, len(rows) - 1)); why = UP(a) + ": " + b + "."
        if w: return mc(put(s1, b), UP(a), [UP(x[0]) for x in o], why, key=f"{name}{i}a")
        return mc(put(s2, a), UP(b), [UP(x[1]) for x in o], why, key=f"{name}{i}b")

IN = L("Which of these belongs to the group “{}”?", "Что из перечисленного относится к группе «{}»?", "Қайсысы «{}» тобына жатады?")
OUT = L("Which of these does **not** belong to the group “{}”?", "Что **не** относится к группе «{}»?", "Қайсысы «{}» тобына **жатпайды**?")
OF = L("Which group does this belong to: {}?", "К какой группе относится: {}?", "Мынау қай топқа жатады: {}?")
def sets(name, level, text, s_in=IN, s_out=OUT, s_of=OF):
    """Lines "group : member ; member || ... || ...". Nothing may belong to two groups."""
    gs = []
    for line in text.strip().splitlines():
        if not line.strip(): continue
        p = [x.split(" : ") for x in tri(line)]; assert all(len(x) == 2 for x in p), line[:120]
        ms = [[y.strip() for y in x[1].split(";")] for x in p]; assert len({len(m) for m in ms}) == 1, (name, line[:80], [len(m) for m in ms])
        gs.append((T3(*[x[0].strip() for x in p]), [T3(*z) for z in zip(*ms)]))
    flat = [m for _, ms in gs for m in ms]; assert len(set(flat)) == len(flat), (name, [m for m in flat if flat.count(m) > 1]); SETS[name] = gs
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(gs)); g, ms = gs[i]; rest = [(x, h) for j, (h, xs) in enumerate(gs) if j != i for x in xs]; w = R.choice([0, 1, 2] if len(gs) > 3 and s_of else [0, 1])
        if w == 0: r = R.choice(ms); return mc(put(s_in, g), UP(r), [UP(x) for x, _ in R.sample(rest, min(5, len(rest)))], UP(r) + ": " + g + ".")
        if w == 1:
            if len(ms) < 3: return None
            r, h = R.choice(rest); return mc(put(s_out, g), UP(r), [UP(x) for x in R.sample(ms, min(5, len(ms)))], UP(r) + ": " + h + ". " + L("All the others: ", "Всё остальное: ", "Қалғандарының бәрі: ") + g + ".")
        r = R.choice(ms); return mc(put(s_of, r), UP(g), [UP(h) for h, _ in R.sample([x for j, x in enumerate(gs) if j != i], min(5, len(gs) - 1))], UP(r) + ": " + g + ".", key=f"{name}{r.v[0]}")
def facts(name, level, rows):
    """truth() that also keeps its statements for the tasks with several answers."""
    ts = [x.strip() for x in rows.strip().splitlines() if x.strip()]; truth(name, level, "\n".join(t[0] + x for t in ts for x in tri(t[1:])))
    TRUE[name] = [T3(*tri(t[1:])) for t in ts if t[0] == "+"]; FALSE[name] = [T3(*tri(t[1:])) for t in ts if t[0] == "-"]
def facts3(name, level, text):
    """deck() with the three languages of a question on one line: q | right | wrong ;; wrong ;; wrong | why || ... || ..."""
    deck(name, level, "\n".join(x for line in text.strip().splitlines() if line.strip() for x in tri(line)))

# ---- the same facts as tasks of the ЕНТ: several right answers, and matching ----
def multi_sets(name, level, *src):
    @tpl(name, level)
    def _(R):
        gs = SETS[R.choice(src)]; i = R.randrange(len(gs)); g, ms = gs[i]; rest = [x for j, (_, xs) in enumerate(gs) if j != i for x in xs]; k = R.choice([x for x in (1, 2, 3) if x <= len(ms)])
        if len(rest) < 6 - k: return None
        rs = R.sample(ms, k); return multi(L("Choose everything that belongs to the group “", "Выберите всё, что относится к группе «", "«") + g + L("”.", "».", "» тобына жататындардың бәрін таңдаңыз."), [UP(x) for x in rs], [UP(x) for x in R.sample(rest, 6 - k)], UP(g) + ": " + joined(rs) + ".")
def joined(xs):
    out = xs[0]
    for x in xs[1:]: out = out + ", " + x
    return out
def multi_facts(name, level, *src):
    @tpl(name, level)
    def _(R):
        s = R.choice(src); k = R.choice([1, 2, 3]); return multi(L("Choose all true statements.", "Выберите все верные утверждения.", "Барлық дұрыс тұжырымды таңдаңыз."), R.sample(TRUE[s], k), R.sample(FALSE[s], 6 - k), L("In each of the other statements there is a mistake.", "В каждом из остальных утверждений есть ошибка.", "Қалған тұжырымдардың әрқайсысында қате бар.")) if len(FALSE[s]) >= 6 - k else None
def match_terms(name, level, *src):
    @tpl(name, level)
    def _(R):
        got = R.sample(TERMS[R.choice(src)], 4); return match(L("Match each item with its description.", "Установите соответствие между понятием и описанием.", "Ұғым мен сипаттама арасындағы сәйкестікті анықтаңыз."), [(UP(a), UP(b)) for a, b in got[:2]], [UP(b) for _, b in got[2:]], UP(got[0][0]) + ": " + got[0][1] + ". " + UP(got[1][0]) + ": " + got[1][1] + ".")
def match_sets(name, level, *src):
    @tpl(name, level)
    def _(R):
        gs = SETS[R.choice(src)]
        if len(gs) < 4: return None
        got = R.sample(gs, 4); a = [UP(R.choice(ms)) for _, ms in got[:2]]
        return match(L("Match each item with its group.", "Установите соответствие между примером и группой.", "Мысал мен топ арасындағы сәйкестікті анықтаңыз."), [(a[j], UP(got[j][0])) for j in (0, 1)], [UP(g) for g, _ in got[2:]], a[0] + ": " + got[0][0] + ". " + a[1] + ": " + got[1][0] + ".")
