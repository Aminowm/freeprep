"""Physics, part 6: AP Physics 2, units 1-3 (heat, electric charge, circuits). English only."""
from .phys import *
from .phys import n_, m_, ok, an, ratio, ANG, trig
from .phys3 import A_, V_, OHM, C_, UC, NC_, VM, UF, PJ, T_, EV, NMM, MEV
from .calc_bc import rep
LT, KEL, JK, MOL, MSEC, KJ, TC = U("L"), U("K"), U("J/K"), U("mol"), U("ms"), U("kJ"), U("°C")
K9 = " Take $k = 9 \\times 10^9$ N·m²/C²."
eq = lambda s: f"${s}$"
def bc(k):
    """"becomes 3 times greater" for a factor of 3 or 1/3."""
    k = F(k); return f"becomes ${n_(k if k > 1 else 1 / k)}$ times {'greater' if k > 1 else 'smaller'}"
def deck(name, level, items):
    """A set of separate questions: (question, right answer, [wrong answers], explanation)."""
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(items)); q = items[i]; return mc(q[0], q[1], list(q[2]), q[3], key=str(i))

# ---- 1.1 kinetic theory ----
GAS = ["helium", "neon", "argon", "nitrogen", "oxygen", "carbon dioxide", "krypton"]
@tpl("pb_kavg", 1)
def _(R):
    t, g, w = R.choice([100, 200, 250, 300, 350, 400, 500, 600, 800, 1000, 1200, 2000]), R.choice(GAS), R.randrange(2); b = F(138, 10 ** 25); k = F(3, 2) * b * t
    if w: return an(R, f"What is the average kinetic energy of the straight-line motion of a molecule of {g} at {t} K? Take $k = 1.38 \\times 10^{{-23}}$ J/K.", k, [b * t, b * t / 2, 3 * b * t], f"$\\bar{{K}} = \\frac{{3}}{{2}}kT = 1.5 \\cdot 1.38 \\times 10^{{-23}} \\cdot {t} = {n_(k)}$. It does not depend on the kind of gas.", J)
    return an(R, f"The average kinetic energy of the straight-line motion of the molecules of {g} is ${n_(k)}$ J. What is the temperature of the gas? Take $k = 1.38 \\times 10^{{-23}}$ J/K.", t, [F(3 * t, 2), 3 * t, F(2 * t, 3)], f"$T = \\frac{{2\\bar{{K}}}}{{3k}} = {t}$.", KEL)
@tpl("pb_kU", 2)
def _(R):
    w = R.randrange(2); g = R.choice(["helium", "neon", "argon"])
    if w: p, v = R.choice([100, 120, 150, 200, 250, 300, 400, 500]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20]); u = F(3 * p * v, 2); return an(R, f"{v} L of {g} (a gas of single atoms) has a pressure of {p} kPa. What is its internal energy?", u, [p * v, F(p * v, 2), F(5 * p * v, 2)], f"$U = \\frac{{3}}{{2}}nRT = \\frac{{3}}{{2}}PV = 1.5 \\cdot {p * 1000} \\cdot {n_(F(v, 1000))} = {n_(u)}$.", J)
    n, t = R.choice([1, 2, 3, 4, 5, 10]), R.choice([10, 20, 40, 50, 100, 200]); u = F(3, 2) * n * F(83, 10) * t; return an(R, f"{n} mol of {g} (a gas of single atoms) becomes {t} K warmer. By how much does its internal energy grow? Take $R = 8.3$ J/(mol·K).", u, [n * F(83, 10) * t, F(5, 2) * n * F(83, 10) * t, u / n if n > 1 else 2 * u], f"$\\Delta U = \\frac{{3}}{{2}}nR\\Delta T = 1.5 \\cdot {n} \\cdot 8.3 \\cdot {t} = {n_(u)}$.", J)
@tpl("pb_kratio", 2)
def _(R):
    s = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)]); q = s * s; w = R.randrange(5); k = R.choice([2, 3, 4, 5, F(1, 2)])
    return [lambda: ratio(R, f"The absolute temperature of an ideal gas {bc(k)}. How does the average kinetic energy of its molecules change?", k, [k * k, 1, 1 / F(k)], "$\\bar{K} = \\frac{3}{2}kT$."), lambda: ratio(R, f"The typical speed of the molecules of a gas {bc(s)}. How did its absolute temperature change?", q, [s, 1 / F(q), 1], "$\\frac{mv^2}{2} = \\frac{3}{2}kT$: the temperature is proportional to $v^2$."), lambda: ratio(R, f"A tank with gas A is emptied and filled with gas B at the same temperature. The mass of a molecule {bc(q)}. How does the typical speed of a molecule change?", 1 / F(s), [s, 1, 1 / F(q)], "The average kinetic energy is the same, so $v \\sim \\frac{1}{\\sqrt{m}}$."), lambda: ratio(R, f"The number of molecules in a closed tank {bc(k)} at the same temperature. How does the pressure change?", k, [k * k, 1, 1 / F(k)], "The molecules hit the walls more often, in proportion to their number."), lambda: ratio(R, f"The typical speed of the molecules in a closed tank {bc(s)}. How does the pressure change?", q, [s, 1, 1 / F(s)], "Each hit is stronger, and the hits are more frequent: $P \\sim v^2$.")][w]()
@tpl("pb_krms", 3)
def _(R):
    a, b = R.choice([(4, 16), (4, 36), (4, 64), (2, 32), (4, 100), (16, 64), (16, 36), (36, 64), (16, 100), (4, 144), (16, 144), (36, 144), (2, 18), (2, 50), (2, 128), (8, 32)]); k = F(math.isqrt(a * b), a); v = R.choice([300, 400, 450, 500, 600, 800, 900, 1200, 1500, 1800]); u = v / k
    return an(R, f"The molecules of a gas with a molar mass of {a} g/mol have a typical speed of {v} m/s. What is the typical speed of the molecules of a gas with a molar mass of {b} g/mol at the same temperature?", u, [v * k, v * F(a, b), v], f"The average kinetic energy is the same: $v_2 = v_1\\sqrt{{\\frac{{M_1}}{{M_2}}}} = {v} \\cdot \\sqrt{{\\frac{{{a}}}{{{b}}}}} = {n_(u)}$.", MS) if ok(u) else None
deck("pb_kidea", 1, [
 ("What causes the pressure of a gas on the walls of its container?", "The molecules hit the walls", ["The molecules repel each other", "The weight of the gas", "The molecules stick to the walls"], "Every hit changes the momentum of a molecule, so it pushes the wall."),
 ("What does the temperature of a gas show?", "The average kinetic energy of its molecules", ["The total energy of all its molecules", "The number of its molecules", "The speed of its fastest molecule"], "$\\bar{K} = \\frac{3}{2}kT$."),
 ("Oxygen and hydrogen have the same temperature. Which statement is true?", "Their molecules have the same average kinetic energy", ["Their molecules have the same typical speed", "Oxygen molecules are faster on average", "Hydrogen molecules have more kinetic energy on average"], "The lighter hydrogen molecules are faster, but the average kinetic energy is the same."),
 ("Which assumption belongs to the model of an ideal gas?", "The molecules take up almost no space and do not attract each other", ["All the molecules have the same speed", "The molecules lose energy in every collision", "The molecules are at rest at room temperature"], "Collisions are elastic, and the speeds are different."),
 ("A gas becomes hotter. What happens to the graph of the distribution of its molecular speeds?", "The peak moves to higher speeds and becomes lower", ["The peak moves to lower speeds and becomes higher", "The whole graph moves up", "The graph does not change"], "The area under the graph stays the same, because the number of molecules is the same. So a wider graph is lower."),
 ("What is true about the speeds of the molecules in a gas at a constant temperature?", "They are different, but their distribution does not change", ["They are all equal", "They all slowly become smaller", "They all change together"], "Collisions change the speed of each molecule, but not the whole picture."),
 ("A gas in a closed rigid tank is heated. Why does the pressure grow?", "The molecules hit the walls harder and more often", ["There are more molecules", "The molecules become larger", "The molecules repel each other more"], "The number of molecules and the volume do not change, but the speed grows."),
 ("A gas is compressed slowly at a constant temperature. Why does the pressure grow?", "The molecules hit the walls more often", ["The molecules move faster", "Each molecule hits the walls harder", "The molecules become heavier"], "The temperature, and so the speed, is the same. The distance between the walls is smaller."),
 ("At what temperature would the average kinetic energy of the molecules of an ideal gas be zero?", "0 K", ["0 °C", "273 K", "$-100$ °C"], "$\\bar{K} = \\frac{3}{2}kT$ is zero only at absolute zero."),
 ("Two blocks at different temperatures touch each other. What happens in terms of molecules?", "Collisions carry energy from the hotter block to the colder one", ["Molecules move from the hotter block to the colder one", "Cold moves from the colder block to the hotter one", "Nothing happens without a gas between them"], "On average the faster molecules lose energy in collisions with slower ones, until the temperatures are equal."),
])

# ---- 1.2 ideal gas law ----
@tpl("pb_gN", 2)
def _(R):
    n, t, v = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([200, 250, 300, 400, 500]), R.choice([F(1, 200), F(1, 100), F(1, 50), F(1, 25), F(1, 10), F(1, 20)]); p = n * 10 ** 23 * F(138, 10 ** 25) * t / v / 1000; w = R.randrange(2)
    if not ok(p) or p < 10 or p > 2000: return None
    if w: return an(R, f"A tank of {n_(v)} m³ holds ${n} \\times 10^{{23}}$ molecules of a gas at {t} K. What is the pressure? Take $k = 1.38 \\times 10^{{-23}}$ J/K.", p, [p * F(3, 2), p / 10, p * 10], f"$P = \\frac{{NkT}}{{V}} = {n_(p * 1000)}$ Pa $= {n_(p)}$ kPa.", KPA)
    return an(R, f"A gas at {t} K and {n_(p)} kPa fills a tank of {n_(v)} m³. How many molecules are in it? Take $k = 1.38 \\times 10^{{-23}}$ J/K.", n * 10 ** 23, [F(n * 10 ** 23, 10), F(3 * n * 10 ** 23, 2), 2 * n * 10 ** 23], f"$N = \\frac{{PV}}{{kT}} = {n} \\times 10^{{23}}$.")
@tpl("pb_gratio", 2)
def _(R):
    a, b = R.choice([2, 3, 4, 5, 6, F(1, 2), F(1, 3), F(3, 2)]), R.choice([2, 3, 4, F(1, 2), F(3, 2), F(1, 3), 6]); w = R.randrange(3); e = "$\\frac{PV}{T}$ is constant for a fixed amount of gas."
    if F(a) == F(b) or F(a) * b == 1: return None
    if w == 0: return ratio(R, f"The pressure of an ideal gas {bc(a)}, and its absolute temperature {bc(b)}. How does its volume change?", F(b) / a, [F(a) * b, F(a) / b, b], e)
    if w == 1: return ratio(R, f"The pressure of an ideal gas {bc(a)}, and its volume {bc(b)}. How does its absolute temperature change?", F(a) * b, [F(a) / b, F(b) / a, a], e)
    return ratio(R, f"The volume of an ideal gas {bc(a)}, and its absolute temperature {bc(b)}. How does its pressure change?", F(b) / a, [F(a) * b, F(a) / b, a], e)
@tpl("pb_gbub", 3)
def _(R):
    h, v = R.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 90]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 20]); k = 1 + F(h, 10); w = R.randrange(2)
    if w: return an(R, f"An air bubble of {v} cm³ rises from a depth of {h} m to the surface of a lake at a constant temperature. What is its volume at the surface? The air pressure is 100 kPa, $g = 10$ m/s².", v * k, [v * F(h, 10) if h != 10 else 3 * v, v / k, v * (k + 1)], f"At the depth {h} m the pressure is $100 + {10 * h} = {100 + 10 * h}$ kPa. $V_2 = \\frac{{P_1V_1}}{{P_2}} = {n_(v * k)}$.", U("cm³"))
    u = v / k; return an(R, f"A balloon with {v} L of air is pulled from the surface of a lake to a depth of {h} m at a constant temperature. What is its volume there? The air pressure is 100 kPa, $g = 10$ m/s².", u, [v * k, v / F(h, 10) if h != 10 else v, v / (k + 1)], f"The pressure becomes $100 + {10 * h} = {100 + 10 * h}$ kPa. $V_2 = \\frac{{P_1V_1}}{{P_2}} = {n_(u)}$.", LT) if ok(u) else None
@tpl("pb_ggraph", 2)
def _(R):
    k = R.choice([F(1, 4), F(1, 2), F(1, 5), F(2, 5), F(3, 5), F(3, 10), F(1, 10)]); T0 = R.choice([200, 300, 400]); T1 = R.choice([500, 600, 700, 800, 900, 1000]); w = R.randrange(2); p0, p1 = k * T0, k * T1; g = plot((0, 500), (0, 300), lines=[[(0, 0), (500, 500 * k)]], dots=[(T0, p0)], xl="T, K", yl="P, kPa")
    if w: return an(R, f"The graph shows the pressure of a gas in a rigid closed tank. What is the pressure at {T1} K?", p1, [p0, p0 + T1 - T0, p1 - p0 if p1 - p0 != p0 else p1 * 2], f"The line goes through the origin, so $P \\sim T$. From the graph $P = {n_(p0)}$ kPa at {T0} K, and ${n_(p0)} \\cdot \\frac{{{T1}}}{{{T0}}} = {n_(p1)}$.", KPA, g=g)
    v = R.choice([F(831, 100000), F(1662, 100000), F(831, 10000), F(831, 20000)]); n = p0 * 1000 * v / (F(831, 100) * T0); return an(R, f"The graph shows the pressure of a gas in a rigid tank of {n_(v)} m³. How many moles of gas are in the tank? Take $R = 8.31$ J/(mol·K).", n, [n * 2, n / 2, n * 10], f"Take the point $T = {T0}$ K, $P = {n_(p0)}$ kPa: $n = \\frac{{PV}}{{RT}} = {n_(n)}$.", MOL, g=g) if ok(n) else None
deck("pb_gidea", 1, [
 ("Which graph is a straight line for a fixed amount of an ideal gas at a constant temperature?", "$P$ against $\\frac{1}{V}$", ["$P$ against $V$", "$P$ against $V^2$", "$V$ against $P$"], "$P = \\frac{nRT}{V}$."),
 ("A gas is heated from 20 °C to 40 °C at a constant pressure. What happens to its volume?", "It grows by about 7%", ["It doubles", "It grows by half", "It does not change"], "Use kelvins: $\\frac{313}{293} \\approx 1.07$."),
 ("Two equal rigid tanks hold helium and nitrogen at the same temperature and pressure. What is equal?", "The number of molecules", ["The mass of the gas", "The typical speed of the molecules", "The density of the gas"], "$N = \\frac{PV}{kT}$ does not depend on the kind of gas."),
 ("When does a real gas behave almost like an ideal one?", "At low pressure and high temperature", ["At high pressure and low temperature", "At high pressure and high temperature", "Close to the temperature at which it becomes liquid"], "Then the molecules are far apart and fast, so their size and attraction do not matter."),
 ("Some gas leaks out of a rigid tank at a constant temperature. Half of the molecules are left. What happens to the pressure?", "It becomes half as large", ["It does not change", "It becomes 4 times as small", "It doubles"], "$P = \\frac{NkT}{V}$."),
 ("On a graph of $P$ against $V$ there are two isotherms of the same gas. What is true about the one that is farther from the origin?", "It has the higher temperature", ["It has the lower temperature", "It has less gas", "It has the smaller product $PV$"], "$PV = nRT$: a greater product $PV$ means a higher temperature."),
 ("The line of $P$ against temperature in °C for a gas in a rigid tank is continued to the left. Where does it cross the temperature axis?", "At about $-273$ °C", ["At 0 °C", "At about $-100$ °C", "It never crosses it"], "The pressure of an ideal gas is zero at absolute zero."),
 ("A piston moves freely in a cylinder with gas. The gas is heated slowly. What stays constant?", "The pressure", ["The volume", "The internal energy", "The density"], "A free piston is in balance, so the pressure of the gas is set by the air outside and the weight of the piston."),
])

# ---- 1.3 heat transfer ----
MAT = [("glass", F(4, 5)), ("brick", F(3, 5)), ("wood", F(3, 25)), ("concrete", F(1)), ("foam", F(3, 100)), ("ice", F(2))]
@tpl("pb_hcond", 2)
def _(R):
    s, k = R.choice(MAT); a, dt, l = R.choice([1, 2, 3, 4, 5, 10, 12, 20]), R.choice([10, 15, 20, 25, 30, 40]), R.choice([F(1, 200), F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(1, 4)] if s != "glass" else [F(1, 250), F(1, 200), F(1, 100), F(1, 125)]); p = k * a * dt / l; w = R.randrange(3)
    if not ok(p) or p > 20000: return None
    if w == 0: return an(R, f"How much heat passes every second through a {s} plate with an area of {a} m² and a thickness of {n_(l * 100)} cm, if the temperatures of its sides differ by {dt} °C? The thermal conductivity is {n_(k)} W/(m·K).", p, [k * a * dt, p / 100, p * 2], f"$\\frac{{Q}}{{\\Delta t}} = \\frac{{kA\\Delta T}}{{L}} = \\frac{{{n_(k)} \\cdot {a} \\cdot {dt}}}{{{n_(l)}}} = {n_(p)}$.", J)
    if w == 1: return an(R, f"Heat passes at a rate of {n_(p)} W through a {s} plate with an area of {a} m² and a thickness of {n_(l * 100)} cm. What is the temperature difference between its sides? The thermal conductivity is {n_(k)} W/(m·K).", dt, [F(dt, 2), 2 * dt, 4 * dt], f"$\\Delta T = \\frac{{PL}}{{kA}} = \\frac{{{n_(p)} \\cdot {n_(l)}}}{{{n_(k)} \\cdot {a}}} = {dt}$.", KEL)
    x, y = R.choice([2, 3, 4, F(1, 2)]), R.choice([2, 3, 4, F(1, 2), F(1, 3)]); v = F(x) / y
    return ratio(R, f"The area of a {s} wall {bc(x)}, and its thickness {bc(y)}. How does the heat that passes through it every second change?", v, [F(x) * y, 1 / v, x], "$\\frac{Q}{\\Delta t} = \\frac{kA\\Delta T}{L}$.") if v != 1 else None
@tpl("pb_hgraph", 2)
def _(R):
    p, m, t, d = R.choice([50, 100, 200, 300, 400, 500, 1000]), R.choice([F(1, 5), F(1, 2), 1, 2, 4, 5]), R.choice([100, 200, 300, 400, 500, 600]), R.choice([10, 20, 25, 30, 40, 50]); c = F(p * t) / (m * d); T0 = R.choice([0, 10, 20])
    if not ok(c) or not 120 <= c <= 4500: return None
    return an(R, f"A heater with a power of {p} W warms {n_(m)} kg of a substance without losses. The graph shows its temperature. What is its specific heat?", c, [F(p * t) / (m * (d + T0)) if T0 and ok(F(p * t) / (m * (d + T0))) else 2 * c, c * m if m != 1 else c / 2, F(p * t, d) / 10], f"In {t} s the temperature grows by {d} °C: $c = \\frac{{Pt}}{{m\\Delta T}} = \\frac{{{p} \\cdot {t}}}{{{n_(m)} \\cdot {d}}} = {n_(c)}$.", U("J/(kg·°C)"), g=plot((0, t), (0, 80), lines=[[(0, T0), (t, T0 + d)]], dots=[(t, T0 + d)], xl="t, s", yl="T, °C"))
@tpl("pb_hmetal", 3)
def _(R):
    mw, dt, mm, th, tw = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2)]), R.choice([2, 4, 5, 8, 10, 20]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), F(2, 5), 1]), R.choice([100, 80, 90, 120]), R.choice([10, 20, 15]); c = mw * 4200 * dt / (mm * (th - tw - dt))
    if not ok(c) or not 100 <= c <= 1000: return None
    return an(R, f"A {n_(mm)} kg piece of metal at {th} °C is put into {n_(mw)} kg of water at {tw} °C. The final temperature is {tw + dt} °C. What is the specific heat of the metal? For water it is 4200 J/(kg·°C). Ignore losses.", c, [c * 2, c / 2, mw * 4200 * dt / (mm * th)], f"The metal gives the heat that the water takes: $c \\cdot {n_(mm)} \\cdot {th - tw - dt} = 4200 \\cdot {n_(mw)} \\cdot {dt}$, $c = {n_(c)}$.", U("J/(kg·°C)"))
deck("pb_hidea", 1, [
 ("How does the energy of the Sun get to the Earth?", "By radiation", ["By conduction", "By convection", "By moving air"], "There is no substance between them, and only radiation needs none."),
 ("Warm air rises from a heater to the ceiling. What kind of heat transfer is it?", "Convection", ["Conduction", "Radiation", "Insulation"], "The warm substance itself moves."),
 ("A metal spoon in hot tea becomes hot at the other end. What kind of heat transfer is it?", "Conduction", ["Convection", "Radiation", "Evaporation"], "Energy goes from particle to particle, but the metal does not move."),
 ("A metal handle and a wooden door are at the same room temperature. Why does the metal feel colder?", "It takes heat from the hand faster", ["Its temperature is lower", "It has more thermal energy", "It gives cold to the hand"], "Metal has a high thermal conductivity. The hand feels how fast it loses heat."),
 ("Two objects are in thermal equilibrium. What is equal?", "Their temperatures", ["Their thermal energies", "Their specific heats", "The heat they got"], "Without a temperature difference no heat flows."),
 ("Why does a thermos have an empty space between its walls?", "It stops conduction and convection", ["It stops radiation", "It makes the thermos lighter", "It stores heat"], "Both need a substance. Shiny walls reduce radiation."),
 ("Ice at 0 °C melts in a warm room. What happens to its temperature while it melts?", "It stays at 0 °C", ["It slowly grows", "It falls", "It jumps to room temperature"], "All the heat goes into breaking the bonds of the crystal."),
 ("Equal masses of water and copper get the same heat. Why does the copper become much hotter?", "Its specific heat is smaller", ["Its density is greater", "It conducts heat better", "It loses less heat"], "$\\Delta T = \\frac{Q}{mc}$."),
 ("In which direction does heat flow by itself?", "From the higher temperature to the lower one", ["From the larger object to the smaller one", "From the object with more energy to the one with less", "From the denser object to the less dense one"], "Only the temperatures matter, not the amount of energy."),
 ("Two rods of the same metal have the same length. Rod A is twice as thick in diameter as rod B. Which one conducts more heat at the same temperature difference?", "Rod A, 4 times as much", ["Rod A, 2 times as much", "Rod B, 2 times as much", "Both the same"], "The area of the cross-section is proportional to the square of the diameter."),
])

# ---- 1.4 first law ----
@tpl("pb_fcyc", 3)
def _(R):
    p1, p2, v1, v2 = R.choice([1, 2, 3, 4]), R.choice([3, 4, 5, 6, 8]), R.choice([1, 2, 3]), R.choice([4, 5, 6, 8]); cw = R.random() < .6
    if p2 <= p1: return None
    w = (p2 - p1) * (v2 - v1) * 100; c = [(v1, p1), (v1, p2), (v2, p2), (v2, p1), (v1, p1)]; S = f"A gas goes around the cycle on the graph {'clockwise' if cw else 'counterclockwise'}. "; g = plot((0, 10), (0, 10), lines=[c], xl="V, L", yl="P, 100 kPa")
    return an(R, S + ("What work does the gas do in one cycle?" if cw else "How much heat does the gas give away in total in one cycle (net)?"), w, [p2 * (v2 - v1) * 100, p2 * v2 * 100, p1 * (v2 - v1) * 100], f"The net work is the area inside the cycle: ${(p2 - p1) * 100}$ kPa $\\cdot {v2 - v1}$ L $= {w}$ J. " + ("Clockwise, the gas does positive work." if cw else "Counterclockwise, work is done **on** the gas. The internal energy returns to the start, so the same amount leaves as heat."), J, g=g)
@tpl("pb_fiso", 2)
def _(R):
    n, t, w = R.choice([1, 2, 3, 4, 5]), R.choice([10, 20, 40, 50, 100, 200]), R.randrange(3); r = n * F(83, 10) * t; S = f"{n} mol of helium (a gas of single atoms) is heated by {t} K at a constant "; T_ = " Take $R = 8.3$ J/(mol·K)."
    if w == 0: return an(R, S + "volume. How much heat does it take?" + T_, F(3, 2) * r, [r, F(5, 2) * r, 2 * r], f"The gas does no work, so $Q = \\Delta U = \\frac{{3}}{{2}}nR\\Delta T = {n_(F(3, 2) * r)}$.", J)
    if w == 1: return an(R, S + "pressure. What work does it do?" + T_, r, [F(3, 2) * r, F(5, 2) * r, r / 2], f"$W = P\\Delta V = nR\\Delta T = {n_(r)}$.", J)
    return an(R, S + "pressure. How much heat does it take?" + T_, F(5, 2) * r, [r, F(3, 2) * r, 3 * r], f"$Q = \\Delta U + W = \\frac{{3}}{{2}}nR\\Delta T + nR\\Delta T = \\frac{{5}}{{2}}nR\\Delta T = {n_(F(5, 2) * r)}$.", J)
@tpl("pb_fdu", 2)
def _(R):
    p, v1, v2, q = R.choice([100, 150, 200, 300, 400, 500]), R.choice([1, 2, 3, 4, 5]), R.choice([2, 4, 5, 6, 8, 10]), R.choice([200, 300, 500, 600, 800, 1000, 1500, 2000]); W_ = p * (v2 - v1)
    if W_ <= 0 or q <= W_: return None
    return an(R, f"A gas takes {q} J of heat and expands from {v1} L to {v2} L at a constant pressure of {p} kPa. How does its internal energy change?", q - W_, [q + W_, W_, q], f"The gas does the work $P\\Delta V = {p} \\cdot {v2 - v1} = {W_}$ J. $\\Delta U = Q - W = {q} - {W_} = {q - W_}$: it grows.", J)
@tpl("pb_fcool", 2)
def _(R):
    q1, e = R.choice([200, 400, 500, 600, 800, 1000, 1200, 2000, 5000]), R.choice([10, 20, 25, 30, 40, 50, 60]); w = F(q1 * e, 100); k = R.randrange(3); q2 = q1 - w
    if k == 0: return an(R, f"An engine takes {q1} J of heat in every cycle and has an efficiency of {e}%. How much heat does it give to the surroundings in a cycle?", q2, [w, q1 + w, q1], f"Work: ${q1} \\cdot {n_(F(e, 100))} = {n_(w)}$ J. The rest, ${n_(q2)}$ J, leaves as heat.", J)
    if k == 1: return an(R, f"In every cycle an engine takes {q1} J of heat and gives {n_(q2)} J of heat to the surroundings. What is its efficiency?", e, [100 - e, F(w * 100, q2), F(e, 2)], f"$\\frac{{W}}{{Q_1}} = \\frac{{{q1} - {n_(q2)}}}{{{q1}}} = {n_(F(e, 100))}$.", PCT)
    return an(R, f"An engine with an efficiency of {e}% does {n_(w)} J of work in a cycle. How much heat does it take in a cycle?", q1, [w * F(e, 100), w * 2, q2], f"$Q_1 = \\frac{{W}}{{{n_(F(e, 100))}}} = {q1}$.", J)
deck("pb_fidea", 1, [
 ("A gas expands at a constant temperature. Which statement is true?", "All the heat it takes turns into work", ["It takes no heat", "Its internal energy grows", "It does no work"], "The internal energy of an ideal gas depends only on the temperature, so $\\Delta U = 0$ and $Q = W$."),
 ("A gas expands quickly and takes no heat. What happens to its temperature?", "It falls", ["It grows", "It does not change", "It depends on the kind of gas"], "$\\Delta U = -W$: the gas does work with its own internal energy."),
 ("A gas in a rigid tank is heated. Which statement is true?", "All the heat goes into the internal energy", ["All the heat turns into work", "The internal energy does not change", "The gas does positive work"], "The volume is constant, so the work is zero."),
 ("You quickly pump a bicycle tire, and the pump becomes hot. Why?", "Work is done on the air, and there is no time to lose heat", ["The air takes heat from the room", "The air expands", "The number of molecules grows"], "It is almost an adiabatic compression: $\\Delta U$ equals the work done on the gas."),
 ("A gas returns to its first state after a cycle. What is the change of its internal energy?", "Zero", ["Equal to the heat", "Equal to the work", "Positive for a clockwise cycle"], "The internal energy depends only on the state."),
 ("The gas goes from state A to state B along two different paths. What is the same for both?", "The change of the internal energy", ["The work of the gas", "The heat", "The greatest pressure"], "Work and heat depend on the path."),
 ("On a graph of $P$ against $V$, what is the area under the line of a process?", "The work of the gas", ["The heat", "The change of the internal energy", "The change of the temperature"], "$W = P\\Delta V$ for every small step."),
 ("Two gases expand from the same state to the same volume: gas A at a constant temperature, gas B without heat. Which one does more work?", "Gas A", ["Gas B", "Both the same", "It depends on the kind of gas"], "The adiabatic curve falls faster, so the area under it is smaller."),
 ("A gas takes 300 J of heat and does 300 J of work. What happened to its temperature?", "It did not change", ["It grew", "It fell", "It doubled"], "$\\Delta U = 300 - 300 = 0$."),
 ("Can an engine turn all the heat from a hot source into work in a cycle?", "No, a part of the heat always goes to a colder place", ["Yes, if there is no friction", "Yes, if the gas is ideal", "Yes, if the source is hot enough"], "This is the second law of thermodynamics."),
])

# ---- 1.5 entropy ----
@tpl("pb_ecalc", 1)
def _(R):
    t, s, w = R.choice([200, 250, 273, 300, 350, 373, 400, 500, 600]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 20, 40]), R.randrange(3); q = t * s; o = R.choice(["A large lake", "The air of a big room", "A large metal block", "A heat reservoir"])
    if not ok(q, 4): return None
    if w == 0: return an(R, f"{o} at a constant temperature of {t} K takes {q} J of heat. By how much does its entropy grow?", s, [2 * s, F(s, 2), F(t, q) if ok(F(t, q)) else 4 * s], f"$\\Delta S = \\frac{{Q}}{{T}} = \\frac{{{q}}}{{{t}}} = {s}$.", JK)
    if w == 1: return an(R, f"The entropy of an object at a constant temperature of {t} K grows by {s} J/K. How much heat did it take?", q, [F(q, 2), 2 * q, t + s], f"$Q = T\\Delta S = {t} \\cdot {s} = {q}$.", J)
    return mc(f"{o} at a constant temperature of {t} K gives away {q} J of heat. How does its entropy change?", f"It falls by ${s}$ J/K", [f"It grows by ${s}$ J/K", f"It falls by ${n_(2 * s)}$ J/K", "It does not change"], f"$\\Delta S = \\frac{{Q}}{{T}} = \\frac{{-{q}}}{{{t}}} = -{s}$ J/K. The entropy of one object can fall, if it grows even more somewhere else.")
@tpl("pb_etwo", 2)
def _(R):
    a, b = R.choice([(600, 300), (400, 200), (500, 250), (400, 300), (600, 400), (500, 300), (600, 200), (800, 400), (1000, 250), (500, 200), (300, 250), (400, 250), (1200, 300), (750, 300)]); q = R.choice([600, 1200, 1500, 2000, 3000, 4000, 6000, 9000, 12000]); h, c = F(q, a), F(q, b)
    if not (ok(h) and ok(c) and ok(c - h)): return None
    return an(R, f"{q} J of heat flows from a large body at {a} K to a large body at {b} K. By how much does the total entropy grow?", c - h, [c + h, c, h], f"The hot body loses $\\frac{{{q}}}{{{a}}} = {n_(h)}$ J/K, the cold one gets $\\frac{{{q}}}{{{b}}} = {n_(c)}$ J/K. Together: $+{n_(c - h)}$ J/K.", JK)
@tpl("pb_emax", 2)
def _(R):
    h, c = R.choice([(400, 300), (500, 300), (600, 300), (750, 300), (1000, 300), (500, 400), (800, 400), (600, 450), (400, 280), (500, 350), (1200, 300)]); q = R.choice([100, 200, 400, 500, 800, 1000, 2000, 5000]); e = 1 - F(c, h); w = R.randrange(2)
    if w: return an(R, f"An engine works between {h} K and {c} K and takes {q} J of heat from the hot source in a cycle. What is the greatest work that it can do in a cycle?", q * e, [q * F(c, h), q, q * e / 2], f"The greatest efficiency is $1 - \\frac{{T_c}}{{T_h}} = 1 - \\frac{{{c}}}{{{h}}} = {n_(e)}$. $W = {n_(e)} \\cdot {q} = {n_(q * e)}$.", J) if ok(q * e) else None
    x = R.choice([5, 10, 15, 20]); claim = int(e * 100) + R.choice([x, -x])
    if claim <= 0 or claim == e * 100 or claim >= 100: return None
    bad = claim > e * 100; return fixed(f"An inventor says that an engine works between {h} K and {c} K with an efficiency of {claim}%. Is it possible?", ["Yes, the greatest possible efficiency is higher", "No, the greatest possible efficiency is lower", "Yes, any efficiency below 100% is possible", "No, real engines have an efficiency below 10%"], 1 if bad else 0, f"The limit is $1 - \\frac{{{c}}}{{{h}}} = {n_(e)}$, or {n_(e * 100)}%.")
UPS = ["Ice melts", "Water evaporates from a glass", "Salt dissolves in water", "Gas expands into an empty tank", "Perfume spreads in a room", "Wax melts", "Dry ice turns into gas", "Two different gases mix"]
DNS = ["Water freezes", "Steam turns into liquid water", "A gas is compressed at a constant temperature", "A hot metal block cools down", "Dew forms on the grass", "Salt crystals grow from a solution that cools down", "Frost forms on a window"]
@tpl("pb_ewhich", 1)
def _(R):
    up = R.random() < .5; a, b = (UPS, DNS) if up else (DNS, UPS); return mc(f"In which process does the entropy of the named substance {'grow' if up else 'fall'}?", R.choice(a), R.sample(b, 3), "Entropy grows when the particles get more freedom: from solid to liquid to gas, in mixing, in expansion and in heating. It falls in the opposite processes.")
@tpl("pb_eprob", 2)
def _(R):
    n, w = R.choice([2, 3, 4, 5, 6, 7, 8, 10]), R.randrange(3)
    if w == 0: return mc(f"{n} molecules move freely in a box. What is the probability that all of them are in the left half at a given moment?", d(F(1, 2 ** n)), [d(F(1, 2 * n)) if 2 * n != 2 ** n else d(F(1, 2)), d(F(1, n * n)) if n * n != 2 ** n else d(F(1, 3)), d(F(1, 2 ** (n - 1)))], f"Each molecule is in the left half with the probability $\\frac{{1}}{{2}}$, so for {n} of them it is $\\left(\\frac{{1}}{{2}}\\right)^{{{n}}}$. For $10^{{23}}$ molecules it practically never happens.")
    if w == 1: k = R.randint(1, n - 1); v = math.comb(n, k); return mc(f"{n} different molecules are in a box with two halves. In how many ways can exactly {k} of them be in the left half?", d(v), [d(x) for x in rep(v, n * k, 2 ** n, v + n, n + k, 2 * v, v + 1)][:3], f"$\\frac{{{n}!}}{{{k}!\\,{n - k}!}} = {v}$. The state with more ways is more probable, and it has a greater entropy.")
    return mc(f"{n} different molecules are in a box with two halves. How many different ways are there to place them in the halves?", d(2 ** n), [d(x) for x in rep(2 ** n, 2 * n, n * n, 2 ** (n - 1), 2 ** n - 1, 2 ** (n + 1))][:3], f"There are 2 possibilities for every molecule: $2^{{{n}}} = {2 ** n}$.")
deck("pb_eidea", 1, [
 ("What does the second law of thermodynamics say about an isolated system?", "Its entropy never falls", ["Its energy falls with time", "Its entropy is constant in every process", "Its temperature grows with time"], "In a real process the entropy grows. In an ideal reversible one it is constant."),
 ("Why does a broken cup never become whole by itself?", "It would need a fall of the total entropy", ["It would break the law of conservation of energy", "It would break the law of conservation of momentum", "Its mass became smaller"], "Energy allows it, but the ordered state is extremely improbable."),
 ("A refrigerator makes its inside colder, so the entropy there falls. Does it break the second law?", "No, the entropy of the room grows even more", ["Yes, but only for a short time", "Yes, electric energy allows it", "No, the entropy inside does not change"], "The law is about the total entropy of an isolated system. The refrigerator warms the room."),
 ("Which process does **not** break the first law but breaks the second?", "Heat flows by itself from cold water to a hot stone", ["A machine gives more energy than it takes", "A ball falls and speeds up", "Ice melts in warm water"], "The energy is conserved, but the total entropy would fall."),
 ("In which state is the entropy of 1 kg of water the greatest?", "Steam at 100 °C", ["Ice at 0 °C", "Water at 0 °C", "Water at 100 °C"], "The molecules of a gas have the most freedom."),
 ("What is the change of the total entropy in a reversible process in an isolated system?", "Zero", ["Positive", "Negative", "It depends on the temperature"], "Real processes only come close to this limit."),
 ("The gas in an engine returns to its first state after a cycle. What is the change of the entropy of the gas in the cycle?", "Zero", ["Positive", "Negative", "Equal to the work divided by the temperature"], "Entropy depends only on the state. The entropy of the surroundings grows."),
 ("What is the “arrow of time” in thermodynamics?", "The direction in which the total entropy grows", ["The direction in which the energy falls", "The direction from hot to cold objects in space", "The direction in which the pressure falls"], "A film with a falling entropy looks as if it is played backward."),
 ("A hot stone falls into a cold lake. What happens to the entropy of the lake and the stone together?", "It grows", ["It falls", "It does not change", "First it grows, then it falls to the old value"], "The lake is colder, so it gains more entropy than the stone loses."),
 ("How can you make the efficiency limit of a heat engine higher?", "Make the hot source hotter or the cold one colder", ["Use more gas", "Make the engine larger", "Use a heavier gas"], "$e_{max} = 1 - \\frac{T_c}{T_h}$."),
])

# ---- 2.1 Coulomb's law ----
@tpl("pb_cthree", 3)
def _(R):
    q0, q1, q2, r1, r2 = R.choice([1, 2, 3, 4, 5]), R.randint(1, 9), R.randint(1, 9), R.choice([1, 2, 3]), R.choice([1, 2, 3]); u = R.choice([1, F(1, 10)]); same = R.random() < .5; k = F(9, 1000) / (u * u); f1, f2 = k * q0 * q1 / F(r1 * r1), k * q0 * q2 / F(r2 * r2); v = abs(f1 - f2) if same else f1 + f2
    if v == 0 or not (ok(v) and ok(f1) and ok(f2)): return None
    return an(R, f"Three charges lie on a line: $+{q1}$ μC, then $+{q0}$ μC at {n_(r1 * u)} m from it, then ${'+' if same else '-'}{q2}$ μC at {n_(r2 * u)} m from the second one. What is the net force on the middle charge?" + K9, v, [f1 + f2 if same else abs(f1 - f2), f1, f2], f"$F_1 = {n_(f1)}$ N, $F_2 = {n_(f2)}$ N. " + ("Both outer charges push the middle one, in opposite directions: subtract." if same else "One charge pushes and the other pulls, in the same direction: add.") + f" ${n_(v)}$ N.", N)
@tpl("pb_cperp", 2)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25)]); u, un = R.choice([(1, "N"), (1, "mN"), (F(1, 10), "N"), (1, "μN"), (10, "μN")]); q = R.choice(["positive", "negative"]); return an(R, f"A charge at the corner of a right angle feels a force of {n_(a * u)} {un} from a charge on one side of the angle and {n_(b * u)} {un} from a charge on the other side. What is the net force? All three charges are {q}.", c * u, [(a + b) * u, abs(a - b) * u, b * u], f"The two forces are perpendicular: $\\sqrt{{{n_(a * u)}^2 + {n_(b * u)}^2}} = {n_(c * u)}$.", U(un))
deck("pb_cidea", 1, [
 ("A charged balloon sticks to a neutral wall. Why?", "The charges in the wall shift a little, and the closer opposite charges attract more", ["The wall gets a charge of the same sign", "The balloon becomes neutral", "Gravity between them grows"], "This is polarization. The total charge of the wall stays zero."),
 ("A neutral metal ball touches a negative one and then moves away. How did it get its charge?", "Electrons moved to it", ["Protons moved to it", "Electrons moved from it", "New electrons appeared"], "In metals only electrons move."),
 ("What is the smallest charge that an object can have?", "$1.6 \\times 10^{-19}$ C", ["1 C", "$1.6 \\times 10^{-6}$ C", "There is no smallest charge"], "Every charge is a whole number of elementary charges."),
 ("Charge A is 4 times as large as charge B. How do the forces between them compare?", "A acts on B with the same force as B on A", ["A acts on B with a force 4 times as large", "B acts on A with a force 4 times as large", "A acts on B with a force 16 times as large"], "Newton's third law."),
 ("How do electric and gravitational forces between two protons compare?", "The electric force is much greater", ["The gravitational force is much greater", "They are almost equal", "It depends on the distance"], "Both fall as $\\frac{1}{r^2}$, so their ratio is the same at every distance, about $10^{36}$."),
 ("An isolated system has the total charge $+5$ nC. What can happen?", "Charge can move between its parts, but the total stays $+5$ nC", ["The total can fall to zero by itself", "The total grows if the parts rub each other", "The total changes sign when the parts touch"], "Charge is conserved."),
 ("A positive rod comes close to a metal ball, but does not touch it. The far side of the ball is connected to the ground for a moment. What charge is left on the ball after the rod is taken away?", "Negative", ["Positive", "Zero", "It depends on the size of the ball"], "The rod attracts electrons from the ground to the ball. This is charging by induction."),
 ("Two light balls on strings attract each other. What can you say for sure?", "At least one of them is charged", ["Both are charged with opposite signs", "Both are charged with the same sign", "Both are neutral"], "A charged ball also attracts a neutral one."),
])

# ---- 2.2 fields ----
@tpl("pb_fzero", 3)
def _(R):
    k, d_, q, same = R.choice([2, 3, 4, 5]), R.choice([3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 40, 60]), R.choice([1, 2, 3]), R.random() < .5; x = F(d_, k + 1) if same else F(d_, k - 1)
    if not ok(x): return None
    return an(R, f"Point charges $+{q}$ nC and ${'+' if same else '-'}{q * k * k}$ nC are {d_} cm apart. At what distance from the charge $+{q}$ nC on the line through them is the electric field zero?", x, [F(d_, k * k + 1) if same else F(d_, k + 1), d_ - x if same else d_ + x, F(d_, 2)], f"The distances are in the ratio $\\sqrt{{{k * k}}} = {k}$. " + (f"The charges have the same sign, so the point is between them: $x + {k}x = {d_}$." if same else f"The signs are different, so the point is outside, next to the smaller charge: ${k}x = x + {d_}$.") + f" $x = {n_(x)}$.", CM)
@tpl("pb_facc", 2)
def _(R):
    q, E, m = R.choice([1, 2, 3, 4, 5, 8]), R.choice([100, 200, 500, 1000, 2000, 5000, 10000]), R.choice([1, 2, 4, 5, 10, 20]); a = F(q * E, 1000 * m); w = R.randrange(2); t = R.choice([1, 2, 3, 4, 5])
    if not ok(a): return None
    if w: return an(R, f"A particle with a mass of {m} g and a charge of {q} μC starts from rest in a uniform electric field of {E} V/m. Ignore gravity. What is its acceleration?", a, [a * 1000 if a < 1 else a / 1000, F(E * m, 1000 * q) if ok(F(E * m, 1000 * q)) else 2 * a, a / 2], f"$a = \\frac{{qE}}{{m}} = \\frac{{{q} \\times 10^{{-6}} \\cdot {E}}}{{{n_(F(m, 1000))}}} = {n_(a)}$.", MS2)
    return an(R, f"A particle with a mass of {m} g and a charge of {q} μC starts from rest in a uniform electric field of {E} V/m. Ignore gravity. What is its speed after {t} s?", a * t, [a if t > 1 else 2 * a, a * t * t / 2 if t != 2 else a * 3, a * t / 2], f"$a = \\frac{{qE}}{{m}} = {n_(a)}$ m/s², $v = at = {n_(a * t)}$.", MS)
@tpl("pb_fsum", 2)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)]); u = R.choice([1, 10, 100]); w = R.randrange(3); a, b, c = a * u, b * u, c * u; S = f"At a point one charge creates a field of {a} V/m and another one {b} V/m. "
    if w == 0: return an(R, S + "The two fields are perpendicular. What is the strength of the total field?", c, [a + b, b - a, b], f"$E = \\sqrt{{{a}^2 + {b}^2}} = {c}$.", VM)
    return an(R, S + f"The two fields point in {'the same direction' if w == 1 else 'opposite directions'}. What is the strength of the total field?", a + b if w == 1 else b - a, [c, b - a if w == 1 else a + b, a], f"Fields add like vectors: ${b} {'+' if w == 1 else '-'} {a} = {a + b if w == 1 else b - a}$.", VM)
deck("pb_eldeck", 1, [
 ("In which direction does the electric field of a positive point charge point?", "Away from the charge", ["Toward the charge", "Around the charge in circles", "It has no direction"], "The field shows the force on a positive test charge."),
 ("An electron is released from rest in an electric field. How does it move?", "Against the field", ["Along the field", "Perpendicular to the field", "It stays at rest"], "The charge is negative, so $\\vec{F} = q\\vec{E}$ points against $\\vec{E}$."),
 ("Where on a picture of field lines is the field stronger?", "Where the lines are closer together", ["Where the lines are longer", "Where the lines are straight", "Where the lines are farther apart"], "The density of the lines shows the strength."),
 ("What is the electric field inside a charged conductor in equilibrium?", "Zero", ["The same as at its surface", "The greatest in the center", "It depends on the sign of the charge"], "Otherwise the free electrons would move."),
 ("Where is the extra charge of a metal ball in equilibrium?", "On its outer surface", ["In its center", "Evenly in its volume", "Only at its lowest point"], "Equal charges repel each other and move as far apart as they can."),
 ("Can two electric field lines cross?", "No, the field has only one direction at every point", ["Yes, if there are two charges", "Yes, between charges of the same sign", "Yes, near a conductor"], "At a crossing the force would have two directions."),
 ("What is the field between two large parallel plates with opposite charges, far from the edges?", "Almost uniform", ["Zero", "Stronger near the positive plate", "Stronger in the middle"], "The field lines are parallel and evenly spaced."),
 ("The test charge at a point becomes twice as large. What happens to the field of the other charges at this point?", "It does not change", ["It doubles", "It becomes half as strong", "It changes its direction"], "$\\vec{E} = \\frac{\\vec{F}}{q}$: the force doubles too, so the ratio is the same."),
 ("Halfway between two equal positive charges, what is the electric field?", "Zero", ["Twice the field of one charge", "Directed to the left charge", "The strongest on the line"], "The two fields are equal and point in opposite directions."),
])

# ---- 2.3 potential ----
@tpl("pb_vpoint", 1)
def _(R):
    q, r, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 20, 50]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), F(3, 5), 1, 2, 3]), R.randrange(2); v = 9 * q / F(r)
    if not ok(v): return None
    if w: return an(R, f"What is the electric potential at {n_(r)} m from a point charge of {q} nC? It is zero at infinity." + K9, v, [v / r if r != 1 else 2 * v, v * r if r != 1 else v / 2, 9 * q / 10], f"$V = \\frac{{kq}}{{r}} = \\frac{{9 \\times 10^9 \\cdot {q} \\times 10^{{-9}}}}{{{n_(r)}}} = {n_(v)}$. It falls as $\\frac{{1}}{{r}}$, not as $\\frac{{1}}{{r^2}}$.", V_)
    return an(R, f"The electric potential at {n_(r)} m from a point charge is {n_(v)} V (it is zero at infinity). What is the charge?" + K9, q, [q / r if r != 1 else 2 * q, q * r if r != 1 else F(q, 2), 3 * q], f"$q = \\frac{{Vr}}{{k}} = {q}$ nC.", NC_)
@tpl("pb_vtwo", 2)
def _(R):
    a, b, r1, r2 = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([-6, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), 1]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), 1]); v1, v2 = 9 * a / r1, 9 * b / r2; v = v1 + v2
    if v <= 0 or not (ok(v) and ok(v1) and ok(v2)): return None
    return an(R, f"A point is {n_(r1)} m from a charge of $+{a}$ nC and {n_(r2)} m from a charge of ${b:+d}$ nC. What is the electric potential at the point? It is zero at infinity." + K9, v, [abs(v1 - v2), v1, abs(v2)], f"Potentials add as numbers, with their signs: ${n_(v1)} {'+' if b > 0 else '-'} {n_(abs(v2))} = {n_(v)}$.", V_)
@tpl("pb_vunif", 1)
def _(R):
    V0, dd, w = R.choice([6, 9, 12, 24, 50, 100, 120, 200, 300, 500, 1000, 1500]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 20]), R.randrange(3); E = F(1000 * V0, dd)
    if not ok(E): return None
    if w == 0: return an(R, f"The voltage between two parallel plates is {V0} V, and the distance between them is {dd} mm. What is the electric field between them?", E, [F(V0, dd) if ok(F(V0, dd)) else 2 * E, V0 * dd, E / 10], f"$E = \\frac{{V}}{{d}} = \\frac{{{V0}}}{{{n_(F(dd, 1000))}}} = {n_(E)}$.", VM)
    if w == 1: return an(R, f"The electric field between two parallel plates {dd} mm apart is ${n_(E)}$ V/m. What is the voltage between them?", V0, [E * dd if E < 3000 else 10 * V0, F(V0, 2), 2 * V0], f"$V = Ed = {n_(E)} \\cdot {n_(F(dd, 1000))} = {V0}$.", V_)
    return an(R, f"Two parallel plates are {dd} mm apart with a voltage of {V0} V. What force acts on a charge of 1 μC between them?", E / 10 ** 6, [E / 10 ** 9, F(V0, 10 ** 6), E / 10 ** 5], f"$E = \\frac{{V}}{{d}} = {n_(E)}$ V/m, $F = qE = {n_(E / 10 ** 6)}$.", N)
@tpl("pb_vspeed", 3)
def _(R):
    q, V0, m = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([100, 200, 250, 400, 500, 1000, 2000, 4000, 5000]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]); v2 = F(2 * q * V0, m); r = math.isqrt(int(v2))
    if r * r != v2: return None
    w = R.randrange(2)
    if w: return an(R, f"A particle with a mass of {m} mg and a charge of {q} μC starts from rest and passes a voltage of {V0} V. What is its speed?", r, [v2, F(r, 2), 2 * r], f"$qV = \\frac{{mv^2}}{{2}}$, $v = \\sqrt{{\\frac{{2qV}}{{m}}}} = \\sqrt{{\\frac{{2 \\cdot {q} \\times 10^{{-6}} \\cdot {V0}}}{{{m} \\times 10^{{-6}}}}}} = {r}$.", MS)
    return an(R, f"A particle with a mass of {m} mg and a charge of {q} μC gets a speed of {r} m/s from rest. What voltage did it pass?", V0, [2 * V0, F(V0, 2), 4 * V0], f"$V = \\frac{{mv^2}}{{2q}} = \\frac{{{m} \\cdot {r * r}}}{{2 \\cdot {q}}} = {V0}$.", V_)
@tpl("pb_venergy", 2)
def _(R):
    a, b, r, w = R.randint(1, 8), R.randint(1, 8), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), 1, 2]), R.randrange(2); u = F(9, 1000) * a * b / r
    if not ok(u): return None
    if w: return an(R, f"Two point charges of {a} μC and {b} μC are {n_(r)} m apart. What is their electric potential energy? It is zero at infinity." + K9, u, [u / r if r != 1 else 2 * u, u * r if r != 1 else u / 2, u * 10], f"$U = \\frac{{kq_1q_2}}{{r}} = {n_(u)}$.", J)
    return an(R, f"Two point charges of {a} μC and {b} μC are held {n_(r)} m apart. One of them is released and flies far away. What kinetic energy does it get?" + K9, u, [u / r if r != 1 else 2 * u, u / 2, u * 10], f"All the potential energy turns into kinetic energy: $\\frac{{kq_1q_2}}{{r}} = {n_(u)}$.", J)
@tpl("pb_vcorn", 2)
def _(R):
    n, q, r = R.choice([3, 4, 6]), R.choice([1, 2, 3, 4, 5, 10]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), F(3, 5), 1]); v = 9 * n * q / r; sh = {3: "an equilateral triangle", 4: "a square", 6: "a regular hexagon"}[n]
    if not ok(v): return None
    return an(R, f"Equal charges of $+{q}$ nC are at all the corners of {sh}. Every corner is {n_(r)} m from the center. What is the potential in the center? It is zero at infinity." + K9, v, [v / n, v / r if r != 1 else 2 * v, v * 2], f"Potentials add as numbers: ${n} \\cdot \\frac{{kq}}{{r}} = {n} \\cdot {n_(v / n)} = {n_(v)}$. (The electric field in the center is zero, but the potential is not.)", V_)
deck("pb_videa", 1, [
 ("What is true about all the points of an equipotential line?", "No work is needed to move a charge along it", ["The electric field is zero there", "The electric field points along it", "The charge density is the same there"], "$W = q\\Delta V = 0$."),
 ("How are field lines and equipotential lines directed to each other?", "They are perpendicular", ["They are parallel", "They meet at 45°", "It depends on the charge"], "The field has no component along an equipotential line."),
 ("In which direction does the potential fall the fastest?", "Along the electric field", ["Against the electric field", "Perpendicular to the electric field", "Along the equipotential line"], "$E = -\\frac{\\Delta V}{\\Delta r}$."),
 ("An electron is released from rest. Toward what potential does it move?", "Toward the higher one", ["Toward the lower one", "Along an equipotential line", "It does not move"], "Its charge is negative, so its potential energy $qV$ falls when $V$ grows."),
 ("Halfway between charges $+q$ and $-q$, what is true?", "The potential is zero, but the field is not", ["The field is zero, but the potential is not", "Both are zero", "Neither is zero"], "The potentials cancel. The two fields point in the same direction and add."),
 ("Halfway between two equal charges $+q$, what is true?", "The field is zero, but the potential is not", ["The potential is zero, but the field is not", "Both are zero", "Neither is zero"], "The two potentials are positive and add. The fields are opposite and cancel."),
 ("What is the potential of all the points of a conductor in equilibrium?", "The same", ["Zero", "Greatest in the center", "Greatest at the sharp end"], "There is no field inside, so no work is needed to move a charge in it."),
 ("Equipotential lines for every 10 V are drawn. Where is the field the strongest?", "Where the lines are the closest to each other", ["Where the lines are the farthest apart", "Where the lines are straight", "Where the potential is the highest"], "The same $\\Delta V$ over a shorter distance means a stronger field."),
 ("A positive charge moves along the field. What happens to its electric potential energy?", "It falls", ["It grows", "It does not change", "It becomes negative at once"], "The field does positive work on it."),
])

# ---- 2.4 capacitors ----
@tpl("pb_cener", 1)
def _(R):
    c, v, w = R.choice([1, 2, 4, 5, 10, 20, 50, 100, 200, 500]), R.choice([2, 4, 6, 10, 12, 20, 30, 50, 100, 200]), R.randrange(3); e = F(c * v * v, 2000)
    if not ok(e): return None
    if w == 0: return an(R, f"A capacitor of {c} μF is charged to {v} V. What energy does it store?", e, [2 * e, F(c * v, 2000) if v != 2 else 4 * e, e / 2], f"$U = \\frac{{CV^2}}{{2}} = \\frac{{{c} \\times 10^{{-6}} \\cdot {v}^2}}{{2}} = {n_(e / 1000)}$ J $= {n_(e)}$ mJ.", PJ)
    if w == 1: return an(R, f"A capacitor has a charge of {c * v} μC at a voltage of {v} V. What energy does it store?", e, [2 * e, e / 2, 4 * e], f"$U = \\frac{{QV}}{{2}} = \\frac{{{c * v} \\times 10^{{-6}} \\cdot {v}}}{{2}} = {n_(e / 1000)}$ J $= {n_(e)}$ mJ.", PJ)
    return an(R, f"A capacitor of {c} μF stores {n_(e)} mJ of energy. What is the voltage across it?", v, [2 * v, F(v, 2), v * v if v != 2 else 8], f"$V = \\sqrt{{\\frac{{2U}}{{C}}}} = {v}$.", V_)
@tpl("pb_cplate", 2)
def _(R):
    a, b, kp = R.choice([1, 2, 3, 4, F(1, 2)]), R.choice([1, 2, 3, 4, F(1, 2), F(1, 3)]), R.choice([1, 1, 2, 3, 4, 5]); v = F(a) * kp / b; ch = [s for s in (f"the area of its plates {bc(a)}" if a != 1 else "", f"the distance between its plates {bc(b)}" if b != 1 else "", f"the space between its plates is filled with a dielectric with $\\kappa = {kp}$" if kp != 1 else "") if s]
    if len(ch) < 2 or v == 1: return None
    return ratio(R, f"A parallel-plate capacitor is changed: {', '.join(ch[:-1])} and {ch[-1]}. How does its capacitance change?", v, [F(a) * b * kp, 1 / v, F(a) * b / kp], "$C = \\frac{\\kappa\\varepsilon_0A}{d}$.")
@tpl("pb_cbat", 3)
def _(R):
    k, w, f = R.choice([2, 3, 4, 5]), R.random() < .5, R.randrange(4); S = f"A charged parallel-plate capacitor {'stays connected to the battery' if w else 'is disconnected from the battery'}. "; x = ["the distance between its plates becomes", "the area of its plates becomes"][f % 2]; C = F(1, k) if f % 2 == 0 else F(k); e = C if w else 1 / C; h = f"The {'voltage' if w else 'charge'} does not change, and the capacitance becomes {k} times as {'small' if f % 2 == 0 else 'large'}. "
    if f < 2: return ratio(R, S + f"Then {x} {k} times as large. How does its energy change?", e, [1 / e, 1, e * e], h + ("Use $U = \\frac{CV^2}{2}$." if w else "Use $U = \\frac{Q^2}{2C}$."))
    return ratio(R, S + f"Then {x} {k} times as large. How does its {'charge' if w else 'voltage'} change?", C if w else 1 / C, [1 / C if w else C, 1, C * C], h + ("$Q = CV$." if w else "$V = \\frac{Q}{C}$."))
@tpl("pb_cconn", 2)
def _(R):
    a, b, w = R.choice([1, 2, 3, 4, 6, 8, 10, 12, 15, 20, 30, 40, 60]), R.choice([2, 3, 4, 5, 6, 10, 12, 20, 30, 40, 60]), R.randrange(4); s = F(a * b, a + b); v = R.choice([6, 9, 10, 12, 20, 24, 50])
    if w == 0: return an(R, f"Capacitors of {a} μF and {b} μF are connected in parallel. What is their total capacitance?", a + b, [s, abs(a - b) or 3 * a, a * b], "In parallel capacitances add, because the charges add at the same voltage.", UF)
    if not ok(s): return None
    if w == 1: return an(R, f"Capacitors of {a} μF and {b} μF are connected in series. What is their total capacitance?", s, [a + b, F(a + b, 2), 2 * s], f"$\\frac{{1}}{{C}} = \\frac{{1}}{{{a}}} + \\frac{{1}}{{{b}}}$, $C = \\frac{{{a} \\cdot {b}}}{{{a + b}}} = {n_(s)}$. For resistors the rules are the other way around.", UF)
    if w == 2: return an(R, f"Capacitors of {a} μF and {b} μF are connected in series to a {v} V battery. What is the charge of each one?", s * v, [a * v, b * v, (a + b) * v], f"$C = {n_(s)}$ μF, $Q = CV = {n_(s * v)}$ μC. In series both have the same charge.", UC) if ok(s * v) else None
    u = F(v * b, a + b); return an(R, f"Capacitors of {a} μF and {b} μF are connected in series to a {v} V battery. What is the voltage across the {a} μF capacitor?", u, [v - u, v, F(v, 2)], f"$Q = \\frac{{{a} \\cdot {b}}}{{{a + b}}} \\cdot {v} = {n_(s * v)}$ μC, $V_1 = \\frac{{Q}}{{C_1}} = {n_(u)}$. The smaller capacitor gets the greater voltage.", V_) if ok(u) and a != b and ok(s * v) else None
deck("pb_cdeck", 1, [
 ("What is stored in a charged capacitor?", "Energy of the electric field", ["Energy of the magnetic field", "Chemical energy", "New electrons"], "The total charge of both plates is zero. The energy is in the field between them."),
 ("Why does a dielectric make the capacitance greater?", "Its molecules polarize and weaken the field between the plates", ["It lets the current pass", "It makes the plates larger", "It adds charge to the plates"], "At the same charge the voltage is lower, so $C = \\frac{Q}{V}$ is greater."),
 ("What happens if the voltage across a capacitor becomes too high?", "The dielectric breaks down and conducts a spark", ["The capacitance becomes zero", "The charge disappears", "The plates repel each other"], "Every insulator has a limit of the field."),
 ("The voltage across a capacitor doubles. What happens to its capacitance?", "It does not change", ["It doubles", "It becomes half as large", "It becomes 4 times as large"], "$C$ depends only on the plates and the dielectric. The charge doubles."),
 ("The voltage across a capacitor doubles. What happens to its energy?", "It becomes 4 times as large", ["It doubles", "It does not change", "It becomes 8 times as large"], "$U = \\frac{CV^2}{2}$."),
 ("A capacitor is connected to a battery. What are the charges of its plates?", "Equal in size and opposite in sign", ["Both positive", "Both negative", "The plate near $+$ has more charge"], "The battery takes electrons from one plate and puts the same number on the other."),
 ("What does the slope of the graph of charge against voltage show for a capacitor?", "The capacitance", ["The energy", "The resistance", "The electric field"], "$Q = CV$."),
 ("What does the area under the graph of voltage against charge show for a capacitor?", "The stored energy", ["The capacitance", "The power", "The current"], "$\\frac{QV}{2}$ is the area of the triangle."),
])

# ---- 3.1 current and resistance ----
@tpl("pb_rratio", 2)
def _(R):
    a, b, w = R.choice([1, 2, 3, 4, 5, F(1, 2), F(1, 3)]), R.choice([1, 2, 3, F(1, 2), F(1, 3), 4]), R.randrange(3); m = R.choice(["copper", "aluminum", "nichrome", "iron"])
    if w == 0: return ratio(R, f"In a circuit one {m} wire is replaced by another {m} wire. The length {bc(a)}, and the diameter {bc(b)}. How does the resistance change?", F(a) / F(b) ** 2, [F(a) / b, F(a) * b * b, F(a)], "$R = \\frac{\\rho L}{A}$, and $A$ is proportional to the square of the diameter.") if a != 1 and b != 1 and F(a) != F(b) ** 2 else None
    n = R.choice([2, 3, 4, 5])
    if w == 1: return ratio(R, f"A wire of {m} is stretched evenly and becomes {n} times as long. Its volume does not change. How does its resistance change?", n * n, [n, 1, F(1, n)], f"The length is {n} times as large and the cross-section {n} times as small, so $R = \\frac{{\\rho L}}{{A}}$ becomes ${n}^2$ times as large.")
    return ratio(R, f"A wire of {m} is cut into {n} equal parts, and they are connected in parallel. How does the resistance change?", F(1, n * n), [F(1, n), n, 1], f"Each part has $\\frac{{R}}{{{n}}}$, and {n} of them in parallel have $\\frac{{R}}{{{n}^2}}$.")
@tpl("pb_rkwh", 1)
def _(R):
    p, h, n, o = *R.choice([(40, "lamp"), (60, "lamp"), (100, "TV"), (150, "computer"), (200, "refrigerator"), (500, "iron"), (1000, "heater"), (1500, "oven"), (2000, "kettle")]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([5, 10, 20, 30]); e = F(p * n * o, 1000); return an(R, f"A {h} with a power of {p} W works {n} hours a day. How much energy does it use in {o} days?", e, [F(p * n, 1000), e * 2, e * 10], f"$E = Pt = {n_(F(p, 1000))}$ kW $\\cdot {n * o}$ h $= {n_(e)}$ kWh.", U("kWh")) if ok(e) else None
deck("pb_ridea", 1, [
 ("Why does a lamp light up at once, although the electrons in the wire move slowly?", "The electric field appears in the whole wire almost at once", ["The electrons at the switch are faster", "The wire is short", "The electrons jump through the lamp"], "All the electrons start to drift together."),
 ("The temperature of a metal wire grows. What happens to its resistance?", "It grows", ["It falls", "It does not change", "It becomes zero"], "The atoms shake more, and the electrons hit them more often."),
 ("The graph of current against voltage for a lamp is a curve. What does it mean?", "The resistance of the lamp changes", ["The lamp has no resistance", "The lamp obeys Ohm's law", "The current is constant"], "The filament becomes hotter, and its resistance grows."),
 ("What is the direction of the current in a metal wire?", "Opposite to the motion of the electrons", ["The same as the motion of the electrons", "Perpendicular to the wire", "It has no direction"], "By agreement the current flows from plus to minus."),
 ("Two lamps are marked 60 W and 100 W for the same voltage. Which one has the greater resistance?", "The 60 W lamp", ["The 100 W lamp", "They are equal", "It is impossible to say"], "$P = \\frac{V^2}{R}$ at the same voltage."),
 ("What is the same in every part of a wire with a changing thickness?", "The current", ["The drift speed of the electrons", "The electric field", "The resistance per meter"], "The charge does not collect anywhere. In the thin part the electrons drift faster."),
 ("What does an ohmic resistor have?", "The same resistance at every voltage", ["No resistance", "The same current at every voltage", "A resistance that grows with the voltage"], "$V$ is proportional to $I$."),
 ("The resistance of a heater at a constant voltage becomes half as large. What happens to its power?", "It doubles", ["It becomes half as large", "It does not change", "It becomes 4 times as large"], "$P = \\frac{V^2}{R}$."),
])

# ---- 3.2 Kirchhoff's rules ----
@tpl("pb_kjunc", 1)
def _(R):
    a, b, c = [R.choice([F(k, 2) for k in range(1, 20)]) for _ in range(3)]; w = R.randrange(2)
    if w: v = a + b - c; return an(R, f"Currents of {n_(a)} A and {n_(b)} A flow into a junction. A current of {n_(c)} A flows out of it in one wire. What current flows out in the last wire?", v, [a + b + c, abs(a - b) or 2 * v, a + b], f"The current in equals the current out: ${n_(a)} + {n_(b)} = {n_(c)} + I$, $I = {n_(v)}$.", A_) if v > 0 else None
    v = a - b - c; return an(R, f"A current of {n_(a)} A flows into a junction. Currents of {n_(b)} A and {n_(c)} A flow out of it in two wires. What current flows in the last wire?", v, [a + b + c, b + c, a - b], f"The current in equals the current out: $I = {n_(a)} - {n_(b)} - {n_(c)} = {n_(v)}$.", A_) if v > 0 else None
@tpl("pb_kloop", 2)
def _(R):
    e1, e2, r1, r2, r3, same = R.choice([6, 9, 12, 15, 18, 20, 24, 30]), R.choice([1, 2, 3, 4, 6, 9, 10, 12]), R.randint(1, 10), R.randint(1, 10), R.choice([0, 1, 2, 3, 5]), R.random() < .5; r = r1 + r2 + r3; t = e1 + e2 if same else e1 - e2
    if t <= 0: return None
    i = F(t, r); w = R.randrange(2); rs = f"resistors of {r1} Ω and {r2} Ω" if not r3 else f"resistors of {r1} Ω, {r2} Ω and {r3} Ω"; S = f"Batteries of {e1} V and {e2} V and {rs} form one loop. The batteries push the current in {'the same direction' if same else 'opposite directions'}. "
    if not ok(i) or not ok(i * r1): return None
    sg_ = "+" if same else "-"
    if w: return an(R, S + "What is the current in the loop?", i, [F(e1 + e2 if not same else e1 - e2, r) if e1 != e2 else 2 * i, F(e1, r), F(t, r1)], f"Go around the loop: ${e1} {sg_} {e2} = {r}I$, $I = {n_(i)}$.", A_)
    return an(R, S + f"What is the voltage across the {r1} Ω resistor?", i * r1, [t, t - i * r1, F(e1 * r1, r)], f"${e1} {sg_} {e2} = {r}I$, $I = {n_(i)}$ A, $V = IR = {n_(i * r1)}$.", V_)
@tpl("pb_kdrop", 1)
def _(R):
    e, a, b = R.choice([6, 9, 12, 15, 20, 24, 30]), R.choice([1, 2, 3, 4, 5, 6, F(3, 2), F(5, 2)]), R.choice([1, 2, 3, 4, 5, F(1, 2), F(7, 2)]); v = e - a - b
    if v <= 0: return None
    w = R.randrange(2)
    if w: return an(R, f"A {e} V battery and three resistors form one loop. The voltages across two of the resistors are {n_(a)} V and {n_(b)} V. What is the voltage across the third one?", v, [e, a + b, e + a + b], f"The sum of the changes of potential around a loop is zero: ${e} - {n_(a)} - {n_(b)} - V = 0$, $V = {n_(v)}$.", V_)
    r = R.choice([1, 2, 4, 5, 10]); return an(R, f"A {e} V battery and three resistors form one loop. The voltages across two of them are {n_(a)} V and {n_(b)} V, and the third one is {r} Ω. What is the current?", F(v) / r, [F(e, r), (F(a) + b) / r, F(v) * r if r > 1 else 2 * F(v)], f"The third voltage is ${e} - {n_(a)} - {n_(b)} = {n_(v)}$ V. $I = \\frac{{{n_(v)}}}{{{r}}} = {n_(F(v) / r)}$.", A_) if ok(F(v) / r) else None
@tpl("pb_ktwo", 3)
def _(R):
    e1, e2, r1, r2, r3 = R.choice([6, 9, 10, 12, 14, 15, 18, 20, 24, 30]), R.choice([3, 4, 5, 6, 8, 9, 10, 12, 15]), R.randint(1, 6), R.randint(1, 6), R.randint(1, 10); u = (F(e1, r1) + F(e2, r2)) / (F(1, r1) + F(1, r2) + F(1, r3)); i1, i2, i3 = (e1 - u) / r1, (e2 - u) / r2, u / r3
    if not all(ok(x, 2) for x in (u, i1, i2, i3)) or i1 == 0: return None
    return an(R, f"Three branches connect points A and B. Branch 1: a {e1} V battery with its plus toward A and a {r1} Ω resistor. Branch 2: a {e2} V battery with its plus toward A and a {r2} Ω resistor. Branch 3: a {r3} Ω resistor. What is the current in branch 3?", i3, [F(e1, r1 + r3), F(e1 + e2, r1 + r2 + r3), F(e1 - e2, r3) if e1 > e2 else 2 * i3, abs(i1)], f"Let $V$ be the voltage between A and B. At A: $\\frac{{{e1} - V}}{{{r1}}} + \\frac{{{e2} - V}}{{{r2}}} = \\frac{{V}}{{{r3}}}$, so $V = {n_(u)}$ V and $I_3 = {n_(i3)}$ A. (In branch 1 the current is {n_(abs(i1))} A, in branch 2 it is {n_(abs(i2))} A.)", A_)
deck("pb_kirdeck", 2, [
 ("What conservation law is behind the junction rule?", "Conservation of charge", ["Conservation of energy", "Conservation of momentum", "Conservation of mass"], "Charge does not collect at a junction."),
 ("What conservation law is behind the loop rule?", "Conservation of energy", ["Conservation of charge", "Conservation of momentum", "Conservation of current"], "A charge that returns to the same point has the same potential energy."),
 ("You go through a resistor in the direction of the current. How does the potential change?", "It falls by $IR$", ["It grows by $IR$", "It does not change", "It falls by $\\frac{I}{R}$"], "The current flows from the higher potential to the lower one."),
 ("How do you connect an ammeter, and what resistance should it have?", "In series, with a very small resistance", ["In parallel, with a very small resistance", "In series, with a very large resistance", "In parallel, with a very large resistance"], "The same current must pass through it, and it must not change this current."),
 ("How do you connect a voltmeter, and what resistance should it have?", "In parallel, with a very large resistance", ["In series, with a very large resistance", "In parallel, with a very small resistance", "In series, with a very small resistance"], "It must take almost no current."),
 ("Two equal lamps are in series. A third equal lamp is added in series. What happens to the brightness of the first two?", "They become dimmer", ["They become brighter", "It does not change", "They go out"], "The total resistance grows, so the current falls."),
 ("Two equal lamps are connected in parallel to an ideal battery. One of them burns out. What happens to the other one?", "Its brightness does not change", ["It becomes brighter", "It becomes dimmer", "It goes out"], "The voltage across it is still the voltage of the battery."),
 ("Lamp A is in series with a parallel pair of lamps B and C. All the lamps are equal. Lamp C burns out. What happens to lamp A?", "It becomes dimmer", ["It becomes brighter", "Its brightness does not change", "It goes out"], "The total resistance grows from $1.5R$ to $2R$, so the current through A falls."),
 ("Lamp A is in series with a parallel pair of lamps B and C. All the lamps are equal. Which lamp is the brightest?", "Lamp A", ["Lamp B", "Lamp C", "All are equally bright"], "The whole current passes through A, and only half of it through B and C."),
 ("A wire with no resistance is connected in parallel to a lamp. What happens to the lamp?", "It goes out", ["It becomes brighter", "Its brightness does not change", "It becomes half as bright"], "The voltage across the lamp is zero: a short circuit."),
 ("The solution of the equations gives a negative current. What does it mean?", "The current flows opposite to the chosen direction", ["There is a mistake in the solution", "The current is zero", "The battery is broken"], "The size is right, only the direction is different."),
 ("When is the voltage between the poles of a real battery equal to its EMF?", "When no current flows", ["When the current is the greatest", "When it is short-circuited", "Always"], "$V = \\mathcal{E} - Ir$."),
])

# ---- 3.3 RC circuits ----
KO = U("kΩ")
@tpl("pb_tau", 1)
def _(R):
    r, c, w = R.choice([1, 2, 3, 4, 5, 10, 20, 50, 100, 200]), R.choice([1, 2, 4, 5, 10, 20, 50, 100, 200, 500]), R.randrange(3); t = F(r * c, 1000); q = f"{n_(t)} s" if t >= 1 else f"{r * c} ms"; v, un = (t, S) if t >= 1 else (F(r * c), MSEC)
    if not ok(v): return None
    if w == 0: return an(R, f"A capacitor of {c} μF is charged through a resistor of {r} kΩ. What is the time constant of the circuit?", v, [v * 10, v / 10, F(r, c) if ok(F(r, c)) else 2 * v], f"$\\tau = RC = {r} \\times 10^3 \\cdot {c} \\times 10^{{-6}} = {n_(t)}$ s.", un)
    if w == 1: return an(R, f"The time constant of a circuit with a {c} μF capacitor is {q}. What is its resistance?", r, [10 * r, F(r, 10), 2 * r], f"$R = \\frac{{\\tau}}{{C}} = {r}$ kΩ.", KO)
    return an(R, f"The time constant of a circuit with a {r} kΩ resistor is {q}. What is the capacitance?", c, [10 * c, F(c, 10), 2 * c], f"$C = \\frac{{\\tau}}{{R}} = {c}$ μF.", UF)
@tpl("pb_rcend", 2)
def _(R):
    e, r, c, w = R.choice([5, 6, 9, 10, 12, 20, 24, 50, 100]), R.choice([1, 2, 3, 4, 5, 10, 20, 50]), R.choice([1, 2, 5, 10, 20, 50, 100]), R.randrange(3); i = F(e, r); S_ = f"An uncharged capacitor of {c} μF, a resistor of {r} kΩ and a {e} V battery are connected in series. "
    if w == 0: return an(R, S_ + "What is the current right after the switch is closed?", i, [i / 2, F(e, r + c) if ok(F(e, r + c)) else 2 * i, i * 10], f"The uncharged capacitor acts like a wire: $I = \\frac{{\\mathcal{{E}}}}{{R}} = \\frac{{{e}}}{{{r} \\times 10^3}}$ A $= {n_(i)}$ mA.", U("mA")) if ok(i) else None
    if w == 1: return an(R, S_ + "What is the charge of the capacitor after a long time?", c * e, [F(c * e, 2), F(c * e, r) if r > 1 else 2 * c * e, c + e], f"The current is zero, so the whole voltage is on the capacitor: $Q = C\\mathcal{{E}} = {c * e}$.", UC)
    u = R.choice([F(1, 4), F(1, 2), F(1, 5), F(3, 4), F(3, 5)]) * e; j = (e - u) / r; return an(R, S_ + f"What is the current at the moment when the voltage across the capacitor is {n_(u)} V?", j, [i, u / r, j * 2], f"The resistor gets the rest: $\\mathcal{{E}} - V_C = {n_(e - u)}$ V, $I = \\frac{{{n_(e - u)}}}{{{r}}} = {n_(j)}$ mA.", U("mA")) if ok(j) and ok(u) else None
@tpl("pb_rcbr", 3)
def _(R):
    e, r1, r2, w = R.choice([6, 9, 10, 12, 15, 20, 24, 30, 60]), R.choice([1, 2, 3, 4, 5, 6, 10, 20]), R.choice([1, 2, 3, 4, 5, 6, 10, 20]), R.randrange(3); S_ = f"A {e} V battery is connected to a {r1} Ω resistor in series with a parallel pair: a {r2} Ω resistor and an uncharged capacitor. "; a, b, c = F(e, r1), F(e, r1 + r2), F(e * r2, r1 + r2)
    if not all(map(ok, (a, b, c))): return None
    if w == 0: return an(R, S_ + "What is the current from the battery right after the switch is closed?", a, [b, F(e, r2), F(e * (r1 + r2), r1 * r2)], f"The uncharged capacitor acts like a wire and takes the whole current past the {r2} Ω resistor: $I = \\frac{{{e}}}{{{r1}}} = {n_(a)}$.", A_)
    if w == 1: return an(R, S_ + "What is the current from the battery after a long time?", b, [a, F(e, r2), 2 * b], f"No current flows through the charged capacitor, and the resistors are in series: $I = \\frac{{{e}}}{{{r1 + r2}}} = {n_(b)}$.", A_)
    return an(R, S_ + "What is the voltage across the capacitor after a long time?", c, [e, e - c, F(e, 2)], f"$I = \\frac{{{e}}}{{{r1 + r2}}} = {n_(b)}$ A. The capacitor has the same voltage as the {r2} Ω resistor: ${n_(b)} \\cdot {r2} = {n_(c)}$.", V_)
@tpl("pb_rcfrac", 2)
def _(R):
    e, t, w = R.choice([5, 10, 20, 50, 100, 200]), R.choice([2, 3, 4, 5, 8, 10, 20, 50]), R.randrange(4); u = R.choice(["s", "ms"]); lo, hi = F(37, 100) * e, F(63, 100) * e
    if w == 0: return an(R, f"A capacitor charged to {e} V is discharged through a resistor. The time constant is {t} {u}. What is its voltage after {t} {u}, approximately?", lo, [hi, F(e, 2), F(e, 10)], f"After one time constant $\\frac{{1}}{{e}} \\approx 0.37$ of the voltage is left: {n_(lo)} V.", V_)
    if w == 1: return an(R, f"An uncharged capacitor is charged by a {e} V battery through a resistor. The time constant is {t} {u}. What is its voltage after {t} {u}, approximately?", hi, [lo, F(e, 2), e], f"After one time constant the capacitor has $1 - \\frac{{1}}{{e}} \\approx 0.63$ of the final voltage: {n_(hi)} V.", V_)
    if w == 2: return an(R, f"An uncharged capacitor is charged by a {e} V battery through a resistor. After {t} {u} its voltage is about {n_(hi)} V. What is the time constant?", t, [2 * t, F(t, 2), F(63 * t, 100)], "After one time constant the capacitor has about 63% of the final voltage.", U(u))
    k = R.choice([2, 3]); return an(R, f"Two resistors of {t} kΩ each in series charge a capacitor of {k} μF. What is the time constant?", 2 * t * k, [t * k, F(t * k, 2), 4 * t * k], f"$R = {2 * t}$ kΩ, $\\tau = RC = {2 * t * k}$ ms.", MSEC)
@tpl("pb_rcgraph", 2)
def _(R):
    t, e, up = R.choice([2, 3, 4, 5]), R.choice([10, 20]), R.random() < .5; f = (lambda x: e * (1 - math.exp(-x / t))) if up else (lambda x: e * math.exp(-x / t)); g = plot((0, 20), (0, e), lines=[curve(f, 0, 20)], dots=[(t, round(f(t), 2))], xl="t, ms", yl="V, V"); c = R.choice([1, 2, 5, 10]); w = R.randrange(2); wh = f"the capacitor has {'63% of the final' if up else '37% of the first'} voltage, about {n_(F(63 if up else 37, 100) * e)} V"
    if w: return an(R, f"The graph shows the voltage of a capacitor in a circuit with a resistor. What is the time constant?", t, [2 * t, F(t, 2), 4 * t], f"After one time constant {wh}. On the graph this is at {t} ms.", MSEC, g=g)
    r = F(t, c); return an(R, f"The graph shows the voltage of a capacitor of {c} μF in a circuit with a resistor. What is the resistance?", r, [2 * r, r / 2, t * c if c > 1 else 4 * r], f"After one time constant {wh}: $\\tau = {t}$ ms. $R = \\frac{{\\tau}}{{C}} = {n_(r)}$ kΩ.", KO, g=g)
deck("pb_rcidea", 1, [
 ("A capacitor is charged through a resistor. What happens to the current?", "It is greatest at the start and falls to zero", ["It grows from zero to a constant value", "It is constant", "It falls linearly to zero"], "$I = \\frac{\\mathcal{E} - V_C}{R}$, and $V_C$ grows."),
 ("How does an uncharged capacitor behave right after the switch is closed?", "Like a wire", ["Like a break in the circuit", "Like a battery", "Like a large resistor"], "$V_C = \\frac{Q}{C} = 0$."),
 ("How does a capacitor behave in a direct current circuit after a long time?", "Like a break in the circuit", ["Like a wire", "Like a small resistor", "Like a generator"], "No current flows through a fully charged capacitor."),
 ("The resistance in a charging circuit becomes greater. What changes?", "The charging takes longer, but the final charge is the same", ["The final charge is smaller", "The final charge is greater", "Nothing changes"], "$\\tau = RC$, but $Q = C\\mathcal{E}$."),
 ("The capacitance in a charging circuit doubles. What happens to the current right after the start?", "It does not change", ["It doubles", "It becomes half as large", "It becomes zero"], "At the start $I = \\frac{\\mathcal{E}}{R}$."),
 ("A charged capacitor is discharged through a resistor. Where does its energy go?", "It turns into heat in the resistor", ["It stays in the capacitor", "It turns into charge", "It turns into energy of the battery"], "The current heats the resistor until the charge is zero."),
 ("Which graph is a straight line for a capacitor that is discharged through a resistor?", "$\\ln V$ against $t$", ["$V$ against $t$", "$V$ against $\\frac{1}{t}$", "$V^2$ against $t$"], "$V = V_0e^{-t/RC}$, so $\\ln V = \\ln V_0 - \\frac{t}{RC}$."),
 ("After how long is a capacitor charged almost completely (more than 99%)?", "After about 5 time constants", ["After 1 time constant", "After 2 time constants", "After about 50 time constants"], "$e^{-5} \\approx 0.007$."),
 ("What is the unit of the product $RC$?", "Second", ["Volt", "Joule", "Ampere"], "$\\frac{V}{A} \\cdot \\frac{C}{V} = \\frac{C}{A} = s$."),
])
