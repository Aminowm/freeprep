"""ACT Science: questions about the scenes of act_sci.py and about the debates of content/texts/act-debate.txt."""
import pathlib, re
from .core import *
from .act_sci import S
ID = {s["id"]: s for s in S}
DIR = pathlib.Path(__file__).parent.parent / "texts"
up = lambda s: s if s.startswith("pH") else s[0].upper() + s[1:]
def num(v, k=None):
    if k is None: return f"{v:g}"
    return f"{v:,.{k}f}"
def unit(v, u, short=False):
    u = u.replace(" per day", "") if short else u; return f"{v}{'' if u in ('', '%', '°') else ' '}{u}".strip()
TR = ["increased only", "decreased only", "increased, then decreased", "decreased, then increased", "stayed the same"]
def trend(ys):
    d = [b - a for a, b in zip(ys, ys[1:])]; m = max(map(abs, ys)) or 1
    if all(x == 0 for x in d): return 4
    if all(x > 0 for x in d): return 0
    if all(x < 0 for x in d): return 1
    for k in range(1, len(d)):
        if all(x > 0 for x in d[:k]) and all(x < 0 for x in d[k:]): return 2
        if all(x < 0 for x in d[:k]) and all(x > 0 for x in d[k:]): return 3
    return None
class Sc:
    """One scene with its numbers."""
    def __init__(c, s, R):
        c.s = s; c.xn, c.xu, c.xs = s["x"]; c.yn, c.yu, c.k = s["y"]; c.gp, c.gs, c.gk = s["g"]; c.zn, c.zu, c.zs = s["z"]; F, H = s["f"](R), s["h"](R); b = F(s["x0"], s["g2"]); r = lambda v: round(v, c.k) if c.k else round(v)
        c.F, c.H, c.r = F, H, r; c.t1 = [[r(F(x, i)) for i in range(len(c.gs))] for x in c.xs]; c.t2 = [r(b * H(z) / H(s["z0"])) for z in c.zs]; c.id = s["id"]; c.same = c.xs.index(s["x0"]), c.zs.index(s["z0"])
        zt = lambda z: s["zfmt"][c.zs.index(z)] if "zfmt" in s else unit(num(z), c.zu, True); d = dict(x0=unit(num(s["x0"]), c.xu, True), z0=zt(s["z0"]), g=c.gs[s["g2"]])
        hd = lambda n, u: up(re.sub(r"^the ", "", n)) + (f" ({u})" if u else ""); gh = lambda g: f"Lamp {g}" if len(g) == 1 else up(g)
        c.T1 = f"**Table 1.** {hd(c.yn, c.yu)}\n\n| {hd(c.xn, c.xu)} | " + " | ".join(map(gh, c.gs)) + " |\n|" + "---|" * (len(c.gs) + 1) + "\n" + "\n".join(f"| {num(x)} | " + " | ".join(num(v, c.k) for v in row) + " |" for x, row in zip(c.xs, c.t1))
        c.T2 = f"**Table 2.** {hd(c.yn, c.yu)}, {c.g(s['g2'])}\n\n| {hd(c.zn, c.zu)} | {hd(c.yn, c.yu)} |\n|---|---|\n" + "\n".join(f"| {num(z)} | {num(v, c.k)} |" for z, v in zip(c.zs, c.t2))
        c.text = f"{s['intro']}\n\n**Experiment 1.** {s['e1'].format(**d)}\n\n{c.T1}\n\n**Experiment 2.** {s['e2'].format(**d)}\n\n{c.T2}"; c.p = {"title": s["title"], "text": c.text}
    def at(c, n): return "with" if n.startswith("the number of") else "at"
    def g(c, i): return c.gp.format(c.gs[i])
    def X(c, x): return c.lab(c.xn, x, c.xu)
    def Z(c, z): return c.lab(c.zn, z, c.zu)
    def lab(c, n, v, u):
        """A value with its unit: 20 °C, pH 5, 3 springs."""
        if n == "the pH": return f"pH {num(v)}"
        if n.startswith("the number of"): w = n.split(" ")[3]; return f"{num(v)} {w if v != 1 else w[:-1]}"
        return unit(num(v), u)
    def B(c, v, z=0): return unit(num(v), c.zu if z else c.xu)
    def Y(c, v): return unit(num(v, c.k), c.yu)
    def col(c, i): return [r[i] for r in c.t1]
    def key(c, *a): return "|".join(map(str, (c.id,) + a))
def scene(R, sid=None): return Sc(ID[sid] if sid else R.choice(S), R)
Q = {}
def q(name, lv, topic):
    def w(f): Q[name] = (f, lv, topic); return f
    return w
def uniq(right, ws, n=3):
    out = []
    for x in ws:
        if x != right and x not in out: out.append(x)
    return out[:n] if len(out) >= n else None

@q("read", 1, "4.1")
def _(c, R):
    a, i = R.randrange(len(c.xs)), R.randrange(len(c.gs)); v = c.t1[a][i]; w = [c.Y(x) for r in c.t1 for x in r]; R.shuffle(w); near = [c.Y(c.t1[a][j]) for j in range(len(c.gs)) if j != i] + [c.Y(c.t1[b][i]) for b in (a - 1, a + 1) if 0 <= b < len(c.xs)]; R.shuffle(near); w = uniq(c.Y(v), near + w)
    return w and mc(f"According to Table 1, what was {c.yn} {c.g(i)} when {c.xn} was {c.B(c.xs[a])}?", c.Y(v), w, f"Find the row for {c.X(c.xs[a])} and the column “{c.gs[i]}” in Table 1. The value is {c.Y(v)}.", key=c.key("read", a, i))
@q("best", 1, "4.1")
def _(c, R):
    i = R.randrange(len(c.gs)); ys = c.col(i); hi = R.random() < .6; m = (max if hi else min)(ys)
    if ys.count(m) > 1: return None
    a = ys.index(m); w = R.sample([c.X(x) for x in c.xs if x != c.xs[a]], 3); return mc(f"In Experiment 1, at which value of {c.xn} was {c.yn} {c.g(i)} the {'greatest' if hi else 'smallest'}?", c.X(c.xs[a]), w, f"The {'greatest' if hi else 'smallest'} value in the column “{c.gs[i]}” is {c.Y(m)}. It stands in the row for {c.X(c.xs[a])}.", key=c.key("best", i, hi))
def trendq(c, R, ys, head, tail, key):
    t = trend(ys)
    if t is None: return None
    o = sorted([t] + R.sample([x for x in range(5) if x != t], 3)); return fixed(head, [up(TR[x]) for x in o], o.index(t), f"The values are {', '.join(num(y, c.k) for y in ys)}. {['Each is greater than the one before.', 'Each is smaller than the one before.', 'They rise to the greatest value and then fall.', 'They fall to the smallest value and then rise.', 'They do not change.'][t]}" + tail, key=key)
@q("trend", 1, "4.1")
def _(c, R):
    i = R.randrange(len(c.gs)); return trendq(c, R, c.col(i), f"In Experiment 1, as {c.xn} increased from {c.B(c.xs[0])} to {c.B(c.xs[-1])}, {c.yn} {c.g(i)}:", "", c.key("tr", i))
@q("trend2", 1, "4.1")
def _(c, R): return trendq(c, R, c.t2, f"In Experiment 2, as {c.zn} increased from {c.B(c.zs[0], 1)} to {c.B(c.zs[-1], 1)}, {c.yn}:", "", c.key("tr2"))
def bands(c, lo, hi): return [f"Less than {c.Y(lo)}", f"Between {c.Y(lo)} and {c.Y(hi)}", f"More than {c.Y(hi)}"]
@q("mid", 2, "4.1")
def _(c, R):
    two = R.random() < .5; xs, ys = (c.zs, c.t2) if two else (c.xs, c.col(i := R.randrange(len(c.gs)))); t = trend(ys)
    if t not in (0, 1) or len(xs) < 4 or (two and c.zu == "" and c.zn != "the pH") or "number" in (c.zn if two else c.xn): return None
    a = R.randrange(len(xs) - 1); mid = (xs[a] + xs[a + 1]) / 2
    if abs(ys[a] - ys[a + 1]) < .08 * max(ys): return None
    cut = sorted(ys); j = sorted((ys[a], ys[a + 1])); k = cut.index(j[0]); o = [f"Less than {c.Y(cut[0])}"] + [f"Between {c.Y(u)} and {c.Y(v)}" for u, v in zip(cut, cut[1:])] + [f"More than {c.Y(cut[-1])}"]; b = k + 1; s = max(0, min(b - R.randint(0, 3), len(o) - 4)); four = o[s:s + 4]
    if b - s not in range(4) or len(set(four)) < 4: return None
    return fixed(f"Suppose another trial had been done in Experiment {2 if two else 1} with {(c.zn if two else c.xn)} at {c.B(mid, two)}{'' if two else ' ' + c.g(i)}. {up(c.yn)} would most likely have been:", four, b - s, f"{(c.Z if two else c.X)(mid)} lies between {(c.Z if two else c.X)(xs[a])} and {(c.Z if two else c.X)(xs[a + 1])}. The values change steadily, so the result should lie between {c.Y(ys[a])} and {c.Y(ys[a + 1])}.", key=c.key("mid", two, a, None if two else i))
@q("next", 2, "4.1")
def _(c, R):
    if c.s.get("time") and c.id == "insu" or c.id in ("solar", "leaf", "yeast", "enz"): return None
    i = R.randrange(len(c.gs)); ys = c.col(i); t = trend(ys)
    if t not in (0, 1) or abs(ys[-1] - ys[-2]) < .05 * max(ys): return None
    step = c.xs[-1] - c.xs[-2]; x = c.xs[-1] + step
    if c.xu == "%" and x > 100 or c.id in ("seed", "conc", "light", "solu"): return None
    o = [f"Less than {c.Y(min(ys))}", f"Between {c.Y(min(ys))} and {c.Y(sorted(ys)[1])}" if t == 0 else f"Between {c.Y(min(ys))} and {c.Y(sorted(ys)[-2])}", f"Exactly {c.Y(sorted(ys)[-2] if t == 0 else sorted(ys)[1])}", f"More than {c.Y(max(ys))}"]
    return fixed(f"The results of Experiment 1 follow a clear trend. If it continues, {c.yn} {c.g(i)} {c.at(c.xn)} {c.X(x)} would most likely be:", o, 3 if t == 0 else 0, f"{up(c.yn)} {'grows' if t == 0 else 'falls'} in every step. {up(c.at(c.xn))} {c.X(x)}, beyond the last row, it should be {'greater' if t == 0 else 'smaller'} than the last value, {c.Y(ys[-1])}.", key=c.key("next", i))
@q("jump", 2, "4.1")
def _(c, R):
    i = R.randrange(len(c.gs)); ys = c.col(i); d = [abs(b - a) for a, b in zip(ys, ys[1:])]; m = sorted(d)
    if len(d) < 4 or m[-1] < 1.15 * m[-2]: return None
    a = d.index(m[-1]); f = lambda j: f"{c.X(c.xs[j])} and {c.X(c.xs[j + 1])}"; o = sorted([a] + R.sample([j for j in range(len(d)) if j != a], 3)); return fixed(f"In Experiment 1, {c.yn} {c.g(i)} changed the most between which two values of {c.xn}?", [f(j) for j in o], o.index(a), f"Calculate the differences of neighboring values: {', '.join(num(x, c.k) for x in d)}. The greatest one, {num(m[-1], c.k)}, lies between {f(a)}.", key=c.key("jump", i))
@q("count", 2, "4.1")
def _(c, R):
    al = sorted({v for r in c.t1 for v in r})
    if len(al) < 8: return None
    j = R.randrange(3, len(al) - 3); th = (al[j] + al[j + 1]) / 2; k = c.k; th = round(th, k) if k else round(th)
    if th in al: return None
    n = sum(v > th for r in c.t1 for v in r); w = uniq(str(n), [str(x) for x in R.sample([n - 2, n - 1, n + 1, n + 2], 4) if x > 0]); return w and mc(f"In how many trials of Experiment 1 was {c.yn} greater than {c.Y(th)}?", str(n), w, f"Go through all {len(c.xs) * len(c.gs)} values of Table 1. The values above {c.Y(th)} are {', '.join(num(v, k) for r in c.t1 for v in r if v > th)}: {n} in all.", key=c.key("count", j))
@q("order", 2, "4.1")
def _(c, R):
    a = R.randrange(len(c.xs)); r = c.t1[a]
    if len(set(r)) < 3: return None
    import itertools; o = sorted(range(3), key=lambda i: r[i]); f = lambda p: ", ".join(up(c.gs[i]) if len(c.gs[i]) > 1 else f"Lamp {c.gs[i]}" for i in p); w = [f(p) for p in itertools.permutations(range(3)) if list(p) != o]; rv = f(o[::-1]); R.shuffle(w); w = [rv] + [x for x in w if x != rv][:2]
    return mc(f"Table 1 has three columns. Which order lists them from the smallest to the greatest value of {c.yn} when {c.xn} was {c.B(c.xs[a])}?", f(o), w, f"In the row for {c.X(c.xs[a])} the values are {', '.join(num(r[i], c.k) for i in o)} from the smallest to the greatest.", key=c.key("order", a))
@q("gap", 3, "4.1")
def _(c, R):
    i, j = R.sample(range(len(c.gs)), 2); d = [round(abs(r[i] - r[j]), 3) for r in c.t1]; m = sorted(d); hi = R.random() < .7
    if (m[-1] < 1.12 * m[-2]) if hi else (m[0] > .85 * m[1]): return None
    a = d.index(m[-1] if hi else m[0]); w = R.sample([c.X(x) for x in c.xs if x != c.xs[a]], 3); return mc(f"Compare the results {c.g(i)} and {c.g(j)} in Experiment 1. At which value of {c.xn} was the difference between them the {'greatest' if hi else 'smallest'}?", c.X(c.xs[a]), w, f"The differences are {', '.join(num(x, c.k) for x in d)}. The {'greatest' if hi else 'smallest'} one stands in the row for {c.X(c.xs[a])}.", key=c.key("gap", *sorted((i, j)), hi))
@q("find", 3, "4.1")
def _(c, R):
    i = R.randrange(len(c.gs)); ys = c.col(i); t = trend(ys)
    if t not in (0, 1) or len(ys) < 4: return None
    a = R.randrange(len(ys) - 1); u, v = ys[a], ys[a + 1]; y = c.r(u + (v - u) * R.uniform(.35, .65))
    if y in (u, v) or abs(u - v) < .06 * max(ys): return None
    o = [f"Less than {c.X(c.xs[0])}"] + [f"Between {c.X(p)} and {c.X(q_)}" for p, q_ in zip(c.xs, c.xs[1:])] + [f"More than {c.X(c.xs[-1])}"]; b = a + 1; s = max(0, min(b - R.randint(0, 3), len(o) - 4))
    if "number" in c.xn: return None
    return fixed(f"In one more trial {c.g(i)}, {c.yn} was {c.Y(y)}, but {c.xn} was not written down. Assume that everything else was as in Experiment 1. The missing value was most likely:", o[s:s + 4], b - s, f"{c.Y(y)} lies between {c.Y(u)} and {c.Y(v)} in the column “{c.gs[i]}”. These values belong to {c.X(c.xs[a])} and {c.X(c.xs[a + 1])}.", key=c.key("find", a, i))
@q("times", 3, "4.1")
def _(c, R):
    al = [(a, b, i) for i in range(len(c.gs)) for a in range(len(c.xs)) for b in range(len(c.xs)) if c.t1[a][i] > 0 and a != b]; R.shuffle(al)
    for a, b, i in al:
        k = c.t1[b][i] / c.t1[a][i]
        for n in (2, 3, 4, 5):
            if abs(k - n) < .035 * n and c.t1[a][i] >= 3 * 10 ** -c.k: return fixed(f"According to Table 1, {c.yn} {c.g(i)} {c.at(c.xn)} {c.X(c.xs[b])} was about how many times as great as {c.at(c.xn)} {c.X(c.xs[a])}?", [str(x) for x in ([2, 3, 4, 5] if n < 5 else [3, 4, 5, 6])], ([2, 3, 4, 5] if n < 5 else [3, 4, 5, 6]).index(n), f"Divide the two values: {num(c.t1[b][i], c.k)} ÷ {num(c.t1[a][i], c.k)} ≈ {k:.1f}, which is about {n}.", key=c.key("times", a, b, i))
@q("both", 3, "4.1")
def _(c, R):
    i = R.choice([x for x in range(len(c.gs)) if x != c.s["g2"]]); j = R.choice([x for x in range(len(c.zs)) if x != c.same[1]]); f = c.H(c.zs[j]) / c.H(c.s["z0"]); b = c.t1[c.same[0]][i]; v = c.r(b * f)
    if abs(f - 1) < .15 or v <= 0 or c.id in ("yeast", "bact"): return None
    c0 = c.t2[c.same[1]]; w = [c.r(b), c.r(b / f), c.t2[j], c.r(b * (2.2 if f > 1 else .25) * f), c.r(b * f * 1.7)]; w = [x for x in w if x > 0 and abs(x - v) > .18 * v]; w2 = []
    for x in w:
        if all(abs(x - y) > .12 * max(x, y) for y in w2): w2.append(x)
    if len(w2) < 3: return None
    return mc(f"Suppose that {c.zn} changes the result by the same factor in every column of Table 1. If Experiment 2 had been done {c.g(i)}, {c.yn} {c.at(c.zn)} {c.Z(c.zs[j])} would have been closest to:", c.Y(v), [c.Y(x) for x in w2[:3]], f"In Table 2 the value changes from {c.Y(c0)} {c.at(c.zn)} {c.Z(c.s['z0'])} to {c.Y(c.t2[j])} {c.at(c.zn)} {c.Z(c.zs[j])}, that is, by the factor {c.t2[j] / c0:.2f}. {up(c.g(i))}, the value {c.at(c.zn)} {c.Z(c.s['z0'])} was {c.Y(b)} (Table 1, {c.X(c.s['x0'])}). Multiplied by this factor it gives about {c.Y(v)}.", key=c.key("both", i, j))

@q("iv", 1, "4.2")
def _(c, R):
    e2 = R.random() < .5
    if c.s.get("time"): e2 = True
    r = c.zn if e2 else c.xn; w = [c.xn if e2 else c.zn, c.yn] + R.sample(c.s["const"], 1); return mc(f"Which variable did the researchers change on purpose from trial to trial in Experiment {2 if e2 else 1}?", up(r), [up(x) for x in w], f"The first column of Table {2 if e2 else 1} shows the variable that was set by the researchers: {r}. {up(c.yn)} was the result that they measured.", key=c.key("iv", e2))
@q("dv", 1, "4.2")
def _(c, R): return mc("Which quantity was the result that the researchers measured in both experiments?", up(c.yn), [up(c.xn), up(c.zn), up(R.choice(c.s["const"]))], f"Both tables show values of {c.yn}. The other quantities were chosen by the researchers or kept the same.", key=c.key("dv"))
@q("const", 2, "4.2")
def _(c, R): return mc("Which of the following had the same value in all trials of Experiment 2?", up(c.xn), [up(c.zn), up(c.yn), "None of the variables of Experiment 1"], f"In Experiment 2 {c.xn} was always {c.B(c.s['x0'])}. {up(c.zn)} was changed, and {c.yn} was measured.", key=c.key("const"))
@q("diff", 2, "4.2")
def _(c, R):
    x, z = (re.sub(r"\bof the\b", "of the", v) for v in (c.xn, c.zn)); o = [f"In Experiment 1 {x} was changed and {z} stayed the same. In Experiment 2 it was the other way around.", f"In Experiment 1 {z} was changed and {x} stayed the same. In Experiment 2 it was the other way around.", f"In both experiments {x} and {z} were changed together.", f"In Experiment 1 {c.yn} was changed on purpose, and in Experiment 2 it was measured."]
    return mc("How did Experiment 1 differ from Experiment 2?", o[0], o[1:], f"The first column of Table 1 shows different values of {x}. The first column of Table 2 shows different values of {z}.", key=c.key("diff"))
@q("same", 3, "4.2")
def _(c, R):
    a, b = c.same; w = R.sample([c.Z(z) for z in c.zs if z != c.zs[b]], 3); return mc(f"One trial of Experiment 2 was done under the same conditions as the trial of Experiment 1 {c.g(c.s['g2'])} and with {c.xn} at {c.B(c.s['x0'])}. What was {c.zn} in this trial?", c.Z(c.s["z0"]), w, f"According to the description of Experiment 1, {c.zn} was {c.B(c.s['z0'], 1)} there. In both tables this trial gives the same result, {c.Y(c.t2[b])}.", key=c.key("same"))
@q("plan", 2, "4.2")
def _(c, R):
    i, j = R.sample(range(len(c.gs)), 2); a, b = R.sample(range(len(c.xs)), 2); f = lambda a, i: f"{c.g(i)} ({c.X(c.xs[a])})"; sm = R.random() < .5; r = f"{f(a, i)} and {f(a, j)}" if sm else f"{f(a, i)} and {f(b, i)}"; w = [f"{f(a, i)} and {f(b, j)}", f"{f(a, i)} and {f(b, i)}" if sm else f"{f(a, i)} and {f(a, j)}", f"{f(b, j)} and {f(a, 3 - i - j)}"]
    return mc(f"A reader wants to see the effect of the {c.gk} alone on {c.yn}. Which two trials of Experiment 1 should be compared?" if sm else f"A reader wants to see the effect of {c.xn} alone on {c.yn}. Which two trials of Experiment 1 should be compared?", up(r), [up(x) for x in w], f"Only the variable of interest may differ between the two trials. Here this is {'the ' + c.gk if sm else c.xn}, and everything else must be equal.", key=c.key("plan", sm, *sorted((i, j)), *sorted((a, b))))
@q("extra", 2, "4.2")
def _(c, R):
    n = c.s["new"]
    if c.s.get("new2"): n = c.s["new2"]
    if n == "the amount of gas" or "width of the tube" in n: n = {"gas": "a mixture of two gases", "soil": "salt in the water"}[c.id]; r = {"gas": "Use a pure gas in one trial and the mixture in another, with everything else the same", "soil": "Use pure water in one trial and salt water in another, with everything else the same"}[c.id]
    elif n in ("stirring", "moving air"): r = f"Do one trial with {n} and one without it, with everything else the same"
    else: r = f"Change {n} from trial to trial and keep everything else the same"
    return mc(f"Neither experiment tested {n}. Which plan would show best how {n} affects {c.yn}?" if n not in ("the movement of the water",) else f"Neither experiment tested {n}. Which plan would show best how it affects {c.yn}?", r, [f"Change {n} and {c.xn} together in every trial", f"Repeat Experiment 2 with more values of {c.zn}", f"Repeat Experiment 1 without changing anything"], "A fair test changes one variable, here the new one, and keeps all the others constant.", key=c.key("extra"))
@q("why1", 1, "4.2")
def _(c, R): x = c.s["why"][0]; return mc(x[0], x[1], list(x[2:5]), x[5], key=c.key("why", 0))
@q("why2", 2, "4.2")
def _(c, R): x = c.s["why"][1]; return mc(x[0], x[1], list(x[2:5]), x[5], key=c.key("why", 1))

def claims(c, R):
    """Statements about the tables: (text, true?, reason)."""
    out = []; n = len(c.gs)
    for i in range(n):
        t = trend(c.col(i)); ys = c.col(i)
        if t is not None:
            say = R.choice([0, 1, 4]) if t in (0, 1, 4) else R.choice([0, 1]); out.append((f"{up(c.yn)} {c.g(i)} {['always grows when', 'always falls when', '', '', 'does not change when'][say]} {c.xn} increases.", say == t, f"in the column “{c.gs[i]}” the values are {', '.join(num(y, c.k) for y in ys)}"))
    for i in range(n):
        for j in range(n):
            if i != j: a, b = c.col(i), c.col(j); out.append((f"In every row of Table 1 the value {c.g(i)} is greater than the value {c.g(j)}.", all(x > y for x, y in zip(a, b)), f"the pairs of values are {', '.join(num(x, c.k) + ' and ' + num(y, c.k) for x, y in zip(a, b))}"))
    t = trend(c.t2)
    if t is not None:
        for say in (0, 1, 4): out.append((f"In Experiment 2, {c.yn} {['always grows when', 'always falls when', '', '', 'does not change when'][say]} {c.zn} increases.", say == t, f"in Table 2 the values are {', '.join(num(y, c.k) for y in c.t2)}"))
    return out
@q("claim", 2, "4.3")
def _(c, R):
    al = claims(c, R); want = R.random() < .5; al = [x for x in al if x[1] == want]
    if not al: return None
    s, ok, why = R.choice(al); i = R.randrange(3); o = ["Yes, because the values in the table agree with it", "Yes, because all other variables were changed at the same time", "No, because the values in the table contradict it", "No, because this variable was not measured"]
    return fixed(f"A student makes this statement: “{s}” Do the results support it?", o, 0 if ok else 2, f"Check it in the table: {why}. The statement is {'true' if ok else 'false'} for these data.", key=c.key("claim", s))
@q("two", 3, "4.3")
def _(c, R):
    al = claims(c, R); T_ = [x for x in al if x[1]]; N = [x for x in al if not x[1]]; a, b = R.random() < .5, R.random() < .5
    if not T_ or not N: return None
    x = R.choice(T_ if a else N); y = R.choice([z for z in (T_ if b else N) if z[0] != x[0]] or [None])
    if y is None: return None
    o = ["Student 1 only", "Student 2 only", "Both students", "Neither student"]; return fixed(f"Two students describe the results.\n\n**Student 1:** {x[0]}\n\n**Student 2:** {y[0]}\n\nWhich student is right?", o, 2 if a and b else 0 if a else 1 if b else 3, f"Student 1: {x[2]}, so the statement is {'true' if a else 'false'}. Student 2: {y[2]}, so the statement is {'true' if b else 'false'}.", key=c.key("two", x[0], y[0]))
@q("mod1", 2, "4.3")
def _(c, R): x = c.s["model"][0]; return mc(x[0], x[1], list(x[2:5]), x[5], key=c.key("mod", 0))
@q("mod2", 2, "4.3")
def _(c, R): x = c.s["model"][1]; return mc(x[0], x[1], list(x[2:5]), x[5], key=c.key("mod", 1))

# ---------------- practice templates ----------------
def practice(name):
    f, lv, t = Q[name]
    def g(R):
        c = scene(R); r = f(c, R)
        return None if r is None else {**r, "p": c.p}
    tpl("as_" + name, lv)(g)
for _n in Q: practice(_n)
PLAN = {t: ["as_" + n for n, v in Q.items() if v[2] == t] for t in ("4.1", "4.2", "4.3")}

# ---------------- debates ----------------
DEB = {}
for _e in re.split(r"^@ ", (DIR / "act-debate.txt").read_text(), flags=re.M)[1:]:
    _h, *_l = _e.strip().split("\n"); _i, _t, _v = _h.split(" | "); DEB[_i] = {"title": _t, "lv": int(_v), "text": "\n".join(x for x in _l if not x.startswith("? ")).strip(), "q": [x[2:].split(" | ") for x in _l if x.startswith("? ")]}
def debate(i): d = DEB[i]; return [(int(v), {**mc(s if s[-1] in "?," else s + ":", r, list(w), why), "p": {"title": d["title"], "text": d["text"]}}) for v, s, r, *w, why in d["q"]]
for _lv in (1, 2, 3):
    @tpl(f"as_deb{_lv}", _lv)
    def _(R, lv=_lv): d = R.choice([i for i in DEB if i[0] == "p"]); return {**R.choice([r for v, r in debate(d) if v == lv]), "once": True}
    PLAN["4.3"].append(f"as_deb{_lv}")

# ---------------- mock tests ----------------
SETS = {1: ["read", "trend", "jump", "find", "iv", "plan", "claim"], 2: ["best", "trend2", "count", "both", "why1", "extra", "mod1"], 3: ["read", "mid", "gap", "why2", "same", "two", "mod2"], 4: ["trend", "next", "times", "order", "const", "why1", "claim"], 5: ["best", "mid", "find", "dv", "why2", "mod1"]}
SPARE = {"4.1": ["order", "count", "gap", "trend2", "read", "best", "find", "mid", "times", "both", "jump", "next"], "4.2": ["diff", "plan", "extra", "same", "const", "why1", "why2"], "4.3": ["claim", "two", "mod2", "mod1"]}
HARD = ["both", "gap", "find", "times", "two", "same"]
EASY = ["read", "best", "trend", "trend2", "iv", "dv", "why1"]
def mock_science(R0, lv, pick, slots, n):
    """Five experiments and one debate: 40 questions. lv 1 easy, 2 medium, 3 hard."""
    order = sorted(S, key=lambda s: seed("act-sci", s["id"])); five = [order[((n - 1) * 5 + j) % len(order)] for j in range(5)]; out = []
    five.sort(key=lambda s: s["lv"])
    for j, s in enumerate(five):
        R = random.Random(seed("act-sci", s["id"], n)); c = Sc(s, R); names = list(SETS[j + 1]); done = []
        if j == 4: names = names[:5]
        if lv == 1: names = [x if x not in HARD or k % 2 else R.choice([e for e in EASY if Q[e][2] == Q[x][2] and e not in names] or [x]) for k, x in enumerate(names)]
        if lv == 3: names = [x if x not in EASY or k % 2 else R.choice([e for e in HARD if Q[e][2] == Q[x][2] and e not in names] or [x]) for k, x in enumerate(names)]
        seen = set()
        for x in names:
            r = None
            for y in [x] + [z for z in SPARE[Q[x][2]] if z != x and z not in names]:
                if y in seen: continue
                for _ in range(40):
                    r = Q[y][0](c, R)
                    if r is not None: break
                if r is not None: break
            assert r is not None, (s["id"], x); seen.add(y); done.append({"f": f"m_{s['id']}_{y}", "i": f"m{n}", "t": Q[y][2], "d": Q[y][1], "q": {0: build({**r, "p": c.p}, 0, R)}}); assert done[-1]["q"][0], (s["id"], y)
        done.sort(key=lambda q: q["d"]); out.append(done)
    db = [{"f": f"m_d{n}_{k}", "i": f"m{n}", "t": "4.3", "d": v, "q": {0: build(r, 0, R0)}} for k, (v, r) in enumerate(debate(DECK[n - 1]))]; out.insert(3, db)
    return [q for part in out for q in part]
DECK = ["d4", "d2", "d3", "d5", "d1", "d7", "d8", "d6", "d9", "d10"]
