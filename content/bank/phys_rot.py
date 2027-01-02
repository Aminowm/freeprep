"""Physics, part 4: rotation, orbits, pendulums and flowing liquids for AP Physics 1, and its free-response tasks. English only."""
from .phys import *
from .phys import n_, m_, ok, an, ratio, LAW, X, ANG, trig
from .phys2 import PI
from .calc import frq
G = " Take $g = 10$ m/s²."
SH = [("solid disk", F(1, 2), r"\frac{1}{2}MR^2"), ("thin hoop", F(1), "MR^2"), ("solid sphere", F(2, 5), r"\frac{2}{5}MR^2"), ("hollow sphere", F(2, 3), r"\frac{2}{3}MR^2"), ("solid cylinder", F(1, 2), r"\frac{1}{2}MR^2")]
SPIN = ["A wheel", "A fan", "A turntable", "A grinding disk", "A carousel"]

# ---- 5.1 rotational kinematics ----
@tpl("r_wat", 1)
def _(R):
    w0, a, t, k = R.choice([0, 0, 2, 4, 5, 6, 8, 10, 12]), R.choice([F(1, 2), 1, 2, 3, 4, 5, F(3, 2)]), R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([0, 1, 2]); w = w0 + a * t; o = R.choice(SPIN); st = "starts from rest" if w0 == 0 else f"turns at {w0} rad/s"
    if k == 0: return an(R, f"{o} {st} and speeds up at {n_(a)} rad/s². What is its angular speed after {t} s?", w, [a * t if w0 else w * 2, w0 + a if w0 else F(t) / a, w0 + a * t * t / 2], X("rot", rf"$\omega = \omega_0 + \alpha t = {w0} + {n_(a)} \cdot {t} = {n_(w)}$"), RADS)
    if k == 1: return an(R, f"{o} {st} and reaches {n_(w)} rad/s in {t} s. What is its angular acceleration?", a, [w / t if w0 else 2 * a, (w + w0) / t if w0 else a / 2, a * t], X("rot", rf"$\alpha = \frac{{\omega - \omega_0}}{{t}} = \frac{{{n_(w)} - {w0}}}{{{t}}} = {n_(a)}$"), RADS2)
    return an(R, f"{o} turning at {n_(w)} rad/s slows down evenly at {n_(a)} rad/s². How long does it take to slow to {w0} rad/s?" if w0 else f"{o} turning at {n_(w)} rad/s slows down evenly at {n_(a)} rad/s². How long does it take to stop?", t, [w / a if w0 else 2 * t, F(t, 2), w * a], X("rot", rf"$t = \frac{{{n_(w)} - {w0}}}{{{n_(a)}}} = {t}$"), S)
@tpl("r_theta", 2)
def _(R):
    w0, a, t, k = R.choice([0, 0, 2, 3, 4, 5, 6, 10]), R.choice([1, 2, 3, 4, 5, 6]), R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([0, 1]); th = w0 * t + F(a * t * t, 2); o = R.choice(SPIN)
    if k == 0: return an(R, f"{o} {'starts from rest' if w0 == 0 else f'turns at {w0} rad/s'} and speeds up at {a} rad/s². Through what angle does it turn in {t} s?", th, [w0 * t + a * t * t, F(a * t * t, 2) if w0 else a * t, w0 * t + a * t if w0 else th / 2], X("rot", rf"$\theta = \omega_0t + \frac{{\alpha t^2}}{{2}} = {w0} \cdot {t} + \frac{{{a} \cdot {t}^2}}{{2}} = {n_(th)}$"), RAD)
    if w0: return None
    return an(R, f"{o} starts from rest and turns through {n_(th)} rad in {t} s with constant angular acceleration. What is the acceleration?", a, [th / t, F(a, 2), th / t / t], X("rot", rf"$\alpha = \frac{{2\theta}}{{t^2}} = \frac{{2 \cdot {n_(th)}}}{{{t}^2}} = {a}$"), RADS2)
@tpl("r_w2", 2)
def _(R):
    a, b = R.choice([(0, 4), (0, 6), (0, 8), (0, 10), (0, 12), (0, 20), (2, 4), (2, 6), (3, 5), (4, 8), (5, 10), (6, 10), (2, 10), (4, 12), (10, 20), (5, 15)]), R.choice([1, 2, 3, 4, 5, 8]); th = F(a[1] ** 2 - a[0] ** 2, 2 * b); k = R.choice([0, 1]); o = R.choice(SPIN)
    if not ok(th) or th < 1: return None
    if k == 0: return an(R, f"{o} speeds up from {a[0]} rad/s to {a[1]} rad/s at {b} rad/s². Through what angle does it turn?", th, [2 * th, F(a[1] - a[0], b), F((a[1] - a[0]) ** 2, 2 * b) if a[0] else th / 2], X("v2", rf"$\theta = \frac{{\omega^2 - \omega_0^2}}{{2\alpha}} = \frac{{{a[1]}^2 - {a[0]}^2}}{{2 \cdot {b}}} = {n_(th)}$"), RAD)
    return an(R, f"{o} turns through {n_(th)} rad while it slows evenly from {a[1]} rad/s to {a[0] or 'rest'}{' rad/s' if a[0] else ''}. What is the magnitude of its angular acceleration?", b, [2 * b, F(a[1] - a[0]) / th, F(b, 2)], X("v2", rf"$\alpha = \frac{{{a[1]}^2 - {a[0]}^2}}{{2 \cdot {n_(th)}}} = {b}$"), RADS2)
@tpl("r_link", 1)
def _(R):
    r, w, k = R.choice([F(1, 10), F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(1, 2), F(3, 5), 1, 2]), R.choice([2, 4, 5, 6, 8, 10, 12, 20, 30, 40]), R.choice([0, 1, 2, 3]); v = r * w
    if not ok(v): return None
    if k == 0: return an(R, f"A disk turns at {w} rad/s. What is the speed of a point {n_(r)} m from its axis?", v, [w / r if r != 1 else 2 * v, w * r * r if r != 1 else v / 2, w * w * r], X("rot", rf"$v = \omega r = {w} \cdot {n_(r)} = {n_(v)}$"), MS)
    if k == 1: return an(R, f"A point {n_(r)} m from the axis of a wheel moves at {n_(v)} m/s. What is the angular speed of the wheel?", w, [v * r, 2 * w, F(w, 2)], X("rot", rf"$\omega = \frac{{v}}{{r}} = \frac{{{n_(v)}}}{{{n_(r)}}} = {w}$"), RADS)
    if k == 2: return an(R, f"A wheel with a radius of {n_(r)} m has an angular acceleration of {w} rad/s². What is the tangential acceleration of a point on its rim?", v, [w / r if r != 1 else 2 * v, v / 2, 2 * v], X("rot", rf"$a = \alpha r = {w} \cdot {n_(r)} = {n_(v)}$"), MS2)
    q = R.choice([2, 3, 4]); return mc(f"Two children sit on a merry-go-round that turns at a constant rate. One is {n_(r)} m from the axis, the other is {n_(q * r)} m from it. How do their speeds compare?", f"Equal angular speeds; the outer child's linear speed is ${q}$ times greater", ["Equal angular speeds and equal linear speeds", f"Equal linear speeds; the outer child's angular speed is ${q}$ times greater", f"Equal angular speeds; the outer child's linear speed is ${q * q}$ times greater"], X("rot", rf"$v = \omega r$ and $\omega$ is the same for the whole object, $\frac{{{n_(q * r)}}}{{{n_(r)}}} = {q}$"))
@tpl("r_rev", 1)
def _(R):
    n, k = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30]), R.choice([0, 1, 2])
    if k == 0: return mc(f"A wheel makes {n} full turns. Through what angle does it turn?", f"${PI(2 * n)}$ rad", [f"${PI(n)}$ rad", f"${PI(4 * n)}$ rad", f"${2 * n}$ rad"], rf"One turn is $2\pi$ rad: ${n} \cdot 2\pi = {PI(2 * n)}$.")
    rpm = R.choice([30, 45, 60, 90, 120, 150, 180, 240, 300, 600, 900, 1200]); w = F(rpm, 30)
    if k == 1: return mc(f"A disk makes {rpm} revolutions per minute. What is its angular speed?", f"${PI(w)}$ rad/s", [f"${PI(w / 2)}$ rad/s", f"${PI(2 * w)}$ rad/s", f"${PI(2 * rpm)}$ rad/s"], rf"$\omega = \frac{{2\pi \cdot {rpm}}}{{60}} = {PI(w)}$.")
    t = R.choice([2, 4, 5, 10, 20]); return an(R, f"A disk makes {rpm} revolutions per minute. How many turns does it make in {t} s?", F(rpm * t, 60), [rpm * t, F(rpm, t), F(rpm * t, 30)], rf"${rpm} : 60 \cdot {t} = {n_(F(rpm * t, 60))}$.") if ok(F(rpm * t, 60)) else None
@tpl("r_wgraph", 2)
def _(R):
    a, b, t, k = R.randint(0, 10), R.randint(0, 12), R.choice([2, 4, 5, 6, 8]), R.choice([0, 1])
    if abs(a - b) < 2: return None
    g = plot((0, t), (0, max(a, b) + 1), lines=[[(0, a), (t, b)]], dots=[(0, a), (t, b)], xl="t, s", yl="ω, rad/s"); al = F(abs(b - a), t); th = F((a + b) * t, 2)
    if k == 0: return an(R, "The graph shows the angular velocity of a wheel. What is the magnitude of its angular acceleration?", al, [F(max(a, b), t), th, 2 * al], X("slope", rf"$\frac{{|{b} - {a}|}}{{{t}}} = {n_(al)}$"), RADS2, g=g) if ok(al) else None
    return an(R, f"The graph shows the angular velocity of a wheel. Through what angle does it turn in {t} s?", th, [max(a, b) * t, al if ok(al) else 2 * th, 2 * th], X("area", rf"$\frac{{{a} + {b}}}{{2}} \cdot {t} = {n_(th)}$"), RAD, g=g)

# ---- 5.2 torque and Newton's second law for rotation ----
@tpl("r_torque", 1)
def _(R):
    f, r, a, k = R.choice([5, 10, 20, 25, 30, 40, 50, 60, 80, 100]), R.choice([F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(1, 2), 1, 2]), R.choice([90, 90, 30]), R.choice([0, 1, 2]); t = f * r * (F(1, 2) if a == 30 else 1)
    if not ok(t): return None
    if k == 0: return an(R, f"A force of {f} N acts at the end of a wrench {n_(r)} m long. The angle between the force and the wrench is {a}°. What is the torque?", t, [2 * t, t / 2, f / r if r != 1 else 3 * t], X("torq", rf"$\tau = rF\sin {a}^\circ = {n_(r)} \cdot {f}{' \\cdot 0.5' if a == 30 else ''} = {n_(t)}$"), NMT)
    if a == 30: return None
    if k == 1: return an(R, f"A bolt needs a torque of {n_(t)} N·m. What force perpendicular to a wrench {n_(r)} m long is enough?", f, [t * r if r != 1 else 2 * f, 2 * f, F(f, 2)], X("torq", rf"$F = \frac{{\tau}}{{r}} = \frac{{{n_(t)}}}{{{n_(r)}}} = {f}$"), N)
    q = R.choice([2, 3, 4]); return mc(f"A door is {n_(F(q) * r)} m wide. You push it at a right angle {n_(r)} m from the hinges instead of at its edge. How must the force change to give the same torque?", f"It must be ${q}$ times greater", [f"It must be ${q}$ times smaller", "It can stay the same", f"It must be ${q * q}$ times greater"], X("torq", rf"$\tau = rF$: the arm is ${q}$ times smaller"))
@tpl("r_tnet", 2)
def _(R):
    r1, r2, f1, f2, s = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1]), R.choice([5, 10, 15, 20, 30, 40, 50]), R.choice([5, 10, 15, 20, 30, 40, 50]), R.choice([1, -1]); a, b = r1 * f1, r2 * f2; v = abs(a + s * b)
    if v == 0 or r1 == r2 or not ok(v): return None
    return an(R, f"Two ropes pull a pulley with two rims. A force of {f1} N is tangent to the rim of radius {n_(r1)} m, a force of {f2} N is tangent to the rim of radius {n_(r2)} m. They turn the pulley {'in the same direction' if s == 1 else 'in opposite directions'}. What is the magnitude of the net torque?", v, [abs(a - s * b) or 2 * v, abs(f1 + s * f2) * (r1 + r2) or 3 * v, max(a, b)], X("torq", rf"$|{n_(a)} {'+' if s == 1 else '-'} {n_(b)}| = {n_(v)}$"), NMT)
@tpl("r_alpha", 1)
def _(R):
    i, al, k = R.choice([F(1, 10), F(1, 5), F(1, 2), F(4, 5), 1, 2, 3, 4, 5, 8]), R.choice([2, 3, 4, 5, 6, 8, 10, 20]), R.choice([0, 1, 2]); t = i * al
    if k == 0: return an(R, f"A net torque of {n_(t)} N·m acts on a wheel with a rotational inertia of {n_(i)} kg·m². What is its angular acceleration?", al, [t * i if i != 1 else 2 * al, i / t, 2 * al], X("n2r", rf"$\alpha = \frac{{\tau}}{{I}} = \frac{{{n_(t)}}}{{{n_(i)}}} = {al}$"), RADS2)
    if k == 1: return an(R, f"A wheel with a rotational inertia of {n_(i)} kg·m² has an angular acceleration of {al} rad/s². What is the net torque on it?", t, [al / i if i != 1 else 2 * t, 2 * t, t / 2], X("n2r", rf"$\tau = I\alpha = {n_(i)} \cdot {al} = {n_(t)}$"), NMT)
    tt = R.choice([2, 4, 5, 10]); return an(R, f"A wheel with a rotational inertia of {n_(i)} kg·m² goes from rest to {al * tt} rad/s in {tt} s. What constant net torque acts on it?", t, [i * al * tt, t / tt, 2 * t], X("n2r", rf"$\alpha = \frac{{{al * tt}}}{{{tt}}} = {al}$", rf"$\tau = {n_(i)} \cdot {al} = {n_(t)}$"), NMT)
@tpl("r_pull", 2)
def _(R):
    s, b, fo = R.choice([x for x in SH if x[1] in (F(1, 2), F(1))]); m, r, al = R.choice([1, 2, 3, 4, 5, 8, 10]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(2, 5), F(1, 2)]), R.choice([2, 4, 5, 8, 10, 20]); i = b * m * r * r; f = i * al / r
    if not ok(f): return None
    return an(R, f"A rope is wound around a {s} with a mass of {m} kg and a radius of {n_(r)} m that turns without friction about its center ($I = {fo}$). The rope is pulled with a force of {n_(f)} N. What is the angular acceleration?", al, [al * r, al * b if b != 1 else F(al, 2), 2 * al], X("n2r", rf"$FR = I\alpha$", rf"$\alpha = \frac{{{n_(f)} \cdot {n_(r)}}}{{{n_(i)}}} = {al}$"), RADS2)
@tpl("r_drop", 3)
def _(R):
    m, M_, k = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([2, 4, 6, 8, 10, 12, 16, 20]), R.choice([0, 1]); a = F(10 * m, 1) / (m + F(M_, 2)); T = m * (10 - a)
    if not ok(a) or not ok(T): return None
    st = f"A {m} kg block hangs on a light rope wound around a {M_} kg solid disk that turns without friction ($I = \\frac{{1}}{{2}}MR^2$). The block is released. "
    w = X("n2r", "$mg - T = ma$, $TR = \\frac{1}{2}MR^2 \\cdot \\frac{a}{R}$", rf"$a = \frac{{mg}}{{m + M/2}} = \frac{{{10 * m}}}{{{n_(m + F(M_, 2))}}} = {n_(a)}$")
    if k == 0: return an(R, st + "What is its acceleration?" + G, a, [F(10 * m, m + M_) if ok(F(10 * m, m + M_)) else 2 * a, 10, 20 * m / F(M_) if ok(20 * m / F(M_)) else a / 2], w, MS2)
    return an(R, st + "What is the tension in the rope?" + G, T, [10 * m, m * a, 2 * T], w + rf" $T = {n_(T)}$ N.", N)
@tpl("r_tidea", 1)
def _(R):
    P = [("Where should you push a door to open it with the smallest force?", "At a right angle, as far from the hinges as possible", ["At a right angle, close to the hinges", "Along the door, toward the hinges", "At the middle, at any angle"]), ("A force acts on a wheel along a line through its axis. What is its torque about the axis?", "Zero", ["Equal to the force times the radius", "Equal to half of the force times the radius", "It depends on the mass of the wheel"]), ("The net torque on a spinning wheel is zero. What happens to it?", "It keeps turning at a constant angular velocity", ["It stops at once", "It slows down evenly", "It speeds up evenly"]), ("Two equal and opposite forces act on the opposite ends of a rod, both perpendicular to it. What happens to the rod, which was at rest?", "It starts to turn, but its center of mass stays at rest", ["It stays at rest", "Its center of mass speeds up, and it does not turn", "Its center of mass speeds up, and it turns"]), ("A wrench is made twice as long, and the same force acts at its end at a right angle. What happens to the torque?", "It doubles", ["It becomes half as large", "It does not change", "It becomes four times as large"]), ("Which quantity plays the role of mass in rotational motion?", "Rotational inertia", ["Torque", "Angular velocity", "Angular momentum"])]
    s, r, w = R.choice(P); return mc(s, r, w, "Torque is $\\tau = rF\\sin\\theta$: only the part of the force perpendicular to the arm turns an object, and $\\tau_{net} = I\\alpha$.", once=True)

# ---- 5.3 rotational inertia ----
@tpl("r_points", 1)
def _(R):
    m, M_, l, k = R.choice([1, 2, 3, 4, 5]), R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, F(1, 2), F(4, 5)]), R.choice([0, 1, 2]); l = F(l)
    if k == 0: v = (m + M_) * (l / 2) ** 2; return an(R, f"Small balls of {m} kg and {M_} kg are fixed to the ends of a light rod {n_(l)} m long. What is the rotational inertia about an axis through the middle of the rod, perpendicular to it?", v, [(m + M_) * l * l, (m + M_) * l / 2 if l != 2 else 3 * v, v / 2], X("iner", rf"$I = \sum mr^2 = ({m} + {M_}) \cdot {n_(l / 2)}^2 = {n_(v)}$"), KGM2) if ok(v) else None
    if k == 1: v = M_ * l * l; return an(R, f"Small balls of {m} kg and {M_} kg are fixed to the ends of a light rod {n_(l)} m long. What is the rotational inertia about an axis through the {m} kg ball, perpendicular to the rod?", v, [(m + M_) * l * l, m * l * l if m != M_ else v / 2, M_ * l if l != 1 else 2 * v], X("iner", rf"the ball on the axis adds nothing, $I = {M_} \cdot {n_(l)}^2 = {n_(v)}$"), KGM2) if ok(v) else None
    n = R.choice([3, 4, 6]); r = l; v = n * m * r * r; return an(R, f"{['', '', '', 'Three', 'Four', '', 'Six'][n]} small balls of {m} kg each are fixed to a light hoop with a radius of {n_(r)} m. What is their rotational inertia about the central axis perpendicular to the hoop?", v, [m * r * r, n * m * r if r != 1 else 2 * v, v / 2], X("iner", rf"$I = {n} \cdot {m} \cdot {n_(r)}^2 = {n_(v)}$"), KGM2) if ok(v) else None
@tpl("r_shape", 1)
def _(R):
    s, b, fo = R.choice(SH); m, r = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1, 2]); v = b * m * r * r
    if not ok(v): return None
    return an(R, f"What is the rotational inertia of a {s} with a mass of {m} kg and a radius of {n_(r)} m about its central axis? Use $I = {fo}$.", v, [m * r * r if b != 1 else v / 2, b * m * r if r != 1 else 2 * v, 2 * v], X("iner", rf"$I = {fo.replace('MR^2', '')}{' \\cdot ' if b != 1 else ''}{m} \cdot {n_(r)}^2 = {n_(v)}$"), KGM2)
@tpl("r_axis", 2)
def _(R):
    i, m, d, k = R.choice([F(1, 2), 1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([F(1, 2), 1, 2, F(1, 5), 3]), R.choice([0, 1]); v = i + m * d * d
    if not ok(v): return None
    if k == 0: return an(R, f"The rotational inertia of a {m} kg object about an axis through its center of mass is {n_(i)} kg·m². What is it about a parallel axis {n_(d)} m away?", v, [abs(i - m * d * d) or 2 * v, m * d * d, i + m * d if d != 1 else 3 * v], X("iner", rf"$I = I_{{cm}} + Md^2 = {n_(i)} + {m} \cdot {n_(d)}^2 = {n_(v)}$"), KGM2)
    return an(R, f"The rotational inertia of a {m} kg object about an axis {n_(d)} m from its center of mass is {n_(v)} kg·m². What is it about a parallel axis through the center of mass?", i, [v + m * d * d, v, m * d * d if m * d * d != i else 2 * i], X("iner", rf"$I_{{cm}} = I - Md^2 = {n_(v)} - {m} \cdot {n_(d)}^2 = {n_(i)}$"), KGM2)
@tpl("r_iratio", 1)
def _(R):
    k, j, w = R.choice([2, 3, 4, 5]), R.choice([2, 3, 4]), R.randint(0, 4); wh = "Rotational inertia is proportional to the mass and to the square of the distance from the axis: $I = cMR^2$."
    return [lambda: ratio(R, f"The radius of a disk becomes {k} times greater, the mass stays the same. How does its rotational inertia change?", k * k, [k, 1, F(1, k)], wh), lambda: ratio(R, f"The mass of a disk becomes {k} times greater, the radius stays the same. How does its rotational inertia change?", k, [k * k, 1, F(1, k)], wh), lambda: ratio(R, f"Both the mass and the radius of a hoop become {k} times greater. How does its rotational inertia change?", k ** 3, [k * k, k, 2 * k], wh), lambda: ratio(R, f"The radius of a disk becomes {k} times greater and its mass becomes {j} times smaller. How does its rotational inertia change?", F(k * k, j), [F(k, j), k * k * j, F(1, j)], wh), lambda: ratio(R, f"Two small balls on a light rod are moved {k} times closer to the axis. How does their rotational inertia change?", F(1, k * k), [F(1, k), k, k * k], wh)][w]()
@tpl("r_ifind", 2)
def _(R):
    f, r, al, k = R.choice([2, 4, 5, 6, 8, 10, 12, 20, 30]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(3, 10), F(1, 2)]), R.choice([2, 4, 5, 8, 10, 20]), R.choice([0, 1]); i = f * r / al
    if not ok(i) or i < F(1, 1000): return None
    if k == 0: return an(R, f"A force of {f} N is tangent to the rim of a wheel with a radius of {n_(r)} m. The wheel turns without friction and has an angular acceleration of {al} rad/s². What is its rotational inertia?", i, [f * r * al, F(f, al), 2 * i], X("n2r", rf"$I = \frac{{FR}}{{\alpha}} = \frac{{{f} \cdot {n_(r)}}}{{{al}}} = {n_(i)}$"), KGM2)
    t = R.choice([2, 4, 5]); return an(R, f"A torque of {n_(f * r)} N·m turns a wheel from rest to {al * t} rad/s in {t} s. What is its rotational inertia? Ignore friction.", i, [f * r / (al * t), 2 * i, i * t], X("n2r", rf"$\alpha = {al}$", rf"$I = \frac{{{n_(f * r)}}}{{{al}}} = {n_(i)}$"), KGM2)
@tpl("r_iidea", 1)
def _(R):
    P = [("A solid disk and a thin hoop have the same mass and radius. Which one has the greater rotational inertia about the central axis?", "The hoop, because all of its mass is far from the axis", ["The disk, because its mass is spread over a larger area", "They are equal, because the masses and radii are equal", "It depends on how fast they turn"]), ("About which axis is the rotational inertia of a uniform rod the smallest?", "Through its center", ["Through its end", "A quarter of its length from the end", "It is the same for all parallel axes"]), ("Why does a tightrope walker carry a long pole?", "It increases the rotational inertia, so they tip over more slowly", ["It decreases their weight", "It increases the friction with the rope", "It raises their center of mass"]), ("A figure skater spreads their arms. What happens to their rotational inertia?", "It increases", ["It decreases", "It does not change, because the mass does not change", "It becomes zero"]), ("You hold a hammer and swing it. When is it easiest to start turning?", "When you hold it near the heavy head", ["When you hold it at the end of the handle", "When you hold it at the middle of the handle", "The place does not matter"]), ("What does the rotational inertia of an object NOT depend on?", "Its angular velocity", ["Its mass", "Its shape", "The position of the axis"])]
    s, r, w = R.choice(P); return mc(s, r, w, "$I = \\sum mr^2$: the farther the mass is from the axis, the greater the rotational inertia.", once=True)

# ---- 5.4 equilibrium ----
@tpl("r_seesaw", 1)
def _(R):
    m1, m2, x1, k = R.choice([20, 25, 30, 35, 40, 45, 50, 60]), R.choice([20, 25, 30, 35, 40, 45, 50, 60]), R.choice([1, F(6, 5), F(3, 2), 2, F(9, 5), F(12, 5), F(5, 2), 3]), R.choice([0, 1]); x2 = F(m1) * x1 / m2
    if m1 == m2 or not ok(x2): return None
    if k == 0: return an(R, f"A child of {m1} kg sits {n_(x1)} m from the pivot of a seesaw balanced at its center. How far from the pivot should a child of {m2} kg sit to balance it?", x2, [F(m2) * x1 / m1 if ok(F(m2) * x1 / m1) else 2 * x2, x1, x2 * 2], X("tbal", rf"${m1} \cdot {n_(x1)} = {m2}x$", rf"$x = {n_(x2)}$"), M)
    return an(R, f"A child of {m1} kg sits {n_(x1)} m from the pivot of a balanced uniform seesaw, and another child sits {n_(x2)} m from it on the other side. What is the mass of the second child?", m2, [m1, F(m1) * x2 / x1 if ok(F(m1) * x2 / x1) else 2 * m2, 2 * m2], X("tbal", rf"$m = \frac{{{m1} \cdot {n_(x1)}}}{{{n_(x2)}}} = {m2}$"), KG)
@tpl("r_rodpiv", 2)
def _(R):
    l, M_, p = R.choice([2, 3, 4, 5, 6]), R.choice([2, 4, 5, 6, 8, 10, 12, 20]), None; p = R.choice([F(1, 2), 1, F(1, 4), F(3, 4), F(3, 2)]); d = F(l, 2) - p
    if d <= 0: return None
    m = M_ * d / p
    if not ok(m): return None
    return an(R, f"A uniform rod {l} m long with a mass of {M_} kg rests on a pivot {n_(p)} m from its end. What mass must hang from that end to keep the rod level?", m, [M_ * p / d if ok(M_ * p / d) else 2 * m, M_, M_ * (l - p) / p if ok(M_ * (l - p) / p) else m / 2], X("tbal", f"the weight of the rod acts at its center, {n_(d)} m from the pivot", rf"$m \cdot {n_(p)} = {M_} \cdot {n_(d)}$", rf"$m = {n_(m)}$"), KG)
@tpl("r_cable", 3)
def _(R):
    a = R.choice([30, 37, 53]); s, M_, m = ANG[a][0], R.choice([2, 4, 6, 8, 10, 12, 20]), R.choice([0, 1, 2, 3, 5, 6, 8, 10]); T = (F(M_, 2) * 10 + m * 10) / s
    if not ok(T): return None
    return an(R, f"A uniform horizontal beam with a mass of {M_} kg is hinged to a wall. A cable from its free end goes up to the wall at ${a}^\\circ$ to the beam. {f'A {m} kg sign hangs from the free end. ' if m else ''}What is the tension in the cable? ($\\sin {a}^\\circ = {n_(s)}$)" + G, T, [(M_ * 10 + m * 10) / s, F(M_, 2) * 10 + m * 10, T / 2 if m == 0 else F(M_, 2) * 10 / s], X("tbal", rf"about the hinge $T\sin {a}^\circ \cdot L = {10 * M_} \cdot \frac{{L}}{{2}}{f' + {10 * m}L' if m else ''}$", rf"$T = \frac{{{n_(F(M_, 2) * 10 + m * 10)}}}{{{n_(s)}}} = {n_(T)}$"), N)
@tpl("r_support", 2)
def _(R):
    l, w1, w2, x = R.choice([2, 4, 5, 8, 10]), R.choice([100, 200, 300, 400, 500, 600]), R.choice([100, 200, 300, 400, 600, 800]), None; x = R.randint(1, l - 1); b = F(w1, 2) + F(w2 * x, l); k = R.choice([0, 1])
    if not ok(b) or x * 2 == l: return None
    v = b if k else w1 + w2 - b
    return an(R, f"A uniform bridge {l} m long that weighs {w1} N rests on supports at its ends, left and right. A person who weighs {w2} N stands {x} m from the left end. What is the force of the {'right' if k else 'left'} support?", v, [w1 + w2 - v, F(w1 + w2, 2), F(w1, 2) + w2], X("tbal", rf"about the left end $N_R \cdot {l} = {w1} \cdot {n_(F(l, 2))} + {w2} \cdot {x}$", rf"$N_R = {n_(b)}$", rf"$N_L = {w1 + w2} - {n_(b)} = {n_(w1 + w2 - b)}$"), N)
@tpl("r_eqidea", 1)
def _(R):
    P = [("What conditions must hold for an object to be in static equilibrium?", "The net force and the net torque are both zero", ["Only the net force is zero", "Only the net torque is zero", "The net force is zero, and the net torque is constant"]), ("About which point can you write the torque equation for an object in equilibrium?", "Any point", ["Only the center of mass", "Only the pivot", "Only a point where a force acts"]), ("Why is it convenient to take torques about the hinge?", "The unknown force of the hinge has no torque about it", ["The force of the hinge is always zero", "The weight has no torque about it", "All torques are equal about it"]), ("A uniform board sticks out over the edge of a table. When does it tip over?", "When its center of mass passes the edge", ["When more than a quarter of it sticks out", "When any part of it sticks out", "When two thirds of it stick out, but not earlier"]), ("Where does the weight of a uniform beam act when you write torques?", "At its center", ["At the pivot", "At the end farthest from the pivot", "Equally at both ends"]), ("Two people carry a uniform log at its ends. One moves closer to the middle. What happens to the force on that person?", "It increases", ["It decreases", "It does not change", "It becomes zero"])]
    s, r, w = R.choice(P); return mc(s, r, w, "In equilibrium $\\sum F = 0$ and $\\sum\\tau = 0$ about any point. The weight of a uniform object acts at its center.", once=True)

# ---- 6.1 rotational energy ----
@tpl("r_rke", 1)
def _(R):
    i, w, k = R.choice([F(1, 10), F(1, 5), F(1, 2), F(2, 5), 1, 2, 3, 4, 5, 10]), R.choice([2, 3, 4, 5, 6, 8, 10, 20]), R.choice([0, 1]); e = i * w * w / 2
    if not ok(e): return None
    if k == 0: return an(R, f"A wheel with a rotational inertia of {n_(i)} kg·m² turns at {w} rad/s. What is its rotational kinetic energy?", e, [2 * e, i * w / 2, i * w], X("rke", rf"$K = \frac{{I\omega^2}}{{2}} = \frac{{{n_(i)} \cdot {w}^2}}{{2}} = {n_(e)}$"), J)
    return an(R, f"A wheel turning at {w} rad/s has a kinetic energy of {n_(e)} J. What is its rotational inertia?", i, [i / 2, e / w, 2 * i], X("rke", rf"$I = \frac{{2K}}{{\omega^2}} = \frac{{2 \cdot {n_(e)}}}{{{w}^2}} = {n_(i)}$"), KGM2)
@tpl("r_rkeratio", 1)
def _(R):
    k, j, w = R.choice([2, 3, 4, 5]), R.choice([2, 3, 4]), R.choice([0, 1, 2, 3]); wh = "$K = \\frac{1}{2}I\\omega^2$: the angular speed is squared."
    return [lambda: ratio(R, f"The angular speed of a wheel becomes {k} times greater. How does its rotational kinetic energy change?", k * k, [k, 2 * k, 1], wh), lambda: ratio(R, f"The angular speed of a wheel becomes {k} times smaller. How does its rotational kinetic energy change?", F(1, k * k), [F(1, k), k, 1], wh), lambda: ratio(R, f"The rotational inertia becomes {j} times greater and the angular speed {k} times greater. How does the rotational kinetic energy change?", j * k * k, [j * k, k * k, F(k * k, j)], wh), lambda: ratio(R, f"The rotational inertia becomes {j} times greater and the angular speed {k} times smaller. How does the rotational kinetic energy change?", F(j, k * k), [F(j, k), j * k * k, F(1, k * k)], wh) if j != k * k else None][w]()
@tpl("r_rwork", 2)
def _(R):
    t, th, k = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([2, 4, 5, 8, 10, 15, 20, 25, 50]), R.choice([0, 1, 2]); A = t * th
    if k == 0: return an(R, f"A constant torque of {t} N·m turns a wheel through {th} rad. How much work does it do?", A, [F(t, th), F(A, 2), 2 * A], X("work", rf"$W = \tau\theta = {t} \cdot {th} = {A}$"), J)
    w = R.choice([2, 4, 5, 8, 10, 20]); i = F(2 * A, w * w)
    if k == 1: return an(R, f"A net torque of {t} N·m turns a wheel from rest through {th} rad. Its rotational inertia is {n_(i)} kg·m². What is its angular speed?", w, [w * w, F(w, 2), F(A) / i if ok(F(A) / i) and F(A) / i != w else 2 * w], X("wke", rf"$\tau\theta = \frac{{I\omega^2}}{{2}}$", rf"$\omega = \sqrt{{\frac{{2 \cdot {A}}}{{{n_(i)}}}}} = {w}$"), RADS) if ok(i) else None
    return an(R, f"A motor gives a torque of {t} N·m at an angular speed of {th} rad/s. What is its power?", A, [F(t, th), F(A, 2), 2 * A], X("power", rf"$P = \tau\omega = {t} \cdot {th} = {A}$"), W)
@tpl("r_rodfall", 3)
def _(R):
    l, k = R.choice([F(3, 10), F(6, 5), F(27, 10), F(24, 5), F(3, 40), F(15, 2), F(27, 40)]), R.choice([0, 1]); w2 = 30 / l; w = F(math.isqrt(int(w2 * 10000)), 100)
    if w * w != w2: return None
    if k == 0: return an(R, f"A uniform rod {n_(l)} m long is hinged at one end and released from a horizontal position ($I = \\frac{{1}}{{3}}ML^2$). What is its angular speed when it is vertical?" + G, w, [w * w, w / 2, 2 * w], X("econ", rf"$Mg\frac{{L}}{{2}} = \frac{{1}}{{2}} \cdot \frac{{1}}{{3}}ML^2\omega^2$", rf"$\omega = \sqrt{{\frac{{3g}}{{L}}}} = {n_(w)}$"), RADS)
    return an(R, f"A uniform rod {n_(l)} m long is hinged at one end and released from a horizontal position ($I = \\frac{{1}}{{3}}ML^2$). What is the speed of its free end when it is vertical?" + G, w * l, [w * l / 2, 2 * w * l, w], X("econ", rf"$\omega = \sqrt{{\frac{{3g}}{{L}}}} = {n_(w)}$", rf"$v = \omega L = {n_(w * l)}$"), MS)
@tpl("r_massdrop", 3)
def _(R):
    m, M_, h = R.choice([1, 2, 3, 4, 5, 6]), R.choice([2, 4, 6, 8, 10, 12, 16, 20]), R.choice([F(1, 2), 1, F(4, 5), F(6, 5), F(3, 2), 2, F(5, 2), 3, 4, 5, F(9, 5), F(16, 5)]); v2 = 20 * m * h / (m + F(M_, 2)); q = math.isqrt(int(v2 * 100)); v = F(q, 10)
    if v * v != v2: return None
    return an(R, f"A {m} kg block hangs on a light rope wound around a {M_} kg solid disk that turns without friction ($I = \\frac{{1}}{{2}}MR^2$). It is released from rest. What is its speed after it falls {n_(h)} m?" + G, v, [v * v, 2 * v, v / 2], X("econ", r"$mgh = \frac{mv^2}{2} + \frac{1}{2} \cdot \frac{1}{2}MR^2 \cdot \frac{v^2}{R^2}$", rf"$v^2 = \frac{{2mgh}}{{m + M/2}} = {n_(v2)}$"), MS)
@tpl("r_keidea", 1)
def _(R):
    P = [("A disk and a hoop with equal masses and radii turn at the same angular speed. Which has more kinetic energy?", "The hoop, because its rotational inertia is greater", ["The disk, because its mass is closer to the axis", "They have equal energies", "It depends on the direction of rotation"]), ("The same torque acts on two wheels from rest through the same angle. Wheel A has a greater rotational inertia than wheel B. How do their final kinetic energies compare?", "They are equal", ["A has more", "B has more", "It depends on the radii"]), ("What energy does a fan blade have when it turns about a fixed axis?", "Only rotational kinetic energy", ["Only translational kinetic energy of its center of mass", "Both translational energy of its center of mass and rotational energy", "Only potential energy"]), ("A wheel slows down because of friction in its axle. What is the sign of the work of the friction torque?", "Negative", ["Positive", "Zero", "It changes from positive to negative"])]
    s, r, w = R.choice(P); return mc(s, r, w, "$K = \\frac{1}{2}I\\omega^2$, and the work of a torque is $W = \\tau\\theta = \\Delta K$.", once=True)

# ---- 6.2 angular momentum ----
@tpl("r_L", 1)
def _(R):
    k = R.choice([0, 1, 2]); i, w = R.choice([F(1, 10), F(1, 5), F(1, 2), F(2, 5), 1, 2, 3, 4, 5]), R.choice([2, 3, 4, 5, 6, 8, 10, 20, 30]); l = i * w
    if k == 0: return an(R, f"A wheel with a rotational inertia of {n_(i)} kg·m² turns at {w} rad/s. What is its angular momentum?", l, [i * w * w / 2, w / i if i != 1 else 2 * l, l / 2], X("L", rf"$L = I\omega = {n_(i)} \cdot {w} = {n_(l)}$"), KGM2S)
    m, v, r = R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2, 3, 5]), R.choice([2, 3, 4, 5, 6, 8, 10, 20]), R.choice([F(1, 5), F(1, 2), F(2, 5), F(3, 5), 2, 3, 4]); q = m * v * r
    if k == 1: return an(R, f"A {n_(m)} kg ball moves at {v} m/s in a circle with a radius of {n_(r)} m. What is its angular momentum about the center?", q, [m * v, m * v * r * r, m * v * v * r], X("L", rf"$L = mvr = {n_(m)} \cdot {v} \cdot {n_(r)} = {n_(q)}$"), KGM2S) if ok(q) else None
    return an(R, f"A {n_(m)} kg ball moves in a straight line at {v} m/s and passes {n_(r)} m from a pole. What is its angular momentum about the pole?", q, [m * v, q / 2, m * v / r if ok(m * v / r) else 2 * q], X("L", rf"$L = mvr_\perp = {n_(m)} \cdot {v} \cdot {n_(r)} = {n_(q)}$"), KGM2S) if ok(q) else None
@tpl("r_Limp", 2)
def _(R):
    t, dt, i, w0 = R.choice([F(1, 2), 1, 2, 3, 4, 5, 6, 10]), R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 2), 1, 2, 4, 5]), R.choice([0, 0, 2, 4, 5, 10]); w = w0 + t * dt / i; k = R.choice([0, 1])
    if not ok(w): return None
    if k == 0: return an(R, f"A wheel with a rotational inertia of {n_(i)} kg·m² {'is at rest' if not w0 else f'turns at {w0} rad/s'}. A net torque of {n_(t)} N·m speeds it up for {dt} s. What is its angular speed?", w, [t * dt / i if w0 else w / 2, w0 + t * dt if i != 1 else 2 * w, w0 + t * i if t * i != t * dt / i else 3 * w], X("L", rf"$\tau\Delta t = \Delta L$", rf"$\omega = {w0} + \frac{{{n_(t)} \cdot {dt}}}{{{n_(i)}}} = {n_(w)}$"), RADS)
    return an(R, f"A net torque of {n_(t)} N·m acts on a wheel for {dt} s. By how much does its angular momentum change?", t * dt, [t / dt, t * dt / 2, 2 * t * dt], X("L", rf"$\Delta L = \tau\Delta t = {n_(t)} \cdot {dt} = {n_(t * dt)}$"), KGM2S)
@tpl("r_skater", 1)
def _(R):
    i1, i2, w1, k = R.choice([2, 3, 4, 5, 6, 8]), R.choice([1, 2, F(3, 2), F(5, 2), F(6, 5), F(8, 5)]), R.choice([1, 2, 3, 4, 5, 6]), R.choice([0, 1, 2]); w2 = F(i1) * w1 / i2
    if i2 >= i1 or not ok(w2): return None
    if k == 0: return an(R, f"A figure skater turns at {w1} rad/s with a rotational inertia of {i1} kg·m². They pull in their arms, and the inertia falls to {n_(i2)} kg·m². What is their angular speed now?", w2, [F(i2) * w1 / i1 if ok(F(i2) * w1 / i1) else 2 * w2, w1, w2 / 2 if w2 / 2 != w1 else 3 * w2], X("Lcon", rf"$\omega_2 = \frac{{I_1\omega_1}}{{I_2}} = \frac{{{i1} \cdot {w1}}}{{{n_(i2)}}} = {n_(w2)}$"), RADS)
    q = F(i1) / i2
    if q.denominator > 2: return None
    wh = "No external torque acts, so $L = I\\omega$ stays the same, while $K = \\frac{L^2}{2I}$ grows when $I$ falls: the skater's muscles do work."
    if k == 1: return ratio(R, f"A figure skater pulls in their arms, and their rotational inertia becomes {n_(q)} times smaller. How does their angular speed change?", q, [1, 1 / q, q * q], wh)
    return ratio(R, f"A figure skater pulls in their arms, and their rotational inertia becomes {n_(q)} times smaller. How does their rotational kinetic energy change?", q, [1, 1 / q, q * q], wh)
@tpl("r_ldrop", 2)
def _(R):
    i1, i2, w1, k = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([1, 2, 3, 4, 5, 6]), R.choice([3, 4, 5, 6, 8, 9, 10, 12, 15, 20]), R.choice([0, 1]); w2 = F(i1 * w1, i1 + i2)
    if not ok(w2): return None
    if k == 0: return an(R, f"A disk with a rotational inertia of {i1} kg·m² turns freely at {w1} rad/s. A second disk at rest, {i2} kg·m², is dropped onto it, and they turn together. What is their angular speed?", w2, [F(i1 * w1, i2) if i1 != i2 else 2 * w2, F(w1, 2) if i1 != i2 else F(w1, 4), w1], X("Lcon", rf"${i1} \cdot {w1} = ({i1} + {i2})\omega$", rf"$\omega = {n_(w2)}$"), RADS)
    e = F(i1 * w1 * w1, 2) - (i1 + i2) * w2 * w2 / 2; return an(R, f"A disk with a rotational inertia of {i1} kg·m² turns freely at {w1} rad/s. A second disk at rest, {i2} kg·m², is dropped onto it, and they turn together. How much kinetic energy is lost?", e, [F(i1 * w1 * w1, 2), (i1 + i2) * w2 * w2 / 2, 2 * e], X("Lcon", rf"$\omega = {n_(w2)}$", rf"$\frac{{{i1} \cdot {w1}^2}}{{2}} - \frac{{{i1 + i2} \cdot {n_(w2)}^2}}{{2}} = {n_(e)}$"), J) if ok(e) else None
@tpl("r_lchild", 3)
def _(R):
    I_, m, r, v, k = R.choice([50, 100, 120, 150, 200, 240, 300, 400]), R.choice([20, 25, 30, 40, 50]), R.choice([1, 2, F(3, 2)]), R.choice([2, 3, 4, 5]), R.choice([0, 1]); w = m * v * r / (I_ + m * r * r)
    if k == 0: return an(R, f"A {m} kg child runs at {v} m/s along a tangent to a resting merry-go-round and jumps onto its rim. The merry-go-round has a radius of {n_(r)} m and a rotational inertia of {I_} kg·m². What is its angular speed after that?", w, [m * v * r / F(I_), F(v) / r, w / 2], X("Lcon", rf"$mvr = (I + mr^2)\omega$", rf"$\omega = \frac{{{n_(m * v * r)}}}{{{n_(I_ + m * r * r)}}} = {n_(w)}$"), RADS) if ok(w) else None
    w0 = R.choice([1, 2, 3, 4, F(3, 2)]); w1 = (I_ + m * r * r) * w0 / F(I_); return an(R, f"A {m} kg child stands on the rim of a merry-go-round that turns freely at {n_(w0)} rad/s. Its radius is {n_(r)} m, its rotational inertia without the child is {I_} kg·m². The child walks to the center. What is the angular speed now?", w1, [w0, I_ * w0 / F(I_ + m * r * r), 2 * w1], X("Lcon", rf"$(I + mr^2)\omega_0 = I\omega$", rf"$\omega = \frac{{{n_(I_ + m * r * r)} \cdot {n_(w0)}}}{{{I_}}} = {n_(w1)}$"), RADS) if ok(w1) else None
@tpl("r_lidea", 1)
def _(R):
    P = [("When is the angular momentum of a system conserved?", "When the net external torque on it is zero", ["When the net external force on it is zero", "When its kinetic energy does not change", "Always"]), ("A ball on a string moves in a circle on a smooth table. The string is slowly pulled in through a hole at the center. What happens to the ball's speed?", "It increases", ["It decreases", "It does not change", "It becomes zero"]), ("A person on a stool that turns freely holds a spinning wheel with its axis vertical and turns it upside down. What happens?", "The person starts to turn in the direction the wheel was spinning", ["Nothing", "The person starts to turn against the direction the wheel was spinning", "The wheel stops"]), ("Can an object that moves in a straight line have angular momentum?", "Yes, about any point that is not on its line of motion", ["No, never", "Yes, but only about its center of mass", "Yes, but only while it speeds up"]), ("A planet moves from the farthest to the nearest point of its orbit. What happens to its angular momentum about the star?", "It does not change", ["It increases", "It decreases", "It increases and then decreases"]), ("A spinning star shrinks without losing mass. What happens to its period of rotation?", "It decreases", ["It increases", "It does not change", "It doubles"])]
    s, r, w = R.choice(P); return mc(s, r, w, "$\\tau_{net}\\Delta t = \\Delta L$: with no external torque $L = I\\omega = mvr_\\perp$ stays the same. Gravity of a star points to the star and has no torque about it.", once=True)

# ---- 6.3 rolling ----
ROLL = [(s, b, f) for s, b, f in SH]
@tpl("r_rollv", 1)
def _(R):
    r, w, k = R.choice([F(1, 10), F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(1, 2), F(7, 20)]), R.choice([2, 4, 5, 8, 10, 20, 30, 40]), R.choice([0, 1, 2, 3]); v = r * w
    if not ok(v): return None
    if k == 0: return an(R, f"A wheel with a radius of {n_(r)} m rolls without slipping at {w} rad/s. What is the speed of its center?", v, [w / r, 2 * v, v / 2], X("rot", rf"$v = \omega R = {w} \cdot {n_(r)} = {n_(v)}$"), MS)
    if k == 1: return an(R, f"A wheel with a radius of {n_(r)} m rolls without slipping, and its center moves at {n_(v)} m/s. What is its angular speed?", w, [v * r, 2 * w, F(w, 2)], X("rot", rf"$\omega = \frac{{v}}{{R}} = \frac{{{n_(v)}}}{{{n_(r)}}} = {w}$"), RADS)
    if k == 2: return an(R, f"A wheel rolls without slipping, and its center moves at {n_(v)} m/s. What is the speed of the top point of the wheel relative to the ground?", 2 * v, [v, v / 2, 3 * v], L("The top point moves with the center and turns around it: ") + rf"$v + \omega R = 2v = {n_(2 * v)}$.", MS)
    return mc(f"A wheel rolls without slipping, and its center moves at {n_(v)} m/s. What is the speed of the point that touches the ground?", m_(0) + " m/s", [m_(v) + " m/s", m_(2 * v) + " m/s", m_(v / 2) + " m/s"], "$v - \\omega R = 0$: without slipping this point is at rest for an instant.")
@tpl("r_rollsplit", 2)
def _(R):
    s, b, fo = R.choice(ROLL); k = R.choice([0, 1, 2]); m, v = R.choice([1, 2, 3, 4, 5, 6, 10]), R.choice([1, 2, 3, 4, 5, 6, 10]); e = (1 + b) * m * v * v / F(2)
    fx = lambda q: rf"$\frac{{{F(q).numerator}}}{{{F(q).denominator}}}$"
    if k == 0:
        q = b / (1 + b); ws = [x for x in dict.fromkeys([1 / (1 + b), b if b != 1 else F(1, 4), F(1, 2), F(1, 3), F(2, 7), F(3, 5)]) if x != q][:3]
        return mc(f"A {s} rolls without slipping ($I = {fo}$). What part of its kinetic energy is rotational?", fx(q), [fx(x) for x in ws], X("rke", rf"$\frac{{I\omega^2}}{{2}} = {fx(b).strip('$') if b != 1 else ''} \frac{{Mv^2}}{{2}}$", rf"the part is $\frac{{{n_(b) if b.denominator in (1, 2, 5) else '2/3'}}}{{1 + {n_(b) if b.denominator in (1, 2, 5) else '2/3'}}}$ = {fx(q)}"), once=False)
    if not ok(e): return None
    return an(R, f"A {m} kg {s} rolls without slipping at {v} m/s ($I = {fo}$). What is its total kinetic energy?", e, [F(m * v * v, 2), b * m * v * v / 2 if b != 1 else 2 * e, e * 2], X("rke", rf"$\frac{{Mv^2}}{{2}} + \frac{{I\omega^2}}{{2}} = {n_(F(m * v * v, 2))} + {n_(b * m * v * v / 2)} = {n_(e)}$" if ok(b * m * v * v / 2) else rf"$K = {n_(e)}$"), J)
@tpl("r_rollh", 3)
def _(R):
    s, b, fo = R.choice(ROLL); v, k = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14]), R.choice([0, 1]); h = (1 + b) * F(v * v, 20)
    if not ok(h): return None
    wh = X("econ", rf"$Mgh = \frac{{Mv^2}}{{2}} + \frac{{I}}{{2}} \cdot \frac{{v^2}}{{R^2}}$", rf"$gh = \frac{{{1 + b}}}{{2}}v^2$" if (1 + b).denominator == 1 else rf"$gh = \frac{{{(1 + b).numerator}}}{{{2 * (1 + b).denominator}}}v^2$")
    if k == 0: return an(R, f"A {s} ($I = {fo}$) is released from rest and rolls without slipping down a slope {n_(h)} m high. What is its speed at the bottom?" + G, v, [2 * v, F(v, 2), F(3 * v, 2)], wh, MS)
    return an(R, f"A {s} ($I = {fo}$) rolls without slipping on level ground at {v} m/s and then up a slope. What height does it reach?" + G, h, [F(v * v, 20), b * F(v * v, 20) if b != 1 else 2 * h, 2 * h], wh, M)
@tpl("r_rolla", 3)
def _(R):
    s, b, fo = R.choice(ROLL); a = R.choice([30, 37, 53]); v = 10 * ANG[a][0] / (1 + b); k = R.choice([0, 1])
    if k == 0: return an(R, f"A {s} ($I = {fo}$) rolls without slipping down a slope of ${a}^\\circ$. What is the acceleration of its center? ($\\sin {a}^\\circ = {n_(ANG[a][0])}$)" + G, v, [10 * ANG[a][0], v / 2, 2 * v], X("n2", rf"$Mg\sin {a}^\circ - f = Ma$", r"$fR = I\frac{a}{R}$", rf"$a = \frac{{g\sin {a}^\circ}}{{1 + I/MR^2}} = {n_(v)}$"), MS2) if ok(v) else None
    m = R.choice([1, 2, 3, 4, 5, 6, 7, 10, 14]); f = b * m * v; return an(R, f"A {m} kg {s} ($I = {fo}$) rolls without slipping down a slope of ${a}^\\circ$. What is the force of friction on it? ($\\sin {a}^\\circ = {n_(ANG[a][0])}$)" + G, f, [m * v if b != 1 else 2 * f, 10 * m * ANG[a][0], f / 2], X("n2r", rf"$a = \frac{{g\sin {a}^\circ}}{{1 + I/MR^2}}$", rf"$f = \frac{{Ia}}{{R^2}} = {n_(f)}$"), N) if ok(f) else None
@tpl("r_race", 1)
def _(R):
    O = R.sample(SH[:4], 3); k = R.choice([0, 1, 2]); O.sort(key=lambda x: x[1]); nm = [x[0] for x in O]; show = nm[:]; R.shuffle(show); lst = f"A {show[0]}, a {show[1]} and a {show[2]}"
    if k == 0: return mc(f"{lst} with equal masses and radii are released together at the top of a slope and roll without slipping. Which one reaches the bottom first?", f"The {nm[0]}", [f"The {nm[1]}", f"The {nm[2]}", "They arrive together"], "$a = \\frac{g\\sin\\theta}{1 + I/MR^2}$: the smaller $\\frac{I}{MR^2}$, the faster it goes. In order: solid sphere $\\frac{2}{5}$, disk $\\frac{1}{2}$, hollow sphere $\\frac{2}{3}$, hoop $1$.")
    if k == 1: return mc(f"{lst} with equal masses and radii roll without slipping at the same speed toward a slope. Which one rolls highest?", f"The {nm[2]}", [f"The {nm[1]}", f"The {nm[0]}", "They reach the same height"], "$gh = \\frac{v^2}{2}\\left(1 + \\frac{I}{MR^2}\\right)$: the one with the greatest $\\frac{I}{MR^2}$ has the most energy.")
    return mc(f"{lst} with equal masses and radii are released together at the top of a slope and roll without slipping. Which one has the greatest total kinetic energy at the bottom?", "All are equal", [f"The {x}" for x in nm], "All lose the same potential energy $Mgh$, and static friction does no work.")
@tpl("r_rollidea", 1)
def _(R):
    P = [("Two solid spheres with different masses and radii roll down the same slope without slipping. Which one is faster at the bottom?", "They have the same speed", ["The heavier one", "The larger one", "The smaller one"]), ("How much work does static friction do on a wheel that rolls without slipping down a slope?", "Zero, because the point of contact does not slide", ["Positive, because it turns the wheel", "Negative, because it slows the wheel down", "It is equal to the lost potential energy"]), ("A block slides down a smooth slope, and a ball rolls without slipping down an equally high slope. Which is faster at the bottom?", "The block, because none of its energy goes into rotation", ["The ball, because it also turns", "They are equally fast", "The heavier one"]), ("A ball rolls down a slope without slipping. Which way does friction act on it?", "Up the slope", ["Down the slope", "There is no friction without slipping", "Perpendicular to the slope"]), ("A ball is placed on a frictionless slope and released. How does it move?", "It slides without turning", ["It rolls without slipping", "It turns but does not move down", "It stays at rest"])]
    s, r, w = R.choice(P); return mc(s, r, w, "In rolling without slipping $v = \\omega R$. Only the ratio $\\frac{I}{MR^2}$ matters, not the mass or the size, and friction creates the torque.", once=True)

# ---- 6.4 orbits ----
@tpl("r_orbv", 2)
def _(R):
    q, j, k = *R.choice([(4, 2), (9, 3), (16, 4), (25, 5)]), R.randint(0, 5); wh = "From $\\frac{GMm}{r^2} = \\frac{mv^2}{r}$: $v = \\sqrt{\\frac{GM}{r}}$, $T = 2\\pi\\sqrt{\\frac{r^3}{GM}}$. The mass of the satellite does not matter."
    return [lambda: ratio(R, f"The radius of a satellite's circular orbit becomes {q} times greater. How does its speed change?", F(1, j), [F(1, q), j, q], wh), lambda: ratio(R, f"The radius of a satellite's circular orbit becomes {q} times greater. How does its period change?", j ** 3, [q, F(1, j ** 3), j], wh), lambda: ratio(R, f"The radius of a satellite's circular orbit becomes {q} times smaller. How does its speed change?", j, [q, F(1, j), 1], wh), lambda: ratio(R, f"Two satellites have equal orbits around two planets. The mass of planet A is {q} times the mass of planet B. Compared with the satellite of planet B, how does the speed of the satellite of planet A differ?", j, [q, F(1, j), 1], wh), lambda: ratio(R, f"A satellite is replaced by one with a mass {q} times greater in the same circular orbit. How does the speed change?", 1, [F(1, j), j, q], wh), lambda: ratio(R, f"The radius of a satellite's circular orbit becomes {j} times greater. How does its centripetal acceleration change?", F(1, j * j), [F(1, j), j, 1], wh)][k]()
@tpl("r_kepler", 2)
def _(R):
    a, t, k = *R.choice([(4, 8), (9, 27), (16, 64), (25, 125), (F(1, 4), F(1, 8)), (100, 1000), (36, 216)]), R.choice([0, 1]); T0 = R.choice([1, 2, 3, 4, 5, 10, 12, 20])
    if k == 0: return an(R, f"A moon has a circular orbit with a period of {T0} days. Another moon of the same planet has an orbit with a radius {n_(a)} times as large. What is its period?", T0 * t, [T0 * a, T0 * a * a, T0 * t / 2], X("kep", rf"$T_2 = T_1\left(\frac{{r_2}}{{r_1}}\right)^{{3/2}} = {T0} \cdot {n_(t)} = {n_(T0 * t)}$"), " days") if ok(T0 * t) else None
    return an(R, f"A planet goes around a star like the Sun in {n_(t)} years. What is the radius of its circular orbit in astronomical units?", a, [t, 2 * a, F(a) / 2], X("kep", "$T^2 = a^3$", rf"$a = {n_(t)}^{{2/3}} = {n_(a)}$"), " AU") if ok(t) else None
@tpl("r_ellipse", 2)
def _(R):
    r1, k, v, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([2, 3, 4, 5, F(3, 2), F(5, 2)]), R.choice([2, 4, 5, 6, 8, 10, 12, 15, 20, 30]), R.choice([0, 1]); vf = v / F(k)
    if not ok(vf): return None
    if w == 0: return an(R, f"A comet moves at {v} km/s at the nearest point of its orbit, {r1} × 10⁸ km from the star. What is its speed at the farthest point, {n_(r1 * k)} × 10⁸ km from the star?", vf, [v * k, v / F(k * k) if ok(v / F(k * k)) else 2 * vf, v], X("Lcon", rf"$v_1r_1 = v_2r_2$", rf"$v_2 = \frac{{{v} \cdot {r1}}}{{{n_(r1 * k)}}} = {n_(vf)}$"), " km/s")
    return ratio(R, f"The farthest point of a planet's orbit is {n_(k)} times as far from the star as the nearest point. How does the planet's speed change when it moves from the nearest point to the farthest?", 1 / F(k), [k, 1, 1 / F(k * k)], "Gravity of the star has no torque about it, so $mvr$ is the same at both points.")
@tpl("r_orbE", 3)
def _(R):
    k = R.randint(0, 3); K = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]); U9 = " × 10⁹ J"; wh = "For a circular orbit $K = \\frac{GMm}{2r}$, $U = -\\frac{GMm}{r} = -2K$, $E = K + U = -K$."
    q = lambda v: m_(v) + U9
    if k == 0: return mc(f"The kinetic energy of a satellite in a circular orbit is {K} × 10⁹ J. What is the gravitational potential energy of the system, if it is zero at infinity?", q(-2 * K), [q(-K), q(2 * K), q(-F(K, 2))], wh)
    if k == 1: return mc(f"The kinetic energy of a satellite in a circular orbit is {K} × 10⁹ J. What is the total energy of the system, if the potential energy is zero at infinity?", q(-K), [q(K), q(-2 * K), q(3 * K)], wh)
    if k == 2: return mc(f"The gravitational potential energy of a satellite in a circular orbit is {m_(-2 * K)} × 10⁹ J (zero at infinity). What is its kinetic energy?", q(K), [q(2 * K), q(-K), q(4 * K)], wh)
    return mc(f"The total energy of a satellite in a circular orbit is {m_(-K)} × 10⁹ J (the potential energy is zero at infinity). What extra energy does it need to leave the planet forever?", q(K), [q(2 * K), q(F(K, 2)), q(4 * K)], "To escape, the total energy must become at least zero, so the satellite needs $|E|$.")
@tpl("r_orbidea", 1)
def _(R):
    P = [("What force keeps a satellite in a circular orbit?", "Gravity", ["The force of its engine", "A centrifugal force that balances gravity", "Air resistance"]), ("Why do astronauts in orbit seem weightless?", "They and the station fall toward the Earth with the same acceleration", ["There is no gravity at that height", "The station shields them from gravity", "The Moon's gravity balances the Earth's"]), ("How much work does gravity do on a satellite in a circular orbit?", "Zero, because it is perpendicular to the velocity", ["Positive, because it pulls the satellite down", "Negative, because the satellite is high up", "It is equal to the kinetic energy of the satellite"]), ("A satellite moves in an elliptical orbit. Which quantity of the satellite–planet system is NOT constant?", "The kinetic energy", ["The total mechanical energy", "The angular momentum about the planet", "The mass"]), ("Where on an elliptical orbit is a planet fastest?", "At the point nearest to the star", ["At the point farthest from the star", "Halfway between these points", "Its speed is the same everywhere"]), ("A satellite moves to a higher circular orbit. What happens to its speed and period?", "The speed decreases, the period increases", ["Both increase", "Both decrease", "The speed increases, the period decreases"])]
    s, r, w = R.choice(P); return mc(s, r, w, "Gravity gives the centripetal acceleration: $v = \\sqrt{\\frac{GM}{r}}$. On an ellipse the total energy and the angular momentum are constant, while the speed changes.", once=True)
@tpl("r_orbnum", 2)
def _(R):
    k = R.choice([0, 1, 2]); g, r = R.choice([F(5, 2), F(8, 5), 4, 9, F(49, 10), F(32, 5), 10, F(36, 10), 1]), R.choice([1, F(5, 2), 4, 9, F(8, 5), 2, 10, F(36, 10), F(16, 5), 5]); v2 = g * r; q = math.isqrt(int(v2 * 100)); v = F(q, 10)
    if v * v != v2: return None
    if k == 0: return an(R, f"A satellite moves in a circle with a radius of {n_(r)} × 10⁶ m, where the free-fall acceleration is {n_(g)} m/s². What is its speed?", v * 1000, [v * 500, v * 2000, v2 * 1000 if v2 != v else v * 3000], X("orb", "$g = \\frac{v^2}{r}$", rf"$v = \sqrt{{gr}} = {n_(v * 1000)}$"), MS)
    if k == 1: return an(R, f"A satellite moves at {n_(v * 1000)} m/s in a circular orbit with a radius of {n_(r)} × 10⁶ m. What is its acceleration?", g, [2 * g, g / 2, v / r if ok(v / r) and v / r != g else 3 * g], X("cent", rf"$a = \frac{{v^2}}{{r}} = {n_(g)}$"), MS2)
    m = R.choice([100, 200, 500, 1000, 2000]); return an(R, f"A {m} kg satellite moves at {n_(v * 1000)} m/s in a circular orbit with a radius of {n_(r)} × 10⁶ m. What force of gravity acts on it?", m * g, [2 * m * g, m * g / 2, 10 * m if g != 10 else 4 * m * g], X("orb", rf"$F = \frac{{mv^2}}{{r}} = {n_(m * g)}$"), N)

# ---- 7.2 pendulums ----
@tpl("r_pratio", 1)
def _(R):
    k = R.randint(0, 6); q, j = R.choice([(4, 2), (9, 3), (16, 4), (25, 5)]); wh = "$T = 2\\pi\\sqrt{\\frac{L}{g}}$, $f = \\frac{1}{T}$. The mass of the bob and a small amplitude do not matter."
    return [lambda: ratio(R, f"A pendulum is made {q} times longer. How does its frequency change?", F(1, j), [j, F(1, q), 1], wh), lambda: ratio(R, f"A pendulum is made {q} times shorter. How does its frequency change?", j, [q, F(1, j), 1], wh), lambda: ratio(R, f"The mass of a pendulum bob becomes {q} times greater. How does the period change?", 1, [j, F(1, j), q], wh), lambda: ratio(R, f"The small amplitude of a pendulum becomes {j} times smaller. How does the period change?", 1, [F(1, j), j, F(1, q)], wh), lambda: ratio(R, f"A pendulum is taken to a planet where the free-fall acceleration is {q} times smaller. How does the period change?", j, [F(1, j), q, 1], wh), lambda: ratio(R, f"The period of a pendulum became {j} times greater. How did its length change?", q, [j, F(1, q), F(1, j)], wh), lambda: ratio(R, f"A pendulum is made {q} times longer, and its bob {j} times heavier. How does the period change?", j, [q, j * j * j, 1], wh)][k]()
@tpl("r_pcount", 1)
def _(R):
    T, t, k = R.choice([F(1, 2), 1, F(8, 5), 2, F(12, 5), 3, 4, F(5, 2), F(4, 5)]), R.choice([10, 12, 20, 24, 30, 40, 60, 120]), R.choice([0, 1, 2]); n = t / F(T)
    if n.denominator > 1: return None
    if k == 0: return an(R, f"The period of a pendulum is {n_(T)} s. How many full swings does it make in {t} s?", n, [t * T, 2 * n, n / 2], X("per", rf"$N = \frac{{t}}{{T}} = \frac{{{t}}}{{{n_(T)}}} = {n_(n)}$"))
    if k == 1: return an(R, f"The period of a pendulum is {n_(T)} s. How long does it take to move from the farthest left point to the lowest point?", F(T) / 4, [F(T) / 2, T, F(T) / 8], X("per", rf"this is a quarter of the period, $\frac{{{n_(T)}}}{{4}} = {n_(F(T) / 4)}$"), S) if ok(F(T) / 4) else None
    return an(R, f"A pendulum passes its lowest point every {n_(F(T) / 2)} s. What is its period?", T, [F(T) / 2, F(T) / 4, 2 * T], X("per", rf"it passes the lowest point twice in a period, $2 \cdot {n_(F(T) / 2)} = {n_(T)}$"), S) if ok(F(T) / 2) else None
@tpl("r_pspeed", 2)
def _(R):
    k = R.choice([0, 1, 2]); v, m = R.choice([1, 2, 3, 4, 5, 6, F(3, 2), F(5, 2)]), R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2]); h = F(v) ** 2 / 20
    if k == 0: return an(R, f"A pendulum bob is released {n_(h)} m above its lowest point. What is its speed at the lowest point?" + G, v, [2 * v, F(v) / 2, F(v) * v if v != 1 else 3], X("econ", rf"$v = \sqrt{{2gh}} = {n_(v)}$"), MS) if ok(h, 4) else None
    if k == 1: return an(R, f"A pendulum bob passes its lowest point at {n_(v)} m/s. How high above this point does it rise?" + G, h, [2 * h, h / 2, F(v) / 10], X("econ", rf"$h = \frac{{v^2}}{{2g}} = \frac{{{n_(v)}^2}}{{20}} = {n_(h)}$"), M) if ok(h) else None
    l = R.choice([F(1, 2), 1, F(4, 5), 2, F(5, 2), 4, 5]); T = m * (10 + F(v) ** 2 / l); return an(R, f"A {n_(m)} kg bob on a string {n_(l)} m long passes its lowest point at {n_(v)} m/s. What is the tension in the string?" + G, T, [10 * m, abs(m * (10 - F(v) ** 2 / l)) or 2 * T, m * F(v) ** 2 / l], X("centf", r"$T - mg = \frac{mv^2}{L}$", rf"$T = {n_(m)}(10 + {n_(F(v) ** 2 / l)}) = {n_(T)}$"), N) if ok(T) else None
@tpl("r_pgraph", 2)
def _(R):
    T, A, k = R.choice([F(1, 2), 1, F(3, 2), 2, 3, 4]), R.choice([2, 4, 5, 6, 8, 10]), R.choice([0, 1, 2]); g = plot((0, 2 * T), (-A - 1, A + 1), lines=[curve(lambda t: A * math.cos(2 * math.pi * t / T), 0, 2 * T, 60)], xl="t, s", yl="x, cm"); st = "The graph shows the horizontal position of a pendulum bob. "
    if k == 0: return an(R, st + "What is the period?", T, [2 * T, F(T) / 2, F(T) / 4], X("per", f"one full swing ends at {n_(T)} s"), S, g=g)
    if k == 1: return an(R, st + "What is the frequency?", 1 / F(T), [T if T != 1 else 2, 2 / F(T), 1 / F(2 * T)], X("per", rf"$T = {n_(T)}$ s", rf"$f = \frac{{1}}{{T}} = {n_(1 / F(T))}$"), HZ, g=g) if ok(1 / F(T)) else None
    return mc(st + "When is the bob moving fastest for the first time?", f"{m_(F(T) / 4)} s", [f"{m_(0)} s", f"{m_(F(T) / 2)} s", f"{m_(T)} s"], "The bob is fastest at the lowest point, where $x = 0$. At the greatest distance it stops for an instant.", g=g)
@tpl("r_t2", 3)
def _(R):
    s, k = R.choice([F(4), F(5), F(8), F(10), F(2)]), R.choice([0, 1]); gg = {F(4): "π^2", F(5): "0.8π^2"}
    l, T2 = R.choice([(F(1, 2), None), (1, None), (F(3, 2), None), (2, None)]); T2 = s * l; gv = F(40) / s
    g = plot((0, 2), (0, 2 * s), lines=[[(0, 0), (2, 2 * s)]], dots=[(l, T2)], xl="L, m", yl="T², s²")
    return an(R, "A student measured the period of a pendulum for different lengths and plotted $T^2$ against $L$. What free-fall acceleration follows from the graph? Take $\\pi^2 = 10$.", gv, [2 * gv, gv / 2, s if s != gv else 4 * gv], X("slope", rf"$T^2 = \frac{{4\pi^2}}{{g}}L$", rf"the slope is {n_(s)}", rf"$g = \frac{{4 \cdot 10}}{{{n_(s)}}} = {n_(gv)}$"), MS2, g=g)
@tpl("r_pidea", 1)
def _(R):
    P = [("A pendulum clock runs slow. What should you do with its pendulum?", "Make it shorter", ["Make it longer", "Make the bob heavier", "Increase the amplitude"]), ("A pendulum is taken from sea level to a high mountain. What happens to its period?", "It increases slightly, because $g$ is smaller there", ["It decreases slightly, because the air is thinner", "It does not change, because the length is the same", "It becomes zero"]), ("Where is the tension in a pendulum's string the greatest?", "At the lowest point", ["At the highest points", "Halfway between the lowest and the highest points", "It is the same everywhere"]), ("Why does a pendulum move as a simple harmonic oscillator only at small angles?", "Only then is the restoring force nearly proportional to the displacement", ["Only then is there no gravity along the string", "Only then is the energy conserved", "Only then is the string tight"]), ("A pendulum hangs in a freely falling elevator and is pushed aside. How does it move relative to the elevator?", "It does not swing back", ["It swings with the same period", "It swings faster", "It swings more slowly"]), ("What part of the weight brings a pendulum bob back to its lowest point?", "The part along the arc, $mg\\sin\\theta$", ["The part along the string, $mg\\cos\\theta$", "The whole weight $mg$", "None, the string pulls it back"]), ("Which pair of pendulums shows how the period depends on the length?", "Different lengths, equal masses and amplitudes", ["Different lengths and masses, equal amplitudes", "Equal lengths, different masses", "Different lengths and amplitudes, equal masses"])]
    s, r, w = R.choice(P); return mc(s, r, w, "$T = 2\\pi\\sqrt{\\frac{L}{g}}$ for small angles. The restoring force is $mg\\sin\\theta$; at the lowest point the string holds the weight and bends the path.", once=True)

# ---- 8.3 continuity, 8.4 Bernoulli ----
@tpl("r_flow", 1)
def _(R):
    a, v, k = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 20, 50]), R.choice([F(1, 2), 1, 2, 3, 4, 5, 6, 8, 10]), R.choice([0, 1, 2]); q = F(a * v, 10)
    if k == 0: return an(R, f"Water flows at {n_(v)} m/s through a pipe with a cross-section of {a} cm². What is the flow rate in liters per second?", q, [10 * q, q / 10, 2 * q], X("cont", rf"$Q = Av = {n_(F(a, 10000))} \cdot {n_(v)} = {n_(q / 1000)}$ m³/s"), " L/s")
    if k == 1: return an(R, f"A pipe with a cross-section of {a} cm² carries {n_(q)} liters of water per second. What is the speed of the water?", v, [10 * v, F(v) / 10, 2 * v], X("cont", rf"$v = \frac{{Q}}{{A}} = \frac{{{n_(q / 1000)}}}{{{n_(F(a, 10000))}}} = {n_(v)}$"), MS)
    V = R.choice([10, 20, 30, 50, 60, 100, 200]); t = V / q; return an(R, f"Water flows at {n_(v)} m/s out of a hose with a cross-section of {a} cm². How long does it take to fill a {V} L tank?", t, [10 * t, t / 10, 2 * t], X("cont", rf"$Q = {n_(q)}$ L/s", rf"$t = \frac{{{V}}}{{{n_(q)}}} = {n_(t)}$"), S) if ok(t) else None
@tpl("r_branch", 2)
def _(R):
    a, b, c, v, u = R.choice([6, 8, 10, 12, 20]), R.choice([2, 3, 4, 5, 6]), R.choice([2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5]), R.choice([1, 2, 3, 4]); x = F(a * v - b * u, c); k = R.choice([0, 1])
    if x <= 0 or not ok(x): return None
    if k == 0: return an(R, f"A pipe with a cross-section of {a} cm² splits into two: {b} cm² and {c} cm². Water moves at {v} m/s in the main pipe and at {u} m/s in the first branch. What is its speed in the second branch?", x, [F(a * v, c), F(a * v, b + c), 2 * x], X("cont", rf"${a} \cdot {v} = {b} \cdot {u} + {c}v$", rf"$v = {n_(x)}$"), MS)
    n = R.choice([2, 4, 5, 8, 10, 20]); w = F(a * v, n * b) if ok(F(a * v, n * b)) else None; return an(R, f"A pipe with a cross-section of {a} cm² splits into {n} equal pipes of {b} cm² each. Water moves at {v} m/s in the main pipe. What is its speed in each small pipe?", w, [F(a * v, b), F(v, n), 2 * w], X("cont", rf"${a} \cdot {v} = {n} \cdot {b}v$", rf"$v = {n_(w)}$"), MS) if w else None
@tpl("r_contratio", 1)
def _(R):
    k, w = R.choice([2, 3, 4, 5]), R.randint(0, 5); wh = "$A_1v_1 = A_2v_2$, and the area grows as the square of the diameter."
    return [lambda: ratio(R, f"The cross-section of a pipe becomes {k} times smaller. How does the speed of the liquid change?", k, [F(1, k), k * k, 1], wh), lambda: ratio(R, f"The diameter of a pipe becomes {k} times greater. How does the speed of the liquid change?", F(1, k * k), [F(1, k), k, k * k], wh), lambda: ratio(R, f"The diameter of a pipe becomes {k} times smaller. How does the speed of the liquid change?", k * k, [k, F(1, k), F(1, k * k)], wh), lambda: ratio(R, f"The radius of a pipe becomes {k} times smaller. How does the volume of liquid that passes every second change?", 1, [F(1, k), F(1, k * k), k], "The same volume passes through every cross-section of one pipe each second."), lambda: ratio(R, f"You cover part of a hose, and the opening becomes {k} times smaller. The flow rate stays the same. How does the speed of the water change?", k, [k * k, F(1, k), 1], wh), lambda: ratio(R, f"The speed of a liquid in a pipe is {k * k} times greater in the narrow part than in the wide one. How does the diameter change from the wide part to the narrow one?", F(1, k), [F(1, k * k), k, 1], wh)][w]()
@tpl("r_contdiam", 2)
def _(R):
    d1, d2, v = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 2), 1, 2, 3, 4, 5, 6, 8, 9]); x = F(d1, d2) ** 2 * v
    if d1 <= d2 or not ok(x) or x > 60: return None
    return an(R, f"A pipe narrows from a diameter of {d1} cm to {d2} cm. The speed of the liquid in the wide part is {n_(v)} m/s. What is it in the narrow part?", x, [F(d1, d2) * v if ok(F(d1, d2) * v) else 2 * x, v / F(d1, d2) ** 2 if ok(v / F(d1, d2) ** 2) else x / 2, v], X("cont", rf"$v_2 = v_1\left(\frac{{d_1}}{{d_2}}\right)^2 = {n_(v)} \cdot \left(\frac{{{d1}}}{{{d2}}}\right)^2 = {n_(x)}$"), MS)
@tpl("r_contidea", 1)
def _(R):
    P = [("Why does a stream of water from a tap get thinner as it falls?", "It speeds up, and the flow rate stays the same", ["Some of the water evaporates", "The air pushes it apart", "Its density grows"]), ("What does the continuity equation express for a liquid that cannot be compressed?", "Conservation of mass", ["Conservation of energy", "Conservation of momentum", "Newton's third law"]), ("Where does a river flow faster, if its depth is the same everywhere?", "Where it is narrow", ["Where it is wide", "Its speed is the same everywhere", "Near the banks"]), ("The flow rate in a pipe is 2 L/s in its wide part. What is it in the narrow part?", "2 L/s", ["Less than 2 L/s", "More than 2 L/s", "It depends on the pressure"])]
    s, r, w = R.choice(P); return mc(s, r, w, "For a liquid that cannot be compressed $Av$ is the same in every cross-section.", once=True)
@tpl("r_bernh", 2)
def _(R):
    v1, v2, k = R.choice([1, 2, 3, 4, 5, 6]), R.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12]), R.choice([0, 1, 2]); dp = F(v2 * v2 - v1 * v1, 2)
    if v2 <= v1: return None
    wh = X("bern", r"$P_1 + \frac{\rho v_1^2}{2} = P_2 + \frac{\rho v_2^2}{2}$", rf"$\Delta P = \frac{{1000({v2}^2 - {v1}^2)}}{{2}} = {n_(dp * 1000)}$", u=" Pa."); W_ = " The density of water is 1000 kg/m³."
    if k == 0: return an(R, f"Water in a horizontal pipe speeds up from {v1} m/s to {v2} m/s in a narrow part. By how much does the pressure fall?" + W_, dp, [2 * dp, F((v2 - v1) ** 2, 2), F(v2 * v2, 2)], wh, KPA)
    if k == 1: p = R.choice([100, 120, 150, 200, 250, 300]); return an(R, f"Water in a horizontal pipe speeds up from {v1} m/s to {v2} m/s. The pressure in the wide part is {p} kPa. What is it in the narrow part?" + W_, p - dp, [p + dp, p, p - 2 * dp], wh, KPA) if p > 2 * dp and ok(p - dp, 4) else None
    return an(R, f"The pressure in a horizontal pipe falls by {n_(dp)} kPa where the water goes from {v1} m/s to a higher speed. What is this speed?" + W_, v2, [v1 + dp if v1 + dp != v2 else 2 * v2, v2 - v1 if v2 - v1 != v2 else 3 * v2, 2 * v2], wh, MS)
@tpl("r_torr", 1)
def _(R):
    v, k = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]), R.choice([0, 1, 2]); h = F(v * v, 20)
    if k == 0: return an(R, f"A large open tank has a small hole {n_(h)} m below the surface of the water. How fast does the water flow out?" + G, v, [F(v, 2), 2 * v, 10 * h if 10 * h != v else 3 * v], X("bern", rf"$v = \sqrt{{2gh}} = \sqrt{{20 \cdot {n_(h)}}} = {v}$"), MS) if ok(h) else None
    if k == 1: return an(R, f"Water flows out of a small hole in a large open tank at {v} m/s. How far below the surface is the hole?" + G, h, [2 * h, h / 2, F(v, 10)], X("bern", rf"$h = \frac{{v^2}}{{2g}} = \frac{{{v}^2}}{{20}} = {n_(h)}$"), M) if ok(h) else None
    q, j = R.choice([(4, 2), (9, 3), (16, 4)]); return ratio(R, f"The depth of a small hole below the surface of the water becomes {q} times greater. How does the speed of the water that flows out change?", j, [q, F(1, j), 1], "$v = \\sqrt{2gh}$.")
@tpl("r_bernup", 3)
def _(R):
    v1, v2, h, p = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([1, 2, 3, 4, 5]), R.choice([150, 180, 200, 250, 300, 400]); q = p - 10 * h - F(v2 * v2 - v1 * v1, 2)
    if v1 == v2 or q <= 20 or not ok(q, 4): return None
    return an(R, f"Water flows up a pipe. At the bottom its speed is {v1} m/s and the pressure is {p} kPa. What is the pressure {h} m higher, where the speed is {v2} m/s? The density of water is 1000 kg/m³." + G, q, [p - 10 * h, p - F(v2 * v2 - v1 * v1, 2), p + 10 * h - F(v2 * v2 - v1 * v1, 2)], X("bern", r"$P_2 = P_1 - \rho gh - \frac{\rho(v_2^2 - v_1^2)}{2}$", rf"${p} - {10 * h} - {'(' + n_(F(v2 * v2 - v1 * v1, 2)) + ')' if v2 < v1 else n_(F(v2 * v2 - v1 * v1, 2))} = {n_(q)}$"), KPA)
@tpl("r_torrange", 3)
def _(R):
    h, y = R.choice([F(1, 5), F(4, 5), F(9, 20), F(5, 4), F(9, 5), F(1, 20), F(16, 5), 5]), R.choice([F(1, 5), F(4, 5), F(9, 20), F(5, 4), F(9, 5), F(1, 20), F(16, 5), 5]); q = h * y * 4; r = F(math.isqrt(int(q * 10000)), 100)
    if r * r != q: return None
    return an(R, f"A small hole is {n_(h)} m below the surface of the water in a large open tank and {n_(y)} m above the ground. How far from the tank does the water land?" + G, r, [r / 2, 2 * r, h + y], X("bern", rf"$v = \sqrt{{2gh}}$, $t = \sqrt{{\frac{{2y}}{{g}}}}$", rf"$x = vt = 2\sqrt{{hy}} = {n_(r)}$"), M)
@tpl("r_wing", 2)
def _(R):
    v1, v2, A, k = R.choice([20, 30, 40, 50, 60, 80, 100]), R.choice([30, 40, 50, 60, 70, 80, 90, 100, 120]), R.choice([1, 2, 5, 10, 20]), R.choice([0, 1]); dp = F(12, 10) * F(v2 * v2 - v1 * v1, 2)
    if v2 <= v1: return None
    if k == 0: return an(R, f"Air moves at {v2} m/s above a roof, and the air inside is at rest. What is the pressure difference between the two sides of the roof? The density of air is 1.2 kg/m³.", F(6, 10) * v2 * v2, [F(12, 10) * v2 * v2, F(6, 10) * v2, F(3, 10) * v2 * v2], X("bern", rf"$\Delta P = \frac{{\rho v^2}}{{2}} = \frac{{1.2 \cdot {v2}^2}}{{2}} = {n_(F(6, 10) * v2 * v2)}$"), PA)
    return an(R, f"Air moves at {v2} m/s above a wing with an area of {A} m² and at {v1} m/s below it. What is the lift? The density of air is 1.2 kg/m³. Ignore the thickness of the wing.", dp * A, [2 * dp * A, dp * A / 2, F(6, 10) * (v2 - v1) ** 2 * A], X("bern", rf"$F = \frac{{\rho(v_2^2 - v_1^2)}}{{2}}A = \frac{{1.2({v2}^2 - {v1}^2)}}{{2}} \cdot {A} = {n_(dp * A)}$"), N) if ok(dp * A, 4) else None
@tpl("r_bernidea", 1)
def _(R):
    P = [("Water flows through a horizontal pipe that narrows. Where is the pressure lower?", "In the narrow part, where the water is faster", ["In the wide part, where the water is slower", "It is the same everywhere", "It depends on the length of the pipe"]), ("What does Bernoulli's equation express?", "Conservation of energy for a flowing liquid", ["Conservation of mass", "Conservation of momentum", "Pascal's law"]), ("You blow between two sheets of paper that hang side by side. What do they do?", "They move toward each other", ["They move apart", "They do not move", "They both move away from you, staying parallel"]), ("Two small holes are made in a tall can of water at different depths. From which hole does the water flow out faster?", "The lower one", ["The upper one", "The speeds are equal", "It depends on the size of the can"]), ("Why does a strong wind lift a roof?", "The fast air above the roof has a lower pressure than the still air inside", ["The fast air above the roof has a higher pressure", "The wind makes the roof lighter", "The air inside is heated by the wind"]), ("When can you use Bernoulli's equation?", "For a steady flow without friction of a liquid that cannot be compressed", ["For any flow", "Only for a liquid at rest", "Only for thick liquids with friction"]), ("Water stands still in a pipe. What does Bernoulli's equation turn into?", "$P_1 + \\rho gh_1 = P_2 + \\rho gh_2$", ["$P_1 = P_2$ at any heights", "$A_1v_1 = A_2v_2$", "$P = \\frac{F}{A}$"])]
    s, r, w = R.choice(P); return mc(s, r, w, "$P + \\rho gh + \\frac{1}{2}\\rho v^2$ is constant along the flow: where the speed is greater, the pressure is lower.", once=True)

# ---- free response: four kinds of tasks, like in the exam ----
pq = lambda *a: list(a)
@tpl("r_f_math1", 2)
def _(R):
    m, M_, v, mu = R.choice([1, 2, 3]), R.choice([1, 2, 3, 4, 5]), R.choice([6, 8, 9, 10, 12]), R.choice([F(1, 5), F(1, 4), F(2, 5), F(1, 2)]); h = F(v * v, 20); u = F(m * v, m + M_); d_ = u * u / (20 * mu); lost = F(m * v * v, 2) - (m + M_) * u * u / 2
    if not (ok(u) and ok(d_, 4) and ok(h) and ok(lost, 4)): return None
    return frq(f"A block of {m} kg slides from rest down a smooth curved track of height $h$ and reaches the bottom at {v} m/s. There it hits a {M_} kg block at rest, and they stick together. Then they slide on a rough horizontal surface with a coefficient of kinetic friction of {n_(mu)} until they stop. Take $g = 10$ m/s².\n\n**(a)** Calculate $h$.\n\n**(b)** Calculate the speed of the blocks right after the collision.\n\n**(c)** Calculate the mechanical energy lost in the collision.\n\n**(d)** Derive an expression for the distance $d$ that the blocks slide in terms of their speed $u$, $\\mu$ and $g$. Then calculate $d$.",
      [rf"$mgh = \frac{{mv^2}}{{2}}$, so $h = \frac{{v^2}}{{2g}} = \frac{{{v}^2}}{{20}} = {n_(h)}$ m.", rf"Momentum is conserved: ${m} \cdot {v} = ({m} + {M_})u$, $u = {n_(u)}$ m/s.", rf"$\Delta E = \frac{{{m} \cdot {v}^2}}{{2}} - \frac{{{m + M_} \cdot {n_(u)}^2}}{{2}} = {n_(lost)}$ J.", rf"Friction does work $-\mu Mgd$, which equals the change of kinetic energy $-\frac{{Mu^2}}{{2}}$. So $d = \frac{{u^2}}{{2\mu g}} = \frac{{{n_(u)}^2}}{{2 \cdot {n_(mu)} \cdot 10}} = {n_(d_)}$ m."],
      ["(a) Uses conservation of energy for the smooth track", f"(a) $h = {n_(h)}$ m", "(b) Uses conservation of momentum, not energy", "(b) Includes the mass of both blocks after the collision", f"(b) ${n_(u)}$ m/s", "(c) Subtracts the kinetic energy after the collision from the one before", f"(c) ${n_(lost)}$ J", "(d) Connects the work of friction (or the acceleration $\\mu g$) with the speed", "(d) The expression $d = \\frac{u^2}{2\\mu g}$", f"(d) ${n_(d_)}$ m"])
@tpl("r_f_math2", 2)
def _(R):
    a = R.choice([30, 37]); s, c = ANG[a]; c = c or None; m, k, x = R.choice([1, 2, 4, 5]), R.choice([100, 200, 400, 500, 800, 1000]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5)]); E = k * x * x / 2; v2 = 2 * E / m; q = math.isqrt(int(v2 * 100)); v = F(q, 10); hh = E / (10 * m); L_ = hh / s
    if v * v != v2 or not ok(hh) or not ok(L_) or v < 1: return None
    return frq(f"A spring with a stiffness of {k} N/m is compressed by {n_(x)} m and pushes a {m} kg block along a smooth horizontal surface. Then the block goes up a smooth slope of ${a}^\\circ$ ($\\sin {a}^\\circ = {n_(s)}$). Take $g = 10$ m/s².\n\n**(a)** Calculate the energy stored in the spring.\n\n**(b)** Calculate the speed of the block when it leaves the spring.\n\n**(c)** Calculate how far along the slope the block goes.\n\n**(d)** The block is replaced by one with twice the mass, and the spring is compressed by the same distance. Derive how the distance along the slope changes.",
      [rf"$U = \frac{{kx^2}}{{2}} = \frac{{{k} \cdot {n_(x)}^2}}{{2}} = {n_(E)}$ J.", rf"$\frac{{mv^2}}{{2}} = {n_(E)}$, so $v = \sqrt{{\frac{{2 \cdot {n_(E)}}}{{{m}}}}} = {n_(v)}$ m/s.", rf"$mgL\sin {a}^\circ = {n_(E)}$, so $L = \frac{{{n_(E)}}}{{{m} \cdot 10 \cdot {n_(s)}}} = {n_(L_)}$ m.", r"$L = \frac{kx^2}{2mg\sin\theta}$. The energy is the same and $L$ is inversely proportional to $m$, so the distance becomes half as large."],
      ["(a) The formula for the energy of a spring", f"(a) ${n_(E)}$ J", "(b) All the spring energy becomes kinetic energy", "(b) Solves for $v$", f"(b) ${n_(v)}$ m/s", "(c) Kinetic energy becomes $mgh$", "(c) Uses $h = L\\sin\\theta$", f"(c) ${n_(L_)}$ m", "(d) An expression for $L$ with $m$ in the denominator", "(d) The distance becomes half as large"])
@tpl("r_f_math3", 3)
def _(R):
    m, M_, r = R.choice([1, 2, 3, 4, 5, 6]), R.choice([2, 4, 6, 8, 10, 12]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2)]); a = F(10 * m, 1) / (m + F(M_, 2)); T = m * (10 - a); t = R.choice([1, 2, 3]); v = a * t
    if not (ok(a) and ok(T) and ok(v / r)): return None
    return frq(f"A {m} kg block hangs on a light rope wound around a solid disk with a mass of {M_} kg and a radius of {n_(r)} m. The disk turns without friction about its center, $I = \\frac{{1}}{{2}}MR^2$. The block is released from rest. Take $g = 10$ m/s².\n\n**(a)** Write Newton's second law for the block and for the disk.\n\n**(b)** Derive an expression for the acceleration of the block in terms of $m$, $M$ and $g$, and calculate it.\n\n**(c)** Calculate the tension in the rope.\n\n**(d)** Calculate the angular speed of the disk after {t} s.",
      [r"Block: $mg - T = ma$. Disk: $TR = I\alpha = \frac{1}{2}MR^2\alpha$, and the rope does not slip, so $a = \alpha R$.", rf"From the disk $T = \frac{{Ma}}{{2}}$. Then $mg = \left(m + \frac{{M}}{{2}}\right)a$ and $a = \frac{{mg}}{{m + M/2}} = \frac{{{10 * m}}}{{{n_(m + F(M_, 2))}}} = {n_(a)}$ m/s².", rf"$T = \frac{{Ma}}{{2}} = \frac{{{M_} \cdot {n_(a)}}}{{2}} = {n_(T)}$ N.", rf"$v = at = {n_(v)}$ m/s, $\omega = \frac{{v}}{{R}} = \frac{{{n_(v)}}}{{{n_(r)}}} = {n_(v / r)}$ rad/s."],
      ["(a) The equation $mg - T = ma$", "(a) The equation $TR = I\\alpha$", "(a) The connection $a = \\alpha R$", "(b) Eliminates $T$", "(b) The expression $a = \\frac{mg}{m + M/2}$", f"(b) ${n_(a)}$ m/s²", "(c) Uses either equation for $T$", f"(c) ${n_(T)}$ N", "(d) $\\omega = \\frac{at}{R}$", f"(d) ${n_(v / r)}$ rad/s"])
@tpl("r_f_rep1", 2)
def _(R):
    a, t1, t2, t3, m = R.choice([1, 2, 3]), R.choice([2, 3, 4]), R.choice([2, 3, 4]), R.choice([1, 2, 3]), R.choice([2, 4, 5]); v = a * t1
    if v % t3: return None
    b = v // t3; d1, d2, d3 = F(v * t1, 2), v * t2, F(v * t3, 2)
    return frq(f"A {m} kg cart starts from rest and speeds up evenly at {a} m/s² for {t1} s. Then it moves at a constant speed for {t2} s, and finally it slows down evenly and stops in {t3} s.\n\n**(a)** Sketch a graph of its velocity against time. Label the axes and the important values.\n\n**(b)** Calculate the total displacement with the help of your graph.\n\n**(c)** Sketch a graph of the net force on the cart against time for the whole trip.\n\n**(d)** Describe the graph of the position of the cart against time: where it curves up, where it is straight and where it curves down. Explain how this follows from your graph in part (a).",
      [f"A straight line from $(0§0)$ to $({t1}§{v})$, a horizontal line to $({t1 + t2}§{v})$, and a straight line down to $({t1 + t2 + t3}§0)$. Time in seconds, velocity in m/s.", rf"The area: $\frac{{{t1} \cdot {v}}}{{2}} + {v} \cdot {t2} + \frac{{{v} \cdot {t3}}}{{2}} = {n_(d1)} + {d2} + {n_(d3)} = {n_(d1 + d2 + d3)}$ m.", f"Three horizontal pieces: $+{m * a}$ N from 0 to {t1} s, $0$ from {t1} to {t1 + t2} s, $-{m * b}$ N from {t1 + t2} to {t1 + t2 + t3} s.", f"From 0 to {t1} s it curves up, because the velocity (the slope) grows. From {t1} to {t1 + t2} s it is a straight line with a slope of {v} m/s. From {t1 + t2} to {t1 + t2 + t3} s it still rises but curves down, and it ends with a horizontal tangent, because the velocity falls to zero."],
      ["(a) Axes with labels and units", "(a) A straight line up from the origin", f"(a) A horizontal part at {v} m/s with the right times", f"(a) A straight line down to zero at {t1 + t2 + t3} s", "(b) Uses the area under the graph", f"(b) ${n_(d1 + d2 + d3)}$ m", f"(c) $+{m * a}$ N while it speeds up", "(c) Zero while the speed is constant", f"(c) $-{m * b}$ N while it slows down", "(d) Curves up, then straight", "(d) Curves down and ends with a horizontal tangent", "(d) Explains this with the slope, which is the velocity"])
@tpl("r_f_rep2", 2)
def _(R):
    m, k, A = R.choice([1, 2, 4]), R.choice([100, 200, 400]), R.choice([F(1, 10), F(1, 5), F(3, 10)]); E = k * A * A / 2; w2 = F(k, m); w = math.isqrt(int(w2))
    if w * w != w2: return None
    return frq(f"A {m} kg block on a smooth horizontal surface is attached to a spring with a stiffness of {k} N/m. It is pulled {n_(A)} m from equilibrium to $x = +A$ and released from rest at $t = 0$.\n\n**(a)** On one set of axes sketch the potential energy, the kinetic energy and the total energy against the position $x$ from $-A$ to $+A$. Label the greatest value.\n\n**(b)** Calculate the greatest speed of the block and say where it happens.\n\n**(c)** Sketch the position of the block against time for one period. Label the amplitude and the period.\n\n**(d)** A student says: “At $x = \\frac{{A}}{{2}}$ half of the energy is kinetic.” Use your graph or a calculation to show whether the student is right.",
      [f"The potential energy is a parabola $U = \\frac{{kx^2}}{{2}}$ with zero at $x = 0$ and {n_(E)} J at $\\pm A$. The kinetic energy is the same parabola upside down: {n_(E)} J at $x = 0$ and zero at $\\pm A$. The total energy is a horizontal line at {n_(E)} J.", rf"$\frac{{mv^2}}{{2}} = {n_(E)}$, $v = A\sqrt{{\frac{{k}}{{m}}}} = {n_(A)} \cdot {w} = {n_(A * w)}$ m/s, at $x = 0$.", rf"A cosine curve that starts at $+{n_(A)}$ m, passes zero at a quarter of the period, reaches $-{n_(A)}$ m at half and returns after $T = 2\pi\sqrt{{\frac{{m}}{{k}}}} = {PI(F(2, w))}$ s.", r"The student is wrong. At $x = \frac{A}{2}$ the potential energy is $\frac{1}{2}k\frac{A^2}{4} = \frac{E}{4}$, so the kinetic energy is $\frac{3}{4}E$."],
      ["(a) The potential energy is a parabola with its lowest point at $x = 0$", "(a) The kinetic energy is an upside-down parabola that is zero at $\\pm A$", "(a) The total energy is a horizontal line", f"(a) The greatest value, {n_(E)} J, is labeled", "(b) Conservation of energy", f"(b) ${n_(A * w)}$ m/s", "(b) At the equilibrium position", "(c) Starts at $+A$ with a horizontal tangent", "(c) One full cosine curve with the amplitude labeled", f"(c) The period ${PI(F(2, w))}$ s", "(d) The potential energy at $\\frac{A}{2}$ is a quarter of the total", "(d) Concludes that the student is wrong, three quarters are kinetic"])
@tpl("r_f_rep3", 2)
def _(R):
    m1, m2, v1, v2 = R.choice([1, 2, 3]), R.choice([1, 2, 3, 4]), R.choice([4, 5, 6, 8]), R.choice([0, 1, 2]); u = F(m1 * v1 + m2 * v2, m1 + m2); dt = R.choice([F(1, 10), F(1, 5)]); J_ = m2 * (u - v2)
    if not (ok(u) and ok(J_) and ok(J_ / dt)) or u <= v2: return None
    return frq(f"Cart A ({m1} kg) moves to the right at {v1} m/s on a smooth track. Cart B ({m2} kg) {'is at rest in front of it' if v2 == 0 else f'moves in front of it to the right at {v2} m/s'}. They collide for {n_(dt)} s and stick together.\n\n**(a)** Draw arrows for the momentum of each cart before the collision and of both carts together after it. The lengths of the arrows must show the sizes.\n\n**(b)** Calculate the speed of the carts after the collision.\n\n**(c)** Sketch the momentum of cart A, of cart B and of the whole system against time: before, during and after the collision.\n\n**(d)** Calculate the average force on cart B during the collision. How does it compare with the force on cart A? Explain.",
      [f"A: {m1 * v1} kg·m/s to the right. B: {m2 * v2 if v2 else 'no arrow, its momentum is zero'}{' kg·m/s to the right' if v2 else ''}. Together: {m1 * v1 + m2 * v2} kg·m/s to the right, as long as the sum of the first arrows.", rf"$u = \frac{{{m1} \cdot {v1} + {m2} \cdot {v2}}}{{{m1} + {m2}}} = {n_(u)}$ m/s.", f"The system: a horizontal line at {m1 * v1 + m2 * v2} kg·m/s. Cart A: {m1 * v1} before, falls during {n_(dt)} s to {n_(m1 * u)} kg·m/s. Cart B: {m2 * v2} before, rises by the same amount to {n_(m2 * u)} kg·m/s.", rf"$F = \frac{{\Delta p}}{{\Delta t}} = \frac{{{n_(J_)}}}{{{n_(dt)}}} = {n_(J_ / dt)}$ N to the right. The force on cart A is equal in size and points to the left, by Newton's third law."],
      ["(a) The right directions of the arrows", "(a) The lengths are in the right proportion", "(a) The arrow after the collision equals the sum", "(b) Conservation of momentum", f"(b) ${n_(u)}$ m/s", "(c) The system: a horizontal line", "(c) Cart A: falls during the collision, constant before and after", "(c) Cart B: rises by the same amount", "(c) Values are labeled", "(d) Force as the change of momentum divided by time", f"(d) ${n_(J_ / dt)}$ N", "(d) Equal and opposite forces by Newton's third law"])
@tpl("r_f_lab1", 2)
def _(R):
    g_ = R.choice([F(98, 10), F(97, 10), F(99, 10)]); Ls = R.choice([[F(1, 5), F(2, 5), F(3, 5), F(4, 5), 1], [F(3, 10), F(1, 2), F(7, 10), F(9, 10), F(11, 10)]]); T = [2 * math.pi * math.sqrt(float(l / g_)) for l in Ls]; T2 = [t * t for t in T]; sl = (T2[-1] - T2[0]) / float(Ls[-1] - Ls[0]); ge = 4 * math.pi ** 2 / sl
    tb = "| $L$, m | " + " | ".join(n_(l) for l in Ls) + " |\n|" + "---|" * (len(Ls) + 1) + "\n| $T$, s | " + " | ".join(f"{t:.2f}" for t in T) + " |"
    return frq(f"Students want to find the free-fall acceleration with a small metal ball, string, a ruler, a stand and a stopwatch.\n\n**(a)** Describe a procedure. Say what they measure, what they change, what they keep the same, and how they reduce the error of the time.\n\n**(b)** Which quantities should they plot so that the graph is a straight line? How do they get $g$ from its slope?\n\nAnother group got these data:\n\n{tb}\n\n**(c)** Add a row for the quantity you need, plot the points and draw the best straight line.\n\n**(d)** Calculate $g$ from the slope of your line.",
      ["Hang the ball on the string and measure the length from the support to the center of the ball. Pull it aside by a small angle (less than about 10°) and release it. Measure the time of 10 or 20 full swings and divide by their number: this makes the error of the reaction time smaller. Repeat for at least five different lengths with the same ball and the same small angle.", r"$T = 2\pi\sqrt{\frac{L}{g}}$, so $T^2 = \frac{4\pi^2}{g}L$. Plot $T^2$ against $L$. The slope is $\frac{4\pi^2}{g}$, and $g = \frac{4\pi^2}{\text{slope}}$.", "$T^2$, s²: " + ", ".join(f"{t:.2f}" for t in T2) + ". The points lie almost on a straight line through the origin.", rf"The slope is about $\frac{{{T2[-1]:.2f} - {T2[0]:.2f}}}{{{n_(Ls[-1])} - {n_(Ls[0])}}} \approx {sl:.2f}$ s²/m. $g = \frac{{39.5}}{{{sl:.2f}}} \approx {ge:.1f}$ m/s²."],
      ["(a) Measures the length and the period", "(a) Changes only the length, at least five values", "(a) Times many swings or repeats the measurement", "(b) $T^2$ against $L$ (or another pair that gives a line)", "(b) The slope is $\\frac{4\\pi^2}{g}$", "(c) Calculates $T^2$ for every column", "(c) Axes with labels, units and a good scale", "(c) Points and a best straight line", "(d) The slope from two points of the line", f"(d) $g$ from about 9.5 to 10.1 m/s²"])
@tpl("r_f_lab2", 2)
def _(R):
    k = R.choice([20, 25, 40, 50]); ms = [F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2)]; e = R.sample([-1, 0, 1, 0, 1], 5); xs = [float(m * 980 / k) + d_ * 0.1 for m, d_ in zip(ms, e)]
    tb = "| $m$, kg | " + " | ".join(n_(m) for m in ms) + " |\n|" + "---|" * 6 + "\n| $x$, cm | " + " | ".join(f"{x:.1f}" for x in xs) + " |"; sl = 0.4 * 9.8 / ((xs[-1] - xs[0]) / 100)
    return frq(f"Students hang masses on a vertical spring and measure how much it stretches.\n\n**(a)** Describe a procedure to find the stiffness of the spring. Include the equipment and a way to reduce the error.\n\n**(b)** Which quantities should they plot so that the slope is equal to the stiffness?\n\nThey got these data:\n\n{tb}\n\n**(c)** Plot the data and draw the best straight line.\n\n**(d)** Calculate the stiffness from the slope. Take $g = 9.8$ m/s².\n\n**(e)** A student forgot to subtract the length of the spring without a load and used its full length for $x$. How does this change the slope? Explain.",
      ["Fix the spring to a stand next to a ruler. Write down the position of its lower end without a load. Hang a known mass, wait until it is at rest and read the new position at eye level; the difference is the stretch. Repeat with at least five masses, and for each one measure again while you take the masses off, then take the mean.", "The weight $mg$ against the stretch $x$: $mg = kx$, so the slope is $k$.", "Weights, N: " + ", ".join(f"{float(m) * 9.8:.2f}" for m in ms) + ". The points lie almost on a straight line through the origin.", rf"$k \approx \frac{{4.90 - 0.98}}{{{xs[-1] / 100:.3f} - {xs[0] / 100:.3f}}} \approx {sl:.0f}$ N/m.", "The slope does not change. The full length is larger than the stretch by the same number every time, so the line only shifts along the $x$ axis."],
      ["(a) Measures the stretch for known masses", "(a) At least five masses", "(a) A way to reduce the error, for example repeated readings", "(b) The weight (or force) against the stretch", "(c) Calculates the weights", "(c) Axes with labels, units and a good scale", "(c) Points and a best straight line", f"(d) About ${sl:.0f}$ N/m, with the stretch in meters", "(e) The slope does not change", "(e) A constant shift of all the points"])
@tpl("r_f_lab3", 3)
def _(R):
    mu = R.choice([F(1, 5), F(1, 4), F(3, 10), F(2, 5)]); vs = [1, F(3, 2), 2, F(5, 2), 3]; ds = [float(v * v / (2 * F(98, 10) * mu)) for v in vs]; v2 = [float(v * v) for v in vs]; sl = (v2[-1] - v2[0]) / (round(ds[-1], 2) - round(ds[0], 2)); me = sl / 19.6
    tb = "| $v$, m/s | " + " | ".join(n_(v) for v in vs) + " |\n|" + "---|" * 6 + "\n| $d$, m | " + " | ".join(f"{x:.2f}" for x in ds) + " |"
    return frq(f"Students want to find the coefficient of kinetic friction between a block and a horizontal table. They push the block, measure its speed $v$ at a certain point with a motion sensor and the distance $d$ it slides after that point.\n\n**(a)** Derive the relation between $v$ and $d$.\n\n**(b)** Which quantities should they plot to get a straight line, and what is its slope?\n\nTheir data:\n\n{tb}\n\n**(c)** Calculate the values you need, plot them and draw the best straight line.\n\n**(d)** Calculate the coefficient of friction. Take $g = 9.8$ m/s².\n\n**(e)** The block is replaced by a heavier one made of the same material. How does the graph change? Explain.",
      [r"Friction does all the work: $-\mu mgd = 0 - \frac{mv^2}{2}$, so $v^2 = 2\mu gd$.", r"$v^2$ against $d$. The slope is $2\mu g$.", "$v^2$, m²/s²: " + ", ".join(f"{x:.2f}" for x in v2) + ". The points lie almost on a straight line through the origin.", rf"The slope is about ${sl:.2f}$ m/s², $\mu = \frac{{{sl:.2f}}}{{2 \cdot 9.8}} \approx {me:.2f}$.", "It does not change: the mass cancels in $v^2 = 2\\mu gd$."],
      ["(a) Work of friction equals the change of kinetic energy (or kinematics with $a = \\mu g$)", "(a) $v^2 = 2\\mu gd$", "(b) $v^2$ against $d$ (or another pair that gives a line)", "(b) The slope is $2\\mu g$", "(c) Calculates $v^2$", "(c) Axes with labels, units and a good scale", "(c) Points and a best straight line", f"(d) About ${me:.2f}$", "(e) The graph does not change", "(e) The mass cancels"])
@tpl("r_f_qual1", 2)
def _(R):
    a, b = R.sample(SH[:4], 2); a, b = sorted((a, b), key=lambda x: x[1]); h = R.choice([1, 2, 3]); va, vb = [math.sqrt(20 * h / (1 + float(z[1]))) for z in (a, b)]
    return frq(f"A {a[0]} ($I = {a[2]}$) and a {b[0]} ($I = {b[2]}$) have the same mass $M$ and the same radius $R$. They are released from rest at the same height $H$ and roll down a slope without slipping.\n\n**(a)** Without equations, say which one is faster at the bottom. Explain with the help of energy.\n\n**(b)** Derive an expression for the speed at the bottom of an object with $I = cMR^2$ in terms of $c$, $g$ and $H$.\n\n**(c)** Does your expression agree with your answer in part (a)? Explain.\n\n**(d)** What would change if the slope had no friction at all?",
      [f"The {a[0]}. Both lose the same potential energy. The {b[0]} has its mass farther from the axis, so a larger part of its energy goes into rotation and less is left for the motion of the center.", r"$MgH = \frac{Mv^2}{2} + \frac{1}{2}cMR^2 \cdot \frac{v^2}{R^2}$, so $v = \sqrt{\frac{2gH}{1 + c}}$.", f"Yes. The speed falls when $c$ grows, and $c$ is smaller for the {a[0]}. For example, for $H = {h}$ m and $g = 10$ m/s² the speeds are {va:.1f} m/s and {vb:.1f} m/s.", "Without friction there is no torque, so both would slide without turning and reach the bottom with the same speed $\\sqrt{2gH}$."],
      [f"(a) Chooses the {a[0]}", "(a) Equal total energies", "(a) A smaller part of the energy goes into rotation", "(b) Energy equation with both kinds of kinetic energy", "(b) $v = \\sqrt{\\frac{2gH}{1 + c}}$", "(c) Connects the size of $c$ with the speed", "(d) No torque, so no rotation", "(d) Equal speeds $\\sqrt{2gH}$"])
@tpl("r_f_qual2", 2)
def _(R):
    q = R.choice([2, 3, 4]); return frq(f"Two boxes, A with a mass $m$ and B with a mass ${q}m$, are at rest on a smooth horizontal floor. The same constant force $F$ pushes each of them over the same distance $D$.\n\n**(a)** Without equations, compare the kinetic energies of the boxes at the end. Explain.\n\n**(b)** Without equations, compare their momenta at the end. Explain with the help of the time.\n\n**(c)** Derive an expression for the momentum of a box with a mass $M$ at the end in terms of $F$, $D$ and $M$.\n\n**(d)** Use your expression to find the ratio $\\frac{{p_B}}{{p_A}}$. Does it agree with part (b)?",
      ["They are equal. The same force over the same distance does the same work, and all of it becomes kinetic energy.", "The momentum of B is greater. B is heavier and speeds up more slowly, so the force acts on it for a longer time and gives it a greater impulse.", r"$FD = \frac{p^2}{2M}$, so $p = \sqrt{2MFD}$.", rf"$\frac{{p_B}}{{p_A}} = \sqrt{{{q}}}{f' = {math.isqrt(q)}' if math.isqrt(q) ** 2 == q else f' \\approx {math.sqrt(q):.2f}'}$. Yes, it is greater than 1."],
      ["(a) Equal kinetic energies", "(a) Equal work of the force", "(b) B has the greater momentum", "(b) The force acts on B for a longer time", "(c) Connects $K$ and $p$ (or finds $v$ first)", "(c) $p = \\sqrt{2MFD}$", f"(d) $\\sqrt{{{q}}}$", "(d) Compares this with part (b)"])
@tpl("r_f_qual3", 2)
def _(R):
    k = R.choice([2, 3]); th = ["", "", "two", "three"][k]
    return frq(f"A block of wood floats in water with part of its volume above the surface. Then it is placed in a liquid whose density is {k} times the density of water, and it floats there too.\n\n**(a)** Without equations, compare the buoyant forces on the block in the two liquids. Explain.\n\n**(b)** Without equations, compare the volumes under the surface. Explain.\n\n**(c)** Derive an expression for the part of the volume that is under the surface in terms of the density of the block $\\rho_b$ and of the liquid $\\rho_l$.\n\n**(d)** Use the expression to check your answer in part (b).",
      ["They are equal. In both cases the block is at rest, so the buoyant force balances the same weight.", "In the denser liquid less of the block is under the surface. Each cubic centimeter of this liquid weighs more, so a smaller volume of it has to be pushed aside to balance the same weight.", r"$\rho_l g V_{under} = \rho_b g V$, so $\frac{V_{under}}{V} = \frac{\rho_b}{\rho_l}$.", f"The density of the block is the same, and $\\rho_l$ is {k} times greater, so the part under the surface is {th} times smaller. This agrees with part (b)."],
      ["(a) Equal buoyant forces", "(a) Each balances the same weight", "(b) Less volume under the surface in the denser liquid", "(b) Explains with the weight of the liquid pushed aside", "(c) Buoyant force equals the weight of the block", "(c) The ratio $\\frac{\\rho_b}{\\rho_l}$", f"(d) The part is {th} times smaller", "(d) Compares this with part (b)"])
@tpl("r_f_qual4", 2)
def _(R):
    k = R.choice([2, 3, 4]); return frq(f"Two satellites with equal masses move in circular orbits around the same planet. The orbit of satellite B has a radius {k} times as large as the orbit of satellite A.\n\n**(a)** Without equations, say which satellite is faster. Explain with the help of the force.\n\n**(b)** Derive an expression for the speed of a satellite in terms of $G$, the mass of the planet $M$ and the radius $r$.\n\n**(c)** Derive an expression for the period and find the ratio $\\frac{{T_B}}{{T_A}}$.\n\n**(d)** The mass of satellite B is doubled. How do its speed and its period change? Explain.",
      ["Satellite A. Gravity is stronger close to the planet, so a greater speed is needed to stay in a circle and not fall closer.", r"$\frac{GMm}{r^2} = \frac{mv^2}{r}$, so $v = \sqrt{\frac{GM}{r}}$.", rf"$T = \frac{{2\pi r}}{{v}} = 2\pi\sqrt{{\frac{{r^3}}{{GM}}}}$. The ratio is ${k}^{{3/2}} \approx {k ** 1.5:.1f}$.", "They do not change. The mass of the satellite cancels, because gravity and the needed centripetal force are both proportional to it."],
      ["(a) Chooses satellite A", "(a) Stronger gravity needs a greater speed", "(b) Gravity is the centripetal force", "(b) $v = \\sqrt{\\frac{GM}{r}}$", "(c) $T = 2\\pi\\sqrt{\\frac{r^3}{GM}}$", f"(c) ${k}^{{3/2}}$, about {k ** 1.5:.1f}", "(d) They do not change", "(d) The mass of the satellite cancels"])
