"""Physics, part 7: AP Physics 2, units 4-7 (magnetism, optics, waves, modern physics) and free response. English only."""
from .phys import *
from .phys import n_, m_, ok, an, ratio, ANG, trig
from .phys3 import A_, V_, OHM, C_, UC, NC_, VM, UF, PJ, T_, WB, EV, NMM, MEV
from .phys_ap2 import deck, bc, eq
from .calc import frq
UT, MM, CMU, MICRO, YRS, LY = U("μT"), U("mm"), U("cm"), U("μm"), U("years"), U("light-years")
MU = " Take $\\mu_0 = 4\\pi \\times 10^{-7}$ T·m/A."
DIR = {(1, 0, 0): "To the right", (-1, 0, 0): "To the left", (0, 1, 0): "Up (toward the top of the page)", (0, -1, 0): "Down (toward the bottom of the page)", (0, 0, 1): "Out of the page", (0, 0, -1): "Into the page"}
LOW = {k: v[0].lower() + v[1:].split(" (")[0] for k, v in DIR.items()}
crs = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
neg = lambda a: tuple(-z for z in a)
def dirq(R, stem, v, why, key):
    o = [neg(v)] + R.sample([z for z in DIR if z not in (v, neg(v))], 2); return mc(stem, DIR[v], [DIR[z] for z in o], why, key=key)

# ---- 4.1 magnetic fields ----
@tpl("pz_mwire", 1)
def _(R):
    i, r, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 50]), R.choice([1, 2, 4, 5, 10, 20, 25, 50]), R.randrange(3); b = F(20 * i, r)
    if not ok(b): return None
    if w == 0: return an(R, f"A long straight wire carries a current of {i} A. What is the magnetic field at a distance of {r} cm from it?" + MU, b, [b / 2, b * F(r, 10) if r != 10 else 3 * b, b * 10], f"$B = \\frac{{\\mu_0I}}{{2\\pi r}} = \\frac{{2 \\times 10^{{-7}} \\cdot {i}}}{{{n_(F(r, 100))}}} = {n_(b / 10 ** 6)}$ T, or ${n_(b)}$ μT.", UT)
    if w == 1: return an(R, f"The magnetic field at {r} cm from a long straight wire is {n_(b)} μT. What is the current in the wire?" + MU, i, [2 * i, F(i, 2), 10 * i], f"$I = \\frac{{2\\pi rB}}{{\\mu_0}} = \\frac{{{n_(F(r, 100))} \\cdot {n_(b / 10 ** 6)}}}{{2 \\times 10^{{-7}}}} = {i}$.", A_)
    return an(R, f"At what distance from a long straight wire with a current of {i} A is the magnetic field {n_(b)} μT?" + MU, r, [2 * r, F(r, 2), 10 * r], f"$r = \\frac{{\\mu_0I}}{{2\\pi B}} = \\frac{{2 \\times 10^{{-7}} \\cdot {i}}}{{{n_(b / 10 ** 6)}}} = {n_(F(r, 100))}$ m.", CM)
@tpl("pz_mratio", 1)
def _(R):
    a, b, w = R.choice([2, 3, 4, 5, 6, F(1, 2), F(1, 3)]), R.choice([2, 3, 4, 5, F(1, 2), F(1, 4)]), R.randrange(3); e = "$B = \\frac{\\mu_0I}{2\\pi r}$: the field is proportional to the current and falls as $\\frac{1}{r}$."
    if w == 0: return ratio(R, f"The distance from a long straight wire {bc(b)}. How does the magnetic field of the wire change?", 1 / F(b), [b, 1 / F(b) ** 2, 1], e)
    v = F(a) / b
    return ratio(R, f"The current in a long straight wire {bc(a)}, and the distance to the point {bc(b)}. How does the magnetic field at the point change?", v, [F(a) * b, 1 / v, F(a) / F(b) ** 2], e) if v != 1 else None
@tpl("pz_mtwo", 2)
def _(R):
    a, b, r, same = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([2, 3, 4, 5, 6, 8, 10, 12]), R.choice([2, 4, 5, 10, 20]), R.random() < .5; x, y = F(20 * a, r), F(20 * b, r); v = abs(x - y) if same else x + y
    if a == b or not (ok(x) and ok(y) and ok(v)): return None
    return an(R, f"Two long parallel wires are {2 * r} cm apart. Their currents, {a} A and {b} A, flow in {'the same direction' if same else 'opposite directions'}. What is the magnetic field halfway between the wires?" + MU, v, [x + y if same else abs(x - y), x, y], f"$B_1 = {n_(x)}$ μT, $B_2 = {n_(y)}$ μT. Between the wires the fields of {'equal' if same else 'opposite'} currents point in {'opposite directions: subtract' if same else 'the same direction: add'}. $B = {n_(v)}$ μT.".replace("equal currents", "currents in one direction"), UT)
@tpl("pz_mzero", 3)
def _(R):
    a, b, d_, same = R.choice([1, 2, 3, 4, 5, 6]), R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15]), R.choice([6, 8, 10, 12, 15, 20, 24, 30]), R.random() < .6
    if a >= b: return None
    x = F(d_ * a, a + b) if same else F(d_ * a, b - a)
    if not ok(x): return None
    return an(R, f"Two long parallel wires {d_} cm apart carry currents of {a} A and {b} A in {'the same direction' if same else 'opposite directions'}. At what distance from the {a} A wire, in the plane of the wires, is the magnetic field zero?", x, [d_ - x if same else d_ + x, F(d_, 2), F(d_ * a, b)], (f"Between the wires the fields are opposite. They are equal when $\\frac{{{a}}}{{x}} = \\frac{{{b}}}{{{d_} - x}}$." if same else f"The fields are opposite outside the wires. The point is on the side of the smaller current: $\\frac{{{a}}}{{x}} = \\frac{{{b}}}{{{d_} + x}}$.") + f" $x = {n_(x)}$ cm.", CM)
@tpl("pz_mdir", 1)
def _(R):
    i = R.choice(list(DIR)); ps = [z for z in DIR if z != i and z != neg(i)]; p = R.choice(ps)
    if i[2] == 0 and p[2] != 0: return None
    WH = {(1, 0, 0): "to the right of", (-1, 0, 0): "to the left of", (0, 1, 0): "above", (0, -1, 0): "below"}; b = crs(i, p)
    return dirq(R, f"A long straight wire {'lies in the plane of the page' if i[2] == 0 else 'is perpendicular to the page'}, and its current flows {LOW[i]}. Where does the magnetic field of the wire point at a place on the page {WH[p]} the wire?", b, "Right-hand rule: point the thumb along the current, and the curled fingers show the field around the wire.", f"{i}{p}")
@tpl("pz_msum", 2)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (30, 40, 50), (15, 20, 25)]); w = R.randrange(3); S = f"At a point one wire creates a magnetic field of {a} μT and another wire {b} μT. The fields "; w_ = ["are perpendicular", "point in the same direction", "point in opposite directions"][w]; v = [c, a + b, b - a][w]
    return an(R, S + w_ + ". What is the total field at the point?", v, [x for x in (c, a + b, b - a) if x != v] + [b], [f"$\\sqrt{{{a}^2 + {b}^2}} = {c}$.", f"${a} + {b} = {a + b}$.", f"${b} - {a} = {b - a}$."][w], UT)
deck("pz_mdeck", 1, [
 ("A bar magnet is cut in half. What do you get?", "Two magnets, each with a north and a south pole", ["One north pole and one south pole", "Two pieces without magnetism", "Two north poles"], "Separate magnetic poles have never been found."),
 ("What makes a piece of iron a magnet?", "Its magnetic domains point in one direction", ["It has extra electrons", "It has extra protons", "An electric current flows through it from a battery"], "In ordinary iron the domains point in all directions, and their fields cancel."),
 ("Why can strong heating destroy a permanent magnet?", "The motion of the atoms breaks the order of the domains", ["The magnet loses electrons", "The magnet becomes heavier", "The poles change places"], "Above a certain temperature the order disappears completely."),
 ("Where do magnetic field lines go outside a bar magnet?", "From the north pole to the south pole", ["From the south pole to the north pole", "From the center to both poles", "In circles around the magnet"], "Inside the magnet they return from south to north. The lines are closed."),
 ("How do magnetic field lines differ from electric ones?", "They have no beginning and no end", ["They can cross", "They are always straight", "They show only the direction of motion of charges"], "There are no magnetic charges, so the lines are closed loops."),
 ("The north pole of a compass needle points to the geographic north. What does it say about the Earth?", "There is a south magnetic pole near the geographic north", ["There is a north magnetic pole near the geographic north", "The Earth has an electric charge", "The Earth has no magnetic poles"], "Opposite poles attract."),
 ("What creates a magnetic field?", "Moving electric charges", ["Any electric charge at rest", "Any mass", "Any change of temperature"], "This includes currents and the motion and spin of electrons in atoms."),
 ("An iron rod is put into a coil with a current. Why does the magnetic field become much stronger?", "The domains of the iron line up with the field of the coil", ["The current in the coil grows", "The iron conducts electricity better than air", "The number of turns grows"], "Iron is ferromagnetic: its own field adds to the field of the coil."),
 ("A magnet attracts an iron nail that was not a magnet before. Why?", "The magnet lines up the domains of the nail", ["The nail has an electric charge", "The nail was a magnet all the time", "The magnet gives the nail electrons"], "The near end of the nail becomes the opposite pole."),
 ("What is the shape of the magnetic field lines around a long straight wire with a current?", "Circles around the wire", ["Straight lines away from the wire", "Straight lines along the wire", "Spirals along the wire"], "The circles lie in planes perpendicular to the wire."),
])

# ---- 4.2 magnetic force ----
@tpl("pz_frad", 2)
def _(R):
    m, z, v, b = R.choice([F(16, 10), F(32, 10), F(48, 10), F(64, 10), F(8, 10)]), R.choice([1, 1, 2]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), F(2, 5), 1, 2]); r = m * v * 100 / (F(16, 10) * z * b) / 100; w = R.randrange(3)   # m e-26, v e5, q 1.6e-19 -> r in cm
    if not ok(r) or r > 200: return None
    q = f"${n_(F(16, 10) * z)} \\times 10^{{-19}}$ C"; S = f"An ion with a mass of ${n_(m)} \\times 10^{{-26}}$ kg and a charge of {q} moves "
    if w == 0: return an(R, S + f"at ${v} \\times 10^5$ m/s perpendicular to a magnetic field of {n_(b)} T. What is the radius of its circle?", r, [r * 2, r / 2, r * 10], f"$qvB = \\frac{{mv^2}}{{r}}$, $r = \\frac{{mv}}{{qB}} = {n_(r / 100)}$ m $= {n_(r)}$ cm.", CM)
    if w == 1: return an(R, S + f"in a circle with a radius of {n_(r)} cm perpendicular to a magnetic field of {n_(b)} T. What is its speed?", v * 10 ** 5, [2 * v * 10 ** 5, v * 10 ** 4, v * 10 ** 6], f"$qvB = \\frac{{mv^2}}{{r}}$, $v = \\frac{{qBr}}{{m}} = {n_(v * 10 ** 5)}$.", MS)
    return an(R, S + f"at ${v} \\times 10^5$ m/s in a circle with a radius of {n_(r)} cm perpendicular to a magnetic field. What is the field?", b, [2 * b, b / 2, 10 * b], f"$qvB = \\frac{{mv^2}}{{r}}$, $B = \\frac{{mv}}{{qr}} = {n_(b)}$.", T_)
@tpl("pz_fsel", 2)
def _(R):
    v, b, w = R.choice([1, 2, 3, 4, 5, 6, 8]) * 10 ** R.choice([4, 5, 6]), R.choice([F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(1, 2), 1]), R.randrange(4); e = v * b; S = "A charged particle flies in a straight line through perpendicular electric and magnetic fields. Gravity is small. "
    if w == 0: return an(R, S + f"The fields are ${n_(e)}$ V/m and {n_(b)} T. What is the speed of the particle?", v, [v * b * b if b != 1 else 2 * v, 10 * v, F(v, 10)], f"The forces balance: $qE = qvB$, $v = \\frac{{E}}{{B}} = {n_(v)}$. It does not depend on the charge or the mass.", MS)
    if w == 1: return an(R, S + f"The electric field is ${n_(e)}$ V/m, and the speed is ${n_(v)}$ m/s. What is the magnetic field?", b, [2 * b, b * 10, b / 2], f"$qE = qvB$, $B = \\frac{{E}}{{v}} = {n_(b)}$.", T_)
    if w == 2: return an(R, S + f"The magnetic field is {n_(b)} T, and the speed is ${n_(v)}$ m/s. What is the electric field?", e, [2 * e, e * 10, e / 10], f"$qE = qvB$, $E = vB = {n_(e)}$.", VM)
    k = R.choice([F(1, 2), 2, 3]); return mc(S + f"The fields are ${n_(e)}$ V/m and {n_(b)} T. A second particle with the same positive charge has a speed of ${n_(k * v)}$ m/s. What happens to it?", "The magnetic force is greater, and it turns in the direction of the magnetic force" if k > 1 else "The electric force is greater, and it turns in the direction of the electric force", ["The electric force is greater, and it turns in the direction of the electric force" if k > 1 else "The magnetic force is greater, and it turns in the direction of the magnetic force", "It also flies in a straight line", "It stops between the fields"], f"The balance $qE = qvB$ works only for $v = \\frac{{E}}{{B}} = {n_(v)}$ m/s. The magnetic force depends on the speed, the electric one does not.")
@tpl("pz_fang", 2)
def _(R):
    a = R.choice([30, 37, 53]); s = {30: F(1, 2), 37: F(3, 5), 53: F(4, 5)}[a]; w = R.randrange(2); b = R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2, F(2, 5)])
    if w: i, l = R.choice([1, 2, 3, 4, 5, 10, 20]), R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2]); f = b * i * l * s; return an(R, f"A straight wire {n_(l)} m long carries a current of {i} A in a magnetic field of {n_(b)} T. The angle between the wire and the field is {a}° ($\\sin {a}^\\circ = {n_(s)}$). What force acts on the wire?", f, [b * i * l, f / 2 if a != 30 else f / 4, b * i * s if l != 1 else f * 3], f"$F = BIl\\sin\\theta = {n_(b)} \\cdot {i} \\cdot {n_(l)} \\cdot {n_(s)} = {n_(f)}$.", N) if ok(f) else None
    q, v = R.choice([1, 2, 3, 4, 5, 10]), R.choice([100, 200, 500, 1000, 2000, 5000]); f = F(q * v, 1000) * b * s; return an(R, f"A particle with a charge of {q} μC moves at {v} m/s in a magnetic field of {n_(b)} T. The angle between the velocity and the field is {a}° ($\\sin {a}^\\circ = {n_(s)}$). What is the magnetic force?", f, [F(q * v, 1000) * b, f / 10, f * 10], f"$F = qvB\\sin\\theta = {n_(f / 1000)}$ N $= {n_(f)}$ mN.", U("mN")) if ok(f) else None
@tpl("pz_fpair", 3)
def _(R):
    a, b, r, l, w = R.choice([2, 4, 5, 10, 15, 20, 30, 50]), R.choice([2, 3, 4, 5, 10, 20, 40]), R.choice([1, 2, 4, 5, 10, 20]), R.choice([1, 2, 3, 5, 10]), R.randrange(3); f = F(2 * a * b * l * 100, r) / 10 ** 4; same = R.random() < .5   # mN
    if w == 0: return an(R, f"Two long parallel wires {r} cm apart carry currents of {a} A and {b} A. What magnetic force acts on each {l} m of a wire?" + MU, f, [f * 2, f / 2, f * 10], f"$F = \\frac{{\\mu_0I_1I_2l}}{{2\\pi r}} = \\frac{{2 \\times 10^{{-7}} \\cdot {a} \\cdot {b} \\cdot {l}}}{{{n_(F(r, 100))}}} = {n_(f / 1000)}$ N $= {n_(f)}$ mN.", U("mN")) if ok(f) else None
    x, y = R.choice([2, 3, 4, F(1, 2)]), R.choice([2, 3, F(1, 2), F(1, 3)])
    if w == 1: v = F(x) * x / y; return ratio(R, f"The current in each of two long parallel wires {bc(x)}, and the distance between the wires {bc(y)}. How does the force between them change?", v, [F(x) / y, F(x) * x * y, F(x) ** 2], "$F = \\frac{\\mu_0I_1I_2l}{2\\pi r}$: both currents are in the formula.") if v != 1 else None
    return mc(f"Two long parallel wires carry currents of {a} A and {b} A in {'the same direction' if same else 'opposite directions'}. What can you say about the forces between them?", f"They {'attract' if same else 'repel'} each other with equal forces", [f"They {'repel' if same else 'attract'} each other with equal forces", f"They {'attract' if same else 'repel'} each other, and the force on the wire with the {'greater' if a != b else 'first'} current is greater" if a != b else "There is no force between them", f"They {'repel' if same else 'attract'} each other, and the forces are different"], "Parallel currents attract, opposite ones repel. By Newton's third law the forces are equal.")
@tpl("pz_fdir", 2)
def _(R):
    v = R.choice(list(DIR)); b = R.choice([z for z in DIR if z not in (v, neg(v))]); w = R.randrange(3); f = crs(v, b)
    if w == 0: return dirq(R, f"An electron moves {LOW[v]} in a magnetic field that points {LOW[b]}. Where does the magnetic force on it point?", neg(f), f"For a positive charge $\\vec{{v}} \\times \\vec{{B}}$ points {LOW[f]}. The electron is negative, so the force is opposite.", f"e{v}{b}")
    if w == 1: return dirq(R, f"A wire with a current that flows {LOW[v]} is in a magnetic field that points {LOW[b]}. Where does the magnetic force on the wire point?", f, "Right-hand rule: fingers along the current, curl them toward the field, and the thumb shows the force.", f"w{v}{b}")
    return dirq(R, f"A positive particle moves {LOW[v]}, and the magnetic force on it points {LOW[f]}. Where does the magnetic field point? It is perpendicular to the velocity.", b, "Try each direction with the right-hand rule $\\vec{F} = q\\vec{v} \\times \\vec{B}$.", f"b{v}{b}")
deck("pz_fdeck", 1, [
 ("A particle flies in a uniform magnetic field. What can the magnetic force change?", "Only the direction of its velocity", ["Only its speed", "Its speed and direction", "Its charge"], "The force is always perpendicular to the velocity, so it does no work."),
 ("A charged particle is at rest in a magnetic field. What force does the field put on it?", "No force", ["A force along the field", "A force perpendicular to the field", "A force against the field"], "$F = qvB\\sin\\theta$ with $v = 0$."),
 ("A proton and an electron fly at the same velocity into the same field at a right angle. How do their paths differ?", "They turn in opposite directions, and the circle of the proton is larger", ["They turn in the same direction, and the circle of the proton is larger", "They turn in opposite directions with equal circles", "They turn in the same direction with equal circles"], "$r = \\frac{mv}{qB}$: the proton is heavier, and the signs of the charges are different."),
 ("A charged particle flies at an angle of 60° to a uniform magnetic field. What is its path?", "A spiral along the field", ["A circle", "A straight line", "A parabola"], "The velocity along the field does not change, and the perpendicular part makes a circle."),
 ("A current flows through a wire that is parallel to the magnetic field. What is the magnetic force on the wire?", "Zero", ["$BIl$", "$\\frac{BIl}{2}$", "It depends on the sign of the current"], "$\\sin 0^\\circ = 0$."),
 ("A flat coil with a current can turn freely in a uniform magnetic field. How does it turn?", "Until its plane is perpendicular to the field", ["Until its plane is parallel to the field", "It rotates without stopping", "It does not turn"], "The torque is zero when the field passes through the coil at a right angle to its plane."),
 ("An electric and a magnetic field act on a charge at rest. What happens at the first moment?", "Only the electric field pushes it", ["Only the magnetic field pushes it", "Both push it", "Neither pushes it"], "The magnetic force needs motion."),
 ("The speed of a particle that moves in a circle in a magnetic field doubles. What happens to the time of one turn?", "It does not change", ["It doubles", "It becomes half as long", "It becomes 4 times as long"], "$T = \\frac{2\\pi m}{qB}$: the circle is twice as long, and the speed is twice as high."),
 ("How can you find the sign of the charge of an unknown particle in a magnetic field?", "By the side to which it turns", ["By the radius of its circle", "By the time of one turn", "By the change of its speed"], "Opposite charges feel opposite forces."),
])

# ---- 4.3 induction ----
@tpl("pz_irail", 3)
def _(R):
    b, l, v, r, w = R.choice([F(1, 5), F(1, 2), F(2, 5), 1, F(3, 5), 2]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), 1]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 2), 1, 2, 4, 5, 10]), R.randrange(4); e = b * l * v; i = e / r; f = b * i * l; p = i * i * r
    if not all(map(ok, (e, i, f, p))): return None
    S = f"A metal rod slides at {v} m/s along two parallel rails {n_(l)} m apart. The rails are connected by a resistor of {n_(r)} Ω, and a magnetic field of {n_(b)} T is perpendicular to their plane. "
    if w == 0: return an(R, S + "What is the current in the circuit?", i, [e if r != 1 else 2 * e, i * 2, e * r if r != 1 else e / 2], f"$\\mathcal{{E}} = Blv = {n_(e)}$ V, $I = \\frac{{\\mathcal{{E}}}}{{R}} = {n_(i)}$.", A_)
    if w == 1: return an(R, S + "What force is needed to keep the speed constant?", f, [f * 2, b * i if l != 1 else f / 2, f / 2], f"$\\mathcal{{E}} = Blv = {n_(e)}$ V, $I = {n_(i)}$ A. The magnetic force $BIl = {n_(f)}$ N slows the rod, so the same force must pull it.", N)
    if w == 2: return an(R, S + "How much heat does the resistor give every second?", p, [p / 2, p * 2, i if i != p else 3 * p], f"$\\mathcal{{E}} = Blv = {n_(e)}$ V, $P = \\frac{{\\mathcal{{E}}^2}}{{R}} = {n_(p)}$ W. It is equal to the power $Fv$ of the force that pulls the rod.", J)
    k = R.choice([2, 3]); return ratio(R, S + f"How does the force that is needed to keep the speed constant change if the speed becomes {k} times greater?", k, [k * k, 1, F(1, k)], "$F = BIl = \\frac{B^2l^2v}{R}$ is proportional to the speed. (The power is proportional to its square.)")
@tpl("pz_iloop", 2)
def _(R):
    n, a, b1, b2, t, r, w = R.choice([1, 10, 20, 50, 100, 200]), R.choice([10, 20, 40, 50, 100, 200]), R.choice([0, F(1, 10), F(1, 5), F(1, 2)]), R.choice([F(3, 10), F(2, 5), F(1, 2), F(3, 5), 1]), R.choice([F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(1, 2)]), R.choice([1, 2, 4, 5, 10]), R.randrange(2); e = n * F(a, 10000) * abs(b2 - b1) / t; i = e / r
    if b1 == b2 or not ok(e) or e < F(1, 1000): return None
    co_ = "single loop" if n == 1 else f"coil of {n} turns"; S = f"A {co_} with an area of {a} cm² is perpendicular to a magnetic field. The field changes evenly from {n_(b1)} T to {n_(b2)} T in {n_(t)} s. "
    if w == 0: return an(R, S + "What EMF is induced?", e, [e / n if n > 1 else 2 * e, e * 10, n * F(a, 10000) * b2 / t if b1 else e / 2], f"$\\mathcal{{E}} = N\\frac{{\\Delta B \\cdot A}}{{\\Delta t}} = {n} \\cdot \\frac{{{n_(abs(b2 - b1))} \\cdot {n_(F(a, 10000))}}}{{{n_(t)}}} = {n_(e)}$.", V_)
    return an(R, S + f"The resistance is {r} Ω. What current flows?", i, [i / n if n > 1 else 2 * i, i * 10, e if r != 1 else i / 2], f"$\\mathcal{{E}} = N\\frac{{\\Delta B \\cdot A}}{{\\Delta t}} = {n_(e)}$ V, $I = \\frac{{\\mathcal{{E}}}}{{R}} = {n_(i)}$.", A_) if ok(i) else None
@tpl("pz_idir", 2)
def _(R):
    into, grow, w = R.random() < .5, R.random() < .5, R.randrange(4); cw = into != grow   # into & growing -> counterclockwise
    wh = [f"The magnetic field through a wire loop on the page points {'into' if into else 'out of'} the page and becomes {'stronger' if grow else 'weaker'}.", f"A wire loop on the page {'moves into' if grow else 'leaves'} a region where the magnetic field points {'into' if into else 'out of'} the page.", f"The magnetic field points {'into' if into else 'out of'} the page. A wire loop on the page is {'stretched, so its area grows' if grow else 'squeezed, so its area becomes smaller'}.", f"A magnet is behind the page, and its {'south' if into else 'north'} pole is turned toward a wire loop on the page. The magnet {'comes closer to' if grow else 'moves away from'} the loop."][w]
    return mc(wh + " What is the direction of the induced current, as you look at the page?", "Clockwise" if cw else "Counterclockwise", ["Counterclockwise" if cw else "Clockwise", "There is no current", "It changes its direction all the time"], f"The flux {'into' if into else 'out of'} the page {'grows' if grow else 'falls'}, so the field of the induced current points {'out of' if cw != True else 'into'} the page. By the right-hand rule the current is {'clockwise' if cw else 'counterclockwise'}.", key=f"{w}{into}{grow}")
@tpl("pz_iflux", 1)
def _(R):
    b, a, g, w = R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), 1, 2]), R.choice([10, 20, 50, 100, 200, 400, 500]), R.choice([0, 60, 37, 53, 90]), R.randrange(2); c = {0: F(1), 60: F(1, 2), 37: F(4, 5), 53: F(3, 5), 90: F(0)}[g]; f = b * a * c / 10
    if c == 0: return mc(f"The plane of a loop with an area of {a} cm² is parallel to a magnetic field of {n_(b)} T. What is the magnetic flux through the loop?", "$0$", [f"${n_(b * a / 10)}$ mWb", f"${n_(b * a / 20)}$ mWb", f"${n_(b * a)}$ mWb"], "The field lines do not pass through the loop: $\\Phi = BA\\cos 90^\\circ = 0$.")
    return an(R, f"A loop with an area of {a} cm² is in a magnetic field of {n_(b)} T. The angle between the field and the normal to the loop is {g}°" + (f" ($\\cos {g}^\\circ = {n_(c)}$)" if g else "") + ". What is the magnetic flux?", f, [f / c if g else 2 * f, f * 10, f / 10], f"$\\Phi = BA\\cos\\theta = {n_(b)} \\cdot {n_(F(a, 10000))} \\cdot {n_(c)} = {n_(f / 1000)}$ Wb $= {n_(f)}$ mWb.", U("mWb")) if ok(f) else None
deck("pz_ideck", 1, [
 ("When is an EMF induced in a loop?", "When the magnetic flux through it changes", ["When it is in a strong magnetic field", "When the flux through it is large", "Only when it touches a magnet"], "$\\mathcal{E} = -\\frac{\\Delta\\Phi}{\\Delta t}$."),
 ("A loop moves at a constant velocity inside a large uniform magnetic field, without rotation. What is the induced current?", "Zero", ["It is constant and not zero", "It grows with time", "It depends on the direction of the field"], "The flux through the loop does not change."),
 ("What does the minus sign in Faraday's law mean?", "The induced current acts against the change of the flux", ["The EMF is always negative", "The flux always falls", "The current flows from minus to plus"], "This is Lenz's law. It follows from conservation of energy."),
 ("A magnet falls through a long copper pipe. Why does it fall slowly?", "The induced currents in the pipe create a field that slows it down", ["Copper is attracted to a magnet", "The air in the pipe becomes thicker", "The magnet touches the walls"], "The energy of the magnet turns into heat in the pipe."),
 ("How does a generator in a power plant work?", "A coil turns in a magnetic field, and the flux through it changes", ["A current heats the coil", "A battery gives a current to the coil", "Friction gives the coil a charge"], "Mechanical energy turns into electric energy."),
 ("Why do transformers need an alternating current?", "Only a changing current gives a changing flux in the second coil", ["A direct current is always too weak", "A direct current melts the coil", "An alternating current has no resistance"], "With a constant current the flux is constant and no EMF is induced."),
 ("A magnet is pushed into a coil twice as fast as before. What changes?", "The induced EMF is greater", ["The change of the flux is greater", "The direction of the current changes", "Nothing changes"], "The change of the flux is the same, but it takes less time."),
 ("A loop enters a uniform field, moves inside it and leaves it at a constant speed. When is there a current?", "While it enters and while it leaves, in opposite directions", ["Only while it is completely inside", "All the time, in one direction", "While it enters and while it leaves, in the same direction"], "The flux grows while it enters and falls while it leaves."),
 ("A metal ring hangs on a thread. A magnet quickly moves away from it. What does the ring do?", "It follows the magnet", ["It moves away from the magnet", "It stays at rest", "It starts to spin"], "The induced current acts against the decrease of the flux."),
])

# ---- 5.1 reflection ----
@tpl("pz_otwo", 2)
def _(R):
    a, w = R.choice([60, 70, 80, 90, 100, 110, 120]), R.randrange(2); i = R.choice([10, 15, 20, 25, 30, 35, 40, 45, 50, 55]); j = a - i
    if not 5 <= j < 85 or i == j or i + a <= 90: return None
    if w == 0: return an(R, f"Two plane mirrors meet at an angle of {a}°. A ray hits the first mirror at an angle of incidence of {i}° and then the second one. What is its angle of incidence on the second mirror?", j, [i, 90 - i if 90 - i != j else a, 180 - a - i if 180 - a - i > 0 else a], f"The ray and the mirrors form a triangle with the angles {a}°, $90^\\circ - {i}^\\circ$ and $90^\\circ - x$. The sum is 180°, so $x = {a}^\\circ - {i}^\\circ = {j}^\\circ$.", "°")
    return mc(f"Two plane mirrors meet at a right angle. A ray hits one of them at an angle of incidence of {i}°, and then the other one. What can you say about the last ray?", "It is parallel to the first ray and goes back", ["It is perpendicular to the first ray", f"It makes an angle of {i}° with the first ray", f"It makes an angle of {2 * i}° with the first ray"], f"The ray turns by $180^\\circ - 2 \\cdot {i}^\\circ$ and then by $180^\\circ - 2(90^\\circ - {i}^\\circ)$, together by 180°.")
@tpl("pz_orot", 2)
def _(R):
    a, i, w = R.choice([5, 8, 10, 12, 15, 20, 25]), R.choice([10, 15, 20, 25, 30, 35, 40, 45]), R.randrange(2)
    if w: return an(R, f"A ray falls on a plane mirror. The mirror turns by {a}°, and the ray does not move. By what angle does the reflected ray turn?", 2 * a, [a, F(a, 2), 3 * a], f"The normal turns by {a}°, so both the angle of incidence and the angle of reflection change by {a}°. Together it is {2 * a}°.", "°")
    return an(R, f"The angle between an incident ray and the reflected ray is {2 * i}°. The mirror turns so that the angle of incidence grows by {a}°. What is the angle between the rays now?", 2 * (i + a), [2 * i + a, i + a, 2 * i], f"The angle of incidence was {i}° and becomes {i + a}°. The angle between the rays is twice as large: {2 * (i + a)}°.", "°")
@tpl("pz_oimg", 1)
def _(R):
    d_, v, w = R.choice([F(1, 2), F(4, 5), 1, F(6, 5), F(3, 2), 2, F(5, 2), 3, 4, 5, 6]), R.choice([F(1, 2), 1, F(3, 2), 2, 3]), R.randrange(5)
    if w == 0: return an(R, f"A person stands {n_(d_)} m in front of a plane mirror. How far from the person is the image?", 2 * d_, [d_, d_ / 2, 3 * d_], "The image is as far behind the mirror as the object is in front of it.", M)
    if w == 1: return an(R, f"A person walks toward a plane mirror at {n_(v)} m/s. How fast do the person and the image come closer to each other?", 2 * v, [v, v / 2, 4 * v], "The image also moves toward the mirror, at the same speed.", MS)
    if w == 2: return an(R, f"A person is {n_(2 * d_)} m away from their own image in a plane mirror. How far is the mirror from the person?", d_, [2 * d_, d_ / 2, 4 * d_], "The mirror is halfway between the object and the image.", M)
    if w == 3: x = R.choice([F(1, 2), 1, 2]); return an(R, f"A person is {n_(d_ + x)} m from a plane mirror and comes {n_(x)} m closer to it. What is the distance between the person and the image now?", 2 * d_, [d_, 2 * d_ + x, 2 * (d_ + x)], f"The distance to the mirror is ${n_(d_ + x)} - {n_(x)} = {n_(d_)}$ m, and the image is twice as far.", M)
    h = R.choice([150, 160, 164, 170, 172, 176, 180, 184, 190]); return an(R, f"A person is {h} cm tall. What is the smallest height of a plane mirror on a wall in which they can see themselves from head to foot?", F(h, 2), [h, F(h, 4), F(3 * h, 4)], "The rays from the feet and from the top of the head reflect halfway between these points and the eyes. So half of the height is enough, at any distance.", CM)
deck("pz_odeck", 1, [
 ("What kind of image does a plane mirror give?", "Virtual, upright, the same size", ["Real, upright, the same size", "Virtual, upside down, the same size", "Virtual, upright, smaller"], "The rays only seem to come from behind the mirror."),
 ("Why can you not see yourself in a white wall, although it reflects almost all the light?", "It reflects the light in all directions", ["It absorbs the light", "It changes the color of the light", "The law of reflection does not work for it"], "This is diffuse reflection. Each small part of the rough wall obeys the law of reflection."),
 ("From which line do we measure the angle of incidence?", "From the normal to the surface", ["From the surface", "From the reflected ray", "From the horizontal"], "The normal is perpendicular to the surface."),
 ("A ray falls on a mirror along the normal. Where does the reflected ray go?", "Back along the same line", ["Along the mirror", "Perpendicular to the incident ray", "Through the mirror"], "The angle of incidence is 0°, so the angle of reflection is 0° too."),
 ("What does not change when light reflects from a mirror?", "Its frequency and its speed", ["Its direction", "Only its frequency, the speed falls", "Only its speed, the frequency falls"], "The light stays in the same medium."),
 ("You move away from a plane mirror. What happens to the size of your image?", "The size of the image does not change", ["The image becomes smaller than you", "The image becomes larger than you", "The image becomes upside down"], "The image is always the same size as the object. It only looks smaller, because it is farther away."),
 ("Where do the incident ray, the reflected ray and the normal lie?", "In one plane", ["In two perpendicular planes", "On one line", "In the plane of the mirror"], "This is a part of the law of reflection."),
 ("A candle is in front of a plane mirror. Half of the mirror is covered. What happens to the image?", "The whole image can still be seen from some places", ["Half of the image disappears for everyone", "The image disappears", "The image becomes half as large"], "The position of the image is the same. The rays from every point of the candle still reflect from the open half."),
])

# ---- 5.2 refraction ----
IDX = [("glass", F(3, 2)), ("a plastic", F(5, 4)), ("a heavy glass", F(8, 5)), ("diamond", F(12, 5)), ("a crystal", F(2)), ("a liquid", F(6, 5)), ("a resin", F(15, 10)), ("an oil", F(5, 4))]
@tpl("pz_rspd", 1)
def _(R):
    s, n = R.choice(IDX); v, w = F(30, 1) / n, R.randrange(3); lam = R.choice([360, 400, 420, 450, 480, 500, 540, 600, 630, 660, 720, 750])   # v in 1e7
    if w == 0: return an(R, f"The refractive index of {s} is {n_(n)}. What is the speed of light in it? Take $c = 3 \\times 10^8$ m/s.", v * 10 ** 7, [3 * 10 ** 8 * n, 3 * 10 ** 8, v * 10 ** 7 / n], f"$v = \\frac{{c}}{{n}} = {n_(v * 10 ** 7)}$.", MS)
    if w == 1: return an(R, f"The speed of light in {s} is ${n_(v * 10 ** 7)}$ m/s. What is its refractive index? Take $c = 3 \\times 10^8$ m/s.", n, [1 / n, n * n, n + F(1, 2)], f"$n = \\frac{{c}}{{v}} = {n_(n)}$.")
    l = F(lam) / n; return an(R, f"Light with a wavelength of {lam} nm in air goes into {s} with a refractive index of {n_(n)}. What is its wavelength there?", l, [lam, lam * n, l / n], f"The frequency stays the same and the speed falls: $\\lambda_n = \\frac{{\\lambda}}{{n}} = {n_(l)}$.", NMM) if ok(l) else None
@tpl("pz_rcrit", 2)
def _(R):
    a, b = R.choice([(F(3, 2), F(6, 5)), (F(8, 5), F(6, 5)), (F(8, 5), F(32, 25)), (F(2), F(3, 2)), (F(2), F(13, 10)), (F(12, 5), F(6, 5)), (F(12, 5), F(3, 2)), (F(9, 5), F(27, 20)), (F(17, 10), F(34, 25)), (F(2), F(6, 5)), (F(5, 4), F(1)), (F(2), F(1)), (F(8, 5), F(1)), (F(5, 2), F(3, 2)), (F(5, 2), F(1))]); s = b / a; w = R.choice([0, 0, 1, 1, 1, 2])
    if w == 0: return an(R, f"Light goes from a medium with a refractive index of {n_(a)} to one with {n_(b)}. What is the sine of the critical angle?", s, [1 / a if b != 1 else s / 2, s * s, s / 3], f"At the critical angle the refracted ray goes along the surface: $n_1\\sin\\theta_c = n_2$, $\\sin\\theta_c = \\frac{{{n_(b)}}}{{{n_(a)}}} = {n_(s)}$.") if ok(s) else None
    g = R.choice([20, 30, 37, 45, 50, 53, 60, 70]); sg_ = {20: .342, 30: .5, 37: .6, 45: .707, 50: .766, 53: .8, 60: .866, 70: .94}[g]
    if abs(sg_ - float(s)) < .03 or not ok(s): return None
    tot = sg_ > float(s); back = w == 2
    if back: return mc(f"Light goes from a medium with a refractive index of {n_(b)} to one with {n_(a)} at an angle of incidence of {g}°. Is total internal reflection possible?", "No, because the second medium has a greater refractive index", ["Yes, at this angle", "No, but it is possible at a greater angle", "Yes, at any angle"], "Total internal reflection happens only when light goes toward a medium with a smaller refractive index.")
    return mc(f"Light goes from a medium with a refractive index of {n_(a)} to one with {n_(b)} at an angle of incidence of {g}° ($\\sin {g}^\\circ = {sg_:g}$). What happens at the border?", "All the light is reflected" if tot else "A part of the light passes and bends away from the normal", ["A part of the light passes and bends away from the normal" if tot else "All the light is reflected", "A part of the light passes and bends toward the normal", "All the light passes without bending"], f"$\\sin\\theta_c = \\frac{{{n_(b)}}}{{{n_(a)}}} = {n_(s)}$. Here the sine is {sg_:g}, which is {'greater' if tot else 'smaller'}.")
@tpl("pz_rslab", 3)
def _(R):
    g, n1, n2, n3 = R.choice([30, 37, 53]), 1, R.choice([F(5, 4), F(3, 2), F(8, 5), F(2)]), R.choice([F(6, 5), F(5, 4), F(4, 3), F(8, 5), F(3, 2), F(2), F(1)]); s = {30: F(1, 2), 37: F(3, 5), 53: F(4, 5)}[g]; v = s / n3
    if not ok(v) or n2 == n3: return None
    return an(R, f"A ray goes from air through a flat plate with a refractive index of {n_(n2)} into " + (f"a liquid with a refractive index of {n_(n3)}" if n3 != 1 else "air again") + f". The angle of incidence in air is {g}° ($\\sin {g}^\\circ = {n_(s)}$). What is the sine of the angle between the ray and the normal " + ("in the liquid?" if n3 != 1 else "after the plate?"), v, [s / n2, s / (n2 * n3) if n3 != 1 else s / n2 ** 2, s if n3 != 1 else s * n2 if s * n2 < 1 else s / 2], f"For parallel surfaces $n\\sin\\theta$ is the same in every layer: $1 \\cdot {n_(s)} = {n_(n3)}\\sin\\theta$, $\\sin\\theta = {n_(v)}$. The plate does not matter" + (": the ray leaves it parallel to the first ray." if n3 == 1 else "."))
@tpl("pz_rbend", 1)
def _(R):
    a, b = R.sample([F(1), F(6, 5), F(4, 3), F(3, 2), F(8, 5), F(9, 5), F(2), F(12, 5)], 2); f = lambda z: "1.33" if z == F(4, 3) else n_(z); up = b > a; w = R.randrange(2)
    if w: return mc(f"Light goes from a medium with a refractive index of {f(a)} into a medium with {f(b)}, not along the normal. What happens?", f"It {'slows down and bends toward' if up else 'speeds up and bends away from'} the normal", [f"It {'speeds up and bends away from' if up else 'slows down and bends toward'} the normal", f"It {'slows down and bends away from' if up else 'speeds up and bends toward'} the normal", "It keeps its speed and its direction"], f"$v = \\frac{{c}}{{n}}$ and $n_1\\sin\\theta_1 = n_2\\sin\\theta_2$: a {'greater' if up else 'smaller'} index means a {'smaller' if up else 'greater'} speed and angle.")
    return mc(f"Light goes from a medium with a refractive index of {f(a)} into a medium with {f(b)}. What happens to its wavelength and its frequency?", f"The wavelength becomes {'shorter' if up else 'longer'}, the frequency stays the same", [f"The wavelength becomes {'longer' if up else 'shorter'}, the frequency stays the same", f"The wavelength stays the same, the frequency becomes {'lower' if up else 'higher'}", "Both stay the same"], f"The source sets the frequency. The speed {'falls' if up else 'grows'}, and $\\lambda = \\frac{{v}}{{f}}$ changes with it.")
deck("pz_rdeck", 1, [
 ("Why does a prism split white light into colors?", "The refractive index of glass is different for different wavelengths", ["Glass adds color to the light", "The colors have different amplitudes", "The prism changes the frequency of the light"], "This is dispersion. Violet light bends the most."),
 ("How does light stay inside an optical fiber?", "By total internal reflection", ["By diffraction", "By absorption", "By a mirror layer of metal"], "The core has a greater refractive index than the layer around it."),
 ("A straw in a glass of water looks broken. Why?", "Light bends when it goes from water to air", ["Light bends around the straw", "The water bends the straw", "Light reflects from the straw twice"], "The brain continues the rays along straight lines."),
 ("When does a ray pass a border between two media without bending?", "When it goes along the normal", ["When it goes along the border", "When the angle of incidence is 45°", "Never"], "$\\sin 0^\\circ = 0$ on both sides of Snell's law."),
 ("A fish looks up from the water. Where does it see a bird above the water?", "Higher than it really is", ["Lower than it really is", "Exactly where it is", "Below the water"], "The rays become steeper when they enter the water, so the bird seems to be higher."),
 ("What happens to light at the border of glass and air when it does not fall along the normal and the angle is less than the critical one?", "A part is reflected and a part is refracted", ["All of it is refracted", "All of it is reflected", "All of it is absorbed"], "Partial reflection happens at every border."),
 ("What does a refractive index of 1.5 mean?", "Light is 1.5 times slower there than in a vacuum", ["Light is 1.5 times faster there than in a vacuum", "The medium is 1.5 times denser than air", "The angle of refraction is always 1.5 times smaller"], "$n = \\frac{c}{v}$."),
 ("Can a refractive index be less than 1 for visible light in glass or water?", "No, light in them is slower than in a vacuum", ["Yes, in all liquids", "Yes, for red light", "Yes, when the medium is hot"], "$n = \\frac{c}{v}$ and $v < c$."),
])

# ---- 5.3 lenses and mirrors ----
def lensq(f, o): return None if F(o) == f else f * F(o) / (o - f)
@tpl("pz_lmirr", 2)
def _(R):
    f, o, w = R.choice([5, 10, 12, 15, 20, 24, 30, 40]), R.choice([6, 10, 15, 18, 20, 24, 25, 30, 36, 40, 50, 60, 75, 80, 90, 120]), R.choice([0, 1, 1, 1, 2, 2, 3, 3])
    if w == 0: return an(R, f"A concave mirror has a radius of curvature of {2 * f} cm. What is its focal length?", f, [2 * f, 4 * f, F(f, 2)], f"$f = \\frac{{R}}{{2}} = {f}$.", CM)
    i = lensq(F(f), o)
    if i is None or not ok(i): return None
    if w == 1 and i > 0: return an(R, f"An object is {o} cm from a concave mirror with a focal length of {f} cm. How far from the mirror is the image?", i, [F(f * o, f + o) if ok(F(f * o, f + o)) else 2 * i, abs(o - f), f], f"$\\frac{{1}}{{d_i}} = \\frac{{1}}{{{f}}} - \\frac{{1}}{{{o}}}$, $d_i = {n_(i)}$: a real image in front of the mirror.", CM)
    if w == 2 and i < 0: return mc(f"An object is {o} cm from a concave mirror with a focal length of {f} cm. Where is the image, and what is it like?", f"${n_(-i)}$ cm behind the mirror, virtual and upright", [f"${n_(-i)}$ cm in front of the mirror, real and upside down", f"${n_(-i)}$ cm behind the mirror, virtual and upside down", f"${n_(-i)}$ cm in front of the mirror, real and upright"], f"$\\frac{{1}}{{d_i}} = \\frac{{1}}{{{f}}} - \\frac{{1}}{{{o}}}$, $d_i = -{n_(-i)}$ cm. The minus sign means a virtual image behind the mirror.")
    if w == 3: v = F(f * o, f + o); return an(R, f"An object is {o} cm from a convex mirror with a focal length of {f} cm (negative in the formula). How far behind the mirror is the image?", v, [abs(i), f, o if o != f else 3 * v], f"$\\frac{{1}}{{d_i}} = -\\frac{{1}}{{{f}}} - \\frac{{1}}{{{o}}}$, $d_i = -{n_(v)}$: a virtual image.", CM) if ok(v) else None
@tpl("pz_lmag", 1)
def _(R):
    o, k, h, w = R.choice([5, 10, 12, 15, 20, 30, 40, 60]), R.choice([F(1, 4), F(1, 2), 2, 3, 4, F(1, 5), F(3, 2), F(5, 2), 5, 1]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.randrange(3); i = o * k
    if not ok(i) or not ok(h * k): return None
    if w == 0: return an(R, f"An object {h} cm high is {o} cm from a lens, and its image is {n_(i)} cm from the lens. How high is the image?", h * k, [h / F(k) if k != 1 else 2 * h, h if k != 1 else F(h, 2), h * k * 2], f"$\\frac{{h_i}}{{h_o}} = \\frac{{d_i}}{{d_o}} = \\frac{{{n_(i)}}}{{{o}}}$, $h_i = {n_(h * k)}$.", CM)
    if w == 1: return an(R, f"An object is {o} cm from a lens. Its real image is {n_(k)} times as high as the object. How far is the image from the lens?" if k != 1 else f"An object is {o} cm from a lens. Its real image has the same size as the object. How far is the image from the lens?", i, [o / F(k) if k != 1 else 2 * o, o + i, i / 2], f"$\\frac{{d_i}}{{d_o}} = {n_(k)}$, $d_i = {n_(i)}$.", CM)
    return an(R, f"An object {h} cm high has an image {n_(h * k)} cm high. What is the size of the magnification?", k, [1 / F(k) if k != 1 else 2, h * k if h * k != k else 2 * k, k * 2], f"$|M| = \\frac{{h_i}}{{h_o}} = \\frac{{{n_(h * k)}}}{{{h}}} = {n_(k)}$.")
@tpl("pz_ldiv", 2)
def _(R):
    f, o, w = R.choice([5, 10, 12, 15, 20, 24, 30, 40, 60]), R.choice([5, 6, 10, 12, 15, 20, 24, 30, 36, 40, 60, 80, 120]), R.randrange(2); v = F(f * o, f + o); m = F(f, f + o)
    if not ok(v): return None
    if w == 0: return an(R, f"An object is {o} cm from a diverging lens with a focal length of $-{f}$ cm. How far from the lens is the virtual image?", v, [abs(lensq(F(f), o)) if o != f else 2 * v, f, o if o != f else 3 * v], f"$\\frac{{1}}{{d_i}} = -\\frac{{1}}{{{f}}} - \\frac{{1}}{{{o}}}$, $d_i = -{n_(v)}$: on the same side as the object, closer to the lens.", CM)
    return an(R, f"An object is {o} cm from a diverging lens with a focal length of $-{f}$ cm. What is the magnification?", m, [1 - m if 2 * m != 1 else 2 * m, 1 / m, m / 2], f"$d_i = -{n_(v)}$ cm, $M = -\\frac{{d_i}}{{d_o}} = \\frac{{{n_(v)}}}{{{o}}} = {n_(m)}$: upright and smaller.") if ok(m) else None
@tpl("pz_lscr", 3)
def _(R):
    f, k, w = R.choice([5, 6, 8, 10, 12, 15, 20, 24, 30]), R.choice([2, 3, 4, 5, F(1, 2), F(1, 3), F(1, 4)]), R.randrange(4); o, i = f * (1 + 1 / F(k)), f * (1 + F(k)); ks = f"\\frac{{1}}{{{n_(1 / F(k))}}}"; big = f"{n_(k)} times larger" if k > 1 else f"{n_(1 / F(k))} times smaller"
    if not (ok(o) and ok(i)): return None
    if w == 0: return an(R, f"A converging lens with a focal length of {f} cm gives a real image {big} than the object. How far is the object from the lens?", o, [i, f, o + i], f"$d_i = {n_(k) if k > 1 else ks}d_o$, so $\\frac{{1}}{{{f}}} = \\frac{{1}}{{d_o}} + \\frac{{1}}{{d_i}}$ gives $d_o = {n_(o)}$.", CM)
    if w == 1: return an(R, f"A converging lens with a focal length of {f} cm gives a real image {big} than the object. What is the distance between the object and the image?", o + i, [i, o, 4 * f if k not in (1,) else 2 * i], f"$d_o = {n_(o)}$ cm and $d_i = {n_(i)}$ cm satisfy $\\frac{{1}}{{f}} = \\frac{{1}}{{d_o}} + \\frac{{1}}{{d_i}}$, and $\\frac{{d_i}}{{d_o}}$ is the magnification. The sum is {n_(o + i)} cm.", CM)
    if k < 1: return None
    v = f * (1 - 1 / F(k))
    if w == 2: return an(R, f"A magnifying glass with a focal length of {f} cm gives a virtual upright image {n_(k)} times larger than the object. How far is the object from the lens?", v, [o, f, i], f"$d_i = -{n_(k)}d_o$: $\\frac{{1}}{{{f}}} = \\frac{{1}}{{d_o}} - \\frac{{1}}{{{n_(k)}d_o}}$, $d_o = {n_(v)}$.", CM) if ok(v) else None
    return an(R, f"An object is {n_(o)} cm from a converging lens, and its sharp image on a screen is {n_(k)} times larger. What is the focal length of the lens?", f, [o * k, o / 2, o * 2], f"$d_i = {n_(k)} \\cdot {n_(o)} = {n_(i)}$ cm, $\\frac{{1}}{{f}} = \\frac{{1}}{{{n_(o)}}} + \\frac{{1}}{{{n_(i)}}}$, $f = {f}$.", CM)
deck("pz_ldeck", 1, [
 ("Where does a ray parallel to the axis go after a converging lens?", "Through the focal point on the other side", ["Through the center of the lens", "Parallel to the axis", "Away from the axis"], "This is how the focal point is defined."),
 ("Where does a ray through the center of a thin lens go?", "Straight on", ["Through the focal point", "Parallel to the axis", "Back to the object"], "The two surfaces near the center are almost parallel."),
 ("The top half of a converging lens is covered. What happens to the real image?", "It is complete, but dimmer", ["Its top half disappears", "Its bottom half disappears", "It disappears"], "Every part of the lens sends light to every point of the image."),
 ("What image can be caught on a screen?", "Only a real one", ["Only a virtual one", "Any image", "Only an upright one"], "The rays really meet only in a real image."),
 ("Which mirror do drivers use on sharp turns of a road, and why?", "A convex one, because it shows a wider area", ["A concave one, because it shows a wider area", "A convex one, because it makes the image larger", "A plane one, because it makes the image smaller"], "A convex mirror always gives a virtual, upright, smaller image."),
 ("Where should a small lamp be to get a parallel beam from a concave mirror?", "At the focal point", ["At the center of curvature", "On the surface of the mirror", "Very far away"], "It is the reverse of a parallel beam that meets at the focal point."),
 ("An object moves from far away toward the focal point of a converging lens. What happens to its real image?", "It moves away from the lens and becomes larger", ["It moves toward the lens and becomes smaller", "It moves away from the lens and becomes smaller", "It does not move"], "$\\frac{1}{d_i} = \\frac{1}{f} - \\frac{1}{d_o}$."),
 ("A glass converging lens is put into water. What happens to its focal length?", "It becomes longer", ["It becomes shorter", "It does not change", "It becomes zero"], "The refractive indexes of glass and water are closer, so the rays bend less."),
 ("A glass concave mirror is put into water. What happens to its focal length for reflection from its front surface?", "It does not change", ["It becomes longer", "It becomes shorter", "The mirror stops working"], "The law of reflection does not depend on the medium."),
 ("A person cannot see distant objects clearly. Their image forms in front of the retina. Which lens helps?", "A diverging one", ["A converging one", "A flat one", "No lens can help"], "It spreads the rays a little, and the image moves back to the retina."),
])
