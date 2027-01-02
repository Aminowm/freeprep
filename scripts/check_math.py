"""Recalculates every numeric equality in the explanations: python3 scripts/check_math.py [course…]

Each chain a = b = c, in formulas and in plain text, is split into sides. Sides that hold only numbers are calculated and compared
with their neighbours. Prints the equalities that do not hold and exits with 1 if "=" is wrong.
"""
import collections, glob, json, os, re, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "data")

def number(t, comma):
    """(value, has a percent sign) of a text that holds only numbers and operations, or None."""
    t = t.strip().strip(".,;").strip()
    if comma: t = re.sub(r"(\d)\{?,\}?(\d)", r"\1.\2", t)
    for a, b in (("\\$", ""), ("−", "-"), ("×", "*"), ("·", "*"), ("\\cdot", "*"), ("\\times", "*"), ("\\left", ""), ("\\right", ""), ("\\,", " "), ("\\%", "%"), ("{,}", "")): t = t.replace(a, b)
    for _ in range(4):
        t = re.sub(r"\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"((\1)/(\2))", t)
        t = re.sub(r"\\sqrt\s*\{([^{}]*)\}", r"((\1)**0.5)", t)
        t = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", t)
    t = re.sub(r"\^(-?\d)", r"**\1", t).replace(":", "/")
    pc = "%" in t; t = re.sub(r"(?<=[\d)])\s*(?=\()", "*", t.replace("%", "")); t = re.sub(r"(?<=\d)\s+(?=\d{3}(?!\d))", "", t)
    if not re.search(r"\d", t) or not re.fullmatch(r"[-+*/(). \d]+", t) or re.search(r"\d\s+\d|\)\s*\d", t): return None
    try: return float(eval(t, {"__builtins__": {}})), pc
    except Exception: return None

def chains(text, comma):
    """Pairs of neighbouring sides with the sign between them."""
    text = re.sub(r"```[\s\S]*?```|`[^`\n]+`", " # ", text)      # programs are checked in Java
    for f in re.findall(r"(?<!\\)\$\$?(.+?)(?<!\\)\$", text.replace("$$", "$"), re.S):
        for part in re.split(r",\s|;|\\q?quad|\\Rightarrow|\\to|\\\\", f):
            s = re.split(r"(=|\\approx|≈)", part)
            for i in range(0, len(s) - 2, 2): yield s[i], s[i + 1], s[i + 2]
    plain = re.sub(r"(?<!\\)\$\$?.+?(?<!\\)\$\$?", " # ", text, flags=re.S)
    if comma: plain = re.sub(r"(?<=\d),(?=\d)", ".", plain)
    for m in re.finditer(r"((?:[\d.()+×·:/ %−-]|\\\$)+?) ?([=≈]) ?((?:[\d.()+×·:/ %−-]|\\\$)+)", plain):
        a = re.sub(r"^.*?[\d)%.]: |^ *[.:] ", "", m[1]).strip(" .:")
        if re.search(r"[×·:/+−]", a[1:]): yield a, m[2], m[3].strip(" .:,")

seen, wrong, rough = 0, collections.Counter(), collections.Counter(); show = {}
for path in sorted(glob.glob(f"{ROOT}/q/*/*.json") + glob.glob(f"{ROOT}/mock/*/*.json")):
    course = path.split(os.sep)[-2]
    if sys.argv[1:] and course not in sys.argv[1:]: continue
    comma = course.startswith("ent-"); data = json.load(open(path))
    for q in data if isinstance(data, list) else data.get("items") or [i for p in data.get("parts", []) for i in p["items"]]:
        e = q.get("e")
        if not isinstance(e, str): continue
        for a, sign, b in chains(e, comma):
            x, y = number(a, comma), number(b, comma)
            if not x or not y or re.fullmatch(r" ?\d\d:\d\d.*", a + " "): continue
            seen += 1; exact = sign == "="; ks = (1, 100, .01) if x[1] != y[1] else (1,)
            if any(abs(x[0] * k - y[0]) <= (1e-6 * max(1, abs(y[0])) if exact else max(.1 * abs(y[0]), .06)) for k in ks): continue
            k = (course, q.get("f", q.get("t"))); (wrong if exact else rough)[k] += 1; show.setdefault(k, f"{a}{sign}{b}")
for name, box in (("wrong", wrong), ("far from the rounded value", rough)):
    for k, n in box.most_common(): print(f"{name}: {n} × {k[0]} {k[1]}: {show[k]}")
print(f"{seen} equalities, {sum(wrong.values())} wrong"); sys.exit(bool(wrong))
