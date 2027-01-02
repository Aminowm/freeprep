"""Physics, part 10: AP Physics C: Electricity and Magnetism, units 1-3. English only."""
from .phys import *
from .phys import n_, m_, ok, an, ratio
from .phys3 import A_, V_, OHM, C_, UC, NC_, VM, UF, PJ, T_, EV
from .phys_ap2 import deck, K9
EPS, MU0 = " Take $\\varepsilon_0 = 8.85 \\times 10^{-12}$ C²/(N·m²).", " Take $\\mu_0 = 4\\pi \\times 10^{-7}$ T·m/A."
NUC, FLX, PF, NFC, UC2 = U("N/C"), U("N·m²/C"), U("pF"), U("nC"), U("nC/m²")
e85 = lambda j: n_(F(885, 100) * j)
def fx(q, num="", den=""):
    """A coefficient with symbols: fx(3/2, "kQ", "R") is \\frac{3kQ}{2R}."""
    q = F(q); s, q = ("-" if q < 0 else ""), abs(q)
    n = (str(q.numerator) if q.numerator != 1 or not num else "") + num; d = (str(q.denominator) if q.denominator != 1 else "") + den
    return s + (rf"\frac{{{n}}}{{{d}}}" if d else n)
def sym(R, stem, v, wrong, why, num, den="", unit="", **kw):
    """Answers that differ only in the coefficient."""
    v, out = F(v), []
    for x in [F(x) for x in wrong if x is not None] + [2 * v, v / 2, 4 * v, v / 4, 3 * v]:
        if x != v and x not in out and len(out) < 3: out.append(x)
    return mc(stem, f"${fx(v, num, den)}$" + unit, [f"${fx(x, num, den)}$" + unit for x in out], why, **kw)
TRI = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (9, 12, 15), (12, 9, 15), (8, 15, 17), (15, 8, 17), (12, 16, 20), (16, 12, 20), (24, 7, 25), (7, 24, 25)]

# ================= 1.1 Coulomb's law =================
@tpl("em_cnet", 2)
def _(R):
    f, w = R.randint(1, 20), R.randrange(5); u = U("N"); c = lambda s: f"${s}$" + " N"; r = lambda n: c((f"{f}" if f > 1 else "") + rf"\sqrt{{{n}}}")
    if w == 0: return mc(f"Three equal positive charges sit at the corners of an equilateral triangle. Each pair repels with a force of {f} N. What is the net force on one of the charges?", r(3), [c(2 * f), c(f), r(2)], "The two forces make an angle of 60°: $2F\\cos 30^\\circ = F\\sqrt{3}$.")
    if w == 1: return mc(f"Charges $+q$, $+q$ and $-q$ sit at the corners of an equilateral triangle. The force between each pair has the magnitude {f} N. What is the net force on one of the positive charges?", c(f), [r(3), c(2 * f), c(0)], "One force pushes, the other pulls. The angle between them is 120°, and two equal forces at 120° add up to the same magnitude: $2F\\cos 60^\\circ = F$.")
    if w == 2: return mc(f"Equal positive charges sit at the four corners of a square. Two neighbors repel each other with {f} N. What is the net force on one charge?", c(rf"{f if f > 1 else ''}\left(\sqrt{{2}} + \frac{{1}}{{2}}\right)"), [c(rf"{f if f > 1 else ''}\left(\sqrt{{2}} + 1\right)"), c(rf"{f if f > 1 else ''}\left(2 + \frac{{1}}{{2}}\right)"), c(rf"{f if f > 1 else ''}\left(\sqrt{{2}} - \frac{{1}}{{2}}\right)")], "The neighbors give $F\\sqrt{2}$ along the diagonal. The opposite corner is $\\sqrt{2}$ times farther away, so it gives $\\frac{F}{2}$ in the same direction.")
    if w == 3: return mc(f"Charges $+q$ sit at three corners of a square. Two neighbors repel each other with {f} N. What is the net force on the charge at the middle corner of the three?", r(2), [c(2 * f), c(f), c(rf"{f if f > 1 else ''}\left(\sqrt{{2}} + \frac{{1}}{{2}}\right)")], "The two forces are perpendicular: $\\sqrt{F^2 + F^2} = F\\sqrt{2}$.")
    return mc(f"Charges $+q$, $-q$, $+q$ and $-q$ sit at the corners of a square in this order. Two neighbors attract each other with {f} N. What is the net force on one charge?", c(rf"{f if f > 1 else ''}\left(\sqrt{{2}} - \frac{{1}}{{2}}\right)"), [c(rf"{f if f > 1 else ''}\left(\sqrt{{2}} + \frac{{1}}{{2}}\right)"), r(2), c(0)], "The neighbors pull with $F\\sqrt{2}$ along the diagonal to the center. The opposite corner has the same sign and pushes outward with $\\frac{F}{2}$.")
@tpl("em_cequil", 2)
def _(R):
    n, a, w = R.choice([2, 3, 4, 5]), R.choice([1, 2, 3, 4, 5]), R.randrange(2); d = R.choice([10, 12, 15, 20, 24, 30, 36, 40, 45, 60, 90])
    v = F(d, n - 1 if w else n + 1)
    if w: return an(R, f"A charge of $+{a * n * n}$ μC and a charge of $-{a}$ μC are fixed {d} cm apart. At one point on the line through them a third charge feels no net force. How far is this point from the negative charge?", v, [F(d, n + 1), F(d, n * n - 1), F(d, n * n + 1), F(d * n, n - 1)], f"Between unlike charges the two forces point the same way, so the point is outside, on the side of the smaller charge: $\\frac{{{n * n}}}{{(d + x)^2}} = \\frac{{1}}{{x^2}}$, $d + x = {n}x$, $x = \\frac{{{d}}}{{{n - 1}}}$.", CM)
    return an(R, f"Charges of $+{a}$ μC and $+{a * n * n}$ μC are fixed {d} cm apart. At one point between them a third charge feels no net force. How far is this point from the smaller charge?", v, [F(d, n * n + 1), F(d * n, n + 1), F(d, n - 1), F(d, 2)], f"$\\frac{{1}}{{x^2}} = \\frac{{{n * n}}}{{(d - x)^2}}$, so $d - x = {n}x$ and $x = \\frac{{{d}}}{{{n + 1}}}$.", CM)
@tpl("em_cpend", 3)
def _(R):
    g, q0 = R.choice([(30, 3), (120, 6), (F(15, 2), F(3, 2)), (270, 9), (F(6, 5), F(3, 5)), (F(27, 10), F(9, 10))]); j = R.choice([1, 2, 3, 4, F(1, 2)]); l, w = 50 * j, R.randrange(3); F0 = F(g, 1000) * 10 * F(3, 4)
    st = f"Two small balls with equal charges hang from one point on threads {n_(l)} cm long. Each ball has a mass of {n_(g)} g, and each thread makes an angle of 37° with the vertical. Take $g = 10$ m/s², $\\sin 37^\\circ = 0.6$ and $\\cos 37^\\circ = 0.8$. "
    if w == 0: return an(R, st + "What is the electric force on each ball?", F0, [F0 * F(4, 5), F0 * F(5, 3), F0 * F(4, 3), 2 * F0], f"The threads balance the weight and the electric force: $F = mg\\tan 37^\\circ = {n_(F(g, 1000) * 10)} \\cdot 0.75 = {n_(F0)}$.", N)
    if w == 1: t = F(g, 100) / F(4, 5); return an(R, st + "What is the tension in each thread?", t, [F(g, 100), F(g, 100) * F(4, 5), F0, F(g, 100) / F(3, 5)], f"$T\\cos 37^\\circ = mg$, $T = \\frac{{{n_(F(g, 100))}}}{{0.8}} = {n_(t)}$.", N)
    return an(R, st + "What is the charge of each ball? Take $k = 9 \\times 10^9$ N·m²/C².", q0 * j, [q0 * j / 2, q0 * j * 2, q0 * j * 4, q0 * j * F(5, 3)], f"$F = mg\\tan 37^\\circ = {n_(F0)}$ N. The distance is $r = 2 \\cdot {n_(F(l, 100))} \\cdot 0.6 = {n_(F(l, 100) * F(6, 5))}$ m. $q = r\\sqrt{{\\frac{{F}}{{k}}}} = {n_(q0 * j)}$ μC.", UC)
@tpl("em_cacc", 1)
def _(R):
    m, k, a, q = R.choice([1, 2, 3, 4, 5]), R.choice([2, 3, 4, 5, 6]), R.choice([2, 3, 4, 6, 10, 12, 15, 20, 24, 30, 40, 60]), R.choice([2, 3, 4]); w = R.randrange(2)
    st = f"Two small balls repel each other on a smooth horizontal table. Ball A has a mass of {m} g and a charge of {q} nC. Ball B has a mass of {m * k} g and a charge of {q * R.choice([2, 3, 5])} nC. At some moment the acceleration of ball {'B' if w else 'A'} is {a} m/s². "
    v = F(a * k) if w else F(a, k); return an(R, st + f"What is the acceleration of ball {'A' if w else 'B'} at this moment?", v, [a, F(a, k) if w else a * k, v * 2, v * 3], f"The forces on the two balls are equal by Newton's third law, whatever the charges are. The {'lighter' if w else 'heavier'} ball has {k} times the {'acceleration' if w else 'mass'}{'' if w else f', so its acceleration is {k} times smaller'}.", MS2)
@tpl("em_cvec", 2)
def _(R):
    a, b, c = R.choice(TRI[:8]); k = R.choice([1, 2, 3, 4, 5]); return an(R, f"A charge sits at the origin. A charge on the $x$-axis pushes it with a force of {a * k} N, and a charge on the $y$-axis pushes it with {b * k} N. What is the magnitude of the net force?", c * k, [(a + b) * k, abs(a - b) * k, F((a + b) * k, 2)], f"The forces are perpendicular: $\\sqrt{{{a * k}^2 + {b * k}^2}} = {c * k}$.", N)

# ================= 1.2 fields of point charges and continuous charge =================
@tpl("em_frod", 2)
def _(R):
    d, l, q = R.choice([1, 2, 3, 4, 5, 6, 10]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 15, 20]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12]); D, L_ = F(d, 10), F(l, 10); v = 9 * q / (D * (D + L_))
    return an(R, f"A thin rod {l * 10} cm long carries a charge of {q} nC spread evenly. What is the electric field on the axis of the rod, {d * 10} cm from its nearer end?" + K9, v, [9 * q / (D + L_ / 2) ** 2, 9 * q / D ** 2, 9 * q / (D + L_) ** 2, 9 * q / L_ ** 2], f"$E = \\int_d^{{d + L}} \\frac{{k\\lambda\\,dx}}{{x^2}} = k\\lambda\\left(\\frac{{1}}{{d}} - \\frac{{1}}{{d + L}}\\right) = \\frac{{kQ}}{{d(d + L)}} = \\frac{{{9 * q}}}{{{n_(D)} \\cdot {n_(D + L_)}}} = {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_fring", 2)
def _(R):
    r, x, s = R.choice(TRI[:4] + TRI[6:8]); j, q = R.choice([F(1, 10), F(1, 100), F(1, 20)]), R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]); r, x, s = r * j, x * j, s * j; v = 9 * q * x / s ** 3
    return an(R, f"A thin ring with a radius of {n_(r * 100)} cm carries a charge of {q} nC spread evenly. What is the electric field on the axis of the ring, {n_(x * 100)} cm from its center?" + K9, v, [9 * q / s ** 2, 9 * q / x ** 2, 9 * q * r / s ** 3], f"Every element is $\\sqrt{{R^2 + x^2}} = {n_(s)}$ m away, and only the parts along the axis add up: $E = \\frac{{kQx}}{{(R^2 + x^2)^{{3/2}}}} = \\frac{{{9 * q} \\cdot {n_(x)}}}{{{n_(s)}^3}} = {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_farc", 3)
def _(R):
    l, r, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(9, 10), 1]), R.randrange(3); e = 9 * l / r
    if w == 0: return an(R, f"A thin plastic rod is bent into a semicircle with a radius of {n_(r * 100)} cm. It carries {l} nC on every meter of its length. What is the electric field at the center of the semicircle?" + K9, 2 * e, [e, 4 * e, 3 * e, e / r], f"Only the parts along the axis of symmetry add up: $E = \\int_0^\\pi \\frac{{k\\lambda R\\sin\\theta\\,d\\theta}}{{R^2}} = \\frac{{2k\\lambda}}{{R}} = {n_(2 * e)}$.", NUC) if ok(2 * e) else None
    if w == 1: s = lambda z: f"${z}$ N/C"; return mc(f"A thin plastic rod is bent into a quarter of a circle with a radius of {n_(r * 100)} cm. It carries {l} nC on every meter of its length. What is the magnitude of the electric field at the center of the circle?" + K9, s(f"{n_(e)}\\sqrt{{2}}"), [s(n_(e)), s(n_(2 * e)), s(f"{n_(e)}\\sqrt{{3}}")], f"$E_x = E_y = \\int_0^{{\\pi/2}} \\frac{{k\\lambda}}{{R}}\\cos\\theta\\,d\\theta = \\frac{{k\\lambda}}{{R}} = {n_(e)}$. The two parts are perpendicular.") if ok(e) else None
    j = R.choice([2, 3, 4, 5]); return sym(R, f"A charge ${j}Q$ is spread evenly along a semicircle of radius $R$. What is the electric field at its center?", 2 * j, [j, 4 * j, F(j, 2)], f"$E = \\frac{{2k\\lambda}}{{R}}$ with $\\lambda = \\frac{{{j}Q}}{{\\pi R}}$.", "kQ", "\\pi R^2")
@tpl("em_fdisk", 3)
def _(R):
    r, z, s = R.choice(TRI[:4] + TRI[6:8] + TRI[10:12]); j = R.choice([1, 2, 3, 4, 5, 6, 8, 10]); c = F(z, s); v = 500 * j * (1 - c)
    return an(R, f"A thin disk with a radius of {r} cm has a charge of ${e85(j)}$ nC on every square meter of its surface. What is the electric field on its axis, {z} cm from the center?" + EPS, v, [500 * j, 500 * j * c, 1000 * j * (1 - c), 500 * j * (1 - F(z * z, s * s))], f"The disk is a set of rings: $E = \\frac{{\\sigma}}{{2\\varepsilon_0}}\\left(1 - \\frac{{z}}{{\\sqrt{{z^2 + R^2}}}}\\right) = {500 * j}\\left(1 - \\frac{{{z}}}{{{s}}}\\right) = {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_ftotal", 1)
def _(R):
    a, l, n = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 12]), R.choice([1, 2, 3, 4]), R.choice([1, 2, 3]); w = R.randrange(3)
    p = lambda v, m: v if m == 1 else f"{v}^{m}"
    if w < 2: v = F(a * l ** (n + 1), n + 1); return an(R, f"A thin rod lies on the $x$-axis from $x = 0$ to $x = {l}$ m. Its linear charge density is $\\lambda = {a if a > 1 else ''}{p('x', n)}$, in nC/m with $x$ in meters. What is the total charge of the rod?", v, [a * l ** (n + 1), a * l ** n, F(a * l ** n, n + 1) if l > 1 else a * (n + 1), v * n if n > 1 else 3 * v], f"$Q = \\int_0^{l} {a if a > 1 else ''}{p('x', n)}\\,dx = \\frac{{{a} \\cdot {l}^{n + 1}}}{{{n + 1}}} = {n_(v)}$.", NFC)
    v = F(2 * a * l ** (n + 2), n + 2); return sym(R, f"A flat disk with a radius of {l} m has the surface charge density $\\sigma = {a if a > 1 else ''}{p('r', n)}$, in nC/m² with $r$ in meters. What is its total charge?", v, [a * l ** (n + 2), F(a * l ** (n + 2), n + 2), 2 * a * l ** (n + 2), F(2 * a * l ** (n + 1), n + 1)], f"A thin ring has the area $2\\pi r\\,dr$: $Q = \\int_0^{l} \\sigma \\cdot 2\\pi r\\,dr = 2\\pi \\cdot {a} \\cdot \\frac{{{l}^{n + 2}}}{{{n + 2}}}$.", "\\pi", "", " nC")
@tpl("em_fvary", 3)
def _(R):
    a, d, l, n = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([1, 2, 3]), R.choice([1, 2, 3]), R.choice([2, 3]); D = d + l; v = F(9 * a * (D ** (n - 1) - d ** (n - 1)), n - 1)
    return an(R, f"A thin rod lies on the $x$-axis from $x = {d}$ m to $x = {D}$ m. Its linear charge density is $\\lambda = {a if a > 1 else ''}x^{n}$, in nC/m with $x$ in meters. What is the magnitude of the electric field at the origin?" + K9, v, [F(9 * a * (D ** (n + 1) - d ** (n + 1)), n + 1), F(9 * a * D ** n, d * d), v / 9 * 4, 2 * v], f"$E = \\int \\frac{{k\\lambda\\,dx}}{{x^2}} = 9 \\cdot {a}\\int_{d}^{D} {'dx' if n == 2 else 'x' + chr(92) + ',dx'} = {n_(v)}$.", NUC)
@tpl("em_fline2", 2)
def _(R):
    q, d, w = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([F(3, 10), F(6, 10), 1, 3, F(3, 2)]), R.randrange(2); x, y, s = R.choice(TRI[:4]); j = F(1, 10); E0 = 9 * q / (s * j) ** 2
    v = 2 * E0 * F(x, s) if w else 2 * E0 * F(y, s)
    st = f"Two charges, $+{q}$ nC and ${'-' if w else '+'}{q}$ nC, are on the $x$-axis at $x = -{x * 10}$ cm and $x = {x * 10}$ cm. "
    return an(R, st + f"What is the magnitude of the electric field at the point $y = {y * 10}$ cm on the $y$-axis?" + K9, v, [2 * E0, E0, 2 * E0 * (F(y, s) if w else F(x, s)), 2 * 9 * q / (y * j) ** 2], f"Each charge gives $\\frac{{kq}}{{r^2}} = \\frac{{{9 * q}}}{{{n_(s * j)}^2}} = {n_(E0)}$ N/C. The parts along the {'y' if w else 'x'}-axis cancel. Along the {'x' if w else 'y'}-axis: $2 \\cdot {n_(E0)} \\cdot \\frac{{{x if w else y}}}{{{s}}} = {n_(v)}$.", NUC) if ok(v) and ok(E0, 4) else None
deck("em_fdeck", 1, [
 ("What is the electric field at the center of a ring with an evenly spread charge?", "Zero", ["$\\frac{kQ}{R^2}$", "$\\frac{kQ}{R}$", "$\\frac{2kQ}{R^2}$"], "Each element has a partner on the opposite side, and their fields cancel."),
 ("Where on the axis of a charged ring of radius $R$ is the electric field greatest?", "At a distance $\\frac{R}{\\sqrt{2}}$ from the center", ["At the center", "At a distance $R$ from the center", "At a distance $2R$ from the center"], "$\\frac{d}{dx}\\left[\\frac{x}{(x^2 + R^2)^{3/2}}\\right] = 0$ gives $R^2 - 2x^2 = 0$."),
 ("A rod of length $L$ has a charge $Q$. What does its field look like at a distance $x$ much greater than $L$?", "$\\frac{kQ}{x^2}$, like the field of a point charge", ["$\\frac{kQ}{Lx}$", "$\\frac{2kQ}{Lx}$", "It is uniform"], "From far away the size of the rod does not matter."),
 ("How does the field of a very long straight charged wire depend on the distance $r$?", "It is proportional to $\\frac{1}{r}$", ["It is proportional to $\\frac{1}{r^2}$", "It does not depend on $r$", "It is proportional to $\\frac{1}{r^3}$"], "$E = \\frac{\\lambda}{2\\pi\\varepsilon_0r}$."),
 ("A very long rod with the linear charge density $\\lambda$ begins at a distance $d$ from a point on its axis and goes away from the point. What is the field at this point?", "$\\frac{k\\lambda}{d}$", ["$\\frac{2k\\lambda}{d}$", "$\\frac{k\\lambda}{d^2}$", "$\\frac{k\\lambda}{2d}$"], "$\\int_d^\\infty \\frac{k\\lambda\\,dx}{x^2} = \\frac{k\\lambda}{d}$."),
 ("A small negative charge is placed on the axis of a positively charged ring, near the center, and released. How does it move?", "It oscillates about the center", ["It flies away along the axis", "It stays at rest", "It moves to the edge of the ring"], "The field grows in proportion to $x$ near the center, and the force pulls the charge back."),
 ("Which expression gives the magnitude of the field $dE$ of a small element with the charge $dq$ at a distance $r$?", "$\\frac{k\\,dq}{r^2}$", ["$\\frac{k\\,dq}{r}$", "$\\frac{k\\,dq}{r^3}$", "$k\\,dq\\,r^2$"], "A small element acts like a point charge."),
 ("Why is the field on the perpendicular bisector of an evenly charged rod perpendicular to the rod?", "For every element there is another one on the other side, and their parts along the rod cancel", ["The charge is only in the middle of the rod", "The rod is a conductor", "The field of every element is perpendicular to the rod"], "Symmetry removes one component before you integrate."),
 ("A point charge $Q$ and a ring with the same charge $Q$ are compared at the same distance $x$ on the axis of the ring. Which field is stronger?", "The field of the point charge", ["The field of the ring", "They are equal", "It depends on the sign of $Q$"], "The elements of the ring are farther away than $x$, and only a part of each field is along the axis."),
 ("Half of a ring has the charge $+Q$ and the other half has $-Q$. What can be said about the field at the center?", "It is not zero and points toward the negative half", ["It is zero", "It is not zero and points toward the positive half", "It points along the axis of the ring"], "Both halves give fields in the same direction."),
 ("What is the field at the center of an evenly charged thin circular arc of 360°, compared with that of 180°?", "It is zero, and the field of the half circle is not", ["It is twice as great", "It is the same", "It is half as great"], "The second half cancels the field of the first."),
 ("Which quantity do you need to write $dq$ for a thin ring cut from a disk with the surface density $\\sigma$?", "$\\sigma \\cdot 2\\pi r\\,dr$", ["$\\sigma\\pi r^2$", "$\\sigma\\,dr$", "$\\sigma \\cdot 4\\pi r^2\\,dr$"], "The area of a thin ring is its length times its width."),
])

# ================= 1.3 flux =================
@tpl("em_xflat", 1)
def _(R):
    e, a, t = R.choice([100, 200, 300, 400, 500, 800, 1000, 2000]), R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), F(2, 5), 2, 3]), R.choice([37, 53, 60, 30, 90]); w = R.randrange(2)
    sn, cs = {30: (F(1, 2), None), 37: (F(3, 5), F(4, 5)), 53: (F(4, 5), F(3, 5)), 60: (None, F(1, 2)), 90: (F(1), F(0))}[t]; c = sn if w else cs
    if c is None or c == 0 or t == 90 and not w: return None
    o = cs if w else sn; v = e * a * c; h = f"$\\{'sin' if w else 'cos'} {t}^\\circ = {n_(c)}$"
    return an(R, f"A flat surface with an area of {n_(a)} m² is in a uniform electric field of {e} N/C. The angle between the field and {'the surface' if w else 'the normal to the surface'} is {t}°. What is the electric flux through the surface?" + ("" if t == 90 else f" {h}."), v, [e * a, e * a * o if o else 2 * e * a, e / a, e * a / 2], f"$\\Phi = EA\\cos\\theta$, where $\\theta$ is the angle with the normal: ${e} \\cdot {n_(a)} \\cdot {n_(c)} = {n_(v)}$.", FLX)
@tpl("em_xcube", 2)
def _(R):
    a, b, x0, s, w = R.choice([10, 20, 30, 50, 100, 200]), R.choice([0, 0, 50, 100, 200]), R.choice([0, 1, 2, 3]), R.choice([1, 2, 3, F(1, 2)]), R.randrange(2); v = a * s ** 3
    st = f"The electric field in a region points along the $x$-axis: $E_x = {a}x{f' + {b}' if b else ''}$, in N/C with $x$ in meters. A cube with edges of {n_(s)} m stands with two of its faces at $x = {x0}$ m and $x = {n_(x0 + s)}$ m. "
    if w: q = F(885, 100) * v; return an(R, st + "What charge is inside the cube?" + EPS, q, [q * s if s != 1 else 2 * q, q / s if s != 1 else q / 2, F(885, 100) * (a * (x0 + s) + b) * s * s, q / 6], f"The net flux is $a \\cdot L^3 = {n_(v)}$ N·m²/C. By Gauss's law $q = \\varepsilon_0\\Phi = {n_(q)} \\times 10^{{-12}}$ C.", U("pC")) if ok(q, 4) else None
    return an(R, st + "What is the net electric flux through the cube?", v, [(a * (x0 + s) + b) * s * s, a * s * s if s != 1 else 2 * v, 6 * v, (a * x0 + b) * s * s if a * x0 + b else 3 * v], f"Only two faces matter: $\\left(E(x_2) - E(x_1)\\right)L^2 = {a} \\cdot {n_(s)} \\cdot {n_(s)}^2 = {n_(v)}$.", FLX)
@tpl("em_xpoint", 2)
def _(R):
    j, w = R.choice([6, 12, 18, 24, 30, 36, 48, 60]), R.randrange(5); q = f"A point charge of ${e85(j)}$ nC "; t = 1000 * j
    st, v, wr, why = [("is at the center of a cube. What is the electric flux through one face of the cube?", F(t, 6), [t, F(t, 4), F(t, 8)], "The whole flux $\\frac{q}{\\varepsilon_0}$ is shared equally by six faces."), ("is at a corner of a cube. What is the total electric flux through the cube?", F(t, 8), [F(t, 6), t, F(t, 4)], "Eight such cubes around the corner would surround the charge completely, so one of them gets $\\frac{1}{8}$."), ("is at the center of one face of a cube. What is the flux that leaves through the other five faces?", F(t, 2), [t, F(5 * t, 6), F(t, 6)], "Two such cubes would surround the charge, so one gets half of the flux. No flux passes along the face with the charge."), ("is inside a closed sphere, halfway between its center and its wall. What is the electric flux through the sphere?", F(t), [F(t, 2), F(t, 4), 2 * t], "The position inside does not matter: $\\Phi = \\frac{q}{\\varepsilon_0}$."), ("is at a corner of a cube. What is the flux through one of the faces that do not touch this corner?", F(t, 24), [F(t, 6), F(t, 8), F(t, 3)], "The cube gets $\\frac{1}{8}$ of the flux. Along the three faces with the charge the flux is zero, and the other three share it equally.")][w]
    return an(R, q + st + EPS, v, wr, why + f" $\\frac{{q}}{{\\varepsilon_0}} = {t}$.", FLX) if ok(v) else None
@tpl("em_xhemi", 2)
def _(R):
    e, r, w = R.choice([100, 200, 300, 400, 500, 600, 800]), R.choice([1, 2, 3, F(1, 2), F(1, 5), F(1, 10)]), R.randrange(3)
    st, c, wr, why = [(f"An open hemisphere with a radius of {n_(r)} m is in a uniform electric field of {e} N/C that is parallel to its axis. What is the magnitude of the flux through the curved surface?", 1, [2, 4, F(1, 2)], "The same lines cross the flat circle at the base, so $\\Phi = E\\pi R^2$."), (f"A cone with a base of radius {n_(r)} m stands in a uniform electric field of {e} N/C that is parallel to its axis. What is the magnitude of the flux through the side surface?", 1, [2, F(1, 3), F(1, 2)], "The lines that cross the side also cross the base: $\\Phi = E\\pi R^2$."), (f"A flat circular loop with a radius of {n_(r)} m is turned so that a uniform electric field of {e} N/C makes an angle of 60° with the normal to the loop. What is the flux through it?", F(1, 2), [1, 2, F(1, 4)], "$\\Phi = E\\pi R^2\\cos 60^\\circ$.")][w]
    return sym(R, st, c * e * r * r, [x * e * r * r for x in wr], why, "\\pi", "", " N·m²/C") if (c * e * r * r).denominator == 1 and all(F(x * e * r * r).denominator < 4 for x in wr) else None
@tpl("em_xint", 3)
def _(R):
    c, a, b, n = R.choice([10, 20, 30, 40, 60, 100, 120]), R.choice([1, 2, 3, 4]), R.choice([1, 2, 3, 5]), R.choice([1, 2]); v = F(c * a ** (n + 1) * b, n + 1)
    if a == b: return None
    return an(R, f"A rectangle lies in the $xy$-plane between $x = 0$ and $x = {a}$ m and between $y = 0$ and $y = {b}$ m. The electric field is perpendicular to it and grows with $x$: $E = {c}x{'^2' if n == 2 else ''}$, in N/C with $x$ in meters. What is the electric flux through the rectangle?", v, [c * a ** n * a * b, c * a ** n * b if a > 1 else 3 * v, F(c * a * b ** (n + 1), n + 1), v * 2 if n == 2 else v / 2], f"A strip of width $dx$ has the area ${b}\\,dx$: $\\Phi = \\int_0^{a} {c}x{'^2' if n == 2 else ''} \\cdot {b}\\,dx = {n_(v)}$.", FLX)
@tpl("em_xnet", 1)
def _(R):
    a, b, c = R.randint(2, 12), R.randint(1, 9), R.randint(1, 9); v = a - b
    if v in (0, c) or v == -c or a == b + 2 * c: return None
    f = lambda x: f"${fx(x, 'q', chr(92) + 'varepsilon_0')}$" if x else "$0$"
    return mc(f"Charges $+{a}q$ and $-{b if b > 1 else ''}q$ are inside a closed surface, and a charge $+{c if c > 1 else ''}q$ is outside it. What is the net electric flux through the surface?", f(v), [f(v + c), f(a + b), f(-v)], "Only the charge inside counts: $\\Phi = \\frac{q_{in}}{\\varepsilon_0}$. Lines of the outside charge enter and leave.")
@tpl("em_xvec", 2)
def _(R):
    a, b, c, A = R.choice([1, 2, 3, 4, 5, 6]) * 100, R.choice([1, 2, 3, 4, 5, 7]) * 100, R.choice([2, 3, 4, 5, 8]) * 100, R.choice([F(1, 10), F(1, 5), F(1, 2), 2, 3, 4]); w = R.randrange(3); v = [c, a, b][w] * A
    if len({a, b, c}) < 3: return None
    return an(R, f"A uniform electric field is $\\vec E = {a}\\hat{{i}} + {b}\\hat{{j}} + {c}\\hat{{k}}$, in N/C. A flat surface with an area of {n_(A)} m² lies in the ${['xy', 'yz', 'xz'][w]}$-plane. What is the magnitude of the flux through it?", v, [x * A for x in (a, b, c, a + b + c) if x * A != v], f"The normal to the surface is along the ${'zxy'[w]}$-axis, so only this component counts: ${[c, a, b][w]} \\cdot {n_(A)} = {n_(v)}$.", FLX)
deck("em_xdeck", 1, [
 ("A closed surface contains no charge. What is the net electric flux through it?", "Zero", ["It depends on the charges outside", "It depends on the shape of the surface", "It is positive"], "All lines that enter also leave."),
 ("The net flux through a closed surface is zero. What must be true?", "The net charge inside is zero", ["The field is zero everywhere on the surface", "There are no charges inside", "There are no charges outside"], "There can be a field on the surface, and there can be equal positive and negative charges inside."),
 ("A spherical surface around a point charge is replaced by a sphere with twice the radius. How does the flux through it change?", "It does not change", ["It becomes 4 times smaller", "It becomes 2 times smaller", "It becomes 4 times greater"], "The field falls 4 times, and the area grows 4 times."),
 ("A point charge moves from the center of a closed box to a point near its wall, still inside. What changes?", "The flux through single walls, but not the total flux", ["The total flux", "Nothing changes", "Both the total flux and the charge inside"], "The total is always $\\frac{q}{\\varepsilon_0}$."),
 ("When is the flux through a flat surface in a uniform field greatest?", "When the surface is perpendicular to the field", ["When the surface is parallel to the field", "When the angle between the surface and the field is 45°", "It is always the same"], "$\\Phi = EA\\cos\\theta$ with the angle between the field and the normal."),
 ("What is the flux of a uniform field through a whole closed cube?", "Zero, for any position of the cube", ["$EL^2$", "$6EL^2$", "Zero only if the faces are parallel to the field"], "There is no charge inside, so the flux in is equal to the flux out."),
 ("Which unit can be used for electric flux?", "V·m", ["V/m", "N/C", "C/m²"], "N·m²/C is the same as V·m."),
 ("What does a negative net flux through a closed surface mean?", "There is a negative net charge inside", ["The surface is open", "The field is zero", "There is a negative charge outside"], "More lines enter than leave."),
 ("An electric dipole is completely inside a closed surface. What is the net flux?", "Zero", ["$\\frac{q}{\\varepsilon_0}$", "$\\frac{2q}{\\varepsilon_0}$", "It depends on the distance between the charges"], "The net charge of a dipole is zero."),
])

# ================= 1.4 Gauss's law =================
@tpl("em_gsph", 2)
def _(R):
    r0, r = R.choice([(20, 10), (30, 10), (30, 20), (40, 10), (40, 20), (50, 20), (60, 30), (30, 60), (20, 40), (10, 30), (20, 50), (30, 90)]); q = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12]); a, b = F(r0, 100), F(r, 100); ins = r < r0; v = 9 * q * b / a ** 3 if ins else 9 * q / b ** 2
    return an(R, f"A solid insulating sphere with a radius of {r0} cm has a charge of {q} nC spread evenly through its volume. What is the electric field {r} cm from its center?" + K9, v, [9 * q / b ** 2 if ins else 9 * q * b / a ** 3, 9 * q / a ** 2, 9 * q * b * b / a ** 4 if ins else 9 * q / (b - a) ** 2], (f"Inside the sphere only the charge within the radius $r$ counts: $q_{{in}} = Q\\frac{{r^3}}{{R^3}}$, so $E = \\frac{{kQr}}{{R^3}} = \\frac{{{9 * q} \\cdot {n_(b)}}}{{{n_(a)}^3}}$" if ins else f"Outside the sphere acts like a point charge: $E = \\frac{{kQ}}{{r^2}} = \\frac{{{9 * q}}}{{{n_(b)}^2}}$") + f" $= {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_gline", 1)
def _(R):
    l, r, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(3, 5), F(9, 10), 1, 2]), R.randrange(2); v = 18 * l / r
    if not ok(v): return None
    if w: return an(R, f"The electric field {n_(r * 100)} cm from a long straight charged wire is ${n_(v)}$ N/C. What is the linear charge density of the wire?" + K9, l, [2 * l, F(l, 2), l / r if r != 1 else 4 * l, 4 * l], f"$E = \\frac{{2k\\lambda}}{{r}}$, so $\\lambda = \\frac{{Er}}{{2k}} = \\frac{{{n_(v)} \\cdot {n_(r)}}}{{18 \\times 10^9}} = {l} \\times 10^{{-9}}$ C/m.", U("nC/m"))
    return an(R, f"A long straight wire has a linear charge density of {l} nC/m. What is the electric field {n_(r * 100)} cm from it?" + K9, v, [v / 2, v / r if r != 1 else 2 * v, v / 2 / r if r != 1 else 4 * v, 2 * v], f"A cylinder around the wire: $E \\cdot 2\\pi rL = \\frac{{\\lambda L}}{{\\varepsilon_0}}$, $E = \\frac{{2k\\lambda}}{{r}} = \\frac{{{18 * l}}}{{{n_(r)}}} = {n_(v)}$.", NUC)
@tpl("em_gcylin", 3)
def _(R):
    j, r0, r = R.choice([1, 2, 4, 6, 8, 10, 20]), *R.choice([(10, 5), (20, 10), (20, 5), (40, 10), (40, 20), (10, 20), (10, 40), (20, 40), (20, 80)]); a, b = F(r0, 100), F(r, 100); ins = r < r0; v = 500 * j * b if ins else 500 * j * a * a / b
    return an(R, f"A very long insulating cylinder with a radius of {r0} cm has an even volume charge density of ${e85(j)}$ nC/m³. What is the electric field {r} cm from its axis?" + EPS, v, [2 * v, 500 * j * a, 500 * j * a * a / b if ins else 500 * j * b, v * 2 / 3], f"$E \\cdot 2\\pi rL = \\frac{{\\rho\\pi {'r' if ins else 'R'}^2L}}{{\\varepsilon_0}}$, so $E = {'\\frac{\\rho r}{2\\varepsilon_0}' if ins else '\\frac{\\rho R^2}{2\\varepsilon_0r}'} = {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_gplanes", 2)
def _(R):
    a, b, s, w = R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, -1]), R.randrange(2)
    if a <= b: return None
    b *= s; v = 500 * abs(a - b if w else a + b); o = 500 * abs(a + b if w else a - b)
    return an(R, f"Two large parallel sheets have the surface charge densities $+{e85(a)}$ nC/m² and ${'+' if b > 0 else '-'}{e85(abs(b))}$ nC/m². What is the magnitude of the electric field {'between them' if w else 'outside, near the sheets'}?" + EPS, v, [o, 2 * v, 500 * a, 1000 * a], f"Each sheet gives $\\frac{{\\sigma}}{{2\\varepsilon_0}}$: {500 * a} and {500 * abs(b)} N/C. {'Between' if w else 'Outside'} the sheets these fields point {'the same way' if (w == 1) == (b < 0) else 'in opposite directions'}: ${max(500 * a, 500 * abs(b))} {'+' if (w == 1) == (b < 0) else '-'} {min(500 * a, 500 * abs(b))} = {v}$.", NUC)
@tpl("em_gshell", 2)
def _(R):
    q, Q_, r, w = R.choice([1, 2, 3, 4, 5, 6]), R.choice([-8, -5, -4, -3, -2, 2, 3, 4, 5, 6, 8]), R.choice([10, 20, 30, 50, 60]), R.randrange(2); b = F(r, 100); R_ = r + 10 if w else r - R.choice([5, 8]); t = q if w else q + Q_
    if t == 0 or R_ <= 0: return None
    v = 9 * abs(t) / b ** 2; return an(R, f"A point charge of $+{q}$ nC is at the center of a thin spherical shell with a radius of {R_} cm. The shell has a charge of ${'+' if Q_ > 0 else '-'}{abs(Q_)}$ nC spread evenly. What is the magnitude of the electric field {r} cm from the center?" + K9, v, [9 * abs(q + Q_) / b ** 2 if w else 9 * q / b ** 2, 9 * abs(Q_) / b ** 2, 9 * (q + abs(Q_)) / b ** 2], ("This point is inside the shell, and the charge of the shell gives no field there. " if w else "This point is outside the shell, so both charges count. ") + f"$E = \\frac{{k|q_{{in}}|}}{{r^2}} = \\frac{{9 \\cdot {abs(t)}}}{{{n_(b)}^2}} = {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_gvary", 3)
def _(R):
    n, w = R.choice([-1, 1, 2, 3]), R.randrange(3); rho = {-1: "\\frac{a}{r}", 1: "ar", 2: "ar^2", 3: "ar^3"}[n]; p = lambda s, k: s if k == 1 else ("" if k == 0 else f"{s}^{k}")
    st = f"An insulating sphere of radius $R$ has the volume charge density $\\rho = {rho}$, where $a$ is a constant. "; c = F(1, n + 3)
    if w == 0: return sym(R, st + "What is the total charge of the sphere?", 4 * c, [F(4, 3), 4, 2 * c, c, F(4, n + 2)], f"A thin shell has the volume $4\\pi r^2\\,dr$: $Q = \\int_0^R {rho} \\cdot 4\\pi r^2\\,dr = {fx(4 * c, chr(92) + 'pi aR^' + str(n + 3))}$.", f"\\pi a{p('R', n + 3)}")
    if w == 1: return sym(R, st + "What is the electric field at a distance $r$ from the center, inside the sphere?", c, [F(1, 3), 1, F(1, n + 4), F(1, 2)], f"$E \\cdot 4\\pi r^2 = \\frac{{1}}{{\\varepsilon_0}}\\int_0^r {rho} \\cdot 4\\pi r^2\\,dr = {fx(4 * c, chr(92) + 'pi ar^' + str(n + 3), chr(92) + 'varepsilon_0')}$.", f"a{p('r', n + 1)}", "\\varepsilon_0")
    return sym(R, st + "What is the electric field at a distance $r$ from the center, outside the sphere?", c, [F(1, 3), 1, F(1, n + 4), F(1, 2)], f"The whole charge $Q = {fx(4 * c, chr(92) + 'pi aR^' + str(n + 3))}$ counts: $E = \\frac{{Q}}{{4\\pi\\varepsilon_0r^2}}$.", f"aR^{n + 3}", "\\varepsilon_0r^2")
@tpl("em_gvnum", 3)
def _(R):
    n, j, r = R.choice([1, 2]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([1, 2, 3, F(1, 2)]); v = 1000 * j * r ** (n + 1) / (n + 3)
    return an(R, f"An insulating sphere with a radius of {n_(r * 2)} m has the volume charge density $\\rho = {e85(j)}r{'^2' if n == 2 else ''}$, in nC/m³ with $r$ in meters. What is the electric field at $r = {n_(r)}$ m?" + EPS, v, [1000 * j * r ** (n + 1) / 3, 1000 * j * r ** (n + 1), 1000 * j * r ** n / (n + 3) if r != 1 else v * 2, v * 4], f"$E \\cdot 4\\pi r^2 = \\frac{{1}}{{\\varepsilon_0}}\\int_0^r \\rho \\cdot 4\\pi r^2\\,dr$. With $\\rho = ar{'^2' if n == 2 else ''}$ this gives $E = \\frac{{ar^{n + 1}}}{{{n + 3}\\varepsilon_0}} = \\frac{{{1000 * j} \\cdot {n_(r)}^{n + 1}}}{{{n + 3}}} = {n_(v)}$.", NUC) if ok(v) else None
@tpl("em_gslab", 2)
def _(R):
    j, d, x = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), *R.choice([(20, 5), (20, 8), (40, 10), (40, 15), (20, 30), (10, 20), (30, 40), (40, 50), (60, 20), (60, 45)]); ins = 2 * x < d; z = F(x, 100) if ins else F(d, 200); v = 1000 * j * z
    return an(R, f"A large flat insulating slab is {d} cm thick and has an even volume charge density of ${e85(j)}$ nC/m³. What is the electric field {x} cm from the middle plane of the slab?" + EPS, v, [1000 * j * (F(d, 200) if ins else F(x, 100)), 2 * v, v / 2, 1000 * j * F(d, 100)], f"By symmetry the field in the middle is zero. For a cylinder from $-z$ to $z$: $2EA = \\frac{{\\rho \\cdot 2zA}}{{\\varepsilon_0}}$, where $z$ is {'the distance from the middle' if ins else 'half of the thickness, because the point is outside'}. $E = \\frac{{\\rho z}}{{\\varepsilon_0}} = {1000 * j} \\cdot {n_(z)} = {n_(v)}$.", NUC)
@tpl("em_gtwo", 2)
def _(R):
    a, b = R.choice([F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4), F(1, 5)]), R.choice([2, 3, 4, 5, F(3, 2), F(5, 2)]); v = a * b * b
    return an(R, f"A charge is spread evenly through the volume of an insulating sphere of radius $R$. How many times is the electric field at $r = {fx(a, 'R')}$ greater than at $r = {fx(b, 'R')}$?", v, [b * b / a ** 2, a * b, b * b * a ** 3, b * b], f"Inside $E = \\frac{{kQr}}{{R^3}}$, outside $E = \\frac{{kQ}}{{r^2}}$. The ratio is ${fx(a)} \\cdot \\left({fx(b)}\\right)^2 = {fx(v)}$.", "") if ok(v) else None
@tpl("em_genc", 1)
def _(R):
    q, r, s = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), 1, 2, 3]), R.choice(["outward", "inward"]); e = 9 * q / r ** 2
    return mc(f"At every point of a sphere with a radius of {n_(r)} m the electric field has the magnitude ${n_(e)}$ N/C and points straight {s}. What is the net charge inside the sphere?" + K9, f"${'-' if s == 'inward' else ''}{q}$ nC", [f"${'' if s == 'inward' else '-'}{q}$ nC", f"${'-' if s == 'inward' else ''}{2 * q}$ nC", f"${'' if s == 'inward' else '-'}{2 * q}$ nC"], f"$|q| = \\frac{{Er^2}}{{k}} = \\frac{{{n_(e)} \\cdot {n_(r)}^2}}{{9 \\times 10^9}} = {q} \\times 10^{{-9}}$ C. The lines go {'into a negative' if s == 'inward' else 'out of a positive'} charge.") if ok(e) else None
deck("em_gdeck", 1, [
 ("For which charge can the field be found easily from Gauss's law alone?", "An evenly charged long cylinder", ["A short charged rod", "A charged ring", "An electric dipole"], "You need a surface on which the field is constant or parallel to the surface. Only high symmetry gives it."),
 ("What is the electric field inside a hollow sphere with an evenly charged surface?", "Zero", ["$\\frac{kQ}{R^2}$", "$\\frac{kQr}{R^3}$", "$\\frac{kQ}{r^2}$"], "A sphere drawn inside contains no charge."),
 ("How does the field of a large charged sheet depend on the distance, near the sheet?", "It does not depend on the distance", ["It falls as $\\frac{1}{r}$", "It falls as $\\frac{1}{r^2}$", "It grows in proportion to the distance"], "$E = \\frac{\\sigma}{2\\varepsilon_0}$."),
 ("How does the field inside an evenly charged insulating sphere depend on the distance $r$ from the center?", "It is proportional to $r$", ["It is proportional to $\\frac{1}{r^2}$", "It is constant", "It is proportional to $r^2$"], "The charge inside grows as $r^3$, and the area grows as $r^2$."),
 ("Which Gaussian surface is best for a long straight charged wire?", "A cylinder whose axis is the wire", ["A sphere with its center on the wire", "A cube with the wire along an edge", "A flat disk"], "On the side of the cylinder the field is constant and perpendicular to the surface. Through the ends there is no flux."),
 ("Does Gauss's law hold for a closed surface of any shape?", "Yes, but it helps to find the field only with enough symmetry", ["No, only for spheres", "No, only for spheres and cylinders", "Yes, but only if no charges are outside"], "The law about the flux is always true. The field comes out of the integral only if it is constant on the surface."),
 ("In $\\oint \\vec E \\cdot d\\vec A = \\frac{q_{in}}{\\varepsilon_0}$, which charges make the field $\\vec E$?", "All charges, inside and outside the surface", ["Only the charges inside", "Only the charges on the surface", "Only the charges outside"], "The outside charges change the field on the surface, but their net flux is zero."),
 ("Where is the field of an evenly charged insulating sphere greatest?", "At its surface", ["At its center", "Far away from it", "Halfway between the center and the surface"], "Inside it grows with $r$, outside it falls as $\\frac{1}{r^2}$."),
 ("The volume charge density of a sphere is $\\rho = \\frac{a}{r}$. How does the field inside depend on $r$?", "It does not depend on $r$", ["It is proportional to $r$", "It is proportional to $\\frac{1}{r}$", "It is proportional to $\\frac{1}{r^2}$"], "$q_{in} = \\int_0^r \\frac{a}{r} \\cdot 4\\pi r^2\\,dr = 2\\pi ar^2$, and the area is also proportional to $r^2$."),
 ("Two large parallel sheets have equal and opposite charge densities $\\pm\\sigma$. What is the field between them?", "$\\frac{\\sigma}{\\varepsilon_0}$", ["$\\frac{\\sigma}{2\\varepsilon_0}$", "$\\frac{2\\sigma}{\\varepsilon_0}$", "Zero"], "Each sheet gives $\\frac{\\sigma}{2\\varepsilon_0}$, and between them both fields point the same way."),
])

# ================= 2.1 potential energy =================
@tpl("em_upair", 1)
def _(R):
    a, b, r, w = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 8]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), F(3, 5), 1, 2]), R.randrange(2); v = 9 * a * b / r
    if not ok(v): return None
    if w: return an(R, f"Two charges of {a} μC and {b} μC have a potential energy of ${n_(v)}$ mJ. How far apart are they?" + K9, r * 100, [r * 50, r * 200, r * r * 100 if r != 1 else 300, 100 * r / 3], f"$r = \\frac{{kq_1q_2}}{{U}} = \\frac{{{9 * a * b} \\times 10^{{-3}}}}{{{n_(v)} \\times 10^{{-3}}}} = {n_(r)}$ m.", CM)
    return an(R, f"Charges of {a} μC and {b} μC are {n_(r * 100)} cm apart. What is their potential energy?" + K9, v, [v / r if r != 1 else 2 * v, v / 2, 9 * (a + b) / r, 2 * v], f"$U = \\frac{{kq_1q_2}}{{r}} = \\frac{{{9 * a * b} \\times 10^{{-3}}}}{{{n_(r)}}}$ J $= {n_(v)}$ mJ.", PJ)
@tpl("em_usys", 2)
def _(R):
    a, b, c = (R.choice([-4, -3, -2, -1, 1, 2, 3, 4, 5]) for _ in range(3)); r = R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), 1]); s = a * b + b * c + a * c; v = 9 * s / r; g = lambda x: f"${'+' if x > 0 else '-'}{abs(x)}$"
    if s == 0 or not ok(v): return None
    p = lambda x: f"({x})" if x < 0 else str(x)
    return an(R, f"Charges of {g(a)} μC, {g(b)} μC and {g(c)} μC are at the corners of an equilateral triangle with sides of {n_(r * 100)} cm. What is the potential energy of this system?" + K9, v, [9 * (abs(a * b) + abs(b * c) + abs(a * c)) / r, 2 * v, 9 * (a + b + c) / r, v / r if r != 1 else -v, -v, v / 2], f"Add up all three pairs: $q_1q_2 + q_2q_3 + q_1q_3 = {p(a * b)} + {p(b * c)} + {p(a * c)} = {s}$ μC². $U = \\frac{{9 \\cdot {p(s)}}}{{{n_(r)}}} = {n_(v)}$ mJ.", PJ)
@tpl("em_usq", 3)
def _(R):
    n, w = R.choice([1, 2, 3, 4, 5, 6]), R.randrange(4); c = lambda s: f"${n * n if n > 1 else ''}\\frac{{kq^2}}{{a}}{s}$"; q = f"{n if n > 1 else ''}q"; z = lambda s: f"\\left({s}\\right)"
    if w == 0: return mc(f"Four charges $+{q}$ are at the corners of a square with side $a$. What is the potential energy of the system?", c(z("4 + \\sqrt{2}")), [c(z("4 + 2\\sqrt{2}")), c(z("2 + \\sqrt{2}")), c(z("4 + \\frac{\\sqrt{2}}{2}"))], "There are 6 pairs: 4 along the sides and 2 along the diagonals, $\\frac{2}{\\sqrt{2}} = \\sqrt{2}$.")
    if w == 1: return mc(f"Charges $+{q}$ and $-{q}$ are at the corners of a square with side $a$ so that neighbors have opposite signs. What is the potential energy of the system?", c(z("\\sqrt{2} - 4")), [c(z("4 - \\sqrt{2}")), c(z("2\\sqrt{2} - 4")), "$0$"], "The 4 pairs along the sides attract, the 2 pairs along the diagonals repel: $-4 + \\frac{2}{\\sqrt{2}}$.")
    if w == 2: return mc(f"Three charges $+{q}$ are on one line, and the distance between neighbors is $a$. What is the potential energy of the system?", f"${fx(F(5 * n * n, 2), 'kq^2', 'a')}$", [f"${fx(F(x) * n * n, 'kq^2', 'a')}$" for x in (3, 2, F(3, 2))], "Two pairs are at the distance $a$, one pair is at $2a$: $1 + 1 + \\frac{1}{2}$.")
    return mc(f"Three charges $+{q}$ are at the corners of an equilateral triangle with side $a$. How much work is needed to bring the third one from far away when the first two are already in place?", f"${fx(2 * n * n, 'kq^2', 'a')}$", [f"${fx(F(x) * n * n, 'kq^2', 'a')}$" for x in (3, 1, F(3, 2))], "The third charge makes a pair with each of the other two. The pair that is already there does not count.")
@tpl("em_uclose", 2)
def _(R):
    q, Q_, r = R.choice([1, 2, 3, 4, 5]), R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(9, 10)]); k = 9 * q * Q_ / r
    return an(R, f"A small ball with a charge of {q} μC flies straight toward a fixed charge of {Q_} μC. Far away its kinetic energy is ${n_(k)}$ mJ. How close does it come? Ignore gravity." + K9, r * 100, [r * 200, r * 50, r * 400, math.sqrt(r) * 100 if F(math.isqrt(int(r * 100)) ** 2) == r * 100 else None], f"At the nearest point all the kinetic energy has become potential energy: $r = \\frac{{kqQ}}{{K}} = \\frac{{{9 * q * Q_}}}{{{n_(k)}}} = {n_(r)}$ m.", CM) if ok(k) else None
@tpl("em_ufly", 3)
def _(R):
    m, r, c = R.choice([(10, 10, 3), (10, 40, F(3, 2)), (10, 90, 1), (40, 10, F(3, 2)), (40, 40, F(3, 4)), (90, 10, 1), (5, 20, 3), (20, 20, F(3, 2)), (4, 25, 3), (25, 4, 3), (20, 5, 3), (50, 2, 3), (2, 50, 3), (5, 5, 6), (1, 25, 6)]); j, w = R.choice([1, 2, 3, 4, 5]), R.randrange(2)
    if w == 0: v = c * j; return an(R, f"Two small balls, each with a mass of {m} g and a charge of {j} μC, are held {r} cm apart on a smooth table and released at the same time. What is the speed of each ball when they are very far apart?" + K9, v, [v * 2, v * F(141, 100), v / 2, v * v if v != 1 else 3], f"$\\frac{{kq^2}}{{r}} = 2 \\cdot \\frac{{mv^2}}{{2}}$, so $v = \\sqrt{{\\frac{{kq^2}}{{mr}}}} = {n_(v)}$.", MS)
    if m % 2: return None
    v = c * j; Q2 = j * 2; return an(R, f"A small ball with a mass of {m * 4} g and a charge of {j} μC is released {r} cm from a fixed charge of {Q2} μC. What is its speed very far away? Ignore gravity." + K9, v, [v * 2, v * F(141, 100), v / 2, v * F(71, 100)], f"$\\frac{{kqQ}}{{r}} = \\frac{{mv^2}}{{2}}$, so $v = \\sqrt{{\\frac{{2kqQ}}{{mr}}}} = {n_(v)}$.", MS)
@tpl("em_ushare", 2)
def _(R):
    a, b, u = R.choice([1, 2, 3, 4, 5]), R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9]), R.choice([10, 20, 30, 40, 60, 80, 90, 100, 120, 240])
    if a >= b: return None
    w = R.randrange(2); v = F(u * (a if w else b), a + b)
    return an(R, f"Two charged balls with masses of {a} g and {b} g are held at rest on a smooth table. Their potential energy is {u} mJ. They are released and fly apart. What is the kinetic energy of the {'heavier' if w else 'lighter'} ball when they are very far apart?", v, [F(u * (b if w else a), a + b), F(u, 2), u, F(u * b, 2 * a + b)], f"The momenta are equal, and $K = \\frac{{p^2}}{{2m}}$, so the energies are inversely proportional to the masses, {b} : {a}. The {'heavier' if w else 'lighter'} ball gets $\\frac{{{a if w else b}}}{{{a + b}}}$ of {u} mJ.", PJ) if ok(v) else None
@tpl("em_uwork", 2)
def _(R):
    q, Q_, r1, r2 = R.choice([1, 2, 3, 4, 5]), R.choice([2, 3, 4, 5, 6, 10]), *R.choice([(60, 30), (30, 10), (60, 20), (90, 30), (40, 20), (20, 10), (50, 25), (90, 45), (100, 50), (60, 15), (45, 15)]); v = 9 * q * Q_ * (F(100, r2) - F(100, r1))
    return an(R, f"A charge of {q} μC is {r1} cm from a fixed charge of {Q_} μC. How much work must an external force do to move it slowly to a distance of {r2} cm?" + K9, v, [9 * q * Q_ * F(100, r2), 9 * q * Q_ * F(100, r1 - r2), 9 * q * Q_ * F(100, r1), 2 * v], f"The work is the change of the potential energy: $kqQ\\left(\\frac{{1}}{{r_2}} - \\frac{{1}}{{r_1}}\\right) = {9 * q * Q_}\\left(\\frac{{1}}{{{n_(F(r2, 100))}}} - \\frac{{1}}{{{n_(F(r1, 100))}}}\\right) = {n_(v)}$ mJ.", PJ) if ok(v) else None
@tpl("em_uforce", 2)
def _(R):
    c, n, r = R.choice([1, 2, 3, 4, 5, 6, 8, 12, 20]), R.choice([1, 2, 3]), R.choice([1, 2, F(1, 2)]); v = F(n * c) / F(r) ** (n + 1)
    return an(R, f"The potential energy of a particle in an electric field is $U = \\frac{{{c}}}{{r{f'^{n}' if n > 1 else ''}}}$, in joules with $r$ in meters. What force acts on it at $r = {n_(r)}$ m?", v, [F(c) / F(r) ** n, F(c) / F(r) ** (n + 1) if n > 1 else 2 * v, F(n * c) / F(r) ** n, F((n + 1) * c) / F(r) ** (n + 1)], f"$F = -\\frac{{dU}}{{dr}} = \\frac{{{n * c}}}{{r^{n + 1}}} = {n_(v)}$, away from the center.", N) if ok(v) else None
deck("em_udeck", 1, [
 ("The potential energy of two charges is negative. What does this mean?", "They attract each other, and work is needed to separate them", ["They repel each other", "They have no kinetic energy", "Both charges are negative"], "For unlike charges $U = \\frac{kq_1q_2}{r} < 0$."),
 ("Two electrons are brought closer together. How does their potential energy change?", "It increases", ["It decreases", "It does not change", "It becomes negative"], "An external force must push against the repulsion."),
 ("How many pairs must be counted in the potential energy of five point charges?", "10", ["5", "20", "25"], "$\\frac{5 \\cdot 4}{2} = 10$."),
 ("The work of the electric force on a charge along a closed path is always", "zero", ["positive", "negative", "equal to $qV$"], "The electrostatic force is conservative."),
 ("A positive charge moves in the direction of the electric field. What happens to its potential energy?", "It decreases", ["It increases", "It does not change", "It is always zero"], "The field does positive work."),
 ("An electron is released from rest in an electric field. In which direction does it move?", "Toward a higher potential", ["Toward a lower potential", "Along a line of equal potential", "It does not move"], "The potential energy of a negative charge $U = qV$ falls when $V$ grows."),
 ("The distance between two charges becomes 3 times greater. What happens to their potential energy?", "It becomes 3 times smaller", ["It becomes 9 times smaller", "It becomes 3 times greater", "It does not change"], "$U = \\frac{kq_1q_2}{r}$: the distance is not squared."),
 ("Which statement about a charge that is released from rest and moves only under an electric force is true?", "Its potential energy always decreases at first", ["Its potential always decreases at first", "Its potential energy always increases at first", "Its total energy increases"], "It gains kinetic energy, so the potential energy must fall. The potential falls only for a positive charge."),
 ("What is usually taken as zero for the potential energy of point charges?", "The state when they are infinitely far apart", ["The state when they touch", "The state at a distance of 1 m", "The state when they are at rest"], "$U = \\frac{kq_1q_2}{r} \\to 0$ for $r \\to \\infty$."),
])

# ================= 2.2 potential from fields =================
pol = lambda *c: poly(list(c), "x")
@tpl("em_vder", 1)
def _(R):
    a, b, c, x = R.choice([0, 0, 1, 2, -1]), R.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6]), R.choice([-20, -12, -8, -5, 0, 4, 6, 10]), R.choice([1, 2, 3, 4]); d0 = R.choice([0, 10, 50, 100]); V = a * x ** 3 + b * x * x + c * x + d0; d = 3 * a * x * x + 2 * b * x + c
    if d == 0: return None
    p = pol(a, b, c, d0) if a else pol(b, c, d0); dp = pol(3 * a, 2 * b, c) if a else pol(2 * b, c)
    return an(R, f"The electric potential on the $x$-axis is $V = {p}$, in volts with $x$ in meters. What is the component $E_x$ of the electric field at $x = {x}$ m?", -d, [d, V, -V, F(-V, x), -2 * d, 2 * d, F(-d, 2)], f"$E_x = -\\frac{{dV}}{{dx}} = -({dp})$. At $x = {x}$ m: ${-d}$.", VM)
@tpl("em_vpart", 2)
def _(R):
    a, b, x, y, w = R.choice([1, 2, 3, 4, 5]), R.choice([-6, -4, -3, 2, 3, 5, 8]), R.choice([1, 2, 3]), R.choice([1, 2, 3, 4]), R.randrange(2); ex, ey = -2 * a * x * y, -(a * x * x + b); v = ey if w else ex; V = a * x * x * y + b * y
    if v == 0 or ex == ey: return None
    return an(R, f"The electric potential is $V = {a if a > 1 else ''}x^2y {'+' if b > 0 else '-'} {abs(b)}y$, in volts with the coordinates in meters. What is the component $E_{'y' if w else 'x'}$ of the electric field at the point $({x}, {y})$?", v, [-v, ex if w else ey, V, 2 * v], f"$E_{'y' if w else 'x'} = -\\frac{{\\partial V}}{{\\partial {'y' if w else 'x'}}} = {'-(' + (str(a) if a > 1 else '') + 'x^2' + (' + ' if b > 0 else ' - ') + str(abs(b)) + ')' if w else f'-{2 * a}xy'} = {v}$.", VM)
@tpl("em_vint", 2)
def _(R):
    a, b, n, x1, x2 = R.choice([2, 4, 6, 10, 12, 20, 30]), R.choice([0, 0, 5, 10, 20]), R.choice([1, 2]), R.choice([0, 0, 1]), R.choice([2, 3, 4, 5]); v = F(a * (x2 ** (n + 1) - x1 ** (n + 1)), n + 1) + b * (x2 - x1)
    return an(R, f"The electric field points along the $x$-axis and depends on the position: $E_x = {a}x{'^2' if n == 2 else ''}{f' + {b}' if b else ''}$, in V/m with $x$ in meters. By how much is the potential at $x = {x1}$ higher than at $x = {x2}$ m?", v, [(a * x2 ** n + b) * (x2 - x1), a * x2 ** n + b, F(a * n * x2 ** (n - 1)) * (x2 - x1), 2 * v], f"$V({x1}) - V({x2}) = \\int_{x1}^{x2} E_x\\,dx = {n_(v)}$ V.", V_) if ok(v) else None
@tpl("em_vring", 1)
def _(R):
    r, x, s = R.choice(TRI[:4] + TRI[6:8]); j, q, w = R.choice([1, 2, 3]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.randrange(2); S_ = F(s * j, 100); v = 9 * q / S_
    return an(R, f"A ring with a radius of {r * j} cm has a charge of {q} nC. What is the electric potential on its axis, {x * j} cm from its center? Take $V = 0$ far away." + K9, v, [F(900 * q, x * j), F(900 * q, r * j), v * F(x, s), F(900 * q, (r + x) * j)], f"Every element is at the same distance $\\sqrt{{R^2 + x^2}} = {n_(S_)}$ m, and potentials are numbers, not vectors: $V = \\frac{{kQ}}{{\\sqrt{{R^2 + x^2}}}} = \\frac{{{9 * q}}}{{{n_(S_)}}} = {n_(v)}$.", V_) if ok(v) else None
@tpl("em_varc", 1)
def _(R):
    q, r, t = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([10, 15, 20, 30, 45, 50, 60, 90]), R.choice(["a quarter of a circle", "a semicircle", "a full circle", "an arc of 120°"]); v = F(900 * q, r)
    return an(R, f"A charge of {q} nC is spread along a thin rod that is bent into {t} with a radius of {r} cm. What is the electric potential at the center of the circle? Take $V = 0$ far away." + K9, v, [v / 2, 2 * v, v / 4, v * F(100, r) if r != 50 else 4 * v], f"All the charge is at the same distance $R$: $V = \\frac{{kQ}}{{R}} = \\frac{{{9 * q}}}{{{n_(F(r, 100))}}} = {n_(v)}$. The angle of the arc does not matter.", V_) if ok(v) else None
@tpl("em_vln", 3)
def _(R):
    l, k, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([2, 3, 4, 5, 6, 7]), R.randrange(2); s = lambda c, z: f"${c}\\ln {z}$ V"
    if w: d = R.choice([10, 20, 30, 40, 50]); return mc(f"A thin rod {d * (k - 1)} cm long has a linear charge density of {l} nC/m. What is the electric potential on its axis, {d} cm from the nearer end? Take $V = 0$ far away." + K9, s(9 * l, k), [s(18 * l, k), s(9 * l, k - 1) if k > 2 else s(9 * l, 3), s(9 * l, k + 1) if k > 2 else s(9 * l, 4)], f"$V = \\int_d^{{d + L}} \\frac{{k\\lambda\\,dx}}{{x}} = k\\lambda\\ln\\frac{{d + L}}{{d}} = {9 * l}\\ln\\frac{{{d * k}}}{{{d}}}$.")
    d = R.choice([1, 2, 3, 5, 10]); return mc(f"A long straight wire has a linear charge density of {l} nC/m. What is the potential difference between points {d} cm and {d * k} cm from the wire?" + K9, s(18 * l, k), [s(9 * l, k), s(36 * l, k), s(18 * l, k - 1) if k > 2 else s(18 * l, 3)], f"$E = \\frac{{2k\\lambda}}{{r}}$, so $\\Delta V = \\int \\frac{{2k\\lambda\\,dr}}{{r}} = 2k\\lambda\\ln\\frac{{r_2}}{{r_1}} = {18 * l}\\ln {k}$.")
@tpl("em_vball", 3)
def _(R):
    q, a, f, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([F(1, 10), F(3, 10), F(1, 5), F(9, 10), F(3, 5), 1]), R.choice([0, 0, F(1, 2), F(1, 3)]), R.randrange(2); s = 9 * q / a
    if w: f = R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 5)]); return an(R, f"A conducting sphere with a radius of {n_(a * 100)} cm has a charge of {q} nC. What is the potential at a point {n_(a * f * 100)} cm from its center? Take $V = 0$ far away." + K9, s, [s / f, s * f, s * F(3, 2), 2 * s], f"There is no field inside the conductor, so the potential is the same everywhere in it: $V = \\frac{{kQ}}{{R}} = {n_(s)}$.", V_) if ok(s) and ok(a * f * 100) else None
    v = s * (3 - f * f) / 2; return an(R, f"An insulating sphere with a radius of {n_(a * 100)} cm has a charge of {q} nC spread evenly through its volume. What is the potential {'at its center' if f == 0 else f'{n_(a * f * 100)} cm from its center'}? Take $V = 0$ far away." + K9, v, [s, 2 * s, s / 2, s * F(5, 4)], f"$V(r) = \\frac{{kQ}}{{R}} + \\int_r^R \\frac{{kQr}}{{R^3}}\\,dr = \\frac{{kQ(3R^2 - r^2)}}{{2R^3}} = {n_(v)}$.", V_) if ok(v) and ok(a * f * 100) else None
@tpl("em_vzero", 2)
def _(R):
    n, q, d, w = R.choice([2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4]), R.choice([10, 12, 20, 24, 30, 36, 40, 60, 84]), R.randrange(2); v = F(d, n - 1) if w else F(d, n + 1)
    return an(R, f"Charges of $+{n * q}$ nC and $-{q}$ nC are {d} cm apart. At one point {'on the line through them, beyond the negative charge,' if w else 'between them'} the electric potential is zero. How far is this point from the negative charge?", v, [F(d, n + 1) if w else F(d, n - 1), F(d, 2), F(d * n, n + 1), F(d, n)], f"$\\frac{{{n}}}{{r_1}} = \\frac{{1}}{{r_2}}$, so the positive charge is {n} times farther away: ${'d + x' if w else 'd - x'} = {n}x$, $x = {n_(v)}$ cm.", CM) if ok(v) else None
@tpl("em_vgraph", 2)
def _(R):
    a, b, c, h1, h2 = R.choice([1, 2]), R.choice([1, 2, 3]), R.choice([1, 2]), R.choice([2, 4, 6, 8, 10]), R.choice([0, 2, 4, 6, 12]); x = [0, a, a + b, a + b + c]; y = [h1, h1, h2, h2]; w = R.randrange(2)
    if h1 == h2: return None
    if w == 0:
        v = F(abs(h1 - h2), b); return an(R, "The graph shows how the electric potential depends on the position along the $x$-axis. What is the greatest magnitude of $E_x$?", v, [max(h1, h2), abs(h1 - h2) if b > 1 else 2 * v, F(max(h1, h2), a + b), v * 3], f"$E_x = -\\frac{{dV}}{{dx}}$. The slope is not zero only from $x = {a}$ m to $x = {a + b}$ m: $\\frac{{{abs(h1 - h2)}}}{{{b}}} = {n_(v)}$.", VM, g=dict(x=[0, x[-1]], y=[0, 12], l=[[[p, q] for p, q in zip(x, y)]], xl="x, m", yl="V, V")) if ok(v) else None
    s = F(h1 * a) + F((h1 + h2) * b, 2) + h2 * c; return an(R, f"The graph shows how the electric field $E_x$ depends on the position. What is the potential difference between $x = 0$ and $x = {x[-1]}$ m?", s, [h1 * x[-1], h2 * x[-1] if h2 else 2 * s, F((h1 + h2) * x[-1], 2), s / 2], f"The potential difference is the area under the graph: {n_(s)} V.", V_, g=dict(x=[0, x[-1]], y=[0, 12], l=[[[p, q] for p, q in zip(x, y)]], xl="x, m", yl="E, V/m")) if ok(s) else None
deck("em_vdeck", 1, [
 ("The electric field at a point is zero. What can be said about the potential there?", "It can have any value", ["It must be zero", "It must be positive", "It must be the lowest in the region"], "The field is the slope of the potential, not its value."),
 ("The electric potential at a point is zero. What can be said about the field there?", "It can have any value", ["It must be zero", "It must be negative", "It must be uniform"], "In the middle between $+q$ and $-q$ the potential is zero, but the field is not."),
 ("The potential in a region is the same everywhere. What is the electric field there?", "Zero", ["Uniform, but not zero", "It grows with the distance", "It cannot be found"], "$E = -\\frac{dV}{dx} = 0$."),
 ("The potential grows in proportion to $x$. What is the electric field like?", "Uniform, in the negative $x$-direction", ["Uniform, in the positive $x$-direction", "Proportional to $x$", "Zero"], "The field points toward a lower potential, and a constant slope gives a constant field."),
 ("Why is it often easier to find the potential of a charged ring than its field?", "The potential is a scalar, so there are no components to add", ["The potential does not depend on the distance", "The potential is always zero", "The ring has no field"], "Every element gives $\\frac{k\\,dq}{r}$, and these are just numbers."),
 ("Which relation between the field and the potential is right?", "$V_B - V_A = -\\int_A^B \\vec E \\cdot d\\vec r$", ["$V_B - V_A = \\int_A^B \\vec E \\cdot d\\vec r$", "$V_B - V_A = -\\frac{dE}{dx}$", "$V_B - V_A = E_B - E_A$"], "The potential falls in the direction of the field."),
 ("The potential of a point charge is $V$ at a distance $r$. What is the field there?", "$\\frac{V}{r}$", ["$Vr$", "$\\frac{V}{r^2}$", "$\\frac{V^2}{r}$"], "$V = \\frac{kq}{r}$ and $E = \\frac{kq}{r^2}$."),
 ("How does the potential inside a hollow conducting sphere with a charge compare with that of its surface?", "It is the same", ["It is zero", "It is higher", "It falls to zero at the center"], "There is no field inside, so no work is needed to move a charge there."),
 ("The potential has a maximum at some point of the $x$-axis. What is $E_x$ there?", "Zero", ["Greatest", "Positive", "Negative"], "The slope is zero at a maximum."),
])

# ================= 2.3 equipotentials =================
@tpl("em_qgap", 1)
def _(R):
    e, d, w = R.choice([100, 200, 250, 400, 500, 800, 1000, 2000, 5000]), R.choice([1, 2, 4, 5, 8, 10, 20]), R.randrange(2); v = F(e * d, 100)
    if w: return an(R, f"In a uniform electric field two equipotential surfaces with a potential difference of {n_(v)} V are {d} cm apart. What is the field strength?", e, [v * d, F(v, d), e * 2, F(e, 10)], f"$E = \\frac{{\\Delta V}}{{d}} = \\frac{{{n_(v)}}}{{{n_(F(d, 100))}}} = {e}$.", VM)
    return an(R, f"The strength of a uniform electric field is {e} V/m. What is the distance between equipotential surfaces that differ by {n_(v)} V?", d, [F(d, 10), 10 * d, 2 * d, F(d, 2)], f"$d = \\frac{{\\Delta V}}{{E}} = \\frac{{{n_(v)}}}{{{e}}} = {n_(F(d, 100))}$ m.", CM)
@tpl("em_qwork", 1)
def _(R):
    a, b, q, w = R.choice([-50, -20, 0, 10, 20, 30, 40, 50, 80]), R.choice([-60, -30, -10, 0, 10, 25, 60, 90, 100]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([1, -1]); v = w * q * (a - b)
    if a == b: return None
    return an(R, f"A charge of ${'-' if w < 0 else '+'}{q}$ μC moves along a curved path from an equipotential surface of ${a}$ V to one of ${b}$ V. What work does the electric field do?", v, [-v, w * q * (a + b) if a + b else 2 * v, -2 * v, 2 * v], f"$W = q(V_1 - V_2) = {'-' if w < 0 else ''}{q} \\cdot ({a} - {f'({b})' if b < 0 else b}) = {v}$ μJ. The shape of the path does not matter.", U("μJ"))
@tpl("em_qmap", 2)
def _(R):
    x0, dx, s, V0 = R.choice([0, 2, 4, 5]), R.choice([1, 2, 4, 5]), R.choice([2, 3, 5, 6, 8, 10, 12, 15, 20]), R.choice([0, 10, 20, 50, 100]); k = [R.choice([1, 2, 3, 4]) for _ in range(3)]; i = R.randrange(3)
    if len(set(k)) < 3 : return None
    V = [V0]; [V.append(V[-1] + s * z) for z in k]; xs = [x0 + dx * z for z in range(4)]; v = F(100 * s * k[i], dx); wr = [F(100 * s * z, dx) for z in k if z != k[i]]
    return an(R, "The table shows the potential at points of the $x$-axis.\n\n| $x$, cm | " + " | ".join(map(str, xs)) + " |\n|---|---|---|---|---|\n| $V$, V | " + " | ".join(map(str, V)) + f" |\n\nWhat is the best estimate of the magnitude of $E_x$ at $x = {n_(xs[i] + F(dx, 2))}$ cm?", v, wr + [F(100 * (V[3] - V[0]), 3 * dx)], f"Take the two nearest points: $\\frac{{\\Delta V}}{{\\Delta x}} = \\frac{{{V[i + 1]} - {V[i]}}}{{{n_(F(dx, 100))}}} = {n_(v)}$.", VM) if ok(v) else None
@tpl("em_qlin", 2)
def _(R):
    a, b, c = R.choice(TRI[:8]); k, s, t = R.choice([1, 2, 5, 10, 20]), R.choice([1, -1]), R.choice([1, -1]); w = R.randrange(2); p = f"{'' if s > 0 else '-'}{a * k}x {'+' if t > 0 else '-'} {b * k}y"
    if w: f = lambda x, y: f"$({x * k}, {y * k})$"; return mc(f"The electric potential in a region is $V = {p}$, in volts with the coordinates in meters. What are the components of the electric field in V/m?", f(-s * a, -t * b), [f(s * a, t * b), f(-t * b, -s * a), f(s * a, -t * b)], "$E_x = -\\frac{\\partial V}{\\partial x}$, $E_y = -\\frac{\\partial V}{\\partial y}$.")
    return an(R, f"The electric potential in a region is $V = {p}$, in volts with the coordinates in meters. What is the magnitude of the electric field?", c * k, [(a + b) * k, abs(a - b) * k, a * k, b * k], f"$|E_x| = {a * k}$, $|E_y| = {b * k}$, $E = \\sqrt{{{a * k}^2 + {b * k}^2}} = {c * k}$.", VM)
@tpl("em_qcirc", 2)
def _(R):
    q, v1, v2 = R.choice([1, 2, 3, 4, 5, 10]), *R.choice([(90, 45), (90, 30), (180, 90), (100, 50), (60, 30), (60, 20), (45, 15), (300, 100), (300, 150), (900, 450), (900, 300), (180, 60)]); r1, r2 = F(900 * q, v1), F(900 * q, v2); w = R.randrange(2)
    if w: return an(R, f"How far apart are the equipotential surfaces of {v1} V and {v2} V around a point charge of {q} nC?" + K9, r2 - r1, [r1, r2, r1 + r2, F(900 * q, v1 - v2)], f"$r = \\frac{{kq}}{{V}}$: $r_1 = {n_(r1)}$ cm, $r_2 = {n_(r2)}$ cm.", CM) if ok(r2 - r1) and ok(r1) and ok(r2) else None
    return an(R, f"What is the radius of the equipotential surface of {v1} V around a point charge of {q} nC?" + K9, r1, [r1 / 2, 2 * r1, r1 * 3, r1 * F(3, 2)], f"$r = \\frac{{kq}}{{V}} = \\frac{{{9 * q}}}{{{v1}}} = {n_(r1 / 100)}$ m.", CM) if ok(r1) else None
@tpl("em_qaxis", 3)
def _(R):
    x, y, r = R.choice(TRI); c, w = R.choice([1, 2, 3, 4, 5, 10]), R.randrange(2)
    if w: v = 2 * c * r; return an(R, f"The electric potential in a plane is $V = {c if c > 1 else ''}(x^2 + y^2)$, in volts with the coordinates in meters. What is the magnitude of the electric field at the point $({x}, {y})$?", v, [c * r, 2 * c * (x + y), c * r * r, 2 * c * x], f"$E_x = -{2 * c}x$, $E_y = -{2 * c}y$, so $E = {2 * c}\\sqrt{{x^2 + y^2}} = {2 * c} \\cdot {r} = {v}$.", VM)
    return an(R, f"The electric potential in a plane is $V = {c if c > 1 else ''}(x^2 + y^2)$. Where does the equipotential line through the point $({x}, {y})$ cross the positive $x$-axis? The coordinates are in meters.", r, [x, x + y, y, r * r], f"On this line $x^2 + y^2$ is constant: $x = \\sqrt{{{x}^2 + {y}^2}} = {r}$.", M)
@tpl("em_qaccel", 2)
def _(R):
    p = R.choice([("A proton", 1), ("An alpha particle", 2), ("An electron", -1), ("An ion with the charge $+3e$", 3)]); a, b, k = R.choice([0, 50, 100, 200, 500, 800, -100]), R.choice([0, 50, 150, 300, 400, 600, 1000]), R.choice([0, 100, 200, 500, 1000]); v = k + p[1] * (a - b)
    if v <= 0 or a == b: return None
    return an(R, f"{p[0]} has a kinetic energy of {k} eV on an equipotential surface of ${a}$ V. What is its kinetic energy when it reaches a surface of ${b}$ V?" if k else f"{p[0]} is released from rest on an equipotential surface of ${a}$ V. What is its kinetic energy when it reaches a surface of ${b}$ V?", v, [abs(k - p[1] * (a - b)), abs(a - b), k + abs(a - b), 2 * v], f"$K_2 = K_1 + q(V_1 - V_2) = {k} {'+' if p[1] * (a - b) > 0 else '-'} {abs(p[1] * (a - b))} = {v}$ eV.", EV)
deck("em_qdeck", 1, [
 ("What is the angle between an electric field line and an equipotential surface where they cross?", "90°", ["0°", "45°", "It can be any angle"], "If the field had a part along the surface, it would do work there."),
 ("How much work is needed to move a charge slowly along an equipotential surface?", "None", ["$qV$", "$\\frac{qV}{2}$", "It depends on the length of the path"], "$W = q\\Delta V = 0$."),
 ("Equipotential lines are drawn for every 10 V. Where is the field strongest?", "Where the lines are closest together", ["Where the lines are farthest apart", "Where the potential is highest", "Where the lines are straight"], "$E = \\frac{\\Delta V}{\\Delta x}$."),
 ("What shape do the equipotential surfaces of a single point charge have?", "Spheres with their center at the charge", ["Planes", "Cylinders", "Cubes"], "The potential depends only on the distance."),
 ("What shape do the equipotential surfaces of a long straight charged wire have?", "Cylinders around the wire", ["Spheres", "Planes through the wire", "Cones"], "The potential depends only on the distance from the wire."),
 ("Can two equipotential surfaces with different potentials cross?", "No, because a point has only one potential", ["Yes, at a point where the field is zero", "Yes, near a negative charge", "Yes, inside a conductor"], "At a crossing one point would have two values of the potential."),
 ("The equipotential surfaces of a uniform field are", "parallel planes at equal distances for equal steps of the potential", ["concentric spheres", "parallel planes that come closer together", "parallel to the field lines"], "The field is constant, so equal steps of the potential take equal distances."),
 ("Equipotential surfaces of a point charge are drawn for every 10 V. How do their distances change away from the charge?", "They grow", ["They become smaller", "They stay the same", "They first grow and then become smaller"], "The field gets weaker, so the same step takes a longer distance."),
 ("What is the surface of a conductor in electrostatic equilibrium?", "An equipotential surface", ["A surface of zero potential", "A surface along which the field lines run", "A surface with the same charge density everywhere"], "Any difference of the potential would move the charges."),
 ("In which direction does the electric field point relative to equipotential surfaces?", "From higher to lower potential, perpendicular to them", ["From lower to higher potential, perpendicular to them", "Along them", "From higher to lower potential at 45°"], "$\\vec E$ is minus the gradient of $V$."),
 ("A proton and an electron move from rest through the same potential difference. What is equal for them?", "The magnitude of the work of the field", ["The final speed", "The final momentum", "The time of the motion"], "The charges have the same magnitude, so $|q\\Delta V|$ is the same."),
])

# ================= 3.1 conductors =================
@tpl("em_kcav", 1)
def _(R):
    Q_, q, w = R.choice([-9, -7, -5, -4, -2, 0, 2, 3, 5, 6, 8, 10]), R.choice([-6, -4, -3, -1, 1, 2, 3, 4, 6, 7]), R.randrange(2); g = lambda x: f"${'+' if x > 0 else '-' if x < 0 else ''}{abs(x)}$ nC"; v = Q_ + q if w else -q; out = []
    for x in (Q_ + q if not w else -q, Q_, q, Q_ - q, -Q_, 2 * v, 0, v + 1):
        if x != v and x not in out: out.append(x)
    return mc(f"A conductor {'without a net charge' if Q_ == 0 else f'with a net charge of {g(Q_)}'} has an empty space inside. A point charge of {g(q)} is placed in this space and does not touch the walls. What is the charge on the {'outer' if w else 'inner'} surface of the conductor?", g(v), [g(x) for x in out[:3]], "The field in the metal is zero, so a closed surface inside the metal contains no net charge: the inner surface has $-q$. " + (f"The rest is on the outer surface: $Q + q$." if w else ""))
@tpl("em_kshare", 2)
def _(R):
    a, b, q, w = R.choice([1, 2, 3, 4, 5, 6]), R.choice([2, 3, 4, 5, 6, 8, 9, 10]), R.choice([6, 10, 12, 15, 18, 20, 24, 30, 36, 40, 60]), R.randrange(3)
    if a >= b: return None
    st = f"Two conducting spheres with radii of {a} cm and {b} cm are far apart and connected by a long thin wire. "
    if w == 0: v = F(q * a, a + b); return an(R, st + f"Together they have a charge of {q} nC. What is the charge of the smaller sphere?", v, [F(q * b, a + b), F(q, 2), F(q * a * a, a * a + b * b), F(q * a, b)], f"The potentials are equal: $\\frac{{q_1}}{{R_1}} = \\frac{{q_2}}{{R_2}}$, so the charges are in the ratio {a} : {b}. $q_1 = {q} \\cdot \\frac{{{a}}}{{{a + b}}} = {n_(v)}$.", NFC) if ok(v) else None
    v = F(b, a); return an(R, st + f"They are charged. How many times is the {'surface charge density of' if w == 1 else 'electric field at the surface of'} the smaller sphere greater than that of the larger one?", v, [v * v, 1 / v, 1, v ** 3], f"Equal potentials give $q \\propto R$. {'The density is $\\frac{q}{4\\pi R^2} \\propto \\frac{1}{R}$.' if w == 1 else 'The field is $\\frac{kq}{R^2} \\propto \\frac{1}{R}$.'} The ratio is $\\frac{{{b}}}{{{a}}}$.", "") if ok(v) else None
@tpl("em_kregion", 2)
def _(R):
    a, b, c, q, Q_ = *R.choice([(10, 20, 25), (5, 15, 20), (10, 30, 40), (4, 12, 15)]), R.choice([2, 3, 4, 5, 6]), R.choice([-9, -4, -3, 3, 4, 6, 9]); w = R.randrange(4); r = [a // 2, {10: {20: 15, 30: 20}.get(b, 15), 5: 10, 4: 10}[a], F(b + c, 2), {25: 30, 20: 30, 40: 50, 15: 20}[c]][w]; t = [0, q, 0, q + Q_][w]
    f = lambda z: f"{n_(abs(z) * 9 / F(r, 100) ** 2)}"; v = 9 * abs(t) / F(r, 100) ** 2
    if (w == 3 and t == 0) or not all(ok(9 * F(x) / F(r, 100) ** 2) for x in (q, abs(Q_), abs(q + Q_))): return None
    out = []
    for z in ([q, q + Q_, Q_, q + abs(Q_) + 1, 0] if w != 1 and w != 3 else [0] + [q + Q_, Q_, q, q + abs(Q_), 2 * t]):
        s = f(z)
        if s != n_(v) and s not in out: out.append(s)
    return mc(f"A metal sphere with a radius of {a} cm has a charge of $+{q}$ nC. Around it there is a metal shell with the inner radius {b} cm, the outer radius {c} cm and a net charge of ${'+' if Q_ > 0 else '-'}{abs(Q_)}$ nC. What is the magnitude of the electric field {n_(r)} cm from the center?" + K9, f"${n_(v)}$ N/C", [f"${x}$ N/C" for x in out[:3]], ["This point is inside the metal of the sphere, and the field in a conductor at rest is zero.", f"Between the sphere and the shell only the charge of the sphere counts: $E = \\frac{{kq}}{{r^2}} = {n_(v)}$.", "This point is inside the metal of the shell, so the field is zero.", f"Outside both charges count: $E = \\frac{{k|q + Q|}}{{r^2}} = {n_(v)}$."][w])
@tpl("em_ksurf", 1)
def _(R):
    j, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 20]), R.randrange(3)
    if w == 0: return an(R, f"The surface charge density at a point of a metal surface is ${e85(j)}$ nC/m². What is the electric field just outside this point?" + EPS, 1000 * j, [500 * j, 2000 * j, 250 * j], f"One side of the surface is in the metal, where the field is zero, so $E = \\frac{{\\sigma}}{{\\varepsilon_0}} = {1000 * j}$, not $\\frac{{\\sigma}}{{2\\varepsilon_0}}$.", NUC)
    if w == 1: return an(R, f"The electric field just outside a metal surface is {1000 * j} N/C. What is the surface charge density there?" + EPS, F(885, 100) * j, [F(885, 200) * j, F(885, 50) * j, F(885, 400) * j], f"$\\sigma = \\varepsilon_0E = 8.85 \\times 10^{{-12}} \\cdot {1000 * j} = {e85(j)} \\times 10^{{-9}}$ C/m².", UC2)
    return an(R, f"A large flat metal plate has a charge. On each of its two surfaces the charge density is ${e85(j)}$ nC/m². What is the electric field near the plate, outside it?" + EPS, 1000 * j, [500 * j, 2000 * j, 4000 * j], f"Near a conductor $E = \\frac{{\\sigma}}{{\\varepsilon_0}} = {1000 * j}$, where $\\sigma$ is the density on this surface.", NUC)
@tpl("em_kbreak", 2)
def _(R):
    r, w = R.choice([3, 6, 10, 12, 15, 20, 30, 50, 60, 90]), R.randrange(2); E0 = 3 * 10 ** 6
    if w: v = F(3 * r, 100) * 1000; return an(R, f"Air begins to conduct in an electric field of $3 \\times 10^6$ V/m. What is the highest potential of a metal sphere with a radius of {r} cm in air?", v, [v / 2, v * 2, v * F(r, 100) if r != 50 else v * 4, v * 10], f"$V = \\frac{{kQ}}{{R}} = ER = 3 \\times 10^6 \\cdot {n_(F(r, 100))}$ V $= {n_(v)}$ kV.", U("kV"))
    v = F(E0 * r * r, 9 * 10 ** 9 * 10 ** 4) * 10 ** 6; return an(R, f"Air begins to conduct in an electric field of $3 \\times 10^6$ V/m. What is the greatest charge that a metal sphere with a radius of {r} cm can hold in air?" + K9, v, [v / 2, 2 * v, v * 4, v * F(100, r) if r != 50 else v / 4], f"$Q = \\frac{{ER^2}}{{k}} = \\frac{{3 \\times 10^6 \\cdot {n_(F(r, 100))}^2}}{{9 \\times 10^9}} = {n_(v)} \\times 10^{{-6}}$ C.", UC) if ok(v) else None
@tpl("em_kgap", 2)
def _(R):
    q, a, b = R.choice([1, 2, 3, 4, 5, 6, 8]), *R.choice([(10, 20), (10, 30), (20, 60), (30, 60), (20, 30), (30, 90), (15, 30), (15, 45), (10, 90), (45, 90)]); v = 900 * q * (F(1, a) - F(1, b))
    return an(R, f"A metal sphere with a radius of {a} cm has a charge of {q} nC. It is inside a thin metal shell with a radius of {b} cm and the same center. What is the potential difference between the sphere and the shell?" + K9, v, [F(900 * q, a), F(900 * q, b), F(900 * q, b - a), v * 2], f"The charge of the shell gives no field between them. $\\Delta V = kq\\left(\\frac{{1}}{{a}} - \\frac{{1}}{{b}}\\right) = {9 * q}\\left(\\frac{{1}}{{{n_(F(a, 100))}}} - \\frac{{1}}{{{n_(F(b, 100))}}}\\right) = {n_(v)}$.", V_) if ok(v) else None
deck("em_kdeck", 1, [
 ("Where is the excess charge of a conductor at rest?", "On its surface", ["Spread evenly through its volume", "At its center", "Only at its corners"], "Inside the metal the field is zero, so by Gauss's law there is no net charge."),
 ("What is the electric field inside the metal of a charged conductor in equilibrium?", "Zero", ["The same as at the surface", "$\\frac{\\sigma}{2\\varepsilon_0}$", "It points to the center"], "Otherwise free charges would still be moving."),
 ("How is the electric field just outside a conductor directed?", "Perpendicular to its surface", ["Along its surface", "Always away from it", "At 45° to its surface"], "A part along the surface would move the charges. The field points outward only where the charge is positive."),
 ("Where is the field of a charged conductor with a sharp point strongest?", "Near the sharp point", ["In the middle of a flat side", "Inside the conductor", "It is the same everywhere"], "The charge density is greater where the surface is more curved."),
 ("Why does a metal box protect the devices inside from outside electric fields?", "Charges on the box move until the field inside is zero", ["The metal absorbs the field lines", "The air in the box is an insulator", "The box has no charge at all"], "This is electrostatic shielding."),
 ("A neutral metal ball is brought near a positive charge without touching it. What happens?", "The ball is attracted", ["The ball is repelled", "There is no force", "The ball becomes positively charged"], "Electrons move to the near side. The attraction of the near charges is stronger than the repulsion of the far ones."),
 ("A charged metal sphere touches an identical neutral one. How is the charge shared?", "Equally", ["All of it stays on the first sphere", "All of it goes to the second sphere", "In the ratio 2 : 1"], "Equal spheres at the same potential have equal charges."),
 ("A small metal sphere is connected by a wire to a larger one. What is equal for them?", "The potential", ["The charge", "The surface charge density", "The field at the surface"], "Charge flows until the potentials are equal."),
 ("A conductor is connected to the ground. What does this fix?", "Its potential: it becomes zero", ["Its charge: it becomes zero", "Its field: it becomes zero everywhere", "Nothing"], "A grounded conductor can still have a charge if other charges are near."),
 ("A charge is moved about inside a hollow closed conductor. What happens to the field outside the conductor?", "It does not change", ["It follows the motion of the charge", "It becomes zero", "It changes its sign"], "The charge on the outer surface stays the same and keeps its distribution."),
])

# ================= 3.2 capacitance =================
@tpl("em_csphere", 2)
def _(R):
    a, b, c = R.choice([(9, 18, 20), (18, 36, 40), (12, 36, 20), (9, 10, 100), (36, 45, 200), (4, 36, 5), (6, 18, 10), (30, 45, 100), (36, 72, 80), (27, 54, 60), (45, 90, 100), (18, 20, 200), (18, 27, 60), (9, 12, 40)]); q, w = R.choice([2, 4, 5, 6, 8, 10, 12, 20]), R.randrange(3)
    st = f"A spherical capacitor consists of a metal sphere with a radius of {a} cm and a thin metal shell with a radius of {b} cm around it. "
    if w == 0: return an(R, st + "What is its capacitance?" + K9, c, [F(a * 10, 9), F(b * 10, 9), F((b - a) * 10, 9), 2 * c], f"$\\Delta V = kQ\\left(\\frac{{1}}{{a}} - \\frac{{1}}{{b}}\\right)$, so $C = \\frac{{ab}}{{k(b - a)}} = {c} \\times 10^{{-12}}$ F.", PF)
    if w == 1: v = F(q * 1000, c); return an(R, st + f"The charge of the sphere is {q} nC. What is the voltage of the capacitor?" + K9, v, [F(900 * q, a), F(900 * q, b), 2 * v, v / 2], f"$C = \\frac{{ab}}{{k(b - a)}} = {c}$ pF. $V = \\frac{{Q}}{{C}} = \\frac{{{q} \\times 10^{{-9}}}}{{{c} \\times 10^{{-12}}}} = {n_(v)}$.", V_) if ok(v) else None
    r = R.choice([9, 18, 27, 36, 45, 90, 180, 72, 54]); return an(R, f"What is the capacitance of a single metal sphere with a radius of {r} cm, far from other bodies?" + K9, F(r * 10, 9), [F(r * 20, 9), F(r * 5, 9), F(r, 9), F(r * 40, 9)], f"$V = \\frac{{kQ}}{{R}}$, so $C = \\frac{{R}}{{k}} = \\frac{{{n_(F(r, 100))}}}{{9 \\times 10^9}} = {n_(F(r * 10, 9))} \\times 10^{{-12}}$ F.", PF)
@tpl("em_ccyl", 3)
def _(R):
    p, m, w, c = R.choice([2, 3, 4, 5]), R.choice([2, 3]), R.randrange(3), R.choice([10, 12, 20, 24, 30, 36, 40, 60, 90, 120]); n = R.choice([2, 3, 4])
    st = f"A cylindrical capacitor has the capacitance {c} pF. The radius of its outer cylinder is {p} times the radius of the inner one. "
    if w == 0: v = F(c, m); return an(R, st + f"What will the capacitance be if the outer radius becomes {p ** m} times the inner one and the length stays the same?", v, [c * m, F(c, p ** (m - 1)), F(c, p ** m), F(c * (p - 1), p ** m - 1)], f"$C = \\frac{{2\\pi\\varepsilon_0L}}{{\\ln\\frac{{b}}{{a}}}}$. The logarithm grows $\\frac{{\\ln {p ** m}}}{{\\ln {p}}} = {m}$ times.", PF)
    if w == 1: return an(R, st + f"What will the capacitance be if both radii become {n} times greater and the length stays the same?", c, [c * n, F(c, n), c * n * n], "$C = \\frac{2\\pi\\varepsilon_0L}{\\ln\\frac{b}{a}}$ depends only on the ratio of the radii.", PF)
    return an(R, st + f"What will the capacitance be if the length becomes {n} times greater and the radii stay the same?", c * n, [c, F(c, n), c * n * n], "$C = \\frac{2\\pi\\varepsilon_0L}{\\ln\\frac{b}{a}}$ is proportional to the length.", PF)
@tpl("em_cnetw", 2)
def _(R):
    a, b, c, v, w = R.choice([2, 3, 4, 6, 8, 10, 12]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([1, 2, 3, 4, 6, 10]), R.choice([6, 9, 12, 15, 18, 20, 24, 30, 60]), R.randrange(4); p = b + c; C = F(a * p, a + p); q = C * v; vp = q / p
    st = f"Capacitors of {b} μF and {c} μF are connected in parallel, and a capacitor of {a} μF is in series with this pair. "
    if len({a, b, c}) < 3: return None
    if w == 0: return an(R, st + "What is the capacitance of the whole circuit?", C, [a + p, F(b * c, b + c) + a, F(p, 2), F(1) / (F(1, a) + F(1, b) + F(1, c))], f"Parallel: ${b} + {c} = {p}$ μF. In series with {a} μF: $\\frac{{{a} \\cdot {p}}}{{{a} + {p}}} = {n_(C)}$.", UF) if ok(C) else None
    if not all(map(ok, (C, q, vp))): return None
    st += f"The circuit is connected to a {v} V battery. "
    if w == 1: return an(R, st + f"What is the charge of the {a} μF capacitor?", q, [a * v, (a + p) * v, F(q, 2), vp * b], f"The whole capacitance is {n_(C)} μF, and the series capacitor takes the whole charge: $Q = {n_(C)} \\cdot {v} = {n_(q)}$.", UC)
    if w == 2: return an(R, st + f"What is the voltage of the {b} μF capacitor?", vp, [v - vp, v, F(v, 2), F(v, 3)], f"The whole charge is $Q = {n_(q)}$ μC. The pair has {p} μF, so its voltage is $\\frac{{{n_(q)}}}{{{p}}} = {n_(vp)}$.", V_)
    return an(R, st + f"What is the charge of the {b} μF capacitor?", vp * b, [q, b * v, vp * c if b != c else q / 4, q / 2 if b != c else 2 * q], f"The voltage of the parallel pair is $\\frac{{{n_(q)}}}{{{p}}} = {n_(vp)}$ V. $Q = {b} \\cdot {n_(vp)} = {n_(vp * b)}$.", UC) if ok(vp * b) else None
@tpl("em_cjoin", 3)
def _(R):
    a, b, v, w = R.choice([1, 2, 3, 4, 6, 8, 10]), R.choice([1, 2, 3, 4, 5, 6, 10, 12]), R.choice([6, 9, 10, 12, 15, 18, 20, 24, 30, 50, 60, 100]), R.randrange(2); u = F(a * v, a + b); loss = F(a * v * v, 2) - F(a + b) * u * u / 2
    st = f"A capacitor of {a} μF is charged to {v} V and disconnected from the battery. Then it is connected in parallel to an uncharged capacitor of {b} μF. "
    if w: return an(R, st + "How much energy is lost as heat and radiation?", loss, [F(a * v * v, 2), F(a + b) * u * u / 2, loss / 2, 2 * loss], f"The charge is conserved: $V = \\frac{{{a} \\cdot {v}}}{{{a} + {b}}} = {n_(u)}$ V. Energy: $\\frac{{{a} \\cdot {v}^2}}{{2}} - \\frac{{{a + b} \\cdot {n_(u)}^2}}{{2}} = {n_(loss)}$ μJ.", U("μJ")) if ok(loss) and ok(u) else None
    return an(R, st + "What is the voltage now?", u, [v, F(v, 2), F(b * v, a + b), F(a * v, b)], f"The charge ${a} \\cdot {v} = {a * v}$ μC is conserved and is now on both: $V = \\frac{{{a * v}}}{{{a} + {b}}} = {n_(u)}$.", V_) if ok(u) else None
@tpl("em_cdens", 2)
def _(R):
    j, w = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.randrange(2); E0 = 2000 * j; u = F(177, 10) * j * j
    if w: return an(R, f"The electric field in a capacitor is {E0} V/m. What is the energy density of the field?" + EPS, u, [2 * u, u / 2, u * 4, u / j if j > 1 else 3 * u], f"$u = \\frac{{\\varepsilon_0E^2}}{{2}} = \\frac{{8.85 \\times 10^{{-12}} \\cdot {E0}^2}}{{2}} = {n_(u)} \\times 10^{{-6}}$ J/m³.", U("μJ/m³"))
    k = R.choice([2, 3, 4, 5]); return an(R, f"The electric field at a point near a charge has the energy density {n_(F(k * k * j))} μJ/m³. What is the energy density where the field is {k} times weaker?", j, [k * j, k * k * j, F(j, k) if ok(F(j, k)) else 2 * j, F(j, k * k) if ok(F(j, k * k)) else 3 * j], f"$u = \\frac{{\\varepsilon_0E^2}}{{2}}$: the field is squared, so $u$ falls {k * k} times.", U("μJ/m³"))
@tpl("em_cforce", 3)
def _(R):
    q, e = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 20]), R.choice([1, 2, 3, 4, 5, 6, 8, 10]) * 1000; v = F(q * e, 2000); return an(R, f"The plates of a capacitor have charges of $\\pm{q}$ μC, and the electric field between them is {e} V/m. With what force do the plates attract each other?", v, [2 * v, v / 2, 4 * v], f"A plate feels only the field of the other plate, which is half of the field between them: $F = Q \\cdot \\frac{{E}}{{2}} = {n_(v)} \\times 10^{{-3}}$ N.", U("mN"))
@tpl("em_cpull", 2)
def _(R):
    u, n, w, m = R.choice([2, 3, 4, 6, 8, 10, 12, 15, 20, 24, 30, 36, 40, 60]), R.choice([2, 3, 4, 5]), R.randrange(2), R.randrange(2); un = PJ
    st = f"A flat capacitor stores {u} mJ. It {'stays connected to' if w else 'is disconnected from'} the battery, and its plates are pulled apart until the distance is {n} times greater. "
    v = F(u, n) if w else F(u * n)
    if m and not w: return an(R, st + "How much work does this take?", u * (n - 1), [u * n, u, F(u, n), F(u * (n - 1), 2) if n != 3 else 4 * u], f"The charge stays the same, and the capacitance falls {n} times. The energy $\\frac{{Q^2}}{{2C}}$ grows {n} times: ${u * n} - {u} = {u * (n - 1)}$ mJ.", un)
    return an(R, st + "What energy does it store now?", v, [u, F(u * n) if w else F(u, n), u * n * n, F(u, n * n)], (f"The voltage stays the same, so $\\frac{{CV^2}}{{2}}$ falls {n} times together with $C$." if w else f"The charge stays the same, so $\\frac{{Q^2}}{{2C}}$ grows {n} times."), un) if ok(v) else None
deck("em_cideas", 1, [
 ("On what does the capacitance of a capacitor depend?", "On its shape, its size and the material between the plates", ["On the charge", "On the voltage", "On the charge and the voltage"], "$C = \\frac{Q}{V}$ is constant for a given capacitor."),
 ("How do you find the capacitance of two conductors from Gauss's law?", "Find $E$ for charges $\\pm Q$, integrate it to get $V$, and divide $Q$ by $V$", ["Divide $E$ by $V$", "Integrate $Q$ over the surface", "Multiply $E$ by the area"], "This works for plates, cylinders and spheres."),
 ("What is the same for capacitors in series?", "The charge", ["The voltage", "The energy", "The capacitance"], "The inner plates are neutral together, so each gets the same $Q$."),
 ("What is the same for capacitors in parallel?", "The voltage", ["The charge", "The energy", "The capacitance"], "They are connected to the same two points."),
 ("Where is the energy of a charged capacitor?", "In the electric field between its plates", ["In the positive plate only", "In the wires", "In the battery"], "The energy density is $\\frac{\\varepsilon_0E^2}{2}$."),
 ("The voltage of a capacitor becomes 3 times greater. How does its energy change?", "It becomes 9 times greater", ["It becomes 3 times greater", "It becomes 6 times greater", "It does not change"], "$U = \\frac{CV^2}{2}$."),
 ("A battery charges a capacitor. What part of the work of the battery is stored in the capacitor at the end?", "One half", ["All of it", "One quarter", "It depends on the resistance"], "The battery does the work $QV$, and the capacitor stores $\\frac{QV}{2}$."),
 ("Is the capacitance of capacitors in series greater or smaller than each of them?", "Smaller than the smallest one", ["Greater than the greatest one", "Equal to their mean", "Equal to their sum"], "$\\frac{1}{C} = \\frac{1}{C_1} + \\frac{1}{C_2}$."),
 ("The area of both plates doubles, and the distance between them doubles too. What happens to the capacitance?", "It does not change", ["It doubles", "It becomes 4 times greater", "It halves"], "$C = \\frac{\\varepsilon_0A}{d}$."),
])

# ================= 3.3 dielectrics =================
@tpl("em_dins", 1)
def _(R):
    k, x, w, c = R.choice([2, 3, 4, 5, 6, 8]), R.choice([6, 12, 24, 30, 40, 60, 80, 120, 240]), R.randrange(4), R.randrange(2)
    n, u = [("charge", UC), ("voltage", V_), ("stored energy", U("μJ")), ("electric field between the plates", U("kV/m"))][w]; up = [1, F(1, k), F(1, k), F(1, k)][w] if not c else [k, 1, k, 1][w]; v = x * up
    return an(R, f"A charged capacitor {'stays connected to' if c else 'has been disconnected from'} a battery. Its {n} is {x}{u.v[0]}. The space between the plates is then filled with a dielectric with $\\kappa = {k}$. What is its {n} now?", v, [x, x * k if up != k else F(x, k), F(x, k * k), x * k * k], ("The battery keeps the voltage, and $C$ grows $\\kappa$ times. So $Q = CV$ and $U = \\frac{CV^2}{2}$ grow $\\kappa$ times, and $E = \\frac{V}{d}$ stays the same." if c else "The charge cannot change, and $C$ grows $\\kappa$ times. So $V = \\frac{Q}{C}$, $E = \\frac{V}{d}$ and $U = \\frac{Q^2}{2C}$ fall $\\kappa$ times."), u) if ok(v) else None
@tpl("em_dpart", 3)
def _(R):
    k, c, f, w = R.choice([2, 3, 4, 5, 6, 7, 9]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30]), R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)]), R.randrange(3)
    nm = {F(1, 2): "half", F(1, 3): "one third", F(2, 3): "two thirds", F(1, 4): "one quarter", F(3, 4): "three quarters"}[f]
    if w == 0: v = c / (1 - f + f / k); return an(R, f"A flat capacitor in air has a capacitance of {c} pF. A dielectric plate with $\\kappa = {k}$ is put in. It covers the whole area but only {nm} of the distance between the plates. What is the capacitance now?", v, [c * (1 - f + f * k), c * k, c / (1 - f), c * k * f], f"The plate and the air act like two capacitors in series: $\\frac{{1}}{{C}} = \\frac{{1}}{{{c}}}\\left({fx(1 - f)} + {fx(f)} \\cdot \\frac{{1}}{{{k}}}\\right)$, $C = {n_(v)}$.", PF) if ok(v) else None
    if w == 1: v = c * (1 - f + f * k); return an(R, f"A flat capacitor in air has a capacitance of {c} pF. A dielectric plate with $\\kappa = {k}$ is put in. It fills the whole distance between the plates but only {nm} of their area. What is the capacitance now?", v, [c / (1 - f + f / k), c * k, c * k * f, c * (1 + f * k)], f"The two parts act like capacitors in parallel: $C = {c}\\left({fx(1 - f)} + {fx(f)} \\cdot {k}\\right) = {n_(v)}$.", PF) if ok(v) else None
    v = c / (1 - f); return an(R, f"A flat capacitor in air has a capacitance of {c} pF. A metal plate that takes up {nm} of the distance between the plates is put in without touching them. What is the capacitance now?", v, [c / f if f != F(1, 2) else 4 * c, c, c * (1 - f), c * (1 + f)], f"There is no field in the metal, so the distance that counts is ${fx(1 - f)}$ of the old one: $C = {c} \\div {fx(1 - f)} = {n_(v)}$.", PF) if ok(v) else None
@tpl("em_dout", 2)
def _(R):
    k, u, w = R.choice([2, 3, 4, 5, 6, 8]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20]), R.randrange(2); v = u * (k - 1)
    return an(R, f"A capacitor that is filled with a dielectric with $\\kappa = {k}$ stores {u} mJ. It is disconnected from the battery. How much work is needed to pull the dielectric out?", v, [u * k, u, F(u * (k - 1), k), F(u, k)], f"Without the dielectric the capacitance is {k} times smaller, and the charge is the same. The energy $\\frac{{Q^2}}{{2C}}$ grows to {u * k} mJ. The work is ${u * k} - {u} = {v}$ mJ.", PJ)
@tpl("em_dfind", 1)
def _(R):
    k, v, w = R.choice([2, F(5, 2), 3, 4, 5, 6, 8]), R.choice([10, 12, 15, 20, 24, 30, 40, 50]), R.randrange(2); a = v * k
    if w: return an(R, f"The voltage of a charged capacitor without a battery falls from {n_(a)} V to {v} V when a material fills the space between its plates. What is the dielectric constant of the material?", k, [1 / F(k), a - v, k * k, k - 1], f"The charge stays the same, so $\\kappa = \\frac{{V_0}}{{V}} = \\frac{{{n_(a)}}}{{{v}}} = {n_(k)}$.", "")
    return an(R, f"A capacitor is connected to a battery. When a material fills the space between its plates, its charge grows from {v} μC to {n_(a)} μC. What is the dielectric constant of the material?", k, [1 / F(k), a - v, k * k, k - 1], f"The voltage stays the same, so $\\kappa = \\frac{{Q}}{{Q_0}} = \\frac{{{n_(a)}}}{{{v}}} = {n_(k)}$.", "")
@tpl("em_dbound", 3)
def _(R):
    k, j, w = R.choice([2, 4, 5, 8, 10]), R.choice([10, 20, 30, 40, 50, 60, 80, 100]), R.randrange(2); v = j * (1 - F(1, k)) if w else F(j, k)
    return an(R, f"The plates of a capacitor have a surface charge density of {j} nC/m². The space between them is filled with a dielectric with $\\kappa = {k}$. " + ("What is the magnitude of the surface charge density on the faces of the dielectric?" if w else "What is the net surface charge density at the boundary of a plate and the dielectric?"), v, [j * (1 - v / j), j, j * (k - 1), 2 * v], f"The field falls from $\\frac{{\\sigma}}{{\\varepsilon_0}}$ to $\\frac{{\\sigma}}{{\\kappa\\varepsilon_0}}$, so the net density is $\\frac{{\\sigma}}{{\\kappa}} = {n_(F(j, k))}$ nC/m²." + (f" The dielectric gives $\\sigma\\left(1 - \\frac{{1}}{{\\kappa}}\\right) = {n_(v)}$ nC/m²." if w else ""), UC2)
@tpl("em_dmax", 2)
def _(R):
    e, d, w = R.choice([3, 10, 12, 15, 16, 20, 40, 60]), R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2, F(1, 20)]), R.randrange(2); v = e * d
    if w: return an(R, f"A film is damaged by an electric field of {e} kV/mm. A capacitor must work at {n_(v)} kV. What is the smallest safe thickness of the film?", d, [2 * d, d / 2, v * e, d * 10], f"$d = \\frac{{V}}{{E}} = \\frac{{{n_(v)}}}{{{e}}} = {n_(d)}$ mm.", U("mm")) if ok(v) else None
    return an(R, f"A film {n_(d)} mm thick is between the plates of a capacitor. It is damaged by an electric field of {e} kV/mm. What is the highest voltage of the capacitor?", v, [e / d if d != 1 else 2 * v, v / 2, 2 * v, 10 * v], f"$V = Ed = {e} \\cdot {n_(d)} = {n_(v)}$ kV.", U("kV")) if ok(v) else None
@tpl("em_dcalc", 2)
def _(R):
    k, A, d = R.choice([2, 3, 4, 5, 6]), R.choice([10, 20, 40, 50, 100, 200]), R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2]); v = F(885, 1000) * k * A / d
    return an(R, f"The plates of a capacitor have an area of {A} cm² and are {n_(d)} mm apart. The space between them is filled with a dielectric with $\\kappa = {k}$. What is the capacitance?" + EPS, v, [v / k, v / k ** 2, v * 2, v / 10], f"$C = \\frac{{\\kappa\\varepsilon_0A}}{{d}} = \\frac{{{k} \\cdot 8.85 \\times 10^{{-12}} \\cdot {n_(F(A, 10000))}}}{{{n_(d / 1000)}}} = {n_(v)} \\times 10^{{-12}}$ F.", PF) if ok(v, 4) else None
deck("em_ddeck", 1, [
 ("Why does a dielectric make the field between the plates weaker?", "Its molecules turn or stretch, and the charges on its surfaces make an opposite field", ["It takes charge from the plates", "It conducts the charge from plate to plate", "It makes the plates move apart"], "This is polarization."),
 ("A dielectric is pulled into a charged capacitor without a battery. Where does the energy go?", "The field does work on the dielectric and pulls it in", ["Into the battery", "Into new charge on the plates", "It cannot decrease"], "The stored energy $\\frac{Q^2}{2C}$ falls."),
 ("A dielectric is put into a capacitor that is connected to a battery. What does the battery do?", "It moves more charge to the plates", ["Nothing", "It takes charge from the plates", "It lowers its voltage"], "$Q = CV$ grows because $C$ grows."),
 ("What is the dielectric constant of a vacuum?", "1", ["0", "$8.85 \\times 10^{-12}$", "Infinity"], "$\\kappa$ compares a material with a vacuum."),
 ("Which change makes the capacitance of a flat capacitor greater?", "Filling the space between the plates with glass", ["Moving the plates apart", "Making the plates smaller", "Raising the voltage"], "$C = \\frac{\\kappa\\varepsilon_0A}{d}$."),
 ("What does a metal plate do in the space between the plates of a capacitor, if it does not touch them?", "It makes the distance that counts smaller, so the capacitance grows", ["It makes the capacitance zero", "It does not change the capacitance", "It discharges the capacitor"], "There is no field inside the metal."),
 ("How are a capacitor with two layers of different dielectrics, one on top of the other, treated?", "As two capacitors in series", ["As two capacitors in parallel", "As one capacitor with the mean $\\kappa$", "As a capacitor without a dielectric"], "The same charge belongs to both layers, and the voltages add up."),
 ("How is a capacitor with two dielectrics side by side treated?", "As two capacitors in parallel", ["As two capacitors in series", "As one capacitor with the smaller $\\kappa$", "As one capacitor with the greater $\\kappa$"], "Both parts have the same voltage."),
 ("In which units is the dielectric constant measured?", "It has no units", ["F/m", "V/m", "C²/(N·m²)"], "It is a ratio of two capacitances."),
])
