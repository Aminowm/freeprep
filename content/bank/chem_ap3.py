"""Chemistry, part 8: AP Chemistry, units 5-6 (rates of reactions, heat). English only."""
from .core import *
from .phys import n_, m_, ok, an, U
from .chem import *
from .chem_ap import *
from .chem_ap2 import f_, br, sci, GRX
from .phys_em2 import comp
import math
MS_ = U("M/s"); S1 = U("s⁻¹"); SEC = U("s"); MIN = U("min")
rn = lambda t: Rx(t).tex()
# ================= 5.1 rate laws =================
RR = ["2N2O5 -> 4NO2 + O2", "N2 + 3H2 -> 2NH3", "4NH3 + 5O2 -> 4NO + 6H2O", "2NO + O2 -> 2NO2", "2H2O2 -> 2H2O + O2", "2SO2 + O2 -> 2SO3", "2HI -> H2 + I2", "C3H8 + 5O2 -> 3CO2 + 4H2O", "2O3 -> 3O2", "H2 + I2 -> 2HI", "4PH3 -> P4 + 6H2", "2NOBr -> 2NO + Br2", "CH4 + 2O2 -> CO2 + 2H2O"]
@tpl("ae_rel", 1)
def _(R):
    t = R.choice(RR); r = Rx(t); al = [(k, f, -1) for k, f in r.l] + [(k, f, 1) for k, f in r.r]; (k1, a, s1), (k2, b, s2) = R.sample(al, 2); u = R.choice([F(1, 1000), F(2, 1000), F(3, 1000), F(5, 1000), F(1, 100), F(2, 100), F(3, 100), F(5, 100), F(1, 10), F(1, 5)]); va, vb = u * k1, u * k2
    if k1 == k2: return None
    vr = lambda s: "used up" if s < 0 else "formed"
    return an(R, f"In the reaction {rn(t)} the substance {f_(a)} is {vr(s1)} at a rate of {n_(va)} M/s. At what rate is {f_(b)} {vr(s2)}?", vb, [va, va * F(k1, k2), va * k2, u], rf"The rates are in the ratio of the coefficients: ${n_(va)} \cdot \frac{{{k2}}}{{{k1}}} = {n_(vb)}$ M/s.", MS_)
# Real reactions keep their measured orders. The others are named with letters.
RQ = [("2NO + O2 -> 2NO2", "NO", "O2", 2, 1), ("2NO + H2 -> N2O + H2O", "NO", "H2", 2, 1), ("2NO + Cl2 -> 2NOCl", "NO", "Cl2", 2, 1), ("2NO2 + F2 -> 2NO2F", "NO2", "F2", 1, 1), ("S2O8^2- + 2I^- -> 2SO4^2- + I2", "S2O8^2-", "I^-", 1, 1), ("2ClO2 + 2OH^- -> ClO3^- + ClO2^- + H2O", "ClO2", "OH^-", 2, 1)]
RG_ = [("A + B -> C", "A", "B"), ("2A + B -> 2C", "A", "B"), ("A + 2B -> C", "A", "B"), ("X + Y -> Z", "X", "Y"), ("2X + Y -> Z", "X", "Y"), ("X + 2Y -> 2Z", "X", "Y"), ("A + B -> C + D", "A", "B")]
ORD = [(1, 1), (2, 1), (1, 2), (2, 0), (0, 2), (1, 0), (0, 1), (2, 1), (1, 1)]
def rq(R, ords=ORD):
    """a reaction as text, two reactants and their orders"""
    if R.random() < .35: t, a, b, m, n = R.choice(RQ); return rn(t), a, b, m, n
    t, a, b = R.choice(RG_); return "$\\mathrm{" + t.replace("->", "\\rightarrow") + "}$", a, b, *R.choice(ords)
law = lambda a, b, m, n: r"$\text{rate} = k" + "".join("" if p == 0 else rf"[\mathrm{{{tx(x)}}}]" + ("" if p == 1 else f"^{p}") for x, p in ((a, m), (b, n))) + "$"
@tpl("ae_init", 2)
def _(R):
    t, a, b, m, n = rq(R); x, y = R.choice([F(1, 10), F(1, 5), F(1, 100), F(1, 50), F(1, 20)]), R.choice([F(1, 10), F(1, 5), F(1, 100), F(1, 50), F(1, 20)]); j, l = R.choice([2, 3]), R.choice([2, 3]); r0 = R.choice([1, 2, 3, 4, 5]) * F(1, 10 ** R.choice([3, 4]))
    rows = [(x, y, r0), (x * j, y, r0 * j ** m), (x, y * l, r0 * l ** n)]
    if R.random() < .5: rows[2] = (x * j, y * l, r0 * j ** m * l ** n)
    tb = rf"| trial | $[\mathrm{{{tx(a)}}}]$, M | $[\mathrm{{{tx(b)}}}]$, M | rate, M/s |" + "\n|---|---|---|---|\n" + "\n".join(f"| {i + 1} | {n_(p)} | {n_(q)} | ${n_(r)}$ |" for i, (p, q, r) in enumerate(rows)); st = f"The initial rates of the reaction {t} were measured.\n\n{tb}\n\n"; both_ = rows[2][0] != x
    ex = f"Trials 1 and 2: {br(a)} is {j} times as great, and the rate is {j ** m if m else 1} times as great, so the order in {f_(a)} is {m}. Trials {'2' if both_ else '1'} and 3: {br(b)} is {l} times as great, and the rate is {l ** n if n else 1} times as great, so the order in {f_(b)} is {n}."; w = R.randrange(4)
    if w == 0: return mc(st + "What is the rate law?", law(a, b, m, n), [law(a, b, *z) for z in R.sample([z for z in [(1, 1), (2, 1), (1, 2), (2, 2), (1, 0), (0, 1), (2, 0), (0, 2)] if z != (m, n)], 3)], ex)
    if w == 1: o = R.choice([(a, m), (b, n), ("", m + n)]); return mc(st + (f"What is the order of the reaction with respect to {f_(o[0])}?" if o[0] else "What is the overall order of the reaction?"), str(o[1]), [str(z) for z in range(5) if z != o[1]][:3], ex + ("" if o[0] else f" The sum is {m + n}."))
    k = r0 / (x ** m * y ** n)
    if w == 2 and ok(k): return an(R, st + "What is the value of the rate constant?", k, [r0 / (x * y) if (m, n) != (1, 1) else k * x, k * 10, k / 10, k * 2], ex + rf" From trial 1: $k = \frac{{\text{{rate}}}}{{{law(a, b, m, n)[1:-1].split('= k')[1]}}} = {n_(k)}$.", U({0: "M/s", 1: "s⁻¹", 2: "M⁻¹s⁻¹", 3: "M⁻²s⁻¹"}[m + n]))
    p, q = R.choice([1, 2, 3]), R.choice([1, 2, 3]); v = r0 * p ** m * q ** n; return an(R, st + f"What is the initial rate when {br(a)} $= {n_(x * p)}$ M and {br(b)} $= {n_(y * q)}$ M?", v, [r0 * p * q, r0 * p ** n * q ** m, v * 2, r0], ex + f" Compared with trial 1, the rate changes ${p}^{m} \\cdot {q}^{n} = {p ** m * q ** n}$ times.", MS_) if p * q > 1 and ok(v) and (x * p, y * q) not in [(z[0], z[1]) for z in rows] else None
@tpl("ae_fact", 1)
def _(R):
    t, a, b, m, n = rq(R, [(1, 1), (2, 1), (1, 2), (2, 0), (1, 0), (2, 2)]); p, q = R.choice([1, 2, 3, F(1, 2), F(1, 3)]), R.choice([1, 2, 3, F(1, 2), 4]); k = F(p) ** m * F(q) ** n
    if p == q == 1: return None
    d = lambda x, y: "" if x == 1 else f"{br(y)} is {'doubled' if x == 2 else 'tripled' if x == 3 else 'made 4 times as great' if x == 4 else 'halved' if x == F(1, 2) else 'made 3 times smaller'}"; z = " and ".join(u for u in (d(p, a), d(q, b)) if u)
    return ratio_(R, f"A reaction has the rate law {law(a, b, m, n)}. What happens to the rate when {z}?", k, [F(p) * q, F(p) ** n * F(q) ** m, k * 2, k / 2], f"${fr(F(p)) if F(p).denominator == 1 else '(' + fr(F(p)) + ')'}^{m} \\cdot {fr(F(q)) if F(q).denominator == 1 else '(' + fr(F(q)) + ')'}^{n} = {fr(k)}$.")
def ratio_(R, stem, k, wrong, why):
    s = lambda x: "It does not change" if x == 1 else f"It becomes {n_(x) if ok(x) else sci(x)} times greater" if x > 1 else f"It becomes {n_(1 / x) if ok(1 / x) else sci(1 / x)} times smaller"; out = []
    for x in [F(w) for w in wrong] + [1 / k, k * 2, k * 4, F(1), k / 2]:
        if x != k and s(x) not in out: out.append(s(x))
    return mc(stem, s(k), out[:3], why)
@tpl("ae_unit", 2)
def _(R):
    U_ = {0: r"$\mathrm{M \cdot s^{-1}}$", 1: r"$\mathrm{s^{-1}}$", 2: r"$\mathrm{M^{-1} \cdot s^{-1}}$", 3: r"$\mathrm{M^{-2} \cdot s^{-1}}$"}; w = R.randrange(2)
    if w: o = R.randrange(4); return mc(f"The rate constant of a reaction is given in {U_[o]}. What is the overall order of the reaction?", str(o), [str(x) for x in range(4) if x != o], f"The rate is always in M/s. The unit of $k$ is M/s divided by M to the power of the overall order: for the order {o} this is {U_[o]}.")
    t, a, b, m, n = rq(R, [(1, 1), (2, 1), (1, 2), (2, 0), (1, 0), (0, 1), (0, 2)]); o = m + n; return mc(f"A reaction has the rate law {law(a, b, m, n)}. What is the unit of $k$ if time is measured in seconds?", U_[o], [U_[x] for x in U_ if x != o], f"The overall order is {o}, and the rate is in M/s. So $k$ is in M/s divided by $\\mathrm{{M}}^{o}$.")
@tpl("ae_half", 2)
def _(R):
    T_ = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50]); u = R.choice(["s", "min", "h"]); n = R.choice([2, 3, 4]); c0 = R.choice([F(8, 10), F(16, 10), F(4, 10), F(32, 100), 2, 4, F(12, 10), F(64, 100)]); w = R.randrange(5); k = .693 / T_; N_ = {"s": "second", "min": "minute", "h": "hour"}[u]
    if w == 0: v = F(c0) / 2 ** n; return an(R, f"A substance breaks up in a first-order reaction with a half-life of {T_} {u}. At the start its concentration is {n_(c0)} M. What is the concentration after {n * T_} {u}?", v, [F(c0) / n if n != 4 else F(c0) / 8, F(c0) / (2 * n), v * 2, v / 2], f"{n * T_} {u} is {n} half-lives: $\\frac{{{n_(c0)}}}{{2^{n}}} = {n_(v)}$ M.", MO) if ok(v) else None
    if w == 1: return ax(R, f"A first-order reaction has a half-life of {T_} {u}. What is its rate constant?", k, [1 / T_, k * T_ / 10 if T_ != 10 else k * 2, k / 2, k * 2], rf"$k = \frac{{0.693}}{{t_{{1/2}}}} = \frac{{0.693}}{{{T_}}} \approx {sci(k)}$ per {N_}.", U({"s": "s⁻¹", "min": "min⁻¹", "h": "h⁻¹"}[u]))
    if w == 2: kk = R.choice([F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(3, 100), F(1, 40)]); v = .693 / float(kk); return ax(R, f"The rate constant of a first-order reaction is {n_(kk)} per {N_}. What is the half-life?", v, [1 / float(kk), v * 2, v / 2, v * 1.5], rf"$t_{{1/2}} = \frac{{0.693}}{{k}} = \frac{{0.693}}{{{n_(kk)}}} \approx {sci(v)}$ {u}.", U(u))
    if w == 3: p = F(100, 2 ** n); return an(R, f"After {n * T_} {u} only {n_(p)}% of a substance is left in a first-order reaction. What is the half-life?", T_, [n * T_, F(n * T_, 2) if n != 2 else T_ * 3, T_ * 2, F(T_, 2)], f"{n_(p)}% is $\\frac{{1}}{{2^{n}}}$, so {n} half-lives have passed: $\\frac{{{n * T_}}}{{{n}}} = {T_}$ {u}.", U(u))
    return mc(f"In a first-order reaction the concentration falls from {n_(c0)} M to {n_(F(c0) / 2)} M in {T_} {u}. How long does it take to fall from {n_(F(c0) / 2)} M to {n_(F(c0) / 4)} M?", f"{T_} {u}", [f"{2 * T_} {u}", f"{n_(F(T_, 2))} {u}", f"{4 * T_} {u}"], "The half-life of a first-order reaction does not depend on the concentration.")
@tpl("ae_integ", 3)
def _(R):
    k, t, c0 = R.choice([F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(3, 100), F(1, 40)]), R.choice([10, 15, 20, 25, 30, 40, 50, 60, 80]), R.choice([F(1, 2), 1, F(4, 5), F(1, 4), 2, F(2, 5)]); w = R.randrange(3); x = float(k * t)
    if w == 0: v = float(c0) * math.exp(-x); return ax(R, f"A substance reacts in a first-order reaction with $k = {n_(k)}$ s⁻¹. At the start its concentration is {n_(c0)} M. What is the concentration after {t} s?", v, [float(c0) / (1 + x * float(c0)), float(c0) - x * float(c0) if x < .9 else v * 2, v / 2, v * 1.5], rf"$\ln[A] = \ln[A]_0 - kt$, so $[A] = {n_(c0)} \cdot e^{{-{n_(k)} \cdot {t}}} = {n_(c0)} \cdot e^{{-{n_(k * t)}}} \approx {sci(v)}$ M.", MO) if x <= 3 else None
    if w == 1: k2 = R.choice([F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(1, 2)]); v = 1 / (1 / float(c0) + float(k2) * t); return ax(R, f"A substance reacts in a second-order reaction with $k = {n_(k2)}$ M⁻¹s⁻¹. At the start its concentration is {n_(c0)} M. What is the concentration after {t} s?", v, [float(c0) * math.exp(-float(k2) * t) if float(k2) * t < 4 else v * 2, v * 1.5, v / 2, float(c0) / 2], rf"$\frac{{1}}{{[A]}} = \frac{{1}}{{[A]_0}} + kt = {n_(1 / F(c0))} + {n_(k2 * t)} = {n_(1 / F(c0) + k2 * t)}$, so $[A] \approx {sci(v)}$ M.", MO)
    f = R.choice([F(1, 10), F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(3, 4), F(1, 20)]); v = -math.log(float(f)) / float(k); return ax(R, f"A first-order reaction has $k = {n_(k)}$ s⁻¹. How long does it take until {n_(f * 100)}% of the starting substance is left?", v, [float(1 - f) / float(k), .693 / float(k) if abs(.693 / float(k) / v - 1) > .05 else v * 2, v / 2, -math.log10(float(f)) / float(k)], rf"$t = \frac{{1}}{{k}}\ln\frac{{[A]_0}}{{[A]}} = \frac{{{sci(-math.log(float(f)))}}}{{{n_(k)}}} \approx {sci(v)}$ s.", SEC)
LN = {0: (r"$[A]$", "$-k$"), 1: (r"$\ln[A]$", "$-k$"), 2: (r"$\frac{1}{[A]}$", "$k$")}
@tpl("ae_plot", 1)
def _(R):
    o = R.randrange(3); w = R.randrange(3); y = {0: "zero", 1: "first", 2: "second"}
    if w == 0: return mc(f"A graph of {LN[o][0]} against time is a straight line. What is the order of the reaction in A?", y[o].capitalize(), [y[x].capitalize() for x in y if x != o] + ["Third"], f"For the order {o} the integrated rate law gives a straight line for {LN[o][0]}. The slope is {LN[o][1]}.")
    if w == 1: return mc(f"A reaction is of the {y[o]} order in A. Which graph is a straight line?", f"{LN[o][0]} against time", [f"{LN[x][0]} against time" for x in LN if x != o] + [r"$[A]^2$ against time"], f"The slope of this line is {LN[o][1]}.")
    c0, k, T_ = R.choice([F(8, 10), 1, F(6, 10)]), R.choice([F(1, 100), F(1, 50), F(1, 40)]), 20; v = [float(c0 - k * i * T_ / 2) if o == 0 else float(c0) * math.exp(-float(k) * T_ * i) if o == 1 else 1 / (1 / float(c0) + float(k) * 3 * T_ * i) for i in range(4)]; c = [f"{x:.3f}" for x in v]
    if v[3] < .03: return None
    tb = "| $t$, s | " + " | ".join(str(i * T_) for i in range(4)) + " |\n|" + "---|" * 5 + "\n| $[A]$, M | " + " | ".join(c) + " |"; e = {0: "In equal times the concentration falls by the same amount.", 1: "In equal times the concentration falls by the same factor: " + ", ".join(f"{v[i + 1] / v[i]:.2f}" for i in range(3)) + ".", 2: "The differences of $\\frac{1}{[A]}$ are equal: " + ", ".join(f"{1 / v[i]:.2f}" for i in range(4)) + "."}[o]
    return mc(f"The concentration of A was measured.\n\n{tb}\n\nWhat is the order of the reaction in A?", y[o].capitalize(), [y[x].capitalize() for x in y if x != o] + ["It cannot be found from these data"], e)
cd("ae_rdeck", 1, [
 ("How can the order of a reaction be found?", "Only by experiment", ["From the coefficients of the overall equation", "From the molar masses", "From the sign of the enthalpy change"], "The coefficients show the order only for an elementary step."),
 ("The concentration of a reactant is doubled, and the rate does not change. What is the order in this reactant?", "Zero", ["First", "Second", "Third"], "$2^0 = 1$."),
 ("The concentration of a reactant is doubled, and the rate becomes 4 times as great. What is the order in this reactant?", "Second", ["Zero", "First", "Fourth"], "$2^2 = 4$."),
 ("Why does a zinc powder react with an acid faster than a zinc plate?", "It has a larger surface, so there are more collisions", ["Its atoms have more energy", "It contains more zinc", "It lowers the activation energy"], "The reaction takes place only on the surface."),
 ("Which change makes the rate **constant** greater?", "A higher temperature", ["A higher concentration", "A larger volume", "More time"], "$k$ depends on the temperature and on the catalyst, not on concentrations."),
 ("Why does the rate of most reactions fall with time?", "The concentrations of the reactants fall", ["The rate constant falls", "The activation energy grows", "The temperature falls to zero"], "There are fewer collisions in each second."),
 ("How is the initial rate found from a graph of concentration against time?", "As the slope of the tangent at $t = 0$", ["As the area under the curve", "As the height of the curve at the end", "As the time when the curve ends"], "The rate at a moment is the slope of the curve at this moment."),
 ("The decay of a radioactive isotope is a process of which order?", "First", ["Zero", "Second", "It has no order"], "Its half-life is always the same."),
 ("The half-life of a reaction grows as the concentration falls. Which order is possible?", "Second", ["First", "Zero", "It is possible for no order"], "For the second order $t_{1/2} = \\frac{1}{k[A]_0}$."),
 ("A reaction is followed by the absorbance of a colored reactant. What is this possible for?", "The absorbance is proportional to the concentration", ["The absorbance does not change", "The color shows the temperature", "The absorbance is equal to the rate"], "This is Beer's law."),
])
# ================= 5.2 mechanisms =================
# steps, number of the slow step, overall, rate law ((species, order),…) or None, intermediates, catalyst
ME = [
 (["NO2 + NO2 -> NO3 + NO", "NO3 + CO -> NO2 + CO2"], 0, "NO2 + CO -> NO + CO2", (("NO2", 2),), ["NO3"], []),
 (["2NO2 -> NO3 + NO", "NO3 + CO -> NO2 + CO2"], 0, "NO2 + CO -> NO + CO2", (("NO2", 2),), ["NO3"], []),
 (["NO2 + F2 -> NO2F + F", "NO2 + F -> NO2F"], 0, "2NO2 + F2 -> 2NO2F", (("NO2", 1), ("F2", 1)), ["F"], []),
 (["H2O2 + I^- -> H2O + IO^-", "H2O2 + IO^- -> H2O + O2 + I^-"], 0, "2H2O2 -> 2H2O + O2", (("H2O2", 1), ("I^-", 1)), ["IO^-"], ["I^-"]),
 (["Cl + O3 -> ClO + O2", "ClO + O -> Cl + O2"], 0, "O3 + O -> 2O2", (("Cl", 1), ("O3", 1)), ["ClO"], ["Cl"]),
 (["N2O -> N2 + O", "N2O + O -> N2 + O2"], 0, "2N2O -> 2N2 + O2", (("N2O", 1),), ["O"], []),
 (["ICl + H2 -> HI + HCl", "HI + ICl -> I2 + HCl"], 0, "2ICl + H2 -> I2 + 2HCl", (("ICl", 1), ("H2", 1)), ["HI"], []),
 (["2NO + H2 -> N2O + H2O", "N2O + H2 -> N2 + H2O"], 0, "2NO + 2H2 -> N2 + 2H2O", (("NO", 2), ("H2", 1)), ["N2O"], []),
 (["NO + O3 -> NO2 + O2", "NO2 + O -> NO + O2"], 0, "O3 + O -> 2O2", (("NO", 1), ("O3", 1)), ["NO2"], ["NO"]),
 (["NO2Cl -> NO2 + Cl", "NO2Cl + Cl -> NO2 + Cl2"], 0, "2NO2Cl -> 2NO2 + Cl2", (("NO2Cl", 1),), ["Cl"], []),
 (["2NO <-> N2O2", "N2O2 + O2 -> 2NO2"], 1, "2NO + O2 -> 2NO2", (("NO", 2), ("O2", 1)), ["N2O2"], []),
 (["NO + Br2 <-> NOBr2", "NOBr2 + NO -> 2NOBr"], 1, "2NO + Br2 -> 2NOBr", (("NO", 2), ("Br2", 1)), ["NOBr2"], []),
 (["NO + Cl2 <-> NOCl2", "NOCl2 + NO -> 2NOCl"], 1, "2NO + Cl2 -> 2NOCl", (("NO", 2), ("Cl2", 1)), ["NOCl2"], []),
 (["2NO <-> N2O2", "N2O2 + H2 -> N2O + H2O", "N2O + H2 -> N2 + H2O"], 1, "2NO + 2H2 -> N2 + 2H2O", (("NO", 2), ("H2", 1)), ["N2O2", "N2O"], []),
 (["H2O2 + Br^- + H^+ -> HBrO + H2O", "HBrO + H2O2 -> H2O + O2 + Br^- + H^+"], 0, "2H2O2 -> 2H2O + O2", (("H2O2", 1), ("Br^-", 1), ("H^+", 1)), ["HBrO"], ["Br^-", "H^+"]),
 (["SO2 + NO2 -> SO3 + NO", "NO + NO + O2 -> NO2 + NO2"], 0, "2SO2 + O2 -> 2SO3", (("SO2", 1), ("NO2", 1)), ["NO"], ["NO2"]),
 (["CH3Cl + OH^- -> CH3OH + Cl^-"], 0, "CH3Cl + OH^- -> CH3OH + Cl^-", (("CH3Cl", 1), ("OH^-", 1)), [], []),
]
rl = lambda t: r"$\text{rate} = k" + "".join(rf"[\mathrm{{{tx(x)}}}]" + ("" if p == 1 else f"^{p}") for x, p in t) + "$"
def mst(m):
    s = m[0]; return "A mechanism is suggested for the reaction " + rn(m[2]) + ":\n\n" + "\n\n".join(f"Step {i + 1}: {rn(x)} ({'slow' if i == m[1] else 'fast, equilibrium' if '<->' in x else 'fast'})" for i, x in enumerate(s)) + "\n\n"
def spc(m): return list(dict.fromkeys(f for s in m[0] for _, f in Rx(s).l + Rx(s).r))
@tpl("ae_mrate", 2)
def _(R):
    m = R.choice([x for x in ME if x[2].split(" -> ")[0] and len(x[0]) > 1]); r = Rx(m[2]); wr = [tuple((f, k) for k, f in r.l), tuple((f, 1) for f, _ in m[3]) if any(p > 1 for _, p in m[3]) else tuple((f, 2) for f, _ in m[3]), tuple((f, k) for k, f in Rx(m[0][-1]).l), tuple((f, k) for k, f in Rx(m[0][m[1]]).l), ((m[3][0][0], m[3][0][1]),), ((r.l[0][1], 1),), ((r.l[0][1], 3),)]; key = lambda t: tuple(sorted(t)); out = []
    for t in wr:
        if key(t) != key(m[3]) and key(t) not in [key(x) for x in out]: out.append(t)
    out = R.sample(out[:4], 3) if len(out) > 3 else out
    return mc(mst(m) + "Which rate law fits this mechanism?", rl(m[3]), [rl(t) for t in out], "The slow step decides the rate, and its coefficients are the orders." + (f" The intermediate {f_(m[4][0])} must be replaced: the fast equilibrium before gives [{'$' + chr(92) + 'mathrm{' + tx(m[4][0]) + '}$'}] in terms of the reactants." if m[1] == 1 else "") + " " + rl(m[3]) + ".") if len(out) == 3 else None
@tpl("ae_minter", 1)
def _(R):
    m = R.choice([x for x in ME if x[4]]); c = R.random() < .45 and bool(m[5]); al = spc(m); r = Rx(m[2]); g = m[5] if c else m[4]; o = [x for x in al if x not in g]; w = R.randrange(2)
    if len(o) < 3: return None
    if c: return mc(mst(m) + "Which substance is a catalyst?", f_(g[0]), [f_(x) for x in R.sample([y for y in o if y not in m[5]], 3)], f"{f_(g[0])} is used in one step and formed again in a later one, so it is not in the overall equation.")
    return mc(mst(m) + "Which substance is an intermediate?", f_(g[0]), [f_(x) for x in R.sample(o, 3)], f"{f_(g[0])} forms in one step and is used up in a later one, so it is not in the overall equation.")
@tpl("ae_mover", 1)
def _(R):
    m = R.choice([x for x in ME if len(x[0]) > 1]); al = [x[2] for x in ME if x[2] != m[2]] + [m[0][0].replace("<->", "->"), m[0][-1]]; st = "A reaction takes place in " + ("two" if len(m[0]) == 2 else "three") + " steps:\n\n" + "\n\n".join(f"Step {i + 1}: {rn(x)}" for i, x in enumerate(m[0])) + "\n\nWhat is the overall equation?"; o = [m[0][0].replace("<->", "->"), m[0][-1]] + R.sample([x for x in dict.fromkeys(al) if x not in m[0]], 1); o = list(dict.fromkeys(x for x in o if x != m[2]))
    return mc(st, rn(m[2]), [rn(x) for x in o[:3]], "Add the steps and cancel what is on both sides" + (": " + ", ".join(f_(x) for x in m[4] + m[5]) if m[4] + m[5] else "") + ".") if len(o) >= 3 else None
@tpl("ae_melem", 1)
def _(R):
    t = R.choice([("NO + O3 -> NO2 + O2", 2), ("N2O5 -> NO2 + NO3", 1), ("2NO2 -> NO3 + NO", 2), ("O3 -> O2 + O", 1), ("Cl2 -> 2Cl", 1), ("CO + NO3 -> CO2 + NO2", 2), ("2NO + O2 -> 2NO2", 3), ("O + O3 -> 2O2", 2), ("NO2Cl -> NO2 + Cl", 1), ("CH3Br + OH^- -> CH3OH + Br^-", 2), ("2HI -> H2 + I2", 2), ("2I + H2 -> 2HI", 3), ("C4H8 -> 2C2H4", 1), ("H + Cl2 -> HCl + Cl", 2)]); r = Rx(t[0]); g = tuple((f, k) for k, f in r.l); w = R.randrange(2)
    if w: return mc(f"The reaction {rn(t[0])} takes place in one elementary step. What is its molecularity?", {1: "Unimolecular", 2: "Bimolecular", 3: "Termolecular"}[t[1]], [x for k, x in {1: "Unimolecular", 2: "Bimolecular", 3: "Termolecular"}.items() if k != t[1]] + ["Zero"], f"Count the particles that come together: {t[1]}.")
    o = [tuple((f, 1 if k > 1 else 2) for k, f in r.l), tuple((f, k) for k, f in r.r), tuple((f, k + 1) for k, f in r.l)[:1] if len(r.l) > 1 else tuple((f, 3) for k, f in r.l)]; o = [x for x in dict.fromkeys(o) if x != g]
    return mc(f"The reaction {rn(t[0])} takes place in one elementary step. What is its rate law?", rl(g), [rl(x) for x in o][:3], "For an elementary step the orders are equal to the coefficients of the reactants.") if len(o) >= 3 else None
def prof2(h0, t1, m, t2, h1):
    k = lambda a, b, s: a + (b - a) * (1 - math.cos(math.pi * s)) / 2; ys = [(0, h0), (1, h0), (3, t1), (5, m), (7, t2), (9, h1), (10, h1)]; out = []
    for (x1, a), (x2, b) in zip(ys, ys[1:]): out += [[round(x1 + (x2 - x1) * i / 10, 2), round(k(a, b, i / 10), 1)] for i in range(10)]
    return out + [[10, h1]]
@tpl("ae_mdiag", 2)
def _(R):
    h0, h1, m = R.choice(range(20, 100, 10)), R.choice(range(10, 110, 10)), R.choice(range(50, 120, 10)); t1, t2 = max(h0, m) + R.choice([20, 30, 40, 60, 80]), max(m, h1) + R.choice([20, 30, 40, 60, 80]); e1, e2 = t1 - h0, t2 - m
    if h0 == h1 or abs(e1 - e2) < 20 or (e1 > e2) != (t1 > t2) or m < h0 + 10 or m < h1 + 10: return None
    g = dict(x=[0, 10], y=[0, 220], l=[prof2(h0, t1, m, t2, h1)], d=[[.5, h0], [3, t1], [5, m], [7, t2], [9.5, h1]], xl="reaction", yl="E, kJ/mol"); st = f"The energy diagram of a reaction with two steps is shown. The marked points are at {h0}, {t1}, {m}, {t2} and {h1} kJ/mol. "; w = R.randrange(5)
    if w == 0: return mc(st + "Which step is the slow one?", f"Step {1 if e1 > e2 else 2}, because its activation energy is {max(e1, e2)} kJ/mol", [f"Step {2 if e1 > e2 else 1}, because its activation energy is {min(e1, e2)} kJ/mol", f"Step {2 if e1 > e2 else 1}, because its activation energy is {max(e1, e2)} kJ/mol", "Both steps are equally fast"], f"Step 1: ${t1} - {h0} = {e1}$ kJ/mol. Step 2: ${t2} - {m} = {e2}$ kJ/mol. The higher barrier makes the step slow.", g=g)
    if w == 1: n, v, o = R.choice([(1, e1, e2), (2, e2, e1)]); return an(R, st + f"What is the activation energy of step {n}?", v, [o, t1 if n == 1 else t2, abs(h1 - h0), (t1 if n == 1 else t2) - h1], f"From the valley before the peak to the top: {v} kJ/mol.", KJM, g=g)
    if w == 2: return mc(st + f"What is found at the point with {m} kJ/mol between the two peaks?", "An intermediate", ["A transition state", "The products", "A catalyst"], "It lies in a valley: it forms in step 1 and is used up in step 2. The peaks are transition states.", g=g)
    if w == 3: return sg(R, st + "What is $\\Delta H$ of the whole reaction?", h1 - h0, [m - h0, h1 - m, t2 - h0], f"${h1} - {h0} = {h1 - h0}$ kJ/mol.", KJM, g=g)
    n, v = R.choice([(1, m - h0), (2, h1 - m)]); return sg(R, st + f"What is $\\Delta H$ of step {n}?", v, [h1 - h0, e1 if n == 1 else e2, t2 - t1 if t1 != t2 else 15], f"${m} - {h0} = {v}$ kJ/mol." if n == 1 else f"${h1} - {m} = {v}$ kJ/mol.", KJM, g=g)
cd("ae_mdeck", 2, [
 ("Which step of a mechanism decides the rate of the whole reaction?", "The slowest one", ["The fastest one", "The first one in all cases", "The last one in all cases"], "It is called the rate-determining step."),
 ("Which two conditions must a mechanism fulfil?", "Its steps add up to the overall equation, and it gives the measured rate law", ["It has two steps and a catalyst", "It has no intermediates and is fast", "It has the same number of molecules on both sides"], "Even then it is only possible, not proved."),
 ("How does an intermediate differ from a catalyst?", "An intermediate is first formed and then used, a catalyst is first used and then formed again", ["An intermediate is a solid, a catalyst a gas", "A catalyst stands in the overall equation", "There is no difference"], "Neither of them is in the overall equation."),
 ("Why are elementary steps with three particles rare?", "It is unlikely that three particles collide at the same moment", ["Three particles always repel each other", "Such steps need no energy", "The law of conservation of mass forbids them"], "Most steps have one or two particles."),
 ("The reaction 2A + B → C has the rate law rate $= k[A][B]$. What does this show?", "It does not take place in one step", ["It takes place in one step", "The coefficients are wrong", "B is a catalyst"], "For a single step the rate law would be $k[A]^2[B]$."),
 ("Why may an intermediate not stay in the final rate law?", "Its concentration cannot be set or easily measured", ["It is always a gas", "It has no mass", "It does not take part in the reaction"], "It is replaced with the help of the fast equilibrium before the slow step."),
 ("A reaction goes in two steps. How many peaks does its energy diagram have?", "2", ["1", "3", "4"], "Each step has its own transition state. The valley between them is the intermediate."),
 ("The first step of a mechanism is slow. Whose concentrations are in the rate law?", "Those of the reactants of the first step", ["Those of all reactants of the overall equation", "Those of the products", "Those of the intermediates"], "What happens after the slow step does not change the rate."),
 ("In the energy diagram of a two-step reaction the first peak is the highest one from the start. What follows?", "The first step is the slow one", ["The second step is the slow one", "Both steps are equally fast", "The reaction does not take place"], "It has the greater activation energy."),
 ("The rate law of a reaction is rate $= k[NO_2]^2$, and `CO` is a reactant too. What is `CO` doing?", "It reacts in a fast step after the slow one", ["It is a catalyst", "It does not react at all", "It reacts in the slow step"], "So the order in `CO` is zero."),
])
# ================= 5.3 activation energy =================
def prof(h0, h1, pk, pk2=None):
    """Energy along the reaction: start, top, end."""
    def c(t, top):
        if t < 1: return h0
        if t < 5: s = (t - 1) / 4; return h0 + (top - h0) * (1 - math.cos(math.pi * s)) / 2
        if t < 9: s = (t - 5) / 4; return top + (h1 - top) * (1 - math.cos(math.pi * s)) / 2
        return h1
    ts = [i / 5 for i in range(51)]; return [[[t, round(c(t, p), 1)] for t in ts] for p in ([pk] if pk2 is None else [pk, pk2])]
@tpl("ae_diag", 1)
def _(R):
    h0, h1 = R.choice(range(20, 130, 10)), R.choice(range(20, 130, 10)); pk = max(h0, h1) + R.choice([30, 40, 50, 60, 80, 100])
    if h0 == h1: return None
    g = dict(x=[0, 10], y=[0, 240], l=prof(h0, h1, pk), xl="reaction", yl="E, kJ/mol", d=[[.5, h0], [5, pk], [9.5, h1]]); st = f"The energy diagram of a reaction is shown. The reactants have {h0} kJ/mol, the products {h1} kJ/mol, and the top of the curve is at {pk} kJ/mol. "; w = R.randrange(4)
    if w == 0: return an(R, st + "What is the activation energy of the forward reaction?", pk - h0, [pk - h1, pk, abs(h1 - h0), h0], f"From the reactants to the top: ${pk} - {h0} = {pk - h0}$ kJ/mol.", KJM, g=g)
    if w == 1: return an(R, st + "What is the activation energy of the **reverse** reaction?", pk - h1, [pk - h0, pk, abs(h1 - h0), h1], f"From the products to the top: ${pk} - {h1} = {pk - h1}$ kJ/mol.", KJM, g=g)
    if w == 2: return sg(R, st + "What is the enthalpy change of the forward reaction?", h1 - h0, [pk - h0, h0 - pk, pk - h1], f"${h1} - {h0} = {h1 - h0}$ kJ/mol. The reaction {'gives off' if h1 < h0 else 'takes in'} heat.", KJM, g=g)
    return mc(st + "What is found at the top of the curve?", "The transition state (activated complex)", ["An intermediate that can be collected", "The products", "The catalyst"], "Old bonds are partly broken there, and new ones are partly formed.", g=g)
@tpl("ae_dcalc", 1)
def _(R):
    ea, dh = R.choice(range(40, 250, 5)), R.choice([-1, 1]) * R.choice(range(10, 150, 5)); er = ea - dh; w = R.randrange(3)
    if er <= 10: return None
    d = f"${'+' if dh > 0 else ''}{dh}$"
    if w == 0: return an(R, f"A reaction has an activation energy of {ea} kJ/mol and $\\Delta H$ = {d} kJ/mol. What is the activation energy of the reverse reaction?", er, [ea + dh, abs(dh), ea, ea + abs(dh)], rf"$E_a(\text{{reverse}}) = E_a - \Delta H = {ea} - ({dh}) = {er}$ kJ/mol.", KJM)
    if w == 1: return sg(R, f"The activation energy of a reaction is {ea} kJ/mol, and that of the reverse reaction is {er} kJ/mol. What is the enthalpy change of the forward reaction?", dh, [ea + er, ea, -er], rf"$\Delta H = {ea} - {er} = {dh}$ kJ/mol.", KJM)
    return an(R, f"A reaction has $\\Delta H$ = {d} kJ/mol. The reverse reaction has an activation energy of {er} kJ/mol. What is the activation energy of the forward reaction?", ea, [er - dh, abs(dh), er, er + abs(dh) if dh < 0 else ea * 2], rf"$E_a = {er} + ({dh}) = {ea}$ kJ/mol.", KJM)
@tpl("ae_arr", 3)
def _(R):
    T1, T2, Ea = R.choice([290, 298, 300, 310, 320, 350]), 0, R.choice(range(40, 130, 5)); T2 = T1 + R.choice([10, 20, 25, 30]); q = math.exp(Ea * 1000 / 8.314 * (1 / T1 - 1 / T2)); w = R.randrange(2)
    if w == 0: return ax(R, f"The activation energy of a reaction is {Ea} kJ/mol. How many times greater is its rate constant at {T2} K than at {T1} K?" + R8, q, [q * 1.5, q / 1.4, q ** 2 if q < 10 else q * 2, T2 / T1], rf"$\ln\frac{{k_2}}{{k_1}} = \frac{{E_a}}{{R}}\left(\frac{{1}}{{T_1}} - \frac{{1}}{{T_2}}\right) = \frac{{{Ea}000}}{{8.314}}\left(\frac{{1}}{{{T1}}} - \frac{{1}}{{{T2}}}\right) \approx {sci(math.log(q))}$, so $\frac{{k_2}}{{k_1}} \approx {sci(q)}$.")
    q3 = float(sf(q)); E2 = 8.314 * math.log(q3) / (1 / T1 - 1 / T2) / 1000; return ax(R, f"The rate constant of a reaction becomes {n_(sf(q))} times greater when the temperature rises from {T1} K to {T2} K. What is its activation energy?" + R8, E2, [E2 * 2, E2 / 2, E2 * 1.3, E2 / 2.303], rf"$E_a = \frac{{R\ln\frac{{k_2}}{{k_1}}}}{{\frac{{1}}{{T_1}} - \frac{{1}}{{T_2}}}} = \frac{{8.314 \cdot {sci(math.log(q3))}}}{{{sci(1 / T1 - 1 / T2)}}} \approx {sci(E2 * 1000)}$ J/mol, which is {sci(E2)} kJ/mol.", KJM)
@tpl("ae_slope", 2)
def _(R):
    s = R.choice([2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000, 4500, 7500]); Ea = s * 8.314 / 1000; w = R.randrange(3)
    if w == 0: return ax(R, f"A graph of $\\ln k$ against $\\frac{{1}}{{T}}$ is a straight line with the slope $-{s}$ K. What is the activation energy?" + R8, Ea, [s / 1000, Ea * 2, s / 8.314 / 10, Ea / 2], rf"The slope is $-\frac{{E_a}}{{R}}$, so $E_a = {s} \cdot 8.314 \approx {sci(Ea * 1000)}$ J/mol, which is {sci(Ea)} kJ/mol.", KJM)
    if w == 1: e = R.choice(range(30, 160, 5)); v = e * 1000 / 8.314; f = lambda x: f"$-{n_(sf(x))}$ K"; return mc(f"The activation energy of a reaction is {e} kJ/mol. What is the slope of the graph of $\\ln k$ against $\\frac{{1}}{{T}}$?" + R8, f(v), [f(e / 8.314 * 10), f(v * 2), f(e * 1000)], rf"$-\frac{{E_a}}{{R}} = -\frac{{{e}000}}{{8.314}} \approx -{sci(v)}$ K.")
    a, b = R.sample(range(30, 160, 10), 2); return mc(f"Reaction 1 has an activation energy of {a} kJ/mol, reaction 2 of {b} kJ/mol. For which reaction is the line of $\\ln k$ against $\\frac{{1}}{{T}}$ steeper, and whose rate depends more on the temperature?", f"Reaction {1 if a > b else 2} in both cases", [f"Reaction {2 if a > b else 1} in both cases", f"The line is steeper for reaction {1 if a > b else 2}, but the rate of reaction {2 if a > b else 1} depends more on the temperature", "The lines are equally steep"], r"The slope is $-\frac{E_a}{R}$. The greater the activation energy, the more strongly the rate grows with the temperature.")
cd("ae_edeck", 1, [
 ("What is activation energy?", "The smallest energy that colliding particles need to react", ["The energy given off in a reaction", "The energy of the products", "The average energy of the particles"], "It is the height of the barrier in the energy diagram."),
 ("Two particles collide with enough energy, but do not react. What can be the reason?", "They were turned the wrong way", ["They had too much energy", "They were moving too fast", "The temperature was too high"], "A collision needs both enough energy and the right orientation."),
 ("Why does a small rise in temperature make a reaction much faster?", "A much larger share of the collisions has enough energy", ["The activation energy falls", "The number of collisions becomes many times greater", "The molecules become larger"], "The number of collisions grows only a little."),
 ("Which reaction is the fastest at the same temperature, if the other conditions are equal?", "The one with an activation energy of 30 kJ/mol", ["The one with an activation energy of 60 kJ/mol", "The one with an activation energy of 90 kJ/mol", "The one with an activation energy of 120 kJ/mol"], "More particles can get over a lower barrier."),
 ("What does a higher temperature change in the energy diagram of a reaction?", "Nothing: only more particles get over the barrier", ["The barrier becomes lower", "The products get a lower energy", "The reactants get a higher barrier"], "The diagram shows the energies of the substances, not the speed of the particles."),
 ("What does a higher concentration change?", "The number of collisions per second", ["The activation energy", "The energy of each collision", "The rate constant"], "The share of successful collisions stays the same."),
 ("In the equation $k = Ae^{-\\frac{E_a}{RT}}$, what does $A$ show?", "How often the particles collide with the right orientation", ["The concentration", "The energy of the products", "The order of the reaction"], "It is called the frequency factor."),
 ("The mixture of `H2` and `O2` does not react at room temperature, although the reaction gives off much energy. Why?", "The activation energy is high", ["The reaction takes in heat", "The molecules do not collide", "The products have more energy"], "A spark gives the energy to start."),
 ("For a reaction that gives off heat, which activation energy is greater?", "That of the reverse reaction", ["That of the forward reaction", "They are equal", "It depends on the concentration"], "The products lie lower, so the way up from them is longer."),
 ("Food keeps longer in a fridge. Why?", "The reactions that spoil it are slower at a low temperature", ["Cold kills all bacteria at once", "The activation energy is zero in the cold", "Oxygen cannot enter a fridge"], "Fewer molecules have enough energy."),
])
# ================= 5.4 catalysis =================
@tpl("ae_cdiag", 1)
def _(R):
    h0, h1 = R.choice(range(30, 110, 10)), R.choice(range(20, 110, 10)); p2 = max(h0, h1) + R.choice([20, 30, 40, 50]); p1 = p2 + R.choice([30, 40, 50, 60, 70])
    if h0 == h1: return None
    g = dict(x=[0, 10], y=[0, 240], l=prof(h0, h1, p1, p2), xl="reaction", yl="E, kJ/mol", d=[[.5, h0], [5, p1], [5, p2], [9.5, h1]]); st = f"The diagram shows a reaction with and without a catalyst. The reactants have {h0} kJ/mol, the products {h1} kJ/mol, and the tops of the two curves are at {p1} and {p2} kJ/mol. "; w = R.randrange(4)
    if w == 0: return an(R, st + "What is the activation energy **with** the catalyst?", p2 - h0, [p1 - h0, p2, p1 - p2, p2 - h1], f"The catalyst gives the lower barrier: ${p2} - {h0} = {p2 - h0}$ kJ/mol.", KJM, g=g)
    if w == 1: return an(R, st + "By how much does the catalyst lower the activation energy?", p1 - p2, [p1 - h0, p2 - h0, p1 - h1, abs(h1 - h0)], f"${p1} - {p2} = {p1 - p2}$ kJ/mol.", KJM, g=g)
    if w == 2: return sg(R, st + "What is the enthalpy change of the reaction with the catalyst?", h1 - h0, [p2 - h0, p1 - h0, h1 - p2], f"${h1} - {h0} = {h1 - h0}$ kJ/mol. It is the same with and without the catalyst.", KJM, g=g)
    return an(R, st + "What is the activation energy of the reverse reaction **with** the catalyst?", p2 - h1, [p2 - h0, p1 - h1, p2, p1 - p2], f"From the products to the lower top: ${p2} - {h1} = {p2 - h1}$ kJ/mol.", KJM, g=g)
@tpl("ae_ceff", 1)
def _(R):
    D = [("the activation energy of the forward reaction", -1), ("the activation energy of the reverse reaction", -1), ("the enthalpy change of the reaction", 0), ("the equilibrium constant", 0), ("the rate of the forward reaction", 1), ("the rate of the reverse reaction", 1), ("the time until equilibrium is reached", -1), ("the rate constant at the same temperature", 1), ("the energy of the products", 0), ("the energy of the reactants", 0), ("the amount of the product at equilibrium", 0), ("the Gibbs free energy change", 0), ("the share of collisions that lead to a reaction", 1), ("the average kinetic energy of the molecules at the same temperature", 0)]; t = {1: "It becomes greater", -1: "It becomes smaller", 0: "It does not change"}; q, s = R.choice(D); w = R.randrange(3)
    if w == 0: return mc(f"A catalyst is added to a reaction. What happens to {q}?", t[s], [t[k] for k in t if k != s] + ["It becomes zero"], "A catalyst opens a way with a lower barrier. Both directions become faster, but the energies of the reactants and the products, and so the equilibrium, stay the same.")
    b = [x for x, z in D if (z == 0) != (s == 0)]; return mc(f"What does a catalyst {'**not** change' if s == 0 else 'change'}?", q[0].upper() + q[1:], [x[0].upper() + x[1:] for x in R.sample(b, 3)], "A catalyst changes the barrier and the rates, but not the energies of the substances and not the equilibrium.")
@tpl("ae_cfac", 3)
def _(R):
    T_, d = R.choice([290, 298, 300, 310, 350, 400, 500]), R.choice([5, 8, 10, 12, 15, 20, 25, 30, 35, 40]); q = math.exp(d * 1000 / 8.314 / T_); w = R.randrange(2); a = d + R.choice([30, 40, 50, 60, 70])
    if w == 0: return ax(R, f"A catalyst lowers the activation energy of a reaction from {a} to {a - d} kJ/mol. How many times greater does the rate constant become at {T_} K if the factor $A$ stays the same?" + R8, q, [q / 2, q * 3, a / (a - d), q * 10], rf"$\frac{{k_2}}{{k_1}} = e^{{\frac{{\Delta E_a}}{{RT}}}} = e^{{\frac{{{d}000}}{{8.314 \cdot {T_}}}}} = e^{{{sci(d * 1000 / 8.314 / T_)}}} \approx {sci(q)}$.")
    q = R.choice([10, 100, 1000, 10000, 50, 200, 500, 20]); v = 8.314 * T_ * math.log(q) / 1000; return ax(R, f"A catalyst makes a reaction {q} times faster at {T_} K. By how much does it lower the activation energy if the factor $A$ stays the same?" + R8, v, [v / 2.303, v * 2, v / 2, v * 1.5], rf"$\Delta E_a = RT\ln {q} = 8.314 \cdot {T_} \cdot {sci(math.log(q))} \approx {sci(v * 1000)}$ J/mol, which is {sci(v)} kJ/mol.", KJM)
CAT_ = [("Platinum in the exhaust pipe of a car turns `CO` and `NO` into `CO2` and `N2`", 0), ("Solid iron is used to make ammonia from `N2` and `H2`", 0), ("Solid nickel is used to add `H2` to a liquid oil", 0), ("Solid `MnO2` makes a solution of `H2O2` break up", 0), ("Solid `V2O5` is used to make `SO3` from gases", 0), ("Ions `I^-` make dissolved `H2O2` break up", 1), ("Sulfuric acid dissolved in the mixture speeds up the forming of an ester", 1), ("Chlorine atoms in the upper air destroy ozone", 1), ("Nitrogen monoxide gas speeds up the breaking up of ozone gas", 1), ("Dissolved ions `H^+` speed up the reaction of sugar with water", 1), ("Dissolved ions `Fe^3+` make a solution of `H2O2` break up", 1), ("Solid platinum speeds up the burning of ammonia gas", 0), ("Solid zeolites break large molecules of gas oil into smaller ones", 0)]
@tpl("ae_ckind", 1)
def _(R):
    c = lambda s: re.sub(r"`([^`]+)`", lambda m: f_(m[1]), s); k = R.randrange(2); N_ = ["heterogeneous", "homogeneous"]; w = R.randrange(2); y, n = [x for x, z in CAT_ if z == k], [x for x, z in CAT_ if z != k]; e = "In heterogeneous catalysis the catalyst is in another phase than the reactants, and the reaction takes place on its surface. In homogeneous catalysis all of them are in one phase."
    if w: return mc(f"Which is an example of {N_[k]} catalysis?", c(R.choice(y)), [c(x) for x in R.sample(n, 3)], e)
    x = R.choice(y); return mc(f"{c(x)}. What kind of catalysis is this?", f"{N_[k].capitalize()}, because the catalyst and the reactants are in {'one phase' if k else 'different phases'}", [f"{N_[1 - k].capitalize()}, because the catalyst and the reactants are in {'different phases' if k else 'one phase'}", "None, because the catalyst is used up", "None, because the equilibrium shifts"], e)
import re
cd("ae_cdeck", 1, [
 ("How does a catalyst speed up a reaction?", "It opens another way with a lower activation energy", ["It gives energy to the molecules", "It raises the temperature", "It shifts the equilibrium to the products"], "More collisions then have enough energy."),
 ("What happens to the mass of a catalyst in a reaction?", "It is the same at the end as at the beginning", ["It falls to zero", "It doubles", "It turns into the product"], "The catalyst takes part in the steps but is formed again."),
 ("How do gases react on the surface of a solid catalyst?", "They stick to the surface, and their bonds become weaker", ["They dissolve in the metal and melt it", "They take atoms from the catalyst for good", "They pass by without touching it"], "After the reaction the products leave the surface."),
 ("Why is a solid catalyst used as a fine powder or a thin layer?", "To make its surface larger", ["To make it heavier", "To make it react with the products", "To lower the temperature"], "The reaction takes place only on the surface."),
 ("Why does an enzyme work with only one kind of molecule?", "Only this molecule fits into its active site", ["Other molecules are too light", "Enzymes are used up after one reaction", "Other molecules have no energy"], "The shape and the charges of the active site must fit."),
 ("What happens to an enzyme at a very high temperature?", "It loses its shape and stops working", ["It works faster and faster", "It turns into a metal", "It becomes an acid"], "The forces that hold its shape are broken."),
 ("In an acid-catalyzed reaction, what does `H^+` do first?", "It joins a reactant and makes it more reactive", ["It takes an electron from the product", "It neutralizes the acid", "It leaves as `H2`"], "At the end `H^+` is set free again."),
 ("All of a large amount of substance is bound to the surface of a catalyst. What is the order of the reaction in this substance?", "Zero", ["First", "Second", "Third"], "More substance does not help: the surface is full."),
 ("Small amounts of sulfur compounds stop a platinum catalyst from working. Why?", "They cover its surface", ["They raise the temperature", "They dissolve platinum completely", "They turn platinum into lead"], "Such substances are called catalyst poisons."),
 ("A catalyst is added to a system that is already at equilibrium. What happens?", "Nothing visible: both reactions become faster equally", ["More product forms", "More reactant forms", "The reaction stops"], "The equilibrium constant does not change."),
 ("What does a catalyst do to a reaction with $\\Delta G^\\circ > 0$?", "It cannot make more product than the equilibrium allows", ["It makes the reaction go to the end", "It makes $\\Delta G^\\circ$ negative", "It makes $K$ greater than 1"], "A catalyst changes only the rate."),
 ("In a mechanism the ion `I^-` is used in step 1 and formed in step 2. What is it?", "A catalyst", ["An intermediate", "A product", "A reactant of the overall equation"], "An intermediate would be formed first and used later."),
])
# ================= 6.1 calorimetry =================
CPM = {"aluminum": F(897, 1000), "iron": F(449, 1000), "copper": F(385, 1000), "silver": F(235, 1000), "gold": F(129, 1000), "lead": F(129, 1000), "zinc": F(388, 1000), "nickel": F(444, 1000), "tin": F(227, 1000)}; CW = r" The specific heat of water is 4.18 J/(g·°C)."; JGC = U("J/(g·°C)"); JL = U("J"); DT = r"\Delta T"
@tpl("ae_q", 1)
def _(R):
    s, c = R.choice(list(CPM.items()) + [("water", F(418, 100))] * 3); m, d, t = R.choice([10, 20, 25, 40, 50, 75, 100, 150, 200, 250]), R.choice([5, 10, 12, 15, 20, 25, 30, 40, 50]), R.choice([15, 18, 20, 22, 25]); q = float(m * c * d); w = R.randrange(3); cs = f"The specific heat of {s} is {n_(c)} J/(g·°C)."
    if w == 0: return ax(R, f"How much heat is needed to warm {m} g of {s} from {t} °C to {t + d} °C? {cs}", q, [float(m * c * (t + d)), q / 2, q * 2, float(m * d) / float(c) if s == "water" else float(m * d)], rf"$q = mc\Delta T = {m} \cdot {n_(c)} \cdot {d} \approx {sci(q)}$ J.", JL)
    q3 = sf(q)
    if w == 1: v = float(q3) / float(m * c); return ax(R, f"{n_(q3)} J of heat is given to {m} g of {s}. By how many degrees does its temperature rise? {cs}", v, [v * 2, v / 2, v + 10, v * 1.5], rf"$\Delta T = \frac{{q}}{{mc}} = \frac{{{n_(q3)}}}{{{m} \cdot {n_(c)}}} \approx {sci(v)}$ °C.", CEL)
    v = float(q3) / (m * d); return ax(R, f"{n_(q3)} J of heat warms {m} g of a {'metal' if s != 'water' else 'liquid'} from {t} °C to {t + d} °C. What is its specific heat?", v, [float(q3) / (m * (t + d)), v * 2, v / 2, v * 1.5], rf"$c = \frac{{q}}{{m\Delta T}} = \frac{{{n_(q3)}}}{{{m} \cdot {d}}} \approx {sci(v)}$ J/(g·°C).", JGC)
@tpl("ae_qmetal", 2)
def _(R):
    s, c = R.choice(list(CPM.items())); m, mw, t1, tw = R.choice([20, 25, 40, 50, 75, 100, 150]), R.choice([50, 100, 150, 200]), R.choice([80, 90, 95, 99, 100]), R.choice([18, 20, 22, 25]); tf = (float(m * c) * t1 + mw * 4.18 * tw) / (float(m * c) + mw * 4.18); tf = round(tf, 1); w = R.randrange(3)
    if tf - tw < 1: return None
    if w == 0: v = mw * 4.18 * (tf - tw) / (m * (t1 - tf)); o = [x for x in CPM if abs(float(CPM[x]) - v) > .05]; near = min(CPM, key=lambda x: abs(float(CPM[x]) - v)); return ax(R, f"{m} g of a metal at {t1} °C is put into {mw} g of water at {tw} °C. The final temperature is {tf:.1f} °C. What is the specific heat of the metal?" + CW, v, [v * 2, v / 2, mw * 4.18 * (tf - tw) / (m * (t1 - tw)) * 1.3, v * 1.5], rf"Heat taken in by the water: ${mw} \cdot 4.18 \cdot {tf - tw:.1f} \approx {sci(mw * 4.18 * (tf - tw))}$ J. The metal lost the same: $c = \frac{{{sci(mw * 4.18 * (tf - tw))}}}{{{m} \cdot {t1 - tf:.1f}}} \approx {sci(v)}$ J/(g·°C).", JGC)
    if w == 1: return mc(f"{m} g of {s} at {t1} °C ($c = {n_(c)}$ J/(g·°C)) is put into {mw} g of water at {tw} °C." + CW + " No heat is lost. What is the final temperature?", f"{tf:.1f} °C", [f"{(t1 + tw) / 2:.1f} °C", f"{(m * t1 + mw * tw) / (m + mw):.1f} °C", f"{tw + (tf - tw) / 2:.1f} °C"], rf"The heat lost by the metal is equal to the heat gained by the water: ${m} \cdot {n_(c)} \cdot ({t1} - T) = {mw} \cdot 4.18 \cdot (T - {tw})$, so $T \approx {tf:.1f}$ °C.")
    a, b = R.sample(list(CPM), 2)
    if abs(CPM[a] - CPM[b]) < F(3, 100): return None
    hi = a if CPM[a] > CPM[b] else b; return mc(f"Equal masses of {a} ($c = {n_(CPM[a])}$ J/(g·°C)) and {b} ($c = {n_(CPM[b])}$ J/(g·°C)) at {t1} °C are put into two cups with {mw} g of water at {tw} °C each. In which cup is the final temperature higher?", f"In the cup with {hi}", [f"In the cup with {b if hi == a else a}", "They are equal, because the masses are equal", "They are equal, because the metals have the same temperature"], f"The metal with the greater specific heat gives off more heat for each degree.")
SOLH = [("NaOH", "-44.5", 40), ("CaCl2", "-81.3", 111), ("NH4NO3", "+25.7", 80), ("KNO3", "+34.9", 101), ("NH4Cl", "+14.8", 53.5), ("LiCl", "-37.0", 42.5), ("KOH", "-57.6", 56), ("LiBr", "-48.8", 87), ("KCl", "+17.2", 74.5)]
@tpl("ae_qsol", 3)
def _(R):
    s, h, M_ = R.choice(SOLH); h = float(h); m, mw = R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([50, 75, 100, 150, 200]); tot = m + mw; d = round(abs(h) * 1000 * m / M_ / (tot * 4.18), 1); w = R.randrange(2)
    if not 1 <= d <= 30: return None
    q = tot * 4.18 * d; n = m / M_; v = q / n / 1000; t = R.choice([20, 21, 22, 23]); up = h < 0
    st = f"{m} g of {f_(s)} (molar mass {n_(F(str(M_)))} g/mol) is dissolved in {mw} g of water in a foam cup. The temperature {'rises' if up else 'falls'} from {t:.1f} °C to {t + (d if up else -d):.1f} °C. The specific heat of the solution is 4.18 J/(g·°C). "
    r, o = sf(v), [sf(mw * 4.18 * d / n / 1000) if m > 5 else sf(v * 2), sf(q / 1000), sf(v / 2)]
    if w == 0: return ax(R, st + "How much heat does the solution take in or give off?", q, [m * 4.18 * d, q * 2, q / 2, q * 1.5], rf"$q = {tot} \cdot 4.18 \cdot {d} \approx {sci(q)}$ J. The mass is that of the whole solution.", JL)
    sn = "-" if up else "+"; op = "+" if up else "-"; f = lambda s_, x: f"${s_}{n_(x)}$ kJ/mol"; return mc(st + "What is the enthalpy change for one mole of the solid?", f(sn, r), [f(op, r), f(sn, sf(q / 1000)), f(op, sf(q / 1000))], rf"$q = {tot} \cdot 4.18 \cdot {d} \approx {sci(q)}$ J, $n = \frac{{{m}}}{{{n_(F(str(M_)))}}} \approx {sci(n)}$ mol. $\frac{{{sci(q / 1000)}}}{{{sci(n)}}} \approx {sci(v)}$ kJ/mol. The solution became {'warmer, so the process gives off heat and the sign is minus' if up else 'colder, so the process takes in heat and the sign is plus'}.")
@tpl("ae_qph", 3)
def _(R):
    m = R.choice([10, 18, 20, 25, 36, 40, 50, 100]); w = R.randrange(3); t = R.choice([20, 25, 40, 50, 60]); H = r" Heat of fusion of ice: 334 J/g, heat of vaporization of water: 2260 J/g, specific heat of water: 4.18 J/(g·°C)."
    if w == 0: q = m * 334 + m * 4.18 * t; return ax(R, f"How much heat turns {m} g of ice at 0 °C into water at {t} °C?" + H, q / 1000, [m * 334 / 1000, m * 4.18 * t / 1000, q / 500, q / 2000], rf"Melting: ${m} \cdot 334 = {m * 334}$ J. Warming: ${m} \cdot 4.18 \cdot {t} = {n_(F(m * 418 * t, 100))}$ J. Together {sci(q / 1000)} kJ.", KJ)
    if w == 1: q = m * 2260 + m * 4.18 * (100 - t); return ax(R, f"How much heat turns {m} g of water at {t} °C into steam at 100 °C?" + H, q / 1000, [m * 2260 / 1000, m * 4.18 * (100 - t) / 1000, q / 500, (m * 2260 + m * 4.18 * (100 - t) * 2) / 1000], rf"Warming: ${m} \cdot 4.18 \cdot {100 - t} = {n_(F(m * 418 * (100 - t), 100))}$ J. Boiling: ${m} \cdot 2260 = {m * 2260}$ J. Together {sci(q / 1000)} kJ.", KJ)
    a = R.choice([100, 200, 300, 400, 500, 250]); x = R.choice([10, 20, 30, 40]); q = 334 * x; d = q / (4.18 * a); return ax(R, f"{x} g of ice at 0 °C melts in {a} g of water. By how many degrees does this water become colder just because of the melting?" + H, d, [d * 2, d / 2, 2260 * x / (4.18 * a) if 2260 * x / (4.18 * a) < 100 else d * 3, d * 1.5], rf"Melting takes ${x} \cdot 334 = {q}$ J. $\Delta T = \frac{{{q}}}{{{a} \cdot 4.18}} \approx {sci(d)}$ °C.", CEL)
@tpl("ae_hcurve", 2)
def _(R):
    tm, tb = R.choice([10, 20, 30, 40]), R.choice([80, 90, 100, 110]); a, b, c, d, e = R.choice([1, 2]), R.choice([2, 3, 4]), R.choice([2, 3]), R.choice([5, 6, 7]), 2; x = [0, a, a + b, a + b + c, a + b + c + d, a + b + c + d + e]; y = [tm - 20, tm, tm, tb, tb, tb + 20]; g = dict(x=[0, x[-1] + 1], y=[-20, 140], l=[[[p, q] for p, q in zip(x, y)]], xl="heat, kJ", yl="T, °C"); st = "The heating curve of 1 mol of a pure substance is shown: it starts as a solid and ends as a gas. "; w = R.randrange(5)
    if w == 0: n, v = R.choice([("melting", tm), ("boiling", tb)]); return iw(R, st + f"What is its {n} point?", v, [tb if v == tm else tm, v + 10, v - 10 if v > 10 else v + 30], f"The temperature does not change while the substance is {n}: the {'first' if v == tm else 'second'} flat part is at {v} °C.", " °C", g=g)
    if w == 1: n, v, z = R.choice([("melt", b, "first"), ("evaporate", d, "second")]); return iw(R, st + f"How much heat is needed to {n} 1 mol of it at the {'melting' if n == 'melt' else 'boiling'} point?", v, [d if v == b else b, x[2] if v == b else x[4], v + 1, v + 2], f"It is the length of the {z} flat part: {v} kJ.", " kJ", g=g)
    if w == 2: return mc(st + "Why does the temperature stay the same on the flat parts?", "The heat is used to separate the particles, not to make them faster", ["No heat is given to the substance there", "The substance gives all the heat back", "The particles become heavier"], "The average kinetic energy stays the same, and the potential energy grows.", g=g)
    if w == 3: return mc(st + "Why is the second flat part longer than the first?", "On boiling the particles are separated completely, and on melting only a little", ["The gas has a greater mass", "Boiling breaks the covalent bonds", "The heater is weaker at the end"], "So more energy is needed.", g=g)
    k = R.choice([0, 1, 2, 3, 4]); N_ = ["Only a solid", "A solid and a liquid", "Only a liquid", "A liquid and a gas", "Only a gas"]; u = F(x[k] + x[k + 1], 2); return mc(st + f"What is in the container when {n_(u)} kJ of heat has been given?", N_[k], [N_[i] for i in R.sample([i for i in range(5) if i != k], 3)], "Sloping parts are one phase that becomes warmer. Flat parts are a change of phase, when two phases are present.", g=g)
cd("ae_qdeck", 1, [
 ("The temperature of the water in a calorimeter rises during a reaction. What is the sign of $\\Delta H$ of the reaction?", "Negative", ["Positive", "Zero", "It cannot be found"], "The reaction gives heat to the water."),
 ("An instant cold pack becomes cold when `NH4NO3` dissolves. What is true?", "The process takes in heat from the water", ["The process gives off heat", "The water gives off cold", "No energy is exchanged"], "So $\\Delta H$ of the dissolving is positive."),
 ("A part of the heat of a reaction escapes from the cup. The reaction gives off heat. How does this change the result for the size of $\\Delta H$?", "It is too small", ["It is too great", "It does not change", "It changes its sign"], "The measured rise of the temperature is too small."),
 ("Why is a foam cup used as a calorimeter?", "It lets little heat through", ["It reacts with acids", "It conducts heat well", "It keeps the pressure high"], "So almost all the heat stays in the solution."),
 ("What does a calorimeter that is open to the air measure?", "The enthalpy change, because the pressure is constant", ["The entropy change", "The activation energy", "The equilibrium constant"], "$q_p = \\Delta H$."),
 ("Equal amounts of heat are given to equal masses of water and copper. Which becomes warmer?", "Copper, because its specific heat is smaller", ["Water, because its specific heat is greater", "They become equally warm", "Water, because it is a liquid"], "$\\Delta T = \\frac{q}{mc}$."),
 ("A hot and a cold piece of metal touch. When does the flow of heat stop?", "When their temperatures are equal", ["When their masses are equal", "When their specific heats are equal", "When the cold one is hotter"], "This is thermal equilibrium: the average kinetic energies are equal."),
 ("50 mL of 1 M `HCl` and 50 mL of 1 M `NaOH` are mixed, and the temperature rises by 6.5 °C. What happens with 100 mL and 100 mL?", "The temperature also rises by 6.5 °C", ["It rises by 13 °C", "It rises by 3.25 °C", "It does not rise"], "Twice as much heat warms twice as much solution."),
 ("Which quantity must be known to find the heat taken in by a solution?", "Its mass, its specific heat and its change of temperature", ["Its color, its volume and its pH", "Only its temperature at the end", "Only its molar mass"], "$q = mc\\Delta T$."),
 ("What is the temperature of a mixture of ice and water as long as both are present?", "0 °C", ["Below 0 °C", "Above 0 °C", "It rises steadily"], "All the heat goes into the melting of the ice."),
])
# ================= 6.2 enthalpy =================
# standard enthalpies of formation, kJ/mol
HF = {"H2O": -286, "CO2": -394, "CO": -111, "CH4": -75, "C2H6": -85, "C3H8": -104, "C2H4": 52, "C2H2": 227, "NH3": -46, "NO": 90, "NO2": 33, "SO2": -297, "SO3": -396, "Fe2O3": -824, "Al2O3": -1676, "CaO": -635, "CaCO3": -1207, "HCl": -92, "CH3OH": -239, "C2H5OH": -278, "C6H6": 49, "MgO": -602, "H2S": -21, "N2O": 82, "N2H4": 51, "P4O10": -2984, "Ca(OH)2": -986, "NaHCO3": -951, "Na2CO3": -1131, "CuO": -157, "ZnO": -348, "ZnS": -206, "MgCO3": -1096}
for e in ("H2", "O2", "N2", "C", "S", "Fe", "Al", "Ca", "Cl2", "Mg", "P4", "Cu", "Zn"): HF[e] = 0
HRX = ["CH4 + 2O2 -> CO2 + 2H2O", "2C2H6 + 5O2 -> 4CO + 6H2O", "2C2H6 + 7O2 -> 4CO2 + 6H2O", "C3H8 + 5O2 -> 3CO2 + 4H2O", "C2H4 + 3O2 -> 2CO2 + 2H2O", "2C2H2 + 5O2 -> 4CO2 + 2H2O", "4NH3 + 5O2 -> 4NO + 6H2O", "2NO + O2 -> 2NO2", "2SO2 + O2 -> 2SO3", "Fe2O3 + 3CO -> 2Fe + 3CO2", "CaCO3 -> CaO + CO2", "2Al + Fe2O3 -> Al2O3 + 2Fe", "2CO + O2 -> 2CO2", "2H2S + 3O2 -> 2SO2 + 2H2O", "C2H4 + H2 -> C2H6", "2CH3OH + 3O2 -> 2CO2 + 4H2O", "C2H5OH + 3O2 -> 2CO2 + 3H2O", "CaO + H2O -> Ca(OH)2", "N2H4 + O2 -> N2 + 2H2O", "2NaHCO3 -> Na2CO3 + H2O + CO2", "CuO + H2 -> Cu + H2O", "2ZnS + 3O2 -> 2ZnO + 2SO2", "MgCO3 -> MgO + CO2", "C2H2 + 2H2 -> C2H6", "4NO2 -> 2N2O + 3O2", "2N2O -> 2N2 + O2", "2H2S + SO2 -> 3S + 2H2O", "4NH3 + 3O2 -> 2N2 + 6H2O", "CO2 + 4H2 -> CH4 + 2H2O", "N2O + NO2 -> 3NO"]
def dh(t, D): r = Rx(t); return sum(k * D[f] for k, f in r.r) - sum(k * D[f] for k, f in r.l)
pm = lambda x: f"${'+' if x > 0 else ''}{n_(x)}$"
@tpl("ae_hform", 2)
def _(R):
    t = R.choice(HRX); r = Rx(t); v = dh(t, HF); al = [f for _, f in r.l + r.r]; non = [f for f in al if HF[f]]; data = ", ".join(f"{f_(f)} {pm(HF[f])}" for f in non); w = R.randrange(3); L_, P_ = sum(k * HF[f] for k, f in r.l), sum(k * HF[f] for k, f in r.r)
    if w < 2: return sg(R, f"Standard enthalpies of formation in kJ/mol: {data}{' (liquid)' if non[-1] == 'H2O' else ''}. What is $\\Delta H^\\circ$ of the reaction {r.tex()}?".replace(f"{f_('H2O')} {pm(HF['H2O'])} (liquid)", f"{f_('H2O')} (liquid) {pm(HF['H2O'])}"), v, [sum(HF[f] for _, f in r.r) - sum(HF[f] for _, f in r.l), P_ + L_, P_], f"Products minus reactants, with the coefficients: ${n_(P_)} - ({n_(L_)}) = {n_(v)}$ kJ. The value for an element in its usual form is zero.", KJ)
    u = R.choice(non); k = r.k(u); q = ", ".join(f"{f_(f)} {pm(HF[f])}" for f in non if f != u); x = HF[u]
    return sg(R, f"For the reaction {r.tex()} the enthalpy change is {pm(v)} kJ. Standard enthalpies of formation in kJ/mol: {q}. What is the standard enthalpy of formation of {f_(u)}?", x, [x * k if k > 1 else v, v, x + 100], f"Products minus reactants is {pm(v)} kJ. Solve for the unknown value: {pm(x)} kJ/mol.", KJM) if len(non) > 1 else None
@tpl("ae_hst", 1)
def _(R):
    t = R.choice(HRX); r = Rx(t); v = dh(t, HF); k, f = R.choice(r.l + r.r); n = R.choice([F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(3, 2), 2, F(5, 2), 3, 4, 5]); q = F(abs(v) * n, k); w = R.randrange(3); rel = v < 0
    if not ok(q, 4) or n == k: return None
    st = f"{r.tex()}, $\\Delta H^\\circ$ = {pm(v)} kJ. "; use = f in [y for _, y in r.l]
    if w == 0: return an(R, st + f"How much heat is {'given off' if rel else 'taken in'} when {n_(n)} mol of {f_(f)} {'reacts' if use else 'forms'}?", q, [abs(v) * n if k > 1 else abs(v), abs(v), q * 2, q / 2], rf"$\frac{{{abs(v)}}}{{{k}}} \cdot {n_(n)} = {n_(q)}$ kJ.", KJ)
    m = n * M(f)
    if w == 1 and all(e in AR for e in parse(f)): return an(R, st + f"How much heat is {'given off' if rel else 'taken in'} when {n_(m)} g of {f_(f)} {'reacts' if use else 'forms'}?" + ar(f).v[0], q, [abs(v) * n if k > 1 else abs(v), q * 2, abs(v), q / 2], rf"$n = \frac{{{n_(m)}}}{{{n_(M(f))}}} = {n_(n)}$ mol. $\frac{{{abs(v)}}}{{{k}}} \cdot {n_(n)} = {n_(q)}$ kJ.", KJ) if ok(m, 4) else None
    return an(R, st + f"How many moles of {f_(f)} {'react' if use else 'form'} when {n_(q)} kJ of heat is {'given off' if rel else 'taken in'}?", n, [n / k if k > 1 else n * 2, n * 3, n / 2, n * k if k > 2 else n * 4], rf"$n = {k} \cdot \frac{{{n_(q)}}}{{{abs(v)}}} = {n_(n)}$ mol.", U("mol"))
@tpl("ae_hsign", 1)
def _(R):
    E = ["Water freezes", "Methane burns", "Steam turns into water", "An acid reacts with a base", "Iron rusts", "Two atoms of hydrogen form a molecule", "Sodium reacts with water", "Glucose is oxidized in cells", "Iodine vapor turns into crystals", "An atom of chlorine gains an electron"]; A_ = ["Ice melts", "Water evaporates", "Dry ice turns into a gas", "A molecule of chlorine breaks into atoms", "An atom of sodium loses an electron", "Limestone breaks up into calcium oxide and carbon dioxide", "Water is split into hydrogen and oxygen", "Plants make glucose from carbon dioxide and water", "Alcohol dries on the skin"]; x = R.random() < .5; y, n = (E, A_) if x else (A_, E); w = R.randrange(2)
    if w: return mc(f"Which process {'gives off' if x else 'takes in'} heat?", R.choice(y), R.sample(n, 3), "Forming bonds and attractions gives off energy. Breaking them needs energy. Burning and neutralization give off heat.")
    z = R.choice(y); return mc(f"{z}. What is the sign of $\\Delta H$, and what happens to the surroundings?", f"{'Negative' if x else 'Positive'}, and the surroundings become {'warmer' if x else 'colder'}", [f"{'Positive' if x else 'Negative'}, and the surroundings become {'colder' if x else 'warmer'}", f"{'Negative' if x else 'Positive'}, and the surroundings become {'colder' if x else 'warmer'}", "Zero, and the surroundings do not change"], f"The process {'gives energy to' if x else 'takes energy from'} the surroundings.")
cd("ae_hdeck", 1, [
 ("What is the standard enthalpy of formation of `O2`?", "0", ["−286 kJ/mol", "+249 kJ/mol", "+498 kJ/mol"], "It is an element in its usual form at 25 °C and 1 atm."),
 ("Which equation shows the formation of 1 mol of `H2O` from the elements?", "$\\mathrm{H_2(g) + \\frac{1}{2}O_2(g) \\rightarrow H_2O(l)}$", ["$\\mathrm{2H_2(g) + O_2(g) \\rightarrow 2H_2O(l)}$", "$\\mathrm{2H(g) + O(g) \\rightarrow H_2O(l)}$", "$\\mathrm{H^+(aq) + OH^-(aq) \\rightarrow H_2O(l)}$"], "One mole of the compound must form from the elements in their usual forms."),
 ("In a reaction that gives off heat, which have the lower enthalpy?", "The products", ["The reactants", "They are equal", "The catalyst"], "The difference goes to the surroundings."),
 ("The burning of hydrogen gives `H2O(l)` or `H2O(g)`. In which case is more heat given off?", "With `H2O(l)`", ["With `H2O(g)`", "It is the same", "No heat is given off with `H2O(l)`"], "When steam turns into water, it gives off heat too."),
 ("$\\Delta H$ of a reaction is −50 kJ. What is $\\Delta H$ of the reverse reaction?", "+50 kJ", ["−50 kJ", "0", "+100 kJ"], "The size is the same, and the sign is opposite."),
 ("The molar enthalpy of fusion of a substance is 6 kJ/mol. How much heat is given off when 2 mol of it freezes?", "12 kJ", ["6 kJ", "3 kJ", "None, heat is taken in"], "Freezing is the reverse of melting."),
 ("Why is the enthalpy of vaporization of water high?", "Hydrogen bonds between the molecules must be broken", ["The O–H bonds must be broken", "Water has a large molar mass", "Steam has a high density"], "The molecules stay whole."),
 ("What does $\\Delta H$ of a reaction depend on?", "On the reactants and the products, not on the way between them", ["On the catalyst", "On the time", "On the shape of the container"], "Enthalpy is a state function."),
 ("Which form of carbon has the standard enthalpy of formation of zero?", "Graphite", ["Diamond", "Carbon vapor", "Carbon dioxide"], "It is the most stable form under standard conditions."),
])
# ================= 6.3 Hess =================
def cmb(R, n=2):
    """Equations that share a substance, and their sum."""
    for _ in range(60):
        ts = R.sample(HEQ, n); ks = [R.choice([1, -1, 1, -1, 2, -2, F(1, 2), F(-1, 2)]) for _ in ts]; t = {}
        for (e, h), k in zip(ts, ks):
            r = Rx(e)
            for c, f in r.l: t[f] = t.get(f, 0) - c * k
            for c, f in r.r: t[f] = t.get(f, 0) + c * k
        alls = [f for e, _ in ts for _, f in Rx(e).l + Rx(e).r]; gone = [f for f in set(alls) if t[f] == 0 and alls.count(f) > 1]; t = {f: c for f, c in t.items() if c}
        if not gone or any(F(c).denominator > 1 for c in t.values()) or not any(c < 0 for c in t.values()) or not any(c > 0 for c in t.values()) or sum(abs(c) for c in t.values()) > 14: continue
        if math.gcd(*[int(abs(c)) for c in t.values()]) > 1 or len(t) > 5: continue
        h = sum(k * hh for (_, hh), k in zip(ts, ks))
        if F(h).denominator > 1: continue
        l = [(-c, f) for f, c in t.items() if c < 0]; r = [(c, f) for f, c in t.items() if c > 0]
        if {f for _, f in l} == {f for _, f in r}: continue
        side = lambda q: " + ".join((str(c) if c > 1 else "") + f for c, f in q); return ts, ks, side(l) + " -> " + side(r), h, sorted(gone)
    return None
HEQ = [(e, dh(e, HF)) for e in ["C + O2 -> CO2", "2CO + O2 -> 2CO2", "2H2 + O2 -> 2H2O", "N2 + O2 -> 2NO", "2NO + O2 -> 2NO2", "S + O2 -> SO2", "2SO2 + O2 -> 2SO3", "N2 + 3H2 -> 2NH3", "CH4 + 2O2 -> CO2 + 2H2O", "C2H4 + 3O2 -> 2CO2 + 2H2O", "2C2H6 + 7O2 -> 4CO2 + 6H2O", "2C2H2 + 5O2 -> 4CO2 + 2H2O", "4NH3 + 3O2 -> 2N2 + 6H2O", "4Al + 3O2 -> 2Al2O3", "Fe2O3 + 3CO -> 2Fe + 3CO2", "2Ca + O2 -> 2CaO", "CaCO3 -> CaO + CO2", "CaO + H2O -> Ca(OH)2", "2Mg + O2 -> 2MgO", "4Fe + 3O2 -> 2Fe2O3", "2CH3OH + 3O2 -> 2CO2 + 4H2O", "C + 2H2 -> CH4", "2N2 + O2 -> 2N2O", "2Cu + O2 -> 2CuO", "2Zn + O2 -> 2ZnO"]]
wk = lambda k: {1: "as it is", -1: "reversed", 2: "multiplied by 2", -2: "reversed and multiplied by 2", F(1, 2): "divided by 2", F(-1, 2): "reversed and divided by 2"}[k]
@tpl("ae_hess", 2)
def _(R):
    c = cmb(R, 2)
    if not c: return None
    ts, ks, e, h, gone = c; st = "Two reactions are known:\n\n" + "\n\n".join(f"({i + 1}) {rn(t)}, $\\Delta H$ = {pm(v)} kJ" for i, (t, v) in enumerate(ts)); a, b = ts[0][1], ts[1][1]
    return sg(R, st + f"\n\nWhat is $\\Delta H$ of the reaction {rn(e)}?", h, [a + b, a - b, b - a, ks[0] * a - ks[1] * b], f"Take reaction 1 {wk(ks[0])} and reaction 2 {wk(ks[1])}. Then {', '.join(f_(x) for x in gone)} cancel{'s' if len(gone) == 1 else ''}: ${' + '.join('(' + n_(k * v) + ')' for k, (_, v) in zip(ks, ts))} = {n_(h)}$ kJ.", KJ)
@tpl("ae_hess3", 3)
def _(R):
    c = cmb(R, 3)
    if not c or len(c[4]) < 2: return None
    ts, ks, e, h, gone = c; st = "Three reactions are known:\n\n" + "\n\n".join(f"({i + 1}) {rn(t)}, $\\Delta H$ = {pm(v)} kJ" for i, (t, v) in enumerate(ts)); a = [v for _, v in ts]
    return sg(R, st + f"\n\nWhat is $\\Delta H$ of the reaction {rn(e)}?", h, [sum(a), h + 2 * abs(ks[0] * a[0]), h - 2 * abs(ks[1] * a[1])], "Take " + ", ".join(f"reaction {i + 1} {wk(k)}" for i, k in enumerate(ks)) + f". Then {', '.join(f_(x) for x in gone)} cancel: ${' + '.join('(' + n_(k * v) + ')' for k, v in zip(ks, a))} = {n_(h)}$ kJ.", KJ)
@tpl("ae_hscale", 1)
def _(R):
    t, v = R.choice(HEQ); r = Rx(t); k = R.choice([-1, 2, -2, 3, F(1, 2), F(-1, 2), -3]); l, g = (r.l, r.r) if k > 0 else (r.r, r.l)
    if F(v * k).denominator > 1: return None
    fx = lambda c: "" if c == 1 else str(c) if F(c).denominator == 1 else rf"\frac{{{F(c).numerator}}}{{{F(c).denominator}}}"; side = lambda q: " + ".join(fx(abs(k) * c) + tx(f) for c, f in q)
    return sg(R, f"{rn(t)}, $\\Delta H$ = {pm(v)} kJ. What is $\\Delta H$ of the reaction $\\mathrm{{{side(l)} \\rightarrow {side(g)}}}$?", v * k, [v, -v, v * 4], f"The equation is {'reversed, so the sign changes' if k == -1 else ('reversed and ' if k < 0 else '') + ('multiplied by ' + str(abs(k)) if abs(k) > 1 else 'divided by 2')}: {pm(v * k)} kJ.", KJ)
@tpl("ae_hsum", 1)
def _(R):
    a, b = [R.choice([-1, 1]) * R.choice(range(20, 400, 5)) for _ in "ab"]; w = R.randrange(3); X = R.choice([("A", "B", "C"), ("X", "Y", "Z"), ("P", "Q", "R")]); ar_ = lambda p, q: rf"$\mathrm{{{p} \rightarrow {q}}}$"
    if a + b == 0 or a == b: return None
    if w == 0: return sg(R, f"{ar_(X[0], X[1])}, $\\Delta H$ = {pm(a)} kJ. {ar_(X[1], X[2])}, $\\Delta H$ = {pm(b)} kJ. What is $\\Delta H$ of {ar_(X[0], X[2])}?", a + b, [a - b, b - a, a], f"Add the steps: ${a} + ({b}) = {a + b}$ kJ.", KJ)
    if w == 1: return sg(R, f"{ar_(X[0], X[1])}, $\\Delta H$ = {pm(a)} kJ. {ar_(X[0], X[2])}, $\\Delta H$ = {pm(b)} kJ. What is $\\Delta H$ of {ar_(X[1], X[2])}?", b - a, [a + b, a, b], f"Go back from {X[1]} to {X[0]}, then to {X[2]}: ${-a} + ({b}) = {b - a}$ kJ.", KJ)
    return sg(R, f"{ar_(X[0], X[1])}, $\\Delta H$ = {pm(a)} kJ. {ar_(X[1], X[2])}, $\\Delta H$ = {pm(b)} kJ. What is $\\Delta H$ of {ar_(X[2], X[0])}?", -a - b, [a - b, b - a, a], f"The sum of the steps is {pm(a + b)} kJ, and the reaction goes the other way.", KJ)
cd("ae_hsdeck", 1, [
 ("What does Hess's law say?", "The enthalpy change is the same whatever steps the reaction takes", ["The heat of a reaction is always negative", "The rate depends on the number of steps", "The enthalpy change depends on the catalyst"], "Enthalpy is a state function."),
 ("An equation is multiplied by 3. What happens to $\\Delta H$?", "It is multiplied by 3", ["It does not change", "It is divided by 3", "It is raised to the third power"], "Three times as much substance reacts."),
 ("An equation is reversed. What happens to $\\Delta H$?", "It changes its sign", ["It does not change", "It becomes zero", "It doubles"], "If one direction gives off heat, the other one takes it in."),
 ("Why is Hess's law useful for the reaction `2C + O2 -> 2CO`?", "The reaction cannot be measured alone, because some `CO2` always forms", ["The reaction does not exist", "The reaction gives off no heat", "Its enthalpy change depends on the way"], "It is found from the burning of `C` and of `CO`, which are easy to measure."),
 ("Two equations are added. What may be cancelled?", "The same substance in the same state on the left and on the right", ["Any two gases", "All the elements", "The substance with the larger coefficient"], "For example `H2O(l)` and `H2O(g)` do not cancel."),
 ("The burning of diamond gives off 395.4 kJ/mol, and that of graphite 393.5 kJ/mol. What is $\\Delta H$ for turning graphite into diamond?", "+1.9 kJ/mol", ["−1.9 kJ/mol", "+788.9 kJ/mol", "−788.9 kJ/mol"], "−393.5 − (−395.4) = +1.9."),
 ("How is $\\Delta H^\\circ$ of a reaction found from standard enthalpies of formation?", "The sum for the products minus the sum for the reactants", ["The sum for the reactants minus the sum for the products", "The sum for all the substances", "The product of all the values"], "This is Hess's law: the reactants are broken down to elements, then the products are built."),
 ("`H2O(l) -> H2O(g)` has $\\Delta H$ = +44 kJ. The burning of `CH4` to `H2O(l)` has −890 kJ. What is it to `H2O(g)`?", "−802 kJ", ["−846 kJ", "−978 kJ", "−934 kJ"], "Two moles of water form: −890 + 2 · 44 = −802."),
])
# ================= 6.4 bond enthalpies =================
BE = {"H-H": 436, "O=O": 498, "N#N": 945, "Cl-Cl": 243, "Br-Br": 193, "F-F": 155, "C-H": 413, "C-C": 348, "C=C": 614, "C#C": 839, "O-H": 463, "N-H": 391, "C=O": 799, "H-Cl": 431, "H-Br": 366, "H-F": 567, "C-Cl": 339, "C-O": 358, "C-Br": 276, "N-N": 163, "O-O": 146, "I-I": 151, "H-I": 299, "C-F": 485}
BR = {"H2": {"H-H": 1}, "O2": {"O=O": 1}, "N2": {"N#N": 1}, "Cl2": {"Cl-Cl": 1}, "Br2": {"Br-Br": 1}, "F2": {"F-F": 1}, "I2": {"I-I": 1}, "CH4": {"C-H": 4}, "C2H6": {"C-H": 6, "C-C": 1}, "C2H4": {"C-H": 4, "C=C": 1}, "C2H2": {"C-H": 2, "C#C": 1}, "C3H8": {"C-H": 8, "C-C": 2}, "H2O": {"O-H": 2}, "NH3": {"N-H": 3}, "CO2": {"C=O": 2}, "HCl": {"H-Cl": 1}, "HBr": {"H-Br": 1}, "HF": {"H-F": 1}, "HI": {"H-I": 1}, "CH3Cl": {"C-H": 3, "C-Cl": 1}, "CH3Br": {"C-H": 3, "C-Br": 1}, "CH3OH": {"C-H": 3, "C-O": 1, "O-H": 1}, "N2H4": {"N-N": 1, "N-H": 4}, "H2O2": {"O-O": 1, "O-H": 2}, "C2H5Cl": {"C-H": 5, "C-C": 1, "C-Cl": 1}, "CCl4": {"C-Cl": 4}, "CH2ClCH2Cl": {"C-H": 4, "C-C": 1, "C-Cl": 2}, "C2H5OH": {"C-H": 5, "C-C": 1, "C-O": 1, "O-H": 1}, "CF4": {"C-F": 4}}
BX = ["H2 + Cl2 -> 2HCl", "H2 + Br2 -> 2HBr", "H2 + F2 -> 2HF", "2H2 + O2 -> 2H2O", "N2 + 3H2 -> 2NH3", "CH4 + 2O2 -> CO2 + 2H2O", "C2H4 + H2 -> C2H6", "C2H2 + 2H2 -> C2H6", "CH4 + Cl2 -> CH3Cl + HCl", "C2H4 + Cl2 -> CH2ClCH2Cl", "C2H4 + HCl -> C2H5Cl", "C3H8 + 5O2 -> 3CO2 + 4H2O", "N2H4 + O2 -> N2 + 2H2O", "2H2O2 -> 2H2O + O2", "C2H4 + 3O2 -> 2CO2 + 2H2O", "CH4 + Br2 -> CH3Br + HBr", "C2H4 + H2O -> C2H5OH", "2CH3OH + 3O2 -> 2CO2 + 4H2O", "H2 + I2 -> 2HI", "CH4 + 4Cl2 -> CCl4 + 4HCl", "C2H2 + H2 -> C2H4", "CH4 + 4F2 -> CF4 + 4HF", "N2H4 + H2 -> 2NH3", "CH3OH + HCl -> CH3Cl + H2O", "C2H6 + Cl2 -> C2H5Cl + HCl"]
bt = lambda b: "$" + r"\mathrm{" + b.replace("-", "{-}").replace("=", "{=}").replace("#", r"{\equiv}") + "}$"
def bsum(q):
    t = {}
    for k, f in q:
        for b, n in BR[f].items(): t[b] = t.get(b, 0) + k * n
    return t
bsh = lambda t: " + ".join((f"{n} \\cdot " if n > 1 else "") + str(BE[b]) for b, n in t.items())
@tpl("ae_bond", 2)
def _(R):
    t = R.choice(BX); r = Rx(t); l, g = bsum(r.l), bsum(r.r); sl, sg_ = [sum(BE[b] * n for b, n in z.items()) for z in (l, g)]; v = sl - sg_; bs = list(dict.fromkeys(list(l) + list(g))); w = R.randrange(3); data = ", ".join(f"{bt(b)} {BE[b]}" for b in bs)
    if w < 2: return sg(R, f"Bond enthalpies in kJ/mol: {data}. Estimate $\\Delta H$ of the reaction {r.tex()}. All the substances are gases.", v, [sum(BE[b] for b in l) - sum(BE[b] for b in g), sl, -sg_], f"Broken: ${bsh(l)} = {sl}$ kJ. Formed: ${bsh(g)} = {sg_}$ kJ. $\\Delta H = {sl} - {sg_} = {v}$ kJ.", KJ)
    u = R.choice(bs); k = l.get(u, 0) - g.get(u, 0)
    if k == 0 or abs(k) > 4: return None
    return an(R, f"For the reaction {r.tex()} (all gases) $\\Delta H$ = {pm(v)} kJ. Bond enthalpies in kJ/mol: {', '.join(f'{bt(b)} {BE[b]}' for b in bs if b != u)}. What is the bond enthalpy of {bt(u)}?", BE[u], [BE[u] * abs(k) if abs(k) > 1 else BE[u] + abs(v), F(BE[u] * abs(k), 2) if abs(k) > 2 else BE[u] - 60, abs(v) if abs(v) > 20 else BE[u] + 90, BE[u] + 120], f"Broken minus formed is {pm(v)} kJ. The bond {bt(u)} is {'broken' if k > 0 else 'formed'} {abs(k)} time{'s' if abs(k) > 1 else ''} more than {'formed' if k > 0 else 'broken'}: {BE[u]} kJ/mol.", KJM)
@tpl("ae_bcount", 1)
def _(R):
    t = R.choice(BX); r = Rx(t); w = R.randrange(3)
    if w == 0: z, q, n_s = R.choice([("broken", r.l, "reactants"), ("formed", r.r, "products")]); b = bsum(q); u = R.choice(list(b)); return iw(R, f"All the bonds of the reactants are broken and all the bonds of the products are formed in the reaction {r.tex()}. How many bonds {bt(u)} are {z}?", b[u], [b[u] + 1, b[u] * 2, b[u] - 1, b[u] + 2], f"Count them in the {n_s} together with the coefficients.")
    f = R.choice([x for x in BR if len(BR[x]) > 1 or list(BR[x].values())[0] > 1]); v = sum(BE[b] * n for b, n in BR[f].items()); return an(R, f"Bond enthalpies in kJ/mol: {', '.join(f'{bt(b)} {BE[b]}' for b in BR[f])}. How much energy is needed to break all the bonds in 1 mol of {f_(f)}?", v, [sum(BE[b] for b in BR[f]), v + BE[list(BR[f])[0]], v - BE[list(BR[f])[0]], v * 2], f"${bsh(BR[f])} = {v}$ kJ.", KJ) if ok(v, 4) else None
@tpl("ae_bsgn", 1)
def _(R):
    a, b = R.choice(range(400, 3000, 50)), R.choice(range(400, 3000, 50))
    if abs(a - b) < 50 or abs(a - b) > 1500: return None
    x = a < b; w = R.randrange(2)
    if w: return mc(f"In a reaction {a} kJ is needed to break the old bonds, and {b} kJ is given off when the new bonds form. Which statement is true?", f"The reaction {'gives off' if x else 'takes in'} {abs(a - b)} kJ", [f"The reaction {'takes in' if x else 'gives off'} {abs(a - b)} kJ", f"The reaction gives off {a + b} kJ", f"The reaction takes in {a + b} kJ"], f"$\\Delta H = {a} - {b} = {a - b}$ kJ.")
    return sg(R, f"In a reaction {a} kJ is needed to break the old bonds, and {b} kJ is given off when the new bonds form. What is $\\Delta H$?", a - b, [a + b, -a - b, a], f"$\\Delta H = {a} - {b} = {a - b}$ kJ.", KJ)
cd("ae_bdeck", 1, [
 ("What happens when a chemical bond is broken?", "Energy is taken in", ["Energy is given off", "Nothing", "Mass is lost"], "The atoms attract each other, so work is needed to separate them."),
 ("Why does the burning of methane give off heat?", "The bonds that form are stronger together than the bonds that are broken", ["The bonds in methane store heat and release it when they break", "No bonds are broken", "The products have weaker bonds"], "Breaking bonds always costs energy."),
 ("Why are results from average bond enthalpies only estimates?", "The same bond has a slightly different energy in different molecules", ["Bonds have no exact energy at all", "The law of Hess does not hold for bonds", "The coefficients are not known exactly"], "The tables give average values."),
 ("For which substances can bond enthalpies be used directly?", "For gases", ["For solids", "For solutions", "For metals only"], "In liquids and solids the forces between molecules matter too."),
 ("Which bond needs the most energy to break?", "N≡N", ["O=O", "F–F", "N–N"], "It is a triple bond: 945 kJ/mol. That is why nitrogen reacts so slowly."),
 ("Why does fluorine react so easily?", "The F–F bond is weak, and the bonds that fluorine forms are strong", ["The F–F bond is very strong", "Fluorine is a metal", "Fluorine gives away electrons easily"], "The bond energy of `F2` is only about 155 kJ/mol."),
 ("In the reaction `2O3 -> 3O2` heat is given off. What follows?", "The bonds in `O2` are stronger than those in `O3`", ["The bonds in `O3` are stronger", "No bonds are broken", "Ozone is more stable than oxygen"], "In ozone the bond order is 1.5, in oxygen 2."),
 ("Which formula gives $\\Delta H$ from bond enthalpies?", "Bonds broken minus bonds formed", ["Bonds formed minus bonds broken", "Bonds broken plus bonds formed", "Bonds formed divided by bonds broken"], "It is the other way round than with enthalpies of formation."),
 ("A reaction breaks one H–H and one Cl–Cl bond and forms two H–Cl bonds. It gives off heat. What is true?", "The two H–Cl bonds together are stronger than H–H and Cl–Cl together", ["One H–Cl bond is stronger than the other", "H–H is weaker than Cl–Cl", "The bonds of the products are weaker"], "436 + 243 = 679 kJ against 2 · 431 = 862 kJ."),
])
