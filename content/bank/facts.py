"""Questions made from lists of facts (content/texts/hist-*.txt).

One line of a fact file gives several different questions: when it happened, what
happened then, which pair is right, which statement is false. The wrong choices are
other facts of the same kind, and a date never meets one that overlaps with it.
"""
import itertools, pathlib, re
import random
from .core import L, mc, tpl, build, seed

DIR = pathlib.Path(__file__).resolve().parent.parent / "texts"
E = lambda ru, kk: L("", ru, kk)
bar = lambda s: [x.strip() for x in s.split("|")]
def two(s):
    a = [x.strip() for x in s.split("||")]; assert len(a) == 2, s
    return a
cap = lambda s: s[:1] + s[1:2].upper() + s[2:] if s[:1] == "«" else s[:1].upper() + s[1:]
def up(x): return E(cap(x.v[1]), cap(x.v[2]))

# ---- dates ---------------------------------------------------------------------
GEN = "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split()
NOM = "январь февраль март апрель май июнь июль август сентябрь октябрь ноябрь декабрь".split()
LOC = "январе феврале марте апреле мае июне июле августе сентябре октябре ноябре декабре".split()
KKM = "қаңтар ақпан наурыз сәуір мамыр маусым шілде тамыз қыркүйек қазан қараша желтоқсан".split()
KKL = "қаңтарда ақпанда наурызда сәуірде мамырда маусымда шілдеде тамызда қыркүйекте қазанда қарашада желтоқсанда".split()
ROM = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]
class When:
    """A date: its span in years (for order), the way it is written as a choice and inside a sentence."""
    def __init__(s, spec):
        s.spec = spec; s.shift = lambda k: None
        if spec[0] == "[":
            a, b, o, i, ok, ik = [x.strip() for x in spec[1:-1].split(";")]; s.a, s.b, s.kind = float(a), float(b), "x"; s.out, s.at = E(o, ok), E(i, ik); return
        if spec[0] == "m":
            p = [int(x) for x in spec[1:].split(":")]; a, b = p[0], p[-1]; s.a, s.b, s.kind = a * 1000.0, (b + (len(p) == 1)) * 1000.0 - 1, "x"
            n = lambda v: ROM[-v] if -a <= 12 else str(-v); t = n(a) if len(p) == 1 else f"{n(a)}–{n(b)}"; many = len(p) > 1
            s.out = E(f"{t} тыс. до н. э.", f"б.з.б. {t} мыңжылдық" + "тар" * many); s.at = E(f"в {t} тысячелети{'ях' if many else 'и'} до н. э.", f"б.з.б. {t} мыңжылдық" + ("тарда" if many else "та")); return
        if spec[0] == "c":
            c = int(spec[1:]); s.kind = "c"; bc = c < 0; r = ROM[abs(c)]
            s.a, s.b = (c * 100.0, c * 100.0 + 99) if bc else (c * 100.0 - 99, c * 100.0)
            s.out = E(f"{r} в.{' до н. э.' * bc}", f"{'б.з.б. ' * bc}{r} ғ."); s.at = E(f"в {r} веке{' до н. э.' * bc}", f"{'б.з.б. ' * bc}{r} ғасырда")
            s.shift = lambda k: f"c{c + k}" if c + k and abs(c + k) < 22 and (c + k < 0) == bc else None; return
        if "." in spec:
            p = [int(x) for x in spec.split(".")]; y, m = p[:2]; s.a = s.b = y + (m - 1) / 12 + (p[2] / 400 if len(p) > 2 else 0)
            if len(p) == 3:
                s.kind = "d"; s.out = E(f"{p[2]} {GEN[m - 1]} {y} г.", f"{y} жылғы {p[2]} {KKM[m - 1]}"); s.at = E(f"{p[2]} {GEN[m - 1]} {y} года", f"{y} жылы {p[2]} {KKL[m - 1]}")
                s.shift = lambda k: f"{y + k}.{m}.{p[2]}"
            else:
                s.kind = "m"; s.b += 1 / 12; s.out = E(f"{NOM[m - 1]} {y} г.", f"{y} жылғы {KKM[m - 1]}"); s.at = E(f"в {LOC[m - 1]} {y} года", f"{y} жылы {KKL[m - 1]}"); s.shift = lambda k: f"{y + k}.{m}"
            return
        p = [[int(z) for z in x.split("/")] for x in spec.split(":")]; s.a, s.b = float(p[0][0]), p[-1][-1] + .999; bc = p[0][0] < 0; t = spec.replace("-", "").replace(":", "–")
        if len(p) == 2:
            s.kind = "r"; s.out = E(f"{t} гг.", f"{t} жж."); s.at = E(f"в {t} годах", f"{t} жылдары"); s.shift = lambda k: f"{p[0][0] + k}:{p[1][-1] + k}"
        else:
            s.kind = "b" if bc else "y"; s.out = E(f"{t} г.{' до н. э.' * bc}", f"{'б.з.б. ' * bc}{t} ж."); s.at = E(f"в {t} году{' до н. э.' * bc}", f"{'б.з.б. ' * bc}{t} жылы")
            s.shift = lambda k: str(p[0][0] + k)
    def meets(s, o, gap=0.0): return s.a <= o.b + gap and o.a <= s.b + gap
near = lambda x, y: abs((x.a + x.b) - (y.a + y.b))

# ---- fact files ----------------------------------------------------------------
class Topic:
    def __init__(s, t): s.t, s.D, s.T, s.S = t, [], [], []
TOPICS: dict = {}
def sentence(s):
    """'… {right|w|w|w} …' is the sentence in four versions and with a gap."""
    a, o, b = re.fullmatch(r"(.*)\{(.*)\}(.*)", s).groups(); o = bar(o); assert len(o) == 4, s
    return [a + x + b for x in o], a + "___" + b, o
def load(*names):
    cur = None
    for name in names:
        for l in (DIR / f"{name}.txt").read_text(encoding="utf-8").splitlines():
            l = l.strip()
            if not l or l[0] == "#": continue
            if l[0] == "@": cur = TOPICS.setdefault(l[1:].strip(), Topic(l[1:].strip())); continue
            head, body = l.split("|", 1); k, lv, *g = head.split()
            if k in "Dd":
                date, ev = body.split("|", 1); cur.D.append(dict(lv=int(lv), when=When(date.strip()), ev=E(*two(ev)), line=k == "D"))
            elif k == "T":
                (a, da), (b, db) = [bar(x) for x in two(body)]; cur.T.append(dict(lv=int(lv), g=g[0], name=E(a, b), d=E(da, db)))
            elif k == "S":
                (ru, rg, ro), (kk, kg, ko) = [sentence(x) for x in two(body)]
                cur.S.append(dict(lv=int(lv), s=[E(*x) for x in zip(ru, kk)], gap=E(rg, kg), o=[E(*x) for x in zip(ro, ko)]))
            else: raise ValueError(l)
load(*[f"hist-{i}" for i in range(1, 6) if (DIR / f"hist-{i}.txt").exists()])
ALL = list(TOPICS.values())
mates = lambda t: [x for x in ALL if x.t.split(".")[0] == t.t.split(".")[0]]

def apart(R, right, pool, k, get=lambda d: d["when"], close=False):
    """k facts from the pool whose dates do not overlap with the right one or with each other."""
    pool = [d for d in pool if not get(d).meets(get(right))]; R.shuffle(pool)
    long = lambda d: get(d).kind in "rx"; same = [d for d in pool if long(d) == long(right)]
    if len(same) > k: pool = same
    if close: pool.sort(key=lambda d: near(get(d), get(right))); pool = pool[:k + 3]; R.shuffle(pool)
    out = []
    for d in pool:
        if len(out) < k and all(not get(d).meets(get(o)) and d["ev"] != o["ev"] for o in out): out.append(d)
    return out if len(out) == k else None
def dates(R, w, pool, lv):
    """Three wrong dates written like the right one: dates of other events first, then shifted ones."""
    pool = {d["when"].spec: d["when"] for d in pool if d["when"].kind == w.kind and not d["when"].meets(w, 1)}
    near_ = sorted(pool.values(), key=lambda x: near(x, w))[:4 if lv > 1 else 7]; R.shuffle(near_); out = near_[:3]
    step = [x for x in (range(1, 4) if w.kind == "c" else range(2, 9) if w.b > 1700 else range(8, 60)) for x in (x, -x)]; R.shuffle(step)
    for k in step:
        if len(out) == 3: break
        n = w.shift(k)
        if n is None: continue
        n = When(n)
        if n.a > 2026.9 or n.meets(w, .5) or any(n.meets(o) for o in out): continue
        out.append(n)
    return [x.out for x in out] if len(out) == 3 else None
listed = lambda ds: E(*["; ".join(f"{cap(d['ev'].v[i])} — {d['when'].out.v[i]}" for d in sorted(ds, key=lambda d: d["when"].a)).rstrip(".") + "." for i in (1, 2)])

# ---- templates -----------------------------------------------------------------
PLAN: dict = {}
def add(t, kind, items, f, bump=0):
    """One template for every level that has facts."""
    for lv in (1, 2, 3):
        own = [x for x in items if min(3, x["lv"] + bump) == lv]
        if not own: continue
        name = f"h{t.t.replace('.', '')}_{kind}_{lv}"; PLAN.setdefault(t.t, []).append(name)
        def make(R, own=own, name=name):
            x = R.choice(own); q = f(R, x)
            return None if q is None else {**q, "key": f"{t.t}|{kind}|{q.pop('n', None) or id_(x)}"}
        tpl(name, lv)(make)
id_ = lambda x: (x.get("ev") or x.get("name") or x.get("gap")).v[1]
# How to ask about a thing of each kind: in Russian and in Kazakh.
WHO = {"p": ("Кто это", "Бұл кім"), "n": ("Какой это народ", "Бұл қай халық"), "s": ("Какое это государство", "Бұл қай мемлекет"), "g": ("О каком месте речь", "Бұл қай жер"), "w": ("О каком труде или издании речь", "Бұл қай еңбек не басылым"), "t": ("Как это называется", "Бұл қалай аталады")}

def echo(name, text):
    """Does the description repeat the name? Then it cannot stand beside that name: the answer would be obvious."""
    return any(re.search(r"\b" + re.escape(w[:max(3, len(w) - 2)]), text.v[i], re.I) for i in (1, 2) for w in re.findall(r"\w{4,}", name.v[i]))

def history(t):
    D, T, S = t.D, t.T, t.S; line = [d for d in D if d["line"]]
    unitD = [d for m in mates(t) for d in m.D]; unitL = [d for d in unitD if d["line"]]
    if len({d["when"].spec for d in line}) < 5: line = line + [d for d in unitL if d not in line]
    def when(R, x):
        w = dates(R, x["when"], unitD, x["lv"])
        if w is None: return None
        q = R.choice([("Когда это было: ", "?", "Бұл қашан болды: ", "?"), ("Укажите дату: ", ".", "Мерзімін көрсетіңіз: ", ".")])
        return mc(E(q[0], q[2]) + x["ev"] + E(q[1], q[3]), x["when"].out, w, up(x["ev"]) + " — " + x["when"].out)
    def what(R, x):
        w = apart(R, x, D if len(D) > 6 else unitD, 3, close=x["lv"] > 1) or apart(R, x, unitD, 3)
        if w is None: return None
        q = E("Что произошло ", "") + x["when"].at + E("?", " не болды?") if x["when"].kind in "ybdm" else E("К какому событию или периоду относится дата: ", "") + x["when"].out + E("?", " — қай оқиғаның не кезеңнің мерзімі?")
        return mc(q, up(x["ev"]), [up(d["ev"]) for d in w], listed([x, *w]))
    say = lambda d, date=None: up(d["ev"]) + " — " + (date or d["when"].out)
    def pair(R, x):
        w = apart(R, x, D if len(D) > 6 else unitD, 3)
        if w is None: return None
        off = [dates(R, d["when"], unitD, 1) for d in w[:3]]
        if None in off: return None
        return mc(E("В какой паре событие и дата соединены верно?", "Қай жұпта оқиға мен оның мерзімі дұрыс берілген?"), say(x), [say(d, o[0]) for d, o in zip(w, off)], listed([x, *w[:3]]))
    def odd(R, x):
        w = apart(R, x, D if len(D) > 6 else unitD, 3)
        if w is None: return None
        off = dates(R, x["when"], unitD, 1)
        return off and mc(E("В какой паре событие и дата соединены неверно?", "Қай жұпта оқиға мен оның мерзімі қате берілген?"), say(x, off[0]), [say(d) for d in w[:3]], up(x["ev"]) + " — " + x["when"].out)
    def some(R, x, k): return apart(R, x, line, k) or apart(R, x, unitL, k)
    def first(R, x):
        w = some(R, x, 3)
        if w is None or min(d["when"].a for d in w) < x["when"].a: return None
        return mc(E("Какое из этих событий произошло раньше других?", "Осы оқиғалардың қайсысы бәрінен бұрын болды?"), up(x["ev"]), [up(d["ev"]) for d in w], listed([x, *w]))
    def last(R, x):
        w = some(R, x, 3)
        if w is None or max(d["when"].a for d in w) > x["when"].a: return None
        return mc(E("Какое из этих событий произошло позже других?", "Осы оқиғалардың қайсысы бәрінен кейін болды?"), up(x["ev"]), [up(d["ev"]) for d in w], listed([x, *w]))
    def order(R, x):
        w = some(R, x, 3)
        if w is None or min(d["when"].a for d in w) < x["when"].a: return None
        four = [x, *w]; R.shuffle(four); rank = sorted(range(4), key=lambda i: four[i]["when"].a); right = ", ".join(str(i + 1) for i in rank)
        rest = [", ".join(map(str, p)) for p in itertools.permutations((1, 2, 3, 4))]; rest.remove(right); R.shuffle(rest)
        items = E(*["; ".join(f"{i + 1}) {d['ev'].v[l]}" for i, d in enumerate(four)) for l in (1, 2)])
        return mc(E("Расположите события от раннего к позднему: ", "Оқиғаларды ертесінен кешіне қарай ретімен орналастырыңыз: ") + items + ".", right, rest[:3], listed(four))
    def between(R, x):
        w = some(R, x, 5)
        if w is None: return None
        lo = [d for d in w if d["when"].b < x["when"].a]; hi = [d for d in w if d["when"].a > x["when"].b]
        if not lo or not hi: return None
        a, b = max(lo, key=lambda d: d["when"].a), min(hi, key=lambda d: d["when"].a); w = [d for d in w if d not in (a, b)]
        return mc(E("Что произошло позже, чем ", "Мына екі оқиғаның арасында не болды: ") + a["ev"] + E(", но раньше, чем ", "; ") + b["ev"] + "?", up(x["ev"]), [up(d["ev"]) for d in w], listed([x, a, b, *w]))
    def kin(R, x, k):
        """Things of the same kind: from the topic first, then from the unit, then from the course."""
        out = []
        for pool in (T, [y for m in mates(t) for y in m.T], [y for m in ALL for y in m.T]):
            pool = [y for y in pool if y["g"] == x["g"] and y["name"] != x["name"] and y["d"] != x["d"] and not echo(y["name"], x["d"]) and not echo(x["name"], y["d"]) and not any(y["name"] == o["name"] or echo(y["name"], o["d"]) or echo(o["name"], y["d"]) for o in out)]; R.shuffle(pool); out += pool[:k - len(out)]
            if len(out) == k: return out
        return None
    def desc(R, x):
        w = kin(R, x, 3)
        return w and mc(E("Выберите верное описание: ", "Дұрыс сипаттамасын таңдаңыз: ") + x["name"] + ".", up(x["d"]), [up(y["d"]) for y in w], deal([x, *w]))
    def name(R, x):
        w = kin(R, x, 3); q = WHO[x["g"]]
        return w and mc(E(q[0] + ": ", q[1] + ": ") + x["d"] + "?", up(x["name"]), [up(y["name"]) for y in w], deal([x, *w]))
    join = lambda a, b: up(a["name"]) + " — " + b["d"]
    deal = lambda xs: E(*["; ".join(f"{cap(y['name'].v[i])} — {y['d'].v[i]}" for y in xs) + "." for i in (1, 2)])
    def tpair(R, x):
        w = kin(R, x, 4)
        return w and mc(E("В какой паре имя и описание соединены верно?" if x["g"] == "p" else "В какой паре название и описание соединены верно?", "Қай жұпта атауы мен сипаттамасы дұрыс берілген?"), join(x, x), [join(w[0], w[1]), join(w[1], w[2]), join(w[2], w[3])], deal([x, *w[:3]]))
    def todd(R, x):
        w = kin(R, x, 4)
        return w and mc(E("В какой паре допущена ошибка?", "Қай жұпта қате бар?"), join(x, w[3]), [join(y, y) for y in w[:3]], deal([x]))
    def gap(R, x): return mc(E("Что пропущено? ", "Бос орынға не тиісті? ") + x["gap"], up(x["o"][0]), [up(o) for o in x["o"][1:]], x["s"][0])
    def true(R, x):
        w = R.sample([y for y in S if y is not x], 3)
        fixed = E(*[" ".join(y["s"][0].v[i] for y in w) for i in (1, 2)])
        return mc(E("Какое утверждение верно?", "Қай тұжырым дұрыс?"), x["s"][0], [y["s"][R.randint(1, 3)] for y in w], E("Остальные утверждения неверны. На самом деле так: ", "Қалған тұжырымдар қате. Дұрысы мынау: ") + fixed)
    def false(R, x):
        w = R.sample([y for y in S if y is not x], 3)
        return mc(E("Какое утверждение неверно?", "Қай тұжырым қате?"), x["s"][R.randint(1, 3)], [y["s"][0] for y in w], E("Правильно так: ", "Дұрысы мынау: ") + x["s"][0])
    for kind, items, f, bump in [("when", D, when, 0), ("what", D, what, 0), ("pair", D, pair, 1), ("odd", D, odd, 1), ("first", line, first, 0), ("last", line, last, 0), ("order", line, order, 1), ("between", line, between, 1),
                                 ("desc", T, desc, 0), ("name", T, name, 0), ("tpair", T, tpair, 1), ("todd", T, todd, 1), ("gap", S, gap, 0), ("true", S, true, 1), ("false", S, false, 1)]: add(t, kind, items, f, bump)
for t in ALL: history(t)


# ---- contexts: a short text and five questions to it (only in mocks) -----------
def contexts():
    out = []
    for l in (DIR / "hist-ctx.txt").read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("# =") or l.startswith("# История Казахстана:"): continue
        k, v = l[0], l[1:].strip()
        if k == "=": i, lv, t = v.split(); out.append(dict(id=i, lv=int(lv), t=t, s=[], q=[]))
        elif k == "#": out[-1]["title"] = E(*two(v))
        elif k == ".": out[-1]["s"].append(two(v))
        elif k == "Q":
            a = [re.split(r"(?<=\?)\s+", x, maxsplit=1) for x in two(v)]; o = [bar(x[1]) for x in a]
            assert len(o[0]) == len(o[1]) == 4 and len(set(o[0])) == len(set(o[1])) == 4, v
            out[-1]["q"].append([E(a[0][0], a[1][0]), [E(*x) for x in zip(*o)], None])
        elif k == "!": out[-1]["q"][-1][2] = E(*two(v))
        else: raise ValueError(l)
    for c in out: assert len(c["q"]) == 5 and all(q[2] for q in c["q"]), c["id"]
    return {c["id"]: c for c in out}
CTX = contexts()
PAIRS = [W.split() for W in ("saka bauyrzhan|khanate symbols|altynsarin virgin|botai kenesary|kultegin alash|berke five|otrar december|usun constitution|karakhan y1916|reform world").split("|")]
assert sorted(sum(PAIRS, [])) == sorted(CTX)
def mock_part(R, lv, pick, slots, n):
    """Like the real part: ten separate questions, then two contexts with five each."""
    out = slots(10, {t: 1 for t in PLAN})
    for i in PAIRS[n - 1]:
        c = CTX[i]; assert c["lv"] == lv, i
        p = {"title": c["title"], "text": E(*["\n".join(x[j] for x in c["s"]) for j in (0, 1)])}
        for j, (q, o, why) in enumerate(c["q"]):
            raw = {**mc(q, o[0], o[1:], why), "p": p}
            v = {lg: build(raw, lg, random.Random(seed("history", i, j))) for lg in (1, 2)}
            assert None not in v.values(), (i, j)
            out.append({"f": "h_ctx", "i": f"{i}{j}", "t": c["t"], "d": lv, "q": v})
    return out
