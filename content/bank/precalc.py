"""AP Precalculus. Uses algebra, quad, functions and geometry for the basics; here is what those modules do not have."""
import math
import sympy as sp
from .core import *
from .algebra import nz
from .calc import x, t, tx, X, n, Q, frq
from .calc_bc import cf, rep, ve
from .series import pol
def I(a, b, l="[", r="]"): return f"${l}{a}, {b}{r}$"
def ang(k, m):
    """k*pi/m as LaTeX"""
    v = F(k, m)
    if v == 0: return "0"
    a, b = abs(v.numerator), v.denominator; s = ("" if a == 1 else str(a)) + r"\pi"
    return ("-" if v < 0 else "") + (s if b == 1 else rf"\frac{{{s}}}{{{b}}}")
def sv(f, k, m): return sp.nsimplify(getattr(sp, f)(sp.pi * sp.Rational(k, m)))
def tab(hx, xs, hy, ys): return f"\n\n| ${hx}$ | " + " | ".join(dec(F(z)) if not isinstance(z, str) else z for z in xs) + " |\n|" + "---|" * (len(xs) + 1) + f"\n| ${hy}$ | " + " | ".join(dec(F(z)) if not isinstance(z, str) else z for z in ys) + " |\n\n"
pick2 = lambda *a: [z for z in dict.fromkeys(a) if z is not None]
# ---- 1.1 rates of change ----
@tpl("pc_arc_fn", 1)
def _(R):
    a, b, c = nz(R, -4, 5), nz(R, -7, 8), R.randint(-9, 9); p = R.randint(-4, 3); q = p + R.randint(1, 5); f = lambda z: a * z * z + b * z + c; v = F(f(q) - f(p), q - p)
    return Q(f"$f(x) = {poly([a, b, c])}$. What is the average rate of change of $f$ on the interval $[{p}, {q}]$?", v, rep(v, F(f(q) - f(p)), -v, F(f(q) + f(p), 2), v + a, 2 * a * p + b), rf"$\frac{{f({q}) - f({p})}}{{{q} - {pr(p)}}} = \frac{{{f(q)} - {pr(f(p))}}}{{{q - p}}} = {fr(v)}$.")
@tpl("pc_arc_tab", 1)
def _(R):
    xs = [R.randint(-4, 2)]; 
    for _i in range(4): xs.append(xs[-1] + R.randint(1, 4))
    ys = R.sample(range(-20, 41), 5); i, j = sorted(R.sample(range(5), 2)); v = F(ys[j] - ys[i], xs[j] - xs[i])
    return Q("Selected values of $f$ are given." + tab("x", xs, "f(x)", ys) + f"What is the average rate of change of $f$ on $[{xs[i]}, {xs[j]}]$?", v, rep(v, F(ys[j] - ys[i]), -v, F(ys[j] + ys[i], 2), 1 / v), rf"$\frac{{{ys[j]} - {pr(ys[i])}}}{{{xs[j]} - {pr(xs[i])}}} = {fr(v)}$.")
@tpl("pc_conc_tab", 2)
def _(R):
    h = R.randint(1, 4); x0 = R.randint(-5, 5); up_ = R.random() < .5; inc = R.random() < .5; d = R.randint(1, 12); s = R.randint(1, 4); D = [d + i * s for i in range(4)]; D = D if up_ else D[::-1]; D = D if inc else [-z for z in D[::-1]]; ys = [R.randint(-10, 30)]
    for z in D: ys.append(ys[-1] + z)
    w = lambda u, i: f"$f$ is {'increasing' if i else 'decreasing'}, and its graph is concave {'up' if u else 'down'}"; assert (D[1] > D[0]) == up_
    return mc("The table gives values of $f$. The pattern in the table continues between the given points." + tab("x", [x0 + i * h for i in range(5)], "f(x)", ys) + "Which description fits the table best?", w(up_, inc), [w(not up_, inc), w(up_, not inc), w(not up_, not inc)], f"The differences are ${'$, $'.join(map(str, D))}$. They are {'positive' if inc else 'negative'}, so $f$ is {'increasing' if inc else 'decreasing'}. They {'grow' if up_ else 'become smaller'} from step to step, so the rate of change is {'increasing: concave up' if up_ else 'decreasing: concave down'}.")
@tpl("pc_deg_tab", 2)
def _(R):
    dg = R.choice([1, 2, 2, 3]); c = [R.randint(-4, 5) for _ in range(dg)] + [nz(R, -2, 3)]; f = lambda z: sum(k * z ** i for i, k in enumerate(c)); x0 = R.randint(-3, 2); xs = list(range(x0, x0 + 6)); ys = [f(z) for z in xs]; nm = ["", "linear", "quadratic", "cubic"]; D = [ys]
    for _i in range(dg): D.append([b - a for a, b in zip(D[-1], D[-1][1:])])
    return mc("Which type of function fits the table?" + tab("x", xs, "f(x)", ys), nm[dg].capitalize(), [z.capitalize() for z in nm[1:] if z != nm[dg]] + ["Exponential"], f"The {['', 'first', 'second', 'third'][dg]} differences are constant: ${D[-1][0]}$. This means a polynomial of degree {dg}.")
@tpl("pc_rate_word", 1)
def _(R):
    o = R.choice([("positive and decreasing", "increasing", "down"), ("positive and increasing", "increasing", "up"), ("negative and increasing", "decreasing", "up"), ("negative and decreasing", "decreasing", "down")]); w = R.choice(["the rate of change of $f$", "the average rate of change of $f$ over small intervals of equal length"]); a = R.randint(-5, 5); b = a + R.randint(2, 7); s = lambda i, c: f"$f$ is {i}, and its graph is concave {c}"
    return mc(f"On the interval ${a} < x < {b}$, {w} is {o[0]}. What is true of $f$ on this interval?", s(o[1], o[2]), [s(i, c) for i in ("increasing", "decreasing") for c in ("up", "down") if (i, c) != o[1:]], "The sign of the rate tells whether $f$ increases or decreases. An increasing rate means concave up, a decreasing rate means concave down.")
THING = [("the amount of water in a tank, in liters", "liters per hour", "hours"), ("the height of a plant, in centimeters", "centimeters per week", "weeks"), ("the temperature of a room, in degrees Celsius", "degrees per minute", "minutes"), ("the number of visitors to a museum", "visitors per day", "days"), ("the distance of a cyclist from home, in kilometers", "kilometers per hour", "hours")]
@tpl("pc_rate_mean", 1)
def _(R):
    a, b = R.randint(0, 4), R.randint(6, 12); v = nz(R, -9, 12); w, u, tm = R.choice(THING); g = lambda k: f"On average, the quantity {'increased' if k > 0 else 'decreased'} by {abs(k)} {u} from $t = {a}$ to $t = {b}$"
    return mc(f"$f(t)$ is {w}, after $t$ {tm}. The average rate of change of $f$ on $[{a}, {b}]$ is ${v}$. What does this mean?", g(v), [g(-v), f"At $t = {b}$, the quantity was {'increasing' if v > 0 else 'decreasing'} at exactly {abs(v)} {u}", f"From $t = {a}$ to $t = {b}$, the quantity changed by {abs(v)} in total"], f"$\\frac{{f({b}) - f({a})}}{{{b} - {a}}} = {v}$. The total change is ${v} \\cdot {b - a} = {v * (b - a)}$. An average says nothing about one moment.")
@tpl("pc_arc_join", 3)
def _(R):
    a = R.randint(-4, 3); p, q = R.randint(1, 5), R.randint(1, 5); r, s = nz(R, -8, 9), nz(R, -8, 9); v = F(r * p + s * q, p + q)
    if r == s or p == q: return None
    return Q(f"The average rate of change of $f$ is ${r}$ on $[{a}, {a + p}]$ and ${s}$ on $[{a + p}, {a + p + q}]$. What is it on $[{a}, {a + p + q}]$?", v, rep(v, F(r + s, 2), F(r + s), F(r * p + s * q), F(r * q + s * p, p + q)), rf"The changes are ${r} \cdot {p} = {r * p}$ and ${s} \cdot {q} = {s * q}$. Together: $\frac{{{r * p} {sg(s * q)}}}{{{p + q}}} = {fr(v)}$. The plain mean of the two rates is wrong, because the intervals have different lengths.")
# ---- 1.2 zeros ----
def fac(zs, lead=1):
    """product of (x-a)^m"""
    return co(lead, "") + "".join(("x" if a == 0 else f"(x {sg(-a)})") + (f"^{m}" if m > 1 else "") for a, m in zs)
@tpl("pc_mult", 2)
def _(R):
    a, b, c = sorted(R.sample(range(-6, 7), 3)); ms = R.choice([(1, 2, 1), (2, 1, 1), (1, 1, 2), (3, 2, 1), (2, 3, 1), (1, 3, 2)]); zs = list(zip((a, b, c), ms)); w = R.random() < .5; L = [z for z, m in zs if (m % 2 == 0)]; s = lambda v: f"$x = {v}$"
    return mc(f"$p(x) = {fac(zs, R.choice([1, 2, -1, -3]))}$. At which zero does the graph of $p$ touch the $x$-axis without crossing it?", s(L[0]), [s(z) for z, m in zs if m % 2] + [f"It crosses at all zeros", s(-L[0]) if L[0] else s(7)], "At a zero of even multiplicity $p$ does not change its sign, so the graph touches the axis. At a zero of odd multiplicity it crosses.")
@tpl("pc_conj", 2)
def _(R):
    a, b = nz(R, -6, 6), R.randint(1, 7); r1 = nz(R, -6, 6); w = R.random() < .5; z = lambda a, b: f"${a} {'+' if b > 0 else '-'} {abs(b) if abs(b) > 1 else ''}i$"
    if w: return mc(f"The polynomial $p$ has real coefficients, and {z(a, b)} is one of its zeros. Which number must also be a zero of $p$?", z(a, -b), [z(-a, b), z(-a, -b), f"${a}$"], "Zeros that are not real come in conjugate pairs if the coefficients are real.")
    k = R.randint(1, 3); rs = R.sample([v for v in range(-7, 8) if v], k); return Q(f"A polynomial with real coefficients has the zeros {z(a, b)}" + "".join(f", ${v}$" for v in rs[:-1]) + f" and ${rs[-1]}$. What is its least possible degree?", k + 2, [k + 1, k, k + 3, 2 * (k + 1) if 2 * (k + 1) not in (k, k + 1, k + 2, k + 3) else k + 4], f"The conjugate {z(a, -b)} is also a zero, so there are at least {k + 2} zeros.")
@tpl("pc_pineq", 2)
def _(R):
    a, b, c = sorted(R.sample(range(-7, 8), 3)); w = R.randrange(2); pos = R.random() < .5; k = R.choice([1, 1, -1])
    if w: zs = [(a, 1), (b, 1), (c, 1)]; P = f"${a} < x < {b}$ or $x > {c}$"; N = f"$x < {a}$ or ${b} < x < {c}$"; W = [f"$x < {a}$ or $x > {c}$", f"${a} < x < {c}$"]
    else: zs = [(a, 1), (b, 2)]; P = f"$x > {a}$, $x \\ne {b}$"; N = f"$x < {a}$"; W = [f"$x > {b}$", f"${a} < x < {b}$"]
    y_ = (pos == (k > 0)); return mc(f"What is the solution set of ${fac(zs, k)} {'>' if pos else '<'} 0$?", P if y_ else N, [N if y_ else P] + W, "Mark the zeros on a number line. The sign changes at zeros of odd multiplicity and stays the same at zeros of even multiplicity. Check one point, for example a very large $x$.")
@tpl("pc_fromz", 2)
def _(R):
    zs = R.sample([v for v in range(-4, 5) if v], R.choice([2, 3])); k = R.choice([-3, -2, 2, 3, -1, 4]); p0 = k; 
    for z in zs: p0 *= -z
    return Q(f"$p$ is a polynomial of degree {len(zs)} with the zeros {', '.join(f'${z}$' for z in sorted(zs)[:-1])} and ${sorted(zs)[-1]}$, and $p(0) = {p0}$. What is the leading coefficient of $p$?", k, [-k, F(p0), F(1, k) if abs(k) > 1 else 2, k + 1], f"$p(x) = a{fac([(z, 1) for z in sorted(zs)])}$. At $x = 0$: ${p0 // k}a = {p0}$, so $a = {k}$.".replace("$p(x) = a1", "$p(x) = a"))
@tpl("pc_binom", 3)
def _(R):
    m = R.randint(4, 7); a = nz(R, -3, 3); k = R.randint(1, m - 1); C = math.comb(m, k); v = C * a ** (m - k); return Q(f"What is the coefficient of ${'x^' + str(k) if k > 1 else 'x'}$ in the expansion of $(x {sg(a)})^{m}$?", v, rep(v, F(C), -v, F(C * a), F(a ** (m - k)), v * 2), rf"By the binomial theorem it is $\binom{{{m}}}{{{k}}} \cdot {pr(a)}^{m - k} = {C} \cdot {pr(a ** (m - k))} = {v}$.")
@tpl("pc_even", 1)
def _(R):
    a, b, c = nz(R, -5, 6), nz(R, -5, 6), nz(R, -9, 9); ev = [poly([a, 0, b, 0, c]), poly([a, 0, c])]; od = [poly([a, 0, b, 0]), poly([b, 0, 0, 0]), poly([a, 0, b, 0, c, 0])]; no = [poly([a, b, 0, 0]), poly([a, 0, b, c]), poly([a, b, c]), poly([b, 0, c, a])]; w = R.random() < .5; r = R.choice(ev if w else od); W = [R.choice(od if w else ev)] + R.sample(no, 2)
    return mc(f"The graph of which function is symmetric about the {'$y$-axis' if w else 'origin'}?", f"$f(x) = {r}$", [f"$f(x) = {z}$" for z in W], f"Symmetry about the {'$y$-axis means an even function: only even powers of $x$ (a constant counts as even)' if w else 'origin means an odd function: only odd powers of $x$ and no constant'}.")
# ---- 1.3 end behavior ----
INF = r"\infty"
def endp(a, b): return rf"$\lim_{{x \to -\infty}} f(x) = {a}$ and $\lim_{{x \to \infty}} f(x) = {b}$"
@tpl("pc_end", 1)
def _(R):
    dg = R.randint(2, 7); k = nz(R, -7, 7); cs = [(k, dg)] + [(nz(R, -9, 9), e) for e in sorted(R.sample(range(0, dg), min(2, dg)), reverse=True)]; R.shuffle(cs); s = ""
    for c, e in cs: s += (sg(c)[0] + " " if s else "-" if c < 0 else "") + (str(abs(c)) if abs(c) != 1 or e == 0 else "") + ("" if e == 0 else "x" if e == 1 else f"x^{e}") + " "
    r = "\\infty" if k > 0 else "-\\infty"; l = r if dg % 2 == 0 else ("-\\infty" if k > 0 else "\\infty"); return mc(f"What is the end behavior of $f(x) = {s.strip()}$?", endp(l, r), [endp(a, b) for a in ("\\infty", "-\\infty") for b in ("\\infty", "-\\infty") if (a, b) != (l, r)], f"Only the term with the highest power matters: ${co(k, f'x^{dg}')}$. The degree is {'even, so both ends go the same way' if dg % 2 == 0 else 'odd, so the ends go in opposite ways'}.")
@tpl("pc_end_fac", 2)
def _(R):
    k = R.choice([-5, -3, -2, 2, 3, 4]); ms = [R.randint(1, 3) for _ in range(3)]; zs = list(zip(R.sample(range(-6, 7), 3), ms)); flip = R.random() < .4; dg = sum(ms); s = fac(zs, k); K = k
    if flip: s = s.replace("(x", "(x", 1); z0, m0 = zs[0]; K = k * (-1) ** m0; s = co(k, "") + f"({z0} - x)" + (f"^{m0}" if m0 > 1 else "") + fac(zs[1:]).removeprefix("1")
    r = "\\infty" if K > 0 else "-\\infty"; l = r if dg % 2 == 0 else ("-\\infty" if K > 0 else "\\infty"); return mc(f"What is the end behavior of $f(x) = {s}$?", endp(l, r), [endp(a, b) for a in ("\\infty", "-\\infty") for b in ("\\infty", "-\\infty") if (a, b) != (l, r)], f"The leading term is ${co(K, f'x^{dg}')}$: add the exponents and multiply the leading coefficients of all factors.")
@tpl("pc_end_which", 2)
def _(R):
    a, b = R.randint(2, 6), R.randint(1, 9); F_ = {("-\\infty", "\\infty"): f"{a}x^3 - {b}x^2", ("\\infty", "-\\infty"): f"{b}x - {a}x^5", ("\\infty", "\\infty"): f"{a}x^4 - {b}x^3", ("-\\infty", "-\\infty"): f"{b}x^3 - {a}x^6"}; k = R.choice(list(F_)); return mc(f"For which function is {endp(*k)}?", f"$f(x) = {F_[k]}$", [f"$f(x) = {v}$" for z, v in F_.items() if z != k], "Look at the term with the highest power, wherever it stands: an odd power gives opposite ends, an even power gives equal ends, and a minus turns them over.")
@tpl("pc_end_rat", 2)
def _(R):
    a, b = nz(R, -8, 9), R.randint(2, 7); p = R.randint(1, 3); w = R.randrange(3); q = [p, p + R.randint(1, 2), max(p - 1, 0) + 0][w]
    if w == 2 and p < 2: p, q = 3, 1
    num = poly([a] + [R.randint(-5, 5) for _ in range(p)]); den = poly([b] + [R.randint(-5, 5) for _ in range(q)]); v = [F(a, b), F(0), None][w]
    if w == 2: 
        s = "\\infty" if a > 0 else "-\\infty"; return mc(rf"What is $\displaystyle\lim_{{x \to \infty}} \frac{{{num}}}{{{den}}}$?", f"${s}$", [f"${'-' if a > 0 else ''}\\infty$", f"${fr(F(a, b))}$", "$0$"], f"The degree of the top is greater. For large $x$ the quotient behaves like ${fr(F(a, b))}{'x' if p - q == 1 else f'x^{p - q}'}$.")
    return Q(rf"What is the horizontal asymptote of the graph of $f(x) = \frac{{{num}}}{{{den}}}$?", f"$y = {fr(v)}$", pick2(f"$y = {fr(F(a, b))}$" if v == 0 else "$y = 0$", f"$y = {fr(F(b, a))}$", "There is no horizontal asymptote", f"$y = {a}$"), "The degrees are equal, so the asymptote is the quotient of the leading coefficients." if w == 0 else "The degree of the bottom is greater, so $f(x) \\to 0$.")
@tpl("pc_slant", 3)
def _(R):
    a, b, c = R.choice([1, 2, 3, -1, -2]), nz(R, -6, 6), nz(R, -5, 5); r = nz(R, -9, 9); N = sp.expand((a * x + b) * (x - c) + r); return mc(rf"What is the slant asymptote of the graph of $f(x) = \frac{{{tx(N)}}}{{x {sg(-c)}}}$?", f"$y = {poly([a, b])}$", [f"$y = {poly([a, -b])}$", f"$y = {poly([a, 0])}$", f"$y = {poly([a, b - a * c])}$" if b - a * c not in (b, -b, 0) else f"$x = {c}$", f"$y = {a}$"], f"Divide: ${tx(N)} = (x {sg(-c)})({poly([a, b])}) {sg(r)}$. The remainder part $\\frac{{{r}}}{{x {sg(-c)}}}$ goes to 0.")
@tpl("pc_end_exp", 2)
def _(R):
    a, c = nz(R, -6, 7), nz(R, -9, 9); b = R.choice([F(1, 2), F(1, 3), F(3, 4), F(2), F(3), F(5), F(4)]); right = R.random() < .5; grow = (b > 1) == right; bs = str(b) if b.denominator == 1 else rf"\left({fr(b)}\right)"; r = ("\\infty" if a > 0 else "-\\infty") if grow else str(c); o = pick2(str(c), str(a + c), "0", "\\infty", "-\\infty", str(a)); return mc(rf"$f(x) = {co(a, '') if abs(a) != 1 else ('-' if a < 0 else '')}{' ' + chr(92) + 'cdot ' if abs(a) != 1 else ''}{bs}^x {sg(c)}$. What is $\displaystyle\lim_{{x \to {'' if right else '-'}\infty}} f(x)$?", f"${r}$", [f"${z}$" for z in o if z != r], f"${bs}^x$ {'grows without bound' if grow else 'goes to 0'} in this direction." + (f" The factor ${a}$ gives the sign." if grow else f" What is left is ${c}$."))
# ---- 1.4 rational functions ----
@tpl("pc_hole", 2)
def _(R):
    a, b, c = R.sample(range(-6, 7), 3); k = R.choice([1, 1, 2, 3]); v = F(k * (a - b), a - c); P = lambda p, q: f"$({p}, {q if isinstance(q, str) else fr(q)})$"; f = lambda z: "x" if z == 0 else f"(x {sg(-z)})"
    return mc(rf"The graph of $r(x) = \frac{{{co(k, '')}{f(a)}{f(b)}}}{{{f(a)}{f(c)}}}$ has a hole. At which point?".replace("{1(", "{("), P(a, v), pick2(P(a, 0), P(c, v) if v != 0 else None, P(a, F(k)) if v != k else None, P(a, -v) if v else None, P(b, 0)), rf"The common factor ${f(a)}$ gives the hole at $x = {a}$. After cancelling, put $x = {a}$: ${fr(v)}$. At $x = {c}$ there is a vertical asymptote.")
@tpl("pc_va", 1)
def _(R):
    a, b, c = R.sample(range(-7, 8), 3); w = R.random() < .5; k = nz(R, -5, 5); f = lambda z: "x" if z == 0 else f"(x {sg(-z)})"; s = lambda *z: " and ".join(f"$x = {q}$" for q in sorted(z))
    if w: return mc(rf"What are all the vertical asymptotes of the graph of $r(x) = \frac{{{f(a)}}}{{{f(a)}{f(b)}{f(c)}}}$?", s(b, c), [s(a, b, c).replace(" and ", ", ", 1), s(a), s(a, b)], f"${f(a)}$ cancels and leaves a hole at $x = {a}$. The other zeros of the denominator give asymptotes.")
    return mc(rf"What are all the vertical asymptotes of the graph of $r(x) = \frac{{{f(a).strip('()')}}}{{{poly([1, -b - c, b * c])}}}$?", s(b, c), [s(a), s(-b, -c) if {-b, -c} != {b, c} else s(a, b), s(a, c)], f"${poly([1, -b - c, b * c])} = {f(b)}{f(c)}$, and nothing cancels.")
@tpl("pc_rzero", 1)
def _(R):
    a, b, c, e = R.sample(range(-7, 8), 4); f = lambda z: "x" if z == 0 else f"(x {sg(-z)})"; s = lambda *z: " and ".join(f"$x = {q}$" for q in sorted(z)); return mc(rf"What are the zeros of $r(x) = \frac{{{f(a)}{f(b)}{f(e)}}}{{{f(e)}{f(c)}}}$?", s(a, b), [s(c, e), s(a, b, e).replace(" and ", ", ", 1), s(-a, -b) if {-a, -b} != {a, b} else s(c), s(c)], f"The zeros of the numerator count only where the function is defined. At $x = {e}$ there is a hole, not a zero.")
@tpl("pc_rlim", 2)
def _(R):
    a, b = R.sample(range(-6, 7), 2); m = R.choice([1, 1, 2]); k = nz(R, -5, 5); right = R.random() < .5; f = lambda z: "x" if z == 0 else f"(x {sg(-z)})"; sgn = k * (a - b) * (1 if right or m == 2 else -1); r = "\\infty" if sgn > 0 else "-\\infty"; D = f"{f(a)}^2" if m == 2 else ("x" if a == 0 else f"x {sg(-a)}")
    return mc(rf"$r(x) = \frac{{{co(k, '')}{f(b)}}}{{{D}}}$. What is $\displaystyle\lim_{{x \to {a}^{'+' if right else '-'}}} r(x)$?", f"${r}$", [f"${'-' if sgn > 0 else ''}\\infty$", "$0$", f"${k}$"], f"Near $x = {a}$ the numerator is close to ${k * (a - b)}$, and the denominator is a {'positive' if right or m == 2 else 'negative'} number very close to 0.")
@tpl("pc_rbuild", 2)
def _(R):
    a, b = R.sample([z for z in range(-6, 7) if z], 2); k = R.choice([-3, -2, 2, 3, 4]); g = lambda k, p, q: rf"$r(x) = \frac{{{poly([k, -k * p])}}}{{x {sg(-q)}}}$"; return mc(f"The graph of a rational function $r$ has a zero at $x = {a}$, the vertical asymptote $x = {b}$ and the horizontal asymptote $y = {k}$. Which could be $r$?", g(k, a, b), [g(k, b, a), g(1, a, b), g(k, -a, -b), g(k, a, -b)], f"Zero: the numerator is 0 at $x = {a}$. Vertical asymptote: the denominator is 0 at $x = {b}$. Horizontal asymptote: the quotient of the leading coefficients is ${k}$.")
# ---- 2.1 sequences ----
@tpl("pc_seq_lin", 2)
def _(R):
    i, j = R.randint(2, 5), R.randint(6, 11); d = nz(R, -7, 9); a0 = R.randint(-20, 30); A = lambda k: a0 + d * k; g = lambda c, e, s: f"$a_n = {c} {'+' if e > 0 else '-'} {abs(e) if abs(e) > 1 else ''}(n {sg(-s)})$"; return mc(f"In an arithmetic sequence $a_{i} = {A(i)}$ and $a_{{{j}}} = {A(j)}$. Which formula gives $a_n$?".replace("_{6}", "_6").replace("_{7}", "_7").replace("_{8}", "_8").replace("_{9}", "_9"), g(A(i), d, i), [g(A(i), d, -i), g(A(i), -d, i), g(A(j), d, i)], rf"The common difference is $\frac{{{A(j)} - {pr(A(i))}}}{{{j} - {i}}} = {d}$. Starting from $a_{i}$: $a_n = a_{i} + d(n - {i})$.")
@tpl("pc_seq_geo", 2)
def _(R):
    i = R.randint(1, 4); g = R.randint(1, 2); r = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)]); c = R.randint(1, 6) * (1 if isinstance(r, int) else r.denominator ** (g + 1)); k = i + g + 1; gi, gk = F(c), F(c) * r ** (g + 1); rs = str(r) if isinstance(r, int) else rf"\left({fr(r)}\right)"
    f = lambda c, r, s: rf"$g_n = {fr(c)} \cdot {r}^{{n {sg(-s)}}}$"; return mc(f"All terms of a geometric sequence are positive, $g_{i} = {fr(gi)}$ and $g_{k} = {fr(gk)}$. Which formula gives $g_n$?", f(gi, rs, i), [f(gi, rs, k), f(gk, rs, i), f(gi, str(fr(F(gk / gi))) if F(gk / gi).denominator == 1 else rf"\left({fr(F(gk / gi))}\right)", i)], rf"$r^{g + 1} = \frac{{{fr(gk)}}}{{{fr(gi)}}} = {fr(gk / gi)}$, so $r = {fr(F(r))}$. Starting from $g_{i}$: $g_n = g_{i} \cdot r^{{n - {i}}}$.")
@tpl("pc_seq_type", 1)
def _(R):
    a = R.randint(1, 9); d = nz(R, -4, 6); r = R.choice([2, 3, -2, 4]); A = [a + d * i for i in range(5)]; G = [a * r ** i for i in range(5)]; S = [a + i * i for i in range(1, 6)]; w = R.randrange(3); s = [A, G, S][w]; o = ["Arithmetic, because the differences are equal", "Geometric, because the ratios are equal", "Neither: both the differences and the ratios change"]; return fixed(f"What kind of sequence begins with ${', '.join(map(str, s))}$?", o + ["Both arithmetic and geometric"], w, [f"Each term is the previous one {'plus' if d > 0 else 'minus'} {abs(d)}.", f"Each term is the previous one times ${r}$.", f"The differences are ${', '.join(str(b - a) for a, b in zip(S, S[1:]))}$. They change, and so do the ratios."][w])
# ---- 2.2 exponential models ----
@tpl("pc_exp_two", 3)
def _(R):
    a, b = R.randint(2, 9), R.choice([F(2), F(3), F(1, 2), F(3, 2), F(4), F(1, 3)]); p = R.randint(0, 2); q = p + R.randint(1, 3); a = a * (b.denominator ** q); f = lambda z: a * b ** z; bs = lambda b: str(b) if F(b).denominator == 1 else rf"\left({fr(b)}\right)"; g = lambda a, b: rf"$f(x) = {fr(a)} \cdot {bs(b)}^x$"
    if f(p).denominator > 1 or f(q).denominator > 1: return None
    return mc(f"The graph of an exponential function $f(x) = ab^x$ passes through $({p}, {f(p)})$ and $({q}, {f(q)})$. Which function is it?", g(a, b), pick2(g(f(p), b) if p else g(f(q), b), g(a, 1 / b), g(a, f(q) / f(p)) if q - p > 1 else g(a, b + 1), g(a * b, b)), rf"$b^{{{q - p}}} = \frac{{{f(q)}}}{{{f(p)}}} = {fr(f(q) / f(p))}$, so $b = {fr(b)}$. Then $a = {fr(f(p))} : {bs(b)}^{p} = {a}$.".replace("b^{1}", "b"))
@tpl("pc_exp_unit", 2)
def _(R):
    a = R.choice([200, 500, 1000, 1500, 4000, 800]); r = R.choice([2, 3, F(1, 2), F(3, 2), F(3, 4), F(11, 10)]); k = R.choice([3, 4, 5, 6, 8, 10]); w, u = R.choice([("bacteria in a dish", "hours"), ("users of a new app", "weeks"), ("frogs in a pond", "years"), ("grams of a medicine in the blood", "hours")]); rs = str(r) if isinstance(r, int) else dec(r) if r.denominator in (2, 4, 10) else fr(r); g = lambda e: f"$N(t) = {a} \\cdot {rs}^{{{e}}}$"; verb = {2: "doubles", 3: "triples", F(1, 2): "halves"}.get(r, f"is multiplied by {rs}")
    return mc(f"At $t = 0$ there are {a} {w}, and the amount {verb} every {k} {u}. Which function gives the amount after $t$ {u}?", g(f"t/{k}"), [g(f"{k}t"), g("t"), f"$N(t) = {a} + {rs} \\cdot t/{k}$", g(f"t - {k}")], f"After {k} {u} the exponent must be 1, so it is $\\frac{{t}}{{{k}}}$.")
@tpl("pc_exp_same", 2)
def _(R):
    b = R.choice([2, 3, 5]); m, c = R.randint(2, 3), R.randint(1, 3); w = R.randrange(3); e = [(f"{b}^{{{m}x}}", f"({b ** m})^x".replace("(", "").replace(")", ""), [f"{b * m}^x", f"{b}^{m} \\cdot {b}^x", f"{m} \\cdot {b}^x"], f"$({b}^{m})^x = {b ** m}^x$"), (f"{b}^{{x + {c}}}", f"{b ** c} \\cdot {b}^x", [f"{b}^x + {b ** c}", f"{b * c if b * c != b ** c else b + c + 1} \\cdot {b}^x", f"{b ** c * b}^x"], f"${b}^x \\cdot {b}^{c}$".replace("^1$", "$")), (f"{b}^{{-{m}x}}", rf"\left(\frac{{1}}{{{b ** m}}}\right)^x", [f"-{b ** m}^x", f"{b ** m}^x", rf"\left(\frac{{{m}}}{{{b}}}\right)^x"], rf"$\left({b}^{{-{m}}}\right)^x$")][w]; k = R.randint(1, 9)
    return mc(f"Which expression is equal to ${'' if k == 1 else str(k) + chr(92) + 'cdot '}{e[0]}$ for all $x$?", f"${'' if k == 1 else str(k) + chr(92) + 'cdot '}{e[1]}$" if w != 1 or k == 1 else f"${k * b ** c} \\cdot {b}^x$", [f"${'' if k == 1 else str(k) + chr(92) + 'cdot '}{z}$" for z in e[2]], f"Use the rules for powers: {e[3]}.")
@tpl("pc_exp_pct", 1)
def _(R):
    a = R.randint(2, 90) * 10; p = R.choice([2, 3, 5, 7, 8, 12, 15, 20, 25, 30, 40, 4, 6, 35]); up_ = R.random() < .5; b = 1 + F(p if up_ else -p, 100); g = lambda u, p: f"It {'increases' if u else 'decreases'} by {dec(F(p))}% each year"; return mc(f"The value of a collection, in dollars, after $t$ years is $V(t) = {a}({dec(b)})^t$. How does the value change?", g(up_, p), pick2(g(not up_, p), g(up_, F(100) * b) if True else None, g(not up_, 100 - p) if p != 50 else None, f"It {'increases' if up_ else 'decreases'} by {p} dollars each year"), f"The base is ${dec(b)} = 1 {'+' if up_ else '-'} {dec(F(p, 100))}$: a {'growth' if up_ else 'loss'} of {p}% per year.")
# ---- 2.3 logarithms ----
@tpl("pc_log_expand", 1)
def _(R):
    b = R.choice(["_2", "_3", "_5", "_{10}", None]); L = lambda z: rf"\ln {z}" if b is None else rf"\log{b} {z}"; m, k = R.randint(2, 5), R.randint(2, 4); w = R.randrange(3); e, r, W = [(f"(x^{m}y)", f"{m}{L('x')} + {L('y')}", [f"{m}({L('x')} + {L('y')})", f"{m}{L('x')} \\cdot {L('y')}", f"{L('x')} + {m}{L('y')}"]), (rf"\frac{{x^{m}}}{{y^{k}}}", f"{m}{L('x')} - {k}{L('y')}", [rf"\frac{{{m}{L('x')}}}{{{k}{L('y')}}}", f"{m}{L('x')} + {k}{L('y')}", f"{m * k}({L('x')} - {L('y')})"]), (rf"\left(y\sqrt{{x}}\right)", rf"{L('y')} + \frac{{1}}{{2}}{L('x')}", [rf"\frac{{1}}{{2}}({L('y')} + {L('x')})", rf"\frac{{1}}{{2}}{L('y')} \cdot {L('x')}", rf"{L('y')} + 2{L('x')}"])][w]
    return mc(f"For $x > 0$ and $y > 0$, which expression is equal to ${L(e)}$?", f"${r}$", [f"${z}$" for z in W], "A product becomes a sum, a quotient becomes a difference, and an exponent comes to the front.")
@tpl("pc_log_dom", 2)
def _(R):
    a, b = nz(R, -5, 5), nz(R, -12, 12); c = R.randint(2, 9); v = F(-b, a); s = ">" if a > 0 else "<"; return mc(rf"What is the domain of $f(x) = \log_{c} ({poly([a, b])})$?", f"$x {s} {fr(v)}$", pick2(f"$x {'<' if s == '>' else '>'} {fr(v)}$", f"$x {chr(92)}{'ge' if s == '>' else 'le'} {fr(v)}$", "$x > 0$", f"$x {s} {fr(-v)}$"), f"The argument must be positive: ${poly([a, b])} > 0$." + (" Dividing by a negative number turns the sign." if a < 0 else ""))
@tpl("pc_exp_log", 2)
def _(R):
    a, b, k = R.randint(2, 7), R.choice([2, 3, 5, 7, 10, "e"]), R.randint(2, 6); c = R.choice([z for z in (3, 5, 6, 7, 11, 12, 13, 15) if z != b and z % (b if b != "e" else 99)]); r = a * c; L = lambda z: rf"\ln {z}" if b == "e" else rf"\log_{{{b}}} {z}" if b == 10 else rf"\log_{b} {z}"; w = R.random() < .5
    if w: return mc(rf"What is the solution of ${a} \cdot {b}^{{{k}x}} = {r}$?", rf"$x = \frac{{{L(c)}}}{{{k}}}$", [rf"$x = {k}{L(c)}$", rf"$x = \frac{{{L(r)}}}{{{a * k}}}$", rf"$x = {L(fr(F(c, k)))}$"], f"Divide by {a}: ${b}^{{{k}x}} = {c}$. Take the logarithm: ${k}x = {L(c)}$.")
    return mc(rf"What is the solution of ${b}^{{x - {k}}} + {a} = {c + a}$?", rf"$x = {L(c)} + {k}$", [rf"$x = {L(c)} - {k}$", rf"$x = {L(c + k)}$", rf"$x = {L(c + a)} + {k}$"], f"Subtract {a}: ${b}^{{x - {k}}} = {c}$, so $x - {k} = {L(c)}$.")
@tpl("pc_log_cond", 2)
def _(R):
    b = R.choice([2, 3, 5, 7]); m, k = R.randint(2, 4), R.randint(2, 3); L = rf"\log_{b}"; p, q = R.sample([2, 3, 5, 7], 2); v = F(p ** m, q ** k); s = lambda z: rf"${L} {fr(z)}$"; return mc(rf"Which is equal to ${m}{L} {p} - {k}{L} {q}$?", s(v), pick2(s(F(p * m, q * k)), s(F(p ** m * q ** k)), rf"${L} {fr(F(p ** m - q ** k))}$" if p ** m > q ** k else s(1 / v), s(F(p, q) ** (m * k))), rf"${L} {p ** m} - {L} {q ** k} = {L} {fr(v)}$.")
# ---- 2.4 inverse functions ----
@tpl("pc_inv_tab", 1)
def _(R):
    xs = sorted(R.sample(range(-5, 8), 5)); ys = R.sample(range(-9, 12), 5); ys.sort(reverse=R.random() < .5); i = R.randrange(5); w = R.random() < .6; ok = [j for j in range(5) if ys[j] in xs]
    if w: return Q("The table gives values of a one-to-one function $f$." + tab("x", xs, "f(x)", ys) + f"What is $f^{{-1}}({ys[i]})$?", F(xs[i]), rep(F(xs[i]), F(ys[xs.index(ys[i])]) if ys[i] in xs else F(-xs[i]), F(1, ys[i]) if abs(ys[i]) > 1 else None, F(-ys[i])) + [F(z) for z in xs if z != xs[i]], f"$f({xs[i]}) = {ys[i]}$, so $f^{{-1}}({ys[i]}) = {xs[i]}$.")
    if not ok: return None
    j = R.choice(ok); v = ys[xs.index(ys[j])]; return Q("The table gives values of a function $f$." + tab("x", xs, "f(x)", ys) + f"What is $f(f({xs[j]}))$?", F(v), rep(F(v), F(ys[j]), F(ys[j] ** 2), F(2 * ys[j]), F(xs[j])) + [F(z) for z in ys], f"$f({xs[j]}) = {ys[j]}$, and $f({ys[j]}) = {v}$.")
@tpl("pc_inv_exp", 2)
def _(R):
    a, b, c = R.randint(2, 7), R.choice([2, 3, 5, 10, 7]), nz(R, -9, 9); w = R.random() < .5; lb = rf"\log_{{{b}}}" if b == 10 else rf"\log_{b}"; s = lambda z: f"$f^{{-1}}(x) = {z}$"
    if w: return mc(rf"What is the inverse of $f(x) = {a} \cdot {b}^x {sg(c)}$?", s(rf"{lb} \left(\frac{{x {sg(-c)}}}{{{a}}}\right)"), [s(rf"{lb} \left(\frac{{x}}{{{a}}}\right) {sg(-c)}"), s(rf"\frac{{{lb} (x {sg(-c)})}}{{{a}}}"), s(rf"{lb} \left(\frac{{x {sg(c)}}}{{{a}}}\right)")], f"Solve $y = {a} \\cdot {b}^x {sg(c)}$ for $x$: first move ${c}$, then divide by {a}, then take the logarithm.")
    return mc(rf"What is the inverse of $f(x) = {lb} (x {sg(c)}) + {a}$?", s(f"{b}^{{x - {a}}} {sg(-c)}"), [s(f"{b}^{{x {sg(-c)}}} - {a}"), s(f"{b}^{{x - {a}}} {sg(c)}"), s(f"{b}^{{x + {a}}} {sg(-c)}")], f"$y - {a} = {lb} (x {sg(c)})$, so $x {sg(c)} = {b}^{{y - {a}}}$.")
@tpl("pc_inv_pt", 1)
def _(R):
    a, b = R.sample(range(-9, 10), 2); P = lambda p, q: f"$({p}, {q})$"; s = nz(R, -4, 4); w = R.random() < .5
    if a == -b: return None
    if w: return mc(f"The point $({a}, {b})$ lies on the graph of a one-to-one function $f$. Which point must lie on the graph of $f^{{-1}}$?", P(b, a), pick2(P(-a, b), P(a, -b), P(-b, -a), P(-a, -b)), "The inverse function swaps the input and the output. Its graph is the mirror image in the line $y = x$.")
    return mc(f"The point $({a}, {b})$ lies on the graph of a one-to-one function $f$, and $g(x) = f(x) {sg(s)}$. Which point must lie on the graph of $g^{{-1}}$?", P(b + s, a), pick2(P(a, b + s), P(b, a + s), P(b - s, a), P(a + s, b)), f"$g({a}) = {b} {sg(s)} = {b + s}$, so $g^{{-1}}({b + s}) = {a}$.")
@tpl("pc_inv_dom", 3)
def _(R):
    h, k = nz(R, -6, 6), nz(R, -7, 7); w = R.random() < .5; s = lambda z, d: f"$f^{{-1}}(x) = {z}$ for $x \\ge {d}$"; rt = lambda a: rf"\sqrt{{x {sg(a)}}}"; r = f"{h} {'+' if w else '-'} {rt(-k)}"
    return mc(f"$f(x) = (x {sg(-h)})^2 {sg(k)}$ for $x {chr(92) + 'ge' if w else chr(92) + 'le'} {h}$. What is $f^{{-1}}$?", s(r, k), [s(f"{h} {'-' if w else '+'} {rt(-k)}", k), s(r, h), s(f"{-h} {'+' if w else '-'} {rt(-k)}", k)], f"$y {sg(-k)} = (x {sg(-h)})^2$. Because $x {chr(92) + 'ge' if w else chr(92) + 'le'} {h}$, take the {'positive' if w else 'negative'} root. The domain of the inverse is the range of $f$: all numbers from ${k}$ up.")
@tpl("pc_comp_find", 2)
def _(R):
    a, b, c, e = nz(R, -5, 6), nz(R, -7, 7), R.randint(2, 4), nz(R, -6, 6); g = poly([a, b]); w = R.random() < .5; f = f"x^{c} {sg(e)}"; r = f"({g})^{c} {sg(e)}"; r2 = poly([a] + [0] * (c - 1) + [a * e + b]); return mc(f"$f(x) = {f}$ and $g(x) = {g}$. Which expression is ${'f(g(x))' if w else 'g(f(x))'}$?", f"${r if w else r2}$", [f"${z}$" for z in pick2(r2 if w else r, f"({g})(x^{c} {sg(e)})", poly([a] + [0] * (c - 1) + [b + e]) if b + e != a * e + b else None, f"({g})^{c}")], f"Put the whole inner function {'$g(x)$' if w else '$f(x)$'} in place of $x$ in the outer one.")
# ---- 2.5 semi-log plots ----
@tpl("pc_semi_model", 2)
def _(R):
    a, k = R.randint(0, 3), R.choice([1, 2, 3, F(1, 2)]); m = k; f = lambda p, q: rf"$y = {p} \cdot {q}^x$"; pb = lambda k: str(10 ** k) if isinstance(k, int) else r"\left(\sqrt{10}\right)"; g = f"{fr(F(m)) if m != 1 else ''}x" + (f" + {a}" if a else "")
    return mc(rf"The data points $(x, y)$ are plotted with $\log_{{10}} y$ on the vertical axis, and they lie on the line $\log_{{10}} y = {g}$. Which model fits the data?", f(10 ** a, pb(m)) if a else f"$y = {pb(m)}^x$", pick2(f(a, fr(F(m))) if a else f"$y = {fr(F(m)) if m != 1 else 10}x$", f(pb(m), 10 ** a) if a else f"$y = x^{{{fr(F(m))}}}$", f"$y = {g}$", f(10 ** (a + 1), pb(m))), rf"$y = 10^{{{g}}}$" + (rf" $= 10^{a} \cdot (10^{{{fr(F(m))}}})^x$." if a else rf" $= (10^{{{fr(F(m))}}})^x$."))
@tpl("pc_semi_which", 1)
def _(R):
    a = R.randint(2, 6); b = R.choice([2, 3, 4, 5]); d = R.randint(2, 9); xs = [1, 2, 3, 4]; E = [a * b ** i for i in range(4)]; L = [a + d * i for i in range(4)]; S = [a * i * i + d for i in xs]; C = [i ** 3 + d for i in xs]; s = lambda v: ", ".join(f"$({p}, {q})$" for p, q in zip(xs, v)); return mc("A semi-log plot has an ordinary horizontal axis and a logarithmic vertical axis. Which data set forms a straight line on it?", s(E), [s(L), s(S), s(C)], f"On a semi-log plot exponential data look linear. Here each value is the previous one times {b}.")
@tpl("pc_semi_slope", 2)
def _(R):
    a, b = R.randint(2, 90), R.choice([2, 3, 5, 7, 1.5, 0.5, 1.2, 0.8]); w = R.randrange(2); L = r"\log_{10} "; s = lambda z: f"${z}$"; bs = f"{b:g}"; return mc(rf"$y = {a} \cdot {bs}^x$. On a plot of $\log_{{10}} y$ against $x$, the points lie on a line. What is {'its slope' if w else 'its vertical intercept'}?", s(L + (bs if w else str(a))), [s(L + (str(a) if w else bs)), s(bs if w else str(a)), s(rf"{a}{L}{bs}" if w else f"{bs}{L}{a}")], rf"$\log_{{10}} y = \log_{{10}} {a} + x \log_{{10}} {bs}$. This is a line with slope $\log_{{10}} {bs}$ and intercept $\log_{{10}} {a}$.")
@tpl("pc_semi_scale", 1)
def _(R):
    k = R.randint(0, 3); w = R.randrange(3); a = R.choice([2, 3, 4, 5]); m = R.choice([2, 3])
    if w == 0: p, q = 10 ** k, 10 ** (k + 1); r = R.choice([j for j in range(0, 5) if j != k]); return mc(f"On a logarithmic axis (base 10), the distance from {p} to {q} is the same as the distance from", f"{10 ** r} to {10 ** (r + 1)}", [f"{10 ** r} to {10 ** r + q - p}", f"{q} to {2 * q - p}", f"{10 ** r} to {10 ** (r + 2)}"], "Equal distances on a logarithmic axis mean equal **ratios**. Here the ratio is 10.")
    if w == 1: p = R.randint(1, 9) * 10 ** R.randint(0, 2); return mc(f"On a logarithmic axis, which distance is equal to the distance from {p} to {p * a}?", f"From {p * 10} to {p * 10 * a}", [f"From {p * 10} to {p * 10 + p * a - p}", f"From {p * a} to {p * a + p * a - p}", f"From {p * 10} to {p * 10 * (a + 1)}"], f"The ratio is {a} in both cases.")
    return mc(f"On a semi-log plot (base 10 on the vertical axis), a point moves up by {m} units of $\\log_{{10}} y$. How does $y$ change?", f"It is multiplied by {10 ** m}", [f"It increases by {m}", f"It is multiplied by {m}", f"It is multiplied by {10 * m}"], f"$\\log_{{10}} y$ grows by {m}, so $y$ is multiplied by $10^{m}$.")
@tpl("pc_semi_two", 3)
def _(R):
    p, q = R.randint(0, 3), R.randint(1, 3); k = R.randint(1, 2); xa, xb = p, p + q; A = R.randint(0, 2); la, lb = A + k * xa, A + k * xb; v = 10 ** A; x3 = xb + 1; r = 10 ** (A + k * x3)
    return mc(rf"Exponential data are shown on a plot of $\log_{{10}} y$ against $x$. The line passes through $({xa}, {la})$ and $({xb}, {lb})$. What is $y$ at $x = {x3}$?", f"$10^{{{A + k * x3}}}$", [f"${A + k * x3}$", f"$10^{{{A + k * x3 + 1}}}$", f"$10^{{{lb}}}$"], rf"The slope is ${k}$, so at $x = {x3}$ the line has the height ${A + k * x3}$. This is $\log_{{10}} y$, so $y = 10^{{{A + k * x3}}}$.")
# ---- 3.1 sine and cosine ----
ANG = [(k, m) for m in (6, 4, 3) for k in range(1, 2 * m) if math.gcd(k, m) == 1]
@tpl("pc_unit_pt", 1)
def _(R):
    r = R.choice([1, 2, 4, 6, 8, 10]); k, m = R.choice(ANG); c, s = r * sv("cos", k, m), r * sv("sin", k, m); P = lambda a, b: f"$({tx(a)}, {tx(b)})$"; return mc(rf"A circle with radius {r} is centered at the origin. The terminal ray of the angle ${ang(k, m)}$ in standard position meets the circle at which point?", P(c, s), pick2(P(s, c) if s != c else None, P(-c, s), P(c, -s), P(-c, -s)), rf"$\left({'' if r == 1 else r}\cos {ang(k, m)}, {'' if r == 1 else r}\sin {ang(k, m)}\right)$ with $\cos {ang(k, m)} = {tx(c / r)}$ and $\sin {ang(k, m)} = {tx(s / r)}$.")
@tpl("pc_quadr", 1)
def _(R):
    f, g = R.sample(["sin", "cos", "tan"], 2); q = R.randint(1, 4); S = {"sin": (1, 1, -1, -1), "cos": (1, -1, -1, 1), "tan": (1, -1, 1, -1)}; N = ["I", "II", "III", "IV"]; z = lambda f: rf"$\{f}\theta {'>' if S[f][q - 1] > 0 else '<'} 0$"; return fixed(f"{z(f)} and {z(g)}. In which quadrant is the terminal ray of $\\theta$?", N, q - 1, "Sine has the sign of $y$, cosine has the sign of $x$, and tangent is their quotient.", key=f + g + str(q)) if R.random() < .5 else (lambda k, m: mc(rf"In which quadrant is the terminal ray of the angle ${ang(k, m)}$?", N[int(2 * (k / m % 2))], [z for z in N if z != N[int(2 * (k / m % 2))]], rf"${ang(k, m)}$ " + (f"is the same direction as ${ang(k % (2 * m), m)}$, which lies" if not 0 < k < 2 * m else "lies") + f" between ${ang(int(2 * (k / m % 2)), 2)}$ and ${ang(int(2 * (k / m % 2)) + 1, 2)}$."))(*(lambda m: (R.choice([k for k in range(-3 * m, 5 * m) if k % m and (2 * k) % m and math.gcd(k, m) == 1]), m))(R.choice([5, 6, 7, 9, 3, 4, 8])))
@tpl("pc_same", 2)
def _(R):
    f = R.choice(["sin", "cos"]); m = R.choice([5, 7, 9, 8, 10, 12]); k = R.choice([j for j in range(1, m) if math.gcd(j, m) == 1 and 2 * j != m]); r = (m - k, m) if f == "sin" else (2 * m - k, m); o = [(m + k, m), (m - k, m) if f == "cos" else (2 * m - k, m), (k + 2 * m + 1, m)]; neg = R.random() < .4; r2 = (m + k, m) if f == "sin" else (m - k, m); g = lambda z: rf"$\{f} {ang(*z)}$"
    val = lambda z: getattr(math, f)(z[0] * math.pi / z[1]); T = r2 if neg else r; tgt = -val((k, m)) if neg else val((k, m)); assert abs(val(T) - tgt) < 1e-9; W = [z for z in {r, r2, (m + k, m), (m - k, m), (2 * m - k, m), (2 * k, m), (k + 1, m)} if abs(val(z) - tgt) > 1e-9]; W.sort(); R.shuffle(W)
    return mc(rf"Which value is equal to ${'-' if neg else ''}\{f} {ang(k, m)}$?", g(T), [g(z) for z in W[:3]], ("On the unit circle the angles $\\theta$ and $\\pi - \\theta$ have the same sine, and $\\pi + \\theta$ has the opposite one." if f == "sin" else "On the unit circle the angles $\\theta$ and $2\\pi - \\theta$ have the same cosine, and $\\pi - \\theta$ has the opposite one."))
@tpl("pc_sin_beh", 2)
def _(R):
    f = R.choice(["sin", "cos"]); q = R.randint(0, 3); B = {"sin": [("increasing", "down"), ("decreasing", "down"), ("decreasing", "up"), ("increasing", "up")], "cos": [("decreasing", "down"), ("decreasing", "up"), ("increasing", "up"), ("increasing", "down")]}[f]; a = R.choice([1, 2, 3, 5, -1, -2, -4]); c = R.randint(-5, 5); i, k = B[q]; fl = {"increasing": "decreasing", "decreasing": "increasing", "up": "down", "down": "up"}; i, k = (i, k) if a > 0 else (fl[i], fl[k]); s = lambda i, k: f"{i.capitalize()} and concave {k}"; n0 = R.choice([0, 1]); return mc(rf"How does $f(\theta) = {co(a, '')}\{f}\theta{' ' + sg(c) if c else ''}$ behave on the interval ${ang(q + 4 * n0, 2)} < \theta < {ang(q + 1 + 4 * n0, 2)}$?", s(i, k), [s(p, r) for p in ("increasing", "decreasing") for r in ("up", "down") if (p, r) != (i, k)], f"Draw one period of the graph." + (" The negative factor turns it over." if a < 0 else "") + (" The interval is one full period to the right of the first one." if n0 else "") + " A curve is concave down above its midline and concave up below it.")
# ---- 3.2 sinusoidal models ----
@tpl("pc_sin_amp", 1)
def _(R):
    a, b, c = R.choice([-9, -7, -5, -4, -3, -2, 2, 3, 4, 5, 6, 8]), R.choice([2, 3, 4, 5, 6, F(1, 2), F(1, 3), F(1, 4)]), nz(R, -9, 9); tr = R.choice(["sin", "cos"]); w = R.randrange(4); bt = f"{b}x" if isinstance(b, int) else rf"\frac{{x}}{{{b.denominator}}}"; s = rf"$f(x) = {a}\{tr} {bt} {sg(c)}$"; per = F(2) / b
    if w == 0: return Q(f"What is the amplitude of {s}?", abs(a), rep(abs(a), -abs(a), abs(c), 2 * abs(a), abs(a) + abs(c)), "The amplitude is the absolute value of the factor in front.")
    if w == 1: return mc(f"What is the period of {s}?", f"${ang(per.numerator, per.denominator)}$", pick2(f"${ang(F(b).numerator, F(b).denominator)}$" if F(b) != per else None, f"${ang((per / 2).numerator, (per / 2).denominator)}$", "$2\\pi$", f"${ang((per * 2).numerator, (per * 2).denominator)}$"), rf"The period is $\frac{{2\pi}}{{b}}$ with $b = {fr(F(b))}$.")
    if w == 2: return Q(f"What is the maximum value of {s}?", c + abs(a), rep(c + abs(a), c - abs(a), abs(a), c, a - c), f"The midline is $y = {c}$ and the amplitude is {abs(a)}.")
    return mc(f"What is the midline of the graph of {s}?", f"$y = {c}$", pick2(f"$y = {abs(a)}$", "$y = 0$", f"$y = {-c}$", f"$x = {c}$"), "The midline is the constant that is added to the sine or cosine.")
@tpl("pc_sin_eq", 2)
def _(R):
    a, k = R.randint(1, 8), R.randint(-6, 9); per = R.choice([F(1), F(2), F(1, 2), F(4), F(2, 3), F(8)]); b = F(2) / per; x0 = F(0); tr = R.choice(["max", "mid"]); x1 = per / 2 if tr == "max" else per / 4; A = k + a; B = k - a if tr == "max" else A; bt = lambda b: "x" if b == 1 else f"{b}x" if b.denominator == 1 else rf"\frac{{{'' if b.numerator == 1 else b.numerator}x}}{{{b.denominator}}}"; ks = f" {sg(k)}" if k else ""; f = lambda a, t_, b, k: rf"$f(x) = {co(a, '')}\{t_} {bt(b)}{' ' + sg(k) if k else ''}$"; r = f(a, "cos" if tr == "max" else "sin", b, k); P = lambda z: ang(z.numerator, z.denominator)
    head = f"The graph of a sinusoidal function has a maximum at $(0, {A})$, and its next minimum is at $({P(x1)}, {k - a})$." if tr == "max" else f"The graph of a sinusoidal function crosses its midline at $(0, {k})$ while increasing, and its next maximum is at $({P(x1)}, {A})$."
    return mc(head + " Which function is it?", r, pick2(f(a, "sin" if tr == "max" else "cos", b, k), f(a, "cos" if tr == "max" else "sin", b * 2 if b != 2 else F(1), k), f(2 * a, "cos" if tr == "max" else "sin", b, k), f(a, "cos" if tr == "max" else "sin", b, k + 1)), f"Midline $y = {k}$, amplitude {a}. From one point to the other is {'half' if tr == 'max' else 'a quarter of'} a period, so the period is ${P(per)}$ and $b = {fr(b)}$.")
CTX = [("The depth of the water in a harbor", "meters", "hours", 2, 9, 12), ("The height of a seat on a Ferris wheel", "meters", "minutes", 2, 42, 8), ("The temperature in a greenhouse", "degrees Celsius", "hours", 14, 30, 24), ("The number of hours of daylight in a town", "hours", "months", 7, 17, 12), ("The height of a buoy on the waves", "meters", "seconds", 1, 5, 6), ("The height of a toy on a spring", "centimeters", "seconds", 10, 50, 4)]
@tpl("pc_sin_ctx", 2)
def _(R):
    nm, u, tm, lo0, hi0, per = R.choice(CTX); sh = R.randint(0, 2); lo, hi = lo0 + sh, hi0 + sh + 2 * R.randint(0, 2); hi += (hi - lo) % 2; a, k = (hi - lo) // 2, (hi + lo) // 2; per = per if per in (12, 24) else R.choice([per, per * 2, per // 2 if per > 7 else per + 2]); mx = R.random() < .5; b = F(2, per); s = "" if mx else "-"; bt = f"{ang(b.numerator, b.denominator)}t"; f = lambda s, a, b, k: rf"$h(t) = {s}{a}\cos\left({b}t\right) + {k}$"
    return mc(f"{nm} changes like a sinusoidal function between {lo} and {hi} {u}. At $t = 0$ it is at its {'highest' if mx else 'lowest'} value, and it reaches the next {'highest' if mx else 'lowest'} value after {per} {tm}. Which function is the model?", f(s, a, ang(b.numerator, b.denominator), k), [f("-" if mx else "", a, ang(b.numerator, b.denominator), k), f(s, a, str(per), k), f(s, hi - lo, ang(b.numerator, b.denominator), lo) if hi - lo != a else f(s, a, ang(1, per), k)], rf"Midline $\frac{{{lo} + {hi}}}{{2}} = {k}$, amplitude $\frac{{{hi} - {lo}}}{{2}} = {a}$, $b = \frac{{2\pi}}{{{per}}} = {ang(b.numerator, b.denominator)}$. A start at the {'top is $+$cosine' if mx else 'bottom is $-$cosine'}.")
@tpl("pc_sin_phase", 2)
def _(R):
    b = R.choice([1, 2, 3, 4]); m = R.choice([2, 3, 4, 6]); s = R.choice([1, -1]); c = F(b, m); tr = R.choice(["sin", "cos"]); a = R.randint(2, 7); g = lambda v, d: f"${ang(abs(v).numerator, abs(v).denominator)}$ units to the {d}"; v = F(1, m); D = "right" if s < 0 else "left"; O = "left" if s < 0 else "right"; cs = ang(c.numerator, c.denominator); return mc(rf"The graph of $y = {a}\{tr}\left({b if b > 1 else ''}x {'+' if s > 0 else '-'} {cs}\right)$ is the graph of $y = {a}\{tr} {b if b > 1 else ''}x$ shifted", g(v, D), pick2(g(v, O), g(c, D) if b > 1 else g(v * 2, D), g(c, O) if b > 1 else g(v * 2, O)), (f"Take out the factor: ${b}\\left(x {'+' if s > 0 else '-'} {ang(1, m)}\\right)$. " if b > 1 else "") + f"Then $x {'+' if s > 0 else '-'} {ang(1, m)}$ means a shift to the {D}.")
@tpl("pc_sin_graph", 1)
def _(R):
    a, k = R.randint(1, 3), R.randint(-1, 2); b = R.choice([F(1, 2), F(1), F(2)]); tr = R.choice(["sin", "cos"]); s = R.choice([1, -1]); per = 2 / b; f = lambda z: k + s * a * getattr(math, tr)(float(b) * z); pts = [(round(-6.4 + .1 * i, 2), round(f(-6.4 + .1 * i), 3)) for i in range(129)]; g = plot((-7, 7), (-5, 6), [pts], [], []); bt = lambda b: "x" if b == 1 else f"{b}x" if b.denominator == 1 else r"\frac{x}{2}"; h = lambda s, a, t_, b, k: rf"$f(x) = {'-' if s < 0 else ''}{co(a, '')}\{t_} {bt(b)}{' ' + sg(k) if k else ''}$"; r = h(s, a, tr, b, k)
    return mc("Which function has this graph?", r, pick2(h(-s, a, tr, b, k), h(s, a, "cos" if tr == "sin" else "sin", b, k), h(s, a, tr, {F(1, 2): F(1), F(1): F(2), F(2): F(1)}[b], k)), f"The midline is $y = {k}$, the amplitude is {a}, and one period is about {dec(F(round(float(per) * math.pi * 100), 100))} units long. At $x = 0$ the graph is {'on its midline and goes ' + ('up' if s > 0 else 'down') if tr == 'sin' else 'at its ' + ('top' if s > 0 else 'bottom')}.", g=g, key=r)
# ---- 3.3 tangent and reciprocal functions ----
@tpl("pc_tan_val", 1)
def _(R):
    f = R.choice(["tan", "sec", "csc", "cot"]); k, m = R.choice([z for z in ANG + [(0, 1), (1, 1)]]); sn, cs = sv("sin", k, m), sv("cos", k, m)
    if (f in ("tan", "sec") and cs == 0) or (f in ("csc", "cot") and sn == 0): return None
    v = sp.radsimp({"tan": sn / cs, "sec": 1 / cs, "csc": 1 / sn, "cot": cs / sn}[f]); o = [-v, sp.radsimp(1 / v) if v != 0 else 1, sn, cs, 2 * v if v else 2]; return Q(rf"What is $\{f} {ang(k, m)}$?", v, [z for z in o if z != v], {"tan": r"$\tan\theta = \frac{\sin\theta}{\cos\theta}$", "sec": r"$\sec\theta = \frac{1}{\cos\theta}$", "csc": r"$\csc\theta = \frac{1}{\sin\theta}$", "cot": r"$\cot\theta = \frac{\cos\theta}{\sin\theta}$"}[f] + rf", and $\sin {ang(k, m)} = {tx(sn)}$, $\cos {ang(k, m)} = {tx(cs)}$.")
@tpl("pc_tan_per", 1)
def _(R):
    a, b, c = nz(R, -6, 7), R.choice([2, 3, 4, 5, 6, F(1, 2), F(1, 3), F(1, 4)]), R.randint(-8, 8); f = R.choice(["tan", "tan", "cot", "sec", "csc"]); per = (F(1) if f in ("tan", "cot") else F(2)) / b; bt = f"{b}x" if isinstance(b, int) else rf"\frac{{x}}{{{b.denominator}}}"; P = lambda z: f"${ang(z.numerator, z.denominator)}$"; return mc(rf"What is the period of $f(x) = {co(a, '')}\{f} {bt}{' ' + sg(c) if c else ''}$?", P(per), pick2(P(per * 2), P(per / 2), P(F(b)) if F(b) != per and F(b) != per * 2 and F(b) != per / 2 else None, P(per * 4)), ("Tangent and cotangent have the period $\\pi$" if f in ("tan", "cot") else "Secant and cosecant have the period $2\\pi$, like cosine and sine") + f". Divide by ${fr(F(b))}$.")
@tpl("pc_tan_asym", 2)
def _(R):
    b = R.choice([1, 2, 3, 4, F(1, 2), F(1, 3)]); f = R.choice(["tan", "cot", "sec", "csc"]); bt = "x" if b == 1 else f"{b}x" if isinstance(b, int) else rf"\frac{{x}}{{{b.denominator}}}"; a = R.randint(1, 6); P = lambda z: f"$x = {ang(z.numerator, z.denominator)}$"; j = R.randint(0, 2); half = f in ("tan", "sec"); v = (F(2 * j + 1, 2) if half else F(j + 1)) / b; W = [(F(j + 1) if half else F(2 * j + 1, 2)) / b, v * 2 if (v * 2 * b * 2) % 2 == (0 if half else 1) else v / 2 if half else None, v / 3 if half and j != 1 else v / 4]; isA = lambda z: ((z * b * 2).denominator == 1 and (z * b * 2) % 2 == (1 if half else 0)); W = [z for z in W if z is not None and not isA(z)] + [z for z in (v / 4, v * F(5, 4), v * F(3, 8)) if not isA(z)]
    return mc(rf"Which line is a vertical asymptote of the graph of $y = {co(a, '')}\{f} {bt}$?", P(v), [P(z) for z in dict.fromkeys(W)][:3], f"The function is not defined where ${'\\cos' if half else '\\sin'} {bt} = 0$: ${bt} = {ang(v.numerator * F(b).numerator, v.denominator * F(b).denominator)}$ gives {P(v)}.")
@tpl("pc_sec_rng", 2)
def _(R):
    a, c = R.randint(1, 7), R.randint(-8, 8); f = R.choice(["sec", "csc"]); b = R.randint(1, 5); s = lambda p, q: rf"$y \le {p}$ or $y \ge {q}$"; return mc(rf"What is the range of $y = {co(a, '')}\{f} {b if b > 1 else ''}x{' ' + sg(c) if c else ''}$?", s(c - a, c + a), pick2(rf"${c - a} \le y \le {c + a}$", s(-a, a) if c else s(-a - 1, a + 1), "All real numbers"), rf"$\{f} u$ is at most $-1$ or at least $1$, because it is the reciprocal of a number between $-1$ and $1$. Multiply by {a} and add ${c}$.")
@tpl("pc_ident", 2)
def _(R):
    O = [(r"\sin\theta\cot\theta", r"\cos\theta"), (r"\cos\theta\tan\theta", r"\sin\theta"), (r"\sec^2\theta - \tan^2\theta", "1"), (r"\csc^2\theta - \cot^2\theta", "1"), (r"\frac{\sin\theta}{\tan\theta}", r"\cos\theta"), (r"\tan\theta\csc\theta", r"\sec\theta"), (r"\cot\theta\sec\theta", r"\csc\theta"), (r"(\sec\theta - 1)(\sec\theta + 1)", r"\tan^2\theta"), (r"(1 - \cos\theta)(1 + \cos\theta)", r"\sin^2\theta"), (r"\sec\theta - \sin\theta\tan\theta", r"\cos\theta"), (r"\csc\theta - \cos\theta\cot\theta", r"\sin\theta"), (r"\frac{1 - \sin^2\theta}{\cos\theta}", r"\cos\theta"), (r"\frac{\sec\theta}{\csc\theta}", r"\tan\theta"), (r"\frac{1 + \tan^2\theta}{\tan\theta}", r"\sec\theta\csc\theta"), (r"(\sin\theta + \cos\theta)^2 - 1", r"2\sin\theta\cos\theta")]; e, r = R.choice(O); k = R.randint(1, 9); al = [r"\cos\theta", r"\sin\theta", "1", r"\sec\theta", r"\csc\theta", r"\tan^2\theta", r"\sin^2\theta", r"\tan\theta", r"\cot\theta", r"\sec\theta\csc\theta", r"2\sin\theta\cos\theta"]; W = R.sample([z for z in al if z != r], 3); m = lambda z: f"${z if k == 1 else str(k) if z == '1' else str(2 * k) + z[1:] if z[0] == '2' else str(k) + z}$"; v = str.maketrans({}); return mc(f"For all $\\theta$ for which it is defined, ${e if k == 1 else str(k) + (chr(92) + 'left(' + e + chr(92) + 'right)' if (' - ' in e or ' + ' in e) and not e.startswith(('(', chr(92) + 'frac')) else e)}$ is equal to", m(r), [m(z) for z in W], r"Write everything with sine and cosine and use $\sin^2\theta + \cos^2\theta = 1$.", key=e + str(k))
# ---- 3.4 trig equations ----
@tpl("pc_arcs", 1)
def _(R):
    f = R.choice(["arcsin", "arccos", "arctan"]); k, m = R.choice({"arcsin": [(-1, 2), (-1, 3), (-1, 4), (-1, 6), (0, 1), (1, 6), (1, 4), (1, 3), (1, 2)], "arccos": [(0, 1), (1, 6), (1, 4), (1, 3), (1, 2), (2, 3), (3, 4), (5, 6), (1, 1)], "arctan": [(-1, 3), (-1, 4), (-1, 6), (0, 1), (1, 6), (1, 4), (1, 3)]}[f]); v = sp.radsimp(sv(f[3:], k, m)); P = lambda a, b: f"${ang(a, b)}$"; nm = rf"\{f[3:]}^{{-1}}" if R.random() < .5 else rf"\{f}"; W = [P(-k, m) if k else P(1, 2), P(m - k, m), P(m + k, m), P(2 * m - k, m), P(1, 3), P(1, 6)]; return mc(rf"What is ${nm}\left({tx(v)}\right)$?", P(k, m), [z for z in dict.fromkeys(W) if z != P(k, m)], {"arcsin": r"The values of the inverse sine lie in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.", "arccos": r"The values of the inverse cosine lie in $[0, \pi]$.", "arctan": r"The values of the inverse tangent lie in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$."}[f] + rf" In this interval $\{f[3:]} {ang(k, m)} = {tx(v)}$.", key=f + str(k) + "/" + str(m) + nm)
@tpl("pc_trig_list", 2)
def _(R):
    f = R.choice(["sin", "cos"]); a = R.choice([2, 4, 6, 8]); j = R.choice([-1, 1]); c = R.randint(-5, 5); k0, m = (1, 6) if f == "sin" else (1, 3); S = {("sin", 1): [(1, 6), (5, 6)], ("sin", -1): [(7, 6), (11, 6)], ("cos", 1): [(1, 3), (5, 3)], ("cos", -1): [(2, 3), (4, 3)]}; s = lambda L: " and ".join(f"${ang(*z)}$" for z in L); r = S[(f, j)]; rhs = j * a // 2 + c
    return mc(rf"What are all the solutions of ${a}\{f}\theta{' ' + sg(c) if c else ''} = {rhs}$ for $0 \le \theta < 2\pi$?", s(r), [s(S[(f, -j)]), s(S[("cos" if f == "sin" else "sin", j)]), s(r[:1]) + " only"], rf"$\{f}\theta = {'' if j > 0 else '-'}\frac{{1}}{{2}}$. In one full turn there are two such angles.")
@tpl("pc_trig_count", 2)
def _(R):
    f = R.choice(["sin", "cos", "tan"]); b = R.randint(1, 6); v = R.choice(["0.3", "-0.4", "0.7", "-0.8", "0.15", "-0.6"]) if f != "tan" else str(R.choice([2, -3, 5, -1.5])); r = 2 * b; return Q(rf"How many solutions does $\{f} {b if b > 1 else ''}x = {v}$ have for $0 \le x < 2\pi$?", r, rep(r, b if b != r else None, 4 * b, r + 1, 2 if r != 2 else 3, 1), (f"In one period of ${chr(92)}{f}$ of length $2\\pi$ there are two solutions, and $0 \\le {b if b > 1 else ''}x < {ang(2 * b, 1)}$ contains {b} such period{'s' if b > 1 else ''}." if f != "tan" else f"The tangent takes each value once in every period. The period is ${ang(1, b)}$, so there are {2 * b} periods in $[0, 2\\pi)$."))
@tpl("pc_trig_quad", 3)
def _(R):
    f = R.choice(["sin", "cos"]); g = rf"\{f}"; O = R.choice([(rf"2{g}^2\theta - {g}\theta = 0", {"sin": [0, 1, 5, 6], "cos": [2, 3, 9, 10]}[f] and None, None), (rf"2{g}^2\theta + {g}\theta - 1 = 0", None, None), (rf"2{g}^2\theta - {g}\theta - 1 = 0", None, None), (rf"4{g}^2\theta - 1 = 0", None, None), (rf"4{g}^2\theta - 3 = 0", None, None), (rf"{g}^2\theta - {g}\theta = 0", None, None), (rf"2{g}^2\theta - 3{g}\theta + 1 = 0", None, None), (rf"2{g}^2\theta + 3{g}\theta + 1 = 0", None, None)]); k = R.randint(1, 4); e = O[0]; import re; q = re.sub(r"\\(sin|cos)\^2\\theta", "*u*u", e.split("=")[0]); q = re.sub(r"\\(sin|cos)\\theta", "*u", q); q = re.sub(r"(^|[-+ ])\*u", r"\g<1>1*u", q); val = lambda u: eval(q, {"u": u}); sol = [j for j in range(24) if abs(val(getattr(math, f)(j * math.pi / 12))) < 1e-9]; A = [F(j, 12) for j in sol]
    w = R.random() < .5; cnt = len(A); lst = lambda L: ", ".join(f"${ang(z.numerator, z.denominator)}$" for z in L); ks = lambda s: s
    if w: return Q(rf"How many solutions does ${e}$ have for $0 \le \theta < 2\pi$?", cnt, rep(cnt, 2, 1, cnt + 1, cnt - 1, 4), f"Treat ${g}\\theta$ as the unknown of a quadratic equation. The solutions are {lst(A)}.", key=e)
    v = F(1, 2); big = max(A); return mc(rf"What is the greatest solution of ${e}$ for $0 \le \theta < 2\pi$?", lst([big]), [lst([z]) for z in A[::-1][1:]] + [lst([F(j, 12)]) for j in (22, 20, 18, 16, 14, 21, 10) if j not in sol], f"Treat ${g}\\theta$ as the unknown of a quadratic equation. The solutions are {lst(A)}.", key=e + "max")
@tpl("pc_trig_ineq", 3)
def _(R):
    f = R.choice(["sin", "cos"]); a = R.randint(2, 9); gt = R.random() < .5; lv = R.choice([0, 1, -1]); s = ">" if gt else "<"; T = {("sin", 0): ((0, 1), (1, 1)), ("sin", 1): ((1, 6), (5, 6)), ("sin", -1): ((7, 6), (11, 6)), ("cos", 0): ((1, 2), (3, 2)), ("cos", 1): ((1, 3), (5, 3)), ("cos", -1): ((2, 3), (4, 3))}; p, q = T[(f, lv)]; inside = (f == "sin" and lv >= 0 and gt) or (f == "sin" and lv < 0 and not gt) or (f == "cos" and not gt); In = rf"${ang(*p)} < \theta < {ang(*q)}$"; Out = (rf"$0 \le \theta < {ang(*p)}$ or ${ang(*q)} < \theta < 2\pi$" if p[0] else rf"${ang(*q)} < \theta < 2\pi$"); ot = T[("cos" if f == "sin" else "sin", lv)]; oi = rf"${ang(*ot[0])} < \theta < {ang(*ot[1])}$"; o3 = rf"$0 \le \theta < {ang(*ot[0])}$ or ${ang(*ot[1])} < \theta < 2\pi$" if ot[0][0] else rf"${ang(*ot[1])} < \theta < 2\pi$"; rhs = {0: "0", 1: fr(F(a, 2)), -1: fr(F(-a, 2))}[lv]
    mid = ((p[0] / p[1] + q[0] / q[1]) / 2) * math.pi; assert ((getattr(math, f)(mid) > lv / 2) == gt) == inside
    return mc(rf"What is the solution set of ${a}\{f}\theta {s} {rhs}$ for $0 \le \theta < 2\pi$?", In if inside else Out, [Out if inside else In, oi, o3], rf"The boundary angles are ${ang(*p)}$ and ${ang(*q)}$. Look at the unit circle or test one angle between them.")
@tpl("pc_sum", 2)
def _(R):
    (a, b), (c, e) = R.sample([(1, 3), (1, 4), (1, 6), (2, 3), (3, 4), (5, 6)], 2); f = R.choice(["sin", "cos"]); pl = R.random() < .5; A, B = ang(a, b), ang(c, e); k = F(a, b) + (F(c, e) if pl else -F(c, e)); w = R.random() < .5
    sA, cA, sB, cB = [rf"\{z} {q}" for q in (A, B) for z in ("sin", "cos")]; s1 = "+" if pl else "-"; s2 = "-" if pl else "+"; S = lambda o, p: {"sin": f"{sA}{cB} {o} {cA}{sB}", "cos": f"{cA}{cB} {o} {sA}{sB}"}[p]; return mc(rf"$\{f}\left({A} {s1} {B}\right)$ is equal to", f"${S(s1 if f == 'sin' else s2, f)}$", [f"${S(s2 if f == 'sin' else s1, f)}$", f"${S(s1, 'cos' if f == 'sin' else 'sin')}$", rf"$\{f} {A} {s1} \{f} {B}$"], r"$\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$ and $\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$.")
# ---- 3.5 polar coordinates ----
@tpl("pc_pol_rect", 1)
def _(R):
    r = R.choice([1, 2, 3, 4, 5, 6, 8]); k, m = R.choice([z for z in ANG]); q = R.choice([1, 1]); c, s = r * sv("cos", k, m), r * sv("sin", k, m); P = lambda r, a: rf"$\left({r}, {ang(*a)}\right)$"; return mc(rf"The point has the rectangular coordinates $\left({tx(c)}, {tx(s)}\right)$. Which polar coordinates describe it?", P(r, (k, m)), pick2(P(r, ((k + m) % (2 * m), m)), P(r, (2 * m - k, m)), P(r, (m - k, m)) if 0 < k < m else P(r, (3 * m - k, m)), P(r * r if r > 1 else 2, (k, m))), rf"$r = \sqrt{{x^2 + y^2}} = {r}$. The angle has the cosine ${tx(c / r)}$ and the sine ${tx(s / r)}$.")
@tpl("pc_pol_same", 2)
def _(R):
    r = R.randint(1, 9); k, m = R.choice(ANG); P = lambda r, a: rf"$\left({r}, {ang(*a)}\right)$"; T = R.choice([(-r, (k + m, m)), (r, (k - 2 * m, m)), (r, (k + 2 * m, m)), (-r, (k - m, m))]); W = [(r, (k + m, m)), (-r, (k, m)), (r, (-k, m)), (-r, (2 * m - k, m)), (-r, (k + 2 * m, m))]; xy = lambda z: (round(z[0] * math.cos(z[1][0] * math.pi / m), 6), round(z[0] * math.sin(z[1][0] * math.pi / m), 6)); t0 = xy((r, (k, m))); assert xy(T) == t0 or max(abs(a - b) for a, b in zip(xy(T), t0)) < 1e-5; W = [z for z in W if max(abs(a - b) for a, b in zip(xy(z), t0)) > 1e-4]
    return mc(f"Which polar coordinates describe the same point as {P(r, (k, m))}?", P(*T), [P(*z) for z in W], "Adding $2\\pi$ to the angle changes nothing. A negative $r$ means the opposite direction, which is the same as adding $\\pi$ to the angle.")
@tpl("pc_pol_rose", 1)
def _(R):
    a, k = R.randint(1, 9), R.randint(2, 9); tr = R.choice(["sin", "cos"]); v = k if k % 2 else 2 * k; return Q(rf"How many petals does the graph of $r = {co(a, '')}\{tr} {k}\theta$ have?", v, rep(v, k, 2 * k, k + 1, a if a != v else None, k // 2 if k > 3 else None), f"For $r = a\\cos n\\theta$ and $r = a\\sin n\\theta$ there are $n$ petals if $n$ is odd and $2n$ if $n$ is even. Here $n = {k}$.")
@tpl("pc_pol_eq", 2)
def _(R):
    a = R.randint(1, 9); w = R.randrange(4); O = [(rf"r = {2 * a}\cos\theta", f"(x - {a})^2 + y^2 = {a * a}", [f"x^2 + (y - {a})^2 = {a * a}", f"x^2 + y^2 = {4 * a * a}", f"(x + {a})^2 + y^2 = {a * a}"], rf"Multiply by $r$: $x^2 + y^2 = {2 * a}x$, then complete the square"), (rf"r = {2 * a}\sin\theta", f"x^2 + (y - {a})^2 = {a * a}", [f"(x - {a})^2 + y^2 = {a * a}", f"x^2 + y^2 = {4 * a * a}", f"x^2 + (y + {a})^2 = {a * a}"], rf"Multiply by $r$: $x^2 + y^2 = {2 * a}y$, then complete the square"), (rf"r = {a}\sec\theta", f"x = {a}", [f"y = {a}", f"x^2 + y^2 = {a * a}", f"x = {a}y"], rf"$r\cos\theta = {a}$"), (rf"r = {a}\csc\theta", f"y = {a}", [f"x = {a}", f"x^2 + y^2 = {a * a}", f"y = {a}x"], rf"$r\sin\theta = {a}$")]; e, r, W, h = O[w]; return mc(f"Which rectangular equation has the same graph as ${e}$?", f"${r}$", [f"${z}$" for z in W], h + ".")
@tpl("pc_pol_dist", 2)
def _(R):
    pos, inc = R.random() < .5, R.random() < .5; a = R.randint(0, 3); far = pos == inc; s = lambda f, why: f"The distance is {'increasing' if f else 'decreasing'}, because $r$ is {why}"; W = lambda p, i: f"{'positive' if p else 'negative'} and {'increasing' if i else 'decreasing'}"; lo, hi = ang(a, 4), ang(a + 1, 4); return mc(rf"On the interval ${lo} < \theta < {hi}$ the polar function $r = f(\theta)$ is {W(pos, inc)}. What happens to the distance between the point on the curve and the origin?", s(far, W(pos, inc)), [s(not far, W(pos, inc)), "The distance does not change, because $r$ keeps its sign", "Nothing can be said without a formula for $f$"], "The distance is $|r|$. It grows when $r$ is positive and increasing or negative and decreasing.")
@tpl("pc_pol_avg", 2)
def _(R):
    a, b = R.randint(1, 8), nz(R, -6, 7); tr = R.choice(["sin", "cos"]); (p, q) = R.choice([((0, 1), (1, 2)), ((1, 2), (1, 1)), ((0, 1), (1, 1)), ((1, 6), (1, 2)), ((0, 1), (1, 3)), ((1, 1), (3, 2))]); f = lambda z: a + b * sv(tr, *z); D = F(*q) - F(*p); v = sp.nsimplify((f(q) - f(p)) / (sp.Rational(D.numerator, D.denominator) * sp.pi))
    if v == 0: return None
    return Q(rf"What is the average rate of change of $r = {a} {'+' if b > 0 else '-'} {co(abs(b), '')}\{tr}\theta$ with respect to $\theta$ on $\left[{ang(*p)}, {ang(*q)}\right]$?", v, [-v, sp.nsimplify(f(q) - f(p)), v / 2, 2 * v], rf"$r\left({ang(*p)}\right) = {tx(f(p))}$, $r\left({ang(*q)}\right) = {tx(f(q))}$. Divide the change ${tx(f(q) - f(p))}$ by ${ang(D.numerator, D.denominator)}$.")
# ---- 4.1 parametric functions ----
@tpl("pc_par_pt", 1)
def _(R):
    a, b, c, e = nz(R, -4, 5), nz(R, -7, 8), R.choice([1, 2, -1, 3]), nz(R, -8, 8); t0 = R.randint(-3, 5); X_, Y_ = a * t + b, c * t ** 2 + e; P = lambda p, q: f"$({p}, {q})$"; r = (a * t0 + b, c * t0 * t0 + e); w = R.random() < .5
    if w: return mc(f"The position of a particle is $(x(t), y(t))$ with $x(t) = {tx(X_)}$ and $y(t) = {tx(Y_)}$. Where is it at $t = {t0}$?", P(*r), pick2(P(r[1], r[0]), P(a * t0, c * t0 * t0), P(r[0], c * t0 + e) if c * t0 + e != r[1] else None, P(-r[0], r[1]), P(r[0] + 1, r[1])), f"$x({t0}) = {r[0]}$, $y({t0}) = {r[1]}$.")
    return Q(f"The position of a particle is $(x(t), y(t))$ with $x(t) = {tx(X_)}$ and $y(t) = {tx(Y_)}$. What is its $y$-coordinate when $x = {r[0]}$?", r[1], rep(r[1], r[0], c * r[0] ** 2 + e, c * t0 + e, -r[1], t0), f"${tx(X_)} = {r[0]}$ gives $t = {t0}$. Then $y = {r[1]}$.")
@tpl("pc_par_ext", 2)
def _(R):
    a = R.choice([-3, -2, -1, 1, 2, 3]); h, k = R.randint(1, 5), R.randint(-9, 12); T_ = 2 * h + R.randint(1, 3); X_ = nz(R, -3, 4) * t + R.randint(-5, 5); Y_ = a * (t - h) ** 2 + k; top = a < 0; end = a * (T_ - h) ** 2 + k; return Q(rf"A particle moves with $x(t) = {tx(X_)}$ and $y(t) = {tx(Y_)}$ for $0 \le t \le {T_}$. What is the {'greatest' if top else 'least'} $y$-coordinate of its path?", k, rep(k, h, a * h * h + k, end, -k), f"$y(t) = {co(a, '')}(t - {h})^2 {sg(k)}$, so the extreme value is at $t = {h}$.")
@tpl("pc_par_dir", 2)
def _(R):
    a, b = R.randint(1, 6), R.randint(1, 6); t0 = R.choice([v for v in range(0, 9) if v not in (a, b)]); sx, sy = R.choice([1, -1]), R.choice([1, -1]); X_, Y_ = sx * (t ** 2 - 2 * a * t), sy * (t ** 2 - 2 * b * t); dx, dy = sx * (t0 - a), sy * (t0 - b); s = lambda p, q: f"{'Right' if p > 0 else 'Left'} and {'up' if q > 0 else 'down'}"; return mc(rf"A particle moves with $x(t) = {tx(X_)}$ and $y(t) = {tx(Y_)}$. In which direction is it moving at $t = {t0}$?", s(dx, dy), [s(-dx, dy), s(dx, -dy), s(-dx, -dy)], f"$x(t)$ is a parabola with the vertex at $t = {a}$, so at $t = {t0}$ it is {'increasing' if dx > 0 else 'decreasing'}. $y(t)$ has its vertex at $t = {b}$, so it is {'increasing' if dy > 0 else 'decreasing'}.")
@tpl("pc_par_seg", 1)
def _(R):
    a, b, c, e = [R.randint(-7, 8) for _ in range(4)]; 
    if a == c or b == e: return None
    L = lambda p, q: str(p) if q == 0 else f"{p} {'+' if q > 0 else '-'} {abs(q) if abs(q) > 1 else ''}t" if p else co(q, "t"); g = lambda p, q, r, s: f"$x(t) = {L(p, q)}$, $y(t) = {L(r, s)}$"; return mc(rf"Which functions describe the straight movement from $({a}, {b})$ to $({c}, {e})$ for $0 \le t \le 1$?", g(a, c - a, b, e - b), pick2(g(c, a - c, e, b - e), g(a, c, b, e) if (c, e) != (c - a, e - b) and c and e else None, g(c - a, a, e - b, b) if a and b and c != a * 2 else None, g(a, e - b, b, c - a) if c - a != e - b else None), "$x(t) = x_1 + (x_2 - x_1)t$ and $y(t) = y_1 + (y_2 - y_1)t$. Check $t = 0$ and $t = 1$.")
@tpl("pc_par_circ", 2)
def _(R):
    h, k, r = nz(R, -6, 6), nz(R, -6, 6), R.randint(2, 7); g = lambda h, k, r, c="cos", s="sin": rf"$x(t) = {r}\{c} t {sg(h)}$, $y(t) = {r}\{s} t {sg(k)}$"; w = R.random() < .5
    if w: return mc(f"Which functions describe the circle $(x {sg(-h)})^2 + (y {sg(-k)})^2 = {r * r}$?", g(h, k, r), [g(-h, -k, r), g(h, k, r * r), g(k, h, r) if h != k else g(h, -k, r)], f"The center is $({h}, {k})$ and the radius is {r}.")
    return mc(rf"A curve is given by {g(h, k, r)} for $0 \le t \le 2\pi$. What is it?", f"The circle with center $({h}, {k})$ and radius {r}", [f"The circle with center $({-h}, {-k})$ and radius {r}", f"The circle with center $({h}, {k})$ and radius {r * r}", f"The line through $({h}, {k})$ with slope {r}"], r"$\left(x - h\right)^2 + (y - k)^2 = r^2\cos^2 t + r^2\sin^2 t = r^2$.")
# ---- 4.2 vectors ----
TR = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (4, 3, 5), (12, 5, 13), (20, 21, 29)]
@tpl("pc_vec_unit", 2)
def _(R):
    a, b, c = R.choice(TR); s1, s2 = R.choice([1, -1]), R.choice([1, -1]); a, b = s1 * a, s2 * b; V = lambda p, q: f"${ve(p if isinstance(p, str) else fr(p), q if isinstance(q, str) else fr(q))}$"; return mc(f"Which is the unit vector in the direction of ${ve(a, b)}$?", V(F(a, c), F(b, c)), [V(F(b, c), F(a, c)), V(F(-a, c), F(-b, c)), V(F(a, c * c), F(b, c * c)), V(F(1), F(1))], rf"The length is $\sqrt{{{a * a} + {b * b}}} = {c}$. Divide both components by it.")
@tpl("pc_vec_pts", 1)
def _(R):
    a, b, c, e = R.sample(range(-8, 9), 4); V = lambda p, q: f"${ve(p, q)}$"; return mc(f"$P({a}, {b})$ and $Q({c}, {e})$. Which vector is $\\overrightarrow{{PQ}}$?", V(c - a, e - b), pick2(V(a - c, b - e), V(c + a, e + b), V(e - b, c - a) if e - b != c - a else None, V(c - b, e - a)), "Subtract the coordinates of the start from those of the end.")
@tpl("pc_vec_comp", 2)
def _(R):
    r = R.choice([2, 4, 6, 8, 10, 12]); k, m = R.choice(ANG); c, s = r * sv("cos", k, m), r * sv("sin", k, m); V = lambda p, q: f"${ve(tx(p), tx(q))}$"; return mc(rf"A vector has the length {r} and makes the angle ${ang(k, m)}$ with the positive $x$-axis. What are its components?", V(c, s), pick2(V(s, c) if s != c else None, V(-c, s), V(c, -s), V(-c, -s)), rf"$\langle {r}\cos {ang(k, m)}, {r}\sin {ang(k, m)} \rangle$.")
@tpl("pc_vec_orth", 2)
def _(R):
    a, b = nz(R, -6, 7), nz(R, -6, 7); k = nz(R, -4, 4); u_ = (a, b); v = (-b * k, a * k); V = lambda p: f"${ve(*p)}$"; W = [(b * k, a * k), (a * k, b * k), (-a * k, b * k), (b * k + 1, a * k)]; W = [z for z in W if z[0] * a + z[1] * b != 0]; return mc(f"Which vector is perpendicular to {V(u_)}?", V(v), [V(z) for z in dict.fromkeys(W)], f"The dot product must be 0: ${a} \\cdot {pr(v[0])} + {pr(b)} \\cdot {pr(v[1])} = 0$.")
# ---- 4.3 matrices ----
def M(*r): return r"\begin{bmatrix} " + r" \\ ".join(" & ".join(fr(z) if isinstance(z, F) else str(z) for z in q) for q in r) + r" \end{bmatrix}"
def R2(R, lo=-5, hi=6): return [[R.randint(lo, hi) for _ in range(2)] for _ in range(2)]
mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
det = lambda A: A[0][0] * A[1][1] - A[0][1] * A[1][0]
@tpl("pc_mat_det", 1)
def _(R):
    A = R2(R); v = det(A); (a, b), (c, e) = A; return Q(f"What is the determinant of ${M(*A)}$?", v, rep(v, a * e + b * c, -v, a * b - c * e, a + e - b - c), f"$ad - bc = {a} \\cdot {pr(e)} - {pr(b)} \\cdot {pr(c)} = {v}$.")
@tpl("pc_mat_mul", 2)
def _(R):
    A, B = R2(R, -3, 5), R2(R, -3, 5); P = mul(A, B); H = [[A[i][j] * B[i][j] for j in (0, 1)] for i in (0, 1)]; S = [[A[i][j] + B[i][j] for j in (0, 1)] for i in (0, 1)]; f = lambda X: f"${M(*X)}$"; return mc(f"$A = {M(*A)}$ and $B = {M(*B)}$. What is $AB$?", f(P), pick2(*[f(z) for z in (mul(B, A), H, [list(z) for z in zip(*P)], S) if z != P]), f"Each entry is a row of $A$ times a column of $B$. Top left: ${A[0][0]} \\cdot {pr(B[0][0])} + {pr(A[0][1])} \\cdot {pr(B[1][0])} = {P[0][0]}$.")
@tpl("pc_mat_vec", 1)
def _(R):
    A = R2(R); v = [nz(R, -5, 6), nz(R, -5, 6)]; r = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]; w = [A[0][0] * v[0] + A[1][0] * v[1], A[0][1] * v[0] + A[1][1] * v[1]]; f = lambda p: f"${M([p[0]], [p[1]])}$"; return mc(f"What is ${M(*A)}{M([v[0]], [v[1]])}$?", f(r), pick2(*[f(z) for z in (w, r[::-1], [r[0], r[1] + v[0]], [r[0] - v[1], r[1]]) if z != r]), f"Top: ${A[0][0]} \\cdot {pr(v[0])} + {pr(A[0][1])} \\cdot {pr(v[1])} = {r[0]}$. Bottom: ${A[1][0]} \\cdot {pr(v[0])} + {pr(A[1][1])} \\cdot {pr(v[1])} = {r[1]}$.")
@tpl("pc_mat_inv", 2)
def _(R):
    A = R2(R); D = det(A); (a, b), (c, e) = A
    if D == 0 or b == c == 0: return None
    inv = [[F(e, D), F(-b, D)], [F(-c, D), F(a, D)]]; f = lambda X: f"${M(*X)}$"; W = [[[F(e), F(-b)], [F(-c), F(a)]], [[F(a, D), F(-b, D)], [F(-c, D), F(e, D)]], [[F(e, D), F(b, D)], [F(c, D), F(a, D)]], [[F(-e, D), F(b, D)], [F(c, D), F(-a, D)]]]; return mc(f"What is the inverse of ${M(*A)}$?", f(inv), pick2(*[f(z) for z in W if z != inv]), rf"The determinant is ${D}$. Swap the entries $a$ and $d$, change the signs of $b$ and $c$, and divide everything by ${D}$.")
@tpl("pc_mat_sing", 2)
def _(R):
    a, b, c = nz(R, -6, 8), nz(R, -6, 8), nz(R, -6, 8); v = F(b * c, a); pos = R.randrange(2); return Q(f"For which value of $k$ does ${M([a, b], [c, 'k'])}$ have **no** inverse?", v, rep(v, -v, F(a * c, b), F(a * b, c), F(0), v + 1), f"There is no inverse when the determinant is 0: ${a}k - {pr(b * c)} = 0$.")
@tpl("pc_mat_dim", 1)
def _(R):
    m, k, p = R.sample(range(1, 7), 3); ok = R.random() < .6; q = k if ok else R.choice([z for z in range(1, 7) if z != k]); s = lambda a, b: rf"${a} \times {b}$"; return mc(rf"$A$ is a ${m} \times {k}$ matrix and $B$ is a ${q} \times {p}$ matrix. What is the size of $AB$?", s(m, p) if ok else "$AB$ is not defined", pick2("$AB$ is not defined" if ok else s(m, p), s(p, m), s(k, q) if (k, q) not in ((m, p), (p, m)) else None, s(m, k)), f"The number of columns of $A$ ({k}) {'equals' if ok else 'does not equal'} the number of rows of $B$ ({q})." + (f" The result has the rows of $A$ and the columns of $B$." if ok else ""))
@tpl("pc_mat_area", 2)
def _(R):
    A = R2(R, -6, 7); D = det(A)
    if D == 0: return None
    (a, b), (c, e) = A; w = R.random() < .5; v = F(abs(D)) if w else F(abs(D), 2); return Q(f"What is the area of the {'parallelogram' if w else 'triangle'} with the sides ${ve(a, b)}$ and ${ve(c, e)}${'' if w else ' drawn from one point'}?", v, rep(v, v * 2, v / 2, F(abs(a * e + b * c)) if abs(a * e + b * c) != v else None, v + 1, v + 3), f"The area of the parallelogram is the absolute value of the determinant: $|{a} \\cdot {pr(e)} - {pr(b)} \\cdot {pr(c)}| = {abs(D)}$." + ("" if w else " The triangle is half of it."))
# ---- 4.4 linear transformations ----
@tpl("pc_lt_find", 2)
def _(R):
    A = R2(R); (a, b), (c, e) = A
    if b == c or a == e: return None
    V = lambda p, q: f"${ve(p, q)}$"; f = lambda X: f"${M(*X)}$"; return mc(f"A linear transformation maps ${ve(1, 0)}$ to {V(a, c)} and ${ve(0, 1)}$ to {V(b, e)}. What is its matrix?", f(A), [f([[a, c], [b, e]]), f([[b, a], [e, c]]), f([[e, -b], [-c, a]])], "The images of the two unit vectors are the **columns** of the matrix.")
@tpl("pc_lt_map", 1)
def _(R):
    a, b, c, e = [nz(R, -5, 6) for _ in range(4)]; p, q = nz(R, -4, 5), nz(R, -4, 5); L = lambda a, b: f"{co(a)} {'+' if b > 0 else '-'} {co(abs(b), 'y')}"; r = (a * p + b * q, c * p + e * q); V = lambda z: f"${ve(*z)}$"; return mc(rf"$L(\langle x, y \rangle) = \langle {L(a, b)}, {L(c, e)} \rangle$. What is $L({ve(p, q)})$?", V(r), pick2(V(r[::-1]) if r[0] != r[1] else None, V((a * p - b * q, c * p - e * q)), V((a * p + c * q, b * p + e * q)) if (a * p + c * q, b * p + e * q) != r else None, V((r[0] + 1, r[1]))), f"Put $x = {p}$ and $y = {q}$.")
@tpl("pc_lt_area", 2)
def _(R):
    A = R2(R, -4, 5); D = det(A); S = R.randint(2, 20)
    if abs(D) < 2: return None
    v = abs(D) * S; return Q(f"A region with the area {S} is transformed by the matrix ${M(*A)}$. What is the area of the image?", v, rep(v, S * D * D if D * D * S != v else None, -v if D < 0 else v + S, F(S, abs(D)), S + abs(D), S * abs(A[0][0] * A[1][1] + A[0][1] * A[1][0])), f"Areas are multiplied by the absolute value of the determinant: $|{D}| \\cdot {S} = {v}$.")
@tpl("pc_lt_rot", 2)
def _(R):
    k, m = R.choice(ANG + [(1, 2), (1, 1), (3, 2)]); c, s = sv("cos", k, m), sv("sin", k, m); T_ = lambda a, b, c_, e: f"${M([tx(a), tx(b)], [tx(c_), tx(e)])}$"; return mc(rf"Which matrix rotates every vector by ${ang(k, m)}$ counterclockwise about the origin?", T_(c, -s, s, c), pick2(*[z for z in (T_(c, s, -s, c), T_(s, -c, c, s), T_(c, s, s, c), T_(-c, -s, s, -c)) if z != T_(c, -s, s, c)]), r"The matrix is $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$.")
@tpl("pc_lt_comp", 3)
def _(R):
    A, B = R2(R, -3, 4), R2(R, -3, 4); P = mul(B, A); f = lambda X: f"${M(*X)}$"
    if mul(A, B) == P: return None
    return mc(f"A vector is first transformed by $A = {M(*A)}$ and then by $B = {M(*B)}$. Which one matrix does the same?", f(P), pick2(f(mul(A, B)), f([[A[i][j] + B[i][j] for j in (0, 1)] for i in (0, 1)]), f([list(z) for z in zip(*P)]) if [list(z) for z in zip(*P)] != P else f([[z + 1 for z in q] for q in P])), "$B(A\\vec{v}) = (BA)\\vec{v}$. The first transformation stands on the right, so the matrix is $BA$, not $AB$.")
@tpl("pc_lt_back", 3)
def _(R):
    A = R2(R, -4, 5); D = det(A); p, q = nz(R, -5, 5), nz(R, -5, 5)
    if D == 0: return None
    r = [A[0][0] * p + A[0][1] * q, A[1][0] * p + A[1][1] * q]; V = lambda z: f"${ve(*z)}$"; return mc(f"The transformation with the matrix ${M(*A)}$ maps a vector $\\vec{{v}}$ to {V(r)}. What is $\\vec{{v}}$?", V((p, q)), pick2(V((q, p)) if p != q else None, V((-p, q)), V((A[0][0] * r[0] + A[0][1] * r[1], A[1][0] * r[0] + A[1][1] * r[1])), V((p, -q))), f"Solve the system or multiply by the inverse matrix (the determinant is ${D}$). Check: $A{M([p], [q])} = {M([r[0]], [r[1]])}$.")
@tpl("pc_markov", 3)
def _(R):
    a, b = R.choice([10, 20, 30, 40]), R.choice([10, 20, 30, 40]); S = R.choice([100, 200, 400, 500, 1000]); s0 = R.choice([20, 40, 50, 60, 80]) * S // 100; c0 = S - s0; v = (100 - a) * s0 // 100 + b * c0 // 100; n1, n2 = R.choice([("the sports club", "the music club"), ("the morning group", "the evening group"), ("bus A", "bus B"), ("the red team", "the blue team")])
    return Q(f"Every month {a}% of the members of {n1} move to {n2}, and {b}% of the members of {n2} move to {n1}. Now {n1} has {s0} members and {n2} has {c0}. How many members will {n1} have after one month?".replace("members of bus", "passengers of bus") if "bus" not in n1 else f"Every month {a}% of the passengers of {n1} change to {n2}, and {b}% of the passengers of {n2} change to {n1}. Now {n1} has {s0} passengers and {n2} has {c0}. How many passengers will {n1} have after one month?", v, rep(v, S - v, (100 - a) * s0 // 100, a * s0 // 100 + (100 - b) * c0 // 100 if a * s0 // 100 + (100 - b) * c0 // 100 != v else None, s0, v + b), f"${dec(F(100 - a, 100))} \\cdot {s0} + {dec(F(b, 100))} \\cdot {c0} = {v}$. This is the first row of the transition matrix ${M([dec(F(100 - a, 100)), dec(F(b, 100))], [dec(F(a, 100)), dec(F(100 - b, 100))])}$ times the vector of the present numbers.")
# ---- free response ----
@tpl("pc_f_fun", 2)
def _(R):
    a, b = R.randint(1, 4), R.choice([2, 3]); xs = [0, 1, 2, 3, 4]; ys = R.sample(range(0, 5), 5)
    while ys == xs: R.shuffle(ys)
    c = R.choice([v for v in xs]); k = ys[c]; g = lambda z: a * b ** z; r = R.choice([2, 3]); q = a * b ** r
    return frq(f"The function $f$ is one-to-one. Some of its values are given in the table." + tab("x", xs, "f(x)", ys) + f"The function $g$ is given by $g(x) = {co(a, '') + (chr(92) + 'cdot ' if a > 1 else '')}{b}^x$.\n\n**(a)** Let $h(x) = g(f(x))$. Find $h({c})$.\n\n**(b)** Find $f^{{-1}}({ys[3]})$, or explain why it does not exist.\n\n**(c)** Find all real $x$ with $g(x) = {q}$.\n\n**(d)** Describe the end behavior of $g$ as $x$ decreases without bound. Use limit notation.\n\n**(e)** Do the values of $f$ in the table come from a linear function? Give a reason.",
        [f"$h({c}) = g(f({c})) = g({k}) = {g(k)}$.", f"$f(3) = {ys[3]}$, so $f^{{-1}}({ys[3]}) = 3$.", f"${b}^x = {b ** r}$, so $x = {r}$.", rf"$\displaystyle\lim_{{x \to -\infty}} g(x) = 0$.", f"No. The $x$-values change by equal steps, but the changes of $f$ are ${'$, $'.join(str(q - p) for p, q in zip(ys, ys[1:]))}$. They are not equal."] if len({q - p for p, q in zip(ys, ys[1:])}) > 1 else None,
        ["(a) The value of $h$", "(b) The value of the inverse function with the reason", "(c) The solution", "(d) The limit in correct notation", "(e) “No”", "(e) The reason: equal steps in $x$, unequal changes in $f$"]) if len({q - p for p, q in zip(ys, ys[1:])}) > 1 else None
@tpl("pc_f_exp", 3)
def _(R):
    a = R.choice([200, 400, 500, 800, 1000, 1200]); b = R.choice([F(3, 2), F(2), F(1, 2), F(4, 5), F(6, 5)]); y2 = a * b * b; w, u = R.choice([("The number of bacteria in a dish", "bacteria"), ("The number of users of a new app", "users"), ("The number of plants in a lake", "plants")] if b > 1 else [("The mass of a substance in a tank, in grams,", "grams"), ("The amount of a medicine in the blood, in milligrams,", "milligrams"), ("The mass of ice in a box, in grams,", "grams")])
    if y2.denominator > 1: return None
    ar = (y2 - a) / 2; y1 = a + ar; real = a * b; up_ = b > 1
    return frq(f"{w} is modeled by $N(t) = ab^t$, where $t$ is the time in days. At $t = 0$ the value is {a}, and at $t = 2$ it is {y2}.\n\n**(a)** Write two equations for $a$ and $b$, and find $a$ and $b$.\n\n**(b)** Find the average rate of change of $N$ from $t = 0$ to $t = 2$, with units.\n\n**(c)** Use this average rate of change to estimate $N(1)$. Is the estimate greater or less than $N(1)$ in the model? Explain with the shape of the graph.\n\n**(d)** Why should the model not be used for very large $t$? Give one reason from the context.",
        [f"$ab^0 = {a}$ and $ab^2 = {y2}$. So $a = {a}$, $b^2 = {fr(b * b)}$ and $b = {dec(b)}$ (because $b > 0$).", rf"$\frac{{{y2} - {a}}}{{2 - 0}} = {dec(ar)}$ {u} per day.", f"${a} + 1 \\cdot {pr(ar) if ar > 0 else '(' + dec(ar) + ')'} = {dec(y1)}$. In the model $N(1) = {a} \\cdot {dec(b)} = {dec(real)}$. The estimate is greater: the graph of $N$ is concave up, so the secant line lies above the graph between $t = 0$ and $t = 2$.", ("The model grows without bound, but space, food or the number of people are limited." if up_ else "The model never reaches 0, but in reality the last portion disappears at some moment, and very small values have no meaning.")],
        ["(a) Two equations", "(a) The values of $a$ and $b$", "(b) The average rate of change with units", "(c) The estimate", "(c) “Greater”, because the graph is concave up", "(d) A limitation from the context"])
@tpl("pc_f_quad", 3)
def _(R):
    h, k = R.randint(2, 5), R.randint(20, 80); a = -R.randint(1, 4); ball = R.random() < .4; h, k, a = (R.randint(2, 3), R.randint(48, 80), -5) if ball else (h, k, a); f = lambda z: a * (z - h) ** 2 + k; 
    if f(0) <= 0: return None
    b, c = -2 * a * h, a * h * h + k; T_ = 2 * h; nm, u = ("The height of a ball, in meters,", "meters") if ball else R.choice([("The number of visitors in a museum, in tens,", "tens of visitors"), ("The profit of a school fair, in hundreds of dollars,", "hundreds of dollars")]); tm = "seconds" if "ball" in nm else "hours"; r1, r2 = F(f(1) - f(0), 1), F(f(h + 1) - f(h), 1)
    return frq(f"{nm} is modeled by the quadratic function $f(t) = at^2 + bt + c$, where $t$ is the time in {tm}. Three values are known: $f(0) = {f(0)}$, $f(1) = {f(1)}$ and $f(2) = {f(2)}$.\n\n**(a)** Write three equations for $a$, $b$ and $c$, and find the three numbers.\n\n**(b)** Find the average rate of change of $f$ from $t = 0$ to $t = 1$, with units.\n\n**(c)** Find the greatest value of $f$ and the time at which it is reached.\n\n**(d)** The average rate of change of a quadratic function over intervals of length 1 changes by a constant. What is this constant here, and what does its sign say about the graph?",
        [f"$c = {f(0)}$, $a + b + c = {f(1)}$, $4a + 2b + c = {f(2)}$. Subtract: $a + b = {f(1) - f(0)}$ and $4a + 2b = {f(2) - f(0)}$, so $2a = {2 * a}$. The result is $a = {a}$, $b = {b}$, $c = {c}$.", f"$\\frac{{{f(1)} - {f(0)}}}{{1 - 0}} = {fr(r1)}$ {u} per {tm[:-1]}.", f"The vertex is at $t = -\\frac{{b}}{{2a}} = {h}$, and $f({h}) = {k}$.", f"It changes by $2a = {2 * a}$ in every step. It is negative, so the rates decrease and the graph is concave down."],
        ["(a) Three equations", "(a) The values of $a$, $b$ and $c$", "(b) The average rate of change with units", "(c) The time and the greatest value", "(d) The constant $2a$", "(d) Negative, so concave down"])
@tpl("pc_f_per", 2)
def _(R):
    nm, u, tm, lo0, hi0, per = R.choice(CTX[:3] + CTX[4:]); lo = lo0 + R.randint(0, 2); hi = hi0 + R.randint(0, 3) * 2; hi += (hi - lo) % 2; per = per if per in (12, 24) else R.choice([4, 8, 12, 16, 20, 24]); a, k = (hi - lo) // 2, (hi + lo) // 2; q = per // 4; b = F(2, per); B = ang(b.numerator, b.denominator); low = nm[0].lower() + nm[1:]
    return frq(f"{nm} changes periodically. At $t = 0$ it is at its greatest value, {hi} {u}. At $t = {2 * q}$ {tm} it is at its least value, {lo} {u}. The model is $h(t) = a\\cos(bt) + d$.\n\n**(a)** Find the period, the amplitude and the midline.\n\n**(b)** Find $a$, $b$ and $d$.\n\n**(c)** Give the coordinates of five points of the graph of $h$: two maximum points, the minimum point between them, and the two points on the midline between them.\n\n**(d)** On the interval $({q}, {2 * q})$, is $h$ increasing or decreasing? Is the graph concave up or concave down? How does the rate of change of $h$ behave on this interval?",
        [f"From a maximum to the next minimum is half a period, so the period is {per} {tm}. The amplitude is $\\frac{{{hi} - {lo}}}{{2}} = {a}$, the midline is $y = {k}$.", f"$a = {a}$, $b = \\frac{{2\\pi}}{{{per}}} = {B}$, $d = {k}$.", f"$(0, {hi})$, $({q}, {k})$, $({2 * q}, {lo})$, $({3 * q}, {k})$, $({4 * q}, {hi})$.", f"Between $t = {q}$ and $t = {2 * q}$ the graph goes from the midline down to the minimum, so $h$ is decreasing. Below the midline the graph is concave up, so the rate of change is increasing (it is negative and comes closer to 0)."],
        ["(a) The period", "(a) The amplitude and the midline", "(b) The values of $a$, $b$ and $d$", "(c) The five points", "(d) Decreasing and concave up", "(d) The rate of change is increasing"])
@tpl("pc_f_sym", 3)
def _(R):
    b = R.choice([2, 3, 5]); m = R.randint(2, 4); c = R.choice([1, 2, 4]); e = R.choice([2, 3]); p = R.randint(1, 5); k = R.choice([2, 4, 6]); tr = R.choice(["sin", "cos"]); S = {"sin": [(1, 6), (5, 6)], "cos": [(1, 3), (5, 3)]}[tr]; d = b ** m; q = R.randint(1, 6); r = b ** e - q  # log_b(x+q)=e
    return frq(rf"**(a)** The function $g$ is given by $g(x) = {m}\log_{b} x - \log_{b} {c if c > 1 else b} + \log_{b} x$. Write $g(x)$ as one logarithm with the base {b}." + f"\n\n**(b)** The function $h$ is given by $h(x) = \\sec x - \\sin x \\tan x$. Write $h(x)$ as an expression with $\\cos x$ and no other trigonometric function.\n\n**(c)** Find all $x$ with $\\log_{b} (x + {q}) = {e}$.\n\n**(d)** Find all $x$ with $0 \\le x < 2\\pi$ and ${k}\\{tr} x = {k // 2}$.",
        [rf"${m + 1}\log_{b} x - \log_{b} {c if c > 1 else b} = \log_{b} \frac{{x^{m + 1}}}{{{c if c > 1 else b}}}$.", r"$\frac{1}{\cos x} - \sin x \cdot \frac{\sin x}{\cos x} = \frac{1 - \sin^2 x}{\cos x} = \frac{\cos^2 x}{\cos x} = \cos x$.", f"$x + {q} = {b}^{e} = {b ** e}$, so $x = {r}$.", rf"$\{tr} x = \frac{{1}}{{2}}$, so $x = {ang(*S[0])}$ and $x = {ang(*S[1])}$."],
        ["(a) The rules for logarithms are used", "(a) One logarithm", "(b) Everything in terms of sine and cosine", "(b) $\\cos x$", "(c) The solution", "(d) Both solutions"])
