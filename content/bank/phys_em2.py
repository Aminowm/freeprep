"""Physics, part 11: AP Physics C: Electricity and Magnetism, units 4-6. English only."""
from .phys import *
from .phys import n_, m_, ok, an, ratio
from .phys3 import A_, V_, OHM, C_, UC, UF, PJ, T_, WB, HN, MT
from .phys_ap2 import deck
from .phys_em import fx, sym, TRI, MU0
MA, UT, MH, UH, MSEC, USEC, VS, AS_, KRAD, MV, TMI = U("MA/m²"), U("μT"), U("mH"), U("μH"), U("ms"), U("μs"), U("V·s"), U("A/s"), U("rad/s"), U("mV"), U("N/C")
TP = lambda *c: poly(list(c), "t")
ev = lambda c, t: sum(F(a) * F(t) ** (len(c) - 1 - i) for i, a in enumerate(c))
ex = lambda a: f"e^{{-{a}}}"
def comp(R, stem, k, wrong, why):
    """"How does A compare with B": it is k times greater, smaller or the same."""
    f = lambda z: "It is the same" if z == 1 else f"It is ${n_(z if z > 1 else 1 / z)}$ times {'greater' if z > 1 else 'smaller'}"; k, out = F(k), []
    for x in [F(x) for x in wrong] + [1 / k, k ** 2, F(1), 2 * k, k / 2, 3 * k]:
        if x != k and x not in out and len(out) < 3 and ok(max(x, 1 / x)): out.append(x)
    return mc(stem, f(k), [f(x) for x in out], why) if ok(max(k, 1 / k)) else None

# ================= 4.1 current and resistance =================
@tpl("em_rdens", 1)
def _(R):
    i, a, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([F(1, 2), 1, F(3, 2), 2, F(5, 2), 4, 5, 6]), R.randrange(2); j = F(i) / a
    if not ok(j): return None
    if w: return an(R, f"The current density in a wire with a cross-section of {n_(a)} mm² is ${n_(j)}$ MA/m². What is the current?", i, [F(i) / a / a if a != 1 else 2 * i, i * a if a != 1 else 3 * i, 2 * i, F(i, 2)], f"$I = JA = {n_(j)} \\times 10^6 \\cdot {n_(a)} \\times 10^{{-6}} = {i}$.", A_)
    return an(R, f"A current of {i} A flows through a wire with a cross-section of {n_(a)} mm². What is the current density?", j, [i * a if a != 1 else 2 * j, 2 * j, j / 2, a / F(i)], f"$J = \\frac{{I}}{{A}} = \\frac{{{i}}}{{{n_(a)} \\times 10^{{-6}}}} = {n_(j)} \\times 10^6$ A/m².", MA)
@tpl("em_rfield", 2)
def _(R):
    nm, p = R.choice([("copper", F(17, 10)), ("aluminum", F(28, 10)), ("iron", F(10)), ("tungsten", F(56, 10)), ("an alloy", F(50))]); i, a = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 2), 1, 2, 4, 5]); v = p * i / a * 10
    return an(R, f"A current of {i} A flows through a wire of {nm} with a cross-section of {n_(a)} mm². The resistivity of the metal is ${n_(p)} \\times 10^{{-8}}$ Ω·m. What is the electric field inside the wire?", v, [v * a * a if a != 1 else 2 * v, p / i * 10 if i != 1 else 3 * v, v / 10, v * 10], f"$E = \\rho J = \\frac{{\\rho I}}{{A}} = \\frac{{{n_(p)} \\times 10^{{-8}} \\cdot {i}}}{{{n_(a)} \\times 10^{{-6}}}} = {n_(v / 1000)}$ V/m.", U("mV/m")) if ok(v) else None
@tpl("em_rdrift", 2)
def _(R):
    n, i, a, w = R.choice([F(5), F(25, 4), F(5, 2), F(10)]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([1, 2, F(1, 2), 4, 5]), R.randrange(3); v = F(i) / (n * F(16, 10) * 1000 * a) * 100
    if not ok(v): return None
    if w == 0: k, j = R.choice([2, 3, 4]), R.choice([2, 3, 4]); return comp(R, f"Two wires of the same metal carry currents. The current in wire A is {k} times the current in wire B, and the diameter of wire A is {j} times the diameter of wire B. How does the drift speed of the electrons in wire A compare with that in wire B?", F(k, j * j), [F(k, j), k * j, k * j * j], f"$v_d = \\frac{{I}}{{nqA}}$. The area of A is {j * j} times greater, so the ratio is $\\frac{{{k}}}{{{j * j}}}$.")
    return an(R, f"A metal wire with a cross-section of {n_(a)} mm² has ${n_(n)} \\times 10^{{28}}$ free electrons in every cubic meter. The current is {i} A. What is the drift speed of the electrons? The elementary charge is $1.6 \\times 10^{{-19}}$ C.", v, [v * a * a if a != 1 else 2 * v, v * 10, v / 10, v * F(16, 10)], f"$v_d = \\frac{{I}}{{nqA}} = \\frac{{{i}}}{{{n_(n)} \\times 10^{{28}} \\cdot 1.6 \\times 10^{{-19}} \\cdot {n_(a)} \\times 10^{{-6}}}} = {n_(v)} \\times 10^{{-3}}$ m/s.", U("mm/s"))
@tpl("em_rdqdt", 1)
def _(R):
    a, b, c, t = R.choice([0, 0, 1, 2]), R.choice([-3, -2, 1, 2, 3, 4, 5]), R.choice([1, 2, 3, 5, 6, 8, 10, 20]), R.choice([1, 2, 3, 4, 5]); v = 3 * a * t * t + 2 * b * t + c; q = a * t ** 3 + b * t * t + c * t
    if v <= 0 or q <= 0: return None
    p, d = (TP(a, b, c, 0), TP(3 * a, 2 * b, c)) if a else (TP(b, c, 0), TP(2 * b, c))
    return an(R, f"The charge that has passed through a wire by the time $t$ is $q = {p}$, in coulombs with $t$ in seconds. What is the current at $t = {t}$ s?", v, [q, F(q, t), 2 * v, v + c], f"$I = \\frac{{dq}}{{dt}} = {d}$. At $t = {t}$ s: ${v}$ A.", A_)
@tpl("em_rint", 2)
def _(R):
    a, b, n, t = R.choice([1, 2, 3, 4, 6, 9, 12]), R.choice([0, 0, 1, 2, 5]), R.choice([1, 2]), R.choice([2, 3, 4, 5, 6, 10]); v = F(a * t ** (n + 1), n + 1) + b * t; w = R.randrange(3)
    if w == 2: i0, tau = R.choice([2, 3, 4, 5, 6, 8, 10, 12]), R.choice([2, 3, 4, 5, 10, 20]); return an(R, f"The current in a wire falls as $I = {i0}{ex('t/' + str(tau))}$, in amperes with $t$ in seconds. What charge passes through the wire from $t = 0$ until the current has died away?", i0 * tau, [F(i0, tau), F(i0 * tau, 2), i0 * tau * 2, i0], f"$q = \\int_0^\\infty {i0}{ex('t/' + str(tau))}\\,dt = {i0} \\cdot {tau} = {i0 * tau}$.", C_)
    return an(R, f"The current in a wire is $I = {a if a > 1 else ''}t{'^2' if n == 2 else ''}{f' + {b}' if b else ''}$, in amperes with $t$ in seconds. What charge passes through the wire from $t = 0$ to $t = {t}$ s?", v, [(a * t ** n + b) * t, a * t ** n + b, a * n * t ** (n - 1), F((a * t ** n + b) * t, 2) if b or n == 2 else 3 * v], f"$q = \\int_0^{{{t}}} I\\,dt = {n_(v)}$.", C_)
@tpl("em_rjr", 3)
def _(R):
    w, n = R.randrange(3), R.choice([1, 2, 3]); p = "" if n == 1 else f"^{n}"; c = F(2, n + 2)
    st = "The current density in a round wire of radius $R$ depends on the distance $r$ from the axis: "
    if w == 0: return sym(R, st + f"$J = J_0\\frac{{r{p}}}{{R{p}}}$. What is the total current?", c, [1, 2, F(1, n + 2), F(2, n + 1), F(1, n + 1)], f"A thin ring has the area $2\\pi r\\,dr$: $I = \\int_0^R J \\cdot 2\\pi r\\,dr = \\frac{{2\\pi J_0}}{{R{p}}} \\cdot \\frac{{R^{n + 2}}}{{{n + 2}}}$.", "\\pi J_0R^2")
    if w == 1: return sym(R, st + f"$J = J_0\\left(1 - \\frac{{r{p}}}{{R{p}}}\\right)$. What is the total current?", 1 - c, [1, c, F(1, n + 2), F(1, 2), 2], f"$I = \\int_0^R J \\cdot 2\\pi r\\,dr = 2\\pi J_0\\left(\\frac{{R^2}}{{2}} - \\frac{{R^2}}{{{n + 2}}}\\right)$.", "\\pi J_0R^2")
    a, r = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3]); return sym(R, f"The current density in a round wire with a radius of {r} mm is $J = {a if a > 1 else ''}r{p}$, in A/mm² with the distance $r$ from the axis in millimeters. What is the total current?", c * a * r ** (n + 2), [a * r ** (n + 2), F(a * r ** (n + 2), n + 2), 2 * a * r ** (n + 2)], f"$I = \\int_0^{r} {a if a > 1 else ''}r{p} \\cdot 2\\pi r\\,dr = 2\\pi \\cdot {a} \\cdot \\frac{{{r}^{n + 2}}}{{{n + 2}}}$.", "\\pi", "", " A")
@tpl("em_rvary", 3)
def _(R):
    w, k, n = R.randrange(4), R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2])
    if w == 0: v = 1 + F(k, n + 1); return sym(R, f"The resistivity of a wire with the length $L$ and the cross-section $A$ changes along it: $\\rho = \\rho_0\\left(1 + {k if k > 1 else ''}\\frac{{x{'^2' if n == 2 else ''}}}{{L{'^2' if n == 2 else ''}}}\\right)$. What is the resistance of the wire?", v, [1 + k, 1, F(k, n + 1), 1 + F(k, n + 2)], "$R = \\int_0^L \\frac{\\rho\\,dx}{A}$: thin slices of the wire are in series.", "\\rho_0L", "A")
    if w == 1: k = R.choice([2, 3, 4, 5]); return sym(R, f"A piece of carbon has the shape of a cut cone. Its length is $L$, its resistivity is $\\rho$, and the radii of its ends are $a$ and ${k}a$. What is its resistance from end to end?", F(1, k), [F(4, (k + 1) ** 2), F(2, k + 1), F(1, k * k), 1], f"The radius grows evenly from $a$ to ${k}a$: $R = \\int \\frac{{\\rho\\,dx}}{{\\pi r^2}} = \\frac{{\\rho L}}{{\\pi a \\cdot {k}a}}$.", "\\rho L", "\\pi a^2")
    k = R.choice([2, 3, 4, 5, 6, 8, 10]); s = lambda c, z: f"$\\frac{{\\rho}}{{{c}L}}{z}$"
    return mc(f"A tube of length $L$ is made of a material with the resistivity $\\rho$. Its inner radius is $a$, and its outer radius is ${k}a$. The current flows from the inner surface straight out to the outer surface. What is the resistance?", s("2\\pi ", f"\\ln {k}"), [s("4\\pi ", f"\\ln {k}"), f"$\\frac{{\\rho L}}{{{k * k - 1 if k * k > 2 else ''}\\pi a^2}}$", s("2\\pi ", f"\\left(1 - \\frac{{1}}{{{k}}}\\right)")], f"Thin shells of the tube are in series: $R = \\int_a^{{{k}a}} \\frac{{\\rho\\,dr}}{{2\\pi rL}}$.")
@tpl("em_rseries", 2)
def _(R):
    k, w = R.choice([2, 3, 4, 5, F(3, 2)]), R.randrange(4); q, v, why = [("current density", F(k) ** 2, "$J = \\frac{I}{A}$, and the current is the same."), ("electric field", F(k) ** 2, "$E = \\rho J = \\frac{\\rho I}{A}$, and the current is the same."), ("drift speed of the electrons", F(k) ** 2, "$v_d = \\frac{I}{nqA}$, and the current is the same."), ("heat that each meter gives out per second", F(k) ** 2, "$P = I^2R$ with $R = \\frac{\\rho L}{A}$, and the current is the same.")][w]
    return comp(R, f"Two wires of the same metal are connected in series. The diameter of the thick wire is ${n_(k)}$ times the diameter of the thin one. How does the {q} in the thin wire compare with that in the thick wire?", v, [k, 1, 1 / F(k) ** 2], why + f" The area of the thick wire is ${n_(F(k) ** 2)}$ times greater.")
deck("em_rdeck", 1, [
 ("What is the electric field inside a wire that carries a steady current?", "Not zero: it pushes the charges along the wire", ["Zero, because the wire is a conductor", "Perpendicular to the wire", "Zero in the middle and greatest at the surface"], "The field in a conductor is zero only when the charges are at rest."),
 ("Which law connects the current density and the field in a metal?", "$\\vec E = \\rho\\vec J$", ["$\\vec J = \\rho\\vec E$", "$\\vec E = \\frac{\\vec J}{\\rho}$", "$\\vec E = \\rho I$"], "This is Ohm's law for a point of the material."),
 ("The electrons in a lamp cord drift slower than 1 mm/s. Why does the lamp light up at once?", "The electric field sets in along the whole wire almost at the speed of light", ["The first electrons fly much faster", "The lamp stores charge", "The electrons jump from atom to atom at the speed of light"], "All the free electrons of the circuit start to move almost together."),
 ("What happens to the resistance of a metal when it gets hotter?", "It increases", ["It decreases", "It does not change", "It becomes zero"], "The ions vibrate more and stop the electrons more often."),
 ("The graph of $I$ against $V$ of a device is a curve. What can be said about the device?", "It does not obey Ohm's law", ["It has no resistance", "Its resistance is constant", "It is a superconductor"], "For an ohmic device the ratio $\\frac{V}{I}$ is constant, so the graph is a straight line through the origin."),
 ("A wire is replaced by another of the same metal, twice as long and twice as thick in diameter. How does the resistance change?", "It halves", ["It doubles", "It does not change", "It becomes 4 times smaller"], "$R = \\frac{\\rho L}{A}$: the length gives a factor of 2, the area a factor of 4."),
 ("The current in a wire is the same at both ends, although the wire gets thinner. What is greater in the thin part?", "The current density", ["The current", "The density of the free electrons", "The resistivity"], "$J = \\frac{I}{A}$."),
 ("What does the slope of the graph of charge against time show?", "The current", ["The resistance", "The voltage", "The power"], "$I = \\frac{dq}{dt}$."),
 ("Which expression gives the power per cubic meter that a current heats a material with?", "$\\rho J^2$", ["$\\rho J$", "$\\frac{J}{\\rho}$", "$\\rho^2J$"], "$\\frac{P}{\\text{volume}} = EJ = \\rho J^2$."),
])

# ================= 4.2 circuits =================
@tpl("em_nloops", 3)
def _(R):
    r1, r2, r3 = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]); i1, i2, w = R.choice([1, 2, 3, 4]), R.choice([-1, 1, 2, 3]), R.randrange(2); i3 = i1 + i2; e1, e2 = i1 * r1 + i3 * r3, i2 * r2 + i3 * r3
    if i3 <= 0 or e2 <= 0 or e1 <= 0: return None
    st = f"Two batteries stand side by side and feed the same resistor $R_3 = {r3}$ Ω. The battery of {e1} V is connected to it through $R_1 = {r1}$ Ω, and the battery of {e2} V through $R_2 = {r2}$ Ω. Both plus poles are on the same side. There is no internal resistance. "
    why = f"$I_3 = I_1 + I_2$, ${e1} = {r1 if r1 > 1 else ''}I_1 + {r3 if r3 > 1 else ''}I_3$, ${e2} = {r2 if r2 > 1 else ''}I_2 + {r3 if r3 > 1 else ''}I_3$. The solution is $I_1 = {i1}$ A, $I_2 = {i2}$ A, $I_3 = {i3}$ A." + (" The minus sign means that the second battery is being charged." if i2 < 0 else "")
    if w: return an(R, st + "What is the voltage of $R_3$?", i3 * r3, [e1, e2, F(e1 + e2, 2), i1 * r3, abs(e1 - e2) or None], why + f" $V_3 = {i3} \\cdot {r3} = {i3 * r3}$.", V_)
    return an(R, st + "What is the current in $R_3$?", i3, [F(e1 + e2, r1 + r2 + r3), F(e1, r1 + r3), F(e1 + e2, r3), F(e2, r2 + r3), i1], why, A_)
@tpl("em_nmaxp", 2)
def _(R):
    e, r, w = R.choice([3, 6, 9, 10, 12, 15, 18, 20, 24, 30]), R.choice([F(1, 2), 1, F(3, 2), 2, 3, 4, 5, 6]), R.randrange(3); v = F(e * e) / (4 * r)
    if w: return an(R, f"A battery has an EMF of {e} V and an internal resistance of {n_(r)} Ω. What is the greatest power that it can give to an external resistor?", v, [4 * v, 2 * v, v / 2], f"$P = \\frac{{\\mathcal{{E}}^2R}}{{(R + r)^2}}$ is greatest when $\\frac{{dP}}{{dR}} = 0$, that is, when $R = r$: $P = \\frac{{\\mathcal{{E}}^2}}{{4r}} = {n_(v)}$.", W) if ok(v) else None
    return an(R, f"A battery has an EMF of {e} V and an internal resistance of {n_(r)} Ω. Which external resistor gets the greatest power from it?", r, [2 * r, r / 2, 4 * r], "$P = \\frac{\\mathcal{E}^2R}{(R + r)^2}$, and $\\frac{dP}{dR} = 0$ gives $R = r$.", OHM)
@tpl("em_nbridge", 2)
def _(R):
    a, b, c, d = (R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 12]) for _ in range(4)); e, w = R.choice([6, 9, 10, 12, 15, 18, 20, 24, 30, 36]), R.randrange(2)
    if w: v = F(b * c, a); return an(R, f"Two branches are connected in parallel to a battery. In the first branch resistors of {a} Ω and {b} Ω are in series, in the second resistors of {c} Ω and $X$ are in series, in the same order. A sensitive ammeter between the middle points of the branches shows zero. What is $X$?", v, [F(a * c, b), F(a * b, c), b, c, a + b - c if a + b > c else None], f"The middle points have the same potential, so both branches divide the voltage in the same ratio: $\\frac{{{a}}}{{{b}}} = \\frac{{{c}}}{{X}}$, $X = {n_(v)}$.", OHM) if ok(v) and a != b and c != a else None
    u1, u2 = F(e * b, a + b), F(e * d, c + d); v = abs(u1 - u2)
    return an(R, f"Two branches are connected in parallel to a battery of {e} V. In the first branch resistors of {a} Ω and {b} Ω are in series, in the second resistors of {c} Ω and {d} Ω are in series, in the same order. What does an ideal voltmeter between the middle points of the branches show?", v, [u1, u2, u1 + u2 if u1 + u2 < e else F(e, 2), e], f"Measured from the minus pole, the potentials of the middle points are ${e} \\cdot \\frac{{{b}}}{{{a + b}}} = {n_(u1)}$ V and ${e} \\cdot \\frac{{{d}}}{{{c + d}}} = {n_(u2)}$ V. The difference is {n_(v)} V.", V_) if v and ok(v) and ok(u1) and ok(u2) else None
@tpl("em_nmeter", 2)
def _(R):
    r, k, e, w = R.choice([1, 2, 3, 4, 5, 6, 10, 12, 20]), R.choice([1, 2, 3, 4, 5, 9]), R.choice([6, 9, 10, 12, 18, 20, 21, 24, 30, 36]), R.randrange(2); rv = r * k; p = F(r * rv, r + rv); v = e * p / (p + r)
    if w: i = R.choice([1, 2, 5, 10]); rg, n = R.choice([10, 18, 20, 36, 45, 50, 90, 99, 100]), R.choice([2, 5, 10, 11, 20, 50, 100]); s = F(rg, n - 1); return an(R, f"An ammeter with a resistance of {rg} Ω measures currents up to {i} mA. Which resistor connected in parallel makes it measure up to {i * n} mA?", s, [rg * (n - 1), F(rg, n), rg * n, 2 * s], f"At the limit {i} mA flow through the ammeter and {i * (n - 1)} mA through the resistor. The voltages are equal: $R = \\frac{{{rg} \\cdot {i}}}{{{i * (n - 1)}}} = {n_(s)}$.", OHM) if ok(s) else None
    return an(R, f"Two resistors of {r} kΩ are in series with a battery of {e} V. A voltmeter with a resistance of {rv} kΩ is connected to one of them. What does it show?", v, [F(e, 2), e, F(e * rv, r + rv) if k != 1 else F(e, 4), v / 2], f"The voltmeter and the resistor in parallel have $\\frac{{{r} \\cdot {rv}}}{{{r + rv}}} = {n_(p)}$ kΩ. $V = {e} \\cdot \\frac{{{n_(p)}}}{{{n_(p)} + {r}}} = {n_(v)}$. Without the voltmeter it was {n_(F(e, 2))} V.", V_) if ok(v) and ok(p) else None
@tpl("em_ntwor", 3)
def _(R):
    e, r, a, b, w = R.choice([6, 9, 10, 12, 15, 18, 20, 24, 30, 36]), R.choice([F(1, 2), 1, 2, 3, 4]), R.choice([1, 2, 3, 4, 5, 6, 7, 8]), R.choice([5, 8, 9, 10, 11, 14, 17, 19, 23]), R.randrange(2); i1, i2 = e / (a + F(r)), e / (b + F(r))
    if a >= b or not (ok(i1) and ok(i2)): return None
    st = f"A battery gives a current of {n_(i1)} A to a resistor of {a} Ω and {n_(i2)} A to a resistor of {b} Ω. "; why = f"$\\mathcal{{E}} = {n_(i1)}({a} + r) = {n_(i2)}({b} + r)$, so $r = {n_(r)}$ Ω and $\\mathcal{{E}} = {e}$ V."
    return an(R, st + "What is its EMF?", e, [i1 * a, i2 * b, e * F(3, 2), 2 * e], why, V_) if w else an(R, st + "What is its internal resistance?", r, [2 * r, r / 2, 3 * r, b - a], why, OHM)
@tpl("em_ncut", 2)
def _(R):
    n, r, w = R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([4, 8, 9, 12, 16, 18, 20, 24, 36, 48, 50, 60, 72, 100]), R.randrange(2)
    if w: k = R.choice([2, 3, 4, 6]); v = F(r * (k - 1), k * k); return an(R, f"A wire with a resistance of {r} Ω is bent into a closed ring. Two points divide the ring into arcs so that the short arc is $\\frac{{1}}{{{k}}}$ of the ring. What is the resistance between these points?" if k > 2 else f"A wire with a resistance of {r} Ω is bent into a closed ring. What is the resistance between two opposite points of the ring?", v, [F(r, k), r, F(r * (k - 1), k) if k > 2 else F(r, 8), v / 2], f"The arcs have {n_(F(r, k))} Ω and {n_(F(r * (k - 1), k))} Ω and are connected in parallel.", OHM) if ok(v) and ok(F(r, k)) else None
    v = F(r, n * n); return an(R, f"A wire with a resistance of {r} Ω is cut into {n} equal pieces, and the pieces are connected in parallel. What is the resistance now?", v, [F(r, n), r * n, r, v * 2], f"Each piece has $\\frac{{{r}}}{{{n}}}$ Ω, and {n} equal pieces in parallel have {n} times less: $\\frac{{{r}}}{{{n * n}}}$.", OHM) if ok(v) else None
deck("em_ndeck", 1, [
 ("On which law is Kirchhoff's junction rule based?", "The conservation of charge", ["The conservation of energy", "Newton's third law", "Gauss's law for magnetism"], "Charge cannot collect at a junction."),
 ("On which law is Kirchhoff's loop rule based?", "The conservation of energy", ["The conservation of charge", "The conservation of momentum", "Faraday's law"], "A charge that returns to the same point has the same potential energy."),
 ("In a solved circuit one of the currents turns out to be negative. What does it mean?", "The real direction is opposite to the chosen one", ["The equations are wrong", "The resistor has a negative resistance", "There is no current"], "The magnitude is right, and only the direction must be turned."),
 ("A battery is being charged by a stronger one. How does the voltage between its poles compare with its EMF?", "It is greater", ["It is smaller", "It is equal", "It is zero"], "The current flows into the plus pole, so $V = \\mathcal{E} + Ir$."),
 ("You go through a resistor against the current. How does the potential change?", "It rises by $IR$", ["It falls by $IR$", "It does not change", "It rises by $I^2R$"], "The potential falls in the direction of the current."),
 ("One more resistor is connected in parallel to a circuit with an ideal battery. What happens to the current from the battery?", "It increases", ["It decreases", "It does not change", "It becomes zero"], "The total resistance becomes smaller."),
 ("How many independent junction equations does a circuit with two junctions give?", "One", ["Two", "Three", "None"], "The equation of the second junction says the same thing."),
 ("What resistance should an ideal voltmeter have?", "Infinitely great", ["Zero", "Equal to the resistance of the circuit", "Exactly 1 Ω"], "Then no current flows through it and the circuit does not change."),
 ("Two equal lamps are in series with a battery. A wire is connected in parallel to one of them. What happens?", "This lamp goes out, and the other one gets brighter", ["Both go out", "Both get brighter", "This lamp gets brighter, and the other one goes out"], "The current goes through the wire, and the whole voltage falls on the other lamp."),
 ("When does a real battery give the greatest power to a resistor $R$?", "When $R$ is equal to its internal resistance", ["When $R$ is zero", "When $R$ is very great", "When $R$ is twice its internal resistance"], "$\\frac{d}{dR}\\left[\\frac{\\mathcal{E}^2R}{(R + r)^2}\\right] = 0$ for $R = r$."),
])

# ================= 4.3 RC circuits =================
RCV = [(1, 1000), (2, 500), (5, 200), (10, 100), (20, 50), (10, 200), (20, 100), (50, 100), (100, 50), (100, 20), (5, 400), (2, 1000), (20, 200), (50, 20), (100, 200), (200, 50), (4, 500), (8, 250), (3, 1000), (30, 100)]
@tpl("em_tform", 2)
def _(R):
    r, c = R.choice(RCV); e, w = R.choice([6, 9, 10, 12, 20, 24, 30, 50]), R.randrange(3); t = F(r * c, 1000); q = F(e * c, 1000); i = F(e, r); f = lambda a, s: f"${n_(a)}{s}$"; E1, E2 = ex(f"t/{n_(t)}"), ex(f"{n_(t)}t")
    if t == 1 or not (ok(q) and ok(i)): return None
    st = f"A capacitor of {c} μF without a charge is connected through a resistor of {r} kΩ to a battery of {e} V at $t = 0$. "
    if w == 0: return mc(st + "Which expression gives the charge of the capacitor in millicoulombs? The time is in seconds.", f(q, f"\\left(1 - {E1}\\right)"), [f(q, E1), f(q, f"\\left(1 - {E2}\\right)"), f(q, f"\\left(1 + {E1}\\right)")], f"The charge starts from zero and grows to $C\\mathcal{{E}} = {n_(q)}$ mC. The time constant is $RC = {n_(t)}$ s.")
    if w == 1: return mc(st + "Which expression gives the current in milliamperes? The time is in seconds.", f(i, E1), [f(i, f"\\left(1 - {E1}\\right)"), f(i, E2), f(q, E1) if q != i else f(2 * i, E1)], f"The current starts from $\\frac{{\\mathcal{{E}}}}{{R}} = {n_(i)}$ mA and falls to zero. The time constant is $RC = {n_(t)}$ s.")
    return mc(st + "Which equation describes the charge $q$ of the capacitor? All values are in SI units.", f"$\\frac{{dq}}{{dt}} = {n_(F(e, r * 1000))} - \\frac{{q}}{{{n_(t)}}}$", [f"$\\frac{{dq}}{{dt}} = {n_(F(e, r * 1000))} + \\frac{{q}}{{{n_(t)}}}$", f"$\\frac{{dq}}{{dt}} = {e} - \\frac{{q}}{{{n_(t)}}}$", f"$\\frac{{dq}}{{dt}} = -\\frac{{q}}{{{n_(t)}}}$"], f"The loop rule: $\\mathcal{{E}} - R\\frac{{dq}}{{dt}} - \\frac{{q}}{{C}} = 0$. Divide it by $R$: $\\frac{{dq}}{{dt}} = \\frac{{\\mathcal{{E}}}}{{R}} - \\frac{{q}}{{RC}}$.")
@tpl("em_tlog", 2)
def _(R):
    r, c = R.choice(RCV); t, k, w = F(r * c, 1000), R.choice([2, 3, 4, 5, 8, 10]), R.randrange(3); s = lambda a, z: f"${n_(a) if a != 1 else ''}\\ln {z}$ s"
    if w == 0: return mc(f"A charged capacitor of {c} μF is discharged through a resistor of {r} kΩ. After what time is its voltage {k} times smaller than at the start?", s(t, k), [s(2 * t, k), s(1 / t, k) if t != 1 else s(t / 2, k), s(t, k + 1)], f"$e^{{-t/RC}} = \\frac{{1}}{{{k}}}$, so $t = RC\\ln {k}$, and $RC = {n_(t)}$ s.") if ok(1 / t) else None
    if w == 1: return mc(f"A capacitor of {c} μF without a charge is connected through a resistor of {r} kΩ to a battery. After what time is its voltage $\\frac{{{k - 1}}}{{{k}}}$ of the EMF?", s(t, k), [s(t, f"\\frac{{{k}}}{{{k - 1}}}") if k > 2 else s(t, 3), s(2 * t, k), s(t / 2, k)], f"$1 - e^{{-t/RC}} = \\frac{{{k - 1}}}{{{k}}}$, so $e^{{-t/RC}} = \\frac{{1}}{{{k}}}$ and $t = RC\\ln {k}$ with $RC = {n_(t)}$ s.")
    return mc(f"A charged capacitor of {c} μF is discharged through a resistor of {r} kΩ. After what time is its energy {k * k} times smaller than at the start?", s(t, k), [s(2 * t, k), s(4 * t, k), s(t / 2, k)], f"The energy is proportional to the square of the charge, so the charge must be {k} times smaller: $t = RC\\ln {k}$ with $RC = {n_(t)}$ s.")
@tpl("em_tnow", 1)
def _(R):
    r, c = R.choice(RCV); e, w = R.choice([6, 9, 10, 12, 15, 20, 24, 30, 50]), R.randrange(3); u = R.choice([x for x in (1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 20) if x < e]); i = F(e - u, r)
    if not ok(i): return None
    st = f"A capacitor of {c} μF is charged through a resistor of {r} kΩ by a battery of {e} V. At some moment the voltage of the capacitor is {u} V. "
    if w == 0: return an(R, st + "What is the current at this moment?", i, [F(e, r), F(u, r), F(e + u, r), 2 * i], f"The rest of the voltage falls on the resistor: $I = \\frac{{{e} - {u}}}{{{r}}} = {n_(i)}$ mA.", U("mA"))
    if w == 1: v = i * u; return an(R, st + "How fast does the energy of the capacitor grow at this moment?", v, [i * e, i * (e - u) if e != 2 * u else 2 * v, F(e * u, r), v / 2], f"The current is $\\frac{{{e} - {u}}}{{{r}}} = {n_(i)}$ mA. The power that goes into the capacitor is $IV_C = {n_(i)} \\cdot {u} = {n_(v)}$ mW.", U("mW")) if ok(v) else None
    v = i * 1000 / c; return an(R, st + "How fast does the voltage of the capacitor grow at this moment?", v, [F(e * 1000, r * c), F(u * 1000, r * c), 2 * v, v / 2], f"$\\frac{{dV_C}}{{dt}} = \\frac{{I}}{{C}} = \\frac{{{e} - {u}}}{{RC}} = \\frac{{{e - u}}}{{{n_(F(r * c, 1000))}}} = {n_(v)}$.", U("V/s")) if ok(v) else None
@tpl("em_theat", 2)
def _(R):
    c, e, w = R.choice([1, 2, 4, 5, 10, 20, 50, 100, 200, 400]), R.choice([6, 10, 12, 20, 30, 40, 50, 100]), R.randrange(3); q, u = F(c * e, 1000), F(c * e * e, 2000)
    if not ok(u): return None
    st = f"A capacitor of {c} μF without a charge is connected through a resistor to a battery of {e} V. "
    if w == 0: return an(R, st + "How much heat is released in the resistor until the capacitor is charged?", u, [2 * u, u / 2, 4 * u], f"The battery does the work $Q\\mathcal{{E}} = C\\mathcal{{E}}^2 = {n_(2 * u)}$ mJ. Half of it is stored in the capacitor, and the other half, $\\int_0^\\infty I^2R\\,dt$, becomes heat for any $R$.", PJ)
    if w == 1: return an(R, st + "How much work does the battery do until the capacitor is charged?", 2 * u, [u, 4 * u, u / 2], f"The whole charge $Q = C\\mathcal{{E}}$ passes through the battery: $W = Q\\mathcal{{E}} = C\\mathcal{{E}}^2 = {n_(2 * u)}$ mJ.", PJ)
    k = R.choice([2, 3, 4, 5]); v = u * (1 - F(1, k * k)); return an(R, f"A capacitor of {c} μF is charged to {e} V and then discharged through a resistor. How much heat is released in the resistor until the voltage has fallen to {n_(F(e, k))} V?", v, [u, u / (k * k), u * (1 - F(1, k)), u / k], f"The energy falls from $\\frac{{CV^2}}{{2}} = {n_(u)}$ mJ to $\\frac{{1}}{{{k * k}}}$ of it. The difference is {n_(v)} mJ.", PJ) if ok(v) and ok(F(e, k)) else None
@tpl("em_ttwo", 3)
def _(R):
    a, b, c, w, e = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 20, 30]), R.choice([1, 2, 5, 10, 20, 50, 100]), R.randrange(3), R.choice([6, 9, 10, 12, 15, 18, 20, 24, 30, 36])
    p = F(a * b, a + b); st = f"A battery of {e} V is in series with a switch and a resistor of {a} kΩ. After this resistor a capacitor of {c} μF and a resistor of {b} kΩ are connected in parallel with each other. "
    if a == b or not ok(p): return None
    if w == 0: return an(R, st + "The switch has been closed for a long time. What is the voltage of the capacitor?", F(e * b, a + b), [e, F(e * a, a + b), F(e, 2), F(e * b, a + b) / 2], f"No current flows into the charged capacitor. Its voltage is equal to that of the resistor in parallel: ${e} \\cdot \\frac{{{b}}}{{{a + b}}}$.", V_) if ok(F(e * b, a + b)) else None
    if w == 1: return an(R, st + "After a long time the switch is opened. What is the time constant of the discharge?", b * c, [a * c, (a + b) * c, p * c, 2 * b * c], f"With the open switch the capacitor can only discharge through the {b} kΩ resistor: $\\tau = {b} \\cdot {c} = {b * c}$ ms.", MSEC)
    return an(R, st + "The switch is closed. What is the time constant of the charging?", p * c, [a * c, b * c, (a + b) * c, p * c / 2], f"Seen from the capacitor, with the battery replaced by a wire, the two resistors are in parallel: $\\frac{{{a} \\cdot {b}}}{{{a + b}}} = {n_(p)}$ kΩ. $\\tau = {n_(p)} \\cdot {c} = {n_(p * c)}$ ms.", MSEC) if ok(p * c) else None
@tpl("em_tgraph", 2)
def _(R):
    q0, tau, w = R.choice([4, 6, 8, 10, 12, 16, 20]), R.choice([1, 2, 3, 4]), R.randrange(2); xs = [F(k * tau, 8) for k in range(41)]; T1 = 5 * tau
    pts = [[float(x), round(q0 * (1 - math.exp(-float(x) / tau) if w else math.exp(-float(x) / tau)), 3)] for x in xs]
    r = R.choice([10, 20, 50, 100, 200]); c = F(tau * 1000, r); v = q0 * F(1, tau)
    if R.random() < .5: return an(R, f"The graph shows how the charge of a capacitor changes while it is {'charged' if w else 'discharged'} through a resistor of {r} kΩ. What is the capacitance?", c, [2 * c, c / 2, c * 4, F(q0 * 1000, r)], f"{'The charge reaches 63% of its greatest value' if w else 'The charge falls to 37% of its first value'} ({q0 * (0.63 if w else 0.37):.1f} mC) at $t = {tau}$ s. So $RC = {tau}$ s and $C = \\frac{{{tau}}}{{{r} \\times 10^3}}$ F $= {n_(c)}$ μF.", UF, g=dict(x=[0, T1], y=[0, q0 * 1.1], l=[pts], xl="t, s", yl="q, mC")) if ok(c) else None
    return an(R, f"The graph shows how the charge of a capacitor changes while it is {'charged' if w else 'discharged'} through a resistor. What is the magnitude of the current at $t = 0$?", v, [q0, v / 2, 2 * v, F(q0, T1)], f"The current is the slope of the graph. At $t = 0$ it is $\\frac{{Q}}{{RC}}$, where $RC = {tau}$ s is the time of {'63%' if w else '37%'}: $\\frac{{{q0}}}{{{tau}}} = {n_(v)}$ mA.", U("mA"), g=dict(x=[0, T1], y=[0, q0 * 1.1], l=[pts], xl="t, s", yl="q, mC")) if ok(v) else None
deck("em_tdeck", 1, [
 ("What does an uncharged capacitor act like at the moment when the switch is closed?", "Like a wire", ["Like a broken circuit", "Like a battery", "Like a great resistor"], "Its voltage is zero because its charge is zero."),
 ("What does a fully charged capacitor act like in a circuit with a battery?", "Like a broken circuit", ["Like a wire", "Like a second battery that gives current", "Like a resistor"], "No more charge flows to it."),
 ("What part of the final charge does a capacitor have after one time constant of charging?", "About 63%", ["About 37%", "About 50%", "100%"], "$1 - e^{-1} \\approx 0.63$."),
 ("The resistance in an $RC$ circuit doubles. What happens to the final charge of the capacitor?", "It does not change", ["It doubles", "It halves", "It becomes 4 times greater"], "$Q = C\\mathcal{E}$. Only the time of charging doubles."),
 ("The resistance in an $RC$ circuit doubles. What happens to the current at the first moment?", "It halves", ["It doubles", "It does not change", "It becomes zero"], "$I_0 = \\frac{\\mathcal{E}}{R}$."),
 ("When does the energy of a capacitor grow fastest while it is charged through a resistor?", "When its voltage is half of the EMF", ["At the very beginning", "After one time constant", "At the very end"], "The power $V_C \\cdot \\frac{\\mathcal{E} - V_C}{R}$ is greatest at $V_C = \\frac{\\mathcal{E}}{2}$."),
 ("Which graph is a straight line for a capacitor that is discharged through a resistor?", "$\\ln q$ against $t$", ["$q$ against $t$", "$q^2$ against $t$", "$q$ against $\\frac{1}{t}$"], "$\\ln q = \\ln Q - \\frac{t}{RC}$."),
 ("What does the area under the graph of the charging current against time show?", "The charge of the capacitor", ["The energy of the capacitor", "The EMF of the battery", "The resistance"], "$q = \\int I\\,dt$."),
 ("Can the voltage of a capacitor jump at the moment when a switch is closed in series with a resistor?", "No, because its charge needs time to change", ["Yes, it jumps to the EMF at once", "Yes, it jumps to half of the EMF", "Only if the capacitor is large"], "A jump of the charge would need an infinitely great current."),
 ("What is the product of 1 Ω and 1 F?", "1 s", ["1 V", "1 J", "1 A"], "$\\frac{V}{A} \\cdot \\frac{C}{V} = \\frac{C}{A} = s$."),
])

# ================= 5.1 magnetic force =================
VEC = ["\\hat{i}", "\\hat{j}", "\\hat{k}"]
def term(c, u, first=False): return ("" if c == 0 else ("-" if c < 0 else ("" if first else "+")) + ("" if first else " ") + (str(abs(c)) if abs(c) != 1 else "") + u)
def vec(c):
    s = ""
    for a, u in zip(c, VEC):
        if a: s += (" " if s else "") + term(a, u, not s)
    return s or "0"
@tpl("em_bcross", 2)
def _(R):
    v = [R.choice([-4, -3, -2, 0, 1, 2, 3, 5]) for _ in range(2)] + [0]; b = [R.choice([-3, -2, -1, 0, 1, 2, 4]) for _ in range(3)]; q = R.choice([1, 2, 3, -1, -2])
    f = [v[1] * b[2] - v[2] * b[1], v[2] * b[0] - v[0] * b[2], v[0] * b[1] - v[1] * b[0]]; f = [q * x for x in f]
    if sum(1 for x in f if x) < 1 or sum(1 for x in v if x) < 1 or sum(1 for x in b if x) not in (1, 2): return None
    s = lambda c: f"${vec(c)}$"; out = []
    for c in ([-x for x in f], [q * x * y for x, y in zip(v, b)], [f[1], f[0], f[2]], [f[2], f[0], f[1]], [f[0], -f[1], f[2]], [2 * x for x in f], [f[0], f[1], f[2] + q]):
        if s(c) != s(f) and s(c) not in out and any(c): out.append(s(c))
    return mc(f"A particle with a charge of ${'' if q > 0 else '-'}{abs(q)}$ μC moves with the velocity $\\vec v = {vec(v)}$ m/s in a magnetic field $\\vec B = {vec(b)}$ T. What is the magnetic force on it in micronewtons?", s(f), out[:3], f"$\\vec F = q\\vec v \\times \\vec B$ with $\\hat{{i}} \\times \\hat{{j}} = \\hat{{k}}$, $\\hat{{j}} \\times \\hat{{k}} = \\hat{{i}}$, $\\hat{{k}} \\times \\hat{{i}} = \\hat{{j}}$. The order matters: $\\hat{{j}} \\times \\hat{{i}} = -\\hat{{k}}$.") if len(out) >= 3 else None
@tpl("em_btorq", 2)
def _(R):
    n, i, a, b = R.choice([1, 10, 20, 50, 100, 200]), R.choice([F(1, 2), 1, 2, 3, 4, 5]), R.choice([10, 20, 40, 50, 100, 200]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), F(4, 5), 1]); w = R.randrange(3); mu = n * i * F(a, 10000)
    if w == 0: return an(R, f"A flat coil has {n} turn{'s' if n > 1 else ''} with an area of {a} cm² each. The current in it is {n_(i)} A. What is its magnetic dipole moment?", mu, [mu / 2, mu * 2, mu * 10, i * F(a, 10000) if n > 1 else mu / 10], f"$\\mu = NIA = {n} \\cdot {n_(i)} \\cdot {n_(F(a, 10000))} = {n_(mu)}$.", U("A·m²")) if ok(mu) else None
    t, sn, cs = R.choice([(90, F(1), F(0)), (30, F(1, 2), None), (37, F(3, 5), F(4, 5)), (53, F(4, 5), F(3, 5))]); v = mu * b * sn
    if not ok(v) or v < F(1, 1000): return None
    return an(R, f"A flat coil with {n} turn{'s' if n > 1 else ''} of {a} cm² each carries a current of {n_(i)} A. It is in a uniform magnetic field of {n_(b)} T. The normal to the coil makes an angle of {t}° with the field. What torque acts on the coil?" + ("" if t == 90 else f" $\\sin {t}^\\circ = {n_(sn)}$."), v, [mu * b if t != 90 else v / 2, mu * b * cs if cs else 2 * v, v * 10, v / 2], f"$\\tau = NIAB\\sin\\theta = {n} \\cdot {n_(i)} \\cdot {n_(F(a, 10000))} \\cdot {n_(b)} \\cdot {n_(sn)} = {n_(v)}$.", NMT)
@tpl("em_bturn", 3)
def _(R):
    mu, b = R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), 1, 2, 3, 5]), R.choice([F(1, 10), F(1, 5), F(1, 2), 1, F(3, 2), 2]); s, k = R.choice([("parallel to the field to the opposite direction", 2), ("parallel to the field to a direction perpendicular to it", 1), ("parallel to the field to an angle of 60° with it", F(1, 2)), ("an angle of 60° with the field to a direction perpendicular to it", F(1, 2)), ("an angle of 60° with the field to the direction opposite to the field", F(3, 2))]); v = k * mu * b
    return an(R, f"A coil with a magnetic moment of {n_(mu)} A·m² is in a uniform magnetic field of {n_(b)} T. How much work must an outside force do to turn its magnetic moment from {'the direction ' if k in (1, 2) or 'to an angle' in s else ''}{s}?", v, [2 * v, v / 2, mu * b if k != 1 else 4 * v, v * 3], f"$U = -\\mu B\\cos\\theta$, and the work is the change of $U$: ${n_(k) if k != 1 else ''}\\mu B = {n_(v)}$.", J) if ok(v) else None
@tpl("em_bfint", 3)
def _(R):
    a, i, l, n, x0 = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 10]), R.choice([1, 2, 3]), R.choice([1, 2]), R.choice([0, 0, 1]); x1 = x0 + l; v = F(a * i * (x1 ** (n + 1) - x0 ** (n + 1)), n + 1)
    return an(R, f"A straight wire lies on the $x$-axis from $x = {x0}$ to $x = {x1}$ m and carries a current of {i} A. The magnetic field is perpendicular to it and depends on the position: $B = {a if a > 1 else ''}x{'^2' if n == 2 else ''}$, in teslas with $x$ in meters. What is the magnetic force on the wire?", v, [a * i * x1 ** n * l, 2 * v, v / 2, F(a * i * x1 ** n)], f"$F = \\int I B\\,dx = {i}\\int_{x0}^{x1} {a if a > 1 else ''}x{'^2' if n == 2 else ''}\\,dx = {n_(v)}$.", N) if ok(v) else None
@tpl("em_bbent", 2)
def _(R):
    i, r, b, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([10, 20, 25, 30, 40, 50]), R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), F(4, 5), 1, 2]), R.randrange(3)
    if w == 0: v = i * F(2 * r, 100) * b; return an(R, f"A wire is bent into a semicircle with a radius of {r} cm and carries a current of {i} A. A uniform magnetic field of {n_(b)} T is perpendicular to its plane. What is the force on the semicircle?", v, [v / 2, 2 * v, v * F(157, 100), v * F(3, 2)], f"In a uniform field a bent wire feels the same force as a straight one between its ends: $F = I \\cdot 2R \\cdot B = {n_(v)}$.", N) if ok(v) else None
    if w == 1: x, y, s = R.choice(TRI[:4]); v = i * F(s, 10) * b; return an(R, f"A wire with a current of {i} A goes {x * 10} cm along the $x$-axis and then {y * 10} cm parallel to the $y$-axis. A uniform magnetic field of {n_(b)} T is perpendicular to the $xy$-plane. What is the magnitude of the force on the whole wire?", v, [i * F(x + y, 10) * b, i * F(x, 10) * b, i * F(y, 10) * b], f"Only the straight line between the ends matters: $\\sqrt{{{x * 10}^2 + {y * 10}^2}} = {s * 10}$ cm. $F = {i} \\cdot {n_(F(s, 10))} \\cdot {n_(b)} = {n_(v)}$.", N) if ok(v) else None
    return mc(f"A closed loop with a current of {i} A is in a uniform magnetic field of {n_(b)} T that is perpendicular to its plane. The loop is a circle with a radius of {r} cm. What is the net magnetic force on it?", "Zero", [f"{n_(i * F(2 * r, 100) * b)} N", f"{n_(i * F(r, 100) * b)} N", f"{n_(i * F(4 * r, 100) * b)} N"], "$\\vec F = I\\left(\\oint d\\vec l\\right) \\times \\vec B$, and the sum of $d\\vec l$ around a closed loop is zero.") if ok(i * F(r, 100) * b) else None
@tpl("em_bhall", 3)
def _(R):
    b, d, v, w = R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), F(4, 5), 1, 2]), R.choice([1, 2, 4, 5, 8, 10, 20]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), F(2, 5), 1, 2]), R.randrange(2); e = b * d * v
    if w: return an(R, f"A flat metal strip {d} mm wide carries a current. The electrons drift at {n_(v)} mm/s. A magnetic field of {n_(b)} T is perpendicular to the strip. What voltage appears between its edges?", e, [e / 2, 2 * e, e * 10, b * v], f"Electrons collect at one edge until $qE = qv_dB$. $V = Ed = v_dBd = {n_(v)} \\times 10^{{-3}} \\cdot {n_(b)} \\cdot {n_(F(d, 1000))} = {n_(e)} \\times 10^{{-6}}$ V.", U("μV")) if ok(e) else None
    return an(R, f"A flat metal strip {d} mm wide is in a magnetic field of {n_(b)} T that is perpendicular to it. The current in the strip makes a voltage of {n_(e)} μV between its edges. What is the drift speed of the electrons?", v, [2 * v, v / 2, v * 10, v * b if b != 1 else 3 * v], f"$V = v_dBd$, so $v_d = \\frac{{V}}{{Bd}} = \\frac{{{n_(e)} \\times 10^{{-6}}}}{{{n_(b)} \\cdot {n_(F(d, 1000))}}} = {n_(v / 1000)}$ m/s.", U("mm/s")) if ok(e) else None
@tpl("em_bspir", 3)
def _(R):
    a, b, k = R.choice([(3, 4, 1), (4, 3, 1), (3, 4, 2), (4, 3, 2), (6, 8, 1), (5, 12, 1), (12, 5, 1)]); r, w = R.choice([2, 3, 4, 5, 6, 8, 10, 12]), R.randrange(2); a, b = a * k, b * k
    if w: return sym(R, f"A charged particle flies into a uniform magnetic field. Its velocity has a part of {a} km/s perpendicular to the field and a part of {b} km/s along the field. The radius of its path is {r} cm. How far does it move along the field in one turn?", F(2 * b * r, a), [F(b * r, a), F(2 * a * r, b), 2 * r], f"One turn takes $T = \\frac{{2\\pi r}}{{v_\\perp}}$. In this time it moves $v_\\parallel T = 2\\pi \\cdot {r} \\cdot \\frac{{{b}}}{{{a}}}$ cm along the field.", "\\pi", "", " cm")
    s = round(math.hypot(a, b)); return an(R, f"A charged particle flies into a uniform magnetic field. Its velocity has a part of {a} km/s perpendicular to the field and a part of {b} km/s along the field. What is its speed after one turn?", s, [a, b, a + b], "The magnetic force is perpendicular to the velocity and does no work, so the speed stays $\\sqrt{v_\\perp^2 + v_\\parallel^2}$.", U("km/s"))
deck("em_bdeck", 1, [
 ("Why does a magnetic force never change the kinetic energy of a particle?", "It is always perpendicular to the velocity", ["It is always very small", "It acts only on particles at rest", "It is always parallel to the velocity"], "The power $\\vec F \\cdot \\vec v$ is zero."),
 ("How does the time of one turn in a uniform magnetic field depend on the speed of the particle?", "It does not depend on the speed", ["It is proportional to the speed", "It is inversely proportional to the speed", "It is proportional to the square of the speed"], "$T = \\frac{2\\pi m}{qB}$."),
 ("When is the torque on a flat coil with a current in a uniform field greatest?", "When the plane of the coil is parallel to the field", ["When the plane of the coil is perpendicular to the field", "When the angle is 45°", "It is always the same"], "$\\tau = \\mu B\\sin\\theta$, where $\\theta$ is the angle between the field and the normal."),
 ("How does a magnetic dipole that can turn freely settle in a uniform field?", "Its magnetic moment points along the field", ["Its magnetic moment is perpendicular to the field", "Its magnetic moment points against the field", "It keeps turning forever at a constant speed"], "$U = -\\mu B\\cos\\theta$ is least at $\\theta = 0$."),
 ("A charge flies exactly along the magnetic field lines. What is its path?", "A straight line at a constant speed", ["A circle", "A spiral", "A parabola"], "$\\vec v \\times \\vec B = 0$."),
 ("A charge moves in a uniform magnetic field at an angle that is neither 0° nor 90°. What is its path?", "A spiral around the field lines", ["A circle", "A straight line", "A parabola"], "The part along the field stays constant, and the perpendicular part turns."),
 ("What is the net force on any closed loop with a current in a uniform magnetic field?", "Zero", ["$IAB$", "$IB$ times the length of the loop", "It depends on the direction of the current"], "There can be a torque, but no net force."),
 ("Two particles have the same momentum and charges $q$ and $2q$. How do the radii of their circles in the same field compare?", "The radius of the particle with $2q$ is half as large", ["They are equal", "The radius of the particle with $2q$ is twice as large", "The radius of the particle with $2q$ is 4 times smaller"], "$r = \\frac{p}{qB}$."),
 ("What does the sign of the Hall voltage show?", "The sign of the moving charges", ["The direction of gravity", "The resistance of the strip", "The temperature of the strip"], "Positive and negative charges that carry the same current are pushed to the same edge."),
])

# ================= 5.2 Biot-Savart =================
@tpl("em_sloop", 1)
def _(R):
    n, i, r, w = R.choice([1, 1, 5, 10, 20, 50, 100]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([2, 4, 5, 8, 10, 20, 40, 50]), R.randrange(4); v = F(20 * n * i, r)
    if v.denominator > 9 or v > 9999: return None
    f = [1, 1, F(1, 2), F(1, 4)][w]; t = [f"A flat coil has {n} turn{'s' if n > 1 else ''} with a radius of {r} cm and carries a current of {i} A. What is the magnetic field at its center?"] * 2 + [f"A wire with a current of {i} A has the shape of a semicircle with a radius of {r} cm. What is the magnetic field of the semicircle at its center?", f"A wire with a current of {i} A has the shape of a quarter of a circle with a radius of {r} cm. What is the magnetic field of this arc at the center of the circle?"]
    if w > 1: v = F(20 * i, r) * f
    why = "$B = \\frac{\\mu_0NI}{2R}$: every element of the wire is at the distance $R$ and perpendicular to the radius." if w < 2 else f"Every element is at the same distance and perpendicular to the radius, so the field is ${fx(f)}$ of the field of a whole circle, $\\frac{{\\mu_0I}}{{2R}}$."
    return sym(R, t[w] + MU0, v, [v * 2, v / 2, F(20 * i, r) if w > 1 else v * 4, v / 4], why, "\\pi", "", " μT")
@tpl("em_stwoarc", 3)
def _(R):
    a, b, i, w = R.choice([1, 2, 3, 4, 5]), R.choice([2, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([1, 2, 3, 4, 6, 8, 10, 12]), R.randrange(2)
    if a >= b: return None
    k = 10 * i; v = k * (F(1, a) - F(1, b)) if w else k * (F(1, a) + F(1, b)); o = k * (F(1, a) + F(1, b)) if w else k * (F(1, a) - F(1, b))
    if v.denominator > 9 or v > 999: return None
    return sym(R, f"A closed circuit consists of two semicircles with the same center and radii of {a} cm and {b} cm. Two straight pieces on one diameter connect them. The semicircles are on {'the same side' if w else 'opposite sides'} of this diameter. The current is {i} A. What is the magnitude of the magnetic field at the center?" + MU0, v, [o, 2 * v, k * F(1, a), v / 2], f"The straight pieces point at the center and give no field. A semicircle gives $\\frac{{\\mu_0I}}{{4R}}$. The current goes around the center in {'opposite directions' if w else 'the same direction'} in the two arcs, so the fields {'subtract' if w else 'add up'}.", "\\pi", "", " μT")
@tpl("em_saxis", 2)
def _(R):
    r, x, s = R.choice(TRI[:4]); i, n = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([1, 5, 10, 50, 100]); v = F(20 * n * i * r * r, s ** 3); o = F(20 * n * i, s)
    return sym(R, f"A flat coil has {n} turn{'s' if n > 1 else ''} with a radius of {r} cm and carries a current of {i} A. What is the magnetic field on its axis, {x} cm from its center?" + MU0, v, [F(20 * n * i, r), o, F(20 * n * i * r, s * s), 2 * v], f"$B = \\frac{{\\mu_0NIR^2}}{{2(R^2 + x^2)^{{3/2}}}}$ with $\\sqrt{{R^2 + x^2}} = {s}$ cm.", "\\pi", "", " μT") if v.denominator in (1, 2, 4, 5) else None
@tpl("em_sfin", 3)
def _(R):
    h, d, s = R.choice(TRI[:8]); i, j, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([1, 2]), R.randrange(2); h, d, s = h * j, d * j, s * j; v = F(20 * i * h, d * s)
    if w: v /= 2
    if not ok(v): return None
    return an(R, (f"A straight piece of wire {2 * h} cm long carries a current of {i} A. What is the magnetic field of this piece at a point {d} cm from its middle, measured perpendicular to the wire?" if not w else f"A straight piece of wire {h} cm long carries a current of {i} A. What is the magnetic field of this piece at a point {d} cm from its end, measured perpendicular to the wire?") + MU0, v, [F(20 * i, d), v / 2 if not w else 2 * v, F(20 * i * d, h * s), F(10 * i, d)], f"$B = \\frac{{\\mu_0I}}{{4\\pi d}}(\\sin\\theta_1 + \\sin\\theta_2)$, where the angles are measured at the point. Here {'both sines are' if not w else 'one sine is zero and the other is'} $\\frac{{{h}}}{{{s}}}$.", UT)
@tpl("em_spoly", 3)
def _(R):
    i, a, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([2, 4, 5, 8, 10, 20, 40]), R.randrange(2); v = F(80 * i, a); s = lambda c: f"${n_(c) if c != 1 else ''}\\sqrt{{2}}$ μT"
    if not ok(v): return None
    if w: return mc(f"A square frame with sides of {a} cm carries a current of {i} A. What is the magnetic field at its center?" + MU0, s(v), [s(v / 4), s(v / 2), f"${n_(v)}$ μT"], f"One side gives $\\frac{{\\mu_0I}}{{4\\pi \\cdot a/2}} \\cdot 2\\sin 45^\\circ = \\frac{{\\sqrt{{2}}\\mu_0I}}{{2\\pi a}}$, and all four fields point the same way: $\\frac{{2\\sqrt{{2}}\\mu_0I}}{{\\pi a}}$.")
    n = R.choice([2, 3, 4, 5]); return comp(R, f"A wire of a fixed length is wound into a flat circular coil with one turn. Then the same wire is wound into a flat coil with {n} turns. The current is the same. How does the field at the center of the second coil compare with that of the first?", n * n, [n, 1, F(1, n)], f"The radius becomes {n} times smaller, and there are {n} times more turns: $B = \\frac{{\\mu_0NI}}{{2R}}$ grows ${n}^2$ times.")
@tpl("em_sdir", 2)
def _(R):
    a, b = R.sample(range(3), 2); s1, s2 = R.choice([1, -1]), R.choice([1, -1]); c = 3 - a - b; sg = 1 if (b - a) % 3 == 1 else -1; v = s1 * s2 * sg; ax = "xyz"; d = lambda i, s: f"${'+' if s > 0 else '-'}{ax[i]}$"
    i, r = R.choice([1, 2, 3, 5, 10]), R.choice([1, 2, 5, 10, 20])
    return mc(f"A short piece of wire at the origin carries a current of {i} A in the {d(a, s1)}-direction. What is the direction of its magnetic field at a point {r} cm from the origin on the {'positive' if s2 > 0 else 'negative'} side of the ${ax[b]}$-axis?", d(c, v), [d(c, -v), d(b, s2), d(a, s1)], "$d\\vec B$ has the direction of $d\\vec l \\times \\hat{r}$, where $\\hat{r}$ points from the wire to the point.")
@tpl("em_sbx", 1)
def _(R):
    k, w = R.choice([2, 3, 4, 5, 10]), R.randrange(3); st, v, wr, why = [(f"A short piece of wire with a current makes a magnetic field $B$ at a distance $r$, in the direction perpendicular to the wire. How strong is the field at a distance of ${k}r$ in the same direction?", F(1, k * k), [F(1, k), F(1, k ** 3), k], "For a short element $dB = \\frac{\\mu_0I\\,dl\\sin\\theta}{4\\pi r^2}$."), (f"How does the field at the center of a circular loop change if its radius becomes {k} times greater and the current stays the same?", F(1, k), [F(1, k * k), k, 1], "$B = \\frac{\\mu_0I}{2R}$."), (f"How does the field far away on the axis of a circular loop change if the distance becomes {k} times greater?", F(1, k ** 3), [F(1, k * k), F(1, k), F(1, k ** 4)], "For $x \\gg R$ the field is $\\frac{\\mu_0IR^2}{2x^3}$, like the field of a dipole.")][w]
    f = lambda z: f"It becomes ${n_(z if z > 1 else 1 / F(z))}$ times {'greater' if z > 1 else 'smaller'}" if z != 1 else "It does not change"
    if w == 0: f = lambda z: f"${fx(z, 'B')}$"
    return mc(st, f(v), [f(x) for x in wr], why)
deck("em_sdeck", 1, [
 ("Which expression is the Biot–Savart law?", "$d\\vec B = \\frac{\\mu_0I}{4\\pi}\\frac{d\\vec l \\times \\hat{r}}{r^2}$", ["$d\\vec B = \\frac{\\mu_0I}{4\\pi}\\frac{d\\vec l}{r}$", "$d\\vec B = \\frac{\\mu_0I}{2}\\frac{\\hat{r} \\times d\\vec l}{r^2}$", "$d\\vec B = \\frac{\\mu_0I}{4\\pi}\\frac{d\\vec l \\cdot \\hat{r}}{r^2}$"], "The field is perpendicular to the element and to the line to the point."),
 ("At which points is the field of a short piece of wire with a current zero?", "On the line along the piece", ["On the plane perpendicular to it through its middle", "Nowhere", "At all points at the distance $r$"], "There $\\sin\\theta = 0$."),
 ("What is the field of two long straight pieces that point exactly at a point $P$?", "Zero", ["$\\frac{\\mu_0I}{2\\pi r}$", "$\\frac{\\mu_0I}{4r}$", "$\\frac{\\mu_0I}{\\pi r}$"], "$d\\vec l$ is parallel to $\\hat{r}$ for every element."),
 ("A long straight wire has one turn in the shape of a semicircle of radius $R$, and the straight parts lie on the line of its diameter. What is the field at the center?", "$\\frac{\\mu_0I}{4R}$", ["$\\frac{\\mu_0I}{2R}$", "$\\frac{\\mu_0I}{4R} + \\frac{\\mu_0I}{2\\pi R}$", "Zero"], "The straight parts point at the center and give nothing."),
 ("A wire comes from far away along a straight line, turns along a semicircle of radius $R$ and goes back parallel to the first line. What is the field at the center of the semicircle?", "$\\frac{\\mu_0I}{4R} + \\frac{\\mu_0I}{2\\pi R}$", ["$\\frac{\\mu_0I}{4R}$", "$\\frac{\\mu_0I}{4R} + \\frac{\\mu_0I}{\\pi R}$", "$\\frac{\\mu_0I}{4R} - \\frac{\\mu_0I}{2\\pi R}$"], "Each straight half gives half of the field of a long wire, $\\frac{\\mu_0I}{4\\pi R}$, in the same direction as the arc."),
 ("What does the field on the axis of a loop look like far away?", "It falls as $\\frac{1}{x^3}$", ["It falls as $\\frac{1}{x}$", "It falls as $\\frac{1}{x^2}$", "It is constant"], "$\\frac{\\mu_0IR^2}{2(R^2 + x^2)^{3/2}} \\to \\frac{\\mu_0IR^2}{2x^3}$."),
 ("In which direction does the field at the center of a loop point if the current flows counterclockwise, seen from above?", "Up, toward the viewer", ["Down, away from the viewer", "Along the radius outward", "It is zero"], "Curl the fingers of the right hand along the current, and the thumb shows the field."),
 ("Why do only the parts along the axis count when you integrate the field of a loop at a point on its axis?", "The perpendicular parts of opposite elements cancel", ["The field of every element is along the axis", "The perpendicular parts are always zero", "The elements are at different distances"], "This is the symmetry of the loop."),
 ("How many times weaker is the field of a half-infinite straight wire, at a point level with its end, than that of an infinite wire?", "2 times", ["4 times", "It is the same", "$\\sqrt{2}$ times"], "Two such halves make the whole wire."),
])

# ================= 5.3 Ampere's law =================
@tpl("em_athick", 2)
def _(R):
    i, a, r = R.choice([2, 4, 5, 10, 20, 30, 40, 50, 60, 80, 100]), *R.choice([(2, 1), (4, 1), (4, 2), (5, 2), (10, 5), (10, 4), (4, 3), (2, 5), (4, 10), (5, 10), (2, 8), (4, 20), (5, 8)]); ins = r < a; v = F(200 * i * r, a * a) if ins else F(200 * i, r)
    return an(R, f"A current of {i} A is spread evenly over the cross-section of a long straight wire with a radius of {a} mm. What is the magnetic field {r} mm from the axis of the wire?" + MU0, v / 1000, [F(200 * i, r) / 1000 if ins else F(200 * i * r, a * a) / 1000, F(200 * i, a) / 1000, v / 500, v / 2000], (f"Inside the wire only the current within the radius $r$ counts: $I\\frac{{r^2}}{{R^2}}$. So $B = \\frac{{\\mu_0Ir}}{{2\\pi R^2}}" if ins else "Outside, the whole current counts: $B = \\frac{\\mu_0I}{2\\pi r}") + f" = {n_(v / 10 ** 6)}$ T.", MT) if ok(v) else None
@tpl("em_acirc", 1)
def _(R):
    a, b, c = R.randint(1, 15), R.randint(1, 12), R.randint(1, 12); s1, s2 = R.choice([1, -1]), R.choice([1, -1]); v = a + s1 * b; o = v + s2 * c; f = lambda x: f"${x}\\mu_0$" if x not in (0, 1, -1) else {0: "$0$", 1: "$\\mu_0$", -1: "$-\\mu_0$"}[x]; out = []
    for x in (o, a + b if s1 < 0 else a - b, a + b + c, -v, a, c):
        if x != v and f(x) not in out: out.append(f(x))
    return mc(f"A current of {a} A out of the page and a current of {b} A {'out of' if s1 > 0 else 'into'} the page pass through a closed path. A current of {c} A {'out of' if s2 > 0 else 'into'} the page passes outside it. What is $\\oint \\vec B \\cdot d\\vec l$ for the path, counterclockwise, in T·m?", f(v), out[:3], "Ampère's law: only the currents through the path count, and by the right-hand rule a current out of the page is positive for a counterclockwise path.") if len(out) > 2 else None
@tpl("em_anon", 3)
def _(R):
    n, w = R.choice([1, 2, 3]), R.randrange(3); p = "" if n == 1 else f"^{n}"; st = f"A long wire of radius $R$ has the current density $J = br{p}$, where $r$ is the distance from the axis and $b$ is a constant. "
    if w == 0: return sym(R, st + "What is the magnetic field at a distance $r$ from the axis, inside the wire?", F(1, n + 2), [F(1, 2), 1, F(2, n + 2), F(1, n + 3)], f"$B \\cdot 2\\pi r = \\mu_0\\int_0^r br{p} \\cdot 2\\pi r\\,dr = \\mu_0 \\cdot \\frac{{2\\pi br^{n + 2}}}{{{n + 2}}}$.", f"\\mu_0br^{n + 1}")
    if w == 1: return sym(R, st + "What is the magnetic field at a distance $r$ from the axis, outside the wire?", F(1, n + 2), [F(1, 2), 1, F(2, n + 2), F(1, n + 3)], f"The whole current is $\\int_0^R br{p} \\cdot 2\\pi r\\,dr = \\frac{{2\\pi bR^{n + 2}}}{{{n + 2}}}$, and $B = \\frac{{\\mu_0I}}{{2\\pi r}}$.", f"\\mu_0bR^{n + 2}", "r")
    b, r = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([1, 2, 3, 4]); v = F(4 * b * r ** (n + 1), n + 2) / 10
    return sym(R, f"A wire has the current density $J = {b if b > 1 else ''}r{p}$, in A/mm² with the distance $r$ from the axis in millimeters. What is the magnetic field at $r = {r}$ mm, inside the wire?" + MU0, v, [F(4 * b * r ** (n + 1), 2) / 10, 2 * v, v / 2], f"$B \\cdot 2\\pi r = \\mu_0\\int_0^r J \\cdot 2\\pi r\\,dr$ gives $B = \\frac{{\\mu_0br^{n + 1}}}{{{n + 2}}}$. With $b = {b}$ and $r = {r}$ mm: $\\frac{{{b} \\cdot {r}^{n + 1}}}{{{n + 2}}} = {fx(F(b * r ** (n + 1), n + 2))}$ A/mm, and 1 A/mm is $10^3$ A/m.", "\\pi", "", " mT")
@tpl("em_acoax", 2)
def _(R):
    i, k, r, w = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([0, 1, 2, 3, 4, 5]), R.choice([1, 2, 4, 5, 8, 10]), R.randrange(2); o = R.choice([1, -1]); j = k * 2 + 1 if k else i; net = i + o * j; v = F(20 * i, r) if w else F(20 * abs(net), r)
    st = f"A coaxial cable consists of a thin wire and a thin metal tube around it. The wire carries {i} A, and the tube carries {j} A in the {'same' if o > 0 else 'opposite'} direction. "
    if net == 0 and not w: return mc(st + f"What is the magnetic field {r} cm from the axis, outside the tube?" + MU0, "Zero", [f"{n_(F(20 * i, r))} μT", f"{n_(F(40 * i, r))} μT", f"{n_(F(10 * i, r))} μT"], "The net current through a circle outside the cable is zero. That is why such a cable does not disturb other devices.")
    return an(R, st + f"What is the magnetic field {r} cm from the axis, {'between the wire and the tube' if w else 'outside the tube'}?" + MU0, v, [F(20 * abs(net), r) if w else F(20 * i, r), F(20 * j, r), F(20 * (i + j), r), F(10 * i, r)], ("The tube does not count inside it: $B = \\frac{\\mu_0I}{2\\pi r}$ with the current of the wire only." if w else f"The net current through a circle of this radius is {abs(net)} A: $B = \\frac{{\\mu_0I}}{{2\\pi r}} = {n_(v)} \\times 10^{{-6}}$ T."), UT) if ok(v) else None
@tpl("em_asol", 1)
def _(R):
    n, l, i, w = R.choice([100, 200, 400, 500, 800, 1000, 2000]), R.choice([10, 20, 25, 40, 50, 80, 100]), R.choice([F(1, 2), 1, F(3, 2), 2, 3, 4, 5, 6]), R.randrange(2); v = F(4 * n * i * 100, l) / 10000
    if v.denominator not in (1, 2, 4, 5, 10): return None
    dec = lambda c: f"${n_(c) if c != 1 else ''}\\pi$ mT"
    if w: return mc(f"A long solenoid is {l} cm long and has {n} turns. The current is {n_(i)} A. What is the magnetic field inside it?" + MU0, dec(v), [dec(v / 2), dec(2 * v), dec(v * 4)], f"$B = \\mu_0nI = 4\\pi \\times 10^{{-7}} \\cdot \\frac{{{n}}}{{{n_(F(l, 100))}}} \\cdot {n_(i)}$.")
    k, j, h = R.choice([2, 3, 4]), R.choice([2, 3, 4, 5]), R.choice([2, 3, 5]); return ratio(R, f"The number of turns of a long solenoid becomes {k} times greater, its length {j} times greater, its radius {h} times greater, and the current stays the same. How does the field inside it change?", F(k, j), [k * j, F(k, j * h), k], f"$B = \\frac{{\\mu_0NI}}{{L}}$. The radius does not matter.") if k != j else None
@tpl("em_ator", 2)
def _(R):
    n, i, r, w = R.choice([100, 200, 300, 400, 500, 600, 800, 1000]), R.choice([F(1, 2), 1, 2, 3, 4, 5]), R.choice([4, 5, 8, 10, 12, 15, 20, 25]), R.randrange(4); v = F(2 * n * i * 100, r) / 10000
    if w == 0: return mc(f"A toroid (a ring-shaped coil) has {n} turns and carries {n_(i)} A. What is the magnetic field at a point in the plane of the ring, outside the coil?", "Zero", [f"{n_(v)} mT", f"{n_(v / 2)} mT", f"{n_(2 * v)} mT"], "A circle outside the coil has every turn passing through it twice, in and out, so the net current is zero.") if ok(v) else None
    return an(R, f"A toroid (a ring-shaped coil) has {n} turns and carries {n_(i)} A. What is the magnetic field inside the coil, {r} cm from the center of the ring?" + MU0, v, [v / 2, 2 * v, v * 4], f"A circle of this radius has all {n} turns passing through it: $B \\cdot 2\\pi r = \\mu_0NI$, $B = {n_(v)} \\times 10^{{-3}}$ T.", MT) if ok(v) else None
@tpl("em_ahol", 3)
def _(R):
    a, b, r, i = *R.choice([(1, 3, 2), (1, 5, 2), (1, 5, 3), (2, 6, 4), (2, 4, 3), (1, 2, F(3, 2)), (3, 5, 4), (2, 10, 4), (1, 5, 4), (2, 6, 5), (3, 9, 6), (1, 7, 5)]), R.choice([2, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30, 40, 48]); fr_ = F(F(r) ** 2 - a * a, b * b - a * a); v = 200 * i * fr_ / F(r) / 1000
    return an(R, f"A long metal tube has an inner radius of {a} mm and an outer radius of {b} mm. A current of {i} A is spread evenly over its cross-section. What is the magnetic field in the metal, {n_(r)} mm from the axis?" + MU0, v, [F(200 * i) / F(r) / 1000, 200 * i * F(r) / (b * b) / 1000, 2 * v, v / 2], f"The current within the radius $r$ is $I\\frac{{r^2 - a^2}}{{b^2 - a^2}} = {fx(fr_)}I = {n_(i * fr_)}$ A. $B = \\frac{{\\mu_0I_{{in}}}}{{2\\pi r}} = {n_(v)} \\times 10^{{-3}}$ T.", MT) if ok(v) and ok(i * fr_) else None
@tpl("em_arat", 2)
def _(R):
    a, b = R.choice([F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4), F(1, 5), F(2, 5)]), R.choice([2, 3, 4, 5, F(3, 2), F(5, 2), 6]); v = a * b
    return comp(R, f"A current is spread evenly over the cross-section of a long wire of radius $R$. How does the magnetic field at $r = {fx(a, 'R')}$ compare with that at $r = {fx(b, 'R')}$?", v, [a * a * b * b, a / b, b, F(b) / a], f"Inside $B = \\frac{{\\mu_0Ir}}{{2\\pi R^2}}$, outside $B = \\frac{{\\mu_0I}}{{2\\pi r}}$. The ratio is ${fx(a)} \\cdot {fx(b)} = {fx(v)}$.") if v != 1 else None
@tpl("em_asheet", 3)
def _(R):
    k, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50]), R.randrange(3); dec = lambda c: f"${n_(c) if c != 1 else ''}\\pi$ μT" if c else "$0$"; v = F(2 * k, 10)
    if w == 0: return mc(f"A large flat sheet carries a current of {k} A across every meter of its width. What is the magnetic field near the sheet?" + MU0, dec(v), [dec(2 * v), dec(v / 2), dec(4 * v)], "Take a rectangle around a part of the sheet of width $L$. The field is parallel to the sheet on both sides: $B \\cdot 2L = \\mu_0KL$, so $B = \\frac{\\mu_0K}{2}$.")
    return mc(f"Two large parallel sheets carry equal currents of {k} A across every meter of their width, in {'opposite directions' if w == 1 else 'the same direction'}. What is the magnetic field between the sheets?" + MU0, dec(2 * v if w == 1 else 0), [dec(v), dec(0 if w == 1 else 2 * v), dec(4 * v)], f"Each sheet gives $\\frac{{\\mu_0K}}{{2}}$. Between the sheets the two fields {'point the same way and add up to $' + chr(92) + 'mu_0K$' if w == 1 else 'point in opposite directions and cancel'}.")
deck("em_adeck", 1, [
 ("Which currents count on the right side of Ampère's law?", "Only the currents that pass through the chosen closed path", ["All currents near the path", "Only the currents outside the path", "Only the greatest current"], "$\\oint \\vec B \\cdot d\\vec l = \\mu_0I_{in}$."),
 ("$\\oint \\vec B \\cdot d\\vec l$ for a closed path is zero. What must be true?", "The net current through the path is zero", ["The field is zero everywhere on the path", "There are no currents near the path", "The path is a circle"], "There can be a field from outside currents, and its parts along the path cancel in the sum."),
 ("How does the field inside a thick wire with an evenly spread current depend on the distance $r$ from the axis?", "It is proportional to $r$", ["It is proportional to $\\frac{1}{r}$", "It is constant", "It is proportional to $r^2$"], "The current inside grows as $r^2$, and the length of the path grows as $r$."),
 ("Where is the field of a thick straight wire greatest?", "At its surface", ["On its axis", "Far away from it", "Halfway between the axis and the surface"], "Inside it grows with $r$, outside it falls as $\\frac{1}{r}$."),
 ("What is the field inside a long empty metal tube that carries a current along its length?", "Zero", ["$\\frac{\\mu_0I}{2\\pi r}$", "$\\mu_0I$", "$\\frac{\\mu_0I}{2R}$"], "No current passes through a circle inside the tube."),
 ("What is the field like inside a long solenoid, far from its ends?", "Uniform and parallel to the axis", ["Greatest at the axis and zero at the turns", "Circular around the axis", "Zero"], "$B = \\mu_0nI$ does not depend on the distance from the axis."),
 ("For which current can the field be found easily from Ampère's law alone?", "A long straight wire", ["A short straight piece of wire", "A single circular loop", "A square frame"], "You need a path on which the field is constant. A loop or a short piece needs the Biot–Savart law."),
 ("Why is the field around a coaxial cable with equal and opposite currents zero?", "The net current through any circle around the cable is zero", ["The tube absorbs the field lines", "The current in the wire stops", "Ampère's law does not hold there"], "By symmetry $B \\cdot 2\\pi r = 0$."),
 ("What is the net magnetic flux through any closed surface?", "Zero", ["$\\mu_0I$", "$\\frac{q}{\\varepsilon_0}$", "It depends on the surface"], "There are no magnetic charges: field lines are closed."),
 ("What did Maxwell add to Ampère's law?", "A changing electric flux also makes a magnetic field", ["A changing magnetic flux makes an electric field", "Charges at rest make a magnetic field", "Magnetic charges make a magnetic field"], "The extra term is $\\mu_0\\varepsilon_0\\frac{d\\Phi_E}{dt}$."),
])
