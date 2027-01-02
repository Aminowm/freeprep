"""Chemistry, part 10: AP Chemistry, unit 9 (entropy, free energy, electrochemistry). English only."""
from .core import *
from .phys import n_, m_, ok, an, U
from .chem import *
from .chem_ap import *
from .chem_ap2 import f_, br, sci
from .chem_ap3 import rn, dh, HF, pm
import math, re
VO = U("V"); JKM = U("J/K"); CU = U("C"); AMP = U("A"); FQ = " Take $F = 96\\,485$ C/mol."; Fa = 96485
# ================= 9.1 entropy =================
S0 = {"N2": 192, "H2": 131, "NH3": 193, "O2": 205, "NO": 211, "NO2": 240, "SO2": 248, "SO3": 257, "CO": 198, "CO2": 214, "CH4": 186, "H2O": 70, "C2H4": 219, "C2H6": 229, "CaCO3": 93, "CaO": 40, "Cl2": 223, "HCl": 187, "C": 6, "Fe": 27, "Fe2O3": 87, "Al": 28, "Al2O3": 51, "C2H2": 201, "N2O": 220, "CH3OH": 127, "S": 32, "Mg": 33, "MgO": 27, "H2S": 206, "C3H8": 270, "C2H5OH": 161, "N2H4": 121, "CuO": 43, "Cu": 33, "Ca": 42, "Zn": 42, "ZnO": 44, "ZnS": 58, "MgCO3": 66, "Ca(OH)2": 83}
SRX = ["N2 + 3H2 -> 2NH3", "2NO + O2 -> 2NO2", "2SO2 + O2 -> 2SO3", "CH4 + 2O2 -> CO2 + 2H2O", "CaCO3 -> CaO + CO2", "C2H4 + H2 -> C2H6", "2CO + O2 -> 2CO2", "4NH3 + 5O2 -> 4NO + 6H2O", "Fe2O3 + 3CO -> 2Fe + 3CO2", "2H2 + O2 -> 2H2O", "N2 + O2 -> 2NO", "C + O2 -> CO2", "S + O2 -> SO2", "2Mg + O2 -> 2MgO", "4Al + 3O2 -> 2Al2O3", "2H2S + 3O2 -> 2SO2 + 2H2O", "C3H8 + 5O2 -> 3CO2 + 4H2O", "2C2H2 + 5O2 -> 4CO2 + 2H2O", "N2H4 + O2 -> N2 + 2H2O", "CuO + H2 -> Cu + H2O", "2Ca + O2 -> 2CaO", "CaO + H2O -> Ca(OH)2", "2ZnS + 3O2 -> 2ZnO + 2SO2", "MgCO3 -> MgO + CO2", "2N2O -> 2N2 + O2", "2CH3OH + 3O2 -> 2CO2 + 4H2O", "C2H5OH + 3O2 -> 2CO2 + 3H2O", "4NO2 -> 2N2O + 3O2", "CO2 + 4H2 -> CH4 + 2H2O", "2Al + Fe2O3 -> Al2O3 + 2Fe"]
@tpl("ah_scalc", 2)
def _(R):
    t = R.choice(SRX); r = Rx(t); v = dh(t, S0); al = [f for _, f in r.l + r.r]; L_, P_ = sum(k * S0[f] for k, f in r.l), sum(k * S0[f] for k, f in r.r); data = ", ".join(f"{f_(f)}{' (liquid)' if f == 'H2O' else ''} {S0[f]}" for f in al)
    return sg(R, f"Standard entropies in J/(mol·K): {data}. What is $\\Delta S^\\circ$ of the reaction {r.tex()}?", v, [sum(S0[f] for _, f in r.r) - sum(S0[f] for _, f in r.l), P_ + L_, P_], f"Products minus reactants, with the coefficients: ${P_} - {L_} = {v}$ J/K. The entropies of elements are not zero.", JKM)
SUP = ["NH4Cl(s) -> NH3(g) + HCl(g)", "2H2O2(l) -> 2H2O(l) + O2(g)", "CaCO3(s) -> CaO(s) + CO2(g)", "2KClO3(s) -> 2KCl(s) + 3O2(g)", "H2O(l) -> H2O(g)", "I2(s) -> I2(g)", "N2O4(g) -> 2NO2(g)", "2NH3(g) -> N2(g) + 3H2(g)", "NaCl(s) -> Na^+(aq) + Cl^-(aq)", "Zn(s) + 2H^+(aq) -> Zn^2+(aq) + H2(g)", "2SO3(g) -> 2SO2(g) + O2(g)", "C(s) + H2O(g) -> CO(g) + H2(g)", "PCl5(g) -> PCl3(g) + Cl2(g)", "H2O(s) -> H2O(l)"]
SDN = ["N2(g) + 3H2(g) -> 2NH3(g)", "2NO(g) + O2(g) -> 2NO2(g)", "NH3(g) + HCl(g) -> NH4Cl(s)", "2H2(g) + O2(g) -> 2H2O(l)", "CaO(s) + CO2(g) -> CaCO3(s)", "H2O(g) -> H2O(l)", "Ag^+(aq) + Cl^-(aq) -> AgCl(s)", "2Mg(s) + O2(g) -> 2MgO(s)", "C2H4(g) + H2(g) -> C2H6(g)", "2SO2(g) + O2(g) -> 2SO3(g)", "CO(g) + 2H2(g) -> CH3OH(g)", "H2O(l) -> H2O(s)", "Ba^2+(aq) + SO4^2-(aq) -> BaSO4(s)", "2Na(s) + Cl2(g) -> 2NaCl(s)"]
def whys(t, up):
    g = [sum(int(re.match(r"\d*", x.strip())[0] or 1) for x in re.split(r" \+ ", p) if "(g)" in x) for p in t.split("->")]
    if g[0] != g[1]: return f"The number of moles of gas {'grows' if up else 'falls'} from {g[0]} to {g[1]}."
    return "The particles become freer: a liquid or a solution is less ordered than a solid." if up else "The particles become less free: a solid is more ordered than a liquid or a solution."
@tpl("ah_ssign", 1)
def _(R):
    up = R.random() < .5; y, n = (SUP, SDN) if up else (SDN, SUP); w = R.randrange(2); t = R.choice(y)
    if w == 0: return mc(f"In which reaction does the entropy {'grow' if up else 'fall'}?", rs(t), [rs(x) for x in R.sample(n, 3)], whys(t, up))
    return mc(f"What is the sign of $\\Delta S$ of the process {rs(t)}?", f"{'Positive' if up else 'Negative'}, because the particles become {'freer' if up else 'less free'}", [f"{'Negative' if up else 'Positive'}, because the particles become {'less free' if up else 'freer'}", "Zero, because the mass does not change", f"{'Negative' if up else 'Positive'}, because the reaction needs time"], whys(t, up))
SR = [("`H2O(g)`", "`H2O(l)`", "`H2O(s)`", "A gas has the greatest entropy, a solid the smallest."), ("`I2(g)`", "`Br2(l)`", "`I2(s)`", "A gas has the greatest entropy, a solid the smallest."), ("`C3H8(g)`", "`C2H6(g)`", "`CH4(g)`", "All are gases. A larger molecule has more ways to move and vibrate."), ("`Xe(g)`", "`Ar(g)`", "`He(g)`", "All are gases with single atoms. A heavier atom has more closely spaced energy levels and a greater entropy."), ("2 mol of `N2` at 300 K in 50 L", "1 mol of `N2` at 300 K in 50 L", "1 mol of `N2` at 300 K in 10 L", "More moles and more volume give a greater entropy."), ("1 mol of `He` at 500 K in 20 L", "1 mol of `He` at 300 K in 20 L", "1 mol of `He` at 300 K in 5 L", "A higher temperature and a larger volume give a greater entropy."), ("`SO3(g)`", "`SO2(g)`", "`S(s)`", "A gas has a greater entropy than a solid, and a molecule with more atoms a greater one than a molecule with fewer."), ("`NO2(g)`", "`NO(g)`", "`NaCl(s)`", "A gas has a greater entropy than a solid, and a molecule with more atoms a greater one than a molecule with fewer."), ("`C4H10(g)`", "`C2H4(g)`", "`H2(g)`", "All are gases. A larger molecule has more ways to move and vibrate.")]
@tpl("ah_srank", 1)
def _(R):
    c = lambda s: re.sub(r"`([^`]+)`", lambda m: rs(m[1]), s); a, b, d, e = R.choice(SR); w = R.randrange(3); q = [a, b, d]; R.shuffle(q)
    if w == 0: return mc("Which order is from the **smallest** to the **greatest** entropy" + ("?" if "mol" in a else " of 1 mol at the same temperature?"), c(f"{d}; {b}; {a}"), [c(f"{a}; {b}; {d}"), c(f"{b}; {d}; {a}"), c(f"{d}; {a}; {b}")], e)
    hi = w == 1; g = a if hi else d; return mc(f"Three samples are given: {c('; '.join(q))}. Which has the {'greatest' if hi else 'smallest'} entropy{'' if 'mol' in a else ' per mole at the same temperature'}?", c(g), [c(x) for x in (a, b, d) if x != g] + ["All three are equal"], e)
@tpl("ah_sph", 2)
def _(R):
    n, h, T_ = R.choice([("water", 40.7, 373), ("ethanol", 38.6, 351), ("benzene", 30.8, 353), ("ammonia", 23.3, 240), ("methane", 8.2, 112), ("acetone", 29.1, 329), ("bromine", 30.0, 332), ("mercury", 59.1, 630), ("chloroform", 29.2, 334), ("diethyl ether", 26.5, 308)]); w = R.randrange(3); v = h * 1000 / T_
    if w == 0: return ax(R, f"The molar enthalpy of vaporization of {n} is {n_(F(str(h)))} kJ/mol, and its normal boiling point is {T_} K. What is the entropy change when 1 mol of it boils?", v, [h * T_ / 1000, v * 2, v / 2, h * 1000 / (T_ - 273) if T_ - 273 > 5 else v * 1.4], f"At the boiling point $\\Delta G = 0$, so $\\Delta S = \\frac{{\\Delta H}}{{T}} = \\frac{{{n_(F(str(h)) * 1000)}}}{{{T_}}} \\approx {sci(v)}$ J/(mol·K).", JK)
    if w == 1: return ax(R, f"When 1 mol of {n} boils, $\\Delta H$ = {n_(F(str(h)))} kJ/mol and $\\Delta S$ = {n_(sf(v))} J/(mol·K). What is its boiling point?", h * 1000 / float(sf(v)), [T_ - 273 if T_ > 300 else T_ + 273, T_ * 2, T_ / 2, T_ * 1.3], f"At the boiling point $\\Delta G = 0$, so $T = \\frac{{\\Delta H}}{{\\Delta S}} = \\frac{{{n_(F(str(h)) * 1000)}}}{{{n_(sf(v))}}} \\approx {sci(h * 1000 / float(sf(v)))}$ K.", KEL)
    d = R.choice([-1, 1]) * R.choice(range(20, 400, 10)); T2 = R.choice([250, 300, 400, 500, 200]); v = F(-d * 1000, T2); return sg(R, f"A reaction has $\\Delta H$ = {pm(d)} kJ at {T2} K. What is the entropy change of the surroundings?", sf(v), [d, sf(F(d * T2, 1000)), sf(v * 2)], f"$\\Delta S_{{\\text{{surr}}}} = -\\frac{{\\Delta H}}{{T}} = -\\frac{{{d * 1000}}}{{{T2}}} \\approx {n_(sf(v))}$ J/K. {'Heat given to the surroundings raises their entropy.' if d < 0 else 'Heat taken from the surroundings lowers their entropy.'}", JKM)
cd("ah_sdeck", 1, [
 ("What does entropy measure?", "In how many ways the particles and the energy can be arranged", ["The heat given off in a reaction", "The speed of a reaction", "The mass of the system"], "More possible arrangements mean a greater entropy."),
 ("A gas expands into an empty container. What happens to its entropy?", "It grows, because the particles have more places to be", ["It falls, because the pressure falls", "It does not change, because no heat is exchanged", "It becomes zero"], "The number of arrangements grows with the volume."),
 ("What does the second law of thermodynamics say about a process that goes by itself?", "The entropy of the universe grows", ["The entropy of the system always grows", "The energy of the universe grows", "Heat is always given off"], "The entropy of the system may fall if that of the surroundings grows more."),
 ("Water freezes by itself at −10 °C, although its entropy falls. Why?", "The heat given off raises the entropy of the surroundings by more", ["The second law does not hold for water", "The entropy of water grows on freezing", "The energy of the universe falls"], "The total entropy change is positive."),
 ("What is the entropy of a perfect crystal at 0 K?", "Zero", ["Infinitely great", "1 J/(mol·K)", "It depends on the mass"], "There is only one arrangement. This is the third law."),
 ("Why is the standard entropy of `O2` not zero, although its enthalpy of formation is?", "At 25 °C its particles move and can be arranged in many ways", ["`O2` is not an element", "`O2` is a compound", "The value was not measured"], "Entropy has a true zero: a perfect crystal at 0 K."),
 ("The temperature of a gas is raised at constant volume. What happens to its entropy?", "It grows, because the energies of the particles are spread more widely", ["It falls", "It does not change", "It becomes negative"], "The curve of speeds becomes broader."),
 ("Two gases mix at the same temperature and pressure. What is the sign of $\\Delta S$?", "Positive", ["Negative", "Zero", "It depends on the color of the gases"], "Each gas gets more room."),
 ("In which change does the entropy grow the most?", "Water turns into steam", ["Ice turns into water", "Water becomes warmer by 1 °C", "Steam turns into water"], "The particles of a gas are far apart and free."),
 ("The number of moles of gas is the same on both sides of a reaction of gases. What can be said about $\\Delta S$?", "It is small", ["It is exactly equal to $\\Delta H$", "It is always large and positive", "It is always large and negative"], "The sign cannot be told without data."),
])
# ================= 9.2 Gibbs free energy =================
GF = {"H2O": -237, "CO2": -394, "CO": -137, "CH4": -51, "NH3": -16, "NO": 87, "NO2": 51, "SO2": -300, "SO3": -371, "C2H4": 68, "C2H6": -32, "C2H2": 210, "C3H8": -24, "CaCO3": -1129, "CaO": -603, "Fe2O3": -742, "Al2O3": -1582, "H2S": -33, "N2O": 104, "CuO": -130, "MgO": -569, "ZnO": -321, "ZnS": -201, "MgCO3": -1012, "Ca(OH)2": -898, "CH3OH": -166, "C2H5OH": -174, "N2H4": 149, "HCl": -95}
for e in ("H2", "O2", "N2", "C", "S", "Fe", "Al", "Ca", "Cl2", "Mg", "Cu", "Zn"): GF[e] = 0
@tpl("ah_gcalc", 1)
def _(R):
    h, s, T_ = R.choice([-1, 1]) * R.choice(range(10, 300, 5)), R.choice([-1, 1]) * R.choice(range(20, 400, 10)), R.choice([200, 250, 298, 300, 350, 400, 500, 600, 800, 1000]); g = h - F(T_ * s, 1000); w = R.randrange(3)
    if abs(g) < 3: return None
    why = f"$\\Delta G = \\Delta H - T\\Delta S = {h} - {T_} \\cdot ({n_(F(s, 1000))}) \\approx {n_(sf(g))}$ kJ. The entropy is changed from J to kJ."
    if w < 2: return sg(R, f"A reaction has $\\Delta H$ = {pm(h)} kJ and $\\Delta S$ = {pm(s)} J/K. What is $\\Delta G$ at {T_} K?", sf(g), [sf(h + F(T_ * s, 1000)), h - T_ * s if abs(h - T_ * s) < 99999 else 2 * h, h], why)
    y = g < 0; return mc(f"A reaction has $\\Delta H$ = {pm(h)} kJ and $\\Delta S$ = {pm(s)} J/K. Is it thermodynamically favored at {T_} K?", f"{'Yes' if y else 'No'}, because $\\Delta G$ is {'negative' if y else 'positive'}", [f"{'No' if y else 'Yes'}, because $\\Delta G$ is {'negative' if y else 'positive'}", f"{'No' if y else 'Yes'}, because $\\Delta G$ is {'positive' if y else 'negative'}", "It cannot be known without the activation energy"], why)
@tpl("ah_gt", 2)
def _(R):
    sn = R.choice([-1, 1]); h, s = sn * R.choice(range(10, 300, 5)), sn * R.choice(range(40, 400, 10)); T_ = F(h * 1000, s); w = R.randrange(3)
    if not 150 < T_ < 3000: return None
    st = f"A reaction has $\\Delta H$ = {pm(h)} kJ and $\\Delta S$ = {pm(s)} J/K, which hardly change with the temperature. "; why = f"$\\Delta G = 0$ at $T = \\frac{{\\Delta H}}{{\\Delta S}} = \\frac{{{h * 1000}}}{{{s}}} \\approx {n_(sf(T_))}$ K."
    if w < 2: return ax(R, st + f"{'Above' if sn > 0 else 'Below'} what temperature is it thermodynamically favored?", T_, [T_ - 273 if T_ > 330 else T_ + 273, T_ / 2, T_ * 2, T_ * F(13, 10)], why + (" Here both are positive, so a high temperature makes $\\Delta G$ negative." if sn > 0 else " Here both are negative, so a low temperature makes $\\Delta G$ negative."), KEL)
    a, b = f"Only above about {n_(sf(T_))} K", f"Only below about {n_(sf(T_))} K"; return mc(st + "At what temperatures is it thermodynamically favored?", a if sn > 0 else b, [b if sn > 0 else a, "At all temperatures", "At no temperature"], why + " " + ("Both are positive: the term $-T\\Delta S$ wins when it is hot." if sn > 0 else "Both are negative: $\\Delta H$ wins when it is cold."))
GS = {(-1, 1): "At all temperatures", (1, -1): "At no temperature", (1, 1): "Only at high temperatures", (-1, -1): "Only at low temperatures"}
@tpl("ah_gsign", 1)
def _(R):
    k = R.choice(list(GS)); w = R.randrange(3); q = lambda z: f"$\\Delta H {'>' if z[0] > 0 else '<'} 0$ and $\\Delta S {'>' if z[1] > 0 else '<'} 0$"; why = "$\\Delta G = \\Delta H - T\\Delta S$ must be negative. A negative $\\Delta H$ always helps. A positive $\\Delta S$ helps the more, the hotter it is."
    if w == 0: return mc(f"A reaction has {q(k)}. When is it thermodynamically favored?", GS[k], [GS[z] for z in GS if z != k], why)
    if w == 1: return mc(f"A reaction is thermodynamically favored {GS[k][0].lower() + GS[k][1:]}. What are the signs of $\\Delta H$ and $\\Delta S$?", q(k), [q(z) for z in GS if z != k], why)
    t, k = R.choice([("CaCO3(s) -> CaO(s) + CO2(g)", (1, 1)), ("2H2O2(l) -> 2H2O(l) + O2(g)", (-1, 1)), ("N2(g) + 3H2(g) -> 2NH3(g)", (-1, -1)), ("2NO(g) + O2(g) -> 2NO2(g)", (-1, -1)), ("3O2(g) -> 2O3(g)", (1, -1)), ("H2O(s) -> H2O(l)", (1, 1)), ("2KClO3(s) -> 2KCl(s) + 3O2(g)", (-1, 1)), ("2SO2(g) + O2(g) -> 2SO3(g)", (-1, -1)), ("N2O4(g) -> 2NO2(g)", (1, 1)), ("H2O(g) -> H2O(l)", (-1, -1)), ("2SO3(g) -> 2SO2(g) + O2(g)", (1, 1)), ("2N2O(g) -> 2N2(g) + O2(g)", (-1, 1))]); return mc(f"The process {rs(t)} {'gives off' if k[0] < 0 else 'takes in'} heat. When is it thermodynamically favored?", GS[k], [GS[z] for z in GS if z != k], f"Here {q(k)} (look at the states and the moles of gas). " + why)
@tpl("ah_gk", 3)
def _(R):
    T_ = R.choice([298, 298, 298, 350, 400, 500]); w = R.randrange(3)
    if w == 0: K = R.choice([2, 5, 10, 50, 100, 1000, .5, .1, .01, .001, 1e5, 1e-5, 250, .02, 1e8, 1e-8]); g = -8.314 * T_ * math.log(K) / 1000; return sg(R, f"The equilibrium constant of a reaction at {T_} K is ${sci(K)}$. What is $\\Delta G^\\circ$?" + R8, sf(g), [sf(g / 2.303), sf(g * 2), sf(g / 2)], f"$\\Delta G^\\circ = -RT\\ln K = -8.314 \\cdot {T_} \\cdot ({sci(math.log(K))}) \\approx {n_(sf(g * 1000))}$ J/mol, which is about {n_(sf(g))} kJ/mol.", KJM)
    g = R.choice([-1, 1]) * R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40]); x = -g * 1000 / 8.314 / T_; K = math.exp(x)
    if w == 1: return ax(R, f"A reaction has $\\Delta G^\\circ$ = {pm(g)} kJ/mol at {T_} K. What is its equilibrium constant?" + R8, K, [1 / K, K * 10, K / 10, K * 2], f"$\\ln K = -\\frac{{\\Delta G^\\circ}}{{RT}} = -\\frac{{{g * 1000}}}{{8.314 \\cdot {T_}}} \\approx {n_(sf(x))}$, so $K \\approx {sci(K)}$.") if 1e-9 < K < 1e9 else None
    o = [("$K > 1$, and products are favored", -1), ("$K < 1$, and reactants are favored", 1), ("$K = 1$", 0)]; z = R.choice([-1, 1, 0]); gg = g if (g > 0) == (z > 0) else -g; return mc(f"A reaction has $\\Delta G^\\circ$ = {pm(gg) if z else 0} kJ/mol. What is true of its equilibrium constant?", [x for x, y in o if y == z][0], [x for x, y in o if y != z] + ["$K$ is negative"], "$\\Delta G^\\circ = -RT\\ln K$: a negative $\\Delta G^\\circ$ means $\\ln K > 0$.")
@tpl("ah_gform", 2)
def _(R):
    t = R.choice([x for x in SRX if all(f in GF for _, f in Rx(x).l + Rx(x).r)]); r = Rx(t); v = dh(t, GF); non = [f for _, f in r.l + r.r if GF[f]]; data = ", ".join(f"{f_(f)}{' (liquid)' if f == 'H2O' else ''} {pm(GF[f])}" for f in non); L_, P_ = sum(k * GF[f] for k, f in r.l), sum(k * GF[f] for k, f in r.r)
    if R.random() < .75: return sg(R, f"Standard free energies of formation in kJ/mol: {data}. What is $\\Delta G^\\circ$ of the reaction {r.tex()}?", v, [sum(GF[f] for _, f in r.r) - sum(GF[f] for _, f in r.l), P_ + L_, P_], f"Products minus reactants, with the coefficients: ${P_} - ({L_}) = {v}$ kJ. The value for an element in its usual form is zero.")
    h, s = dh(t, HF), dh(t, S0); T_ = 298; g = h - T_ * s / 1000; return sg(R, f"For the reaction {r.tex()} $\\Delta H^\\circ$ = {pm(h)} kJ and $\\Delta S^\\circ$ = {pm(s)} J/K. What is $\\Delta G^\\circ$ at 298 K?".replace("$ $\\Delta H", "$, $\\Delta H"), sf(g, 4), [sf(h + T_ * s / 1000, 4), h, sf(h - s, 4)], f"$\\Delta G^\\circ = {h} - 298 \\cdot ({n_(F(s, 1000))}) \\approx {n_(sf(g, 4))}$ kJ.") if abs(g - h) > 8 else None
@tpl("ah_gcoup", 2)
def _(R):
    a, b = R.choice(range(5, 60)), R.choice(range(5, 90)); w = R.randrange(3)
    if abs(a - b) < 4: return None
    g = a - b; st = f"Reaction 1 has $\\Delta G^\\circ$ = +{a} kJ/mol, and reaction 2 has $\\Delta G^\\circ$ = −{b} kJ/mol. They are coupled through a common substance. "
    if w == 0: return sg(R, st + "What is $\\Delta G^\\circ$ of the whole process?", g, [-a - b, a + b, a], f"The values are added, as in Hess's law: ${a} + (-{b}) = {g}$ kJ/mol.", KJM)
    if w == 1: return mc(st + "Is the whole process thermodynamically favored?", f"{'Yes' if g < 0 else 'No'}, because the sum is ${g if g < 0 else '+' + str(g)}$ kJ/mol", [f"{'No' if g < 0 else 'Yes'}, because the sum is ${g if g < 0 else '+' + str(g)}$ kJ/mol", "No, because one of the reactions is not favored" if g < 0 else "Yes, because one of the reactions is favored", "It cannot be known without a catalyst"], f"${a} + (-{b}) = {g}$ kJ/mol.")
    e = R.choice(range(12, 120)); n = math.ceil(e / 30.5)
    if e % 30.5 < 2: return None
    return iw(R, f"The breaking down of 1 mol of ATP has $\\Delta G^\\circ$ = −30.5 kJ/mol. How many moles of ATP at least must be used to drive a reaction with $\\Delta G^\\circ$ = +{e} kJ?", n, [n + 1, n - 1, n + 2, n * 2], f"The sum must be negative: $\\frac{{{e}}}{{30.5}} \\approx {n_(sf(e / 30.5))}$, so at least {n} mol is needed.", " mol")
@tpl("ah_gq", 3)
def _(R):
    g0 = R.choice([-1, 1]) * R.choice([2, 4, 5, 8, 10, 12, 15, 20]); Q = R.choice([.01, .1, 10, 100, 1000, .001, 5, .2]); T_ = R.choice([298, 298, 350, 400]); v = g0 + 8.314 * T_ * math.log(Q) / 1000
    if abs(v) < .5: return None
    return sg(R, f"A reaction has $\\Delta G^\\circ$ = {pm(g0)} kJ/mol at {T_} K. What is $\\Delta G$ when $Q = {sci(Q)}$?" + R8, sf(v), [sf(g0 - 8.314 * T_ * math.log(Q) / 1000), g0, sf(8.314 * T_ * math.log(Q) / 1000)], f"$\\Delta G = \\Delta G^\\circ + RT\\ln Q = {g0} + 0.008314 \\cdot {T_} \\cdot ({sci(math.log(Q))}) \\approx {n_(sf(v))}$ kJ/mol.", KJM)
cd("ah_gdeck", 1, [
 ("What is $\\Delta G$ of a system at equilibrium?", "0", ["A large negative number", "A large positive number", "It is equal to $\\Delta H$"], "Neither direction is favored."),
 ("Diamond turning into graphite has a negative $\\Delta G^\\circ$, but diamonds do not change. Why?", "The activation energy is very high, so the reaction is too slow", ["$\\Delta G^\\circ$ was measured wrongly", "Diamond has no energy", "The reaction takes in heat"], "The process is favored by thermodynamics but is under kinetic control."),
 ("What does a catalyst do to $\\Delta G^\\circ$?", "Nothing", ["It makes it more negative", "It makes it positive", "It makes it zero"], "A catalyst changes only the rate."),
 ("Does a negative $\\Delta G^\\circ$ mean that a reaction is fast?", "No, it says nothing about the rate", ["Yes, always", "Yes, if heat is given off", "Yes, but only for gases"], "The rate depends on the activation energy."),
 ("How can a reaction with $\\Delta G^\\circ > 0$ be made to go?", "By supplying electrical energy or coupling it to a favored reaction", ["By adding a catalyst", "By waiting longer", "By using a larger container only"], "Examples are electrolysis and the use of ATP in cells."),
 ("At which point of a phase change is $\\Delta G = 0$?", "At the melting or boiling temperature", ["At 0 K", "At any temperature", "Never"], "Both phases are then in equilibrium."),
 ("The dissolving of `NH4NO3` takes in heat, yet it goes by itself. What drives it?", "The growth of entropy", ["The fall of entropy", "The heat given off", "A catalyst"], "$-T\\Delta S$ is more negative than $\\Delta H$ is positive."),
 ("$\\Delta G^\\circ$ of a reaction is positive. What does this mean for a mixture with $Q = 1$?", "The reverse reaction is favored", ["The forward reaction is favored", "The mixture is at equilibrium", "No reaction is possible at any concentration"], "With a small $Q$ the forward reaction can still go."),
 ("Which equation connects $\\Delta G^\\circ$ with the equilibrium constant?", "$\\Delta G^\\circ = -RT\\ln K$", ["$\\Delta G^\\circ = RTK$", "$\\Delta G^\\circ = \\frac{RT}{K}$", "$\\Delta G^\\circ = K - RT$"], "$R = 8.314$ J/(mol·K), so the result is in joules."),
 ("$\\Delta H$ and $\\Delta S$ of a reaction are both negative. Why is it not favored at a high temperature?", "The term $-T\\Delta S$ is positive and grows with the temperature", ["$\\Delta H$ becomes positive", "The activation energy grows", "The reaction becomes slower"], "Above $T = \\frac{\\Delta H}{\\Delta S}$ the sum is positive."),
])
# ================= 9.3 galvanic cells =================
E0 = {"Ag": (1, .80, "silver", 107.9), "Cu": (2, .34, "copper", 63.5), "Pb": (2, -.13, "lead", 207.2), "Sn": (2, -.14, "tin", 118.7), "Ni": (2, -.26, "nickel", 58.7), "Co": (2, -.28, "cobalt", 58.9), "Cd": (2, -.40, "cadmium", 112.4), "Fe": (2, -.44, "iron", 55.8), "Cr": (3, -.74, "chromium", 52.0), "Zn": (2, -.76, "zinc", 65.4), "Mn": (2, -1.18, "manganese", 54.9), "Al": (3, -1.66, "aluminum", 27.0), "Mg": (2, -2.37, "magnesium", 24.3)}
ion = lambda m: f"{m}^{E0[m][0] if E0[m][0] > 1 else ''}+"; hr = lambda m: rs(f"{ion(m)}(aq) + {E0[m][0] if E0[m][0] > 1 else ''}e^- -> {m}(s)"); ev = lambda x: f"{'+' if x > 0 else '−'}{abs(x):.2f} V"; volt = lambda x: f"{x:.2f} V"
art = lambda w: ("an " if w[0] in "aeiou" else "a ") + w; MELT = ("Al", "Mg", "Mn"); med = lambda m: "a melt" if m in MELT else "a solution"
def pair(R, d=.25):
    while True:
        a, c = R.sample(list(E0), 2)
        if E0[a][1] > E0[c][1]: a, c = c, a
        if E0[c][1] - E0[a][1] >= d: return a, c
def cellrx(a, c):
    n1, n2 = E0[a][0], E0[c][0]; n = math.lcm(n1, n2); k = lambda x: str(x) if x > 1 else ""; return f"{k(n // n1)}{a}(s) + {k(n // n2)}{ion(c)}(aq) -> {k(n // n1)}{ion(a)}(aq) + {k(n // n2)}{c}(s)", n
def given(R, *ms): q = list(ms); R.shuffle(q); return "; ".join(f"{hr(m)}, $E^\\circ$ = {ev(E0[m][1])}" for m in q) + ". "
@tpl("ah_ecell", 1)
def _(R):
    a, c = pair(R, .1); x, y = E0[a][1], E0[c][1]; t, n = cellrx(a, c); v = y - x; w = R.randrange(3); st = given(R, a, c); why = f"{f_(c)} has the higher potential and is the cathode: $E^\\circ = {y:.2f} - ({x:.2f}) = {v:.2f}$ V. The potentials are not multiplied by the coefficients."
    if w < 2: o = [abs(y + x), v + .4, abs(y * E0[a][0] - x * E0[c][0]), v * 2, v / 2]; out = []
    if w < 2:
        for z in o:
            if z > .02 and all(abs(z - q) > .03 for q in out + [v]): out.append(z)
        return mc(st + (f"What is the standard voltage of a galvanic cell made of these two half-cells?" if w else f"What is $E^\\circ$ of the cell with the reaction {rs(t)}?"), volt(v), [volt(z) for z in out[:3]], why) if len(out) >= 3 else None
    b = R.choice([m for m in E0 if m not in (a, c)]); return mc(st + "What is the reaction in the galvanic cell made of these two half-cells?", rs(t), [rs(" -> ".join(reversed(t.split(" -> ")))), rs(f"{a}(s) -> {ion(a)}(aq) + {E0[a][0] if E0[a][0] > 1 else ''}e^-"), rs(f"{c}(s) -> {ion(c)}(aq) + {E0[c][0] if E0[c][0] > 1 else ''}e^-")], f"{f_(ion(c))} has the higher potential and is reduced. {f_(a)} is oxidized. The electrons cancel.")
@tpl("ah_espon", 1)
def _(R):
    a, c = pair(R, .1); w = R.randrange(3); st = given(R, a, c); nm = lambda m: E0[m][2]
    if w == 0: return mc(st + f"A piece of {nm(a)} is put into a solution with {f_(ion(c))}, and a piece of {nm(c)} into a solution with {f_(ion(a))}. Where does a reaction take place?", f"Only in the solution with {f_(ion(c))}", [f"Only in the solution with {f_(ion(a))}", "In both", "In neither"], f"{f_(a)} is the stronger reducing agent and gives electrons to {f_(ion(c))}. The reverse reaction has a negative $E^\\circ$.")
    q = R.sample(list(E0), 4)
    if len({E0[m][1] for m in q}) < 4: return None
    red = w == 1; g = min(q, key=lambda m: E0[m][1]) if red else max(q, key=lambda m: E0[m][1]); sh = (lambda m: f_(m)) if red else (lambda m: f_(ion(m))); return mc(given(R, *q) + f"Which is the strongest {'reducing' if red else 'oxidizing'} agent?", sh(g), [sh(m) for m in q if m != g], ("The metal with the lowest potential gives away electrons most easily." if red else "The ion with the highest potential takes electrons most easily."))
@tpl("ah_eparts", 1)
def _(R):
    a, c = pair(R, .2); na, nc = E0[a][2], E0[c][2]; w = R.randrange(6); st = f"A galvanic cell has {art(na)} electrode in a solution with {f_(ion(a))} and {art(nc)} electrode in a solution with {f_(ion(c))}. $E^\\circ$ for {f_(a)} is {ev(E0[a][1])}, for {f_(c)} {ev(E0[c][1])}. "; why = f"{na.capitalize()} has the lower potential, so it is oxidized and is the anode. {nc.capitalize()} ions are reduced at the cathode."
    if w == 0: return mc(st + "Which electrode is the anode?", f"{na.capitalize()}, because it is oxidized", [f"{nc.capitalize()}, because it is reduced", f"{nc.capitalize()}, because it is oxidized", f"{na.capitalize()}, because it is reduced"], why)
    if w == 1: return mc(st + "How do the masses of the electrodes change while the cell works?", f"{na.capitalize()} becomes lighter, {nc} becomes heavier", [f"{na.capitalize()} becomes heavier, {nc} becomes lighter", "Both become lighter", "They do not change"], why)
    if w == 2: return mc(st + "Which way do the electrons flow in the wire?", f"From {na} to {nc}", [f"From {nc} to {na}", "In both directions at once", "They flow through the salt bridge"], why + " Electrons flow from the anode to the cathode.")
    if w == 3: return mc(st + "Where do the negative ions of the salt bridge move?", f"To the half-cell with {na}", [f"To the half-cell with {nc}", "They do not move", "Into the wire"], why + f" At the anode positive ions {f_(ion(a))} appear, and negative ions balance them.")
    if w == 4: return mc(st + f"How does the concentration of {f_(ion(c))} change while the cell works?", "It falls", ["It grows", "It does not change", "First it falls, then it grows"], why)
    return mc(st + "What is the voltage of the cell after a very long time of work?", "0, because the system reaches equilibrium", ["The same as at the start", "Greater than at the start", "It changes its sign again and again"], "While the cell works, $Q$ grows until it is equal to $K$. Then $\\Delta G = 0$ and $E = 0$.")
@tpl("ah_eg", 2)
def _(R):
    a, c = pair(R, .15); t, n = cellrx(a, c); v = round(E0[c][1] - E0[a][1], 2); g = -n * Fa * v / 1000; w = R.randrange(3)
    if w == 0: return sg(R, f"The cell with the reaction {rs(t)} has $E^\\circ$ = {v:.2f} V. What is $\\Delta G^\\circ$ of the reaction?" + FQ, sf(g), [sf(-Fa * v / 1000) if n > 1 else sf(g * 2), sf(-n * Fa / v / 1000), sf(g / 2)], f"{n} mol of electrons move{'s' if n == 1 else ''}. $\\Delta G^\\circ = -nFE^\\circ = -{n} \\cdot 96\\,485 \\cdot {v:.2f} \\approx {n_(sf(g * 1000))}$ J, which is about {n_(sf(g))} kJ.")
    if w == 1: g3 = float(sf(g)); u = -g3 * 1000 / n / Fa; return mc(f"The reaction {rs(t)} has $\\Delta G^\\circ$ = {pm(sf(g))} kJ. What is $E^\\circ$ of the cell?" + FQ, volt(u), [volt(z) for z in ([u * n, u / n, u * 2] if n > 2 else [u * 2, u / 2, u * 3])], f"$E^\\circ = -\\frac{{\\Delta G^\\circ}}{{nF}} = \\frac{{{n_(abs(sf(g * 1000)))}}}{{{n} \\cdot 96\\,485}} \\approx {u:.2f}$ V.")
    k = R.choice([-1, 1]); e = R.choice([.05, .1, .2, .35, .5, .8, 1.1, 1.5]) * k; return mc(f"A cell reaction has $E^\\circ$ = {ev(e)}. What is true of this reaction?", f"$\\Delta G^\\circ {'<' if k > 0 else '>'} 0$ and $K {'>' if k > 0 else '<'} 1$", [f"$\\Delta G^\\circ {'>' if k > 0 else '<'} 0$ and $K {'<' if k > 0 else '>'} 1$", f"$\\Delta G^\\circ {'<' if k > 0 else '>'} 0$ and $K {'<' if k > 0 else '>'} 1$", "$\\Delta G^\\circ = 0$ and $K = 1$"], "$\\Delta G^\\circ = -nFE^\\circ = -RT\\ln K$.")
@tpl("ah_econ", 2)
def _(R):
    a, c = pair(R, .2); t, n = cellrx(a, c); w = R.randrange(2); hi = R.random() < .5; an_ = R.random() < .5; i = ion(a) if an_ else ion(c); gr = hi != an_; x = R.choice([2, 3]) if hi else R.choice([.1, .01, .001, .5]); st = f"A cell with the reaction {rs(t)} has the voltage $E^\\circ$ when all the ions have the concentration 1 M. "
    if w == 0: return mc(st + f"How does the voltage change if the concentration of {f_(i)} is {cn(x)} M and the other stays 1 M?", f"It becomes {'greater' if gr else 'smaller'}, because $Q {'<' if gr else '>'} 1$", [f"It becomes {'smaller' if gr else 'greater'}, because $Q {'>' if gr else '<'} 1$", f"It becomes {'smaller' if gr else 'greater'}, because $Q {'<' if gr else '>'} 1$", "It does not change, because the metals are the same"], f"{f_(i)} is {'a product' if an_ else 'a reactant'}. {'More' if hi else 'Less'} of it makes $Q$ {'smaller' if gr else 'greater'} than 1, so the cell is {'farther from' if gr else 'closer to'} equilibrium.")
    good = R.choice([f"A higher concentration of {f_(ion(c))}", f"A lower concentration of {f_(ion(a))}"]); bad = [f"A lower concentration of {f_(ion(c))}", f"A higher concentration of {f_(ion(a))}", "Larger electrodes", "A longer wire"]; return mc(st + "Which change makes the voltage greater?", good, R.sample(bad, 3), f"The voltage grows when $Q$ becomes smaller: more of the reactant {f_(ion(c))} or less of the product {f_(ion(a))}. The size of the electrodes does not matter.")
cn = lambda c: n_(F(str(c)))
cd("ah_edeck", 1, [
 ("What happens at the anode of any cell?", "Oxidation", ["Reduction", "Neutralization", "Nothing"], "Reduction takes place at the cathode."),
 ("What is the salt bridge for?", "It lets ions move and keeps the solutions neutral", ["It lets electrons move between the solutions", "It supplies the metal for the electrodes", "It heats the cell"], "Without it the current stops at once."),
 ("Which energy change takes place in a galvanic cell?", "Chemical energy turns into electrical energy", ["Electrical energy turns into chemical energy", "Heat turns into light", "No energy changes"], "Its reaction is thermodynamically favored."),
 ("A half-reaction is multiplied by 2. What happens to its $E^\\circ$?", "It does not change", ["It doubles", "It is halved", "It is squared"], "The voltage does not depend on the amount of substance."),
 ("The salt bridge is taken out of a working cell. What happens?", "The voltage falls to zero", ["The voltage doubles", "Nothing", "The electrodes change places"], "Charges build up in the solutions and stop the flow of electrons."),
 ("Two half-cells have the same metal and the same ions, but different concentrations. Is there a voltage?", "Yes, until the concentrations are equal", ["No, because $E^\\circ = 0$", "Yes, and it never changes", "No, because the metals are the same"], "This is a concentration cell."),
 ("Why is zinc put on iron to protect it from rust?", "Zinc is oxidized more easily and becomes the anode", ["Zinc is oxidized less easily", "Zinc does not conduct current", "Zinc is heavier than iron"], "Iron is then the cathode and is not oxidized."),
 ("What is an inert electrode, for example platinum, used for?", "For half-reactions without a solid metal, such as `Fe^3+ + e^- -> Fe^2+`", ["To take part in the reaction", "To make the voltage greater", "To replace the salt bridge"], "It only carries the electrons."),
 ("A battery is \"dead\". What is true of its reaction?", "$Q = K$, and $\\Delta G = 0$", ["$Q = 0$", "$K = 0$", "$\\Delta G^\\circ = 0$"], "The system has reached equilibrium."),
 ("The potential of which half-cell is taken as exactly zero?", "`2H^+(aq) + 2e^- -> H2(g)`", ["`Cu^2+(aq) + 2e^- -> Cu(s)`", "`Zn^2+(aq) + 2e^- -> Zn(s)`", "`Li^+(aq) + e^- -> Li(s)`"], "All the other potentials are measured against it."),
])
# ================= 9.4 electrolysis =================
@tpl("ah_fmass", 2)
def _(R):
    m = R.choice(list(E0)); z, _, nm, M_ = E0[m]; I, mi = R.choice([.5, 1, 1.5, 2, 2.5, 3, 4, 5, 10]), R.choice([10, 15, 20, 30, 40, 45, 60, 90, 120]); q = I * mi * 60; n = q / Fa; v = n / z * M_; w = R.randrange(4)
    ms = n_(F(str(M_)))
    if w == 0: return ax(R, f"A current of {cn(I)} A passes through {med(m)} with {f_(ion(m))} for {mi} min. What mass of {nm} forms? $M$({m}) = {ms} g/mol.".replace(f"$M$({m})", f"$M(\\mathrm{{{m}}})$") + FQ, v, [v * z if z > 1 else v * 2, v / 60, v * z * z if z > 1 else v / 2, v / 2], f"$q = It = {cn(I)} \\cdot {mi * 60} = {n_(F(str(q)))}$ C, $n(e^-) = \\frac{{{n_(F(str(q)))}}}{{96\\,485}} \\approx {sci(n)}$ mol. {z} mol of electrons give{'s' if z == 1 else ''} 1 mol of metal: $\\frac{{{sci(n)}}}{{{z}}} \\cdot {ms} \\approx {sci(v)}$ g.", GR)
    g = float(sf(v, 2)); t = g / M_ * z * Fa / I
    if w == 1: return ax(R, f"How long must a current of {cn(I)} A pass through {med(m)} with {f_(ion(m))} to give {n_(sf(g, 2))} g of {nm}? $M(\\mathrm{{{m}}})$ = {ms} g/mol." + FQ, t / 60, [t / 60 / z if z > 1 else t / 30, t / 3600, t / 60 * 2 if z != 2 else t / 20, t / 120], f"$n(e^-) = {z} \\cdot \\frac{{{n_(sf(g, 2))}}}{{{ms}}} \\approx {sci(g / M_ * z)}$ mol, $q \\approx {sci(g / M_ * z * Fa)}$ C, $t = \\frac{{q}}{{I}} \\approx {sci(t)}$ s, which is about {sci(t / 60)} min.", U("min"))
    if w == 2: i = g / M_ * z * Fa / (mi * 60); return ax(R, f"{n_(sf(g, 2))} g of {nm} formed from {f_(ion(m))} in {mi} min of electrolysis. What was the current? $M(\\mathrm{{{m}}})$ = {ms} g/mol." + FQ, i, [i / z if z > 1 else i * 2, i * 60, i * 2 if z != 2 else i * 3, i / 4], f"$n(e^-) = {z} \\cdot \\frac{{{n_(sf(g, 2))}}}{{{ms}}} \\approx {sci(g / M_ * z)}$ mol, $q \\approx {sci(g / M_ * z * Fa)}$ C, $I = \\frac{{q}}{{t}} = \\frac{{{sci(g / M_ * z * Fa)}}}{{{mi * 60}}} \\approx {sci(i)}$ A.", AMP)
    k = R.choice([x for x in (1, 2, 3, 4) if x != 0]); g2 = n / k * M_; return iw(R, f"A current of {cn(I)} A passes for {mi} min through a melt with ions of {nm}, $\\mathrm{{{m}^{{x+}}}}$. {n_(sf(g2))} g of the metal forms. What is $x$? $M(\\mathrm{{{m}}})$ = {ms} g/mol." + FQ, k, [x for x in (1, 2, 3, 4, 5) if x != k], f"$n(e^-) = \\frac{{{cn(I)} \\cdot {mi * 60}}}{{96\\,485}} \\approx {sci(n)}$ mol, $n(\\mathrm{{{m}}}) = \\frac{{{n_(sf(g2))}}}{{{ms}}} \\approx {sci(g2 / M_)}$ mol. Their ratio is {k}.") if m in ("Mn", "Cr", "Sn", "Pb", "Fe", "Co", "Cu") else None
@tpl("ah_fsame", 2)
def _(R):
    a, b = R.sample(list(E0), 2); za, zb = E0[a][0], E0[b][0]; n = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(3, 5), F(6, 5), F(1, 2)]); v = n * za / zb; w = R.randrange(2)
    if za == zb: return None
    if w == 0: return an(R, f"Two cells with {f_(ion(a))} and {f_(ion(b))} are connected one after the other, so the same charge passes through both. {n_(n)} mol of {E0[a][2]} forms in the first. How many moles of {E0[b][2]} form in the second?", sf(v), [n, n * zb / za, n * za, n * zb], f"$n(e^-) = {za} \\cdot {n_(n)} = {n_(n * za)}$ mol, and $\\frac{{{n_(n * za)}}}{{{zb}}} \\approx {n_(sf(v))}$ mol.", U("mol"))
    q = R.sample(list(E0), 4); m = {x: E0[x][3] / E0[x][0] for x in q}; z = sorted(m.values())
    if z[-1] / z[-2] < 1.1: return None
    g = max(m, key=m.get); return mc(f"The same charge passes through four melts with the ions {', '.join(f_(ion(x)) for x in q)}. Molar masses in g/mol: {', '.join(f_(x) + ' ' + n_(F(str(E0[x][3]))) for x in q)}. Which metal forms with the greatest mass?", f_(g), [f_(x) for x in q if x != g], f"For 1 mol of electrons the mass is $\\frac{{M}}{{z}}$: {', '.join(f'{f_(x)} {n_(sf(m[x]))} g' for x in q)}.")
@tpl("ah_fgas", 2)
def _(R):
    nm, g, k, t = R.choice([("water", "H2", 2, "2H2O(l) + 2e^- -> H2(g) + 2OH^-(aq)"), ("water", "O2", 4, "2H2O(l) -> O2(g) + 4H^+(aq) + 4e^-"), ("a concentrated solution of sodium chloride", "Cl2", 2, "2Cl^-(aq) -> Cl2(g) + 2e^-")]); I, mi = R.choice([1, 2, 2.5, 3, 4, 5, 8, 10]), R.choice([15, 20, 30, 45, 60, 90, 120]); n = I * mi * 60 / Fa; v = n / k * 22.4; w = R.randrange(3)
    if w < 2: return ax(R, f"A current of {cn(I)} A passes through {nm} for {mi} min. What volume of {f_(g)} forms at 0 °C and 1 atm? The half-reaction is {rs(t)}. One mole of a gas takes up 22.4 L." + FQ, v, [v * k, v / 2 if k == 2 else v * 2, v * 3, v / 60], f"$n(e^-) = \\frac{{{cn(I)} \\cdot {mi * 60}}}{{96\\,485}} \\approx {sci(n)}$ mol. {k} mol of electrons give 1 mol of gas: $\\frac{{{sci(n)}}}{{{k}}} \\cdot 22.4 \\approx {sci(v)}$ L.", LIT)
    x = R.choice([F(1, 10), F(1, 5), F(1, 2), F(3, 10), 1, 2, F(1, 4), F(3, 4)]); return an(R, f"How many moles of electrons are needed to make {n_(x)} mol of {f_(g)} from {nm}? The half-reaction is {rs(t)}.", F(x) * k, [x, F(x) / k, F(x) * k * 2, F(x) * (k + 1)], f"{k} mol of electrons for 1 mol of {f_(g)}: {n_(F(x) * k)} mol.", U("mol"))
@tpl("ah_fmin", 1)
def _(R):
    a, c = pair(R, .2); t, n = cellrx(a, c); rt = " -> ".join(reversed(t.split(" -> "))); v = E0[c][1] - E0[a][1]; w = R.randrange(3)
    if w == 0: return mc(given(R, a, c) + f"What voltage at least is needed to make the reaction {rs(rt)} go under standard conditions?", f"More than {v:.2f} V", [f"More than {z:.2f} V" for z in [abs(E0[a][1] + E0[c][1]) if abs(abs(E0[a][1] + E0[c][1]) - v) > .05 and abs(E0[a][1] + E0[c][1]) > .03 else v + .5, v * 2, v / 2]], f"$E^\\circ$ of this reaction is $-{v:.2f}$ V, so it must be driven by a source with a greater voltage.") 
    if w == 1: return mc(f"The reaction {rs(rt)} has $E^\\circ$ = −{v:.2f} V. What kind of cell is needed for it?", "An electrolytic cell, because the reaction is not favored", ["A galvanic cell, because the reaction is favored", "A galvanic cell, because the reaction is not favored", "No cell: the reaction goes by itself in a beaker"], "$E^\\circ < 0$ means $\\Delta G^\\circ > 0$, so energy from outside is needed.")
    if E0[c][1] < -.8: return None
    return mc(f"An object must be covered with {E0[c][2]} by electrolysis. How is the cell set up?", f"The object is the cathode, and the solution contains {f_(ion(c))}", [f"The object is the anode, and the solution contains {f_(ion(c))}", f"The object is the cathode, and the solution contains {f_(ion(a))}", f"The object is the anode, and the solution contains {f_(ion(a))}"], f"The ions {f_(ion(c))} are reduced at the cathode and form a layer of metal there.")
cd("ah_fdeck", 1, [
 ("How does an electrolytic cell differ from a galvanic cell?", "It uses electrical energy to drive a reaction that is not favored", ["It gives electrical energy", "Oxidation takes place at its cathode", "It has no electrodes"], "In both cells oxidation takes place at the anode."),
 ("Molten `NaCl` is electrolyzed. What forms at the cathode?", "`Na`", ["`Cl2`", "`H2`", "`O2`"], "`Na^+` is reduced. There is no water in a melt."),
 ("Why does sodium not form in the electrolysis of a **solution** of `NaCl`?", "Water is reduced more easily than `Na^+`", ["`Na^+` is oxidized", "`NaCl` does not break up in water", "Sodium evaporates"], "So `H2` forms at the cathode."),
 ("What does 1 mol of electrons carry?", "A charge of about 96 485 C", ["A current of 96 485 A", "An energy of 96 485 J", "A mass of 96 485 g"], "This is the Faraday constant."),
 ("The current is doubled and the time is halved. What happens to the mass of metal that forms?", "It does not change", ["It doubles", "It is halved", "It becomes 4 times greater"], "The charge $q = It$ is the same."),
 ("To which pole of the source is the cathode of an electrolytic cell connected?", "To the negative pole", ["To the positive pole", "To neither", "To both"], "Electrons are pushed into the cathode, where reduction takes place."),
 ("1 mol of electrons passes. Which amount of metal forms?", "1 mol of `Ag` from `Ag^+`", ["1 mol of `Cu` from `Cu^2+`", "1 mol of `Al` from `Al^3+`", "2 mol of `Zn` from `Zn^2+`"], "One electron is needed for each ion `Ag^+`."),
 ("In the electrolysis of water, how do the volumes of the gases compare?", "There is twice as much `H2` as `O2`", ["There is twice as much `O2` as `H2`", "They are equal", "Only `O2` forms"], "`2H2O -> 2H2 + O2`."),
 ("What is oxidized in the electrolysis of a solution of `KI`?", "`I^-`", ["`K^+`", "`H2O` to `H2`", "`K`"], "Iodine forms at the anode, and the solution there turns brown."),
 ("What does the charging of a battery do?", "It drives the cell reaction backward with electrical energy", ["It adds new electrons to the battery", "It cools the battery", "It replaces the salt bridge"], "While it is being charged, the battery works as an electrolytic cell."),
 ("Why must a salt be molten or dissolved for electrolysis?", "Only then can its ions move", ["A solid salt has no ions", "A solid salt is too heavy", "The salt must react with air first"], "In a crystal the ions are fixed in their places."),
])
