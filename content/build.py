"""Builds the JSON the site reads. Run: npm run content

Practice:  public/data/q/<course>/<topic>.json   {items, passages}
Mocks:     public/data/mock/<course>/<n>.json    {d, parts: [{title, minutes, items}], passages}
Kazakh versions of the ЕНТ courses end in .kk.json.
"""
import hashlib, importlib, json, pathlib, random, re, shutil, sys, warnings
from fractions import Fraction as F
from multiprocessing import Pool
warnings.filterwarnings("ignore")
import extra
from bank import chem, core, mathlit, plan
for m in plan.MODULES: importlib.import_module("bank." + m)
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT, SRC = ROOT / "public/data", ROOT / "src/data"
PER_TOPIC = 100

plain_number = lambda v: int(v) if v == int(v) else round(float(v), 4)  # fractions in the coordinates of graphs
def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=plain_number), encoding="utf-8")

def catalog():
    cat, cur = [], None
    for line in (ROOT / "content/catalog.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("= "):
            i, track, short, title, glyph, lang, scale = [s.strip() for s in line[2:].split("|")]
            lo, hi, step = re.fullmatch(r"(-?[\d.]+)-([\d.]+)-([\d.]+)", scale).groups()
            cur = {"id": i, "track": track, "short": short, "title": title, "glyph": glyph, "lang": lang, "scale": [float(lo), float(hi), float(step)], "units": []}
            cat.append(cur)
        elif line.startswith("~"):
            m, q = [s.strip() for s in line[1:].split("|")]
            if m: cur["minutes"] = int(m)
            if q: cur["questions"] = int(q)
        else:
            name, topics = line.split(":", 1)
            cur["units"].append({"name": name.strip(), "topics": [t.strip() for t in topics.split(";") if t.strip()]})
    ids = {c["id"]: c for c in cat}
    assert len(ids) == len(cat), "duplicate ids"
    kk = ROOT / "content/catalog.kk.txt"
    if kk.exists():
        for line in kk.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"): continue
            if line.startswith("= "):
                i, short, title = [s.strip() for s in line[2:].split("|")]
                cur = ids[i]; cur["kk"] = {"short": short, "title": title, "units": []}
            else:
                name, topics = line.split(":", 1)
                cur["kk"]["units"].append({"name": name.strip(), "topics": [t.strip() for t in topics.split(";") if t.strip()]})
        for c in cat:
            if "kk" in c: assert [len(u["topics"]) for u in c["units"]] == [len(u["topics"]) for u in c["kk"]["units"]], ("kk topics", c["id"])
    return cat, ids

def numeric_answer(q):
    """Turns a multiple-choice question with a plain number into one where the student types the number."""
    v = F(q["_v"])
    forms = [f"{v.numerator}/{v.denominator}", f"{float(v):.4f}".rstrip("0").rstrip(".")] if v.denominator > 1 else [str(v.numerator)]
    return {**{k: z for k, z in q.items() if k not in ("c", "a", "k", "_v")}, "k": "num", "a": forms}

def finish(it, lang, prefix, num):
    """One finished question in one language."""
    q = it["q"][lang]; h = random.Random(core.seed(it["f"], it["i"], prefix, "num")).random()
    if "_v" in q:
        if h < num and len(str(q["_v"])) <= 6 and "Which" not in q["s"]: q = numeric_answer(q)
        else: q = {k: z for k, z in q.items() if k != "_v"}
    q = {k: z for k, z in q.items() if k not in ("_o", "_k")}
    return {"id": f"{prefix}{it['f']}.{it['i']}", "f": it["f"], "t": it["t"], "d": it["d"], **q}

def lift_passages(items, extra=None):
    """Texts live once per file; questions point at them."""
    ps = {}
    for q in items:
        p = q.get("p")
        if isinstance(p, dict):
            k = hashlib.md5(json.dumps(p, ensure_ascii=False).encode()).hexdigest()[:8]; ps[k] = p; q["p"] = k
        elif p and extra: ps[p] = extra[p]
    return ps

def old_bank(cid, c):
    """Hand-written questions. The ones made by the first version's templates are not used any more."""
    if not c.get("old"): return [], {}, []
    B = importlib.import_module(c["old"]).B
    B.section(None); extra.add(B, cid)
    return B.items, B.passages, B.mock

def practice(a):
    cid, t = a; c = plan.COURSES[cid]
    return cid, t, core.fill(cid, t, c["plan"][t], c.get("per", {}).get(t, PER_TOPIC), c["langs"], salt="p" + t if c.get("apart") else "p", n=c.get("n", 4))

def spread(weights, n, R):
    """n topics, as close to the weights as possible."""
    s = sum(weights.values()); raw = {t: v * n / s for t, v in weights.items()}; out = {t: int(v) for t, v in raw.items()}
    for t in sorted(raw, key=lambda t: (out[t] - raw[t], R.random()))[: n - sum(out.values())]: out[t] += 1
    ts = [t for t, k in out.items() for _ in range(k)]; R.shuffle(ts); return ts

def mocks(cid):
    c = plan.COURSES[cid]; lg = c["langs"]; taken = set(TAKEN[cid]); out = []
    for n, lv in enumerate(c.get("levels", plan.LEVELS), 1):
        R = random.Random(core.seed(cid, "mock", n)); parts, used = [], {}
        def pick(names, t):
            """A new question from one of the templates, the least used first."""
            for name in sorted(names, key=lambda x: (used.get(x, 0), R.random())):
                got = core.fill(cid, t, [name], 1, lg, salt=f"m{n}.{used.get(name, 0)}", taken=taken, n=c.get("n", 4))
                if got: used[name] = used.get(name, 0) + 1; got[0]["i"] = f"{used[name]}"; return got[0]
            return None
        def slots(k, weights, only=None):
            ts = spread(weights, k, R); mix = plan.MIX[lv]; want = {d: round(k * mix[d - 1]) for d in (1, 2, 3)}; want[2] += k - sum(want.values()); res = []
            have = lambda t, d: [x for x in c["plan"][t] if core.T[x][1] == d and (only is None or only(x))]
            # topics with the fewest levels choose first
            for t in sorted(ts, key=lambda t: sum(bool(have(t, d)) for d in (1, 2, 3))):
                order = [(d, have(t, d)) for d in sorted((1, 2, 3), key=lambda d: (want[d] <= 0, -want[d]))]
                # another kind of question is better than the same kind twice in one mock
                if c.get("fresh"): order = [(d, [x for x in xs if not used.get(x)]) for d, xs in order] + order
                for d, xs in order:
                    q = pick(xs, t) if xs else None
                    if q: want[d] -= 1; res.append(q); break
            return res
        for title, minutes, k, weights in c["parts"]:
            if weights is None and isinstance(c["frq"][0], dict):
                # one task of every kind; the next mock starts from the next template
                items = []
                for g in c["frq"]:
                    names = list(g); items.append(next(filter(None, (pick([x], g[x]) for x in names[(n - 1) % len(names):] + names)), None))
            elif weights is None: items = [pick([x], "8.3") for x in R.sample(c["frq"], k)]
            elif callable(weights): items = weights(R, lv, pick, slots, n)
            elif c.get("ent"):
                plain = lambda x: not x.startswith("z_"); items = slots(25, weights, plain)
                name = sorted(c["ctx"], key=lambda x: core.seed(cid, x))[(n - 1) % len(c["ctx"])]; f, d = mathlit.CTX[name]; i = 0
                while True:
                    i += 1; r = f(random.Random(core.seed(cid, name, n, i)))
                    if r is None: continue
                    title_, text, raws = r; qs = []
                    if None in raws: continue
                    for j, raw in enumerate(raws):
                        raw["p"] = {"title": title_, "text": text}
                        v = {l: core.build(raw, l, random.Random(core.seed(cid, name, n, i, j))) for l in lg}
                        if None in v.values(): break
                        qs.append({"f": name, "i": f"{i}.{j}", "t": c["ctx"][name], "d": d, "q": v})
                    if len(qs) == 5: break
                items += qs; ALL = [(x, t) for t, ns in c["plan"].items() for x in ns if x.startswith("z_")]
                for tail, kind in (("_multi", "multi"), ("match", "match")):
                    nm = [z for z in ALL if (z[0].endswith("_multi") == (kind == "multi"))]; R.shuffle(nm)
                    items += [pick([nm[j % len(nm)][0]], nm[j % len(nm)][1]) for j in range(5)]
            else: items = slots(k, weights)
            if c.get("up"): items.sort(key=lambda q: q["d"])
            if c.get("bytopic"): items.sort(key=lambda q: (q["t"], q["d"]))
            assert len(items) == k and None not in items, (cid, n, title, len(items))
            parts.append((title, minutes, items))
        out.append((n, lv, parts))
    return cid, out

def main():
    cat, ids = catalog(); only = sys.argv[1:] or list(plan.COURSES); total = 0
    global TAKEN
    jobs = [(cid, t) for cid in only if plan.COURSES[cid].get("plan") for t in plan.COURSES[cid]["plan"]]
    with Pool() as p: made = p.map(practice, jobs, chunksize=1)
    TAKEN = {cid: set() for cid in only}
    for cid, t, got in made: TAKEN[cid] |= {core.key(it["q"][plan.COURSES[cid]["langs"][0]]) for it in got}
    with Pool() as p: exams = dict(p.map(mocks, [cid for cid in only if plan.COURSES[cid].get("plan")], chunksize=1))
    for cid in only:
        c, e = plan.COURSES[cid], ids[cid]; shutil.rmtree(OUT / "q" / cid, ignore_errors=True); shutil.rmtree(OUT / "mock" / cid, ignore_errors=True)
        topics = [f"{u+1}.{t+1}" for u, un in enumerate(e["units"]) for t in range(len(un["topics"]))]; items, passages, mock = old_bank(cid, c); counts = {}
        if c.get("plan"): assert set(c["plan"]) == set(topics), (cid, set(c["plan"]) ^ set(topics))
        for lg in c["langs"]:
            tail = ".kk.json" if lg == 2 else ".json"
            for t in topics:
                mine = [dict(q) for q in items if q["t"] == t and not (c.get("keepmock") and q.get("m"))] if lg != 2 else []
                if c.get("plan"):
                    for q in mine: q.pop("m", None)
                    mine += [finish(it, lg, f"{cid}/{t}.", c.get("num", 0)) for k, tt, got in made if (k, tt) == (cid, t) for it in got]
                if not mine: continue
                ps = lift_passages(mine, passages); counts[t] = sum(1 for q in mine if not q.get("m")); total += len(mine)
                dump(OUT / "q" / cid / (t + tail), {"items": mine, "passages": ps})
            for n, lv, parts in exams.get(cid, []):
                ps, done = {}, []
                for i, (title, minutes, its) in enumerate(parts):
                    qs = [finish(it, lg, f"{cid}/m{n}.{i}.", c.get("num", 0)) for it in its]; ps |= lift_passages(qs); total += len(qs)
                    done.append({"title": plan.TITLES_KK.get(title, title) if lg == 2 else title, "minutes": minutes, "items": qs})
                dump(OUT / "mock" / cid / (str(n) + tail), {"d": lv, "parts": done, "passages": ps})
        if not c.get("plan") and mock:
            by = {q["id"]: q for q in items}; parts = [{"title": s["title"], "minutes": s["minutes"], "items": [{k: v for k, v in by[i].items() if k != "m"} for i in s["ids"]]} for s in mock]
            dump(OUT / "mock" / cid / "1.json", {"d": 2, "parts": parts, "passages": {q["p"]: passages[q["p"]] for s in parts for q in s["items"] if q.get("p")}})
            e["levels"] = [2]; e["parts"] = [{"title": s["title"], "minutes": s["minutes"], "n": len(s["ids"])} for s in mock]
        elif cid in exams:
            e["levels"] = [lv for _, lv, _ in exams[cid]]; e["parts"] = [{"title": a, "minutes": b, "n": len(its)} for a, b, its in exams[cid][0][2]]
        e["deep"] = True; e["bank"] = counts
        for tail in ("", ".kk"):
            f = ROOT / "content/notes" / f"{cid}{tail}.md"
            if f.exists():
                parts = re.split(r"^## (\d+\.\d+)\s*$", f.read_text(encoding="utf-8"), flags=re.M)[1:]
                notes = {k: v.strip() for k, v in zip(parts[::2], parts[1::2])}
                if "chemistry" in cid: notes = {k: chem.chem(v) for k, v in notes.items()}  # formulas in backquotes
                assert set(notes) <= set(topics), (cid, set(notes) - set(topics))
                dump(OUT / "notes" / f"{cid}{tail}.json", notes)
        low = {t: counts.get(t, 0) for t in topics if counts.get(t, 0) < PER_TOPIC}
        print(f"{cid:16} {sum(counts.values()):5} practice, mocks {len(e.get('levels', []))}, fewer than {PER_TOPIC}: {low or '-'}")
    if len(only) == len(plan.COURSES): dump(SRC / "catalog.json", cat)
    print(len(cat), "exams,", sum(len(u["topics"]) for c in cat for u in c["units"]), "topics,", total, "questions")

if __name__ == "__main__": main()
