"""IELTS. Texts and recordings are our own; every answer is tied to a sentence of the text.

Reading files (content/texts/ielts-read-*.txt):
  @ id | Title | level            a passage
  = name | v1 | v2   & a b | x ; y | ...   slots, as in the TOPIK files
  A | heading | paragraph         "*" stands before the sentence that carries the main idea
  x | heading | heading | ...     headings that fit no paragraph
  T1, F1, N1 | statement | quote  true, false, not given; the digit is the level
  I1 | information | quote        which paragraph contains it
  M1 | question | right | wrong | wrong | wrong | quote
  G1 | sentence with ___ | answer/other spelling | quote
Listening files (ielts-listen-*.txt) have "f:" and "m:" lines instead of paragraphs, G and M as above, and
  V1 | question | answer with one {slot} | quote     wrong answers are the other values of the slot
  O | task | option | option ...  the list for matching tasks
  P1 | person or thing | option | quote
A quote is a piece of the text; the engine finds the whole sentence and stops if it is not there."""
import pathlib, random, re
from .core import tpl, mc, gap, fixed, build, seed, T
from .topik import scene
from . import ielts_gen as gen

DIR = pathlib.Path(__file__).parent.parent / "texts"
PLAN = {t: [] for t in "1.1 1.2 1.3 1.4 1.5 2.1 2.2 2.3 2.4 3.1 3.2 4.1 4.2 4.3".split()}
def put(topic, name, level):
    PLAN[topic].append(name); return tpl(name, level)
bar = lambda s: [x.strip() for x in s.split("|")]
up = lambda s: s[0].upper() + s[1:]
def load(file):
    out = []
    for n, l in enumerate((DIR / f"ielts-{file}.txt").read_text().splitlines(), 1):
        if not l.strip() or l.startswith("#"): continue
        where = f"{file}:{n}"; h, _, r = l.partition(" ")
        if h == "@":
            b = bar(r); assert len(b) == 3, where
            out.append({"id": b[0], "title": b[1], "lv": int(b[2]), "slots": [], "par": [], "say": [], "x": [], "qs": []}); continue
        f = out[-1]
        if h in ("=", "&"):
            k, *v = bar(r); v = [[tuple(y.strip().split("^")) for y in (x.split(" ; ") if h == "&" else [x])] for x in v]; assert all(len(x) == len(k.split()) for x in v), where; f["slots"].append((k.split(), v))
        elif h in ("f:", "m:"): f["say"].append([h[0], r.strip()])
        elif re.fullmatch("[A-H]", h): b = bar(r.lstrip("| ")); assert len(b) < 3, where; f["par"].append((h, *(b if len(b) == 2 else ["", b[0]])))
        elif h == "x": f["x"] += bar(r.lstrip("| "))
        elif h == "O": b = bar(r.lstrip("| ")); f["list"] = b
        elif re.fullmatch("[TFNIMGPV][123]", h):
            b = bar(r.lstrip("| ")); want = {"T": 2, "F": 2, "N": 2, "I": 2, "M": 6, "G": 3, "P": 3, "V": 3}[h[0]]; assert len(b) == want, (where, len(b), l)
            f["qs"].append({"k": h[0], "lv": int(h[1]), "b": b, "at": where, **({"list": f["list"]} if h[0] == "P" else {})})
        else: raise ValueError(where + " " + l)
    bad = []
    for f in out:
        # every slot value must be usable: try a few variants now, so that a broken quote stops the build
        for i in range(6 if f["slots"] else 1):
            g = scene(f, random.Random(i)); p = passage(f, g)
            for l, h, _ in f["par"]: assert not h or heading(f, l, g, p, random.Random(1)), (f["id"], l)
            for q in f["qs"]:
                try: ask(f, q, g, p, random.Random(1))
                except AssertionError as e: bad.append(str(e))
    assert not bad, "\n".join(sorted(set(bad)))
    return out
CUT = re.compile(r"(?:(?<=[.!?])|(?<=[.!?][”’\"]))(?<!Mr\.)(?<!Dr\.)(?<!St\.)(?<!Mrs\.)\s+(?=\*?[A-Z“‘\"$£\d])")
def sentences(t): return CUT.split(t)
def passage(f, g):
    if f["say"]: return {"title": g(f["title"]), "text": "", "audio": [[w, g(x)] for w, x in f["say"]]}
    return {"title": g(f["title"]), "text": "\n\n".join(f"**{l}** {g(t).replace('*', '')}" for l, _, t in f["par"])}
def find(f, g, quote, at):
    """The sentence with the quote and the paragraph it stands in."""
    hits = [(l, s) for l, t in ([(l, g(t).replace("*", "")) for l, _, t in f["par"]] or [(w, g(x)) for w, x in f["say"]]) for s in sentences(t) if g(quote) in s]
    assert hits, (at, "no such words", g(quote)); assert len(hits) == 1, (at, "found more than once", g(quote)); return hits[0]
NUM = dict(zip("one two three four five six seven eight nine ten eleven twelve".split(), map(str, range(1, 13))))
def alts(ans):
    """Other correct ways of writing the same answer: 14 March, 5:30, 3 for three."""
    out = list(ans)
    for a in ans:
        m = re.fullmatch(r"(\d+)(st|nd|rd|th) ([A-Z]\w+)", a)
        if m: out += [f"{m[1]} {m[3]}", f"{m[3]} {m[1]}", f"{m[3]} {m[1]}{m[2]}"]
        if re.fullmatch(r"\d+[.]\d\d", a): out.append(a.replace(".", ":"))
        if re.fullmatch(r"[\d ]{9,}", a): out.append(a.replace(" ", ""))
        if re.fullmatch(r"[A-Z]{2}\d \d[A-Z]{2}", a): out.append(a.replace(" ", ""))
        if "," in a and a.replace(",", "").isdigit(): out.append(a.replace(",", ""))
        if a in NUM: out.append(NUM[a])
        if a in NUM.values(): out.append(next(k for k, v in NUM.items() if v == a))
    return list(dict.fromkeys(out))
TF = ["True", "False", "Not given"]
ONE = "Write no more than two words and/or a number."
def ask(f, q, g, p, R):
    k, b = q["k"], [g(x) for x in q["b"]]; l, s = find(f, g, q["b"][-1], q["at"]); talk = bool(f["say"]); s = s.strip()
    en, ru = (f"You hear: “{s}”", f"В записи: «{s}»") if talk else (f"Paragraph {l}: “{s}”", f"Абзац {l}: «{s}»")
    base = dict(p=p, key="|".join([f["id"], k, b[0], str(b[1])]))
    if k in "TFN":
        if k == "F": en, ru = "The text says something different. " + en, "В тексте сказано другое. " + ru
        if k == "N": en, ru = f"The closest place is paragraph {l}: “{s}” The text does not say whether the statement is right or wrong.", f"Ближе всего абзац {l}: «{s}» Верно утверждение или нет, из текста узнать нельзя."
        return fixed(f"Do the following statements agree with the information in the text?\n\n**{b[0]}**", TF, "TFN".index(k), en, er=ru, **base)
    if k == "I":
        ls = [x[0] for x in f["par"]]; return fixed(f"Which paragraph contains the following information?\n\n**{b[0]}**", ls, ls.index(l), en, er=ru, **base)
    if k == "M":
        assert len({x.lower() for x in b[1:5]}) == 4, (q["at"], b); return mc(("Listen and choose the correct answer.\n\n" if talk else "") + b[0], b[1], b[2:5], en, er=ru, **base)
    if k == "V":
        m = re.search(r"\{(\w+)\}", q["b"][1]); n = m[1]; ns, vals = next(x for x in f["slots"] if n in x[0]); i = ns.index(n); lab = {x[i][0]: x[i][-1] for x in vals}; mine = lab[g("{%s}" % n)]; near = [lab.get(g("{%s}" % o)) for o in ns if o != n]
        rest = [v for v in dict.fromkeys(lab.values()) if v != mine]; R.shuffle(rest); rest.sort(key=lambda v: v not in near); assert len(rest) >= 3, (q["at"], "few values")
        say = lambda v: up(q["b"][1].replace(m[0], v)); base["key"] = "|".join([f["id"], k, b[0], mine])
        return mc("Listen and choose the correct answer.\n\n" + b[0], say(mine), [say(v) for v in rest[:3]], en, er=ru, **base)
    if k == "G":
        ans = [x.strip() for x in b[1].split("/")]; assert "___" in b[0], q["at"]; assert len(re.sub(r"\d[\d.,:]*", "", ans[0]).split()) <= 2, (q["at"], ans)
        hay = " ".join(x for _, x in p["audio"]) if talk else p["text"]; spelt = re.sub(r"(?<=\b[A-Z])[-, ]+(?=[A-Z]\b)", "", hay)
        assert any(a.lower() in hay.lower() or a.lower() in spelt.lower() for a in ans), (q["at"], "answer not in the text", ans)
        ans = alts(ans)
        return gap((f"Listen and complete the notes. {ONE}" if talk else ONE.replace("number.", "number from the text.")) + "\n\n" + b[0].replace("___", "______"), ans, en, er=ru, **base)
    if k == "P":
        task, *opts = [g(x) for x in q["list"]]; assert b[1] in opts, (q["at"], b[1], opts)
        opts.sort(key=lambda o: seed(f["id"], o)); return fixed(f"Listen and choose from the list. {task}\n\n**{b[0]}**", opts, opts.index(b[1]), en, er=ru, **base)
def heading(f, l, g, p, R):
    _, h, t = next(x for x in f["par"] if x[0] == l); key = next((s for s in sentences(t) if s.startswith("*")), None); assert key, (f["id"], l, "no key sentence")
    bad = [x[1] for x in f["par"] if x[0] != l] + f["x"]; s = g(key[1:])
    return mc(f"Choose the correct heading for paragraph {l}.", g(h), [g(x) for x in R.sample(bad, 3)], f"The whole paragraph is about this. The key sentence is: “{s}”", er=f"Весь абзац об этом. Главное предложение: «{s}»", p=p, key=f"{f['id']}|H|{l}")

READ = {"T": "1.1", "F": "1.1", "N": "1.1", "I": "1.3", "M": "1.4", "G": "1.5"}
HEAR = {"M": "2.2", "V": "2.2", "P": "2.3"}
FILES = {}
def practice(file, gaps="2.4", split=0):
    FILES[file] = fs = load(file)
    for f in fs:
        one = not f["slots"]
        for j, q in enumerate(f["qs"]):
            t = (HEAR.get(q["k"], gaps) if f["say"] else READ[q["k"]])
            def _f(R, f=f, q=q):
                g = scene(f, R); p = passage(f, g)
                if split and seed(repr(p)) % split == 0: return None      # kept for the mock tests
                return ask(f, q, g, p, R)
            put(t, f"i{t.replace('.', '')}_{f['id']}_{j}", q["lv"])(_f)
        for l, h, _ in f["par"]:
            if not h: continue
            def _h(R, f=f, l=l): g = scene(f, R); return heading(f, l, g, passage(f, g), R)
            put("1.2", f"i12_{f['id']}_{l}", f["lv"])(_h)
def whole(f, R, n, gaps="2.4", ok=lambda p: True):
    """All questions of one text, for a mock test: headings first, then the rest as they are written."""
    while True:
        g = scene(f, R); p = passage(f, g)
        if ok(p): break
    raw = ([("1.2", f["lv"], heading(f, l, g, p, R), f"h{l}") for l, h, _ in f["par"] if h]) + [((HEAR.get(q["k"], gaps) if f["say"] else READ[q["k"]]), q["lv"], ask(f, q, g, p, R), str(j)) for j, q in enumerate(f["qs"])]
    return [{"f": f"m_{f['id']}_{j}", "i": f"m{n}", "t": t, "d": d, "q": {0: build(r, 0, R)}} for t, d, r, j in raw]
practice("read-p")
practice("listen-1", "2.1", split=3)
practice("listen-2")
practice("listen-4")
def join(rows, voice): return [[voice, x] for x in rows]
def place_q(g, name, i, s, title, p, rows):
    ref = [(y, j) for y, j, _ in rows if y != name and y.lower() in s.lower()]; more = " ".join(f"{y} is {'the ' if j < 6 else ''}{gen.EN7[j]}." for y, j in ref); also = " ".join(f"{y}: {gen.RU7[j]}." for y, j in ref)
    return fixed(f"Listen and choose the correct place. {g}\n\n**{name}**", [up(x) for x in gen.EN7], i, f"You hear: “{s}” {more} So {name.lower()} is {gen.EN7[i] if i == 6 else 'the ' + gen.EN7[i]}.", er=f"В записи: «{s}» {also} Значит, {name.lower()}: {gen.RU7[i]}.", p=p, key=f"map|{title}|{name}|{i}|{s}")
def item_q(task, name, i, s, opts, title, p):
    return fixed(f"Listen and choose from the list. {task}\n\n**{name}**", opts, i, f"You hear: “{s}”", er=f"В записи: «{s}»", p=p, key=f"list|{title}|{name}|{i}")
for _j, _t in enumerate(gen.PLANS):
    for _n in range(2):
        @put("2.3", f"i23_map_{_j}_{_n}", 2)
        def _f(R, t=_t):
            title, talk, task, rows = gen.plan_talk(R, t); name, i, s = R.choice(rows)
            if seed(repr(talk)) % 3 == 0: return None      # kept for the mock tests
            return place_q(task, name, i, s, title, {"title": title, "text": "", "audio": join(talk, R.choice("fm"))}, rows)
for _j, _t in enumerate(gen.LISTS[:5]):
    for _n in range(2):
        @put("2.3", f"i23_list_{_j}_{_n}", 1 + _n)
        def _f(R, t=_t):
            title, talk, task, opts, rows = gen.list_talk(R, t); name, i, s = R.choice(rows); return item_q(task, name, i, s, opts, title, {"title": title, "text": "", "audio": join(talk, R.choice("fm"))})
MOCK = {}
for _k in ("read-m1", "read-m2", "read-m3", "listen-m2", "listen-m3", "listen-m4"): MOCK.update({f["id"]: f for f in load(_k)})

def mock_listening(R, lv, pick, slots, n):
    """Four sections with ten questions each: a conversation, a talk with a plan or a list, a discussion, a lecture."""
    one = whole(FILES["listen-1"][n - 1], R, n, "2.1", lambda p: seed(repr(p)) % 3 == 0); two = whole(MOCK[f"s2-{n}"], R, n); voice = MOCK[f"s2-{n}"]["say"][0][0]; other = "m" if voice == "f" else "f"; half = []
    if n % 2:
        while True:
            title, talk, task, rows = gen.plan_talk(R, gen.PLANS[n // 2])
            if seed(repr(talk)) % 3 == 0: break
        p = {"title": title, "text": "", "audio": join(talk, other)}; half = [place_q(task, a, i, s, title, p, rows) for a, i, s in sorted(R.sample(rows[1:], 5), key=rows.index)]
    else:
        title, talk, task, opts, rows = gen.list_talk(R, gen.LISTS[4 + n // 2]); p = {"title": title, "text": "", "audio": join(talk, other)}; half = [item_q(task, a, i, s, opts, title, p) for a, i, s in rows[:5]]
    return one + two + [{"f": "m_half", "i": f"m{n}.{j}", "t": "2.3", "d": 2, "q": {0: build(r, 0, R)}} for j, r in enumerate(half)] + whole(MOCK[f"s3-{n}"], R, n) + whole(MOCK[f"s4-{n}"], R, n)
def mock_reading(R, lv, pick, slots, n):
    """Three texts with 13, 13 and 14 questions. The tenth test uses the three texts of the first version of the site."""
    if n < 10: return [q for x in "abc" for q in whole(MOCK[f"m{n}{x}"], R, n)]
    import importlib; B = importlib.import_module("ielts").B; by = {q["id"]: q for q in B.items}
    return [{"f": "old", "i": f"m{n}.{j}", "t": q["t"], "d": q["d"], "q": {0: {**{k: v for k, v in q.items() if k not in ("id", "t", "d", "m", "p", "f")}, "p": B.passages[q["p"]]}}} for j, q in enumerate(by[i] for s in B.mock for i in s["ids"])]
