"""Chemistry, part 6: AP Chemistry, units 1-3 (atoms, bonds, forces, gases, solutions, light). English only."""
from .core import *
from .phys import n_, m_, ok, an, U
from .chem import *
from .phys_em2 import comp
from . import chem as _c
import math, re
AP_ = " Use the nearest value."
MMOL, MO, ATM, TORR, GR, LIT, MLI, KJ, KJM, JO, JK, PM_, NM_, CEL, KEL, GMOL, GLI, PCT = [U(x) for x in ("mmol", "M", "atm", "torr", "g", "L", "mL", "kJ", "kJ/mol", "J", "J/(mol·K)", "pm", "nm", "°C", "K", "g/mol", "g/L", "%")]
RG, R8 = " Take $R = 0.0821$ L·atm/(mol·K).", " Take $R = 8.314$ J/(mol·K)."
def sf(x, s=3): return F(f"{float(x):.{s}g}")
def ax(R, stem, v, wrong, why, unit="", s=3, **kw):
    """A calculated answer that is rounded to s digits, like on a calculator."""
    return an(R, stem, sf(v, s), [sf(w, s) for w in wrong if w is not None and w > 0], why, unit, **kw)
def sg(R, stem, v, wrong, why, unit=KJ, **kw):
    """An answer with a sign: the wrong ones include the opposite sign."""
    v, out = F(v), []
    if v == 0 or not ok(v, 5): return None
    for x in [F(x) for x in [-v] + list(wrong)] + [2 * v, v / 2, -2 * v, 3 * v / 2]:
        if x == 0 or not ok(x, 5) or any(abs(x - y) <= max(abs(y), abs(x)) / 40 for y in [v] + out): continue
        out.append(x)
        if len(out) == 3: break
    g = lambda z: f"${'+' if z > 0 else ''}{n_(z)}$"
    return mc(stem, g(v) + unit, [g(x) + unit for x in out], why, **kw) if len(out) == 3 else None
def cd(name, level, items):
    """A deck of facts in English. Formulas and equations stand in backquotes."""
    c = lambda s: re.sub(r"`([^`]+)`", lambda m: rs(m[1]), s)
    for q, r, w, e in items: assert len(set(w + [r])) == len(w) + 1 and len(w) >= 3, (name, q)
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(items)); q, r, w, e = items[i]; return mc(c(q), c(r), [c(x) for x in R.sample(w, 3)], c(e), key=f"{name}{i}")
ST = re.compile(r"\((g|l|s|aq)\)(?=\s|$)")
def rs(t):
    """A formula or an equation with states: N2(g) + 3H2(g) <-> 2NH3(g). The balance is checked."""
    if "->" not in t:
        m = ST.search(t); return ce(ST.sub("", t))[:-1].removesuffix("}") + (rf"({m[1]})" if m else "") + "}$" if t != "e^-" else r"$\mathrm{e^-}$"
    parts = re.split(r"(\s*<?->\s*)", t); el = lambda q: re.fullmatch(r"\d*e\^-", q.strip())
    bare = " -> ".join(" + ".join(ST.sub("", x.strip()) for x in re.split(r" \+ ", p) if not el(x)) for p in (parts[0], parts[2]))
    if "e^-" not in t: Rx(bare)
    else:
        cnt = lambda q: {e: n for e, n in _sum(q).items()}; a, b = bare.split(" -> "); assert cnt(a) == cnt(b), t
        ch = lambda p: sum(int(re.match(r"\d*", x.strip())[0] or 1) * (-1 if el(x) else charge(re.sub(r"^\d+", "", ST.sub("", x.strip())))) for x in re.split(r" \+ ", p)); assert ch(parts[0]) == ch(parts[2]), t
    def one(x):
        x = x.strip()
        if el(x): return x[:-3] + "e^-"
        m = ST.search(x); return tx(ST.sub("", x)) + (f"({m[1]})" if m else "")
    side = lambda p: " + ".join(one(x) for x in re.split(r" \+ ", p))
    return rf"$\mathrm{{{side(parts[0])} {chr(92)}{'rightleftarrows' if '<' in parts[1] else 'rightarrow'} {side(parts[2])}}}$"
def _sum(q):
    out = {}
    for x in re.split(r" \+ ", q):
        m = re.match(r"^(\d*)(.+)$", x.strip())
        for e, n in parse(m[2]).items(): out[e] = out.get(e, 0) + n * int(m[1] or 1)
    return out
def iw(R, stem, v, wrong, why, unit="", **kw):
    """A question with a whole answer: the wrong answers are whole too."""
    out = []
    for x in list(wrong) + [v + 1, v - 1, v + 2, v + 3, 2 * v]:
        if F(x).denominator == 1 and x > 0 and x != v and int(x) not in out: out.append(int(x))
    return mc(stem, str(v) + unit, [str(x) + unit for x in out[:3]], why, **kw)

# ================= 1.1 moles =================
@tpl("ac_comb", 3)
def _(R):
    x, y, z = R.choice([(1, 2, 0), (1, 3, 0), (3, 8, 0), (2, 5, 0), (3, 4, 0), (1, 1, 0), (2, 3, 0), (4, 5, 0), (1, 4, 1), (2, 6, 1), (1, 2, 1), (2, 4, 1), (3, 8, 1), (3, 6, 1), (4, 10, 1), (2, 6, 2), (1, 1, 1), (3, 4, 3)]); n = R.choice([F(1, 100), F(1, 50), F(1, 40), F(1, 20), F(1, 10)]); m = n * (12 * x + y + 16 * z); a, b = 44 * n * x, 9 * n * y
    f = lambda p: ce("".join(e + (str(k) if k > 1 else "") for e, k in zip("CHO", p) if k)); wr = [(x, 2 * y, z), (2 * x, y, z) if math.gcd(math.gcd(2 * x, y), z or y) == 1 else (x, y + 1, z), (x + 1, y, z), (x, y + 2, z), (y, x, z)]; wr = [w for w in dict.fromkeys(wr) if w != (x, y, z) and math.gcd(math.gcd(w[0], w[1]), w[2] or w[1]) == 1][:3]
    if not ok(a) or not ok(b) or len(wr) < 3: return None
    return mc(f"{n_(m)} g of a compound of carbon{' and hydrogen' if z == 0 else ', hydrogen and oxygen'} was burned completely. {n_(a)} g of {ce('CO2')} and {n_(b)} g of {ce('H2O')} formed. What is the empirical formula of the compound?" + ar("CHO").v[0], f((x, y, z)), [f(w) for w in wr], f"$n(C) = \\frac{{{n_(a)}}}{{44}} = {n_(n * x)}$ mol, $n(H) = 2 \\cdot \\frac{{{n_(b)}}}{{18}} = {n_(n * y)}$ mol." + (f" The mass of oxygen is ${n_(m)} - {n_(12 * n * x)} - {n_(n * y)} = {n_(16 * n * z)}$ g, which is {n_(n * z)} mol." if z else "") + f" The ratio is {x} : {y}{f' : {z}' if z else ''}.")
@tpl("ac_mixt", 2)
def _(R):
    a = R.choice(["Cl", "Br", "NO3", "SO4", "CO3"]); el = {"Cl": "Cl", "Br": "Br", "NO3": "N", "SO4": "S", "CO3": "C"}[a]; nm = {"Cl": "chlorine", "Br": "bromine", "N": "nitrogen", "S": "sulfur", "C": "carbon"}[el]; cs = [c for c in ("Li", "Na", "K", "Mg", "Ca", "Ba", "Zn", "Al") if not (a == "CO3" and c == "Al")]
    p = {c: F(AR[el] * parse(salt(c, a))[el]) / M(salt(c, a)) * 100 for c in cs}; c0 = R.choice(cs); up = R.random() < .5; d = R.choice([2, 3, 4]); got = float(p[c0]) + (d if up else -d); good = [c for c in cs if (p[c] > got if up else p[c] < got)]; bad = [c for c in cs if c != c0 and (p[c] < p[c0] - 1 if up else p[c] > p[c0] + 1)]
    if not good or len(bad) < 3: return None
    g, b = R.choice(good), R.sample(bad, 3)
    return mc(f"Pure {ce(salt(c0, a))} contains {float(p[c0]):.1f}% {nm} by mass. A sample of it contains {got:.1f}% {nm}. Which impurity can explain this?", ce(salt(g, a)), [ce(salt(x, a)) for x in b], f"The impurity must contain {'more' if up else 'less'} {nm} by mass than the pure compound: " + ", ".join(f"{ce(salt(x, a))} {float(p[x]):.1f}%" for x in [g] + b) + ".")
@tpl("ac_mfor", 1)
def _(R):
    e, ks = R.choice([("CH2", (2, 3, 4, 5, 6)), ("CH", (2, 6, 8)), ("CH2O", (2, 3, 6)), ("NO2", (2,)), ("C2H5", (2,)), ("HO", (2,)), ("P2O5", (2,)), ("CH3", (2,)), ("C2H4O", (2, 3)), ("C3H4O3", (2,)), ("NH2", (2,)), ("C5H4", (2,)), ("C4H5N2O", (2,))]); k = R.choice(ks); p = parse(e); f = lambda j: ce("".join(x + (str(n * j) if n * j > 1 else "") for x, n in p.items())); v = M(e) * k
    return mc(f"The empirical formula of a compound is {ce(e)}. Its molar mass is {n_(v)} g/mol. What is its molecular formula?" + ar(e).v[0], f(k), [f(j) for j in [k + 1, k + 2, k - 1, k + 3] if j > 0 and j != k][:3], f"{Mw(e)} g/mol. $\\frac{{{n_(v)}}}{{{n_(M(e))}}} = {k}$, so every number of atoms is multiplied by {k}.")
@tpl("ac_hydr", 2)
def _(R):
    s, x = R.choice([("CuSO4", 5), ("MgSO4", 7), ("BaCl2", 2), ("CaSO4", 2), ("CaCl2", 2), ("Na2CO3", 10), ("FeSO4", 7), ("CoCl2", 6), ("NiSO4", 6), ("ZnSO4", 7), ("MgCl2", 6), ("CaCl2", 6), ("Na2SO4", 10)]); n = R.choice([F(1, 100), F(1, 50), F(1, 40), F(1, 20), F(1, 10)]); m2, w = n * M(s), 18 * n * x
    return mc(f"A sample of the hydrate {ce(s)[:-2]}{{\\cdot}}xH_2O}}$ has a mass of {n_(m2 + w)} g. It is heated until the mass stops changing at {n_(m2)} g. What is $x$?" + ar(s, "H2O").v[0], str(x), [str(z) for z in [x + 1, x - 1, 2 * x if x < 6 else x // 2, x + 2] if z > 0][:3], f"Water: ${n_(w)}$ g, $\\frac{{{n_(w)}}}{{18}} = {n_(n * x)}$ mol. The salt: $\\frac{{{n_(m2)}}}{{{n_(M(s))}}} = {n_(n)}$ mol. The ratio is {x}.")
@tpl("ac_most", 1)
def _(R):
    m = R.choice([1, 2, 5, 10, 20, 50, 100]); w = R.choice([0, 1, 2]); pool = ["He", "Ne", "Ar", "Na", "Mg", "Al", "Fe", "Cu", "Ag", "Pb", "Zn", "Ca"] if w == 0 else ["H2O", "NH3", "CH4", "CO2", "SO2", "N2", "HCl", "C2H6", "NO2", "O2"]; fs = R.sample(pool, 4); q = {f: (sum(parse(f).values()) if w == 2 else 1) / M(f) for f in fs}; v = sorted(fs, key=lambda f: -q[f])
    if q[v[0]] < 1.1 * q[v[1]]: return None
    return mc(f"Each sample has a mass of {m} g. Which one contains the most {['atoms', 'molecules', 'atoms'][w]}?", ce(v[0]), [ce(f) for f in v[1:]], ("The number of moles is $\\frac{m}{M}$, so the smallest molar mass gives the most particles." if w < 2 else "Count the atoms: $\\frac{m}{M}$ times the number of atoms in one molecule.") + " " + ", ".join(f"{ce(f)}: {float(q[f] * m):.3g} mol" for f in v) + ".")
cd("ac_mdeck", 1, [
 ("Which two samples contain the same number of atoms?", "1 mol of Ne and 0.5 mol of `O2`", ["1 mol of Ne and 1 mol of `O2`", "1 g of Ne and 1 g of Ar", "1 mol of `H2O` and 1 mol of `O2`"], "Each molecule of `O2` has 2 atoms, so 0.5 mol of it has 1 mol of atoms."),
 ("What does the empirical formula of a compound show?", "The simplest whole-number ratio of its atoms", ["The number of atoms in one molecule", "The masses of its elements", "How the atoms are connected"], "`C2H4` and `C3H6` have the same empirical formula `CH2`."),
 ("Two compounds contain the same elements. One is `CO`, the other `CO2`. What is true for equal masses of carbon in them?", "The masses of oxygen are in the ratio 1 : 2", ["The masses of oxygen are equal", "The masses of oxygen are in the ratio 1 : 4", "The masses of oxygen are in the ratio 12 : 16"], "This is the law of multiple proportions: small whole numbers."),
 ("A student heats a hydrate for too short a time, so some water stays in it. How does this affect the calculated $x$ in the formula of the hydrate?", "$x$ is too small", ["$x$ is too large", "$x$ does not change", "$x$ becomes negative"], "The measured loss of water is too small, and the mass of the salt without water seems too large."),
 ("Which measurement is enough to find the number of moles in a sample of a pure known substance?", "Its mass", ["Its color", "Its temperature", "The shape of its crystals"], "$n = \\frac{m}{M}$, and $M$ follows from the formula."),
 ("The mass percent of an element in several samples of a pure compound is measured. What is expected?", "It is the same in all samples", ["It grows with the mass of the sample", "It depends on where the sample was found", "It is different in each sample"], "A pure compound always has the same composition."),
 ("Which pair has the same empirical formula?", "`C2H2` and `C6H6`", ["`C2H4` and `C2H6`", "`H2O` and `H2O2`", "`CO` and `CO2`"], "Both have the ratio 1 : 1."),
])

# ================= 1.2 mass spectra =================
ISO = {"B": [(10, 20), (11, 80)], "Mg": [(24, 79), (25, 10), (26, 11)], "Cl": [(35, 76), (37, 24)], "Cu": [(63, 69), (65, 31)], "Ga": [(69, 60), (71, 40)], "Br": [(79, 51), (81, 49)], "Li": [(6, 8), (7, 92)], "Si": [(28, 92), (29, 5), (30, 3)], "Ne": [(20, 91), (22, 9)], "Ag": [(107, 52), (109, 48)], "K": [(39, 93), (41, 7)], "Ni": [(58, 70), (60, 26), (62, 4)], "Fe": [(54, 6), (56, 92), (57, 2)], "Cr": [(50, 4), (52, 84), (53, 10), (54, 2)], "Zn": [(64, 50), (66, 28), (67, 4), (68, 18)], "Ti": [(46, 8), (47, 7), (48, 75), (49, 5), (50, 5)], "S": [(32, 95), (33, 1), (34, 4)], "Ca": [(40, 97), (42, 1), (44, 2)]}
bar = lambda ps: dict(x=[0, 1], y=[0, math.ceil(max(h for _, h in ps) / 10) * 10 + 10], b=[[str(a), h] for a, h in ps], xl="m/z", yl="%")
@tpl("ac_msavg", 2)
def _(R):
    if R.random() < .5: ps = ISO[R.choice(list(ISO))]
    else:
        a = R.randint(20, 90); k = R.choice([2, 3]); h = [R.choice(range(5, 95, 5)) for _ in range(k - 1)]; h.append(100 - sum(h)); ps = [(a + 2 * i if k == 2 else a + i, x) for i, x in enumerate(h)]
        if h[-1] < 5: return None
    v = sum(F(a * h, 100) for a, h in ps); mid = F(sum(a for a, _ in ps), len(ps)); top = max(ps, key=lambda z: z[1])[0]; f = lambda z: f"{float(z):.2f}"; out = []
    for z in [mid, F(top), 2 * mid - v, v + F(1, 2), v - F(1, 2), v + 1]:
        if f(z) != f(v) and f(z) not in out and abs(z - v) >= F(1, 20): out.append(f(z))
    return mc("The mass spectrum shows the percentages of the isotopes of an element. What is the average atomic mass of the element?", f(v), out[:3], "Multiply each mass by its share and add: $" + " + ".join(f"{a} \\cdot {n_(F(h, 100))}" for a, h in ps) + f" = {f(v)}$.", g=bar(ps))
@tpl("ac_msid", 1)
def _(R):
    e = R.choice(list(ISO)); ps = ISO[e]; z = EL[e].z; near = [BYZ[k] for k in sorted(BYZ, key=lambda k: abs(k - z)) if k != z and abs(float(BYZ[k].a) - float(EL[e].a)) > .6][:5]; o = R.sample(near, 3); v = sum(F(a * h, 100) for a, h in ps); U_ = lambda x: {"aluminium": "aluminum"}.get(x.en, x.en)
    w = R.randrange(3)
    if w == 0: return mc("The mass spectrum shows the isotopes of an element in percent. Which element is it?", U_(EL[e]), [U_(x) for x in o], f"The average mass is close to the highest peak: about {float(v):.1f}. In the periodic table this is {U_(EL[e])}.", g=bar(ps))
    a, h = max(ps, key=lambda q: q[1])
    if w == 1: return iw(R, f"The mass spectrum shows the isotopes of {U_(EL[e])} ($Z = {z}$) in percent. How many neutrons does the most common isotope have?", a - z, [z, a, a - z + 1, a - z + 2], f"The highest peak is at {a}. $N = {a} - {z} = {a - z}$.", g=bar(ps))
    return mc(f"The mass spectrum shows the isotopes of {U_(EL[e])} in percent. The average atomic mass is closest to which value?", str(a), [str(x) for x in dict.fromkeys([a + 2, a - 2, a + 4, a + 1]) if x != a and abs(x - float(v)) > abs(a - float(v)) + .3][:3], f"Isotopes with a large share count more. {float(v):.1f} is close to {a}.", g=bar(ps)) if abs(a - float(v)) < .45 else None
@tpl("ac_msab", 3)
def _(R):
    a = R.randint(6, 200); d = R.choice([1, 2, 2, 3]); p = R.choice(range(5, 100, 5)); v = a + F(d * p, 100)
    if p == 50: return None
    return an(R, f"An element has two isotopes with the masses {a} and {a + d}. Its average atomic mass is {n_(v)}. What percentage of its atoms has the mass {a + d}?", p, [100 - p, F(p, 2), F(p + 50, 2), F(p * 3, 2) if p < 60 else F(p, 3)], f"Let $x$ be the share of the heavier isotope: ${a}(1 - x) + {a + d}x = {n_(v)}$, so $x = \\frac{{{n_(v - a)}}}{{{d}}} = {n_(F(p, 100))}$.", "%") if d > 1 or ok(v, 5) else None
@tpl("ac_mspair", 3)
def _(R):
    a = R.choice([35, 79, 20, 30, 40, 50, 60, 70]); p = R.choice([10, 20, 30, 40, 50, 60, 70, 80, 90]); d = 2; w = R.randrange(3); q = 100 - p; s = {2 * a: F(p * p, 100), 2 * a + d: F(2 * p * q, 100), 2 * a + 2 * d: F(q * q, 100)}
    st = f"An element consists of {p}% of atoms with the mass {a} and {q}% of atoms with the mass {a + d}. It forms molecules of two atoms. "
    if w == 0: return mc(st + "At which masses are there peaks of the molecules $X_2^+$ in the mass spectrum?", f"{2 * a}, {2 * a + d} and {2 * a + 2 * d}", [f"{2 * a} and {2 * a + 2 * d}", f"{a} and {a + d}", f"{2 * a + d} only"], "A molecule can have two light atoms, one of each, or two heavy atoms.")
    k = 2 * a + (d if w == 1 else 0 if R.random() < .5 else 2 * d); v = s[k]; return an(R, st + f"What percentage of the molecules has the mass {k}?", v, [F(p * q, 100) if w == 1 else F(p if k == 2 * a else q), 100 - v if v != 50 else F(25), v / 2, F(100, 3).limit_denominator(1)], (f"One atom of each kind, in two possible orders: $2 \\cdot {n_(F(p, 100))} \\cdot {n_(F(q, 100))} = {n_(v / 100)}$." if w == 1 else f"Both atoms must be of this kind: ${n_(F(p if k == 2 * a else q, 100))}^2 = {n_(v / 100)}$."), "%")
cd("ac_msdeck", 1, [
 ("What does the height of a peak in the mass spectrum of an element show?", "How common this isotope is", ["The number of electrons", "The energy of the atom", "The number of neutrons"], "The position of the peak shows the mass, the height shows the share."),
 ("How many peaks are expected in the mass spectrum of a sample of an element with three stable isotopes?", "Three", ["One", "Two", "Six"], "Each isotope has its own mass, if single atoms with the charge 1+ are measured."),
 ("Why is the atomic mass of chlorine, 35.45, not a whole number?", "It is the average for a mixture of isotopes", ["Protons have different masses", "Chlorine has half a neutron", "The electrons are counted"], "There are about three atoms of `Cl`-35 for each atom of `Cl`-37."),
 ("The isotopes of an element have almost the same chemical properties. Why?", "They have the same number of electrons", ["They have the same mass", "They have the same number of neutrons", "They have the same nucleus"], "Reactions depend on electrons, and the number of electrons is equal to the number of protons."),
 ("The mass spectrum of an element has a high peak at 40 and very small ones at 42 and 44. Which element is it?", "Calcium", ["Argon with the mass 44", "Scandium", "Molybdenum"], "The average is very close to 40.1."),
 ("In the spectrum of `Br2` there are peaks at 158, 160 and 162. Why is the one at 160 about twice as high as the others?", "There are two ways to combine one atom of each isotope", ["Bromine has an isotope with the mass 160", "These molecules have two charges", "The detector sees heavy molecules better"], "`Br` consists of almost equal parts of the isotopes 79 and 81."),
 ("Which change moves a peak of an isotope to half of its $m/z$ value?", "The ion has the charge 2+ instead of 1+", ["The ion has one neutron less", "The sample is heated", "The sample is twice as large"], "The instrument measures the mass divided by the charge."),
])

# ================= 1.3 electron configuration =================
def ioncf(z, q):
    """Electron configuration of an ion: electrons leave the outermost shell first."""
    c = {(n, l): k for n, l, k in config(z)}
    if q < 0: return config(z - q)
    while q > 0:
        k = max(c, key=lambda x: (x[0], "spd".index(x[1]))); c[k] -= 1; q -= 1
        if not c[k]: del c[k]
    return [(n, l, k) for (n, l), k in sorted(c.items(), key=lambda x: (x[0][0], "spd".index(x[0][1])))]
def short(c):
    """The same with a noble gas in brackets."""
    t = sum(k for *_, k in c)
    for g in (36, 18, 10, 2):
        gc = config(g)
        if t > g and all(x in c for x in gc): return r"$\mathrm{[" + BYZ[g].sym + "]}" + r"\," + r"\,".join(f"{n}{l}^{k}" if k < 10 else f"{n}{l}^{{{k}}}" for n, l, k in c if (n, l, k) not in gc) + "$"
    return cf(c)
TMI = [(z, q) for z, q in ((22, 2), (22, 3), (23, 2), (23, 3), (24, 2), (24, 3), (25, 2), (25, 3), (26, 2), (26, 3), (27, 2), (27, 3), (28, 2), (29, 1), (29, 2), (30, 2), (31, 3), (21, 1))]
@tpl("ac_cfion", 2)
def _(R):
    z, q = R.choice(TMI); g = ioncf(z, q); e = ce(ion(BYZ[z].sym, q)); w = R.randrange(3)
    if w == 2:
        v = unpaired(g); return iw(R, f"How many unpaired electrons does the ion {e} ($Z = {z}$) have?", v, [v + 1, v - 1, v + 2, v - 2], f"The $4s$ electrons leave first: {short(g)}. Each of the five $d$ orbitals first gets one electron.") if v else None
    al = [config(z - q), config(z), [(n, l, k) for n, l, k in config(z) if (n, l) != (3, "d")]] + [ioncf(z, j) for j in (q + 1, q - 1) if j > 0]; out = []
    for x in al:
        s = short(x)
        if s != short(g) and s not in out: out.append(s)
    return mc(f"What is the electron configuration of the ion {e} ($Z = {z}$) in its ground state?", short(g), out[:3], f"The atom is {short(config(z))}. The electrons of the outermost shell, $4s$, leave first.") if len(out) >= 3 else None
PES = {"H": [1.31], "He": [2.37], "Li": [6.26, .52], "Be": [11.5, .90], "B": [19.3, 1.36, .80], "C": [28.6, 1.72, 1.09], "N": [39.6, 2.45, 1.40], "O": [52.6, 3.04, 1.31], "F": [67.2, 3.88, 1.68], "Ne": [84.0, 4.68, 2.08], "Na": [104, 6.84, 3.67, .50], "Mg": [126, 9.07, 5.31, .74], "Al": [151, 12.1, 7.79, 1.09, .58], "Si": [178, 15.1, 10.3, 1.46, .79], "P": [208, 18.7, 13.5, 1.95, 1.01], "S": [239, 22.7, 16.5, 2.05, 1.00], "Cl": [273, 26.8, 20.2, 2.44, 1.25], "Ar": [309, 31.5, 24.1, 2.82, 1.52], "K": [347, 37.1, 29.1, 3.93, 2.38, .42], "Ca": [390, 42.7, 34.0, 4.65, 2.90, .59]}
am = lambda s: s.replace("aluminium", "aluminum")
@tpl("ac_pesid", 2)
def _(R):
    e = R.choice([x for x in PES if x not in ("H", "He")]); z = EL[e].z; c = config(z); b = [[f"{v:g}", k] for v, (_, _, k) in zip(PES[e], c)]; g = dict(x=[0, 1], y=[0, 7], b=b, xl="", yl=""); w = R.randrange(4); st = "The diagram shows a photoelectron spectrum: under each peak is the binding energy in MJ/mol, and its height is the relative number of electrons. "
    if w == 0: return mc(st + "Which element is it?", am(EL[e].en), [am(BYZ[k].en) for k in R.sample([k for k in range(max(1, z - 3), z + 4) if k != z and k in BYZ and k <= 20], 3)], f"Add the heights: {' + '.join(str(k) for *_, k in c)} = {z} electrons.", g=g)
    i = R.randrange(len(c)); nl = lambda x: f"${x[0]}{x[1]}$"
    if w == 1 and len(c) >= 4: return mc(st + f"Electrons of which sublevel give the peak at {PES[e][i]:g} MJ/mol?", nl(c[i]), [nl(x) for x in R.sample([x for x in c if x != c[i]], 3)], "The stronger the electrons are held, the greater the binding energy. From left to right: " + ", ".join(nl(x) for x in c) + ".", g=g)
    if w == 2:
        v = PES[e][-1]; out = [f"{x:g} MJ/mol" for x in PES[e][:-1]][::-1]
        if len(out) < 3: return None
        return mc(st + "What is the first ionization energy of this element?", f"{v:g} MJ/mol", out[:3], "The electron that is held most weakly leaves first. It belongs to the peak with the smallest binding energy.", g=g)
    k = maingroup(z); m = max(n for n, *_ in c); return iw(R, st + "How many valence electrons does an atom of this element have?", k, [z, c[-1][2], len(c), k + 1, k + 2], f"Look at the peaks of the outermost shell ($n = {m}$): " + (" + ".join(str(t) for n, _, t in c if n == m) + " = " if sum(n == m for n, *_ in c) > 1 else "") + f"{k}.", g=g) if z not in (2,) else None
@tpl("ac_pesn", 1)
def _(R):
    z = R.choice(range(3, 21)); c = config(z); w = R.randrange(3); e = am(BYZ[z].en)
    if w == 0: return iw(R, f"How many peaks does the complete photoelectron spectrum of {e} ($Z = {z}$) have?", len(c), [max(n for n, *_ in c), z, len(c) + 1, len(c) - 1, len(c) + 2], f"One peak for each occupied sublevel: {cf(c)}.")
    i, j = R.sample(range(len(c)), 2); a, b = c[i], c[j]
    if w == 1:
        if a[2] == b[2]: return None
        t = F(a[2], b[2]); f = lambda x: f"{x.numerator} : {x.denominator}"; return mc(f"In the photoelectron spectrum of {e} ($Z = {z}$), what is the ratio of the heights of the ${a[0]}{a[1]}$ and the ${b[0]}{b[1]}$ peaks?", f(t), list(dict.fromkeys(f(x) for x in (1 / t, F(1), t * 2, t / 2, F(a[0], b[0])) if x != t))[:3], f"The height is proportional to the number of electrons: {cf(c)}.")
    return mc(f"Which electrons of an atom of {e} ($Z = {z}$) have the greatest binding energy?", "$1s$", [f"${n}{l}$" for n, l, _ in c[1:]][-3:] if len(c) > 3 else [f"${n}{l}$" for n, l, _ in c[1:]] + ["$3d$", "$4f$"][:4 - len(c)], "They are closest to the nucleus, and no other electrons shield them.")
@tpl("ac_coul", 2)
def _(R):
    a, b, r, w = R.choice([1, 2, 3, 4]), R.choice([1, 2, 3]), R.choice([2, 3, 4]), R.randrange(2); k = F(a * b) * (F(r * r) if w else F(1, r * r))
    if a * b == 1: return None
    return comp(R, f"Two ions with the charges 1+ and 1− are at a distance $d$. In another pair the charges are {a if a > 1 else 1}+ and {b}−, and the distance is {f'{r} times smaller' if w else f'{r} times greater'}. How does the force of attraction in the second pair compare with the first?", k, [F(a * b), F(a * b) * (r if w else F(1, r)), F(r * r) if w else F(1, r * r)], f"Coulomb's law: $F \\propto \\frac{{q_1q_2}}{{d^2}}$. ${a} \\cdot {b}{' \\cdot ' if w else ' : '}{r}^2$.".replace(" : ", " \\div "))
@tpl("ac_cfkind", 2)
def _(R):
    z = R.choice([x for x in range(5, 19)]); c = config(z); g = dict(((n, l), k) for n, l, k in c); last = c[-1]; up = {(2, "p"): (3, "s"), (3, "s"): (3, "p"), (3, "p"): (4, "s")}[(last[0], last[1])]
    def mv(src, dst, k=1):
        h = dict(g); h[src] -= k; h[dst] = h.get(dst, 0) + k; return [(n, l, x) for (n, l), x in sorted(h.items(), key=lambda q: (q[0][0], "spdf".index(q[0][1]))) if x]
    exc = mv((last[0], last[1]), up); bad = mv((2, "s"), (2, "p")) if g.get((2, "p"), 0) == 6 else [(1, "s", 3)] + mv((1, "s"), (2, "s"))[1:]
    if (2, "p") in g and g[(2, "p")] < 6: bad = [(1, "s", 3)] + [(n, l, k - 1 if (n, l) == (2, "s") else k) for n, l, k in c[1:]]
    w = R.randrange(2); oth = cf(config(z + 1)), cf(config(z - 1))
    if w == 0: return mc(f"Which configuration belongs to an **excited** atom of {am(BYZ[z].en)} ($Z = {z}$)?", cf(exc), [cf(c), cf(bad), oth[R.randrange(2)]], f"It must have {z} electrons, no sublevel may hold too many of them, and one electron must be higher than in the ground state {cf(c)}.")
    return mc(f"Which configuration of {z} electrons is impossible?", cf(bad), [cf(c), cf(exc), cf(mv((last[0], last[1]), (4, "p")))], "An $s$ sublevel holds at most 2 electrons, a $p$ sublevel at most 6.")
cd("ac_cfdeck", 1, [
 ("The $1s$ peak of sodium is at 104 MJ/mol, that of magnesium at 126 MJ/mol. Why?", "The nucleus of magnesium has a greater charge", ["Magnesium has more $1s$ electrons", "The $1s$ electrons of magnesium are farther from the nucleus", "Magnesium has more shells"], "With more protons the same electrons are attracted more strongly."),
 ("Why does a $3p$ electron of chlorine have a smaller binding energy than a $2p$ electron?", "It is farther from the nucleus and is shielded by the inner electrons", ["It has a smaller charge", "It is heavier", "It moves in a different atom"], "By Coulomb's law the attraction falls with the distance."),
 ("What is the same for all electrons of one sublevel in an atom?", "They have the same binding energy", ["They are at the same point", "They belong to different elements", "They all have the same spin"], "So they give a single peak in the photoelectron spectrum."),
 ("Which electrons are lost first when iron forms `Fe^2+`?", "The $4s$ electrons", ["The $3d$ electrons", "The $3p$ electrons", "The $1s$ electrons"], "They belong to the outermost shell."),
 ("The $2p$ peak of an element is three times as high as its $2s$ peak. What does this mean?", "The $2p$ sublevel is full", ["The $2s$ sublevel is empty", "The element is carbon", "The atom has 3 shells"], "6 electrons against 2."),
 ("An element has peaks with the relative heights 2, 2, 6, 2, 3. What is its configuration?", "$1s^2\\,2s^2\\,2p^6\\,3s^2\\,3p^3$", ["$1s^2\\,2s^2\\,2p^6\\,3s^2\\,3d^3$", "$1s^2\\,2s^2\\,2p^6\\,3p^5$", "$1s^2\\,2s^2\\,3s^6\\,3p^2\\,4s^3$"], "The heights are the numbers of electrons: this is phosphorus."),
 ("Two electrons in one orbital must differ in what?", "Their spin", ["Their charge", "Their mass", "Their shell"], "This is the Pauli exclusion principle."),
 ("Why do the three $2p$ electrons of nitrogen sit in three different orbitals?", "This makes their repulsion smaller", ["An orbital holds only one electron", "They have different charges", "The orbitals have different energies"], "This is Hund's rule."),
])

# ================= 1.4 trends =================
IE = {"Be": [900, 1757, 14849, 21007], "B": [801, 2427, 3660, 25026], "C": [1086, 2353, 4621, 6223, 37831], "Na": [496, 4562, 6910, 9543], "Mg": [738, 1451, 7733, 10543], "Al": [578, 1817, 2745, 11577], "Si": [787, 1577, 3232, 4356, 16091], "P": [1012, 1907, 2914, 4964, 6274, 21267], "S": [1000, 2252, 3357, 4556, 7004, 8496, 27107], "K": [419, 3052, 4420, 5877], "Ca": [590, 1145, 4912, 6491], "Li": [520, 7298, 11815], "Ga": [579, 1979, 2963, 6180], "Sr": [550, 1064, 4138, 5500], "Rb": [403, 2633, 3860, 5080], "Cs": [376, 2234, 3400]}
NM3 = {"Na": "sodium", "Mg": "magnesium", "Al": "aluminum", "Si": "silicon", "P": "phosphorus", "S": "sulfur"}
@tpl("ac_ieid", 2)
def _(R):
    w = R.randrange(3); e = R.choice(list(NM3) if w == 0 else list(IE)); v = IE[e]; t = "| | " + " | ".join(f"$I_{i + 1}$" for i in range(len(v))) + " |\n|" + "---|" * (len(v) + 1) + "\n| kJ/mol | " + " | ".join(map(str, v)) + " |"
    k = {"Rb": 1, "Cs": 1, "Sr": 2}.get(e) or maingroup(EL[e].z); st = f"The table gives the ionization energies of an element{' of period 3' if w == 0 else ''}.\n\n{t}\n\n"
    if w == 0: return mc(st + "Which element is it?", NM3[e], R.sample([x for y, x in NM3.items() if y != e], 3), f"There is a big jump after $I_{k}$: the next electron comes from an inner shell. So there {'is 1 valence electron' if k == 1 else f'are {k} valence electrons'}.")
    if w == 1: return iw(R, st + "How many valence electrons does an atom of this element have?", k, [k + 1, k - 1, k + 2, len(v)], f"The jump after $I_{k}$ shows that the next electron comes from an inner shell, which is much closer to the nucleus.")
    if k not in (1, 2, 3): return None
    f = lambda i, x="O": {1: f"$X_2{x}$", 2: f"$X{x}$", 3: f"$X_2{x}_3$", 4: f"$X{x}_2$"}[i]
    return mc(st + "What is the formula of the compound of this element $X$ with oxygen?", f(k), [f(i) for i in (1, 2, 3, 4) if i != k][:3], f"The jump after $I_{k}$ shows that the atom easily loses {k} electron{'s' if k > 1 else ''} and forms $X^{{{k if k > 1 else ''}+}}$. Oxygen forms {ce('O^2-')}.")
IE1 = dict(H=1312, He=2372, Li=520, Be=900, B=801, C=1086, N=1402, O=1314, F=1681, Ne=2081, Na=496, Mg=738, Al=578, Si=787, P=1012, S=1000, Cl=1251, Ar=1521, K=419, Ca=590, Br=1140, Kr=1351, I=1008)
@tpl("ac_ierank", 2)
def _(R):
    fs = R.sample(list(IE1), 4); hi = R.random() < .5; v = sorted(fs, key=lambda x: IE1[x], reverse=hi)
    if abs(IE1[v[0]] - IE1[v[1]]) < 80: return None
    nm = lambda x: am(EL[x].en)
    return mc(f"Which of these atoms has the {'greatest' if hi else 'smallest'} first ionization energy?", nm(v[0]), [nm(x) for x in v[1:]], "The ionization energy usually grows along a period, because the charge of the nucleus grows, and falls down a group, because the outer electrons are farther away. In kJ/mol: " + ", ".join(f"{nm(x)} {IE1[x]}" for x in v) + ".")
@tpl("ac_ionsize", 1)
def _(R):
    a, q = R.choice([("Na", 1), ("K", 1), ("Li", 1), ("Mg", 2), ("Ca", 2), ("Al", 3), ("F", -1), ("Cl", -1), ("Br", -1), ("O", -2), ("S", -2), ("N", -3), ("Zn", 2), ("Ba", 2)]); i, n = ce(ion(a, q)), ce(a); z = EL[a].z
    if R.random() < .5: return mc(f"How does the radius of the ion {i} compare with that of the atom {n}?", ("It is smaller, because the atom has lost its outer shell" if q > 0 else "It is greater, because more electrons repel each other"), (["It is greater, because the ion has more protons", "It is greater, because the ion has more electrons", "It is the same, because the nucleus is the same"] if q > 0 else ["It is smaller, because the ion has more protons", "It is smaller, because the ion has fewer shells", "It is the same, because the nucleus is the same"]), f"Both have {z} protons. " + ("The ion has fewer electrons and one shell less." if q > 0 else "The ion has more electrons in the same shell, and they repel each other more strongly."))
    return mc(f"Which is **different** for the atom {n} and the ion {i}?", "The number of electrons", ["The number of protons", "The atomic number", "The charge of the nucleus"], "An ion forms when an atom gains or loses electrons. Its nucleus stays the same.")
@tpl("ac_zeff", 2)
def _(R):
    row = R.choice([["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"], ["Li", "Be", "B", "C", "N", "O", "F", "Ne"]]); i, j = sorted(R.sample(range(8), 2)); a, b = row[i], row[j]; core = 10 if "Na" in row else 2; nm = lambda x: am(EL[x].en); w = R.randrange(2)
    if w: x = R.choice(row); v = EL[x].z - core; return iw(R, f"The inner electrons shield the outer ones from the nucleus. Estimate the effective nuclear charge for a valence electron of {nm(x)} ($Z = {EL[x].z}$) as the number of protons minus the number of inner electrons.", v, [EL[x].z, core, v + 2, v + 1], f"${EL[x].z} - {core} = {v}$.")
    return mc(f"The atomic radius of {nm(b)} is smaller than that of {nm(a)}. Which explanation is right?", f"{nm(b).capitalize()} has more protons, and its valence electrons are in the same shell", [f"{nm(b).capitalize()} has fewer electrons", f"{nm(b).capitalize()} has fewer shells", f"The inner electrons of {nm(b)} shield much better"], "Along a period the charge of the nucleus grows, the shielding by the inner electrons stays almost the same, and the outer electrons are pulled closer.")
cd("ac_trdeck", 2, [
 ("The first ionization energy of oxygen is smaller than that of nitrogen. Why?", "One $2p$ orbital of oxygen holds two electrons that repel each other", ["Oxygen has fewer protons", "Oxygen has one more shell", "The $2p$ electrons of oxygen are shielded by $3s$ electrons"], "The paired electron leaves more easily."),
 ("The first ionization energy of boron is smaller than that of beryllium. Why?", "The electron of boron leaves the $2p$ sublevel, which has a higher energy than $2s$", ["Boron has fewer protons", "Boron has an extra shell", "Beryllium has unpaired electrons"], "A $2p$ electron is also shielded a little by the $2s$ electrons."),
 ("Why is the second ionization energy of sodium so much greater than the first?", "The second electron comes from an inner shell", ["The second electron has a greater charge", "The ion has more protons than the atom", "The second electron is in the $3s$ sublevel"], "`Na^+` has the configuration of neon."),
 ("Why does the atomic radius grow from lithium to cesium?", "Each next element has one more shell", ["The charge of the nucleus falls", "The number of valence electrons grows", "The atoms lose protons"], "The outer electron is farther from the nucleus and is shielded better."),
 ("Which elements react with water most like potassium?", "Sodium and rubidium", ["Calcium and scandium", "Argon and calcium", "Chlorine and bromine"], "They have the same number of valence electrons: one."),
 ("Which change makes an element hold an added electron more strongly?", "A greater effective charge of the nucleus and a smaller radius", ["A greater radius", "More inner shells", "Fewer protons"], "That is why fluorine and chlorine easily form negative ions."),
 ("Why does electronegativity fall from fluorine to iodine?", "The shared electrons are farther from the nucleus", ["The charge of the nucleus falls", "Iodine is a metal", "Iodine has fewer electrons"], "Each next element has one more shell."),
 ("The elements of group 17 (VIIA) form ions with which charge?", "1−", ["1+", "7+", "2−"], "They need one electron to fill the outer shell."),
 ("Which ion has the same configuration as `Ne` and the smallest radius?", "`Al^3+`", ["`F^-`", "`Na^+`", "`O^2-`"], "All of them have 10 electrons, and aluminum has the most protons."),
])

# ================= 2.1 bonds =================
def morse(r0, D, a=.02): return [[float(r), round(max(-D * 1.02, min(D * .6, D * ((1 - math.exp(-a * (r - r0))) ** 2 - 1))), 1)] for r in range(max(20, r0 - 40), r0 + 340, 4) if D * ((1 - math.exp(-a * (r - r0))) ** 2 - 1) <= D * .6]
@tpl("ac_pe", 1)
def _(R):
    r0, D, w = R.choice([60, 80, 100, 120, 140, 160, 180, 200]), R.choice([150, 200, 250, 300, 350, 400, 450, 500]), R.randrange(3); g = dict(x=[0, r0 + 340], y=[-D * 1.2, D * .7], l=[morse(r0, D)], d=[[r0, -D]], xl="r, pm", yl="E, kJ/mol"); st = "The graph shows the potential energy of two atoms against the distance between their nuclei. "
    if w == 0: return an(R, st + "What is the length of the bond between them?", r0, [2 * r0, r0 + 40, F(r0, 2), D], f"The bond length is the distance with the lowest energy: {r0} pm.", PM_, g=g)
    if w == 1: return an(R, st + "What is the energy of the bond between them?", D, [2 * D, F(D, 2), r0, D + 100], f"To separate the atoms, the energy must rise from $-{D}$ kJ/mol to zero.", KJM, g=g)
    return mc(st + f"What happens when the distance becomes smaller than {r0} pm?", "The repulsion of the nuclei and of the electron shells becomes stronger than the attraction", ["The attraction becomes stronger than the repulsion", "The bond becomes stronger", "The atoms lose their electrons"], "To the left of the lowest point the energy rises steeply: the nuclei repel each other.", g=g)
IR = {"Li": (1, 76), "Na": (1, 102), "K": (1, 138), "Rb": (1, 152), "Mg": (2, 72), "Ca": (2, 100), "Sr": (2, 118), "Ba": (2, 135)}; AR_ = {"F": (1, 133), "Cl": (1, 181), "Br": (1, 196), "I": (1, 220), "O": (2, 140), "S": (2, 184)}
IONC = [(c, a) for c in IR for a in AR_ if IR[c][0] == AR_[a][0]]; lat = lambda c, a: IR[c][0] * AR_[a][0] / (IR[c][1] + AR_[a][1])
@tpl("ac_latt", 2)
def _(R):
    s = R.sample(IONC, 4); hi = R.random() < .6; v = sorted(s, key=lambda x: lat(*x), reverse=hi); a, b = lat(*v[0]), lat(*v[1])
    if max(a, b) / min(a, b) < 1.12: return None
    t = R.choice(["the greatest lattice energy", "the highest melting point"] if all(IR[c][0] == 1 for c, _ in v[1:]) and IR[v[0][0]][0] == 2 else ["the greatest lattice energy"]) if hi else "the smallest lattice energy"
    return mc(f"Which of these ionic compounds is expected to have {t}?", ce("".join(v[0])), [ce("".join(x)) for x in v[1:]], "By Coulomb's law the attraction grows with the charges of the ions and falls with the distance between them. " + ("Charges of 2+ and 2− matter most, then small ions." if hi else "Ions with charges of 1+ and 1− and large radii attract each other most weakly."))
@tpl("ac_lratio", 3)
def _(R):
    (c1, a1), (c2, a2) = R.sample(IONC, 2); d1, d2 = IR[c1][1] + AR_[a1][1], IR[c2][1] + AR_[a2][1]; q1, q2 = IR[c1][0] * AR_[a1][0], IR[c2][0] * AR_[a2][0]; v = q2 / q1 * d1 / d2
    if v < 1.15: return None
    return ax(R, f"The distance between the centers of neighboring ions is {d1} pm in {ce(c1 + a1)} and {d2} pm in {ce(c2 + a2)}. How many times greater is the energy of attraction of two neighboring ions in {ce(c2 + a2)}?", v, [q2 / q1, d1 / d2 if d1 > d2 else d2 / d1, q2 / q1 * (d1 / d2) ** 2, 1 / v if 1 / v > .3 else None], f"$E \\propto \\frac{{q_1q_2}}{{d}}$. The products of the charges are {q1} and {q2}: $\\frac{{{q2}}}{{{q1}}} \\cdot \\frac{{{d1}}}{{{d2}}} \\approx {n_(sf(v))}$.")
@tpl("ac_alloy", 1)
def _(R):
    RA = {"iron": 126, "copper": 128, "nickel": 124, "gold": 144, "silver": 144, "zinc": 134, "chromium": 128, "tin": 140, "aluminum": 143, "titanium": 147, "palladium": 137, "platinum": 139, "manganese": 127, "cobalt": 125}; SM = {"carbon": 77, "nitrogen": 75, "boron": 85, "hydrogen": 37}
    a = R.choice(list(RA)); ins = R.random() < .5; b = R.choice(list(SM)) if ins else R.choice([x for x in RA if x != a and abs(RA[x] - RA[a]) < 14]); r = (SM if ins else RA)[b]; p = R.choice([1, 2, 3]) if ins else R.choice([5, 10, 20, 30])
    return mc(f"A solid contains {100 - p}% of atoms of {a} (radius {RA[a]} pm) and {p}% of atoms of {b} (radius {r} pm). Where are the atoms of {b}?", "In the gaps between the larger atoms: an interstitial alloy" if ins else f"In the places of some atoms of {a}: a substitutional alloy", [f"In the places of some atoms of {a}: a substitutional alloy" if ins else "In the gaps between the larger atoms: an interstitial alloy", "They form a separate layer on the surface", f"Each of them forms an ionic bond with an atom of {a}"], ("They are much smaller, so they fit into the gaps. This makes the metal harder, because the layers cannot slide so easily." if ins else "The radii are similar, so one atom can take the place of another."))
@tpl("ac_solid", 2)
def _(R):
    k = R.randrange(4); T_ = ["Ionic", "Metallic", "Covalent network", "Molecular"]; mp = R.choice([range(700, 1000, 7), range(600, 1600, 13), range(1700, 3500, 31), range(-90, 130, 3)][k]); d = ["It is brittle. The solid does not conduct electricity, but the melt does.", "It can be bent and drawn into wires. Both the solid and the melt conduct electricity.", "It is very hard, does not dissolve in water, and does not conduct electricity.", "It is soft and does not conduct electricity either as a solid or as a liquid."][k]
    return mc(f"A solid melts at {n_(mp)} °C. {d} Which type of solid is it?", T_[k], [T_[i] for i in range(4) if i != k], ["The ions cannot move in the solid, but they can in the melt. A shift of the layers brings like charges together, and the crystal breaks.", "There is a “sea” of electrons that can move. The layers of atoms can slide without breaking the bonds.", "All the atoms are connected by covalent bonds, which must be broken to melt the solid.", "Weak forces act between the molecules, so little energy is needed to separate them."][k])
BL = {"C{-}C": (154, 348, 1), "C{=}C": (134, 614, 2), r"C{\equiv}C": (120, 839, 3), "N{-}N": (145, 160, 1), "N{=}N": (125, 418, 2), r"N{\equiv}N": (110, 945, 3), "C{-}O": (143, 358, 1), "C{=}O": (120, 745, 2), r"C{\equiv}O": (113, 1072, 3), "C{-}N": (147, 305, 1), "C{=}N": (129, 615, 2), r"C{\equiv}N": (116, 891, 3)}
@tpl("ac_blen", 1)
def _(R):
    p = R.choice(["C-C", "N-N", "C-O", "C-N"]); ks = [k for k in BL if k[0] == p[0] and k[-1] == p[2] and (p != "C-C" or k[0] == k[-1] == "C")]; w = R.randrange(4); f = lambda k: f"$\\mathrm{{{k}}}$"
    if w < 2: s, t, j = [("shortest", "greatest", 2), ("longest", "smallest", 0)][w]; x = R.choice([s, None]); oth = [k for k in ks if BL[k][2] != j + 1]; r = ks[j]; extra = R.choice([k for k in BL if k not in ks and (BL[k][0] > BL[r][0] + 5 if j == 2 else BL[k][0] < BL[r][0] - 5) and (BL[k][1] < BL[r][1] - 20 if j == 2 else BL[k][1] > BL[r][1] + 20)] or ["?"]); return mc(f"Which of these bonds is the {s}?" if x else f"Which of these bonds has the {t} bond energy?", f(r), [f(k) for k in oth] + [f(extra)], f"More shared pairs pull the nuclei closer together and hold them more strongly: {f(r)} {BL[r][0]} pm, {BL[r][1]} kJ/mol.") if extra != "?" else None
    a, b = R.sample(ks, 2); hi = BL[a][2] > BL[b][2]
    return mc(f"How does the bond {f(a)} compare with the bond {f(b)}?", "It is shorter and stronger" if hi else "It is longer and weaker", ["It is longer and weaker" if hi else "It is shorter and stronger", "It is shorter and weaker", "It is longer and stronger"], f"{f(a)}: {BL[a][0]} pm, {BL[a][1]} kJ/mol. {f(b)}: {BL[b][0]} pm, {BL[b][1]} kJ/mol.")
cd("ac_bodeck", 1, [
 ("Why does solid sodium chloride not conduct electricity?", "Its ions cannot leave their places", ["It has no charged particles", "Its electrons move too fast", "It consists of molecules"], "In the melt or in water the ions can move."),
 ("Why can copper be hammered into a thin sheet?", "The layers of ions can slide in the sea of electrons", ["Its bonds are weak everywhere", "It consists of small molecules", "Like charges come together and repel"], "The attraction to the shared electrons stays after the shift."),
 ("Why does a crystal of `NaCl` break when it is hit?", "After a shift ions with like charges are next to each other", ["Its electrons leave the crystal", "Its molecules are weakly attracted", "It melts at the place of the blow"], "The repulsion of like charges splits the crystal."),
 ("Carbon is added to iron. Why does the metal become harder?", "The small atoms between the iron atoms stop the layers from sliding", ["Carbon removes the free electrons", "Carbon forms an ionic compound with iron", "Carbon makes the iron atoms larger"], "Steel is an interstitial alloy."),
 ("Which bond has the most ionic character?", "K and F", ["C and O", "N and O", "H and Cl"], "The difference in electronegativity is the greatest."),
 ("Graphite conducts electricity, and diamond does not. Why?", "Graphite has electrons that can move along its layers", ["Graphite consists of ions", "Diamond has no electrons", "Graphite is a metal"], "In graphite each atom forms only three sigma bonds in the layer."),
 ("Silicon with a small amount of phosphorus conducts better than pure silicon. Why?", "Each phosphorus atom brings one extra electron", ["Phosphorus atoms are much larger", "Phosphorus forms ions P³⁻", "Each phosphorus atom leaves a hole"], "This is an n-type semiconductor."),
 ("Silicon is doped with boron. What is the result?", "A p-type semiconductor with holes", ["An n-type semiconductor with extra electrons", "An ionic crystal", "An alloy that melts at room temperature"], "Boron has one valence electron less than silicon."),
 ("Which has the higher melting point, `MgO` or `NaF`, and why?", "`MgO`, because its ions have greater charges", ["`NaF`, because its ions are lighter", "`MgO`, because it has covalent bonds", "`NaF`, because fluorine is more electronegative"], "The product of the charges is 4 times greater."),
])

# ================= 2.2 Lewis diagrams =================
# name -> central atom, [(atom, bond order)], lone pairs on the central atom; the charge is in the formula
LW = {"CH4": ("C", ["H1"] * 4, 0), "NH3": ("N", ["H1"] * 3, 1), "H2O": ("O", ["H1"] * 2, 2), "H2S": ("S", ["H1"] * 2, 2), "CO2": ("C", ["O2"] * 2, 0), "CS2": ("C", ["S2"] * 2, 0), "SO2": ("S", ["O2", "O1"], 1), "O3": ("O", ["O2", "O1"], 1), "SO3": ("S", ["O2", "O1", "O1"], 0), "NO2^-": ("N", ["O2", "O1"], 1), "NO3^-": ("N", ["O2", "O1", "O1"], 0), "CO3^2-": ("C", ["O2", "O1", "O1"], 0), "SO4^2-": ("S", ["O1"] * 4, 0), "PO4^3-": ("P", ["O1"] * 4, 0), "ClO4^-": ("Cl", ["O1"] * 4, 0), "ClO3^-": ("Cl", ["O1"] * 3, 1), "ClO2^-": ("Cl", ["O1"] * 2, 2), "SO3^2-": ("S", ["O1"] * 3, 1), "NH4^+": ("N", ["H1"] * 4, 0), "H3O^+": ("O", ["H1"] * 3, 1), "PCl3": ("P", ["Cl1"] * 3, 1), "PF3": ("P", ["F1"] * 3, 1), "NF3": ("N", ["F1"] * 3, 1), "PH3": ("P", ["H1"] * 3, 1), "OF2": ("O", ["F1"] * 2, 2), "SCl2": ("S", ["Cl1"] * 2, 2), "CCl4": ("C", ["Cl1"] * 4, 0), "SiF4": ("Si", ["F1"] * 4, 0), "BF3": ("B", ["F1"] * 3, 0), "BCl3": ("B", ["Cl1"] * 3, 0), "BeCl2": ("Be", ["Cl1"] * 2, 0), "PF5": ("P", ["F1"] * 5, 0), "PCl5": ("P", ["Cl1"] * 5, 0), "SF6": ("S", ["F1"] * 6, 0), "SF4": ("S", ["F1"] * 4, 1), "XeF4": ("Xe", ["F1"] * 4, 2), "XeF2": ("Xe", ["F1"] * 2, 3), "ClF3": ("Cl", ["F1"] * 3, 2), "BrF5": ("Br", ["F1"] * 5, 1), "IF5": ("I", ["F1"] * 5, 1), "I3^-": ("I", ["I1"] * 2, 3), "HCN": ("C", ["H1", "N3"], 0), "CH2O": ("C", ["O2", "H1", "H1"], 0), "COCl2": ("C", ["O2", "Cl1", "Cl1"], 0), "CH3Cl": ("C", ["H1", "H1", "H1", "Cl1"], 0), "CHCl3": ("C", ["H1", "Cl1", "Cl1", "Cl1"], 0), "CH2Cl2": ("C", ["H1", "H1", "Cl1", "Cl1"], 0), "BF4^-": ("B", ["F1"] * 4, 0), "AsH3": ("As", ["H1"] * 3, 1), "SeO2": ("Se", ["O2", "O1"], 1), "PCl4^+": ("P", ["Cl1"] * 4, 0), "ICl4^-": ("I", ["Cl1"] * 4, 2), "SeF4": ("Se", ["F1"] * 4, 1), "SF2": ("S", ["F1"] * 2, 2), "SeF6": ("Se", ["F1"] * 6, 0), "AsF5": ("As", ["F1"] * 5, 0)}
VE = {**{e: maingroup(EL[e].z) for e in EL if maingroup(EL[e].z)}, "I": 7, "Xe": 8}
lt = lambda t: re.match(r"([A-Z][a-z]?)(\d)", t).groups()
def lwinfo(f):
    c, bs, lp = LW[f]; val = sum(VE[e] * n for e, n in pr2(f).items()) - charge(f); tl = sum(0 if lt(b)[0] == "H" else 4 - int(lt(b)[1]) for b in bs); bp = sum(int(lt(b)[1]) for b in bs)
    assert 2 * (bp + tl + lp) == val, (f, val, bp, tl, lp)
    return dict(c=c, n=len(bs), lp=lp, val=val, tl=tl, bp=bp, dom=len(bs) + lp, sh=bp + lp)
def pr2(f): return parse(f)
LI = {f: lwinfo(f) for f in LW}
OCT = [f for f in LW if LI[f]["sh"] == 4]
@tpl("ac_lwval", 1)
def _(R):
    f = R.choice(list(LW)); i = LI[f]; v = i["val"]; q = charge(f); return iw(R, f"How many valence electrons must be shown in the Lewis diagram of {ce(f)}?", v, [v + 2, v - 2, v + 4, v + 2 * q if q else v - 4, v // 2], "Add the valence electrons of the atoms: $" + " + ".join((f"{n} \\cdot " if n > 1 else "") + str(VE[e]) for e, n in pr2(f).items()) + f" = {v + q}$." + (f" The charge {'adds' if q < 0 else 'takes away'} {abs(q)}: {v}." if q else ""))
@tpl("ac_lwlp", 2)
def _(R):
    f = R.choice(list(LW)); i = LI[f]; w = R.randrange(3); c = f"The central atom is {i['c']}."
    if w == 0: v = i["lp"]; return mc(f"How many lone pairs are on the central atom in {ce(f)}?", str(v), [str(x) for x in range(5) if x != v][:3] if v < 3 else ["0", "1", "2"], f"{c} There are {i['val']} valence electrons. {i['bp']} pairs form bonds, {i['tl']} pairs belong to the outer atoms, and {v} {'is' if v == 1 else 'are'} left.")
    if w == 1 and i["tl"] + i["lp"]: v = i["tl"] + i["lp"]; return iw(R, f"How many lone pairs are there in the whole Lewis diagram of {ce(f)}?", v, [v + 1, v - 1, v + 2, i["lp"], i["tl"] if i["lp"] else v - 2], f"There are {i['val']} valence electrons, which is {i['val'] // 2} pairs. {i['bp']} of them form bonds.")
    v = i["bp"]; return iw(R, f"How many shared pairs of electrons are there in a Lewis diagram of {ce(f)}" + (" in which all atoms have an octet?" if f in OCT and any(lt(b)[0] == "O" for b in LW[f][1]) else "?"), v, [v + 1, v - 1, v + 2, v * 2], f"{c} Count each double bond as two pairs and each triple bond as three: {v}.")
@tpl("ac_lwfc", 2)
def _(R):
    f = R.choice([x for x in LW if any(lt(b)[0] == "O" for b in LW[x][1]) or x in ("NH4^+", "H3O^+", "BF4^-", "PCl4^+")]); i = LI[f]; c, bs, lp = LW[f]; w = R.randrange(2); s = lambda z: f"$+{z}$" if z > 0 else f"${z}$"
    if w == 0 or not any(lt(b)[0] == "O" for b in bs): v = VE[c] - 2 * lp - i["bp"]; return mc(f"In a Lewis diagram of {ce(f)}{' in which every atom has an octet' if 'O' in f else ''}, what is the formal charge of the atom of {c} in the center?", s(v), [s(x) for x in dict.fromkeys([-v, v + 1, v - 1, 0, v + 2]) if x != v][:3], f"Valence electrons minus lone electrons minus bonds: ${VE[c]} - {2 * lp} - {i['bp']} = {v}$.")
    o = R.choice([int(lt(b)[1]) for b in bs if lt(b)[0] == "O"]); v = 6 - 2 * (4 - o) - o; return mc(f"In a Lewis diagram of {ce(f)} every atom has an octet. What is the formal charge of an atom of oxygen that is connected to {c} by a {'single' if o == 1 else 'double'} bond?", s(v), [s(x) for x in (-2, -1, 0, 1, 2) if x != v][:3], f"It has {4 - o} lone pairs and {o} bond{'s' if o > 1 else ''}: $6 - {2 * (4 - o)} - {o} = {v}$.")
@tpl("ac_lwoct", 2)
def _(R):
    small, big = ["BF3", "BCl3", "BeCl2"], [f for f in LW if LI[f]["sh"] > 4]; w = R.randrange(3)
    if w == 0: r = R.choice(big); return mc("In which species does the central atom have more than 8 electrons around it?", ce(r), [ce(x) for x in R.sample(OCT, 3)], f"In {ce(r)} the central atom has {LI[r]['sh']} pairs. Atoms of period 3 and below can do this.")
    if w == 1: r = R.choice(small); return mc("In which molecule does the central atom have fewer than 8 electrons around it?", ce(r), [ce(x) for x in R.sample(OCT + big, 3)], f"In {ce(r)} the central atom has only {LI[r]['sh']} shared pairs.")
    r = R.choice(OCT); return mc("In which species does the central atom have exactly 8 electrons around it?", ce(r), [ce(x) for x in R.sample(big, 2) + [R.choice(small)]], f"{ce(r)}: 4 pairs around the central atom.")
cd("ac_lwdeck", 2, [
 ("Which structure of the cyanate ion `OCN^-` is the most important one?", "O with a single bond to C, and a triple bond between C and N", ["O with a triple bond to C, and a single bond between C and N", "Two double bonds, with the charge on N", "Two single bonds"], "The formal charge −1 is on oxygen, the most electronegative atom, and the others are 0."),
 ("Which atom is in the center of the molecule `N2O`?", "Nitrogen", ["Oxygen", "There is no central atom", "Hydrogen"], "The order is N–N–O: the less electronegative atom is in the center."),
 ("How many unpaired electrons does a molecule of `NO` have?", "1", ["0", "2", "3"], "It has 11 valence electrons, an odd number."),
 ("Which molecule has an odd number of valence electrons?", "`NO2`", ["`CO2`", "`SO2`", "`N2O`"], "5 + 2 · 6 = 17."),
 ("What should the formal charges in the best Lewis diagram be like?", "As close to zero as possible", ["As great as possible", "All positive", "Equal to the oxidation numbers"], "A negative formal charge should be on the more electronegative atom."),
 ("What is the sum of all formal charges in an ion?", "The charge of the ion", ["Always zero", "The number of bonds", "The number of valence electrons"], "In a neutral molecule the sum is zero."),
 ("Why can sulfur form `SF6`, and oxygen cannot form `OF6`?", "An atom of sulfur is larger and can have more than 8 electrons around it", ["Oxygen has more valence electrons", "Sulfur is more electronegative", "Fluorine does not react with oxygen compounds"], "Elements of period 2 never have more than an octet."),
 ("How many sigma and pi bonds are there in `CO2`?", "2 sigma and 2 pi", ["4 sigma", "2 sigma", "1 sigma and 3 pi"], "Each double bond is one sigma and one pi bond."),
 ("Which molecule contains a triple bond?", "`N2`", ["`O2`", "`F2`", "`C2H4`"], "10 valence electrons: 3 shared pairs and 2 lone pairs."),
 ("In `H2SO4` the hydrogen atoms are connected to which atoms?", "To oxygen", ["To sulfur", "To each other", "To nothing, they are ions"], "This is so for all common oxoacids."),
])

# ================= 2.3 resonance =================
NOR = {"NO^+": 3, "NO2^+": 2, "NO2^-": F(3, 2), "NO3^-": F(4, 3), "NH2OH": 1}; COR = {"CO": 3, "CO2": 2, "HCOO^-": F(3, 2), "CO3^2-": F(4, 3), "CH3OH": 1}; CCR = {"C2H2": 3, "C2H4": 2, "C6H6": F(3, 2), "C2H6": 1}
RES = {"NO2^-": ("N", 2, 3), "NO3^-": ("N", 3, 4), "CO3^2-": ("C", 3, 4), "SO2": ("S", 2, 3), "SO3": ("S", 3, 4), "O3": ("O", 2, 3), "HCOO^-": ("C", 2, 3), "CH3COO^-": ("C", 2, 3)}
@tpl("ac_rsord", 2)
def _(R):
    nm, D = R.choice([("nitrogen–oxygen", NOR), ("nitrogen–oxygen", NOR), ("carbon–oxygen", COR), ("carbon–oxygen", COR), ("carbon–carbon", CCR)]); k = R.choice([3, 3, 4]); s = R.sample(list(D), k); ln = R.random() < .6; up = R.random() < .5
    v = sorted(s, key=lambda x: D[x], reverse=(ln == up)); j = lambda q: ", ".join(ce(x) for x in q); o = []
    import itertools
    for q in R.sample(list(itertools.permutations(s)), 6 if k == 3 else 12):
        if list(q) != v and len(o) < 3: o.append(j(q))
    return mc(f"In which row are the species in order of {'increasing' if up else 'decreasing'} {nm} bond {'length' if ln else 'energy'}?", j(v), o, "The more electrons are shared, the shorter and stronger the bond. Average bond orders: " + ", ".join(f"{ce(x)} ${fr(D[x])}$" for x in v) + ".")
@tpl("ac_rsavg", 1)
def _(R):
    f = R.choice(list(RES)); c, n, k = RES[f]; w = R.randrange(4); o = "oxygen"
    if w == 0: return mc(f"What is the average order of the bonds between {c} and {o} in {ce(f)}? Draw structures in which every atom has an octet.", f"${fr(F(k, n))}$", [f"${x}$" for x in ("1", "2", fr(F(3, 2)) if F(k, n) != F(3, 2) else fr(F(4, 3)))], f"One double and {n - 1} single bond{'s' if n > 2 else ''} are spread over {n} equal places: $\\frac{{{k}}}{{{n}}}$.")
    if w == 1: return mc(f"How many equivalent resonance structures with an octet on every atom can be drawn for {ce(f)}?", str(n), [str(x) for x in (1, 2, 3, 4, 6) if x != n][:3], f"The double bond can be at any of the {n} oxygen atoms.")
    if w == 2: return mc(f"Which statement about the {c}–O bonds in {ce(f)} is true?" if f != "CH3COO^-" else "Which statement about the two C–O bonds in `CH3COO^-` is true?".replace("`CH3COO^-`", ce("CH3COO^-")), f"{'Both' if n == 2 else 'All three'} bonds have the same length, between that of a single and a double bond", ["One bond is shorter than the other" + ("" if n == 2 else "s"), f"{'Both' if n == 2 else 'All three'} bonds are as long as single bonds", "The double bond quickly moves from one atom to another"], "The real structure is an average of the resonance structures. The electrons are spread over all the bonds at the same time.")
    q = charge(f)
    if q == 0 or f == "CH3COO^-" and False: return None
    return mc(f"In {ce(f)} the negative charge is spread evenly over the oxygen atoms. What is the average formal charge of one oxygen atom in the structures with an octet on every atom?", f"$-{fr(F(n - 1, n))}$", [x for x in ("$-1$", "$-2$", "$0$", "$-\\frac{1}{3}$", "$-\\frac{1}{4}$")][:3], f"In each structure {n - 1} of the {n} oxygen atoms ha{'ve' if n > 2 else 's'} the formal charge $-1$, and one has 0.")
@tpl("ac_rslen", 2)
def _(R):
    b, D, L1, L2 = R.choice([("N–O", NOR, 136, 115), ("C–O", COR, 143, 120), ("C–C", CCR, 154, 134)]); f = R.choice([x for x in D if 1 < D[x] < 2]); lo, hi = L2 + 4, L1 - 4; v = R.randint(L2 + 5, L1 - 7) if b != "N–O" else R.randint(121, 128)
    return mc(f"The average length of a single {b} bond is {L1} pm, and that of a double bond is {L2} pm. Which length is expected for the bonds in {ce(f)}?", f"{v} pm", [f"{L1 + R.choice([4, 5, 6, 7])} pm", f"{L2 - R.choice([4, 5, 6, 7])} pm", f"{L2 if R.random() < .5 else L1} pm for one bond and {L1 + 10} pm for another"], f"The bond order is ${fr(D[f])}$, so the length is between the two values, and it is the same for all these bonds.")
@tpl("ac_rswhich", 1)
def _(R):
    yes = ["NO2^-", "NO3^-", "CO3^2-", "SO2", "SO3", "O3", "HCOO^-", "C6H6", "CH3COO^-"]; no = ["CH4", "NH3", "H2O", "CCl4", "NH4^+", "CH2O", "HCN", "C2H4", "C2H6", "N2", "PCl3", "H3O^+", "CH3OH", "C2H2"]; w = R.random() < .6; r, o = (R.choice(yes), R.sample(no, 3)) if w else (R.choice(no), R.sample(yes, 3))
    return mc(f"Which of these species {'needs' if w else 'does **not** need'} resonance structures?", ce(r), [ce(x) for x in o], "Resonance is needed when a double bond can stand in several equal places." if w else f"One Lewis diagram describes {ce(r)} well: there is no other equal place for a double bond.")
cd("ac_rsdeck", 2, [
 ("What does a double-headed arrow between two Lewis diagrams mean?", "Both diagrams together describe one real structure", ["The molecule jumps from one form to the other", "There is a chemical equilibrium", "There are two different substances"], "The real molecule does not change between the forms."),
 ("In what may resonance structures of one molecule differ?", "Only in the places of electrons", ["In the places of atoms", "In the number of atoms", "In the total charge"], "The atoms stay where they are."),
 ("The six carbon–carbon bonds in benzene have the same length, 139 pm. What does this show?", "The electrons are spread over the whole ring", ["All the bonds are single", "All the bonds are double", "Benzene is a mixture of two molecules"], "139 pm is between 154 pm for a single and 134 pm for a double bond."),
 ("The C–O bonds in ethanoate `CH3COO^-` are equal, but in ethanoic acid `CH3COOH` they are different. Why?", "In the acid one oxygen atom is bonded to hydrogen, so the two places are not equal", ["The acid has no double bond", "The ion has more carbon atoms", "The acid is a stronger electrolyte"], "In the ion the two structures are equivalent."),
 ("Spreading a negative charge over several atoms has what effect on an ion?", "It makes the ion more stable", ["It makes the ion less stable", "It makes the ion neutral", "It has no effect"], "That is one reason why `HNO3` is a stronger acid than `HNO2`."),
 ("Which N–O bond is the longest?", "In `NH2OH`", ["In `NO^+`", "In `NO2^-`", "In `NO3^-`"], "It is a single bond, and the others have an order above 1."),
 ("Of two possible structures of one molecule, which one contributes more?", "The one with formal charges closer to zero", ["The one with the greater formal charges", "The one with fewer bonds and no octets", "They always contribute equally"], "If the charges are equal in size, the negative one should be on the more electronegative atom."),
 ("The structures of `N2O` are N≡N–O, N=N=O and N–N≡O. Which one contributes the least?", "N–N≡O", ["N≡N–O", "N=N=O", "All three contribute equally"], "In it the end nitrogen atom has the formal charge −2, and oxygen has +1."),
 ("How many pi bonds are there in one resonance structure of `NO3^-`?", "1", ["0", "2", "3"], "There is one double bond in each structure."),
 ("What is the average bond order in `SO4^2-` if all four bonds are single in the structure with octets?", "1", ["1.5", "2", "1.25"], "All atoms have octets, and there is no double bond to spread."),
])

# ================= 2.4 VSEPR =================
SH = {(2, 0): ("linear", "180°", "sp"), (3, 0): ("trigonal planar", "120°", "sp^2"), (2, 1): ("bent", "a little less than 120°", "sp^2"), (4, 0): ("tetrahedral", "109.5°", "sp^3"), (3, 1): ("trigonal pyramidal", "a little less than 109.5°", "sp^3"), (2, 2): ("bent", "a little less than 109.5°", "sp^3"), (5, 0): ("trigonal bipyramidal", "90° and 120°", ""), (4, 1): ("seesaw", "", ""), (3, 2): ("T-shaped", "", ""), (2, 3): ("linear", "180°", ""), (6, 0): ("octahedral", "90°", ""), (5, 1): ("square pyramidal", "", ""), (4, 2): ("square planar", "90°", "")}
DG = {2: "linear", 3: "trigonal planar", 4: "tetrahedral", 5: "trigonal bipyramidal", 6: "octahedral"}
shp = lambda f: SH[(LI[f]["n"], LI[f]["lp"])]
why = lambda f: f"Around the atom of {LI[f]['c']} there are {LI[f]['n']} atoms and {LI[f]['lp']} lone pair{'' if LI[f]['lp'] == 1 else 's'}: {LI[f]['dom']} electron domains."
@tpl("ac_vsg", 1)
def _(R):
    f = R.choice(list(LW)); i = LI[f]; s = shp(f)[0]; w = R.randrange(3)
    if w == 0: return mc(f"What is the shape of {ce(f)}?", s.capitalize(), [x.capitalize() for x in R.sample([x for x in dict.fromkeys(v[0] for v in SH.values()) if x != s and not (x == DG[i["dom"]] and False)], 3)], why(f) + f" The shape is {s}.")
    if w == 1: d = DG[i["dom"]]; return mc(f"How are the electron domains arranged around the central atom in {ce(f)}?", d.capitalize(), [x.capitalize() for x in DG.values() if x != d][:3], why(f) + " Lone pairs count as domains too.")
    o = [x for x in LW if shp(x)[0] != s]; g = [x for x in LW if shp(x)[0] == s and x != f and (LI[x]["n"], LI[x]["lp"]) == (i["n"], i["lp"])]; return mc(f"Which species has the same shape as {ce(f)}?", ce(R.choice(g)), [ce(x) for x in R.sample(o, 3)], f"{ce(f)} is {s}. " + why(f)) if g else None
@tpl("ac_vsa", 2)
def _(R):
    w = R.randrange(2); f = R.choice([x for x in LW if LI[x]["dom"] <= 4 and (w or x not in ("H2S", "PF3", "PH3", "AsH3", "ClO2^-", "H3O^+"))]); s = shp(f); i = LI[f]; al = ["180°", "120°", "a little less than 120°", "109.5°", "a little less than 109.5°", "90°"]; t = f in ("CH2O", "COCl2", "SO3", "NO3^-", "CO3^2-", "CH3Cl", "CHCl3", "CH2Cl2")
    if w == 0: v = s[1]; return mc(f"Which bond angle is expected in {ce(f)}?", ("About " if t else "") + (v if t else v[0].upper() + v[1:]), [(x[0].upper() + x[1:]) if not t else "About " + x for x in al if x != v and not (t and x.startswith("a"))][:5][::R.choice([1, -1])][:3], why(f) + (" The lone pair pushes the bonds closer together." if i["lp"] else ""))
    h = s[2]; c = lambda x: f"${x}$"; return mc(f"What is the hybridization of the central atom in {ce(f)}?", c(h), [c(x) for x in ("sp", "sp^2", "sp^3", "s^2p") if x != h], why(f) + f" This needs {i['dom']} hybrid orbitals.")
PO = {"CO2": 0, "CS2": 0, "SO2": 1, "O3": 1, "SO3": 0, "NH3": 1, "H2O": 1, "H2S": 1, "PCl3": 1, "PF3": 1, "NF3": 1, "OF2": 1, "SCl2": 1, "CCl4": 0, "SiF4": 0, "CH4": 0, "BF3": 0, "BCl3": 0, "BeCl2": 0, "PF5": 0, "PCl5": 0, "SF6": 0, "SF4": 1, "XeF4": 0, "XeF2": 0, "ClF3": 1, "BrF5": 1, "HCN": 1, "CH2O": 1, "COCl2": 1, "CH3Cl": 1, "CHCl3": 1, "CH2Cl2": 1}
@tpl("ac_vsp", 2)
def _(R):
    p = R.random() < .5; r = R.choice([x for x in PO if PO[x] == p and x not in ("O3",)]); o = R.sample([x for x in PO if PO[x] != p and x != "O3"], 3)
    return mc(f"Which of these molecules is {'polar' if p else 'nonpolar'}?", ce(r), [ce(x) for x in o], f"{ce(r)} is {shp(r)[0]}. " + ("Its bond dipoles do not cancel." if p else "Its bonds are polar, but the dipoles cancel, because the molecule is symmetrical." if r != "CH4" else "Its weak bond dipoles cancel, because the molecule is symmetrical."))
@tpl("ac_vsc", 2)
def _(R):
    ML = [("CH3CH=CH2", ["sp^3", "sp^2", "sp^2"]), ("CH3C#CH", ["sp^3", "sp", "sp"]), ("CH3COOH", ["sp^3", "sp^2"]), ("CH3CHO", ["sp^3", "sp^2"]), ("CH2=CHCH2OH", ["sp^2", "sp^2", "sp^3"]), ("CH3CH2C#N", ["sp^3", "sp^3", "sp"]), ("CH2=C=CH2", ["sp^2", "sp", "sp^2"]), ("CH3COCH3", ["sp^3", "sp^2", "sp^3"]), ("HC#CCH2CH3", ["sp", "sp", "sp^3", "sp^3"]), ("CH3CH2NH2", ["sp^3", "sp^3"]), ("CH2=CHC#N", ["sp^2", "sp^2", "sp"]), ("CH3COOCH3", ["sp^3", "sp^2", "sp^3"])]
    f, h = R.choice(ML); k = R.randrange(len(h)); an_ = {"sp": "180°", "sp^2": "120°", "sp^3": "109.5°"}; od = ["first", "second", "third", "fourth"][k]; w = R.randrange(3); why_ = {"sp": "It has 2 electron domains: two double bonds, or a single and a triple one.", "sp^2": "It has 3 electron domains: a double bond and two single ones.", "sp^3": "It has 4 single bonds, which is 4 electron domains."}[h[k]]
    if w == 0: return mc(f"What is the hybridization of the {od} carbon atom (from the left) in {ce(f)}?", f"${h[k]}$", [f"${x}$" for x in ("sp", "sp^2", "sp^3", "sp^4") if x != h[k]], why_)
    if w == 1: return mc(f"What are the bond angles around the {od} carbon atom (from the left) in {ce(f)}?", "About " + an_[h[k]], ["About " + x for x in ("180°", "120°", "109.5°", "90°") if x != an_[h[k]]], why_)
    v = h.count(h[k]); return mc(f"How many carbon atoms in {ce(f)} have the hybridization ${h[k]}$?", str(v), [str(x) for x in range(5) if x != v][:3], "From left to right: " + ", ".join(f"${x}$" for x in h) + ".")
cd("ac_vsdeck", 1, [
 ("Why is the angle in `H2O` (104.5°) smaller than in `CH4` (109.5°)?", "The lone pairs of oxygen push the bonds closer together", ["Oxygen has fewer electron domains", "The O–H bonds are longer", "Water is a liquid"], "Both have 4 domains. Lone pairs take up more room than shared pairs."),
 ("In which row do the bond angles become smaller from left to right?", "`CH4`, `NH3`, `H2O`", ["`H2O`, `NH3`, `CH4`", "`NH3`, `CH4`, `H2O`", "`H2O`, `CH4`, `NH3`"], "0, 1 and 2 lone pairs."),
 ("`BF3` is flat, and `NF3` is a pyramid. Why?", "Nitrogen has a lone pair, and boron does not", ["Boron is heavier", "Fluorine is less electronegative in `BF3`", "Nitrogen forms double bonds"], "3 domains against 4."),
 ("`CO2` is nonpolar, and `SO2` is polar. Why?", "`CO2` is linear, and `SO2` is bent", ["C–O bonds are nonpolar", "`SO2` is an ionic compound", "`CO2` is heavier"], "In a linear molecule the two dipoles cancel."),
 ("How does a double bond count in VSEPR theory?", "As one electron domain", ["As two electron domains", "As no domain", "As a lone pair"], "Both pairs are in the same direction."),
 ("Which molecule has polar bonds but is nonpolar as a whole?", "`CCl4`", ["`CHCl3`", "`NH3`", "`H2S`"], "The tetrahedron is symmetrical."),
 ("In which molecule are all the atoms in one plane?", "`C2H4`", ["`C2H6`", "`CH4`", "`NH3`"], "Both carbon atoms have 3 electron domains, and the pi bond does not let them turn."),
 ("Why can the two halves of `C2H4` not turn freely around the carbon–carbon bond?", "The turn would break the pi bond", ["The sigma bond would break", "The molecule is too heavy", "The hydrogen atoms attract each other"], "A pi bond needs parallel $p$ orbitals."),
 ("Two lone pairs in an octahedron stand opposite each other. What is the shape of the molecule?", "Square planar", ["Tetrahedral", "Seesaw", "Trigonal bipyramidal"], "An example is `XeF4`."),
])
