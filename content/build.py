"""Builds the JSON the site reads. Run: npm run content"""
import importlib, json, re, pathlib
import extra, gen
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public/data"; (OUT / "q").mkdir(parents=True, exist_ok=True); (OUT / "notes").mkdir(exist_ok=True)
SRC = ROOT / "src/data"; SRC.mkdir(parents=True, exist_ok=True)
BANKS = {"sat-math": "sat_math", "sat-rw": "sat_rw", "ielts": "ielts", "topik-1": "topik1", "csca-math": "csca_math",
         "ent-math": "ent_math", "ent-mathlit": "ent_mathlit", "ap-calculus-ab": "ap_calc"}

def dump(path, data, **kw): path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":"), **kw), encoding="utf-8")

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

total = 0
for cid, mod in BANKS.items():
    B = importlib.import_module(mod).B
    B.section(None)
    extra.add(B, cid)
    if cid in gen.COURSES:
        for t, diff, s, ch, e in gen.run(cid): B.q(t, diff, s, ch, e)
    valid = {f"{u+1}.{t+1}" for u, un in enumerate(ids[cid]["units"]) for t in range(len(un["topics"]))}
    used = {}
    for it in B.items:
        assert it["t"] in valid, (cid, it["t"])
        if not it.get("m"): used[it["t"]] = used.get(it["t"], 0) + 1
    miss = sorted(valid - set(used))
    c = ids[cid]; c["deep"] = True; c["bank"] = used
    c["mock"] = [{"title": s["title"], "minutes": s["minutes"], "n": len(s["ids"])} for s in B.mock]
    dump(OUT / "q" / f"{cid}.json", {"items": B.items, "passages": B.passages, "mock": B.mock})
    total += len(B.items)
    f = ROOT / "content/notes" / f"{cid}.md"
    if f.exists():
        parts = re.split(r"^## (\d+\.\d+)\s*$", f.read_text(encoding="utf-8"), flags=re.M)[1:]
        notes = {k: v.strip() for k, v in zip(parts[::2], parts[1::2])}
        assert set(notes) <= valid, (cid, set(notes) - valid)
        gap = sorted(valid - set(notes))
        dump(OUT / "notes" / f"{cid}.json", notes)
    else: gap = ["all"]
    print(f"{cid:16} {len(B.items):4} questions, mock {[s['n'] for s in c['mock']]}, no practice: {miss or '-'}, no notes: {gap or '-'}")
dump(SRC / "catalog.json", cat)
print(len(cat), "exams,", sum(len(u["topics"]) for c in cat for u in c["units"]), "topics,", total, "questions")
