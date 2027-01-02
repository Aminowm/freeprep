"""Chemistry, part 9: AP Chemistry, units 7-8 (equilibrium, acids and bases). English only."""
from .core import *
from .phys import n_, m_, ok, an, U
from .chem import *
from .chem_ap import *
from .chem_ap2 import f_, br, sci
from .chem_ap3 import rn
import math, re
L10 = math.log10
def ph(R, stem, v, wrong, why, **kw):
    """A pH with two decimals."""
    out = []
    for x in list(wrong) + [14 - v, v + 1, v - 1, v + 2, v + .5, v - .5]:
        if x is not None and -.5 <= x <= 14.5 and all(abs(round(x, 2) - round(y, 2)) >= .1 for y in [v] + out): out.append(x)
        if len(out) == 3: break
    return mc(stem, f"{v:.2f}", [f"{x:.2f}" for x in out], why, **kw)
def eqt(t):
    """An equation with states as two lists of (coefficient, formula, state)."""
    one = lambda x: (lambda m: (int(m[1] or 1), m[2], m[3]))(re.fullmatch(r"(\d*)(\S+?)\((g|l|s|aq)\)", x.strip())); return [[one(x) for x in re.split(r" \+ ", p)] for p in re.split(r"\s*<?->\s*", t)]
def side(q, kind, pw=True, sm=False):
    a = [(rf"(P_{{\mathrm{{{tx(f)}}}}})" if kind == "p" else rf"[\mathrm{{{tx(f)}}}]") + (f"^{k}" if k > 1 and pw else "") for k, f in q]; return (" + " if sm else "").join(a) or "1"
def kx(l, r, kind, pw=True, sm=False):
    a, b = side(r, kind, pw, sm), side(l, kind, pw, sm); return rf"$K_{kind} = {a if b == '1' else rf'\frac{{{a}}}{{{b}}}'}$"
# ================= 7.1 equilibrium constant =================
EQG = ["N2(g) + 3H2(g) <-> 2NH3(g)", "2SO2(g) + O2(g) <-> 2SO3(g)", "N2O4(g) <-> 2NO2(g)", "H2(g) + I2(g) <-> 2HI(g)", "PCl5(g) <-> PCl3(g) + Cl2(g)", "CO(g) + H2O(g) <-> CO2(g) + H2(g)", "CO(g) + 2H2(g) <-> CH3OH(g)", "2NO(g) + O2(g) <-> 2NO2(g)", "CH4(g) + H2O(g) <-> CO(g) + 3H2(g)", "4NH3(g) + 5O2(g) <-> 4NO(g) + 6H2O(g)", "2H2S(g) <-> 2H2(g) + S2(g)", "2NOCl(g) <-> 2NO(g) + Cl2(g)"]
EQS_ = ["CaCO3(s) <-> CaO(s) + CO2(g)", "C(s) + H2O(g) <-> CO(g) + H2(g)", "NH4HS(s) <-> NH3(g) + H2S(g)", "Fe2O3(s) + 3CO(g) <-> 2Fe(s) + 3CO2(g)", "C(s) + CO2(g) <-> 2CO(g)", "3Fe(s) + 4H2O(g) <-> Fe3O4(s) + 4H2(g)", "2NaHCO3(s) <-> Na2CO3(s) + CO2(g) + H2O(g)", "Ni(s) + 4CO(g) <-> NiC4O4(g)", "SnO2(s) + 2H2(g) <-> Sn(s) + 2H2O(g)", "2Ag2O(s) <-> 4Ag(s) + O2(g)"]
EQA = ["NH3(aq) + H2O(l) <-> NH4^+(aq) + OH^-(aq)", "Fe^3+(aq) + SCN^-(aq) <-> FeSCN^2+(aq)", "HF(aq) + H2O(l) <-> H3O^+(aq) + F^-(aq)", "Cu(s) + 2Ag^+(aq) <-> Cu^2+(aq) + 2Ag(s)", "PbI2(s) <-> Pb^2+(aq) + 2I^-(aq)", "Ag^+(aq) + 2NH3(aq) <-> AgN2H6^+(aq)", "2CrO4^2-(aq) + 2H^+(aq) <-> Cr2O7^2-(aq) + H2O(l)", "I2(aq) + I^-(aq) <-> I3^-(aq)", "Zn(s) + Cu^2+(aq) <-> Zn^2+(aq) + Cu(s)", "CO3^2-(aq) + H2O(l) <-> HCO3^-(aq) + OH^-(aq)"]
EQA = [x for x in EQA if "AgN2H6" not in x]; EQS_ = [x for x in EQS_ if "NiC4" not in x]
@tpl("ag_kexp", 1)
def _(R):
    w = R.randrange(4); t = R.choice([EQG, EQS_, EQS_, EQA][w]); l, r = eqt(t); kind = "c" if w == 3 or R.random() < .4 else "p"; keep = lambda q: [(k, f) for k, f, s in q if s in ("g", "aq")]; al = lambda q: [(k, f) for k, f, s in q]; L_, P_ = keep(l), keep(r); g = kx(L_, P_, kind); pure = len(L_) + len(P_) < len(l) + len(r)
    o = [kx(P_, L_, kind)] + ([kx(al(l), al(r), kind), kx(al(r), al(l), kind)] if pure else []) + [kx(L_, P_, kind, False), kx(L_, P_, kind, True, True), kx(P_, L_, kind, False)]; o = [x for x in dict.fromkeys(o) if x != g]
    return mc(f"Which expression is the equilibrium constant $K_{kind}$ of the reaction {rs(t)}?", g, o[:3], "Products stand above, reactants below, and the coefficients become powers." + (" Pure solids and liquids are left out." if pure else "")) if len(o) >= 3 else None
@tpl("ag_kmod", 2)
def _(R):
    t = R.choice(EQG + EQS_[:3]); l, r = eqt(t); K = R.choice([F(4), F(9), F(16), F(25), F(1, 4), F(1, 100), F(4, 100), F(100), F(1, 25), F(64), F(1, 16), F(36), F(81), F(400)]); k = R.choice([-1, 2, -2, F(1, 2), F(-1, 2)]); v = {-1: 1 / K, 2: K ** 2, -2: 1 / K ** 2}.get(k) or (F(math.isqrt(K.numerator), math.isqrt(K.denominator)) if k > 0 else F(math.isqrt(K.denominator), math.isqrt(K.numerator)))
    fx = lambda c: "" if c == 1 else str(c) if F(c).denominator == 1 else rf"\frac{{{F(c).numerator}}}{{{F(c).denominator}}}"; a, b = (l, r) if k > 0 else (r, l); s = lambda q: " + ".join(fx(abs(k) * c) + tx(f) + f"({z})" for c, f, z in q)
    o = [x for x in [K * 2, K / 2, 1 / K, K ** 2, 1 / K ** 2, -K, K] if x > 0]
    return an(R, f"The equilibrium constant of the reaction {rs(t)} is {n_(K)}. What is the equilibrium constant of the reaction $\\mathrm{{{s(a)} \\rightleftarrows {s(b)}}}$ at the same temperature?", sf(v), [sf(x) for x in o], f"The equation is {'reversed' if k < 0 else ''}{' and ' if k in (-2, F(-1, 2)) else ''}{'' if k == -1 else 'multiplied by 2' if abs(k) == 2 else 'divided by 2'}. " + ("A reversed equation has the constant $\\frac{1}{K}$. " if k < 0 else "") + ("" if k == -1 else "A multiplied equation has $K$ to the same power. ") + f"The result is ${sci(v)}$.")
@tpl("ag_kcomb", 2)
def _(R):
    a, b = [R.choice([2, 3, 4, 5, 6, 8, 10, 20, 50, F(1, 2), F(1, 5), F(1, 10), F(1, 4), F(1, 100), F(3, 10)]) for _ in "ab"]; X = R.choice([("A", "B", "C"), ("X", "Y", "Z"), ("P", "Q", "R")]); w = R.randrange(2); ar_ = lambda p, q: rf"$\mathrm{{{p} \rightleftarrows {q}}}$"
    if a == b or a * b == 1: return None
    if w == 0: return an(R, f"The reaction {ar_(X[0], X[1])} has $K_1$ = {n_(a)}, and {ar_(X[1], X[2])} has $K_2$ = {n_(b)}. What is $K$ of {ar_(X[0], X[2])}?", sf(F(a) * b), [F(a) + b, F(a) / b, F(b) / a, 1 / (F(a) * b)], f"When equations are added, their constants are multiplied: ${n_(a)} \\cdot {n_(b)} = {n_(sf(F(a) * b))}$.")
    return an(R, f"The reaction {ar_(X[0], X[1])} has $K_1$ = {n_(a)}, and {ar_(X[0], X[2])} has $K_2$ = {n_(b)}. What is $K$ of {ar_(X[1], X[2])}?", sf(F(b) / a), [sf(F(a) * b), sf(F(a) / b), abs(F(b) - a)], f"Reverse the first equation ($\\frac{{1}}{{K_1}}$) and add the second one: $\\frac{{{n_(b)}}}{{{n_(a)}}} \\approx {n_(sf(F(b) / a))}$.")
ICE = ["N2O4 <-> 2NO2", "PCl5 <-> PCl3 + Cl2", "2HI <-> H2 + I2", "H2 + I2 <-> 2HI", "CO + H2O <-> CO2 + H2", "N2 + 3H2 <-> 2NH3", "2SO3 <-> 2SO2 + O2", "2NOCl <-> 2NO + Cl2", "COCl2 <-> CO + Cl2", "CO + Cl2 <-> COCl2", "2NH3 <-> N2 + 3H2", "N2 + O2 <-> 2NO", "CO + 2H2 <-> CH3OH"]
@tpl("ag_ice", 3)
def _(R):
    r = Rx(R.choice(ICE)); x = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(1, 20), F(3, 20), F(1, 4)]); st = {f: k * x + R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(4, 5), 1]) for k, f in r.l}; e = {f: st[f] - k * x for k, f in r.l}; e.update({f: k * x for k, f in r.r}); v = F(1)
    for k, f in r.r: v *= e[f] ** k
    for k, f in r.l: v /= e[f] ** k
    kp, p = R.choice(r.r); u, kl = R.choice([(f, k) for k, f in r.l]); pw = lambda q: r" \cdot ".join((f"({n_(e[f])})^{k}" if k > 1 else n_(e[f])) for k, f in q); nv = F(1)
    for k, f in r.r: nv *= e[f]
    for k, f in r.l: nv /= e[f]
    w = R.randrange(3); base = f"At the start a container holds {' and '.join(f'{n_(st[f])} M {f_(f)}' for _, f in r.l)} and no products. At equilibrium {br(p)} = {n_(e[p])} M. The reaction is {r.tex()}. "; line = f"The change of the concentrations is in the ratio of the coefficients, with $x = \\frac{{{n_(e[p])}}}{{{kp}}} = {n_(x)}$. "
    if w == 0: return an(R, base + f"What is the equilibrium concentration of {f_(u)}?", e[u], [st[u] - x if kl > 1 else st[u] - e[p] if kp > 1 else st[u], kl * x, st[u], st[u] - 2 * kl * x], line + f"{br(u)} $= {n_(st[u])} - {n_(kl * x)} = {n_(e[u])}$ M.", MO) if ok(e[u]) else None
    return ax(R, base + "What is $K_c$?", v, [1 / v, nv if nv != v else v * 2, v * 4, v / 2], line + "At equilibrium: " + ", ".join(f"{br(f)} $= {n_(e[f])}$ M" for f in e) + rf". $K_c = \frac{{{pw(r.r)}}}{{{pw(r.l)}}} \approx {sci(v)}$.") if 1e-5 < v < 1e5 else None
@tpl("ag_icesq", 3)
def _(R):
    h = R.random() < .5; s = R.choice([2, 3, 8, 6, 18] if h else [1, 3, 4, 9, F(1, 4), F(1, 3), F(1, 9), F(3, 2), F(2, 3)]); t = R.choice(["H2 + I2 <-> 2HI", "H2 + Br2 <-> 2HBr", "N2 + O2 <-> 2NO"] if h else ["CO + H2O <-> CO2 + H2", "CO2 + H2 <-> CO + H2O", "SO2 + NO2 <-> SO3 + NO", "NO2 + CO <-> NO + CO2"]); r = Rx(t); a = R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), 1, 2, 3, 4, 5]); x = F(a) * s / (2 + s) if h else F(a) * s / (1 + s); K = F(s) ** 2; (_, p), (_, q) = r.l; z = r.r[0][1]
    Kt = n_(K) if ok(K) else rf"\frac{{{K.numerator}}}{{{K.denominator}}}"; eqn = rf"\frac{{{'2' if h else ''}x}}{{{n_(a)} - x}} = \sqrt{{K}} = {fr(F(s))}"; st = f"The equilibrium constant of the reaction {r.tex()} is ${Kt}$. At the start {n_(a)} M of {f_(p)} and {n_(a)} M of {f_(q)} are in the container. "; w = R.randrange(2); v = (2 * x if h else x) if w else F(a) - x
    return an(R, st + f"What is the equilibrium concentration of {f_(z if w else p)}?", v, [F(a) - v if w and not h else x, F(a), F(a) / 2, 2 * x, v * 2], f"Both sides are perfect squares: ${eqn}$, so $x = {n_(x)}$ and the concentration is {n_(v)} M.", MO) if ok(x) and ok(v) else None
@tpl("ag_qk", 2)
def _(R):
    r = Rx(R.choice(ICE)); c = {f: R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1, 2, F(1, 20)]) for _, f in r.l + r.r}; q = F(1)
    for k, f in r.r: q *= F(c[f]) ** k
    for k, f in r.l: q /= F(c[f]) ** k
    if not 1e-4 < q < 1e4: return None
    s = R.choice([-1, 1, 1, -1, 0]); K = sf(q) if s == 0 and ok(q) else sf(q * R.choice([4, 5, 10, 20, 50]), 2) if s > 0 else sf(q / R.choice([4, 5, 10, 20, 50]), 2)
    if s == 0 and not ok(q): return None
    T_ = {1: "$Q < K$, and the reaction goes to the right", -1: "$Q > K$, and the reaction goes to the left", 0: "$Q = K$, and the system is at equilibrium"}; o = [T_[z] for z in T_ if z != s] + [{1: "$Q < K$, and the reaction goes to the left", -1: "$Q > K$, and the reaction goes to the right", 0: "$Q = K$, and the reaction goes to the right"}[s]]
    pw = lambda q_: r" \cdot ".join((f"({n_(c[f])})^{k}" if k > 1 else n_(c[f])) for k, f in q_)
    return mc(f"The reaction {r.tex()} has $K_c = {sci(K)}$. At a moment the concentrations are {', '.join(f'{br(f)} $= {n_(c[f])}$ M' for f in c)}. What is true at this moment?", T_[s], o, rf"$Q = \frac{{{pw(r.r)}}}{{{pw(r.l)}}} {'=' if ok(q) else chr(92) + 'approx'} {sci(q)}$. " + {1: "It is smaller than $K$, so more products form.", -1: "It is greater than $K$, so more reactants form.", 0: "It is equal to $K$."}[s])
@tpl("ag_kpp", 2)
def _(R):
    r = Rx(R.choice(ICE + ["CO + Cl2 <-> COCl2"])); c = {f: R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1, 2, 3, F(3, 2), 4]) for _, f in r.l + r.r}; v = F(1); nv = F(1)
    for k, f in r.r: v *= F(c[f]) ** k; nv *= c[f]
    for k, f in r.l: v /= F(c[f]) ** k; nv /= c[f]
    P = lambda f: rf"$P_{{\mathrm{{{tx(f)}}}}}$"; w = R.randrange(3); pw = lambda q: r" \cdot ".join((f"({n_(c[f])})^{k}" if k > 1 else n_(c[f])) for k, f in q)
    if not 1e-4 < v < 1e5: return None
    if w < 2: return ax(R, f"At equilibrium the partial pressures in the system {r.tex()} are {', '.join(f'{P(f)} $= {n_(c[f])}$ atm' for f in c)}. What is $K_p$?", v, [1 / v, nv if nv != v else v * 2, v * 3, v / 2], rf"$K_p = \frac{{{pw(r.r)}}}{{{pw(r.l)}}} \approx {sci(v)}$.")
    k, u = R.choice([(k, f) for k, f in r.r if k == 1] or [(0, 0)])
    if not k or not ok(v, 3): return None
    return an(R, f"The reaction {r.tex()} has $K_p = {sci(v)}$. At equilibrium {', '.join(f'{P(f)} $= {n_(c[f])}$ atm' for f in c if f != u)}. What is {P(u)}?", c[u], [F(c[u]) * 2, F(c[u]) / 2, v, 1 / v], f"Put the values into the expression for $K_p$ and solve for the unknown pressure: {n_(c[u])} atm.", ATM)
cd("ag_kdeck", 1, [
 ("What is true at equilibrium?", "The rates of the forward and the reverse reactions are equal", ["The concentrations of reactants and products are equal", "Both reactions have stopped", "All the reactants are used up"], "Both reactions go on, but the concentrations do not change."),
 ("The equilibrium constant of a reaction is $10^{20}$. What does this tell us?", "At equilibrium there are almost only products", ["The reaction is fast", "At equilibrium there are almost only reactants", "The reaction gives off heat"], "$K$ shows how far a reaction goes, not how fast."),
 ("The equilibrium constant of a reaction is $10^{-15}$. What is mostly present at equilibrium?", "The reactants", ["The products", "Equal amounts of both", "The catalyst"], "The top of the fraction is much smaller than the bottom."),
 ("What changes the value of $K$ of a given reaction?", "Only the temperature", ["The pressure", "A catalyst", "The starting concentrations"], "All other changes move the system, but $K$ stays the same."),
 ("Why is `CaCO3(s)` left out of the expression for $K$?", "The concentration of a pure solid does not change", ["It does not take part in the reaction", "Its concentration is zero", "It is too heavy"], "As long as some solid is present, its amount does not matter."),
 ("Only reactants are in a container at the start. What is $Q$ at this moment?", "0", ["1", "It is equal to $K$", "It is infinitely great"], "The concentrations of the products are zero."),
 ("$Q$ is greater than $K$. What happens?", "The reverse reaction is faster, until $Q = K$", ["The forward reaction is faster, until $Q = K$", "$K$ grows until it is equal to $Q$", "Nothing"], "There are too many products for equilibrium."),
 ("The same reaction is started once with reactants only and once with products only at the same temperature. What is the same at equilibrium?", "The value of $K$", ["All the concentrations in every case", "The time needed", "The masses of the products in every case"], "The expression for $K$ has the same value, whatever the starting amounts are."),
 ("An equation is reversed. What happens to its $K$?", "It becomes $\\frac{1}{K}$", ["It becomes $-K$", "It does not change", "It becomes $K^2$"], "Top and bottom of the fraction change places."),
 ("All the coefficients of an equation are doubled. What happens to $K$?", "It becomes $K^2$", ["It becomes $2K$", "It does not change", "It becomes $\\sqrt{K}$"], "Every power in the expression is doubled."),
 ("Two equations are added. How is $K$ of the sum found?", "$K_1 \\cdot K_2$", ["$K_1 + K_2$", "$\\frac{K_1}{K_2}$", "$K_1 - K_2$"], "The expressions for $K$ are multiplied."),
 ("The concentrations of all the substances in a closed container have stayed the same for an hour at constant temperature. What is the best explanation?", "The system is at equilibrium", ["The reaction has ended, and all molecules are at rest", "There was no reaction at all in the container", "The temperature is too high"], "Forward and reverse reactions have equal rates."),
])
# ================= 7.2 Le Chatelier =================
LQ = [x for x in EQG if sum(k for k, _, _ in eqt(x)[1]) != sum(k for k, _, _ in eqt(x)[0])]
@tpl("ag_levol", 2)
def _(R):
    t = R.choice(LQ); l, r = eqt(t); d = sum(k for k, _, _ in r) - sum(k for k, _, _ in l); z = R.choice([F(1, 2), 2, F(1, 3), 3]); up = z < 1; c = 1 / F(z); q = c ** d; w = R.randrange(3); vt = {F(1, 2): "halved", 2: "doubled", F(1, 3): "made 3 times smaller", 3: "made 3 times greater"}[z]; st = f"The system {rs(t)} is at equilibrium. The volume of the container is suddenly {vt} at constant temperature. "; ex = f"Every concentration becomes {n_(c) if c > 1 else n_(1 / c)} times {'greater' if c > 1 else 'smaller'}. On the right there are {sum(k for k, _, _ in r)} mol of gas, on the left {sum(k for k, _, _ in l)}, so $Q = {fr(c) if c > 1 else '(' + fr(c) + ')'}^{{{d}}} \\cdot K$"
    sy = lambda k: f"$Q = {k.numerator if k.denominator == 1 else fr(k)}K$"
    if w == 0: o = [x for x in dict.fromkeys([1 / q, c, 1 / c, F(1), q * c]) if x != q][:3]; f2 = lambda k: "$Q = K$" if k == 1 else sy(k); return mc(st + "What is $Q$ right after the change?", f2(q), [f2(x) for x in o], ex + ".")
    g = {1: "To the right, because $Q < K$", -1: "To the left, because $Q > K$"}; s = 1 if q < 1 else -1
    return mc(st + "Where does the reaction go?", g[s], [g[-s], "To the right, because $Q > K$" if s > 0 else "To the left, because $Q < K$", "Nowhere, because $Q = K$"], ex + f", which is {'smaller' if q < 1 else 'greater'} than $K$.")
@tpl("ag_leadd", 1)
def _(R):
    t = R.choice(EQG + EQS_ + EQA); l, r = eqt(t); sd = R.choice([0, 1]); k, f, s = R.choice((l, r)[sd]); rem = R.random() < .4; st = f"The system {rs(t)} is at equilibrium. "; act = f"{'A part of the ' if rem else 'More '}{f_(f)}{'(' + s + ')' if s in 'sl' else ''} is {'removed' if rem else 'added'} at constant temperature and volume. "
    if s == "l": return None
    act = act.replace("A part of the ", "Some "); o = {1: "$Q$ becomes smaller than $K$, and the reaction goes to the right", -1: "$Q$ becomes greater than $K$, and the reaction goes to the left", 0: "$Q$ stays equal to $K$, and nothing changes"}; v = 0 if s == "s" else (1 if (sd == 0) != rem else -1)
    return mc(st + act + "What happens?", o[v], [o[z] for z in o if z != v] + ["$K$ changes until it is equal to $Q$"], ("A pure solid is not in the expression for $K$, so its amount does not matter (as long as some of it is left)." if s == "s" else f"{f_(f)} stands {'below' if sd == 0 else 'above'} in the fraction for $Q$, and its concentration {'falls' if rem else 'grows'}."))
TE = [("N2(g) + 3H2(g) <-> 2NH3(g)", -92), ("2SO2(g) + O2(g) <-> 2SO3(g)", -198), ("N2O4(g) <-> 2NO2(g)", 57), ("N2(g) + O2(g) <-> 2NO(g)", 180), ("CaCO3(s) <-> CaO(s) + CO2(g)", 178), ("CO(g) + H2O(g) <-> CO2(g) + H2(g)", -41), ("CO(g) + 2H2(g) <-> CH3OH(g)", -91), ("PCl5(g) <-> PCl3(g) + Cl2(g)", 88), ("CH4(g) + H2O(g) <-> CO(g) + 3H2(g)", 206), ("2NO(g) + O2(g) <-> 2NO2(g)", -114), ("C(s) + CO2(g) <-> 2CO(g)", 172), ("C(s) + H2O(g) <-> CO(g) + H2(g)", 131)]
@tpl("ag_letemp", 1)
def _(R):
    t, h = R.choice(TE); up = R.random() < .5; grow = (h > 0) == up; w = R.randrange(3); z = "raised" if up else "lowered"; hs = f"${'+' if h > 0 else ''}{h}$ kJ"
    if w == 0: a = "$K$ becomes {}, and the system moves to the {}"; return mc(f"{rs(t)}, $\\Delta H$ = {hs}. The temperature is {z}. What happens?", a.format("greater", "right") if grow else a.format("smaller", "left"), [a.format("smaller", "left") if grow else a.format("greater", "right"), "$K$ stays the same, and the system moves to the " + ("right" if grow else "left"), a.format("greater", "left") if grow else a.format("smaller", "right")], f"The forward reaction {'takes in' if h > 0 else 'gives off'} heat. {'Heating favors the direction that takes in heat' if up else 'Cooling favors the direction that gives off heat'}, and only the temperature changes $K$.")
    T1, T2 = R.choice([(298, 400), (300, 500), (500, 700), (600, 800), (400, 600), (700, 900)]); k1 = sf(R.choice([2, 3.5, 0.4, 12, 0.05, 50, 1.6]), 2); k2 = sf(float(k1) * R.choice([20, 50, 8, 100]), 2); en = R.random() < .5; a, b = (k1, k2) if en else (k2, k1); g = "The forward reaction takes in heat" if en else "The forward reaction gives off heat"; return mc(f"The equilibrium constant of a reaction is {n_(a)} at {T1} K and {n_(b)} at {T2} K. What follows?", g, ["The forward reaction gives off heat" if en else "The forward reaction takes in heat", "The reaction needs a catalyst", "$\\Delta H$ of the reaction is zero"], f"$K$ {'grows' if en else 'falls'} with the temperature, so heating favors the {'forward' if en else 'reverse'} reaction. This one takes in heat.")
@tpl("ag_leyield", 2)
def _(R):
    t, h = R.choice(TE); l, r = eqt(t); gs = lambda q: sum(k for k, _, s in q if s == "g"); d = gs(r) - gs(l); p = [f for _, f, s in r if s == "g"][0]; a = [f for _, f, s in l if s == "g"]; good = [("Raising the temperature" if h > 0 else "Lowering the temperature", "T")] + ([("Making the container larger" if d > 0 else "Making the container smaller", "V")] if d else []) + ([(f"Adding {f_(a[0])}", "c")] if a else []) + [(f"Removing {f_(p)} as it forms", "c")]; bad = ["Lowering the temperature" if h > 0 else "Raising the temperature", "Adding a catalyst", "Adding argon at constant volume"] + (["Making the container smaller" if d > 0 else "Making the container larger"] if d else ["Making the container smaller"]); w = R.randrange(3); st = f"{rs(t)}, $\\Delta H$ = ${'+' if h > 0 else ''}{h}$ kJ. "
    if w == 0: g, k = R.choice(good[:-1]); return mc(st + f"Which change gives more {f_(p)} at equilibrium?", g, R.sample(bad, 3), {"T": f"The forward reaction {'takes in' if h > 0 else 'gives off'} heat.", "V": f"There are {gs(r)} mol of gas on the right and {gs(l)} on the left. {'A lower pressure favors the side with more gas.' if d > 0 else 'A higher pressure favors the side with less gas.'}", "c": "More of a reactant makes $Q$ smaller than $K$."}[k])
    if w == 1: return mc(st + "Which change makes $K$ greater?", good[0][0], [x for x in R.sample([y for y, k in good[1:]] + bad[1:], 3)], f"Only the temperature changes $K$. The forward reaction {'takes in' if h > 0 else 'gives off'} heat.")
    return mc(st + "Which change does **not** move the equilibrium?", "Adding argon at constant volume" if R.random() < .5 else "Adding a catalyst", [good[0][0], bad[0], f"Removing {f_(p)}"], "Argon at constant volume does not change the concentrations of the reacting gases. A catalyst speeds up both directions equally.")
@tpl("ag_legraph", 3)
def _(R):
    a = R.choice([20, 30, 40, 50]); t1 = R.choice([20, 30, 40]); w = R.randrange(4); ex = lambda s, e, n=12: [[t1 + i * (100 - t1) / n, round(e + (s - e) * math.exp(-i * .55), 1)] for i in range(n + 1)]; pre = [[0, a], [t1, a]]
    K_ = [("jump", a + 30, a + 12, f"Some {f_('NO2')} was added", f"The concentration of {f_('NO2')} jumps at once and then falls a little: a part of it turns into {f_('N2O4')}."), ("drop", a - 15, a - 6, f"Some {f_('NO2')} was removed", f"The concentration of {f_('NO2')} falls at once and then grows: a part of {f_('N2O4')} breaks up."), ("rise", a, a + 25, "The temperature was raised", "The concentration grows smoothly, without a jump. The forward reaction takes in heat, so heating favors it."), ("fall", a, a - 12, "The temperature was lowered", "The concentration falls smoothly, without a jump. Cooling favors the direction that gives off heat.")]; k, s, e, g, why = K_[w]; line = pre + ([[t1, s]] if s != a else []) + ex(s, e)[1:]
    o = [K_[i][3] for i in range(4) if i != w]; return mc(f"The system {rs('N2O4(g) <-> 2NO2(g)')} takes in heat in the forward direction. The graph shows the concentration of {f_('NO2')} in a container of constant volume. What was done at $t = {t1}$ s?", g, o if R.random() < .6 else o[:2] + ["A catalyst was added"], why, g=dict(x=[0, 100], y=[0, 100], l=[line], xl="t, s", yl="concentration, mM"))
cd("ag_ledeck", 1, [
 ("What does Le Chatelier's principle say?", "A system at equilibrium that is disturbed moves so as to reduce the disturbance", ["Every reaction gives off heat", "The rate grows with the temperature", "Products always win"], "For example, when a reactant is added, a part of it is used up."),
 ("A catalyst is added to a system at equilibrium. What happens?", "The concentrations do not change", ["More products form", "More reactants form", "$K$ grows"], "Both directions become faster equally."),
 ("For a reaction that gives off heat, why is ammonia still made at about 450 °C and not at room temperature?", "At room temperature the reaction is too slow", ["At room temperature $K$ is smaller", "Ammonia is a liquid at room temperature", "The reaction takes in heat"], "A high temperature lowers $K$ but makes the reaction fast enough."),
 ("Why is a high pressure used to make ammonia from `N2` and `H2`?", "There are fewer moles of gas on the side of ammonia", ["It makes $K$ greater", "It lowers the activation energy", "It keeps the temperature low"], "4 mol of gas turn into 2 mol."),
 ("Helium is added to `H2(g) + I2(g) <-> 2HI(g)` at constant volume. What happens?", "Nothing, because the partial pressures of the reacting gases do not change", ["The system moves to the right", "The system moves to the left", "$K$ becomes smaller"], "Helium does not take part in the reaction."),
 ("The blue ion `CoCl4^2-` forms from the pink ion of cobalt with heat taken in. What color does the solution have in ice?", "Pink", ["Blue", "Colorless", "Green"], "Cooling favors the direction that gives off heat, back to the pink ion."),
 ("A bottle of soda is opened. Why do bubbles of `CO2` form?", "The pressure of `CO2` above the liquid falls, so `CO2` leaves the solution", ["The temperature rises", "The amount of water falls", "Oxygen enters the liquid and turns into `CO2`"], "The equilibrium `CO2(g) <-> CO2(aq)` moves to the left."),
 ("The volume of `H2(g) + I2(g) <-> 2HI(g)` is halved. What happens to the equilibrium?", "It does not move", ["It moves to the right", "It moves to the left", "$K$ doubles"], "There are 2 mol of gas on both sides, so $Q$ stays equal to $K$."),
 ("More water is added to a solution in which `Fe^3+(aq) + SCN^-(aq) <-> FeSCN^2+(aq)` is at equilibrium. What happens?", "The system moves to the left", ["The system moves to the right", "It does not move", "$K$ becomes smaller"], "All concentrations fall, and $Q$ becomes greater than $K$. The side with more dissolved particles is favored."),
 ("Solid `CaCO3`, solid `CaO` and `CO2` are at equilibrium. The container is made smaller at constant temperature. What is the pressure of `CO2` when equilibrium is reached again?", "The same as before", ["Twice as great", "Half as great", "Zero"], "$K_p$ is equal to the pressure of `CO2`, and the temperature has not changed."),
])
# ================= 7.3 solubility product =================
KS = [("AgCl", "Ag^+", 1, "Cl^-", 1, 1.8e-10), ("AgBr", "Ag^+", 1, "Br^-", 1, 5.0e-13), ("AgI", "Ag^+", 1, "I^-", 1, 8.5e-17), ("BaSO4", "Ba^2+", 1, "SO4^2-", 1, 1.1e-10), ("CaCO3", "Ca^2+", 1, "CO3^2-", 1, 3.4e-9), ("SrSO4", "Sr^2+", 1, "SO4^2-", 1, 3.4e-7), ("PbSO4", "Pb^2+", 1, "SO4^2-", 1, 2.5e-8), ("CaF2", "Ca^2+", 1, "F^-", 2, 3.5e-11), ("PbI2", "Pb^2+", 1, "I^-", 2, 9.8e-9), ("PbCl2", "Pb^2+", 1, "Cl^-", 2, 1.7e-5), ("Mg(OH)2", "Mg^2+", 1, "OH^-", 2, 5.6e-12), ("BaF2", "Ba^2+", 1, "F^-", 2, 1.8e-7), ("Ag2CrO4", "Ag^+", 2, "CrO4^2-", 1, 1.1e-12), ("Ag2SO4", "Ag^+", 2, "SO4^2-", 1, 1.2e-5), ("CaSO4", "Ca^2+", 1, "SO4^2-", 1, 4.9e-5)]
KSP = r"K_{sp}"; pwx = lambda f, k: br(f)[1:-1] + (f"^{k}" if k > 1 else "")
def sol_(K, a, b): return (K / (a ** a * b ** b)) ** (1 / (a + b))
def ksx(c, a, d, b): return f"${KSP} = {pwx(c, a)}{pwx(d, b)}$"
@tpl("ag_spexp", 1)
def _(R):
    s, c, a, d, b, K = R.choice(KS); w = R.randrange(2); g = ksx(c, a, d, b); o = [ksx(c, b, d, a), f"${KSP} = {br(c)[1:-1]}{br(d)[1:-1]}$", rf"${KSP} = \frac{{{pwx(c, a)}{pwx(d, b)}}}{{{br(s)[1:-1]}}}$", f"${KSP} = {pwx(c, a)} + {pwx(d, b)}$", rf"${KSP} = \frac{{{br(s)[1:-1]}}}{{{pwx(c, a)}{pwx(d, b)}}}$"]; o = [x for x in dict.fromkeys(o) if x != g]
    if w == 0: return mc(f"Which expression is the solubility product of {f_(s)}?", g, o[:3], "The solid is left out, and the numbers of ions become powers.")
    fo = {(1, 1): "$s^2$", (1, 2): "$4s^3$", (2, 1): "$4s^3$", (1, 3): "$27s^4$"}; return mc(f"The molar solubility of {f_(s)} in pure water is $s$. What is ${KSP}$ equal to?", fo[(a, b)], [x for x in ["$s^2$", "$4s^3$", "$2s^2$", "$s^3$", "$27s^4$"] if x != fo[(a, b)]][:3], f"{br(c)} $= {'' if a == 1 else a}s$, {br(d)} $= {'' if b == 1 else b}s$, and ${KSP} = {pwx(c, a)}{pwx(d, b)}$.")
@tpl("ag_spks", 2)
def _(R):
    s, c, a, d, b, K = R.choice(KS); x = sol_(K, a, b); w = R.randrange(4); z = (1, 1) == (a, b)
    if w == 0: v = float(sf(x)); K2 = v ** 2 if z else 4 * v ** 3; return ax(R, f"The molar solubility of {f_(s)} at 25 °C is ${sci(x)}$ M. What is its ${KSP}$?", K2, [v ** 3 if not z else v, v ** 2 if not z else 2 * v ** 2, 2 * v ** 3, K2 * 10], f"{br(c)} $= {'' if a == 1 else a}s$, {br(d)} $= {'' if b == 1 else b}s$. ${KSP} = {'s^2' if z else '4s^3'} = {'' if z else '4 ' + chr(92) + 'cdot '}({sci(x)})^{2 if z else 3} \\approx {sci(K2)}$.")
    if w == 1: return ax(R, f"${KSP}$ of {f_(s)} is ${sci(K, 2)}$. What is its molar solubility in pure water?", x, [K ** .5 if not z else K, K ** (1 / 3), (K / 2) ** .5, x * 2], f"${KSP} = {'s^2' if z else '4s^3'}$, so $s = {rf'{chr(92)}sqrt{{{sci(K, 2)}}}' if z else rf'{chr(92)}sqrt[3]{{{chr(92)}frac{{{sci(K, 2)}}}{{4}}}}'} \\approx {sci(x)}$ M.", MO)
    i, k = R.choice([(c, a), (d, b)])
    if w == 2: return ax(R, f"The molar solubility of {f_(s)} is ${sci(x)}$ M. What is {br(i)} in its saturated solution?", float(sf(x)) * k, [x / 2, x * (3 - k), x * 3, x ** 2], f"Each formula unit gives {k} ion{'s' if k > 1 else ''} {f_(i)}: ${k} \\cdot {sci(x)}{'' if k == 1 else ' ' + chr(92) + 'approx ' + sci(float(sf(x)) * k)}$ M.", MO)
    i, k, j, l = R.choice([(c, a, d, b), (d, b, c, a)]); y = k * x; v = float(sf(y)) ** k * (float(sf(y)) * l / k) ** l; return ax(R, f"In a saturated solution of {f_(s)} in pure water {br(i)} is ${sci(y)}$ M. What is ${KSP}$?", v, [float(sf(y)) ** 2 if not z else y, v * 2, v / 4, v * 8], f"{br(j)} $= {sci(y * l / k)}$ M, and ${KSP} = {pwx(c, a)}{pwx(d, b)} \\approx {sci(v)}$.")
@tpl("ag_spq", 2)
def _(R):
    s, c, a, d, b, K = R.choice([x for x in KS if x[0] not in ("AgI",)]); e = round(L10(K) / (a + b)); c1, c2 = [R.choice([1, 2, 3, 4, 5, 6, 8]) * 10.0 ** (e + R.choice([-1, 0, 1])) for _ in "ab"]
    if c1 > .5 or c2 > .5: return None
    mix = R.random() < .5; x1, x2 = (c1 / 2, c2 / 2) if mix else (c1, c2); q = x1 ** a * x2 ** b
    if max(q / K, K / q) < 3: return None
    y = q > K; st = (f"Equal volumes of two solutions are mixed. Before mixing the first has {br(c)} $= {sci(c1)}$ M and the second has {br(d)} $= {sci(c2)}$ M. " if mix else f"In a solution {br(c)} $= {sci(c1)}$ M and {br(d)} $= {sci(c2)}$ M. ") + f"${KSP}$ of {f_(s)} is ${sci(K, 2)}$. "
    return mc(st + f"Does a precipitate of {f_(s)} form?", f"{'Yes' if y else 'No'}, because $Q {'>' if y else '<'} {KSP}$", [f"{'No' if y else 'Yes'}, because $Q {'<' if y else '>'} {KSP}$", f"{'No' if y else 'Yes'}, because $Q {'>' if y else '<'} {KSP}$", f"No, because $Q = {KSP}$"], ("The volume doubles, so each concentration is halved. " if mix else "") + f"$Q = {'(' + sci(x1) + ')' + (f'^{a}' if a > 1 else '')} \\cdot {'(' + sci(x2) + ')' + (f'^{b}' if b > 1 else '')} \\approx {sci(q)}$.")
CI = {"Ag^+": ("AgNO3", 1), "Ba^2+": ("BaCl2", 1), "Ca^2+": ("Ca(NO3)2", 1), "Pb^2+": ("Pb(NO3)2", 1), "Sr^2+": ("Sr(NO3)2", 1), "Mg^2+": ("MgCl2", 1), "Cl^-": ("NaCl", 1), "Br^-": ("NaBr", 1), "I^-": ("KI", 1), "SO4^2-": ("Na2SO4", 1), "CO3^2-": ("Na2CO3", 1), "F^-": ("NaF", 1), "OH^-": ("NaOH", 1), "CrO4^2-": ("K2CrO4", 1)}
@tpl("ag_spcom", 3)
def _(R):
    s, c, a, d, b, K = R.choice([x for x in KS if x[5] < 5e-7]); i, k, j, l = R.choice([(c, a, d, b), (d, b, c, a)]); C = R.choice([.1, .2, .05, .01, .5, .02, .25]); x = (K / C ** k) ** (1 / l) / l
    if x * k > C * .04: return None
    w = R.randrange(3); s0 = sol_(K, a, b)
    if w == 0: return mc(f"How does the molar solubility of {f_(s)} change if {f_(CI[i][0])} is dissolved in the water?", f"It falls, because {f_(i)} is a common ion", [f"It grows, because {f_(i)} is a common ion", "It does not change, because the temperature is the same", f"It falls, because ${KSP}$ becomes smaller"], f"More {f_(i)} moves the equilibrium to the solid. ${KSP}$ itself does not change.")
    B = br(j)[1:-1]; fra = rf"\frac{{{KSP}}}{{{pwx(i, k)}}}"; cc = n_(F(str(C))); q = K / C ** k
    why = f"{br(i)} $\\approx {cc}$ M. " + (f"${B} = {fra} = {sci(q)}$ M, so $s \\approx {sci(x)}$ M." if l == 1 else f"${B}^2 = {fra} = {sci(q)}$, so ${B} \\approx {sci(q ** .5)}$ M. It is equal to $2s$, so $s \\approx {sci(x)}$ M.")
    return ax(R, f"${KSP}$ of {f_(s)} is ${sci(K, 2)}$. What is its molar solubility in a {cc} M solution of {f_(CI[i][0])}?", x, [s0, K / C if (k, l) != (1, 1) else K, x * 2 if l == 1 else x * l, x / 10], why, MO)
@tpl("ag_sprank", 2)
def _(R):
    w = R.randrange(3)
    if w == 0: q = R.sample([x for x in KS if x[2] == x[4] == 1], 4); hi = R.random() < .5; z = sorted(q, key=lambda x: x[5]); g = z[-1] if hi else z[0]; return mc(f"The values of ${KSP}$ are: {', '.join(f'{f_(x[0])} ${sci(x[5], 2)}$' for x in q)}. Which salt has the {'greatest' if hi else 'smallest'} molar solubility in water?", f_(g[0]), [f_(x[0]) for x in q if x != g], f"All of them give two ions, so the {'greatest' if hi else 'smallest'} ${KSP}$ means the {'greatest' if hi else 'smallest'} solubility.")
    if w == 1:
        p, q = R.choice([x for x in KS if x[2] == x[4] == 1]), R.choice([x for x in KS if x[2] != x[4]]); s1, s2 = sol_(p[5], 1, 1), sol_(q[5], q[2], q[4]); hi = p if s1 > s2 else q; lo = q if hi is p else p; same = (p[5] > q[5]) == (s1 > s2)
        if max(s1 / s2, s2 / s1) < 2 or same: return None
        return mc(f"${KSP}$ of {f_(p[0])} is ${sci(p[5], 2)}$, and ${KSP}$ of {f_(q[0])} is ${sci(q[5], 2)}$. Which has the greater molar solubility?", f"{f_(hi[0])}, although its ${KSP}$ is smaller", [f"{f_(lo[0])}, because its ${KSP}$ is greater", "Both are equal", f"{f_(lo[0])}, because it gives fewer ions" if lo is p else f"{f_(lo[0])}, because it gives more ions"], f"The formulas give different numbers of ions, so compare $s$: for {f_(p[0])} $s = \\sqrt{{{KSP}}} \\approx {sci(s1)}$ M, for {f_(q[0])} $s = \\sqrt[3]{{\\frac{{{KSP}}}{{4}}}} \\approx {sci(s2)}$ M.")
    s, c, a, d, b, K = R.choice(KS); m1, m2, m3 = R.sample([F(1, 100), F(1, 10), F(1, 5), F(1, 2), F(1, 20)], 3); so = [("pure water", 0), (f"{n_(m1)} M {f_(CI[c][0])}", float(m1)), (f"{n_(m2)} M {f_(CI[c][0])}", float(m2)), (f"{n_(m3)} M {f_(CI[c][0])}", float(m3))]; best = R.random() < .35; g = so[0] if best else max(so, key=lambda x: x[1]); return mc(f"In which liquid is {f_(s)} {'most' if best else 'least'} soluble?", g[0][0].upper() + g[0][1:] if best else g[0], [x[0] if x[0] != "pure water" else "Pure water" for x in so if x != g], f"The common ion {f_(c)} lowers the solubility. The more of it is in the solution, the less {f_(s)} dissolves.")
cd("ag_spdeck", 2, [
 ("What does $K_{sp}$ describe?", "The equilibrium between a solid salt and its ions in a saturated solution", ["The rate of dissolving", "The mass of salt in 1 L of any solution", "The heat of dissolving"], "It is an equilibrium constant like any other."),
 ("More solid `AgCl` is put into a saturated solution of `AgCl`. What happens to the concentrations of the ions?", "They do not change", ["They grow", "They fall", "Only `Ag^+` grows"], "A solid is not in the expression for $K_{sp}$."),
 ("$Q$ of a salt is smaller than $K_{sp}$. What kind of solution is it?", "Unsaturated: more salt can dissolve", ["Saturated", "Supersaturated: a precipitate forms", "It contains no ions"], "The product of the ion concentrations has not reached its limit."),
 ("Why does `CaCO3` dissolve better in an acid than in water?", "`H^+` takes away the ions `CO3^2-`, and more solid dissolves", ["`H^+` takes away the ions `Ca^2+`", "The acid makes $K_{sp}$ greater", "The acid is heavier than water"], "The carbonate ion is a base."),
 ("The solubility of which salt is almost **not** changed by adding `HNO3`?", "`AgCl`", ["`CaCO3`", "`Mg(OH)2`", "`CaF2`"], "`Cl^-` is the conjugate base of a strong acid, so it does not take `H^+`."),
 ("`Mg(OH)2` is put into a solution with a pH of 12 instead of water. How does its solubility change?", "It falls, because `OH^-` is a common ion", ["It grows, because the solution is basic", "It does not change", "It falls, because $K_{sp}$ falls"], "More `OH^-` moves the equilibrium to the solid."),
 ("`AgNO3` is added drop by drop to a solution with equal concentrations of `Cl^-`, `Br^-` and `I^-`. Which solid forms first?", "`AgI`, because its $K_{sp}$ is the smallest", ["`AgCl`, because its $K_{sp}$ is the greatest", "`AgBr`, because it is in the middle", "All three at the same moment"], "Its $K_{sp}$ is reached with the smallest amount of `Ag^+`."),
 ("When may the values of $K_{sp}$ of two salts be compared directly to see which is more soluble?", "When both formulas give the same number of ions", ["Always", "Never", "When both salts are white"], "Otherwise the solubility must be calculated from each $K_{sp}$."),
 ("The dissolving of a salt takes in heat. What happens to its $K_{sp}$ when the solution is heated?", "It grows", ["It falls", "It does not change", "It becomes zero"], "Heating favors the direction that takes in heat."),
 ("What is the molar solubility?", "The number of moles that dissolve in 1 L of solution", ["The number of grams that dissolve in 100 g of water", "The product of the ion concentrations", "The mass of 1 mol"], "From it the concentrations of the ions and $K_{sp}$ are found."),
])
# ================= 8.1 pH =================
SA = ["HCl", "HNO3", "HBr", "HI", "HClO4"]; SB = [("NaOH", 1), ("KOH", 1), ("Ba(OH)2", 2), ("LiOH", 1), ("Sr(OH)2", 2)]
HP = r"[\mathrm{H^+}]"; OHM = r"[\mathrm{OH^-}]"; LG = r"\log"
@tpl("ag_phc", 1)
def _(R):
    m, e = R.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]), R.choice([-1, -2, -3, -4, -5]); c = float(f"{m * 10.0 ** e:.3g}"); w = R.randrange(5); ct = f"${sci(c)}$"
    if w == 0: a = R.choice(SA); return ph(R, f"What is the pH of a {ct} M solution of {f_(a)} at 25 °C?", -L10(c), [14 + L10(c), -L10(c) + 1, -math.log(c)], f"A strong acid breaks up completely: ${HP} = {sci(c)}$ M, and pH $= -{LG} {HP} \\approx {-L10(c):.2f}$.")
    if w == 1:
        b, k = R.choice(SB); o = c * k
        if o > .5: return None
        return ph(R, f"What is the pH of a {ct} M solution of {f_(b)} at 25 °C?", 14 + L10(o), [-L10(o), 14 + L10(c) if k == 2 else 13 + L10(o), 14 + L10(c / 2) if k == 2 else 14 + L10(2 * o)], f"${OHM} = {'2 ' + chr(92) + 'cdot ' if k == 2 else ''}{sci(c)}{' = ' + sci(o) if k == 2 else ''}$ M, pOH $\\approx {-L10(o):.2f}$, pH $= 14 - $ pOH $\\approx {14 + L10(o):.2f}$.")
    p = R.choice([x / 10 for x in range(10, 131)]); v = 10 ** -p
    if p == int(p): return None
    if w == 2: return ax(R, f"The pH of a solution at 25 °C is {p:.2f}. What is the concentration of {f_('H^+')}?", v, [1e-14 / v, v * 10, v / 10, p / 10], f"${HP} = 10^{{-{p:.2f}}} \\approx {sci(v)}$ M.", MO)
    if w == 3: return ax(R, f"The pH of a solution at 25 °C is {p:.2f}. What is the concentration of {f_('OH^-')}?", 1e-14 / v, [v, 1e-13 / v, 1e-15 / v], f"pOH $= 14 - {p:.2f} = {14 - p:.2f}$, and ${OHM} = 10^{{-{14 - p:.2f}}} \\approx {sci(1e-14 / v)}$ M.", MO)
    return ph(R, f"In a solution at 25 °C ${OHM} = {sci(c)}$ M. What is the pH?", 14 + L10(c), [-L10(c), 13 + L10(c), 7 + L10(c)], f"pOH $= -{LG}({sci(c)}) \\approx {-L10(c):.2f}$, pH $= 14 - {-L10(c):.2f} = {14 + L10(c):.2f}$.")
@tpl("ag_phmix", 3)
def _(R):
    a, (b, k) = R.choice(SA), R.choice(SB); v1, v2 = R.choice([10, 20, 25, 30, 40, 50, 60, 75, 100]), R.choice([10, 20, 25, 30, 40, 50, 60, 75, 100]); c1, c2 = [R.choice([F(1, 10), F(1, 5), F(1, 20), F(3, 20), F(1, 4), F(3, 10), F(1, 2), F(1, 50)]) for _ in "ab"]; na, nb = v1 * c1, v2 * c2 * k; d = na - nb
    if abs(d) < F(1, 10): return None
    c = float(abs(d)) / (v1 + v2); v = -L10(c) if d > 0 else 14 + L10(c); mm = lambda x: n_(sf(x)) + " mmol"
    return ph(R, f"{v1} mL of a {n_(c1)} M solution of {f_(a)} is mixed with {v2} mL of a {n_(c2)} M solution of {f_(b)}. What is the pH at 25 °C?", v, [14 - v, -L10(float(abs(d)) / 1000) if d > 0 else 14 + L10(float(abs(d)) / 1000), 7.0], f"{f_('H^+')}: {mm(na)}, {f_('OH^-')}: {mm(nb)}. Left over: {mm(abs(d))} of {f_('H^+') if d > 0 else f_('OH^-')} in {v1 + v2} mL, which is ${sci(c)}$ M. " + (f"pH $\\approx {v:.2f}$." if d > 0 else f"pOH $\\approx {14 - v:.2f}$, pH $\\approx {v:.2f}$."))
@tpl("ag_phdil", 2)
def _(R):
    w = R.randrange(3); p = R.choice([1, 2, 3]); n = R.choice([1, 2]); base = R.random() < .4; q = 14 - p if base else p; z = (q - n) if base else (q + n); V = R.choice([5, 10, 20, 25, 50])
    if w == 0: return ph(R, f"{V} mL of a solution of a strong {'base' if base else 'acid'} with a pH of {q}.00 is diluted with water to {V * 10 ** n} mL. What is the new pH?", float(z), [q + n if base else q - n, q, q / 10 ** n if not base else 7], f"The concentration becomes ${10 ** n}$ times smaller, so the pH {'falls' if base else 'rises'} by {n}.")
    if w == 1: return mc(f"How much water must be added to {V} mL of a solution of a strong acid with a pH of {p}.00 to get a pH of {p + n}.00?", f"{V * 10 ** n - V} mL", [f"{V * 10 ** n} mL", f"{V * 10} mL" if n == 2 else f"{V * 20} mL", f"{V} mL"], f"The volume must become ${10 ** n}$ times greater, {V * 10 ** n} mL. So {V * 10 ** n - V} mL of water is added.")
    a, b = R.choice([(3, 5), (2, 5), (4, 7), (1, 4), (2, 4), (3, 6), (5, 6), (8, 10), (9, 12), (6, 10), (4, 8), (2, 3)]); k = 10 ** (b - a); return mc(f"Solution A has a pH of {a}, solution B a pH of {b}. How does the concentration of {f_('H^+')} in A compare with that in B?", f"It is ${k}$ times greater", [f"It is ${k}$ times smaller", f"It is {b - a} times greater" if b - a > 1 else "It is 2 times greater", f"It is ${k * 10}$ times greater"], f"$\\frac{{10^{{-{a}}}}}{{10^{{-{b}}}}} = {k}$.")
KW = {10: 2.9e-15, 20: 6.8e-15, 37: 2.4e-14, 40: 2.9e-14, 50: 5.5e-14, 60: 9.6e-14, 80: 2.5e-13, 100: 5.1e-13}
@tpl("ag_phkw", 2)
def _(R):
    t, k = R.choice(list(KW.items())); n = -L10(k) / 2; w = R.randrange(4); st = f"At {t} °C the ion product of water is $K_w = {sci(k, 2)}$. "
    if w == 0: return ph(R, st + "What is the pH of pure water at this temperature?", n, [7.0, 2 * n, 14 - n], f"In pure water ${HP} = {OHM} = \\sqrt{{K_w}} \\approx {sci(k ** .5)}$ M, so the pH is about {n:.2f}.")
    if w == 1: return mc(st + f"The pH of pure water at this temperature is {n:.2f}. Is this water acidic?", f"No, it is neutral, because {br('H^+')} = {br('OH^-')}".replace("$ = $", " = "), ["Yes, because its pH is below 7" if n < 7 else "Yes, because its pH is not 7", "No, it is basic, because its pH is above 6", "It cannot be known without an indicator"], "Neutral means equal concentrations of the two ions. The pH of neutral water is 7 only at 25 °C.")
    p = R.choice([2, 3, 4, 9, 10, 11, 5]); v = k / 10.0 ** -p
    if w == 2: return ax(R, st + f"The pH of a solution is {p}.00. What is {br('OH^-')}?", v, [10.0 ** (p - 14), 10.0 ** -p, v * 10, v / 10], f"${OHM} = \\frac{{K_w}}{{{HP}}} = \\frac{{{sci(k, 2)}}}{{10^{{-{p}}}}} \\approx {sci(v)}$ M.", MO) if abs(v / 10.0 ** (p - 14) - 1) > .05 else None
    hot = R.random() < .5; return mc(f"$K_w$ is $1.0 \\times 10^{{-14}}$ at 25 °C and ${sci(k, 2)}$ at {t} °C. What does this show about the reaction {rs('H2O(l) <-> H^+(aq) + OH^-(aq)')}?", "It takes in heat", ["It gives off heat", "It does not depend on the temperature", "It goes to the end"], f"$K$ {'grows on heating' if t > 25 else 'falls on cooling'}, so the forward reaction takes in heat.")
cd("ag_phdeck", 1, [
 ("What is an acid by the definition of Brønsted and Lowry?", "A substance that gives a proton", ["A substance that takes a proton", "A substance that gives `OH^-`", "A substance that takes an electron"], "A base takes the proton."),
 ("What makes `HCl` a strong acid?", "Almost all its molecules break up into ions in water", ["Its solutions are always concentrated", "It has a low molar mass", "It contains chlorine"], "Strong is not the same as concentrated."),
 ("Which is a strong acid?", "`HClO4`", ["`HF`", "`CH3COOH`", "`H2CO3`"], "The strong acids are `HCl`, `HBr`, `HI`, `HNO3`, `H2SO4`, `HClO4` and `HClO3`."),
 ("Which is a strong base?", "`Ba(OH)2`", ["`NH3`", "`CH3NH2`", "`C5H5N`"], "The hydroxides of group 1 and of `Ca`, `Sr`, `Ba` are strong bases."),
 ("The pH falls by 1. What happens to the concentration of `H^+`?", "It becomes 10 times greater", ["It becomes 10 times smaller", "It doubles", "It falls by 1 M"], "The scale is logarithmic."),
 ("What is the pH of a $10^{-8}$ M solution of `HCl`?", "A little below 7", ["8", "Exactly 7", "6"], "Water itself gives about $10^{-7}$ M of `H^+`. An acid can never make the solution basic."),
 ("In which solution is `OH^-` absent?", "In none of them: every water solution contains it", ["In 1 M `HCl`", "In pure water", "In a neutral solution of `NaCl`"], "$[H^+][OH^-] = K_w$ always holds."),
 ("Can the pH be negative?", "Yes, if the concentration of `H^+` is greater than 1 M", ["No, never", "Yes, in strong bases", "Yes, at a low temperature only"], "For example in 10 M `HCl`."),
 ("100 mL of 0.1 M `HCl` is mixed with 50 mL of 0.1 M `Ba(OH)2`. What is the pH at 25 °C?", "7", ["1", "13", "1.5"], "10 mmol of `H^+` and 2 · 5 = 10 mmol of `OH^-`."),
 ("The pOH of a solution at 25 °C is 3. What is the solution like?", "Basic, with a pH of 11", ["Acidic, with a pH of 3", "Acidic, with a pH of 11", "Neutral"], "pH + pOH = 14."),
 ("Which solution with the concentration 0.1 M has the lowest pH?", "`HNO3`", ["`HNO2`", "`CH3COOH`", "`NH4Cl`"], "It is the only strong acid among them."),
])
# ================= 8.2 weak acids =================
WA = [("HF", "F^-", 6.8e-4, "hydrofluoric acid"), ("HNO2", "NO2^-", 4.5e-4, "nitrous acid"), ("HCOOH", "HCOO^-", 1.8e-4, "formic acid"), ("C6H5COOH", "C6H5COO^-", 6.3e-5, "benzoic acid"), ("CH3COOH", "CH3COO^-", 1.8e-5, "acetic acid"), ("HClO", "ClO^-", 3.0e-8, "hypochlorous acid"), ("HBrO", "BrO^-", 2.5e-9, "hypobromous acid"), ("HCN", "CN^-", 6.2e-10, "hydrocyanic acid"), ("C2H5COOH", "C2H5COO^-", 1.3e-5, "propanoic acid"), ("C3H6O3", "C3H5O3^-", 1.4e-4, "lactic acid")]
WB_ = [("NH3", "NH4^+", 1.8e-5, "ammonia"), ("CH3NH2", "CH3NH3^+", 4.4e-4, "methylamine"), ("C5H5N", "C5H5NH^+", 1.7e-9, "pyridine"), ("C2H5NH2", "C2H5NH3^+", 5.6e-4, "ethylamine"), ("C6H5NH2", "C6H5NH3^+", 4.3e-10, "aniline")]
CC = [1, .5, .25, .2, .1, .05, .4, .3, .15, .8, 2]; cn = lambda c: n_(F(str(c)))
@tpl("ag_wph", 2)
def _(R):
    c = R.choice(CC)
    if R.random() < .7:
        a, b, K, nm = R.choice(WA); x = (K * c) ** .5
        if x / c > .05: return None
        return ph(R, f"What is the pH of a {cn(c)} M solution of {nm}, {f_(a)}? $K_a = {sci(K, 2)}$.", -L10(x), [-L10(c), -L10(K), 14 + L10(x), -L10(K * c)], f"$K_a = \\frac{{x^2}}{{{cn(c)}}}$ (very little of the acid breaks up), so $x = {HP} = \\sqrt{{{sci(K, 2)} \\cdot {cn(c)}}} \\approx {sci(x)}$ M, and the pH is {-L10(x):.2f}.")
    a, b, K, nm = R.choice(WB_); x = (K * c) ** .5
    if x / c > .05: return None
    return ph(R, f"What is the pH of a {cn(c)} M solution of {nm}, {f_(a)}, at 25 °C? $K_b = {sci(K, 2)}$.", 14 + L10(x), [-L10(x), 14 + L10(c), 14 + L10(K)], f"$x = {OHM} = \\sqrt{{{sci(K, 2)} \\cdot {cn(c)}}} \\approx {sci(x)}$ M, pOH $\\approx {-L10(x):.2f}$, pH $\\approx {14 + L10(x):.2f}$.")
@tpl("ag_wka", 2)
def _(R):
    c, p = R.choice(CC), R.choice([x / 10 for x in range(20, 52)]); x = 10 ** -p; w = R.randrange(3)
    if x / c > .2 or x / c < 1e-4: return None
    if w == 0: return ax(R, f"A {cn(c)} M solution of a weak acid HA has a pH of {p:.2f}. What is $K_a$ of the acid?", x * x / (c - x), [x / c, x, x * x, x * x / c * 10], f"${HP} = 10^{{-{p:.2f}}} \\approx {sci(x)}$ M. $K_a = \\frac{{({sci(x)})^2}}{{{cn(c)} - {sci(x)}}} \\approx {sci(x * x / (c - x))}$.")
    if w == 1: v = x / c * 100; return ax(R, f"A {cn(c)} M solution of a weak acid HA has a pH of {p:.2f}. What percent of the acid is ionized?", v, [v * 10, v / 10, 100 - v if v > 2 else v * 2, v / 2], f"${HP} = 10^{{-{p:.2f}}} \\approx {sci(x)}$ M. $\\frac{{{sci(x)}}}{{{cn(c)}}} \\cdot 100\\% \\approx {sci(v)}\\%$.", "%")
    pc = R.choice([1, 1.2, 1.5, 2, 2.5, 3, .5, .8, 4, 5]); y = c * pc / 100; K = y * y / (c - y); return ax(R, f"In a {cn(c)} M solution of a weak acid HA {cn(pc)}% of the molecules are ionized. What is $K_a$?", K, [y, y * y, pc * c if pc * c < 1 else K * 5, K * 10], f"${HP} = {cn(c)} \\cdot {n_(F(str(pc)) / 100)} = {sci(y)}$ M. $K_a = \\frac{{({sci(y)})^2}}{{{cn(c)} - {sci(y)}}} \\approx {sci(K)}$.")
@tpl("ag_wkb", 1)
def _(R):
    w = R.randrange(4)
    if w == 0: a, b, K, nm = R.choice(WA); return ax(R, f"$K_a$ of {f_(a)} is ${sci(K, 2)}$ at 25 °C. What is $K_b$ of the ion {f_(b)}?", 1e-14 / K, [K, 1e-13 / K, 1e-7 / K if K > 1e-6 else K * 10, 1e-15 / K], f"For a conjugate pair $K_a \\cdot K_b = K_w$: $K_b = \\frac{{1.0 \\times 10^{{-14}}}}{{{sci(K, 2)}}} \\approx {sci(1e-14 / K)}$.")
    if w == 1: a, b, K, nm = R.choice(WB_); return ax(R, f"$K_b$ of {f_(a)} is ${sci(K, 2)}$ at 25 °C. What is $K_a$ of the ion {f_(b)}?", 1e-14 / K, [K, 1e-13 / K, 1e-15 / K, K * 10], f"For a conjugate pair $K_a \\cdot K_b = K_w$: $K_a = \\frac{{1.0 \\times 10^{{-14}}}}{{{sci(K, 2)}}} \\approx {sci(1e-14 / K)}$.")
    if w == 2: p = R.choice([x / 100 for x in range(215, 1085, 7)]); q = R.random() < .5; return ph(R, f"At 25 °C {'an acid has p$K_a$' if q else 'a base has p$K_b$'} = {p:.2f}. What is {'p$K_b$ of its conjugate base' if q else 'p$K_a$ of its conjugate acid'}?", 14 - p, [p, 7 + p if p < 7 else p - 7, 14 - p + 1], f"p$K_a$ + p$K_b$ = 14, so $14 - {p:.2f} = {14 - p:.2f}$.")
    c = R.choice(CC); a, b, K, nm = R.choice(WA); kb = 1e-14 / K; x = (kb * c) ** .5
    if x / c > .05 or x < 2e-6: return None
    return ph(R, f"What is the pH of a {cn(c)} M solution of the sodium salt of {nm} at 25 °C? $K_a$ of the acid is ${sci(K, 2)}$.", 14 + L10(x), [-L10(x), -L10((K * c) ** .5), 7.0], f"The ion {f_(b)} is a weak base: $K_b = \\frac{{1.0 \\times 10^{{-14}}}}{{{sci(K, 2)}}} \\approx {sci(kb)}$. ${OHM} = \\sqrt{{K_b \\cdot {cn(c)}}} \\approx {sci(x)}$ M, and the pH is about {14 + L10(x):.2f}.")
@tpl("ag_wrank", 1)
def _(R):
    q = R.sample(WA, 4); w = R.randrange(4); z = sorted(q, key=lambda x: x[2]); data = ", ".join(f"{f_(x[0])} ${sci(x[2], 2)}$" for x in q); st = f"The values of $K_a$ are: {data}. "
    if w == 0: return mc(st + "Which acid is the strongest?", f_(z[-1][0]), [f_(x[0]) for x in z[:-1]], "The greater $K_a$, the stronger the acid.")
    if w == 1: return mc(st + "Which ion is the strongest base?", f_(z[0][1]), [f_(x[1]) for x in z[1:]], "The weaker the acid, the stronger its conjugate base.")
    if w == 2: return mc(st + "Which 0.1 M solution has the highest pH?", f_(z[0][0]), [f_(x[0]) for x in z[1:]], "The weakest acid gives the smallest concentration of H⁺ at the same concentration.")
    a, b = R.sample(q, 2); g = a[2] > b[2]; r = a[2] / b[2]; return mc(f"$K_a$ of {f_(a[0])} is ${sci(a[2], 2)}$, and $K_a$ of {f_(b[0])} is ${sci(b[2], 2)}$. What is true of the equilibrium {rn(a[0] + ' + ' + b[1] + ' <-> ' + a[1] + ' + ' + b[0])}?", f"$K {'>' if g else '<'} 1$, because {f_(a[0])} is a {'stronger' if g else 'weaker'} acid than {f_(b[0])}", [f"$K {'<' if g else '>'} 1$, because {f_(a[0])} is a {'stronger' if g else 'weaker'} acid than {f_(b[0])}", f"$K {'<' if g else '>'} 1$, because {f_(a[0])} is a {'weaker' if g else 'stronger'} acid than {f_(b[0])}", "$K = 1$, because both acids are weak"], f"The equilibrium lies on the side of the weaker acid. $K = \\frac{{{sci(a[2], 2)}}}{{{sci(b[2], 2)}}} \\approx {sci(r)}$.")
CJ = [("HF", "F^-"), ("HSO4^-", "SO4^2-"), ("H2SO4", "HSO4^-"), ("NH4^+", "NH3"), ("H2O", "OH^-"), ("H3O^+", "H2O"), ("HCO3^-", "CO3^2-"), ("H2CO3", "HCO3^-"), ("H2PO4^-", "HPO4^2-"), ("H3PO4", "H2PO4^-"), ("HPO4^2-", "PO4^3-"), ("H2S", "HS^-"), ("HS^-", "S^2-"), ("HCN", "CN^-"), ("HClO", "ClO^-"), ("CH3NH3^+", "CH3NH2"), ("CH3COOH", "CH3COO^-"), ("HNO2", "NO2^-"), ("H2SO3", "HSO3^-"), ("NH3", "NH2^-")]
@tpl("ag_wconj", 1)
def _(R):
    i = R.randrange(len(CJ)); a, b = CJ[i]; w = R.randrange(3); up = {y: x for x, y in CJ}; dn = dict(CJ)
    if w == 0: o = [x for x in [up.get(a), dn.get(b), "H3O^+" if a != "H3O^+" else "H2", "OH^-", "H2"] if x and x not in (a, b)]; o = list(dict.fromkeys(o)); return mc(f"What is the conjugate base of {f_(a)}?", f_(b), [f_(x) for x in o[:3]], f"An acid loses one proton: {f_(a)} turns into {f_(b)}.") if len(o) >= 3 else None
    if w == 1: o = [x for x in [dn.get(b), up.get(a), "H3O^+", "OH^-", "H2"] if x and x not in (a, b)]; o = list(dict.fromkeys(o)); return mc(f"What is the conjugate acid of {f_(b)}?", f_(a), [f_(x) for x in o[:3]], f"A base takes one proton: {f_(b)} turns into {f_(a)}.") if len(o) >= 3 else None
    (a1, b1), (a2, b2) = CJ[i], R.choice([x for x in CJ if x[0] not in (a, b) and x[1] not in (a, b)]); return mc(f"In the reaction {rn(a1 + ' + ' + b2 + ' <-> ' + b1 + ' + ' + a2)}, which two particles act as acids?", f"{f_(a1)} and {f_(a2)}", [f"{f_(a1)} and {f_(b1)}", f"{f_(b2)} and {f_(b1)}", f"{f_(b2)} and {f_(a2)}"], f"An acid gives a proton. In the forward direction {f_(a1)} gives it, in the reverse direction {f_(a2)}.")
STR = [("`HClO2`", "`HClO`", "It has more oxygen atoms, which pull electrons from the O–H bond"), ("`HClO`", "`HBrO`", "Chlorine is more electronegative than bromine and pulls electrons from the O–H bond"), ("`HBrO`", "`HIO`", "Bromine is more electronegative than iodine and pulls electrons from the O–H bond"), ("`HBr`", "`HF`", "Its bond with hydrogen is longer and weaker"), ("`H2S`", "`H2O`", "Its bond with hydrogen is longer and weaker"), ("`CCl3COOH`", "`CH3COOH`", "The chlorine atoms pull electrons from the O–H bond and make the ion more stable"), ("`HNO3`", "`HNO2`", "It has more oxygen atoms, which pull electrons from the O–H bond"), ("`H2SO4`", "`H2SO3`", "It has more oxygen atoms, which pull electrons from the O–H bond"), ("`CHCl2COOH`", "`CH2ClCOOH`", "It has more chlorine atoms, which pull electrons from the O–H bond")]
@tpl("ag_wstr", 2)
def _(R):
    c = lambda s: re.sub(r"`([^`]+)`", lambda m: f_(m[1]), s); i = R.randrange(len(STR)); a, b, y = STR[i]; w = R.randrange(2); al = ["Its molar mass is greater", "Its molecule has more electrons in all", "It is always more concentrated"]; p = [a, b] if w else [b, a]
    return mc(c(f"Why is {a} a stronger acid than {b}?"), y, al if "longer" in y else al[:2] + ["Its bond with hydrogen is stronger"], "The more easily the bond with hydrogen breaks and the more stable the ion that is left, the stronger the acid.") if w else mc(c(f"Which is the stronger acid, {p[0]} or {p[1]}, and why?"), c(f"{a}. {y}"), [c(f"{b}. Its bond with hydrogen is stronger"), c(f"{b}. Its ion is less stable"), "Both are equally strong, because both contain hydrogen"], "The more easily the bond with hydrogen breaks and the more stable the ion that is left, the stronger the acid.")
cd("ag_wdeck", 2, [
 ("A weak acid is diluted with water. What happens to the percent of ionized molecules?", "It grows", ["It falls", "It does not change", "It becomes zero"], "The concentration of `H^+` falls, but a larger share of the acid breaks up."),
 ("Solutions of `HCl` and `CH3COOH` have the same volume and concentration. How much `NaOH` is needed to neutralize each?", "The same amount", ["More for `HCl`", "More for `CH3COOH`", "None for `CH3COOH`"], "All the `H^+` of the weak acid reacts in the end."),
 ("Solutions of `HCl` and `CH3COOH` have the same pH. Which has the greater concentration?", "`CH3COOH`", ["`HCl`", "They are equal", "It cannot be known"], "Only a small share of the weak acid is ionized."),
 ("Which 0.1 M solution is basic?", "`NaF`", ["`NaCl`", "`NH4Cl`", "`KNO3`"], "`F^-` is the conjugate base of a weak acid."),
 ("Which 0.1 M solution is acidic?", "`NH4NO3`", ["`NaNO3`", "`NaCN`", "`K2CO3`"], "`NH4^+` is a weak acid, and `NO3^-` is neutral."),
 ("Which 0.1 M solution is neutral?", "`KBr`", ["`KF`", "`NH4Br`", "`KCN`"], "Both ions come from a strong base and a strong acid."),
 ("For `H3PO4`, which is true?", "$K_{a1} > K_{a2} > K_{a3}$", ["$K_{a1} < K_{a2} < K_{a3}$", "$K_{a1} = K_{a2} = K_{a3}$", "$K_{a3}$ is zero"], "It is harder to take a proton from a particle that is already negative."),
 ("Which ion can act both as an acid and as a base?", "`HCO3^-`", ["`CO3^2-`", "`Cl^-`", "`NH4^+`"], "It can give a proton (`CO3^2-`) or take one (`H2CO3`)."),
 ("Why is the ion `Cl^-` neutral in water?", "It is the conjugate base of a strong acid and does not take protons from water", ["It has no charge", "It reacts with `Na^+`", "It is a strong base"], "The stronger the acid, the weaker its conjugate base."),
 ("What is mostly present in a 0.1 M solution of a weak acid HA, apart from water?", "Molecules of HA", ["Ions `H^+` and A⁻", "Ions `OH^-`", "Only ions A⁻"], "Only a few percent of the molecules break up."),
 ("Why is a solution of `Al(NO3)3` acidic?", "Water molecules around the small ion `Al^3+` lose protons", ["`NO3^-` is a strong acid", "`Al^3+` contains hydrogen", "Aluminum reacts with `NO3^-`"], "The high charge of the ion pulls electrons from the O–H bonds."),
])
# ================= 8.3 buffers =================
PK = {a: -L10(K) for a, _, K, _ in WA}; BUF = [(a, b, K, nm, "Na" + b.split("^")[0] if not b.startswith(("HCOO", "CH3COO", "C6H5COO", "C2H5COO", "C3H5O3")) else b.split("^")[0] + "Na") for a, b, K, nm in WA] + [("NH4^+", "NH3", 5.6e-10, "ammonium ion", "NH3")]
lgf = lambda a, b: rf"\log\frac{{{a}}}{{{b}}}"
@tpl("ag_hh", 2)
def _(R):
    a, b, K, nm, sa = R.choice(BUF); pk = -L10(K); c1, c2 = R.choice(CC[:-1]), R.choice(CC[:-1]); v = pk + L10(c2 / c1); w = R.randrange(3)
    if not .1 <= c2 / c1 <= 10 or 10 ** -v > c1 / 20: return None
    if w < 2: return ph(R, f"A solution contains {cn(c1)} M {f_(a)} and {cn(c2)} M {f_(b)}. $K_a$ of {f_(a)} is ${sci(K, 2)}$. What is the pH?", v, [pk + L10(c1 / c2) if c1 != c2 else 14 - pk, pk if c1 != c2 else pk + 1, -L10((K * c1) ** .5)], f"p$K_a$ $= -{LG}({sci(K, 2)}) \\approx {pk:.2f}$. pH $= {pk:.2f} + {lgf(cn(c2), cn(c1))} \\approx {v:.2f}$.")
    r = R.choice([1, 2, 3, 4, 5, 10, F(1, 2), F(1, 4), F(1, 5), F(1, 10), F(1, 3)]); v = pk + L10(r); q = f"the concentration of {f_(b)} is {'equal to' if r == 1 else n_(r) + ' times as great as' if r > 1 else n_(1 / r) + ' times smaller than'} that of {f_(a)}"; return ph(R, f"A buffer contains {f_(a)} ($K_a = {sci(K, 2)}$) and {f_(b)}, and {q}. What is the pH?", v, [pk - L10(r) if r != 1 else 7.0, pk if r != 1 else pk + 1, 14 - v], f"pH = p$K_a$ $+ {LG}{{{fr(F(r))}}} \\approx {pk:.2f} {'+' if r >= 1 else '-'} {abs(L10(r)):.2f} \\approx {v:.2f}$.")
@tpl("ag_hhr", 3)
def _(R):
    a, b, K, nm, sa = R.choice(BUF); pk = -L10(K); d = R.choice([-1, -.8, -.6, -.5, -.3, .3, .5, .6, .8, 1]); p = round(pk + d, 2); r = 10 ** (p - pk); w = R.randrange(2); q = rf"\frac{{{br(b)[1:-1]}}}{{{br(a)[1:-1]}}}"
    if w == 0: return ax(R, f"What must the ratio ${q}$ be in a buffer with a pH of {p:.2f}? $K_a$ of {f_(a)} is ${sci(K, 2)}$.", r, [1 / r, abs(p - pk), r * 2, r / 2], f"${LG} {q} = $ pH $-$ p$K_a$ $= {p:.2f} - {pk:.2f} = {p - pk:.2f}$, so the ratio is $10^{{{p - pk:.2f}}} \\approx {sci(r)}$.")
    c = R.choice([.1, .2, .5, 1, .4, .25]); v = c * r; return ax(R, f"How many moles of {f_(sa)} must be dissolved in 1 L of a {cn(c)} M solution of {f_(a)} to get a pH of {p:.2f}? $K_a$ of {f_(a)} is ${sci(K, 2)}$. The volume does not change.", v, [c / r, c, v * 2, v / 2], f"${LG} {q} = {p:.2f} - {pk:.2f} = {p - pk:.2f}$, so the ratio is {sci(r)}. ${cn(c)} \\cdot {sci(r)} \\approx {sci(v)}$ mol.", U("mol")) if not a.endswith("+") else None
@tpl("ag_hhmix", 2)
def _(R):
    a, b, K, nm, sa = R.choice([x for x in BUF if x[0] not in ("C3H6O3",)]); acid = a if not a.endswith("+") else "NH4Cl"; st = lambda x, y, n=None: f"{f_(x)} and {f_(y)}"; w = R.randrange(2)
    if w == 0: good = [st(acid, sa)]; bad = [st("HCl", "NaCl"), st("HCl", "NaOH"), st("HNO3", "KNO3"), st("NaOH", "NaCl"), st("KOH", "KBr"), st("HBr", "KBr"), st("NaCl", "KNO3")]; return mc("Equal amounts of two substances are dissolved in water. Which pair makes a buffer?", good[0], R.sample(bad, 3), f"A buffer contains a weak acid and its conjugate base: {f_(a)} and {f_(b)}.")
    n = R.choice([.1, .2, .4, .6, 1]); h = round(n / 2, 2); nn = cn(n); hh = cn(h); ok_, opt = (f"{nn} mol of {f_(acid)} and {hh} mol of {f_('NaOH')}", [f"{nn} mol of {f_(acid)} and {nn} mol of {f_('NaOH')}", f"{hh} mol of {f_(acid)} and {nn} mol of {f_('NaOH')}", f"{nn} mol of {f_('HCl')} and {hh} mol of {f_('NaOH')}"]) if R.random() < .5 else (f"{nn} mol of {f_(sa)} and {hh} mol of {f_('HCl')}", [f"{nn} mol of {f_(sa)} and {nn} mol of {f_('HCl')}", f"{hh} mol of {f_(sa)} and {nn} mol of {f_('HCl')}", f"{nn} mol of {f_('NaOH')} and {hh} mol of {f_('HCl')}"])
    return mc("Which mixture in 1 L of water becomes a buffer after the reaction?", ok_, opt, f"The strong {'base' if 'NaOH' in ok_ else 'acid'} turns half of {f_(acid) if 'NaOH' in ok_ else f_(sa)} into its conjugate partner, so both {f_(a)} and {f_(b)} are present.")
@tpl("ag_hhadd", 3)
def _(R):
    a, b, K, nm, sa = R.choice(BUF); pk = -L10(K); n1, n2 = R.choice([F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1, F(1, 4)]), R.choice([F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1, F(1, 4)]); d = R.choice([F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(3, 100), F(3, 20)]); ba = R.random() < .5
    if d >= min(n1, n2): return None
    x, y = (n1 - d, n2 + d) if ba else (n1 + d, n2 - d); v = pk + L10(y / x); s, z = ("NaOH", "HCl") if ba else ("HCl", "NaOH")
    return ph(R, f"1 L of a buffer contains {n_(n1)} mol of {f_(a)} and {n_(n2)} mol of {f_(b)}. {n_(d)} mol of {f_(s)} is added, and the volume does not change. $K_a$ of {f_(a)} is ${sci(K, 2)}$. What is the pH now?", v, [pk + L10(F(n2) / n1), pk + L10((n2 - d) / (n1 + d)) if ba else pk + L10((n2 + d) / (n1 - d)), pk, 14 + L10(d) if ba else -L10(d)], f"{f_(s)} turns {n_(d)} mol of {f_(a if ba else b)} into {f_(b if ba else a)}: {n_(x)} mol of {f_(a)} and {n_(y)} mol of {f_(b)}. pH $= {pk:.2f} + {lgf(n_(y), n_(x))} \\approx {v:.2f}$.")
@tpl("ag_hhmake", 3)
def _(R):
    a, b, K, nm, sa = R.choice(BUF[:-1]); pk = -L10(K); c = R.choice([F(1, 10), F(1, 5), F(1, 2), F(1, 4)]); v1, v2 = R.choice([20, 25, 30, 40, 50, 60, 100]), R.choice([5, 10, 15, 20, 25, 30, 40, 50])
    if v2 >= v1 or F(v2, v1 - v2) > 10 or F(v2, v1 - v2) < F(1, 10): return None
    v = pk + L10(F(v2, v1 - v2)); na, nb = v1 * c, v2 * c; return ph(R, f"{v1} mL of a {n_(c)} M solution of {f_(a)} ($K_a = {sci(K, 2)}$) is mixed with {v2} mL of a {n_(c)} M solution of {f_('NaOH')}. What is the pH?", v, [pk + L10(F(v2, v1)), pk - L10(F(v2, v1 - v2)) if v2 * 2 != v1 else 7.0, pk if v2 * 2 != v1 else pk + .5], f"{n_(na)} mmol of {f_(a)} reacts with {n_(nb)} mmol of {f_('OH^-')}: {n_(nb)} mmol of {f_(b)} forms and {n_(na - nb)} mmol of {f_(a)} is left. pH $= {pk:.2f} + {lgf(n_(nb), n_(na - nb))} \\approx {v:.2f}$.")
@tpl("ag_hhpick", 2)
def _(R):
    q = R.sample(BUF, 4); g = R.choice(q); p = round(-L10(g[2]) + R.choice([-.4, -.3, -.2, 0, .1, .2, .3, .4]), 1)
    if any(abs(-L10(x[2]) - p) < 1 for x in q if x is not g): return None
    return mc(f"A buffer with a pH of {p:.1f} is needed. Which acid and its conjugate base are the best choice?", f"{f_(g[0])}, $K_a = {sci(g[2], 2)}$", [f"{f_(x[0])}, $K_a = {sci(x[2], 2)}$" for x in q if x is not g], f"A buffer works best when its pH is close to p$K_a$. For {f_(g[0])} p$K_a$ is {-L10(g[2]):.2f}.")
@tpl("ag_hhcap", 2)
def _(R):
    w = R.randrange(2); a, b, K, nm, sa = R.choice(BUF); c = R.sample([.01, .05, .1, .2, .5, 1, .25], 4); f = lambda x: f"{cn(x)} M {f_(a)} and {cn(x)} M {f_(b)}"
    if w == 0: return mc("Equal volumes of four buffers are given. To which can the most strong acid be added before its pH changes greatly?", f(max(c)), [f(x) for x in c if x != max(c)], "The capacity of a buffer grows with the amounts of its two parts. The pH of all four is the same.")
    x, y = R.choice([(.1, .5), (.05, .3), (.1, .4), (.02, .2), (.1, .9)]); acid = R.random() < .5; c1, c2 = (x, y) if acid else (y, x); return mc(f"A buffer contains {cn(c1)} M {f_(a)} and {cn(c2)} M {f_(b)}. Against what does it work better?", f"Against an added strong {'acid' if acid else 'base'}, because it has more {f_(b if acid else a)}", [f"Against an added strong {'base' if acid else 'acid'}, because it has more {f_(b if acid else a)}", "Equally well against both", "Against neither, because the concentrations are not equal"], f"A strong acid is taken up by {f_(b)}, a strong base by {f_(a)}. The larger part lasts longer.")
cd("ag_hhdeck", 1, [
 ("What is a buffer?", "A solution whose pH changes little when a small amount of acid or base is added", ["A solution with a pH of exactly 7", "A solution of a strong acid and its salt", "A solution that does not conduct current"], "It contains a weak acid and its conjugate base in similar amounts."),
 ("A small amount of `HCl` is added to a buffer of `CH3COOH` and `CH3COO^-`. Which particle takes up `H^+`?", "`CH3COO^-`", ["`CH3COOH`", "`Cl^-`", "`OH^-` only"], "`CH3COO^- + H^+ -> CH3COOH`."),
 ("A small amount of `NaOH` is added to a buffer of `CH3COOH` and `CH3COO^-`. What happens?", "`CH3COOH + OH^- -> CH3COO^- + H2O`", ["`CH3COO^- + H^+ -> CH3COOH`", "`Na^+` takes up the base", "Nothing, because the pH is constant"], "The weak acid of the buffer removes `OH^-`."),
 ("When is the pH of a buffer equal to p$K_a$?", "When the concentrations of the acid and its conjugate base are equal", ["When only the acid is present", "When the solution is neutral", "When the buffer is very dilute"], "Then the logarithm of the ratio is zero."),
 ("A buffer is diluted with an equal volume of water. What happens to its pH?", "It hardly changes", ["It rises by 1", "It falls by 1", "It becomes 7"], "The ratio of the two parts stays the same. But the capacity becomes smaller."),
 ("Which pair is a buffer in blood?", "`H2CO3` and `HCO3^-`", ["`HCl` and `Cl^-`", "`NaOH` and `Na^+`", "`H2SO4` and `SO4^2-`"], "It keeps the pH of blood near 7.4."),
 ("The pH of a buffer is lower than p$K_a$. What is true?", "There is more of the acid than of its conjugate base", ["There is more of the conjugate base", "Both are equal", "It is not a buffer"], "The logarithm of the ratio is negative."),
 ("In what range does a buffer work well?", "Within about 1 unit of its p$K_a$", ["At any pH", "Only at pH 7", "Within about 5 units of its p$K_a$"], "Then the ratio of the two parts lies between 0.1 and 10."),
 ("So much `NaOH` is added to a buffer that no weak acid is left. What happens with more `NaOH`?", "The pH rises sharply", ["The pH stays the same", "The pH falls", "New acid forms"], "The capacity of the buffer is used up."),
 ("Why do `HCl` and `NaCl` not make a buffer?", "`Cl^-` is too weak a base to take up `H^+`", ["`NaCl` does not dissolve", "`HCl` is a weak acid", "The solution is neutral"], "The acid of a buffer must be weak."),
])
# ================= 8.4 titration curves =================
def tpH(kind, K, ca, va, cb, v):
    """pH while a strong titrant (cb) is added to va mL of the solution (ca); kind: sa, wa (acid), wb (base)."""
    na, nb, V = ca * va, cb * v, va + v; kw = 1e-14
    if kind == "sa": d = (na - nb) / V; h = (d + (d * d + 4 * kw) ** .5) / 2 if d >= 0 else kw / ((-d + (d * d + 4 * kw) ** .5) / 2); return -L10(h)
    if kind == "sb": return 14 - tpH("sa", K, ca, va, cb, v)
    if kind == "wb": return 14 - tpH("wa", K, ca, va, cb, v)
    lo, hi = 0.0, 14.0
    for _ in range(60):
        m = (lo + hi) / 2; h = 10 ** -m; z = h + nb / V - kw / h - na / V * K / (K + h)
        if z > 0: lo = m
        else: hi = m
    return lo
TK = [("wa", "weak acid", "strong base"), ("sa", "strong acid", "strong base"), ("wb", "weak base", "strong acid"), ("sb", "strong base", "strong acid")]
@tpl("ag_tcurve", 2)
def _(R):
    kind, s, t = R.choice(TK + TK[:1]); ca = R.choice([.1, .2]); va, ve = R.choice([20, 25, 40]), R.choice([10, 20, 24, 30]); K = R.choice([1e-4, 1e-5, 3e-5, 1e-6, 5e-6]); cb = ca * va / ve; pts = sorted({round(ve * i / 20, 2) for i in range(31)} | {round(ve * (1 + d), 2) for d in (-.02, -.01, -.005, 0, .005, .01, .02)}); g = dict(x=[0, round(ve * 1.5)], y=[0, 14], l=[[[v, round(tpH(kind, K, ca, va, cb, v), 2)] for v in pts]], xl="added, mL", yl="pH"); eq, hf = tpH(kind, K, ca, va, cb, ve), tpH(kind, K, ca, va, cb, ve / 2); w = R.randrange(5); st = "The graph shows a titration curve. "; weak = kind[0] == "w"
    if w == 0: n = {k: f"A {a} is titrated with a {b}" for k, a, b in TK}; return mc(st + f"The steep part is at {ve} mL, and the pH at its middle is {eq:.1f}. What was titrated?", n[kind], [n[k] for k in n if k != kind], f"The pH {'rises, so a base is added' if kind[1] == 'a' else 'falls, so an acid is added'}. At the equivalence point the pH is {'7, so both are strong' if not weak else 'above 7, so the acid is weak' if kind == 'wa' else 'below 7, so the base is weak'}.", g=g)
    if w == 1: return iw(R, st + "What volume is added at the equivalence point?", ve, [ve // 2, round(ve * 1.5), ve + 5, ve - 4], f"It is the middle of the steep part: {ve} mL.", " mL", g=g)
    if w == 2 and weak: v = hf; return ph(R, st + f"The steep part is at {ve} mL. At {n_(F(ve, 2))} mL the pH is {hf:.2f}. What is {'p$K_a$ of the acid' if kind == 'wa' else 'p$K_a$ of the conjugate acid of the base'}?", v, [eq, 14 - v, v / 2], f"At half of the equivalence volume the two partners have equal concentrations, so pH = p$K_a$ = {v:.2f}.", g=g)
    if w == 3 and weak: return mc(st + f"The steep part is at {ve} mL. In which part does the solution work as a buffer?", f"Around {n_(F(ve, 2))} mL", [f"Around {ve} mL", f"Around {n_(F(ve * 7, 5))} mL", "At 0 mL"], "There the weak partner and its conjugate are both present in large amounts, and the curve is nearly flat.", g=g)
    c0 = sf(ca); return an(R, st + f"{va} mL of a solution was titrated with a {n_(sf(cb))} M titrant, and both react 1 : 1. The steep part is at {ve} mL. What was the concentration of the solution?", c0, [sf(cb) if sf(cb) != c0 else c0 * 2, sf(cb * va / ve) if va != ve else c0 / 2, c0 * 3], f"$c = \\frac{{{n_(sf(cb))} \\cdot {ve}}}{{{va}}} \\approx {n_(c0)}$ M.", MO, g=g)
INDI = [("Methyl orange", 3.1, 4.4), ("Methyl red", 4.4, 6.2), ("Bromothymol blue", 6.0, 7.6), ("Phenolphthalein", 8.2, 10.0), ("Alizarin yellow", 10.1, 12.0), ("Thymol blue (first change)", 1.2, 2.8)]
@tpl("ag_tind", 1)
def _(R):
    w = R.randrange(3); rg = lambda i: f"{i[0]}, pH {i[1]:.1f}–{i[2]:.1f}"
    if w < 2: i = R.choice(INDI[:4]); p = round(R.uniform(i[1] + .2, i[2] - .2), 1); o = [x for x in INDI if x != i and not x[1] - .6 <= p <= x[2] + .6]; return mc(f"The pH at the equivalence point of a titration is {p:.1f}. Which indicator fits best?", rg(i), [rg(x) for x in R.sample(o, 3)], "The color must change in the steep part of the curve, near the equivalence point.") if len(o) >= 3 else None
    pk = R.choice([x / 10 for x in range(35, 100, 3)]); K = 10 ** -pk; a, b = R.choice([("yellow", "blue"), ("red", "yellow"), ("colorless", "pink"), ("yellow", "red")]); up = R.random() < .5; p = pk + (2 if up else -2); return mc(f"An indicator HIn is {a}, and its ion In⁻ is {b}. Its p$K_a$ is {pk:.1f}. What color does it have at pH {p:.1f}?", (b if up else a).capitalize(), [(a if up else b).capitalize(), f"A mixture of {a} and {b} in equal parts", "It has no color at any pH" if "colorless" not in (a, b) else "Green"], f"The pH is {'higher' if up else 'lower'} than p$K_a$ by 2, so almost all of it is {'In⁻' if up else 'HIn'}.")
@tpl("ag_tspec", 2)
def _(R):
    a, b, K, nm, sa = R.choice(BUF[:-1]); c = R.choice([F(1, 10), F(1, 5)]); ve = R.choice([20, 25, 30, 40, 50]); w = R.randrange(4); sp = [[a], [a, b, "Na^+"], [b, "Na^+"], [b, "Na^+", "OH^-"]]; v = [0, R.choice([5, 10, ve // 2]), ve, ve + R.choice([10, 15, 20])][w]; f = lambda q: (", ".join(f_(x) for x in q[:-1]) + " and " if len(q) > 1 else "") + f_(q[-1]); al = [f(x) for i, x in enumerate(sp) if i != w] + [f([a, "Na^+", "OH^-"])]
    return mc(f"{ve} mL of a {n_(c)} M solution of {f_(a)}, a weak acid, is titrated with a {n_(c)} M solution of {f_('NaOH')}. Which particles are present in large amounts, apart from water, when {v} mL of {f_('NaOH')} has been added?", f(sp[w]), R.sample(al, 3), f"The equivalence point is at {ve} mL. " + ["Before the titration almost all of the weak acid is in the form of molecules.", f"Before this point a part of {f_(a)} has turned into {f_(b)}.", f"At this point all of {f_(a)} has turned into {f_(b)}.", f"After this point there is {f_('OH^-')} left over."][w])
@tpl("ag_tpart", 3)
def _(R):
    a, (b, k) = R.choice(SA), R.choice([x for x in SB if x[1] == 1]); c = R.choice([F(1, 10), F(1, 5), F(1, 20)]); v1, v2 = R.choice([20, 25, 30, 40, 50]), R.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60])
    if v1 == v2: return None
    d = float(c * (v1 - v2)); x = abs(d) / (v1 + v2); v = -L10(x) if d > 0 else 14 + L10(x); return ph(R, f"{v1} mL of a {n_(c)} M solution of {f_(a)} is titrated with a {n_(c)} M solution of {f_(b)}. What is the pH after {v2} mL has been added?", v, [-L10(c), 14 - v, -L10(abs(d) / v1) if d > 0 else 14 + L10(abs(d) / v1), 7.0], f"{n_(sf(abs(d)))} mmol of {f_('H^+') if d > 0 else f_('OH^-')} is left over in {v1 + v2} mL: ${sci(x)}$ M. The pH is about {v:.2f}.")
@tpl("ag_teq", 3)
def _(R):
    a, b, K, nm, sa = R.choice(BUF[:-1]); c = R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), 1]); v = R.choice([20, 25, 30, 40, 50]); cs = float(c) / 2; kb = 1e-14 / K; x = (kb * cs) ** .5; w = R.randrange(3); p = 14 + L10(x)
    if x / cs > .05 or x < 1e-6: return None
    if w < 2: return ph(R, f"{v} mL of a {n_(c)} M solution of {f_(a)} ($K_a = {sci(K, 2)}$) is titrated with a {n_(c)} M solution of {f_('NaOH')}. What is the pH at the equivalence point at 25 °C?", p, [7.0, 14 - p, -L10(K), p + 1.2], f"At this point there is {br(b)} $= \\frac{{{n_(c)}}}{{2}} = {n_(F(c) / 2)}$ M. $K_b = \\frac{{K_w}}{{K_a}} \\approx {sci(kb)}$, ${OHM} = \\sqrt{{{sci(kb)} \\cdot {n_(F(c) / 2)}}} \\approx {sci(x)}$ M, and the pH is about {p:.2f}.")
    return ph(R, f"{v} mL of a {n_(c)} M solution of {f_(a)} ($K_a = {sci(K, 2)}$) is titrated with a {n_(c)} M solution of {f_('NaOH')}. What is the pH when {n_(F(v, 2))} mL has been added?", -L10(K), [7.0, p, -L10((K * float(c)) ** .5)], f"Half of the acid has turned into {f_(b)}, so the two concentrations are equal and pH = p$K_a$ $\\approx {-L10(K):.2f}$.")
cd("ag_tdeck", 2, [
 ("What is the equivalence point?", "The point where the added substance has reacted exactly with all of the other one", ["The point where the indicator is added", "The point where the pH is 7 in all cases", "The start of the titration"], "The pH there depends on the salt that has formed."),
 ("What is the pH at the equivalence point when a weak acid is titrated with a strong base?", "Above 7", ["Exactly 7", "Below 7", "0"], "The conjugate base of the weak acid takes protons from water."),
 ("What is the pH at the equivalence point when a weak base is titrated with a strong acid?", "Below 7", ["Exactly 7", "Above 7", "14"], "The conjugate acid of the base gives protons."),
 ("Equal volumes and concentrations of a strong and a weak acid are titrated with the same `NaOH`. What is the same?", "The volume at the equivalence point", ["The pH at the start", "The pH at the equivalence point", "The whole curve"], "The number of moles of acid is the same."),
 ("How does the curve of a weak acid start, compared with a strong acid of the same concentration?", "At a higher pH", ["At a lower pH", "At the same pH", "At pH 7"], "Less `H^+` is in the solution."),
 ("How many steep parts does the titration curve of `H2C2O4`, an acid with two protons, have?", "2", ["1", "3", "None"], "Each proton has its own equivalence point."),
 ("Why is phenolphthalein good for titrating acetic acid with `NaOH`?", "It changes color at a pH of about 8 to 10, near the equivalence point", ["It changes color at a pH of 4", "It is an acid", "It reacts with acetic acid first"], "The equivalence point of a weak acid is above 7."),
 ("What is found at the half-equivalence point of the titration of a weak acid?", "pH = p$K_a$", ["pH = 7", "pH = 0", "pH = $K_a$"], "Half of the acid has turned into its conjugate base."),
 ("Which quantity can be read from the curve of an unknown weak acid of known mass?", "Its molar mass and its p$K_a$", ["Only its color", "Its density", "Its boiling point"], "The equivalence volume gives the moles, the half-equivalence point gives p$K_a$."),
 ("Why should only a few drops of indicator be used?", "The indicator is a weak acid itself and uses up some titrant", ["The indicator is poisonous", "The indicator changes $K_w$", "More drops would stop the reaction"], "A large amount would change the result."),
 ("The end point is passed, and the solution is deep pink. How does this change the concentration found for the acid?", "It is too high", ["It is too low", "It does not change", "It becomes zero"], "The volume of base read from the buret is too large."),
])
