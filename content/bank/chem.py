"""Chemistry, part 1: elements, formulas, names, balanced equations. Used by ЕНТ chemistry (Russian and Kazakh), CSCA Chemistry and ESAT.

Molar masses, oxidation numbers, charges and coefficients are always calculated from
the formula. An equation that is not balanced stops the build.
"""
from .core import *
from .phys import n_, m_, ok, an, raz
import math, re
# number, symbol, English, Russian nominative and genitive, Kazakh, relative atomic mass as used at school, electronegativity
_EL = """
1 H hydrogen водород водорода сутек 1 2.2
2 He helium гелий гелия гелий 4 0
3 Li lithium литий лития литий 7 0.98
4 Be beryllium бериллий бериллия бериллий 9 1.57
5 B boron бор бора бор 11 2.04
6 C carbon углерод углерода көміртек 12 2.55
7 N nitrogen азот азота азот 14 3.04
8 O oxygen кислород кислорода оттек 16 3.44
9 F fluorine фтор фтора фтор 19 3.98
10 Ne neon неон неона неон 20 0
11 Na sodium натрий натрия натрий 23 0.93
12 Mg magnesium магний магния магний 24 1.31
13 Al aluminium алюминий алюминия алюминий 27 1.61
14 Si silicon кремний кремния кремний 28 1.9
15 P phosphorus фосфор фосфора фосфор 31 2.19
16 S sulfur сера серы күкірт 32 2.58
17 Cl chlorine хлор хлора хлор 35.5 3.16
18 Ar argon аргон аргона аргон 40 0
19 K potassium калий калия калий 39 0.82
20 Ca calcium кальций кальция кальций 40 1.0
21 Sc scandium скандий скандия скандий 45 1.36
22 Ti titanium титан титана титан 48 1.54
23 V vanadium ванадий ванадия ванадий 51 1.63
24 Cr chromium хром хрома хром 52 1.66
25 Mn manganese марганец марганца марганец 55 1.55
26 Fe iron железо железа темір 56 1.83
27 Co cobalt кобальт кобальта кобальт 59 1.88
28 Ni nickel никель никеля никель 59 1.91
29 Cu copper медь меди мыс 64 1.9
30 Zn zinc цинк цинка мырыш 65 1.65
31 Ga gallium галлий галлия галлий 70 1.81
32 Ge germanium германий германия германий 73 2.01
33 As arsenic мышьяк мышьяка күшән 75 2.18
34 Se selenium селен селена селен 79 2.55
35 Br bromine бром брома бром 80 2.96
36 Kr krypton криптон криптона криптон 84 0
47 Ag silver серебро серебра күміс 108 1.93
50 Sn tin олово олова қалайы 119 1.96
53 I iodine йод йода йод 127 2.66
56 Ba barium барий бария барий 137 0.89
79 Au gold золото золота алтын 197 2.54
80 Hg mercury ртуть ртути сынап 201 2.0
82 Pb lead свинец свинца қорғасын 207 2.33
"""
class El:
    def __init__(s, z, sym, en, ru, rug, kk, a, x): s.z, s.sym, s.a, s.x = int(z), sym, F(a), float(x); s.name = L(en, ru, kk); s.gen = L(en, rug, kk); s.en, s.ru, s.rug, s.kk = en, ru, rug, kk
EL = {x.split()[1]: El(*x.split()) for x in _EL.strip().splitlines()}
BYZ = {e.z: e for e in EL.values()}
AR = {k: e.a for k, e in EL.items()}
NOBLE = [2, 10, 18, 36]
def period(z): return sum(z > k for k in (2, 10, 18, 36, 54, 86)) + 1
def maingroup(z):
    """Number of outer electrons of a main-group element, or None for a transition metal. Helium counts as a noble gas."""
    if z == 1: return 1
    if z == 2: return 8
    for a in (2, 10):
        if a < z <= a + 8: return z - a
    for a in (18, 36):
        if z in (a + 1, a + 2): return z - a
        if a + 13 <= z <= a + 18: return z - a - 10
    return {56: 2, 82: 4}.get(z)
ORDER = [(1, "s", 2), (2, "s", 2), (2, "p", 6), (3, "s", 2), (3, "p", 6), (4, "s", 2), (3, "d", 10), (4, "p", 6)]
def config(z):
    """Ground state for z up to 36; chromium and copper take one electron from 4s."""
    out = []
    for n, l, k in ORDER:
        if z <= 0: break
        t = min(k, z); out.append((n, l, t)); z -= t
    if sum(k for *_, k in out) in (24, 29): out = [(n, l, k - 1 if (n, l) == (4, "s") else k + 1 if (n, l) == (3, "d") else k) for n, l, k in out]
    return sorted(out, key=lambda x: (x[0], "spd".index(x[1])))
def shells(z):
    out = {}
    for n, l, k in config(z): out[n] = out.get(n, 0) + k
    return [out[n] for n in sorted(out)]
def cf(c): return "$" + r"\,".join(f"{n}{l}^{k}" if k < 10 else f"{n}{l}^{{{k}}}" for n, l, k in c) + "$"
def unpaired(c): return sum(k if k <= {"s": 1, "p": 3, "d": 5}[l] else {"s": 2, "p": 6, "d": 10}[l] - k for _, l, k in c)

# ---- formulas ----
def parse(f):
    """Atoms of a formula: brackets, a charge after ^ and a hydrate after * are understood."""
    f = f.split("^")[0]; tot = {}
    for part in f.split("*"):
        m = re.match(r"\d+", part); k0 = int(m[0]) if m else 1; part = part[len(m[0]) if m else 0:]; st = [{}]
        for t, n in re.findall(r"([A-Z][a-z]?|\(|\)|\[|\])(\d*)", part):
            if t in "([": st.append({})
            elif t in ")]":
                top = st.pop()
                for e, c in top.items(): st[-1][e] = st[-1].get(e, 0) + c * int(n or 1)
            else: st[-1][t] = st[-1].get(t, 0) + int(n or 1)
        for e, c in st[0].items(): tot[e] = tot.get(e, 0) + c * k0
    return tot
def charge(f):
    if "^" not in f: return 0
    c = f.split("^")[1]; return int(c[:-1] or 1) * (1 if c[-1] == "+" else -1)
def M(f): return sum(AR[e] * n for e, n in parse(f).items())
def tx(f):
    """Formula as LaTeX without dollars: Al2(SO4)3, SO4^2-, CuSO4*5H2O, CH2=CH2."""
    m = re.match(r"^(\d+)(?=[A-Z(\[])", f); k = m[1] if m else ""; f = f[len(k):]; b, _, c = f.partition("^")
    b = b.replace("*", r"{\cdot}").replace("-", "{-}").replace("=", "{=}").replace("#", r"{\equiv}")
    b = re.sub(r"(?<=[A-Za-z)\]])(\d+)", lambda m: f"_{{{m[1]}}}" if len(m[1]) > 1 else f"_{m[1]}", b)
    return k + b + (f"^{{{c}}}" if c else "")
def ce(f): return rf"$\mathrm{{{tx(f)}}}$"
class Rx:
    """An equation such as "2H2 + O2 -> 2H2O" or "N2 + 3H2 <-> 2NH3". The balance of atoms and charges is checked."""
    def __init__(s, text, check=True):
        s.text = text; s.rev = "<->" in text; a, b = re.split(r"\s*<?->\s*", text)
        side = lambda t: [(int(m[1] or 1), m[2]) for m in (re.match(r"^(\d*)(.+)$", x.strip()) for x in re.split(r" \+ ", t))]
        s.l, s.r = side(a), side(b)
        if check:
            cnt = lambda q: {e: sum(k * parse(f).get(e, 0) for k, f in q) for e in {e for _, f in q for e in parse(f)}}
            assert cnt(s.l) == cnt(s.r), ("not balanced", text, cnt(s.l), cnt(s.r)); ch = lambda q: sum(k * charge(f) for k, f in q); assert ch(s.l) == ch(s.r), ("charge", text)
    def k(s, f): return next(k for k, g in s.l + s.r if g == f)
    def sum(s): return sum(k for k, _ in s.l + s.r)
    def tex(s, hide=False):
        t = lambda q: " + ".join((str(k) if k > 1 and not hide else "") + tx(f) for k, f in q); return rf"$\mathrm{{{t(s.l)} {chr(92)}{'rightleftarrows' if s.rev else 'rightarrow'} {t(s.r)}}}$"
    def left(s): return rf"$\mathrm{{{' + '.join(tx(f) for _, f in s.l)}}}$"
def ar(*fs):
    """"Use these relative atomic masses" for the elements of the formulas."""
    es = sorted({e for f in fs for e in parse(f)}, key=lambda e: EL[e].z); t = ", ".join(rf"$A_r(\mathrm{{{e}}}) = {n_(AR[e])}$" for e in es)
    return L(f" Use {t}.", f" Примите {t}.", f" {t} деп алыңыз.")
def msum(f): return " + ".join((f"{n} \\cdot " if n > 1 else "") + n_(AR[e]) for e, n in parse(f).items())
def Mw(f):
    """The molar mass written out: M(H2O) = 2 · 1 + 16 = 18."""
    p = parse(f); return rf"$M(\mathrm{{{tx(f)}}}) = {msum(f) + ' = ' if len(p) > 1 or max(p.values()) > 1 else ''}{n_(M(f))}$"
g_, mol_, l_, gmol = L(" g", " г", " г"), L(" mol", " моль", " моль"), L(" L", " л", " л"), L(" g/mol", " г/моль", " г/моль")
ml_, pc_, kj_, cM = L(" mL", " мл", " мл"), L("%", " %", " %"), L(" kJ", " кДж", " кДж"), L(" mol/L", " моль/л", " моль/л")
STP = L(" The molar volume of a gas is 22.4 L/mol.", " Объёмы измерены при нормальных условиях, $V_m = 22.4$ л/моль.", " Көлемдер қалыпты жағдайда өлшенген, $V_m = 22.4$ л/моль.")

# ---- ions and salts ----
CAT = {"Na": (1, L("sodium", "натрия", "натрий")), "K": (1, L("potassium", "калия", "калий")), "Li": (1, L("lithium", "лития", "литий")), "Ag": (1, L("silver", "серебра", "күміс")), "NH4": (1, L("ammonium", "аммония", "аммоний")),
 "Mg": (2, L("magnesium", "магния", "магний")), "Ca": (2, L("calcium", "кальция", "кальций")), "Ba": (2, L("barium", "бария", "барий")), "Zn": (2, L("zinc", "цинка", "мырыш")), "Cu": (2, L("copper(II)", "меди (II)", "мыс (II)")), "Fe": (2, L("iron(II)", "железа (II)", "темір (II)")), "Pb": (2, L("lead(II)", "свинца (II)", "қорғасын (II)")), "Mn": (2, L("manganese(II)", "марганца (II)", "марганец (II)")), "Ni": (2, L("nickel(II)", "никеля (II)", "никель (II)")),
 "Al": (3, L("aluminium", "алюминия", "алюминий")), "Fe3": (3, L("iron(III)", "железа (III)", "темір (III)")), "Cr": (3, L("chromium(III)", "хрома (III)", "хром (III)"))}
ANI = {"Cl": (1, L("chloride", "хлорид", "хлориді")), "Br": (1, L("bromide", "бромид", "бромиді")), "I": (1, L("iodide", "йодид", "йодиді")), "F": (1, L("fluoride", "фторид", "фториді")), "OH": (1, L("hydroxide", "гидроксид", "гидроксиді")), "NO3": (1, L("nitrate", "нитрат", "нитраты")), "NO2": (1, L("nitrite", "нитрит", "нитриті")), "HCO3": (1, L("hydrogencarbonate", "гидрокарбонат", "гидрокарбонаты")),
 "SO4": (2, L("sulfate", "сульфат", "сульфаты")), "SO3": (2, L("sulfite", "сульфит", "сульфиті")), "S": (2, L("sulfide", "сульфид", "сульфиді")), "CO3": (2, L("carbonate", "карбонат", "карбонаты")), "SiO3": (2, L("silicate", "силикат", "силикаты")), "O": (2, L("oxide", "оксид", "оксиді")), "PO4": (3, L("phosphate", "фосфат", "фосфаты")), "CH3COO": (1, L("acetate", "ацетат", "ацетаты"))}
def salt(c, a, counts=None):
    """Formula of a compound from its two ions; `counts` forces other (wrong) numbers of ions."""
    p, q = CAT[c][0], ANI[a][0]; d = math.gcd(p, q); i, j = counts or (q // d, p // d); cs = "Fe" if c == "Fe3" else c
    b = lambda s, n: s if n == 1 else f"({s}){n}" if len(re.findall("[A-Z]", s)) > 1 or s[-1].isdigit() else f"{s}{n}"
    return b(a, j) + b(cs, i) if a == "CH3COO" else b(cs, i) + b(a, j)
def sname(c, a):
    x, y = CAT[c][1].v, ANI[a][1].v; return L(f"{x[0]} {y[0]}", f"{y[1]} {x[1]}", f"{x[2]} {y[2]}")
def ion(s, n): return f"{s}^{'' if abs(n) == 1 else abs(n)}{'+' if n > 0 else '-'}"
def cion(c): return ion("Fe" if c == "Fe3" else c, CAT[c][0])
def aion(a): return ion(a, -ANI[a][0])
def sol(c, a):
    """s: dissolves, i: does not, m: a little, None: does not exist in water or is decomposed by it."""
    if c in ("Na", "K", "NH4") or c == "Li" and a not in ("PO4", "F", "CO3"): return None if (c, a) in (("NH4", "OH"), ("NH4", "O")) or a == "O" else "s"
    if a in ("NO3", "CH3COO"): return "s" if (c, a) not in (("Fe3", "CH3COO"), ("Al", "CH3COO"), ("Cr", "CH3COO")) else None
    if a in ("Cl", "Br", "I"): return None if a == "I" and c in ("Cu", "Fe3") else "i" if c == "Ag" else ("i" if a == "I" else "m") if c == "Pb" else "s"
    if a == "SO4": return "i" if c in ("Ba", "Pb") else "m" if c in ("Ca", "Ag") else "s"
    if a == "OH": return {"Ba": "s", "Ca": "m", "Ag": None, "Li": "s"}.get(c, "i")
    if a == "CO3": return None if c in ("Al", "Fe3", "Cr", "Cu", "Ni", "Li") else "i"
    if a == "PO4": return "i"
    if a == "S": return None if c in ("Al", "Fe3", "Cr", "Mg", "Ca", "Ba") else "i"
    return None
SALTS = [(c, a) for c in CAT for a in ANI if sol(c, a) == "s" and a != "OH"]
def table(t):
    out = {}
    for x in t.strip().splitlines(): f, en, ru, kk = [y.strip() for y in x.split("|")]; out[f] = L(en, ru, kk)
    return out
OXD = table("""
Na2O | sodium oxide | оксид натрия | натрий оксиді
K2O | potassium oxide | оксид калия | калий оксиді
Li2O | lithium oxide | оксид лития | литий оксиді
CaO | calcium oxide | оксид кальция | кальций оксиді
MgO | magnesium oxide | оксид магния | магний оксиді
BaO | barium oxide | оксид бария | барий оксиді
CuO | copper(II) oxide | оксид меди (II) | мыс (II) оксиді
FeO | iron(II) oxide | оксид железа (II) | темір (II) оксиді
Fe2O3 | iron(III) oxide | оксид железа (III) | темір (III) оксиді
Al2O3 | aluminium oxide | оксид алюминия | алюминий оксиді
ZnO | zinc oxide | оксид цинка | мырыш оксиді
Cr2O3 | chromium(III) oxide | оксид хрома (III) | хром (III) оксиді
CrO3 | chromium(VI) oxide | оксид хрома (VI) | хром (VI) оксиді
Mn2O7 | manganese(VII) oxide | оксид марганца (VII) | марганец (VII) оксиді
CO | carbon monoxide | оксид углерода (II) | көміртек (II) оксиді
CO2 | carbon dioxide | оксид углерода (IV) | көміртек (IV) оксиді
SO2 | sulfur dioxide | оксид серы (IV) | күкірт (IV) оксиді
SO3 | sulfur trioxide | оксид серы (VI) | күкірт (VI) оксиді
NO | nitrogen monoxide | оксид азота (II) | азот (II) оксиді
NO2 | nitrogen dioxide | оксид азота (IV) | азот (IV) оксиді
N2O | dinitrogen monoxide | оксид азота (I) | азот (I) оксиді
N2O3 | dinitrogen trioxide | оксид азота (III) | азот (III) оксиді
N2O5 | dinitrogen pentoxide | оксид азота (V) | азот (V) оксиді
P2O5 | phosphorus(V) oxide | оксид фосфора (V) | фосфор (V) оксиді
SiO2 | silicon dioxide | оксид кремния (IV) | кремний (IV) оксиді
Cl2O7 | chlorine(VII) oxide | оксид хлора (VII) | хлор (VII) оксиді
""")
OXT = {"base": "Na2O K2O Li2O CaO MgO BaO CuO FeO".split(), "amph": "Al2O3 ZnO Cr2O3".split(), "acid": "CO2 SO2 SO3 N2O3 N2O5 P2O5 SiO2 Cl2O7 CrO3 Mn2O7".split(), "neut": "CO NO N2O".split()}
ACD = table("""
HCl | hydrochloric acid | соляная кислота | тұз қышқылы
HBr | hydrobromic acid | бромоводородная кислота | бромсутек қышқылы
HI | hydroiodic acid | йодоводородная кислота | йодсутек қышқылы
HF | hydrofluoric acid | плавиковая кислота | фторсутек қышқылы
H2S | hydrosulfuric acid | сероводородная кислота | күкіртсутек қышқылы
H2SO4 | sulfuric acid | серная кислота | күкірт қышқылы
H2SO3 | sulfurous acid | сернистая кислота | күкіртті қышқыл
HNO3 | nitric acid | азотная кислота | азот қышқылы
HNO2 | nitrous acid | азотистая кислота | азотты қышқыл
H3PO4 | phosphoric acid | фосфорная кислота | фосфор қышқылы
H2CO3 | carbonic acid | угольная кислота | көмір қышқылы
H2SiO3 | silicic acid | кремниевая кислота | кремний қышқылы
""")
ACN = {"HCl": "Cl", "HBr": "Br", "HI": "I", "HF": "F", "H2S": "S", "H2SO4": "SO4", "H2SO3": "SO3", "HNO3": "NO3", "HNO2": "NO2", "H3PO4": "PO4", "H2CO3": "CO3", "H2SiO3": "SiO3"}
GASN = table("""
H2 | hydrogen | водород | сутек
O2 | oxygen | кислород | оттек
N2 | nitrogen | азот | азот
Cl2 | chlorine | хлор | хлор
CO2 | carbon dioxide | углекислый газ | көмірқышқыл газы
CO | carbon monoxide | угарный газ | иіс газы
NH3 | ammonia | аммиак | аммиак
CH4 | methane | метан | метан
SO2 | sulfur dioxide | сернистый газ | күкіртті газ
H2S | hydrogen sulfide | сероводород | күкіртсутек
C2H4 | ethene | этилен | этилен
C2H2 | ethyne | ацетилен | ацетилен
C2H6 | ethane | этан | этан
C3H8 | propane | пропан | пропан
NO | nitrogen monoxide | оксид азота (II) | азот (II) оксиді
""")
def alls(): return {**OXD, **ACD, **{salt(c, a): sname(c, a) for c, a in SALTS}}

# ---- oxidation numbers ----
GR = {**{e: 1 for e in "Li Na K Ag".split()}, **{e: 2 for e in "Be Mg Ca Ba Zn".split()}, "Al": 3, "F": -1}
def oxn(f, e):
    """Oxidation number of e, when all other elements have only one usual value."""
    p, q = parse(f), charge(f); rest = 0
    if len(p) == 1: return F(q, p[e])
    for x, n in p.items():
        if x == e: continue
        if x in GR: rest += GR[x] * n
        elif x == "H": rest += n * (1 if any(EL[y].x > 2.2 for y in p if y != "H") or "P" in p else -1)
        elif x == "O": rest += -2 * n
        elif x in ("Cl", "Br", "I", "S") and "O" not in p: rest += {"S": -2}.get(x, -1) * n
        else: raise ValueError((f, x))
    return F(q - rest, p[e])
def sgn(v): v = F(v); return f"${'+' if v > 0 else ''}{fr(v)}$"

# ---- facts ----
CODE = [False]
def chem(s):
    """`H2SO4` in backquotes becomes a formula, `2H2 + O2 -> 2H2O` an equation (and its balance is checked)."""
    if CODE[0]: return s   # in informatics backquotes mean program code
    return re.sub(r"`([^`]+)`", lambda m: Rx(m[1]).tex() if "->" in m[1] else ce(m[1]), s)
def T3(en, ru, kk): return L(chem(en), chem(ru), chem(kk))
DECKS = {}
def deck(name, level, text):
    """Facts from a small table. A question takes three lines (English, Russian, Kazakh), each with four parts:
    question | right answer | wrong ;; wrong ;; wrong | explanation."""
    rows = [x.strip() for x in text.strip().splitlines() if x.strip()]; assert len(rows) % 3 == 0, (name, len(rows)); items = []
    for i in range(0, len(rows), 3):
        ls = [[y.strip() for y in r.split("|")] for r in rows[i:i + 3]]; assert all(len(x) == 4 for x in ls), (name, [len(x) for x in ls], rows[i][:80]); ws = [[z.strip() for z in x[2].split(";;")] for x in ls]
        assert len({len(x) for x in ws}) == 1 and len(ws[0]) >= 3, (name, rows[i][:80], ws)
        items.append((T3(*[x[0] for x in ls]), T3(*[x[1] for x in ls]), [T3(*[w[j] for w in ws]) for j in range(len(ws[0]))], T3(*[x[3] for x in ls])))
    DECKS[name] = items
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(items)); q = items[i]; return mc(q[0], q[1], R.sample(q[2], 3), q[3], key=f"{name}{i}")
def truth(name, level, rows):
    """"Which statement is true / false?" from true (+) and false (-) statements about one subject, three lines each."""
    ts = [x.strip() for x in rows.strip().splitlines() if x.strip()]; assert len(ts) % 3 == 0, (name, len(ts)); tr, fa = [], []
    for i in range(0, len(ts), 3):
        assert ts[i][0] in "+-", (name, ts[i]); (tr if ts[i][0] == "+" else fa).append(T3(*[x.lstrip("+- ") for x in ts[i:i + 3]]))
    assert len(tr) >= 3 and len(fa) >= 3, name
    @tpl(name, level)
    def _(R):
        if R.random() < .5: return mc(L("Which statement is **false**?", "Какое утверждение **неверно**?", "Қай тұжырым **қате**?"), R.choice(fa), R.sample(tr, 3), L("The other three statements are true.", "Остальные три утверждения верны.", "Қалған үш тұжырым дұрыс."))
        return mc(L("Which statement is **true**?", "Какое утверждение **верно**?", "Қай тұжырым **дұрыс**?"), R.choice(tr), R.sample(fa, 3), L("Each of the other three statements contains a mistake.", "В каждом из остальных трёх утверждений есть ошибка.", "Қалған үш тұжырымның әрқайсысында қате бар."))
