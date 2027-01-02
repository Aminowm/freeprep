"""Engine for generated questions.

A template gets a seeded random source and returns one question with the answer
computed from the same numbers as the text. Text is written once in English,
Russian and Kazakh (class L); a course picks its language. Before a question is
kept, the engine checks that the choices differ in value, not only in writing.
"""
from __future__ import annotations
import hashlib, random, re
from .latexval import same
from .agree import agree
from fractions import Fraction as F

LANGS = ("en", "ru", "kk")

class L:
    """One text in English, Russian and Kazakh. Plain strings are the same in all three."""
    __slots__ = ("v",)
    def __init__(s, en, ru=None, kk=None): s.v = (str(en), str(en if ru is None else ru), str(en if kk is None else kk))
    def __add__(s, o): return L(*[a + b for a, b in zip(s.v, lift(o).v)])
    def __radd__(s, o): return lift(o) + s
    def __eq__(s, o): return isinstance(o, L) and s.v == o.v
    def __hash__(s): return hash(s.v)
    def __repr__(s): return repr(s.v)
def lift(x): return x if isinstance(x, L) else L(show(x))

# ---- writing numbers and formulas -------------------------------------------
# "§" separates coordinates: a comma in English, a semicolon in Russian and Kazakh.
def fr(v):
    """Number as LaTeX without dollar signs."""
    if isinstance(v, str): return v
    if isinstance(v, float):
        s = f"{v:.6f}".rstrip("0").rstrip("."); return "0" if s in ("-0", "") else s
    if isinstance(v, (int, F)):
        v = F(v)
        if v.denominator == 1: return str(v.numerator)
        return ("-" if v < 0 else "") + rf"\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"
    from sympy import latex
    return latex(v, ln_notation=True).replace(r"\log", r"\ln")
def d(v): return f"${fr(v)}$"
def show(v): return v if isinstance(v, str) else d(v)
def dec(v, n=6):
    """Fraction as a decimal, exact when it ends."""
    s = f"{float(v):.{n}f}".rstrip("0").rstrip("."); return "0" if s == "-0" else s
def sg(v): return f"+ {fr(v)}" if v >= 0 else f"- {fr(-v)}"
def pr(v): return f"({fr(v)})" if v < 0 else fr(v)
def co(v, var="x"): return ("" if v == 1 else "-" if v == -1 else fr(v)) + var
def poly(cs, var="x"):
    """poly([1, -5, 6]) is x^2 - 5x + 6."""
    n = len(cs) - 1; out = ""
    for i, c in enumerate(cs):
        p = n - i
        if c == 0: continue
        body = co(abs(c), var if p == 1 else f"{var}^{{{p}}}" if p > 9 else f"{var}^{p}") if p else fr(abs(c))
        out += (("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")) + body
    return out or "0"
def pt(*xs): return "(" + "§".join(fr(x) for x in xs) + ")"
def sq(n):
    """Square root of a whole number in simplest form."""
    k = max(i for i in range(1, int(n ** 0.5) + 2) if n % (i * i) == 0); m = n // (k * k)
    return str(k) if m == 1 else ("" if k == 1 else str(k)) + rf"\sqrt{{{m}}}"
def val(s):
    """Value of a choice when it is a plain number, so that 1/2 and 2/4 count as the same."""
    if isinstance(s, (int, float, F)): return F(s).limit_denominator(10 ** 7)
    return None

def plot(x, y, lines=(), open=(), dots=(), segs=(), xl="", yl=""):
    """A graph for the site to draw: ranges, polylines, hollow and solid points, short segments, axis names."""
    r = lambda p: [round(float(v), 3) for v in p]
    g = {"x": list(x), "y": list(y)}
    if lines: g["l"] = [[r(p) for p in l] for l in lines]
    if open: g["o"] = [r(p) for p in open]
    if dots: g["d"] = [r(p) for p in dots]
    if segs: g["s"] = [r(p) for p in segs]
    if xl: g["xl"] = xl
    if yl: g["yl"] = yl
    return g
def curve(f, a, b, n=40): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]

# ---- templates -------------------------------------------------------------
T: dict = {}
def tpl(name, level):
    def w(f):
        assert name not in T, name
        T[name] = (f, level); return f
    return w

def mc(stem, right, wrong, why, unit="", **kw): return dict(k="mc", s=stem, r=right, w=wrong, e=why, u=unit, **kw)
def multi(stem, right, wrong, why, **kw): return dict(k="multi", s=stem, r=right, w=wrong, e=why, u="", **kw)
def match(stem, pairs, extra, why, **kw): return dict(k="match", s=stem, pairs=pairs, x=extra, e=why, u="", **kw)
def gap(stem, answers, why, **kw): return dict(k="text", s=stem, a=answers, e=why, **kw)
def fixed(stem, choices, i, why, **kw): return dict(k="mc", s=stem, c=choices, a=i, e=why, **kw)
def openq(stem, model, points, **kw): return dict(k="open", s=stem, e=model, a=points, **kw)

# A number such as 2 \\times 10^{5} that a template left outside of $...$.
BARE = re.compile(r"\\\$|\$\$.+?\$\$|\$[^$]*\$|((?:-?\d+(?:\.\d+)? \\(?:times|cdot) )?10\^\{-?\d+\})", re.S)
def fix(s, lang):
    """Local habits: 3,5 and (2; 3) in Russian and Kazakh. Programs between backquotes stay as they are."""
    if "`" in s: return "".join(x if x[:1] == "`" else fix(x, lang) for x in re.split(r"(```[\s\S]*?```|`[^`\n]+`)", s))
    s = agree(re.sub(r"(?<!\{\})\^\{1\}", "", s), lang)
    if "^{" in s: s = BARE.sub(lambda m: f"${m[1]}$" if m[1] else m[0], s)
    if lang == 0: return re.sub(r"\b([Aa]) (?=(?:8|11|18|8\d|8\d\d)(?:\D|$))", r"\1n ", s.replace("§", ", "))
    s = s.replace(r"\arctan", r"\arctg").replace(r"\tan", r"\tg").replace(r"\cot", r"\ctg")
    parts = s.replace("§", "; ").split("$")
    for i, p in enumerate(parts): parts[i] = re.sub(r"(?<=\d)\.(?=\d)", "{,}" if i % 2 else ",", p)
    return "$".join(parts)

def numeric(s):
    s = s.replace("$", "").replace("{,}", ".").replace("−", "-").strip("` ")
    m = re.fullmatch(r"(-?)\\d?frac\{(\d+)\}\{(\d+)\}", s)
    if m: return (-1 if m[1] else 1) * int(m[2]) / int(m[3])
    m = re.match(r"^\\?\$?(-?\d+(?:[.,]\d+)?)(?:\D*)$", s.replace(r"\,", " "))
    return float(m[1].replace(",", ".")) if m and not re.search(r"\\|\^|[a-z]\d", s) else None

def near(v, R):
    """Extra wrong choices for a number when the typical mistakes give too few."""
    v = F(v); step = F(1, v.denominator) if v.denominator > 1 else F(max(1, int(abs(v)) // 8))
    return [v + step * k for k in R.sample([-3, -2, -1, 1, 2, 3, 4], 7)]

def build(raw, lang, R, n=4):
    """Turns a template's answer into question fields, or None if the numbers do not work."""
    if raw is None: return None
    w = lambda x: fix(lift(x).v[lang] if not isinstance(x, str) else x, lang)
    k = raw["k"]; q = {"k": k, "s": w(raw["s"]), "e": w(raw["e"])}
    if raw.get("p"): q["p"] = {"title": w(raw["p"]["title"]), "text": w(raw["p"]["text"]), **({"audio": raw["p"]["audio"]} if raw["p"].get("audio") else {})}
    if raw.get("er"): q["er"] = raw["er"]
    if raw.get("once"): q["_o"] = 1
    if raw.get("key"): q["_k"] = raw["key"]
    if raw.get("g"): q["g"] = {a: w(b) if a in ("xl", "yl") else b for a, b in raw["g"].items()}
    if k == "open": return {**q, "a": [w(x) for x in raw["a"]]}
    if k == "text": return {**q, "a": raw["a"]}
    if raw.get("c"): return {**q, "c": [w(x) for x in raw["c"]], "a": raw["a"]}   # choices in a fixed order
    if k == "match":
        rights = [r for _, r in raw["pairs"]]; opts = [w(x) for x in rights + raw["x"]]
        if len(set(opts)) != len(opts): return None
        order = list(range(len(opts))); R.shuffle(order)
        return {**q, "l": [w(l) for l, _ in raw["pairs"]], "c": [opts[i] for i in order], "a": [order.index(i) for i in range(len(rights))]}
    if k == "multi":
        rights, wrong = [w(x) for x in raw["r"]], [w(x) for x in raw["w"]]
        opts = rights + wrong
        if any(same(a, b) for i, a in enumerate(opts) for b in opts[:i]): return None
        order = list(range(len(opts))); R.shuffle(order)
        return {**q, "c": [opts[i] for i in order], "a": sorted(order.index(i) for i in range(len(rights)))}
    u = raw["u"]; right = raw["r"]; rv = val(right)
    text = lambda x: w(lift(x) + u if u else x)
    opts, vals = [text(right)], [rv]
    extra = list(raw["w"]) + (near(right, R) if rv is not None else [])
    for x in extra:
        if len(opts) == n: break
        if x is None: continue
        v, s = val(x), text(x)
        if s in opts or (v is not None and v in vals): continue
        # A negative distance, age or price gives itself away.
        if v is not None and rv is not None and v <= 0 < rv and len(raw["w"]) and (u or raw.get("pos")): continue
        if any(same(s, o) for o in opts): continue
        opts.append(s); vals.append(v)
    if len(opts) < min(n, 4): return None   # with five choices asked for, four are enough
    order = list(range(len(opts))); nums = [float(v) if v is not None else numeric(s) for s, v in zip(opts, vals)]
    if all(v is not None for v in nums): order.sort(key=lambda i: nums[i])
    elif not raw.get("keep"): R.shuffle(order)
    out = {**q, "c": [opts[i] for i in order], "a": order.index(0)}
    if rv is not None and not u: out["_v"] = rv
    return out

def seed(*xs): return int(hashlib.md5("|".join(map(str, xs)).encode()).hexdigest()[:12], 16)

def run(name, course, salt, i):
    """Variant i of a template. The same arguments always give the same question, in every language."""
    return T[name][0](random.Random(seed(course, name, salt, i)))

def variant(name, course, salt, i, langs, n=4):
    """The question in each language, with the same numbers and the same order of choices."""
    out = {}
    for lg in langs:
        q = build(run(name, course, salt, i), lg, random.Random(seed(course, name, salt, i, "o")), n)
        if q is None: return None
        out[lg] = q
    return out

def key(q):
    """What makes a question the same as another one. Stems without numbers are told apart by their choices."""
    if q.get("_k"): return q["_k"]
    if q.get("_o"): return q["s"]
    if q["k"] in ("multi", "match"): return q["s"] + repr(q.get("l")) + repr(sorted(q["c"]))
    if "g" in q: return q["s"] + repr(q["g"])
    return q["s"] if re.search(r"\d", q["s"]) else q["s"] + "|" + "|".join(sorted(map(str, q.get("c", []))))

def held(name, k):
    """Every second card of a deck is kept for the mocks: there are few of them, and practice would take them all. Other cards say it themselves with "~" at the end."""
    if k.endswith("~"): return True
    m = re.search(r"(\d+)$", k); return name.endswith("_deck") and bool(m) and int(m[1]) % 2 == 1
def fill(course, topic, names, count, langs, salt="p", taken=None, n=4, hold=False):
    """`count` different questions for a topic, taking templates in turn."""
    taken = set() if taken is None else taken
    out, tries, dead = [], {x: 0 for x in names}, set()
    while len(out) < count and len(dead) < len(set(names)):
        for name in names:
            if name in dead or len(out) >= count: continue
            fails = 0
            while fails < 60:
                i = tries[name]; tries[name] += 1
                v = variant(name, course, salt, i, langs, n)
                if v is None or key(v[langs[0]]) in taken or hold and held(name, key(v[langs[0]])) or course.startswith("ap-") and len(v[langs[0]].get("c", "-----")) < n: fails += 1; continue
                taken.add(key(v[langs[0]])); out.append({"f": name, "i": i, "t": topic, "d": T[name][1], "q": v}); break
            else: dead.add(name)
    return out
