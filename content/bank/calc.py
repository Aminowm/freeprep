"""AP Calculus AB. English only. Derivatives and integrals are computed by sympy."""
import re as _re
from math import gcd, isqrt
import sympy as sp
from .core import *
from .algebra import nz
from .geometry import dd
x, y, t, u = sp.symbols("x y t u")
def tx(e):
    """sympy expression as the kind of LaTeX a textbook uses: sin 3x, not sin{\\left(3 x \\right)}."""
    e = sp.sympify(e)
    if e.free_symbols and e.is_polynomial(*e.free_symbols): e = sp.expand(e)
    s = sp.latex(e, ln_notation=True, order="lex" if not isinstance(e, sp.Add) else None)
    for _ in range(4): s = _re.sub(r"\{\\left\(((?:[^()]|\\left\([^()]*\\right\))*?) ?\\right\)\}", lambda m: " " + m[1].strip() if _re.fullmatch(r"-?[\d]* ?[a-z](\^\{?\d\}?)?", m[1].strip()) or m[1].strip().startswith(r"\frac") and "+" not in m[1] else "(" + m[1].strip() + ")", s)
    s = s.replace(r"\left(", "(").replace(r" \right)", ")").replace(r"\right)", ")")
    s = _re.sub(r"(\d) (?=[a-z(\\])", r"\1", s); s = _re.sub(r"(?<=[a-z}]) (?=[a-z(])", "", s) if not _re.search(r"\\(sin|cos|tan|ln|sec|csc|cot) ", s) else _re.sub(r"(?<=[x}]) (?=[a-z(])", "", s)
    s = _re.sub(r"\^\{(\d)\}", r"^\1", s).replace(r"\cdot ", r"\cdot ")
    return _re.sub(r"^- ", "-", s.strip())
def X(e): return f"${tx(e)}$"
def n(v): return F(int(sp.Rational(v).p), int(sp.Rational(v).q)) if sp.sympify(v).is_Rational else X(v)
def Q(stem, r, w, e, **k):
    c = lambda z: n(z) if isinstance(z, sp.Basic) else z
    return mc(stem, c(r), [None if z is None else c(z) for z in w], e, **k)
ONE = ["The limit does not exist"]

# ---- 1 limits ----
@tpl("c_lim_graph", 1)
def _(R):
    a = R.randint(-2, 2); L1, L2 = R.sample(range(-3, 5), 2); v = R.choice([L1, L2, R.choice([k for k in range(-3, 5) if k not in (L1, L2)])]); m1, m2 = R.choice([-1, F(1, 2), 1, F(-1, 2)]), R.choice([-1, F(1, 2), 1, F(-1, 2)])
    g = plot((-5, 5), (-5, 6), [[(a - 3, L1 - 3 * m1), (a, L1)], [(a, L2), (a + 3, L2 + 3 * m2)]], [(a, z) for z in (L1, L2) if z != v], [(a, v)])
    if min(L1 - 3 * m1, L2 + 3 * m2) < -5 or max(L1 - 3 * m1, L2 + 3 * m2) > 6: return None
    w = R.choice(["-", "+", "two", "val"]); q = {"-": rf"\lim_{{x \to {a}^-}} f(x)", "+": rf"\lim_{{x \to {a}^+}} f(x)", "two": rf"\lim_{{x \to {a}}} f(x)", "val": f"f({a})"}[w]; dne = "The limit does not exist"
    r = {"-": d(L1), "+": d(L2), "two": dne, "val": d(v)}[w]; ws = [d(z) for z in (L1, L2, v)] + ([dne] if w != "val" else ["Undefined"]) + [d(L1 + L2), d(a)]
    return mc(f"The graph of $f$ is shown. What is ${q}$?", r, [z for z in dict.fromkeys(ws) if z != r], f"From the left the graph approaches {L1}, from the right {L2}, and the solid point gives $f({a}) = {v}$." + (" The one-sided limits differ." if w == "two" else ""), g=g)
@tpl("c_lim_table", 1)
def _(R):
    a = R.randint(1, 6); l = R.randint(-4, 12); k = R.choice([2, 3, -2, 4, -3, 5]); xs = [F(a) - F(1, 10), F(a) - F(1, 100), F(a) - F(1, 1000), F(a) + F(1, 1000), F(a) + F(1, 100), F(a) + F(1, 10)]; ys = [l + k * (z - a) for z in xs]
    jump = R.random() < 0.3; l2 = l + R.choice([-3, -2, 2, 3]); ys = ys[:3] + [l2 + k * (z - a) for z in xs[3:]] if jump else ys; dne = "The limit does not exist"
    tab = "\n\n| $x$ | " + " | ".join(dec(z) for z in xs) + " |\n|" + "---|" * 7 + "\n| $f(x)$ | " + " | ".join(dec(z) for z in ys) + " |\n\n"
    r = dne if jump else d(l); ws = [d(l), d(l2), d(a), dne, d(l + k), d(0)]
    return mc(f"The table gives values of a function $f$ near $x = {a}$." + tab + rf"Which is the best conclusion about $\lim_{{x \to {a}}} f(x)$?", r if jump else f"It is about {r}", [z if z == dne else f"It is about {z}" for z in dict.fromkeys(ws) if z != r], f"The values approach {l} from the left and {l2 if jump else l} from the right.")
@tpl("c_lim_hole", 1)
def _(R):
    a = R.randint(-2, 2); m = R.choice([1, -1, F(1, 2)]); l = R.randint(-1, 3); v = l + R.choice([-2, 2, 3]); g = plot((-5, 5), (-5, 7), [[(a - 3, l - 3 * m), (a + 3, l + 3 * m)]], [(a, l)], [(a, v)])
    w = R.random() < 0.6; r = l if w else v; dne = "It does not exist"
    return mc(f"The graph of $f$ is shown. What is ${rf'{chr(92)}lim_{{x {chr(92)}to {a}}} f(x)' if w else f'f({a})'}$?", d(r), [d(v if w else l), dne, d(a) if a not in (l, v) else d(l + v + 1), d(r + 1) if r + 1 not in (l, v) else d(r + 4)], f"The line approaches the hollow point at height {l}, while the solid point shows that $f({a}) = {v}$. A limit does not depend on the value at the point.", g=g)
@tpl("c_lim_laws", 2)
def _(R):
    a = R.randint(-3, 5); p, q = nz(R, -5, 6), nz(R, -5, 6); k, m = R.randint(2, 4), R.randint(2, 4); w = R.choice([0, 1, 2]); e, v, W = [(rf"{k}f(x) - {m}g(x)", k * p - m * q, [k * p + m * q, p - q, k * q - m * p]), (rf"\frac{{f(x) + {k}}}{{g(x)}}", F(p + k, q), [F(p, q), F(p, q) + k, F(q, p + k) if p + k else 1]), (rf"f(x)\,g(x) + {m}", p * q + m, [p + q + m, p * q, p * (q + m)])][w]
    return Q(rf"$\lim_{{x \to {a}}} f(x) = {p}$ and $\lim_{{x \to {a}}} g(x) = {q}$. What is $\lim_{{x \to {a}}} \left({e}\right)$?" if w != 1 else rf"$\lim_{{x \to {a}}} f(x) = {p}$ and $\lim_{{x \to {a}}} g(x) = {q}$. What is $\lim_{{x \to {a}}} {e}$?", v, W, "The limit of a sum, product or quotient is the sum, product or quotient of the limits (the limit of the denominator is not 0).")
@tpl("c_lim_fac", 1)
def _(R):
    a, b = nz(R, -6, 6), nz(R, -7, 7); c = R.choice([1, 1, 2, 3])
    if a == b: return None
    N = sp.expand(c * (x - a) * (x - b)); r = c * (a - b)
    return Q(rf"$\displaystyle\lim_{{x \to {a}}} \frac{{{tx(N)}}}{{{poly([1, -a])}}}$ is", r, [0, -r, c * (a + b), None, r + c], rf"$\frac{{{co(c, '')}(x {sg(-a)})(x {sg(-b)})}}{{{poly([1, -a])}}} = {co(c, '')}(x {sg(-b)})$, and at $x = {a}$ this is ${r}$.".replace("1(x", "(x") if c == 1 else rf"After cancelling $x {sg(-a)}$ the expression is ${c}(x {sg(-b)})$. At $x = {a}$ this is ${r}$.")
@tpl("c_lim_fac2", 2)
def _(R):
    a, b, c = nz(R, -5, 5), nz(R, -6, 6), nz(R, -6, 6)
    if len({a, b, c}) < 3: return None
    r = F(a - b, a - c)
    return Q(rf"$\displaystyle\lim_{{x \to {a}}} \frac{{{tx(sp.expand((x - a) * (x - b)))}}}{{{tx(sp.expand((x - a) * (x - c)))}}}$ is", r, [1, 0, F(b, c), 1 / r, "Nonexistent"], rf"Cancel $x {sg(-a)}$: $\frac{{x {sg(-b)}}}{{x {sg(-c)}}}$ at $x = {a}$ equals ${fr(r)}$.")
@tpl("c_lim_conj", 2)
def _(R):
    k = R.randint(2, 7); a = R.randint(1, 20); b = k * k - a
    if b == 0: return None
    r = F(1, 2 * k); up = R.random() < 0.7
    if up: return Q(rf"$\displaystyle\lim_{{x \to {a}}} \frac{{\sqrt{{x {sg(b)}}} - {k}}}{{x - {a}}}$ is", r, [0, F(1, k), 2 * k, "Nonexistent"], rf"Multiply by the conjugate: $\frac{{1}}{{\sqrt{{x {sg(b)}}} + {k}}}$, which at $x = {a}$ is ${fr(r)}$.")
    return Q(rf"$\displaystyle\lim_{{x \to {a}}} \frac{{x - {a}}}{{\sqrt{{x {sg(b)}}} - {k}}}$ is", 2 * k, [0, k, r, "Nonexistent"], rf"Multiply by the conjugate: $\sqrt{{x {sg(b)}}} + {k}$, which at $x = {a}$ is ${2 * k}$.")
@tpl("c_lim_frac", 3)
def _(R):
    a = R.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6, 7, 8]); r = F(-1, a * a); w = R.random() < 0.5
    if w: return Q(rf"$\displaystyle\lim_{{x \to {a}}} \frac{{\frac{{1}}{{x}} - {fr(F(1, a))}}}{{x {sg(-a)}}}$ is".replace("- -", "+ "), r, [-r, 0, F(1, a), F(-1, a), "Nonexistent"], rf"The numerator is $\frac{{{a} - x}}{{{a}x}}$, so the quotient is $-\frac{{1}}{{{a}x}}$. At $x = {a}$ this is ${fr(r)}$.")
    k = R.randint(1, 6); return Q(rf"$\displaystyle\lim_{{h \to 0}} \frac{{({a} + h)^2 - {a * a}}}{{{k if k > 1 else ''}h}}$ is".replace("(-", "(-"), F(2 * a, k), [0, F(a, k), F(a * a, k), 2 * a if k > 1 else 2 * a + 1, "Nonexistent"], rf"$\frac{{{2 * a}h + h^2}}{{{k if k > 1 else ''}h}} \to {fr(F(2 * a, k))}$.")
@tpl("c_lim_abs", 3)
def _(R):
    a = nz(R, -6, 6); k = R.randint(1, 6); s = R.choice(["-", "+", ""]); r = {"-": -k, "+": k, "": None}[s]; dne = "Nonexistent"
    return mc(rf"$\displaystyle\lim_{{x \to {a}{'^' + s if s else ''}}} \frac{{{co(k, '')}|x {sg(-a)}|}}{{x {sg(-a)}}}$ is", dne if r is None else d(r), [z for z in (d(k), d(-k), d(0), dne, d(1) if k > 1 else d(2)) if z != (dne if r is None else d(r))], f"For $x < {a}$ the expression equals ${-k}$, for $x > {a}$ it equals ${k}$." + (" The one-sided limits differ." if r is None else ""))
@tpl("c_lim_trig", 1)
def _(R):
    a, b = R.randint(2, 12), R.randint(2, 12); w = R.choice([0, 1, 2, 3]); r = F(a, b)
    f = [rf"\frac{{\sin {a}x}}{{{b}x}}", rf"\frac{{\tan {a}x}}{{{b}x}}", rf"\frac{{\sin {a}x}}{{\sin {b}x}}", rf"\frac{{{a}x}}{{\sin {b}x}}"][w]
    return Q(rf"$\displaystyle\lim_{{x \to 0}} {f}$ is", r, [1 if r != 1 else 0, 0, F(b, a), F(1, b), a, "Nonexistent"], rf"Use $\lim_{{u \to 0}} \frac{{\sin u}}{{u}} = 1$: the limit is ${fr(r)}$.")
@tpl("c_lim_cos", 2)
def _(R):
    k, m = R.randint(1, 9), R.randint(1, 9); w = R.choice([0, 1, 2]); K = co(k); M = co(m)
    if w == 0: return Q(rf"$\displaystyle\lim_{{x \to 0}} \frac{{1 - \cos {K}}}{{{M}}}$ is", 0, [F(k, m), 1, F(k * k, 2 * m), "Nonexistent"], r"$\lim_{u \to 0} \frac{1 - \cos u}{u} = 0$.")
    if w == 1: return Q(rf"$\displaystyle\lim_{{x \to 0}} \frac{{1 - \cos {K}}}{{{co(m, 'x^2')}}}$ is", F(k * k, 2 * m), [0, F(k, m), F(k * k, m), 1 if F(k * k, 2 * m) != 1 else 2, "Nonexistent"], rf"$\frac{{1 - \cos {K}}}{{x^2}} = \frac{{\sin^2 {K}}}{{x^2(1 + \cos {K})}} \to \frac{{{k * k}}}{{2}}$. Divide by {m}.")
    return Q(rf"$\displaystyle\lim_{{x \to 0}} \frac{{\sin^2 {K}}}{{{co(m, 'x^2')}}}$ is", F(k * k, m), [F(k, m), 0, F(k * k, 2 * m), F(m, k * k), "Nonexistent"], rf"$\left(\frac{{\sin {K}}}{{x}}\right)^2 \to {k * k}$. Divide by {m}.")
@tpl("c_squeeze", 2)
def _(R):
    a = R.randint(-3, 4); c = R.randint(-5, 9); k = R.randint(1, 5); w = R.random() < 0.5
    if w: return Q(rf"For all $x$ near ${a}$, ${c} - {co(k, '')}(x {sg(-a)})^2 \le f(x) \le {c} + {co(k, '')}(x {sg(-a)})^2$. What is $\lim_{{x \to {a}}} f(x)$?".replace("(x + 0)", "x"), c, [0 if c else 1, c + k, a if a != c else a + 1, "It cannot be determined"], f"Both bounds have the limit {c} at $x = {a}$, so by the squeeze theorem $f$ has the same limit.")
    p = R.randint(1, 4); tr = R.choice([r"\sin", r"\cos"]); return Q(rf"$\displaystyle\lim_{{x \to 0}} \left({c} + {co(k, 'x' if p == 1 else f'x^{p}')}\,{tr}\frac{{1}}{{x}}\right)$ is".replace("0 + ", ""), c, [c + k, 1 if c != 1 else 2, 0 if c else k + 1, "Nonexistent"], rf"$-|{co(k, 'x' if p == 1 else f'x^{p}')}| \le {co(k, 'x' if p == 1 else f'x^{p}')}\,{tr}\frac{{1}}{{x}} \le |{co(k, 'x' if p == 1 else f'x^{p}')}|$, and both bounds tend to 0.")
@tpl("c_lim_trig2", 3)
def _(R):
    a, b, c = R.randint(1, 7), R.randint(1, 7), R.randint(1, 7); r = F(a + b, c)
    return Q(rf"$\displaystyle\lim_{{x \to 0}} \frac{{{co(a)} + \sin {co(b)}}}{{{co(c)}\cos x}}$ is", r, [F(a, c), F(b, c), 0, F(a + 1, c) if b != 1 else F(a, c) + 1, "Nonexistent"], rf"Split it: $\frac{{{a}}}{{{c}}} + \frac{{{b}}}{{{c}}}$, because $\cos x \to 1$ and $\frac{{\sin {co(b)}}}{{x}} \to {b}$.")
@tpl("c_cont_k", 2)
def _(R):
    a = R.randint(-3, 4); p, q = nz(R, -4, 4), R.randint(-5, 5); m = nz(R, -3, 3); v = p * a * a + q; k = v - m * a; w = R.random() < 0.6
    if w: return Q(rf"$f(x) = \begin{{cases}} {poly([p, 0, q])}, & x \le {a} \\ {co(m)} + k, & x > {a} \end{{cases}}$ For what value of $k$ is $f$ continuous at $x = {a}$?", k, [v, -k if k else 1, v + m * a, k + 1], f"The two parts must meet at $x = {a}$: ${v} = {m * a} + k$, so $k = {k}$.")
    if a == 0: return None
    k2 = F(v - q, a); 
    return Q(rf"$f(x) = \begin{{cases}} kx {sg(q) if q else '+ 0'}, & x < {a} \\ {poly([p, 0, q])}, & x \ge {a} \end{{cases}}$ For what value of $k$ is $f$ continuous at $x = {a}$?".replace(" + 0,", ","), k2, [v, -k2, F(v, a) if q else k2 + 2, p], f"At $x = {a}$: ${co(a, 'k')} {sg(q)} = {v}$, so $k = {fr(k2)}$.".replace(" + 0", ""))
@tpl("c_cont_hole", 2)
def _(R):
    a, b = nz(R, -6, 6), nz(R, -6, 6)
    if a == b: return None
    N = sp.expand((x - a) * (x - b)); return Q(rf"$f(x) = \frac{{{tx(N)}}}{{{poly([1, -a])}}}$ for $x \ne {a}$. What value of $f({a})$ makes $f$ continuous at $x = {a}$?", a - b, [0, a + b, b - a, "No such value exists"], rf"$f(x) = x {sg(-b)}$ for $x \ne {a}$, so the limit at ${a}$ is ${a - b}$. $f({a})$ must equal it.")
@tpl("c_disc_type", 1)
def _(R):
    a, b = nz(R, -6, 6), nz(R, -6, 6)
    if a == b: return None
    o = ["removable discontinuity", "vertical asymptote", "jump discontinuity", "point of continuity"]; w = R.choice([0, 1, 2]); N = tx(sp.expand((x - a) * (x - b)))
    f, p, r, e = [(rf"\frac{{{N}}}{{{poly([1, -a])}}}", a, 0, f"The factor $x {sg(-a)}$ cancels, so there is only a hole."), (rf"\frac{{{poly([1, -b])}}}{{{N}}}", a, 1, rf"After cancelling, $\frac{{1}}{{{poly([1, -a])}}}$ grows without bound near $x = {a}$."), (rf"\frac{{|x {sg(-a)}|}}{{x {sg(-a)}}}", a, 2, f"The function equals $-1$ on the left of ${a}$ and $1$ on the right.")][w]
    return mc(f"At $x = {p}$, the function $f(x) = {f}$ has a", o[r], [z for i, z in enumerate(o) if i != r], e)
@tpl("c_ivt", 2)
def _(R):
    a = R.randint(-3, 3); b = a + R.randint(2, 7); p, q = R.sample(range(-9, 15), 2); lo, hi = min(p, q), max(p, q)
    if hi - lo < 4: return None
    k = R.randint(lo + 1, hi - 1); out = [hi + R.randint(1, 5), lo - R.randint(1, 5), hi + R.randint(6, 9)]
    return Q(f"$f$ is continuous on $[{a}, {b}]$, $f({a}) = {p}$ and $f({b}) = {q}$. For which value of $k$ does the intermediate value theorem guarantee a solution of $f(x) = k$ in $({a}, {b})$?", k, out, f"The theorem covers every value between $f({a}) = {p}$ and $f({b}) = {q}$.")
@tpl("c_ivt_root", 2)
def _(R):
    c = [1, R.randint(-3, 3), R.randint(-6, 6), R.randint(-9, 9)]; f = lambda z: sum(u * z ** (3 - i) for i, u in enumerate(c)); good = [z for z in range(-4, 4) if f(z) * f(z + 1) < 0]
    if len(good) != 1: return None
    g = good[0]; I = lambda z: f"$({z}, {z + 1})$"; bad = [z for z in range(-4, 4) if f(z) * f(z + 1) > 0]
    return mc(f"On which interval does the intermediate value theorem show that $f(x) = {poly(c)}$ has a zero?", I(g), [I(z) for z in R.sample(bad, min(4, len(bad)))], f"$f({g}) = {f(g)}$ and $f({g + 1}) = {f(g + 1)}$ have opposite signs, and $f$ is continuous.")
@tpl("c_cont_ab", 3)
def _(R):
    a = R.choice([1, 2, -1, 3]); p, q = nz(R, -3, 3), nz(R, -5, 5); m = nz(R, -3, 4); B = nz(R, -6, 6)
    # x<a: p x^2+q ; x=a: c ; x>a: m x + b
    v = p * a * a + q; b = v - m * a; s = v + b
    return Q(rf"$f(x) = \begin{{cases}} {poly([p, 0, q])}, & x < {a} \\ c, & x = {a} \\ {co(m)} + b, & x > {a} \end{{cases}}$ If $f$ is continuous for all $x$, what is $b + c$?", s, [v, b, v - b, s + m], f"$c = \\lim_{{x \\to {a}^-}} f(x) = {v}$. Then ${m * a} + b = {v}$, $b = {b}$. $b + c = {s}$.")
@tpl("c_lim_inf", 1)
def _(R):
    a, b = nz(R, -9, 9), R.randint(2, 9); k = R.randint(2, 4); w = R.choice([0, 0, 1, 2]); lo = lambda deg: [a] + [R.randint(-6, 6) for _ in range(deg)]
    num, den = (k, k) if w == 0 else (k - 1, k) if w == 1 else (k + 1, k); N = [a] + [R.randint(-7, 7) for _ in range(num)]; D = [b] + [R.randint(-7, 7) for _ in range(den)]; r = d(F(a, b)) if w == 0 else "$0$" if w == 1 else (r"$\infty$" if a > 0 else r"$-\infty$")
    ws = [d(F(a, b)), "$0$", r"$\infty$" if a > 0 else r"$-\infty$", r"$-\infty$" if a > 0 else r"$\infty$", "$1$"]
    return mc(rf"$\displaystyle\lim_{{x \to \infty}} \frac{{{poly(N)}}}{{{poly(D)}}}$ is", r, [z for z in ws if z != r], ["The degrees are equal, so the limit is the ratio of the leading coefficients.", "The degree of the denominator is greater, so the limit is 0.", "The degree of the numerator is greater, so the quotient grows without bound; its sign is the sign of the ratio of the leading coefficients."][w])
@tpl("c_lim_inf_root", 3)
def _(R):
    k, m = R.randint(2, 9), R.randint(2, 9); c, e = nz(R, -9, 9), nz(R, -9, 9); s = R.choice([1, -1]); r = F(s * k, m)
    return Q(rf"$\displaystyle\lim_{{x \to {'-' if s < 0 else ''}\infty}} \frac{{\sqrt{{{k * k}x^2 {sg(c)}}}}}{{{m}x {sg(e)}}}$ is", r, [-r, F(k * k, m), F(-k * k, m), 0], rf"$\sqrt{{{k * k}x^2}} = {k}|x|$" + (", and $|x| = -x$ for negative $x$. " if s < 0 else ". ") + f"The limit is ${fr(r)}$.")
@tpl("c_vasym", 2)
def _(R):
    a, b, c = nz(R, -7, 7), nz(R, -7, 7), nz(R, -7, 7)
    if len({a, b, c}) < 3: return None
    w = R.random() < 0.6; T = lambda *z: " and ".join(f"$x = {v}$" for v in sorted(z))
    f = rf"\frac{{{tx(sp.expand((x - a) * (x - c)))}}}{{{tx(sp.expand((x - a) * (x - b)))}}}" if w else rf"\frac{{{poly([1, -c])}}}{{{tx(sp.expand((x - a) * (x - b)))}}}"
    return mc(f"What are all the vertical asymptotes of $y = {f}$?", T(b) + " only" if w else T(a, b), [T(a) + " only" if w else T(a) + " only", T(a, b) if w else T(b) + " only", T(c) + " only", "$y = 1$ only" if w else "$y = 0$ only"], (f"The factor $x {sg(-a)}$ cancels and leaves a hole at $x = {a}$. " if w else "") + f"The denominator is 0 and the numerator is not at {T(b) if w else T(a, b)}.")
@tpl("c_hasym", 2)
def _(R):
    a, b = nz(R, -8, 8), R.randint(1, 8); p, q = nz(R, -7, 7), nz(R, -7, 7); w = R.choice([0, 1]); r = F(a, b); Y = lambda v: f"$y = {fr(v)}$"
    if w: return mc(rf"What is the horizontal asymptote of $y = \frac{{{poly([a, 0, p])}}}{{{poly([b, q, 0])}}}$?", Y(r), [Y(0), Y(F(p, q)), "There is none", Y(1 / r)], "The degrees are equal; divide the leading coefficients.")
    k = R.randint(2, 9); m = R.randint(1, 9); return mc(rf"Which are the horizontal asymptotes of $y = \frac{{{k} + {co(m, '')}e^x}}{{1 - e^x}}$?".replace("1e^x", "e^x"), f"$y = {k}$ and $y = {-m}$", [f"$y = {k}$ only", f"$y = {-m}$ only", f"$y = {k}$ and $y = {m}$", "$y = 0$ only"], f"As $x \\to -\\infty$, $e^x \\to 0$ and $y \\to {k}$. As $x \\to \\infty$, $y \\to {-m}$.")
@tpl("c_onesided_inf", 2)
def _(R):
    a = nz(R, -6, 6); k = nz(R, -9, 9); p = R.choice([1, 2, 3]); s = R.choice(["-", "+"]); sign = (1 if k > 0 else -1) * (1 if s == "+" or p % 2 == 0 else -1); r = r"$\infty$" if sign > 0 else r"$-\infty$"
    return mc(rf"$\displaystyle\lim_{{x \to {a}^{s}}} \frac{{{k}}}{{(x {sg(-a)})^{p}}}$ is".replace("^1}", "}"), r, [r"$-\infty$" if sign > 0 else r"$\infty$", "$0$", d(k)], f"Near $x = {a}$ on the {'right' if s == '+' else 'left'}, $x {sg(-a)}$ is a small {'positive' if s == '+' else 'negative'} number.", keep=0)
@tpl("c_growth", 2)
def _(R):
    k = R.randint(2, 9); m = R.randint(2, 7); o = R.choice([(rf"\frac{{{k}x^{m}}}{{e^x}}", "$0$"), (rf"\frac{{e^{{{k}x}}}}{{x^{m}}}", r"$\infty$"), (rf"\frac{{\ln x}}{{x^{m}}}", "$0$"), (rf"\frac{{{k}x}}{{\ln x}}", r"$\infty$"), (rf"\frac{{{k}e^x + x^{m}}}{{e^x - x}}", d(k)), (rf"\frac{{\ln x^{k}}}{{\ln x}}", d(k)), (rf"\frac{{{k}x + \ln x}}{{x}}", d(k)), (rf"\frac{{{k}x^{m} + e^{{-x}}}}{{x^{m}}}", d(k))])
    return mc(rf"$\displaystyle\lim_{{x \to \infty}} {o[0]}$ is", o[1], [z for z in ("$0$", "$1$", d(k), r"$\infty$", d(F(1, k))) if z != o[1]], "For large $x$, exponentials grow faster than powers, and powers grow faster than logarithms.")

# ---- 2 derivatives: basics ----
@tpl("c_def1", 1)
def _(R):
    a = R.randint(1, 6); f, ft, v = R.choice([(lambda z: z ** 2, "{}^2", 2 * a), (lambda z: z ** 3, "{}^3", 3 * a * a), (lambda z: z ** 4, "{}^4", 4 * a ** 3)]); m = R.choice([1, 2, 3, 5]); V = m * v
    return Q(rf"$\displaystyle\lim_{{h \to 0}} \frac{{{co(m, '')}{ft.format(f'({a} + h)')} - {m * f(a)}}}{{h}}$ is", V, [m * f(a), 0, v if m > 1 else v + 1, V // a if a > 1 else V + m, "Nonexistent"], rf"This is $f'({a})$ for $f(x) = {co(m, ft.format('x'))}$, that is, ${V}$.")
@tpl("c_def2", 2)
def _(R):
    o = R.choice([("\\sin", "x", r"\cos", 1), ("\\cos", "x", r"\sin", -1)]); an, sn, cs = R.choice([(r"\frac{\pi}{6}", sp.Rational(1, 2), sp.sqrt(3) / 2), (r"\frac{\pi}{3}", sp.sqrt(3) / 2, sp.Rational(1, 2)), (r"\frac{\pi}{4}", sp.sqrt(2) / 2, sp.sqrt(2) / 2), (r"\pi", sp.Integer(0), sp.Integer(-1)), (r"\frac{\pi}{2}", sp.Integer(1), sp.Integer(0))]); S = o[0] == "\\sin"; v0, dv = (sn, cs) if S else (cs, -sn); k = R.choice([1, 2, 3, 4, 5]); K = "" if k == 1 else str(k)
    return Q(rf"$\displaystyle\lim_{{h \to 0}} \frac{{{K}{o[0]}\left({an} + h\right) {'- ' + tx(k * v0) if v0 > 0 else '+ ' + tx(-k * v0) if v0 < 0 else ''}}}{{h}}$ is", k * dv, [k * v0, -k * dv, sp.Integer(k), sp.Integer(0), "Nonexistent"], rf"This is $f'\left({an}\right)$ for $f(x) = {K}{o[0]} x$.")
@tpl("c_def3", 2)
def _(R):
    a = R.randint(2, 9); n_ = R.choice([2, 3, 4]); w = R.choice([0, 1, 2]); f = [f"x^{n_}", rf"\sqrt{{x}}", rf"\ln x"][w]; A = [f"{a ** n_}", str(isqrt(a * a)), rf"\ln {a}"][w]; pnt = a * a if w == 1 else a
    num = [f"x^{n_} - {a ** n_}", rf"\sqrt{{x}} - {a}", rf"\ln x - \ln {a}"][w]; v = [n_ * a ** (n_ - 1), F(1, 2 * a), F(1, a)][w]
    return Q(rf"$\displaystyle\lim_{{x \to {pnt}}} \frac{{{num}}}{{x - {pnt}}}$ is", v, [0, [a ** n_, a, 1][w], [n_ * a, 2 * a, a][w], [a ** (n_ - 1), F(1, a), F(1, a * a)][w], "Nonexistent"], rf"This is $f'({pnt})$ for $f(x) = {f}$.")
@tpl("c_avg_rate", 1)
def _(R):
    a = R.randint(-3, 3); b = a + R.randint(2, 6); c = [nz(R, -3, 4), R.randint(-5, 5), R.randint(-6, 6)]; f = lambda z: c[0] * z * z + c[1] * z + c[2]; r = F(f(b) - f(a), b - a)
    return Q(f"What is the average rate of change of $f(x) = {poly(c)}$ on $[{a}, {b}]$?", r, [f(b) - f(a), 2 * c[0] * a + c[1], F(f(a) + f(b), 2), 2 * c[0] * b + c[1]], rf"$\frac{{f({b}) - f({a})}}{{{b} - {pr(a)}}} = \frac{{{f(b)} - {pr(f(a))}}}{{{b - a}}} = {fr(r)}$.")
@tpl("c_table_est", 2)
def _(R):
    xs = [0, 2, 5, 7, 10]; xs = [z + R.randint(0, 1) for z in xs]; ys = [R.randint(2, 30)]
    for _i in range(4): ys.append(ys[-1] + nz(R, -9, 12))
    i = R.randint(0, 3); p = F(xs[i] + xs[i + 1], 2); r = F(ys[i + 1] - ys[i], xs[i + 1] - xs[i]); tab = "\n\n| $t$ (min) | " + " | ".join(map(str, xs)) + " |\n|" + "---|" * 6 + "\n| $T(t)$ (°C) | " + " | ".join(map(str, ys)) + " |\n\n"
    return Q("The table gives values of a differentiable function $T$." + tab + f"Which is the best estimate of $T'({dec(p)})$?", r, [ys[i + 1] - ys[i], F(ys[4] - ys[0], xs[4] - xs[0]), 1 / r if r else 1, F(ys[i] + ys[i + 1], 2)], rf"Use the nearest values: $\frac{{{ys[i + 1]} - {ys[i]}}}{{{xs[i + 1]} - {xs[i]}}} = {fr(r)}$ degrees per minute.")
@tpl("c_diffable", 3)
def _(R):
    a = R.choice([1, 2, 3, -1]); m = nz(R, -4, 6); p = nz(R, -3, 3); b = m - 2 * p * a; c = None; v = p * a * a + b * a; k = v - m * a
    return Q(rf"$f(x) = \begin{{cases}} {co(p, 'x^2')} + bx, & x \le {a} \\ {co(m)} + c, & x > {a} \end{{cases}}$ If $f$ is differentiable at $x = {a}$, what is $b$?", b, [m, k, m + 2 * p * a, m - p * a], f"The derivatives must agree at $x = {a}$: ${2 * p * a} + b = {m}$, $b = {b}$. (Continuity then gives $c = {k}$.)")
@tpl("c_corner", 2)
def _(R):
    a = nz(R, -6, 6); k = R.randint(1, 5); c = R.randint(-4, 6); o = [f"$f$ is continuous but not differentiable at $x = {a}$.", f"$f$ is differentiable but not continuous at $x = {a}$.", f"$f$ is both continuous and differentiable at $x = {a}$.", f"$f$ is neither continuous nor differentiable at $x = {a}$."]; w = R.choice([0, 0, 2, 3])
    f = {0: R.choice([rf"{co(k, '')}|x {sg(-a)}| + {c}".replace("+ -", "- ").replace(" + 0", ""), rf"{co(k, '')}\sqrt[3]{{x {sg(-a)}}}"]), 2: rf"{co(k, '')}(x {sg(-a)})|x {sg(-a)}|", 3: rf"\frac{{{k}}}{{x {sg(-a)}}}"}[w]
    return mc(f"Which statement about $f(x) = {f}$ is true?", o[w], [z for i, z in enumerate(o) if i != w], {0: "The graph has no break there, but it has a corner or a vertical tangent, so the derivative does not exist.", 2: f"$f'(x) = {2 * k}|x {sg(-a)}|$, which is 0 at $x = {a}$.", 3: "The function is not defined there, so it cannot be continuous or differentiable."}[w])
@tpl("c_pow1", 1)
def _(R):
    c = [nz(R, -6, 7), nz(R, -7, 7), R.randint(-9, 9), R.randint(-9, 9)]; f = sum(k * x ** (3 - i) for i, k in enumerate(c)); w = R.random() < 0.5
    if w: a = nz(R, -3, 3); v = sp.diff(f, x).subs(x, a); return Q(f"If $f(x) = {tx(f)}$, then $f'({a}) =$", v, [f.subs(x, a), v + c[3] if c[3] else v + 1, -v if v else 2, v - c[2] if c[2] else v + 3], f"$f'(x) = {tx(sp.diff(f, x))}$, $f'({a}) = {v}$.")
    return Q(f"If $f(x) = {tx(f)}$, then $f'(x) =$", sp.diff(f, x), [sp.diff(f, x) + (c[3] or 1), sp.diff(f, x) / 1 - 2 * c[0] * x ** 2, sum(k * x ** (2 - i) for i, k in enumerate(c[:3])), x * sp.diff(f, x)], "Multiply by the exponent and lower it by 1. The constant disappears.")
@tpl("c_pow2", 2)
def _(R):
    a, b = R.randint(1, 9), R.randint(1, 9); p = R.choice([2, 3, 4]); w = R.choice([0, 1, 2])
    T = [rf"{2 * a}\sqrt{{x}} + \frac{{{b}}}{{x^{p}}}", rf"{co(a, '')}x^{{4/3}} - {co(b)}", rf"\frac{{{a}}}{{x}} + {co(b, f'x^{p}')}"][w]
    A = [rf"\frac{{{a}}}{{\sqrt{{x}}}} - \frac{{{b * p}}}{{x^{p + 1}}}", rf"{fr(F(4 * a, 3)) if F(4 * a, 3) != 1 else ''}x^{{1/3}} - {b}", rf"-\frac{{{a}}}{{x^2}} + {co(b * p, 'x' if p == 2 else f'x^{p - 1}')}"][w]
    W = [[rf"\frac{{{a}}}{{\sqrt{{x}}}} + \frac{{{b * p}}}{{x^{p + 1}}}", rf"\frac{{{2 * a}}}{{\sqrt{{x}}}} - \frac{{{b * p}}}{{x^{p + 1}}}", rf"\frac{{{a}}}{{\sqrt{{x}}}} - \frac{{{b * p}}}{{x^{p - 1}}}" if p > 2 else rf"\frac{{{a}}}{{\sqrt{{x}}}} - \frac{{{b}}}{{x}}"], [rf"{fr(F(4 * a, 3))}x^{{1/3}} - {b}x", rf"{fr(F(4 * a, 3))}x^{{4/3}} - {b}", rf"{fr(F(3 * a, 7))}x^{{7/3}} - {b}"], [rf"\frac{{{a}}}{{x^2}} + {co(b * p, 'x' if p == 2 else f'x^{p - 1}')}", rf"-\frac{{{a}}}{{x^2}} + {co(b, 'x' if p == 2 else f'x^{p - 1}')}", rf"{a}\ln x + {co(b * p, 'x' if p == 2 else f'x^{p - 1}')}"]][w]
    return mc(rf"If $y = {T}$, then $\frac{{dy}}{{dx}} =$", f"${A}$", [f"${z}$" for z in W], r"Write the roots and fractions as powers: $(x^n)' = nx^{n-1}$ holds for negative and fractional $n$ too.")
@tpl("c_tanline", 2)
def _(R):
    a, b, c = nz(R, -3, 4), nz(R, -6, 6), nz(R, -9, 9); p = nz(R, -3, 3); f = a * x ** 2 + b * x + c; m, y0 = 2 * a * p + b, a * p * p + b * p + c; w = R.random() < 0.5; ln = lambda s, i: f"$y = {poly([s, i])}$"
    if m == 0: return None
    if w: return mc(f"Which is an equation of the line tangent to the graph of $f(x) = {poly([a, b, c])}$ at $x = {p}$?", ln(m, y0 - m * p), [ln(m, y0), ln(-m, y0 + m * p), ln(m, y0 + m * p), ln(2 * a, y0 - 2 * a * p) if 2 * a != m else ln(m, -y0)], f"$f({p}) = {y0}$, $f'({p}) = {m}$: $y {sg(-y0)} = {m}(x {sg(-p)})$.")
    return Q(f"The line normal to the graph of $f(x) = {poly([a, b, c])}$ at $x = {p}$ has slope", F(-1, m), [m, F(1, m), -m, y0], f"$f'({p}) = {m}$. The normal line is perpendicular to the tangent, so its slope is ${fr(F(-1, m))}$.")
@tpl("c_htan", 2)
def _(R):
    p, q = sorted(R.sample(range(-5, 6), 2)); k = 1 if (p + q) % 2 == 0 else 2; f = sp.expand(sp.integrate(3 * k * (x - p) * (x - q), x)) + R.randint(-9, 9); T = lambda *z: " and ".join(f"$x = {v}$" for v in sorted(set(z)))
    return mc(f"At which values of $x$ does the graph of $y = {tx(f)}$ have a horizontal tangent?", T(p, q), [T(-p, -q) if {-p, -q} != {p, q} else T(p, q + 1), T(p) + " only", T(0, p + q) if p + q and {0, p + q} != {p, q} else T(0, 7), T(q) + " only"], f"$y' = {tx(sp.diff(f, x))} = 0$ at {T(p, q)}.")
@tpl("c_prod", 1)
def _(R):
    a, b = R.randint(1, 6), R.randint(2, 5); g, gt = R.choice([(sp.sin(x), 0), (sp.cos(x), 0), (sp.exp(x), 0), (sp.log(x), 0)]); f = a * x ** b; r = sp.diff(f * g, x); W = [sp.diff(f, x) * sp.diff(g, x), sp.diff(f, x) * g - f * sp.diff(g, x), sp.diff(f, x) * g, f * sp.diff(g, x)]
    return Q(rf"If $y = {tx(f)}{' ' if g.func != sp.exp else ''}{tx(g)}$, then $\frac{{dy}}{{dx}} =$", r, W, f"Product rule: $({tx(f)})' \\cdot {tx(g)} + {tx(f)} \\cdot ({tx(g)})' = {tx(r)}$.")
@tpl("c_quot", 2)
def _(R):
    a, b, c, e = nz(R, -5, 6), nz(R, -6, 6), R.randint(1, 5), nz(R, -6, 6); D = a * e - b * c
    if D == 0: return None
    T = lambda s: rf"$\frac{{{s}}}{{({poly([c, e])})^2}}$"
    return mc(rf"If $f(x) = \frac{{{poly([a, b])}}}{{{poly([c, e])}}}$, then $f'(x) =$", T(D), [T(-D), T(poly([2 * a * c, a * e + b * c])), f"${fr(F(a, c))}$", rf"$\frac{{{D}}}{{{poly([c, e])}}}$"], rf"$\frac{{{a}({poly([c, e])}) - {c}({poly([a, b])})}}{{({poly([c, e])})^2}}$. In the numerator the terms with $x$ cancel and ${D}$ is left.")
@tpl("c_prod_tab", 2)
def _(R):
    a = R.randint(1, 5); f, fp, g, gp = [nz(R, -5, 6) for _ in range(4)]; w = R.choice([0, 1, 2]); tab = f"\n\n| $x$ | $f(x)$ | $f'(x)$ | $g(x)$ | $g'(x)$ |\n|---|---|---|---|---|\n| {a} | {f} | {fp} | {g} | {gp} |\n\n"
    h, v, W, e = [("f(x)g(x)", fp * g + f * gp, [fp * gp, fp * g - f * gp, f * g], "h' = f'g + fg'"), (r"\frac{f(x)}{g(x)}", F(fp * g - f * gp, g * g), [F(fp, gp), F(fp * g + f * gp, g * g), F(f * gp - fp * g, g * g)], r"h' = \frac{f'g - fg'}{g^2}"), ("x f(x)", f + a * fp, [a * fp, fp, f + fp], "h' = f + xf'")][w]
    return Q("The table gives values of the differentiable functions $f$ and $g$." + tab + f"If $h(x) = {h}$, then $h'({a}) =$", v, W, f"${e}$, which gives ${fr(v)}$.")
@tpl("c_quot2", 3)
def _(R):
    a, b = R.randint(1, 5), R.randint(1, 9); g = R.choice([sp.sin(x), sp.cos(x), sp.exp(x), sp.log(x)]); up = R.random() < 0.5; f = a * x ** 2 if R.random() < 0.5 else a * x + b
    N, D = (f, g) if up else (g, f); num = lambda s: sp.diff(N, x) * D + s * N * sp.diff(D, x); T = lambda nn, dd_: rf"$\frac{{{nn}}}{{{dd_}}}$"; w = lambda e: tx(e) if not e.is_Add else tx(e); P = lambda s, k=0: f"{pair(sp.diff(N, x), D)} {s} {pair(N, sp.diff(D, x))}"
    def par(e): return f"({tx(e)})" if e.is_Add or (e.is_Mul and e.could_extract_minus_sign()) or e.could_extract_minus_sign() else tx(e)
    def pair(a, b): return rf"{par(a)} \cdot {par(b)}"
    sq_ = f"({tx(D)})^2"
    return mc(rf"If $y = \frac{{{tx(N)}}}{{{tx(D)}}}$, then $\frac{{dy}}{{dx}} =$", T(P("-"), sq_), [T(P("+"), sq_), rf"$\frac{{{tx(sp.diff(N, x))}}}{{{tx(sp.diff(D, x))}}}$", T(f"{pair(N, sp.diff(D, x))} - {pair(sp.diff(N, x), D)}", sq_), T(P("-"), tx(D))], r"Quotient rule: $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$.")
@tpl("c_trans1", 1)
def _(R):
    a, b = nz(R, -7, 8), nz(R, -7, 8); F_ = [(sp.sin(x), sp.cos(x), -sp.cos(x)), (sp.cos(x), -sp.sin(x), sp.sin(x)), (sp.exp(x), sp.exp(x), x * sp.exp(x - 1)), (sp.log(x), 1 / x, -1 / x ** 2)]; (f, fp, fw), (g, gp, gw) = R.sample(F_, 2); sgn = lambda e1, e2: f"{tx(a * e1)} {'+' if not (b * e2).could_extract_minus_sign() else '-'} {tx(b * e2 if not (b * e2).could_extract_minus_sign() else -b * e2)}"
    return mc(f"If $f(x) = {sgn(f, g)}$, then $f'(x) =$", f"${sgn(fp, gp)}$", [f"${sgn(fw, gp)}$", f"${sgn(fp, gw)}$", f"${sgn(fw, gw)}$"], "Differentiate each term: $(\\sin x)' = \\cos x$, $(\\cos x)' = -\\sin x$, $(e^x)' = e^x$, $(\\ln x)' = \\frac{1}{x}$.")
@tpl("c_trans2", 2)
def _(R):
    k = R.choice([1, 2, 3, 4, 5, 6]); f, r, W = R.choice([(r"\tan x", r"\sec^2 x", [r"\sec x \tan x", r"-\csc^2 x", r"\cot x"]), (r"\sec x", r"\sec x \tan x", [r"\sec^2 x", r"\tan^2 x", r"-\csc x \cot x"]), (r"\cot x", r"-\csc^2 x", [r"\csc^2 x", r"\sec^2 x", r"-\csc x \cot x"]), (r"\csc x", r"-\csc x \cot x", [r"\csc x \cot x", r"-\csc^2 x", r"\sec x \tan x"])]); c = R.randint(1, 9); K = "" if k == 1 else str(k); m = lambda s: "$" + ("-" if s[0] == "-" else "") + K + s.lstrip("-") + f" + {c}$"
    return mc(f"If $y = {K}{f} + {co(c)}$, then $y' =$", m(r), [m(z) for z in W], f"$({f})' = {r}$.")
@tpl("c_trans3", 2)
def _(R):
    a, b = nz(R, -5, 6), nz(R, -5, 6); f, p, pt_ = R.choice([(a * sp.sin(x) + b * sp.cos(x), sp.pi / 6, r"\frac{\pi}{6}"), (a * sp.sin(x) + b * sp.cos(x), sp.pi / 3, r"\frac{\pi}{3}"), (a * sp.sin(x) + b * sp.cos(x), sp.pi / 2, r"\frac{\pi}{2}"), (a * sp.sin(x) + b * sp.cos(x), sp.pi, r"\pi"), (a * sp.exp(x) + b * x, sp.Integer(0), "0"), (a * sp.log(x) + b * x ** 2, sp.Integer(1), "1"), (a * sp.log(x) + b * x ** 2, sp.Integer(2), "2"), (a * sp.tan(x) + b * x, sp.pi / 4, r"\frac{\pi}{4}")]); v = sp.simplify(sp.diff(f, x).subs(x, p)); v0 = sp.simplify(f.subs(x, p))
    return Q(rf"If $f(x) = {tx(f)}$, then $f'\left({pt_}\right) =$".replace(r"\left(0\right)", "(0)").replace(r"\left(1\right)", "(1)").replace(r"\left(2\right)", "(2)").replace(r"\left(\pi\right)", r"(\pi)"), v, [v0, -v, v + a, v + b], f"$f'(x) = {tx(sp.diff(f, x))}$. At the point this is {X(v)}.")
@tpl("c_expb", 2)
def _(R):
    b = R.randint(2, 9); k = R.randint(2, 7); w = R.choice([0, 1])
    if w: return mc(f"If $y = {k} \\cdot {b}^x$, then $y' =$", rf"${k} \cdot {b}^x \ln {b}$", [rf"${k}x \cdot {b}^{{x-1}}$", rf"${k} \cdot {b}^x$", rf"$\frac{{{k} \cdot {b}^x}}{{\ln {b}}}$"], r"$(a^x)' = a^x \ln a$.")
    return mc(rf"If $y = {k}\log_{{{b}}} x$, then $y' =$", rf"$\frac{{{k}}}{{x \ln {b}}}$", [rf"$\frac{{{k}}}{{x}}$", rf"$\frac{{{k}\ln {b}}}{{x}}$", rf"$\frac{{{k}}}{{x \log_{{{b}}} x}}$"], r"$(\log_a x)' = \frac{1}{x \ln a}$.")

# ---- 3 chain, implicit, inverse, higher ----
@tpl("c_chain1", 1)
def _(R):
    a, b = R.choice([2, 3, 4, 5, -2, -3]), nz(R, -7, 7); n_ = R.randint(2, 7); w = R.choice([0, 1, 2, 3, 4]); u_ = a * x + b; U = poly([a, b])
    f, r, W = [(rf"({U})^{n_ + 1}", rf"{a * (n_ + 1)}({U})^{n_}", [rf"{n_ + 1}({U})^{n_}", rf"{a}({U})^{n_}", rf"{a * (n_ + 1)}({U})^{n_ + 1}"]), (rf"\sin({U})", rf"{a}\cos({U})", [rf"\cos({U})", rf"{-a}\cos({U})", rf"{a}\sin({U})"]), (rf"e^{{{U}}}", rf"{a}e^{{{U}}}", [rf"e^{{{U}}}", rf"({U})e^{{{poly([a, b - 1])}}}", rf"{b}e^{{{U}}}" if b != a else rf"{a + 1}e^{{{U}}}"]), (rf"\ln({U})", rf"\frac{{{a}}}{{{U}}}", [rf"\frac{{1}}{{{U}}}", rf"{a}\ln({U})", rf"\frac{{1}}{{{a}({U})}}"]), (rf"\sqrt{{{U}}}", rf"\frac{{{a}}}{{2\sqrt{{{U}}}}}", [rf"\frac{{1}}{{2\sqrt{{{U}}}}}", rf"\frac{{{2 * a}}}{{\sqrt{{{U}}}}}", rf"{a}\sqrt{{{U}}}"])][w]
    return mc(f"If $f(x) = {f}$, then $f'(x) =$", f"${r}$", [f"${z}$" for z in W], f"Multiply the derivative of the outer function by the derivative of the inner one, ${a}$.")
@tpl("c_chain2", 2)
def _(R):
    a, b, p = R.randint(1, 5), nz(R, -7, 7), R.choice([2, 3]); I, Ip = f"{co(a, f'x^{p}')} {sg(b)}", co(a * p, "x" if p == 2 else "x^2"); w = R.choice([0, 1, 2, 3]); k = R.randint(3, 6)
    f, r, W = [(rf"\cos({I})", rf"-{Ip}\sin({I})", [rf"-\sin({I})", rf"{Ip}\sin({I})", rf"-\sin({Ip})"]), (rf"e^{{{I}}}", rf"{Ip}e^{{{I}}}", [rf"e^{{{I}}}", rf"e^{{{Ip}}}", rf"({I})e^{{{Ip}}}"]), (rf"\ln({I})", rf"\frac{{{Ip}}}{{{I}}}", [rf"\frac{{1}}{{{I}}}", rf"\frac{{1}}{{{Ip}}}", rf"{Ip}\ln({I})"]), (rf"({I})^{k}", rf"{a * p * k}{'x' if p == 2 else 'x^2'}({I})^{k - 1}", [rf"{k}({I})^{k - 1}", rf"{k}({Ip})^{k - 1}", rf"{a * p * k}{'x' if p == 2 else 'x^2'}({I})^{k}"])][w]
    return mc(rf"If $y = {f}$, then $\frac{{dy}}{{dx}} =$", f"${r}$", [f"${z}$" for z in W], f"Chain rule: the derivative of the inner function is ${Ip}$.")
@tpl("c_chain_tab", 2)
def _(R):
    a = R.randint(1, 4); b = R.choice([z for z in range(1, 6) if z != a]); vals = {k: [nz(R, -5, 6) for _ in range(4)] for k in (a, b)}; vals[a][2] = b; (fa, fpa, ga, gpa), (fb, fpb, gb, gpb) = vals[a], vals[b]; v = fpb * gpa
    rows = "".join(f"| {k} | " + " | ".join(map(str, vals[k])) + " |\n" for k in sorted(vals)); tab = "\n\n| $x$ | $f(x)$ | $f'(x)$ | $g(x)$ | $g'(x)$ |\n|---|---|---|---|---|\n" + rows + "\n"
    return Q("The table gives values of differentiable functions." + tab + f"If $h(x) = f(g(x))$, then $h'({a}) =$", v, [fpa * gpa, fpb, fb, fpa * ga, gpa], f"$h'({a}) = f'(g({a})) \\cdot g'({a}) = f'({b}) \\cdot {pr(gpa)} = {fpb} \\cdot {pr(gpa)} = {v}$.")
@tpl("c_chain3", 3)
def _(R):
    a, n_ = R.randint(2, 6), R.randint(2, 5); w = R.choice([0, 1, 2, 3, 4]); c = R.randint(1, 9)
    f, r, W = [(rf"\sin^{n_} {a}x", rf"{n_ * a}\sin^{{{n_ - 1}}} {a}x \cos {a}x", [rf"{n_}\sin^{{{n_ - 1}}} {a}x \cos {a}x", rf"{n_ * a}\cos^{{{n_ - 1}}} {a}x", rf"-{n_ * a}\sin^{{{n_ - 1}}} {a}x \cos {a}x"]), (rf"e^{{\sin {a}x}}", rf"{a}e^{{\sin {a}x}}\cos {a}x", [rf"e^{{\cos {a}x}}", rf"e^{{\sin {a}x}}\cos {a}x", rf"{a}e^{{\sin {a}x}}"]), (rf"\ln(\cos {a}x)", rf"-{a}\tan {a}x", [rf"{a}\tan {a}x", rf"-\tan {a}x", rf"\frac{{1}}{{\cos {a}x}}"]), (rf"\sqrt{{x^2 + {c}}}", rf"\frac{{x}}{{\sqrt{{x^2 + {c}}}}}", [rf"\frac{{1}}{{2\sqrt{{x^2 + {c}}}}}", rf"\frac{{2x}}{{\sqrt{{x^2 + {c}}}}}", rf"\frac{{1}}{{\sqrt{{2x}}}}"]), (rf"\tan^2 {a}x", rf"{2 * a}\tan {a}x \sec^2 {a}x", [rf"2\tan {a}x \sec^2 {a}x", rf"\sec^4 {a}x", rf"{2 * a}\tan {a}x"])][w]
    return mc(rf"If $y = {f}$, then $y' =$", f"${r}$", [f"${z}$" for z in W], "There are two inner functions here, so the chain rule is used twice." if w in (0, 1, 2, 4) else r"$\frac{1}{2\sqrt{u}} \cdot u'$ with $u' = 2x$.")
@tpl("c_impl1", 2)
def _(R):
    a, b, k = R.randint(1, 3), R.randint(-4, 4), R.randint(1, 3); x0, y0 = nz(R, -4, 4), nz(R, -4, 4); E = a * x ** 2 + b * x * y + k * y ** 2; c = E.subs({x: x0, y: y0}); Fx, Fy = sp.diff(E, x).subs({x: x0, y: y0}), sp.diff(E, y).subs({x: x0, y: y0})
    if Fy == 0: return None
    r = -Fx / Fy; T = co(a, "x^2") + ("" if b == 0 else f" {'+' if b > 0 else '-'} {co(abs(b), 'xy')}") + f" + {co(k, 'y^2')}"
    return Q(rf"If ${T} = {c}$, what is $\frac{{dy}}{{dx}}$ at the point $({x0}, {y0})$?", r, [-r, 1 / r if r else 1, sp.Rational(-a * x0, k * y0), r + 1], rf"Differentiate both sides, treating $y$ as a function of $x$: $\frac{{dy}}{{dx}} = -\frac{{{tx(sp.diff(E, x))}}}{{{tx(sp.diff(E, y))}}} = {tx(r)}$ at this point.")
@tpl("c_impl2", 2)
def _(R):
    n_, m = R.randint(2, 4), R.randint(2, 4); c = R.randint(1, 30); w = R.choice([0, 1, 2]); xp = lambda v, e: v if e == 1 else f"{v}^{e}"
    f, r, W, e = [(f"x^{n_} + y^{m} = {c}", rf"-\frac{{{n_}{xp('x', n_ - 1)}}}{{{m}{xp('y', m - 1)}}}", [rf"\frac{{{n_}{xp('x', n_ - 1)}}}{{{m}{xp('y', m - 1)}}}", rf"-\frac{{{m}{xp('y', m - 1)}}}{{{n_}{xp('x', n_ - 1)}}}", rf"-\frac{{x^{n_}}}{{y^{m}}}"], rf"{n_}{xp('x', n_ - 1)} + {m}{xp('y', m - 1)}y' = 0"), (rf"x^{n_}y = {c} + y^{m}", rf"\frac{{{n_}{xp('x', n_ - 1)}y}}{{{m}{xp('y', m - 1)} - x^{n_}}}", [rf"\frac{{{n_}{xp('x', n_ - 1)}y}}{{{m}{xp('y', m - 1)} + x^{n_}}}", rf"\frac{{{n_}{xp('x', n_ - 1)}}}{{{m}{xp('y', m - 1)}}}", rf"\frac{{x^{n_}}}{{{m}{xp('y', m - 1)} - {n_}{xp('x', n_ - 1)}y}}"], rf"{n_}{xp('x', n_ - 1)}y + x^{n_}y' = {m}{xp('y', m - 1)}y'"), (rf"\sin y = {co(c)} + x^{n_}", rf"\frac{{{c} + {n_}{xp('x', n_ - 1)}}}{{\cos y}}", [rf"-\frac{{{c} + {n_}{xp('x', n_ - 1)}}}{{\cos y}}", rf"{c} + {n_}{xp('x', n_ - 1)}", rf"({c} + {n_}{xp('x', n_ - 1)})\cos y"], rf"y'\cos y = {c} + {n_}{xp('x', n_ - 1)}")][w]
    return mc(rf"If ${f}$, then $\frac{{dy}}{{dx}} =$", f"${r}$", [f"${z}$" for z in W], f"Differentiate both sides: ${e}$. Solve for $y'$.")
@tpl("c_impl3", 3)
def _(R):
    r2 = R.choice([(3, 4, 25), (4, 3, 25), (5, 12, 169), (12, 5, 169), (6, 8, 100), (8, 6, 100), (1, 2, 5), (2, 1, 5), (1, 3, 10), (3, 1, 10), (2, 3, 13), (3, 2, 13), (2, 5, 29), (5, 2, 29), (1, 1, 2), (4, 1, 17), (1, 4, 17)]); s, q = R.choice([1, -1]), R.choice([1, -1]); a, b, c = r2[0] * s, r2[1] * q, r2[2]; r = F(-c, b ** 3)
    return Q(rf"If $x^2 + y^2 = {c}$, what is the value of $\frac{{d^2y}}{{dx^2}}$ at the point $({a}, {b})$?", r, [-r, F(-a, b), F(-1, b), F(c, b * b)], rf"$y' = -\frac{{x}}{{y}}$, $y'' = -\frac{{y - xy'}}{{y^2}} = -\frac{{x^2 + y^2}}{{y^3}} = -\frac{{{c}}}{{{pr(b)}^3}} = {fr(r)}$.")
@tpl("c_inv1", 2)
def _(R):
    a, b, c = R.randint(1, 3), R.randint(1, 6), R.randint(-9, 9); p = R.randint(-2, 3); f = a * x ** 3 + b * x + c; v, m = f.subs(x, p), sp.diff(f, x).subs(x, p)
    if v == p: return None
    return Q(f"$f(x) = {tx(f)}$ and $g$ is the inverse of $f$. What is $g'({v})$?", sp.Rational(1, m), [m, sp.Rational(-1, m), sp.Rational(1, sp.diff(f, x).subs(x, v)), sp.Rational(1, v) if v else sp.Integer(1)], f"$f({p}) = {v}$, so $g({v}) = {p}$ and $g'({v}) = \\frac{{1}}{{f'({p})}} = {fr(F(1, int(m)))}$.")
@tpl("c_inv_tab", 2)
def _(R):
    xs = R.sample(range(1, 7), 3); xs.sort(); vals = {k: (None, nz(R, -6, 8)) for k in xs}; perm_ = R.sample(range(1, 9), 3); vals = {k: (perm_[i], vals[k][1]) for i, k in enumerate(xs)}; p = R.choice(xs); v, m = vals[p]
    if v == p: return None
    tab = "\n\n| $x$ | " + " | ".join(map(str, xs)) + " |\n|---|---|---|---|\n| $f(x)$ | " + " | ".join(str(vals[k][0]) for k in xs) + " |\n| $f'(x)$ | " + " | ".join(str(vals[k][1]) for k in xs) + " |\n\n"
    o = [F(1, vals[k][1]) for k in xs if k != p]
    return Q("$f$ is differentiable and has an inverse." + tab + f"What is $(f^{{-1}})'({v})$?", F(1, m), [m] + o + [F(-1, m), F(1, v)], f"$f({p}) = {v}$, so $(f^{{-1}})'({v}) = \\frac{{1}}{{f'({p})}} = {fr(F(1, m))}$.")
@tpl("c_invtrig", 2)
def _(R):
    a = R.randint(2, 9); w = R.choice([0, 1, 2]); k = R.randint(2, 5); K = k * k
    f, r, W = [(rf"\arctan {a}x", rf"\frac{{{a}}}{{1 + {a * a}x^2}}", [rf"\frac{{1}}{{1 + {a * a}x^2}}", rf"\frac{{{a}}}{{\sqrt{{1 - {a * a}x^2}}}}", rf"{a}\sec^2 {a}x"]), (rf"\arcsin {a}x", rf"\frac{{{a}}}{{\sqrt{{1 - {a * a}x^2}}}}", [rf"\frac{{1}}{{\sqrt{{1 - {a * a}x^2}}}}", rf"\frac{{{a}}}{{1 + {a * a}x^2}}", rf"{a}\cos {a}x"]), (rf"\arctan(x^{k})", rf"\frac{{{k}{'x' if k == 2 else f'x^{k - 1}'}}}{{1 + x^{{{2 * k}}}}}", [rf"\frac{{1}}{{1 + x^{{{2 * k}}}}}", rf"\frac{{{k}{'x' if k == 2 else f'x^{k - 1}'}}}{{1 + x^{k}}}" if k != 2 else r"\frac{2x}{1 + x^2}", rf"\frac{{{k}{'x' if k == 2 else f'x^{k - 1}'}}}{{\sqrt{{1 - x^{{{2 * k}}}}}}}"])][w]
    return mc(rf"$\frac{{d}}{{dx}}\left({f}\right) =$", f"${r}$", [f"${z}$" for z in W], r"$(\arctan u)' = \frac{u'}{1 + u^2}$, $(\arcsin u)' = \frac{u'}{\sqrt{1 - u^2}}$.")
@tpl("c_inv_el", 3)
def _(R):
    a = R.randint(1, 5); w = R.choice([0, 1]); k = R.randint(1, 9)
    if w: return Q(rf"$f(x) = e^{{{co(a)}}} + {co(k)}$ and $g = f^{{-1}}$. What is $g'(1)$?", F(1, a + k), [a + k, F(1, a), F(1, k) if k != a else F(1, a * k + 1), 1], rf"$f(0) = 1$ and $f'(0) = {a} + {k} = {a + k}$, so $g'(1) = \frac{{1}}{{{a + k}}}$.")
    b = R.randint(1, 7); return Q(rf"$f(x) = {co(a, '')}\sin x + {co(b + a)}$ and $g = f^{{-1}}$. What is $g'(0)$?", F(1, 2 * a + b), [2 * a + b, F(1, a), F(1, a + b), 0], rf"$f(0) = 0$ and $f'(0) = {a} + {a + b} = {2 * a + b}$, so $g'(0) = \frac{{1}}{{{2 * a + b}}}$.")
@tpl("c_high1", 1)
def _(R):
    c = [nz(R, -3, 4), nz(R, -5, 5), nz(R, -7, 7), R.randint(-9, 9), 0]; f = sum(k * x ** (4 - i) for i, k in enumerate(c)); o = R.choice([2, 3]); p = nz(R, -2, 2); v = sp.diff(f, x, o).subs(x, p); m = "''" if o == 2 else "'''"
    return Q(f"If $f(x) = {tx(f)}$, then $f{m}({p}) =$", v, [sp.diff(f, x).subs(x, p), sp.diff(f, x, 5 - o).subs(x, p), f.subs(x, p), -v if v else 1], f"$f'(x) = {tx(sp.diff(f, x))}$, $f''(x) = {tx(sp.diff(f, x, 2))}$" + (f", $f'''(x) = {tx(sp.diff(f, x, 3))}$" if o == 3 else "") + ".")
@tpl("c_high2", 2)
def _(R):
    a = R.randint(2, 6); k = R.randint(1, 5); f = R.choice([k * sp.sin(a * x), k * sp.cos(a * x), k * sp.exp(a * x), k * sp.exp(-a * x), k * sp.log(x), k * x * sp.exp(x), k * sp.sqrt(x), k * x * sp.log(x)]); r = sp.factor(sp.diff(f, x, 2)) if f.has(sp.exp) else sp.diff(f, x, 2); W = [-r, sp.diff(f, x), r / a if f.has(a * x) else 2 * r, a * r if f.has(a * x) else r * x]
    return Q(rf"If $y = {tx(f)}$, then $\frac{{d^2y}}{{dx^2}} =$", r, W, f"$y' = {tx(sp.diff(f, x))}$, and then $y'' = {tx(r)}$.")
@tpl("c_high3", 3)
def _(R):
    n_ = R.randint(10, 70); k = R.choice([1, 1, 2]); s = R.random() < 0.5; f = r"\sin" if s else r"\cos"; seq = [r"\sin", r"\cos", r"-\sin", r"-\cos"]; i = (0 if s else 1) + n_; r = seq[i % 4]
    K = "x" if k == 1 else "2x"; c = "" if k == 1 else f"2^{{{n_}}}"; m = lambda z: "$" + ("-" if z[0] == "-" else "") + c + z.lstrip("-") + f" {K}$"
    return mc(f"The {n_}th derivative of $y = {f} {K}$ is".replace("1th", "1st").replace("2th", "2nd").replace("3th", "3rd").replace("11st", "11th").replace("12nd", "12th").replace("13rd", "13th"), m(r), [m(z) for z in seq if z != r], f"The derivatives repeat in a cycle of 4, and ${n_} = 4 \\cdot {n_ // 4} + {n_ % 4}$." + (" Each derivative brings out one more factor of 2." if k == 2 else ""))

# ---- 4 contextual ----
@tpl("c_mot1", 1)
def _(R):
    a, b, c = R.randint(1, 3), R.randint(-9, 9), R.randint(-9, 9); p = R.randint(1, 5); s = a * t ** 3 + b * t ** 2 + c * t; w = R.choice([1, 2]); v = sp.diff(s, t, w).subs(t, p)
    return Q(f"A particle moves along the $x$-axis so that its position at time $t$ is $x(t) = {tx(s)}$. What is its {'velocity' if w == 1 else 'acceleration'} at $t = {p}$?", v, [sp.diff(s, t, 3 - w).subs(t, p), s.subs(t, p), -v if v else 1, v + a], f"${'v(t)' if w == 1 else 'a(t)'} = {tx(sp.diff(s, t, w))}$, at $t = {p}$: ${v}$.")
@tpl("c_mot2", 2)
def _(R):
    p, q = sorted(R.sample(range(1, 9), 2)); k = 1 if (p + q) % 2 == 0 else 2; s = sp.expand(sp.integrate(3 * k * (t - p) * (t - q), t)); w = R.choice([0, 1])
    if w: return mc(f"The position of a particle is $x(t) = {tx(s)}$ for $t \\ge 0$. When is the particle moving to the left?", f"${p} < t < {q}$", [f"$0 < t < {p}$", f"$t > {q}$", f"$0 < t < {p}$ and $t > {q}$", rf"$t > {dec(F(p + q, 2))}$"], f"$v(t) = {3 * k}(t - {p})(t - {q})$ is negative between its zeros.")
    return mc(f"The position of a particle is $x(t) = {tx(s)}$ for $t \\ge 0$. At which times is it at rest?", f"$t = {p}$ and $t = {q}$", [f"$t = {dec(F(p + q, 2))}$ only", f"$t = 0$ only", f"$t = {p}$ only", f"$t = 0$ and $t = {p + q}$"], f"$v(t) = {tx(sp.diff(s, t))} = {3 * k}(t - {p})(t - {q}) = 0$.")
@tpl("c_mot3", 2)
def _(R):
    v, a = nz(R, -9, 9), nz(R, -9, 9); p = R.randint(1, 9); up = v * a > 0; o = [f"Increasing, because $v({p})$ and $a({p})$ have the same sign", f"Decreasing, because $v({p})$ and $a({p})$ have opposite signs", f"Increasing, because $a({p})$ is positive", f"Decreasing, because $a({p})$ is negative"] ; r = o[0 if up else 1]; W = [o[1 if up else 0], o[2] if a < 0 or not up else "It does not change, because $v$ and $a$ balance each other", o[3] if a > 0 or up else f"Increasing, because $v({p})$ is {'positive' if v > 0 else 'negative'}"]
    return mc(f"At $t = {p}$ a particle has velocity $v({p}) = {v}$ and acceleration $a({p}) = {a}$. Is its speed increasing or decreasing at that moment?", r, W, "Speed is the absolute value of velocity. It grows when velocity and acceleration have the same sign and falls when the signs differ.")
@tpl("c_mot_graph", 2)
def _(R):
    vs = [R.randint(-4, 5) for _ in range(5)]; ts = [0, 2, 4, 6, 8]; i = R.randint(0, 3); a = F(vs[i + 1] - vs[i], 2); p = ts[i] + 1
    if a == 0: return None
    return Q(f"The graph shows the velocity $v$ of a particle, in meters per second. What is its acceleration at $t = {p}$, in meters per second per second?", a, [F(vs[i] + vs[i + 1], 2), -a, vs[i + 1] - vs[i], 2 * a if 2 * a != vs[i + 1] - vs[i] else F(1, 2) * a], rf"Acceleration is the slope of the velocity graph: $\frac{{{vs[i + 1]} - {pr(vs[i])}}}{{2}} = {fr(a)}$.", g=plot((0, 8), (-5, 6), [list(zip(ts, vs))], xl="t", yl="v"))
@tpl("c_rate_mean", 1)
def _(R):
    o = R.choice([("$V(t)$ is the volume of water in a tank, in liters, $t$ minutes after a valve opens", "V", "liters per minute", "the volume is {} by about {} liters each minute", "liters"), ("$P(t)$ is the number of bacteria, in thousands, after $t$ hours", "P", "thousand per hour", "the number of bacteria is {} by about {} thousand per hour", "thousand bacteria"), ("$T(t)$ is the temperature of a cup of tea, in degrees Celsius, $t$ minutes after it is poured", "T", "degrees per minute", "the temperature is {} by about {} degrees per minute", "degrees"), ("$C(q)$ is the cost, in dollars, of making $q$ toys", "C", "dollars per toy", "the cost is {} by about {} dollars for each extra toy", "dollars")]); p = R.randint(2, 30); v = nz(R, -9, 9); var = "q" if o[1] == "C" else "t"
    if o[1] == "C": v = abs(v)
    up = "rising" if v > 0 else "falling"; dn = "falling" if v > 0 else "rising"
    return mc(f"{o[0]}. What does ${o[1]}'({p}) = {v}$ mean?", f"At ${var} = {p}$ " + o[3].format(up, abs(v)), [f"At ${var} = {p}$ " + o[3].format(dn, abs(v)), f"At ${var} = {p}$ the value is {v if v > 0 else abs(v)} {o[4]}", f"Over the first {p} units of ${var}$ the total change is {abs(v)} {o[4]}"], "A derivative is the instantaneous rate of change; its units are units of output per unit of input.")
@tpl("c_rel1", 2)
def _(R):
    r0, k = R.randint(2, 12), R.randint(1, 9); w = R.choice([0, 1, 2]); pi_ = lambda v: rf"${co(F(v), chr(92) + 'pi')}$"
    if w == 0: return mc(f"The radius of a circle grows at {k} cm/s. How fast does the area grow when the radius is {r0} cm, in cm²/s?", pi_(2 * r0 * k), [pi_(r0 * r0 * k), pi_(2 * r0), pi_(2 * k), pi_(r0 * k)], rf"$\frac{{dA}}{{dt}} = 2\pi r \frac{{dr}}{{dt}} = 2\pi \cdot {r0} \cdot {k}$.")
    if w == 1: return mc(f"The radius of a sphere grows at {k} cm/s. How fast does the volume grow when the radius is {r0} cm, in cm³/s?", pi_(4 * r0 * r0 * k), [pi_(8 * r0 * k), pi_(4 * r0 * r0) if k > 1 else pi_(2 * r0 * r0), pi_(4 * r0 * k), pi_(2 * r0 * r0 * k)], rf"$\frac{{dV}}{{dt}} = 4\pi r^2 \frac{{dr}}{{dt}} = 4\pi \cdot {r0 * r0} \cdot {k}$.")
    return Q(f"The side of a square grows at {k} cm/s. How fast does its area grow when the side is {r0} cm, in cm²/s?", 2 * r0 * k, [r0 * r0 * k, k * k, 4 * k, r0 * k], rf"$\frac{{dA}}{{dt}} = 2s\frac{{ds}}{{dt}} = 2 \cdot {r0} \cdot {k} = {2 * r0 * k}$.", pos=1)
@tpl("c_rel_ladder", 2)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (9, 12, 15), (12, 9, 15), (7, 24, 25), (24, 7, 25), (15, 20, 25), (20, 15, 25)]); k = R.randint(1, 6); r = F(-a * k, b); w = R.random() < 0.5
    if w: return Q(f"A {c}-meter ladder leans against a wall. Its foot slides away from the wall at {k} m/s. How fast does the top move when the foot is {a} m from the wall, in m/s? (Down is negative.)", r, [-r, F(-b * k, a), F(-a * k, c), -k], rf"$x^2 + y^2 = {c * c}$, so $x\frac{{dx}}{{dt}} + y\frac{{dy}}{{dt}} = 0$. Here $y = {b}$ and $\frac{{dy}}{{dt}} = -\frac{{{a} \cdot {k}}}{{{b}}} = {fr(r)}$.")
    return Q(f"A car drives north from a crossing and a bus drives east from it. When the car is {a} km and the bus is {b} km from the crossing, the car moves at {k * c} km/h and the bus at {2 * k * c} km/h. How fast does the distance between them grow, in km/h?", a * k + 2 * b * k, [3 * k * c, a * k + b * k, 2 * a * k + b * k, F(3 * k * c, 2)], rf"$z = {c}$, $z\frac{{dz}}{{dt}} = x\frac{{dx}}{{dt}} + y\frac{{dy}}{{dt}} = {a} \cdot {k * c} + {b} \cdot {2 * k * c}$, $\frac{{dz}}{{dt}} = {a * k + 2 * b * k}$.", pos=1)
@tpl("c_rel_cone", 3)
def _(R):
    m = R.choice([1, 2, 3, F(1, 2)]); h = R.randint(2, 9); k = R.randint(1, 9); rr = m * h; r = F(k) / (F(m) ** 2 * h * h)
    # r = m h ; V = pi m^2 h^3 / 3 ; dV/dt = pi m^2 h^2 dh/dt
    T = lambda v: rf"$\frac{{{F(v).numerator if F(v).numerator != 1 else 1}}}{{{F(v).denominator if F(v).denominator > 1 else ''}\pi}}$"
    return mc(f"Water fills a cone (point down) at {k} cm³/s. The radius of the water surface is always {'half' if m == F(1, 2) else 'equal to' if m == 1 else str(m) + ' times'} its depth. How fast does the depth rise when it is {h} cm, in cm/s?", T(r), [T(r * h), T(3 * r), T(r / 3) if r / 3 != r * h else T(r * 2), rf"${co(F(k) * h, chr(92) + 'pi')}$"], rf"$r = {co(F(m), 'h')}$, $V = \frac{{1}}{{3}}\pi r^2 h = {fr(F(m) ** 2 / 3)}\pi h^3$, $\frac{{dV}}{{dt}} = {co(F(m) ** 2, chr(92) + 'pi')} h^2 \frac{{dh}}{{dt}}$.")
@tpl("c_rel_shadow", 3)
def _(R):
    H, h = R.choice([(6, 2), (5, 2), (8, 2), (4, 1), (5, 1), (9, 2), (7, 2), (6, 1), (10, 2), (8, 1)]); k = R.randint(1, 8); r = F(h * k, H - h); w = R.random() < 0.5
    return Q(f"A lamp is {H} m above the ground. A {h}-meter {'person' if h == 2 else 'child'} walks away from it at {k} m/s. How fast does {'the length of the shadow grow' if w else 'the tip of the shadow move'}, in m/s?", r if w else r + k, [r + k if w else r, k, F(h * k, H), F(H * k, h)], rf"Similar triangles: $\frac{{{H}}}{{x + s}} = \frac{{{h}}}{{s}}$, so $s = {fr(F(h, H - h))}x$ and $\frac{{ds}}{{dt}} = {fr(r)}$." + ("" if w else f" The tip moves at ${fr(r)} + {k} = {fr(r + k)}$."), pos=1)
@tpl("c_lin1", 1)
def _(R):
    a = R.randint(1, 9); v, m = R.randint(-5, 12), nz(R, -5, 5); h = F(R.choice([-3, -2, -1, 1, 2, 3, 4, 5]), 10); r = v + m * h
    return Q(f"$f({a}) = {v}$ and $f'({a}) = {m}$. What is the tangent line approximation of $f({dec(a + h)})$?", dd(r), [dd(v - m * h), v + m, dd(v + h), dd(F(v) + m * (a + h))], f"$f({dec(a + h)}) \\approx {v} + {pr(m)} \\cdot {pr(h) if False else ('(' + dec(h) + ')' if h < 0 else dec(h))} = {dec(r)}$.")
@tpl("c_lin2", 2)
def _(R):
    w = R.choice([2, 2, 3]); b = R.randint(2, 10 if w == 2 else 5); N = b ** w; e = R.choice([-2, -1, 1, 2, 3]); r = b + F(e, w * b ** (w - 1)); rt_ = rf"\sqrt{{{N + e}}}" if w == 2 else rf"\sqrt[3]{{{N + e}}}"
    return Q(f"The line tangent to $y = {'sqrt'.join([chr(92), '']) if w == 2 else chr(92) + 'sqrt[3]'}{{x}}$ at $x = {N}$ is used to approximate ${rt_}$. What is the result?", r, [b - F(e, w * b ** (w - 1)), b + F(e, b ** (w - 1)), b + F(e, N), b + F(e, 10)], rf"$y({N}) = {b}$, $y'({N}) = \frac{{1}}{{{w * b ** (w - 1)}}}$: ${b} {sg(F(e, w * b ** (w - 1)))} = {fr(r)}$.")
@tpl("c_lin3", 2)
def _(R):
    cu = R.choice([1, -1]); a = R.randint(1, 9); h = R.choice([0.1, 0.2, -0.1]); o = ["Less than the true value, because the graph is concave up", "Greater than the true value, because the graph is concave down", "Less than the true value, because the graph is concave down", "Greater than the true value, because the graph is concave up"]; i = 0 if cu > 0 else 1
    k = R.randint(2, 9); return mc(f"For all $x$, $f''(x) {'>' if cu > 0 else '<'} 0$ and $f'({a}) = {k}$. The tangent line at $x = {a}$ is used to approximate $f({dec(a + h)})$. The approximation is", o[i], [z for j, z in enumerate(o) if j != i], f"When $f'' {'>' if cu > 0 else '<'} 0$, the tangent line lies {'below' if cu > 0 else 'above'} the graph.")
@tpl("c_lhop1", 1)
def _(R):
    a, b = R.randint(1, 9), R.randint(1, 9); w = R.choice([0, 1, 2, 3]); f, v = [(rf"\frac{{e^{{{co(a)}}} - 1}}{{{co(b)}}}", F(a, b)), (rf"\frac{{\ln(1 + {co(a)})}}{{{co(b)}}}", F(a, b)), (rf"\frac{{e^{{{co(a)}}} - 1}}{{\sin {co(b)}}}", F(a, b)), (rf"\frac{{{co(a)}}}{{\ln(1 + {co(b)})}}", F(a, b))][w]
    return Q(rf"$\displaystyle\lim_{{x \to 0}} {f}$ is", v, [0, 1 if v != 1 else 2, F(b, a), F(1, b) if a != 1 else a + b, "Nonexistent"], rf"The form is $\frac{{0}}{{0}}$. Differentiate the top and the bottom separately and put $x = 0$: ${fr(v)}$.")
@tpl("c_lhop2", 2)
def _(R):
    a, b = R.randint(1, 5), R.randint(1, 6); w = R.choice([0, 1, 2]); f, v, e = [(rf"\frac{{e^{{{co(a)}}} - 1 - {co(a)}}}{{{co(b, 'x^2')}}}", F(a * a, 2 * b), 2), (rf"\frac{{1 - \cos {co(a)}}}{{{co(b, 'x^2')}}}", F(a * a, 2 * b), 2), (rf"\frac{{\ln(1 + {co(a)}) - {co(a)}}}{{{co(b, 'x^2')}}}", F(-a * a, 2 * b), 2)][w]
    return Q(rf"$\displaystyle\lim_{{x \to 0}} {f}$ is", v, [0, F(a * a, b) * (1 if v > 0 else -1), F(a, b), -v, "Nonexistent"], rf"The form $\frac{{0}}{{0}}$ appears twice, so L'Hospital's rule is used twice: ${fr(v)}$.")
@tpl("c_lhop3", 2)
def _(R):
    p = R.randint(1, 3); a, b = R.randint(2, 8), R.randint(2, 8); w = R.choice([0, 1]); 
    if w: 
        m = R.randint(2, 6); return Q(rf"$\displaystyle\lim_{{x \to 1}} \frac{{{co(a, '')}\ln x}}{{x^{m} - 1}}$ is", F(a, m), [a, 0, F(a, m - 1), F(m, a), "Nonexistent"], rf"$\frac{{0}}{{0}}$: $\frac{{{a}/x}}{{{m}x^{{{m - 1}}}}}$ at $x = 1$ is ${fr(F(a, m))}$.")
    if a == b: return None
    return Q(rf"$\displaystyle\lim_{{x \to 1}} \frac{{x^{a} - 1}}{{x^{b} - 1}}$ is", F(a, b), [1, 0, F(b, a), a - b, "Nonexistent"], rf"$\frac{{0}}{{0}}$: $\frac{{{a}x^{{{a - 1}}}}}{{{b}x^{{{b - 1}}}}}$ at $x = 1$ is ${fr(F(a, b))}$.")
@tpl("c_lhop_when", 3)
def _(R):
    a = R.randint(1, 9); m = R.randint(2, 5); good, e = R.choice([(rf"\lim_{{x \to 0}} \frac{{\sin {co(a)}}}{{x}}", 0), (rf"\lim_{{x \to \infty}} \frac{{x^{m}}}{{e^x}}", 0), (rf"\lim_{{x \to 0}} \frac{{e^{{{co(a)}}} - 1}}{{x}}", 0)]); bad = [rf"\lim_{{x \to 0}} \frac{{\cos {co(a)}}}{{x + 1}}", rf"\lim_{{x \to {a}}} \frac{{x^2 + 1}}{{x - {a}}}", rf"\lim_{{x \to \infty}} \frac{{{a} + e^{{-x}}}}{{x^{m}}}", rf"\lim_{{x \to 1}} \frac{{x + {a}}}{{x^{m}}}"]
    return mc("To which limit can L'Hospital's rule be applied directly?", f"${good}$", [f"${z}$" for z in R.sample(bad, 3)], r"The rule needs the form $\frac{0}{0}$ or $\frac{\infty}{\infty}$.")

# ---- 5 analytical ----
@tpl("c_mvt", 2)
def _(R):
    a = R.randint(-3, 3); h = R.choice([2, 4, 6]); b = a + h; p, q = nz(R, -3, 4), R.randint(-6, 6); f = p * x ** 2 + q * x + R.randint(-5, 5); c = F(a + b, 2)
    if R.random() < 0.6: return Q(f"Which value of $c$ satisfies the conclusion of the mean value theorem for $f(x) = {tx(f)}$ on $[{a}, {b}]$?", c, [c + 1, c - 1 if c - 1 != a else c + F(1, 2), F(b), F(a)], rf"$\frac{{f({b}) - f({a})}}{{{h}}} = {p * (a + b) + q}$ and $f'(c) = {co(2 * p, 'c')} {sg(q)}$. They are equal at $c = {fr(c)}$.".replace(" + 0$", "$"))
    f3 = x ** 3; k = R.randint(1, 6); return Q(rf"Which value of $c$ in $(0, {k})$ satisfies the conclusion of the mean value theorem for $f(x) = x^3 {sg(q) if q else '+ 1'}$ on $[0, {k}]$?", sp.Integer(k) / sp.sqrt(3), [sp.Rational(k, 2), sp.Rational(k, 3), sp.Integer(k) / sp.sqrt(2), sp.Rational(k, 4)], rf"$3c^2 = \frac{{{k}^3}}{{{k}}} = {k * k}$, $c = \frac{{{k}}}{{\sqrt{{3}}}}$.")
@tpl("c_mvt2", 2)
def _(R):
    a, b = R.randint(-4, 3), R.randint(4, 9); p = R.randint(-9, 9); m = nz(R, -5, 6); q = p + m * (b - a); o = f"$f'(c) = {m}$ for some $c$ in $({a}, {b})$"
    return mc(f"$f$ is differentiable, $f({a}) = {p}$ and $f({b}) = {q}$. Which statement must be true?", o, [f"$f'(c) = {m + (1 if m + 1 else 2)}$ for some $c$ in $({a}, {b})$", f"$f'(c) = 0$ for some $c$ in $({a}, {b})$", f"$f'(x) = {m}$ for all $x$ in $({a}, {b})$", f"$f(c) = {m}$ for some $c$ in $({a}, {b})$"], rf"Mean value theorem: $\frac{{{q} - {pr(p)}}}{{{b} - {pr(a)}}} = {m}$.")
@tpl("c_mvt_bound", 3)
def _(R):
    a = R.randint(0, 4); b = a + R.randint(2, 7); p = R.randint(-6, 9); M = R.randint(1, 6); w = R.random() < 0.5; r = p + M * (b - a) if w else p - M * (b - a)
    return Q(f"$f$ is differentiable, $f({a}) = {p}$, and ${f'f{chr(39)}(x) {chr(92)}le {M}' if w else f'f{chr(39)}(x) {chr(92)}ge -{M}'}$ for all $x$. What is the {'greatest' if w else 'least'} possible value of $f({b})$?", r, [p + M if w else p - M, M * (b - a) if w else -M * (b - a), p + M * b if w else p - M * b, p], f"$f({b}) - f({a})$ is at {'most' if w else 'least'} ${M if w else -M} \\cdot {b - a}$, so $f({b})$ is at {'most' if w else 'least'} ${r}$.")
@tpl("c_evt", 2)
def _(R):
    p = R.choice([1, 2, 3]); c = R.randint(-9, 9); lo, hi = R.choice([(-3, 2), (-2, 3), (0, 3), (-1, 4), (-4, 1), (0, 4), (-3, 3), (-2, 4), (-4, 2)]); f = lambda z: z ** 3 - 3 * p * p * z + c; xs = sorted({lo, hi} | {z for z in (-p, p) if lo <= z <= hi}); w = R.random() < 0.5; v = (max if w else min)(map(f, xs))
    return Q(f"What is the absolute {'maximum' if w else 'minimum'} value of $f(x) = {poly([1, 0, -3 * p * p, c])}$ on $[{lo}, {hi}]$?", v, [f(z) for z in xs if f(z) != v] + [f(p), f(-p), c, v + 1], f"$f'(x) = 3(x^2 - {p * p})$. Compare the critical points and the endpoints: " + ", ".join(f"$f({z}) = {f(z)}$" for z in xs) + ".")
@tpl("c_incdec", 1)
def _(R):
    p, q = sorted(R.sample(range(-6, 7), 2)); k = 1 if (p + q) % 2 == 0 else 2; s = R.choice([1, -1]); f = sp.expand(sp.integrate(3 * k * s * (x - p) * (x - q), x)) + R.randint(-5, 5); w = R.random() < 0.5; ins = f"$({p}, {q})$ only"; out = rf"$(-\infty, {p})$ and $({q}, \infty)$"; inside = (s > 0) != w
    return mc(f"On which intervals is $f(x) = {tx(f)}$ {'increasing' if w else 'decreasing'}?", ins if inside else out, [out if inside else ins, rf"$({q}, \infty)$ only", rf"$(-\infty, {p})$ only"], f"$f'(x) = {3 * k * s}(x {sg(-p)})(x {sg(-q)})$ changes sign at ${p}$ and ${q}$.".replace("(x + 0)", "x"))
@tpl("c_fder", 2)
def _(R):
    zs = sorted(R.sample(range(-5, 7), 3)); sign = R.choice([1, -1]); pw = [R.choice([1, 1, 2]) for _ in zs]; T = lambda z, e: ("x" if z == 0 else f"(x {sg(-z)})") + (f"^{e}" if e > 1 else ""); fp = ("-" if sign < 0 else "") + "".join(T(z, e) for z, e in zip(zs, pw)); ev = lambda v: sign * __import__("math").prod((v - z) ** e for z, e in zip(zs, pw))
    mx = [z for z in zs if ev(z - 0.5) > 0 > ev(z + 0.5)]; mn = [z for z in zs if ev(z - 0.5) < 0 < ev(z + 0.5)]; w = R.random() < 0.5; ans = mx if w else mn
    if len(ans) != 1: return None
    return Q(f"The derivative of $f$ is $f'(x) = {fp}$. At which value of $x$ does $f$ have a local {'maximum' if w else 'minimum'}?", ans[0], [z for z in zs if z != ans[0]] + [-ans[0] if -ans[0] not in zs else 9, "There is none"], f"$f'$ changes from {'positive to negative' if w else 'negative to positive'} only at $x = {ans[0]}$." + (" At a squared factor the sign does not change." if 2 in pw else ""))
@tpl("c_fder_graph", 2)
def _(R):
    p, q = sorted(R.sample(range(-3, 4), 2)); s = R.choice([1, -1]); 
    if q - p < 2: return None
    k = s * 0.5; f = lambda z: k * (z - p) * (z - q); a, b = -5, 5; pts = [(z, v) for z, v in curve(f, a, b, 60) if -6 <= v <= 6]; w = R.random() < 0.5; r = (p if s > 0 else q) if w else (q if s > 0 else p)
    return Q(f"The graph of $f'$, the derivative of $f$, is shown. At which value of $x$ does $f$ have a local {'maximum' if w else 'minimum'}?", r, [q if r == p else p, F(p + q, 2), 0 if 0 not in (p, q) and p + q else 5, "There is none"], f"$f'$ changes from {'positive to negative' if w else 'negative to positive'} at $x = {r}$.", g=plot((-5, 5), (-6, 6), [pts], yl="f'"))
@tpl("c_crit", 1)
def _(R):
    a = R.randint(1, 9); w = R.choice([0, 1, 2]); T = lambda *z: " and ".join(f"$x = {v}$" for v in sorted(set(z)))
    if w == 0: return mc(rf"What are the critical points of $f(x) = x + \frac{{{a * a}}}{{x}}$?", T(a, -a), [T(a) + " only", T(0) + " only", T(a * a, -a * a) if a > 1 else T(2, -2)], rf"$f'(x) = 1 - \frac{{{a * a}}}{{x^2}} = 0$ at $x = \pm {a}$. The function is not defined at $x = 0$.")
    if w == 1: return mc(rf"For $x > 0$, at which value of $x$ does $f(x) = {co(2 * a)} - \ln x$ have a critical point?", d(F(1, 2 * a)), [d(2 * a), d(F(1, a)), "$1$", rf"$\ln {2 * a}$"], rf"$f'(x) = {2 * a} - \frac{{1}}{{x}} = 0$, $x = \frac{{1}}{{{2 * a}}}$.")
    return mc(rf"At which value of $x$ does $f(x) = xe^{{-x/{a}}}$ have a critical point?" if a > 1 else r"At which value of $x$ does $f(x) = xe^{-x}$ have a critical point?", d(a), [d(-a), d(F(1, a)) if a > 1 else "$2$", "$0$", "$e$"], rf"$f'(x) = e^{{-x/{a}}}\left(1 - \frac{{x}}{{{a}}}\right) = 0$ at $x = {a}$." if a > 1 else r"$f'(x) = e^{-x}(1 - x) = 0$ at $x = 1$.")
@tpl("c_conc", 1)
def _(R):
    a = R.choice([1, -1, 2]); h = R.randint(-5, 5); c = R.randint(-9, 9); f = a * x ** 3 - 3 * a * h * x ** 2 + c * x; w = R.random() < 0.5; up = a > 0
    if w: return Q(f"The graph of $y = {tx(f)}$ has a point of inflection at $x =$", h, [-h if h else 1, 3 * h if h else 3, h + 1, 2 * h if h else -1], f"$y'' = {tx(sp.diff(f, x, 2))} = 0$ at $x = {h}$, and it changes sign there.")
    r = rf"$({h}, \infty)$" if up else rf"$(-\infty, {h})$"; return mc(f"On which interval is the graph of $y = {tx(f)}$ concave up?", r, [rf"$(-\infty, {h})$" if up else rf"$({h}, \infty)$", rf"$({-h if h else 1}, \infty)$", r"$(-\infty, \infty)$"], f"$y'' = {tx(sp.diff(f, x, 2))} > 0$.")
@tpl("c_infl2", 2)
def _(R):
    p, q = sorted(R.sample(range(-4, 6), 2)); f = sp.expand(sp.integrate(sp.integrate(12 * (x - p) * (x - q), x), x)) + R.randint(-5, 5) * x; T = lambda *z: " and ".join(f"$x = {v}$" for v in sorted(set(z))); w = R.random() < 0.5
    if w: return mc(f"On which interval is the graph of $y = {tx(f)}$ concave down?", f"$({p}, {q})$", [rf"$(-\infty, {p})$", rf"$({q}, \infty)$", f"$({-q}, {-p})$" if (-q, -p) != (p, q) else f"$({p}, {q + 1})$"], f"$y'' = 12(x {sg(-p)})(x {sg(-q)}) < 0$ between the zeros.".replace("(x + 0)", "x"))
    return mc(f"The graph of $y = {tx(f)}$ has points of inflection at", T(p, q), [T(p) + " only", T(q) + " only", T(-p, -q) if {-p, -q} != {p, q} else T(p, q + 2), T(0) + " only"], f"$y'' = {tx(sp.diff(f, x, 2))} = 12(x {sg(-p)})(x {sg(-q)})$ changes sign at both points.".replace("(x + 0)", "x"))
@tpl("c_second", 2)
def _(R):
    a = nz(R, -6, 6); v = nz(R, -9, 9); s = nz(R, -5, 5); z = R.random() < 0.2; o = [f"$f$ has a local minimum at $x = {a}$", f"$f$ has a local maximum at $x = {a}$", f"$f$ has a point of inflection at $x = {a}$", "The second derivative test gives no conclusion"]; i = 3 if z else 0 if s > 0 else 1
    return mc(f"$f({a}) = {v}$, $f'({a}) = 0$ and $f''({a}) = {0 if z else s}$. Which is true?", o[i], [q for j, q in enumerate(o) if j != i], "The test does not decide when $f'' = 0$." if z else f"$f'({a}) = 0$ and the graph is concave {'up' if s > 0 else 'down'} there.")
@tpl("c_infl_fpp", 3)
def _(R):
    zs = sorted(R.sample(range(-5, 7), 3)); pw = R.choice([[1, 2, 1], [2, 1, 1], [1, 1, 2], [1, 2, 2], [2, 1, 2]]); fp = "".join(("x" if z == 0 else f"(x {sg(-z)})") + (f"^{e}" if e > 1 else "") for z, e in zip(zs, pw)); ans = [z for z, e in zip(zs, pw) if e == 1]; T = lambda z: ", ".join(f"$x = {v}$" for v in z)
    return mc(f"If $f''(x) = {fp}$, at which values of $x$ does the graph of $f$ have a point of inflection?", T(ans), [T(zs), T([z for z in zs if z not in ans]), T(ans[:1]) if len(ans) > 1 else T([ans[0], [z for z in zs if z not in ans][0]]), "There are none"], "The second derivative must change sign. At a squared factor it does not.")
@tpl("c_opt1", 2)
def _(R):
    w = R.choice([0, 1, 2]); k = R.randint(3, 30)
    if w == 0: P = 4 * k; return Q(f"A rectangle has a perimeter of {P} cm. What is its greatest possible area, in cm²?", k * k, [P, 2 * k * k, (k + 1) * (k - 1), 4 * k * k], rf"$A = x({2 * k} - x)$, $A' = {2 * k} - 2x = 0$, $x = {k}$, $A = {k * k}$.", pos=1)
    if w == 1: S = 4 * k; return Q(f"A farmer has {S} m of fence for a rectangular field along a river. The side along the river needs no fence. What is the greatest possible area, in m²?", 2 * k * k, [k * k, 4 * k * k, S * k, 3 * k * k], rf"$A = x({S} - 2x)$, $A' = {S} - 4x = 0$, $x = {k}$, $A = {k} \cdot {2 * k} = {2 * k * k}$.", pos=1)
    return Q(f"Two positive numbers have the product {k * k}. What is the least possible value of their sum?", 2 * k, [k * k + 1, k, 4 * k, 2 * k + 1], rf"$S = x + \frac{{{k * k}}}{{x}}$, $S' = 1 - \frac{{{k * k}}}{{x^2}} = 0$, $x = {k}$, $S = {2 * k}$.", pos=1)
@tpl("c_opt_box", 3)
def _(R):
    k = R.randint(1, 8); a = 6 * k; V = 16 * k ** 3; w = R.random() < 0.6
    return Q(f"Equal squares are cut from the corners of a {a} cm by {a} cm sheet, and the sides are folded up to make an open box. " + ("What side of the squares gives the greatest volume, in cm?" if w else "What is the greatest possible volume, in cm³?"), k if w else V, [3 * k, 2 * k, F(3 * k, 2), F(k, 2)] if w else [8 * k ** 3, 27 * k ** 3, 36 * k ** 3, 12 * k ** 3], rf"$V = x({a} - 2x)^2$, $V' = ({a} - 2x)({a} - 6x) = 0$, $x = {k}$, $V = {k} \cdot {4 * k}^2 = {V}$.", pos=1)
@tpl("c_opt_par", 3)
def _(R):
    k = R.randint(1, 8); c = 3 * k * k; w = R.random() < 0.5
    return Q(f"A rectangle has its base on the $x$-axis and its two upper corners on the parabola $y = {c} - x^2$. What is the greatest possible area of the rectangle?", 4 * k ** 3, [2 * k ** 3, 6 * k ** 3, 8 * k ** 3, 3 * k ** 3], rf"$A = 2x({c} - x^2)$, $A' = {2 * c} - 6x^2 = 0$, $x = {k}$, $A = 2 \cdot {k} \cdot {2 * k * k} = {4 * k ** 3}$.", pos=1) if w else Q(rf"Which point on the graph of $y = \sqrt{{x}}$ is closest to the point $({fr(F(2 * k + 1, 2))}, 0)$? Give its $x$-coordinate.", k, [F(2 * k + 1, 2), 2 * k + 1, F(k, 2), k + 1], rf"Minimize $(x - {fr(F(2 * k + 1, 2))})^2 + x$: $2x - {2 * k + 1} + 1 = 0$, $x = {k}$.")
@tpl("c_opt_profit", 2)
def _(R):
    a = R.randint(1, 4); m = R.randint(5, 30); c = R.randint(2, 20); b = 2 * a * m + c; w = R.random() < 0.5
    return Q(f"The profit from making $q$ items is $P(q) = {poly([-a, 2 * a * m, -10 * c], 'q')}$ dollars. How many items give the greatest profit?" if w else f"The price of an item is $p = {b} - {co(a, 'q')}$ dollars when $q$ items are sold, and each item costs {c} dollars to make. How many items give the greatest profit?", m, [2 * m, F(b, 2 * a), F(b, a), m + c], (rf"$P' = {-2 * a}q + {2 * a * m} = 0$, $q = {m}$." if w else rf"$P = q({b} - {co(a, 'q')}) - {c}q$, $P' = {b - c} - {2 * a}q = 0$, $q = {m}$."), pos=1)

# ---- 6 integration ----
@tpl("c_riem", 2)
def _(R):
    xs = [0]; 
    for _i in range(4): xs.append(xs[-1] + R.randint(1, 4))
    ys = [R.randint(1, 15) for _ in xs]; w = R.choice(["left", "right", "trap"]); dx = [b - a for a, b in zip(xs, xs[1:])]; S = {"left": F(sum(h * v for h, v in zip(dx, ys))), "right": F(sum(h * v for h, v in zip(dx, ys[1:]))), "trap": sum(F(h * (p + q), 2) for h, p, q in zip(dx, ys, ys[1:]))}; r = S[w]
    tab = "\n\n| $x$ | " + " | ".join(map(str, xs)) + " |\n|" + "---|" * 6 + "\n| $f(x)$ | " + " | ".join(map(str, ys)) + " |\n\n"
    nm = {"left": "a left Riemann sum", "right": "a right Riemann sum", "trap": "a trapezoidal sum"}[w]; e = {"left": " + ".join(f"{h} \\cdot {v}" for h, v in zip(dx, ys)), "right": " + ".join(f"{h} \\cdot {v}" for h, v in zip(dx, ys[1:])), "trap": " + ".join(rf"{h} \cdot \frac{{{p} + {q}}}{{2}}" for h, p, q in zip(dx, ys, ys[1:]))}[w]
    return Q("The table gives values of a continuous function $f$." + tab + rf"Using {nm} with the four subintervals shown, what is the approximation of $\int_0^{{{xs[-1]}}} f(x)\,dx$?", dd(r), [dd(v) for k, v in S.items() if k != w] + [sum(ys), F(xs[-1] * sum(ys), 5)], f"${e} = {dec(r)}$.")
@tpl("c_riem_over", 2)
def _(R):
    inc = R.random() < 0.5; cu = R.random() < 0.5; w = R.choice(["left", "right", "trap"]); over = (inc and w == "right") or (not inc and w == "left") or (w == "trap" and cu); a, b = R.randint(0, 4), R.randint(5, 12); n_ = R.choice([4, 5, 6, 8, 10]); nm = {"left": "left Riemann sum", "right": "right Riemann sum", "trap": "trapezoidal sum"}[w]
    h = f"{'increasing' if inc else 'decreasing'} and concave {'up' if cu else 'down'}"; why = f"because $f$ is {'increasing' if inc else 'decreasing'}" if w != "trap" else f"because the graph is concave {'up' if cu else 'down'}"; wy2 = f"because the graph is concave {'up' if cu else 'down'}" if w != "trap" else f"because $f$ is {'increasing' if inc else 'decreasing'}"; T = lambda o, y_: f"An {'over' if o else 'under'}estimate, {y_}"
    return mc(rf"$f$ is {h} on $[{a}, {b}]$. A {nm} with {n_} subintervals approximates $\int_{{{a}}}^{{{b}}} f(x)\,dx$. The result is", T(over, why), [T(not over, why), T(over, wy2), T(not over, wy2)], f"For a {nm}, what matters is " + (f"whether $f$ rises or falls: each rectangle uses the {w} end of its interval." if w != "trap" else "concavity: on a concave up graph the chords lie above the curve, on a concave down graph below it."))
@tpl("c_riem_lim", 3)
def _(R):
    a = R.randint(0, 4); h = R.randint(1, 5); p = R.choice([2, 3]); f = R.choice([f"x^{p}", r"\sqrt{x}", r"\sin x", r"\ln x"]); a = max(a, 1) if "ln" in f else a; K = rf"\frac{{{co(h, 'k')}}}{{n}}"; arg = (f"{a} + " if a else "") + K; g = {f"x^{p}": rf"\left({arg}\right)^{p}", r"\sqrt{x}": rf"\sqrt{{{arg}}}", r"\sin x": rf"\sin\left({arg}\right)", r"\ln x": rf"\ln\left({arg}\right)"}[f]; I = lambda u, v, s="": rf"$\int_{{{u}}}^{{{v}}} {s}{f}\,dx$"
    return mc(rf"$\displaystyle\lim_{{n \to \infty}} \sum_{{k=1}}^{{n}} {g} \cdot \frac{{{h}}}{{n}}$ equals", I(a, a + h), [I(0, h) if a else I(0, 2 * h), I(a, h) if a and h != a + h and a != h else I(1, h + 2) if a != 1 else I(2, h + 3), I(a, a + h, str(h)) if h > 1 else I(a, a + h, "2")], rf"$\Delta x = \frac{{{h}}}{{n}}$ and $x_k = {arg}$, so $x$ runs from ${a}$ to ${a + h}$.")
@tpl("c_int_geo", 2)
def _(R):
    vs = [R.randint(-4, 5) for _ in range(5)]; ts = [0, 2, 4, 6, 8]; b = R.choice([4, 6, 8]); k = b // 2; r = F(sum(vs[i] + vs[i + 1] for i in range(k))); W = [sum(abs(vs[i] + vs[i + 1]) for i in range(k)), r / 2, vs[k] - vs[0], 2 * r if r else 1, r + 2]
    return Q(rf"The graph of $f$ consists of line segments. What is $\int_0^{b} f(x)\,dx$?", r, W, "Areas above the axis count as positive, below it as negative. Each piece is a trapezoid of width 2: " + "$" + " + ".join(f"{pr(vs[i] + vs[i + 1])}" for i in range(k)) + f" = {fr(r)}$.", g=plot((0, 8), (-5, 6), [list(zip(ts, vs))], dots=list(zip(ts, vs))))
@tpl("c_ftc1", 1)
def _(R):
    a = R.randint(-3, 5); k = R.randint(1, 9); f = R.choice([rf"\sqrt{{t^2 + {k}}}", rf"e^{{-t^2}} + {k}", rf"\sin(t^2) + {k}", rf"\frac{{{k}}}{{1 + t^4}}", rf"\ln(t^2 + {k})", rf"\cos({co(k, 't')}^2)".replace("(t^2", "(t^2")]); g = f.replace("t^", "x^").replace("t^2", "x^2"); g = __import__("re").sub(r"(?<![a-z\\])t(?![a-z])", "x", f); w = R.choice([0, 1, 2]); 
    if w == 0: return mc(rf"If $F(x) = \int_{{{a}}}^{{x}} {f}\,dt$, then $F'(x) =$", f"${g}$", [rf"${g} + C$", f"$-({g})$", rf"$\int_{{{a}}}^{{x}} \left({f}\right)'dt$"], "The derivative of an integral with respect to its upper limit is the integrand at that limit.")
    if w == 1: return mc(rf"If $F(x) = \int_{{x}}^{{{a}}} {f}\,dt$, then $F'(x) =$", f"$-\\left({g}\\right)$", [f"${g}$", rf"${g} - f({a})$", rf"$f({a}) - {g}$"] if False else [f"${g}$", rf"$-2x\left({g}\right)$", rf"$\int_x^{{{a}}} {f}\,dt$"], "Swapping the limits changes the sign.")
    h = __import__("re").sub(r"(?<![a-z\\])t(?![a-z])", "(x^3)", f); return mc(rf"If $F(x) = \int_{{{a}}}^{{x^3}} {f}\,dt$, then $F'(x) =$", f"$3x^2\\left({h}\\right)$", [f"${h}$", f"$3x^2\\left({g}\\right)$", f"$x^3\\left({g}\\right)$"], "Put the upper limit into the integrand and multiply by the derivative of the limit, $3x^2$.")
@tpl("c_ftc2", 2)
def _(R):
    a = R.randint(-3, 4); b = a + R.randint(1, 6); p = R.randint(-9, 12); I = nz(R, -9, 12); w = R.choice([0, 1]); 
    return Q(rf"$f'$ is continuous, $f({a}) = {p}$ and $\int_{{{a}}}^{{{b}}} f'(x)\,dx = {I}$. What is $f({b})$?" if w else rf"$f'$ is continuous, $f({b}) = {p + I}$ and $\int_{{{a}}}^{{{b}}} f'(x)\,dx = {I}$. What is $f({a})$?", p + I if w else p, [I, p - I if w else p + 2 * I, I - p if w else p + I, p if w else I - p], rf"$\int_{{{a}}}^{{{b}}} f'(x)\,dx = f({b}) - f({a})$.")
@tpl("c_intprop", 2)
def _(R):
    a = R.randint(-3, 2); b = a + R.randint(1, 4); c = b + R.randint(1, 4); I, J = nz(R, -9, 12), nz(R, -9, 12); k = R.randint(2, 4); m = R.randint(1, 5); w = R.choice([0, 1, 2]); S = lambda u, v, f="f(x)": rf"\int_{{{u}}}^{{{v}}} {f}\,dx"
    q, r, W = [(S(a, c), I + J, [I - J, J - I, I * J]), (S(b, c), J, [I + J + I, J + 2 * I, -J]), (S(a, b, rf"({k}f(x) + {m})"), k * I + m * (b - a), [k * I + m, k * I, k * (I + m)])][w]; given = f"${S(a, b)} = {I}$ and ${S(b, c)} = {J}$" if w != 1 else f"${S(a, b)} = {I}$ and ${S(a, c)} = {I + J}$"
    return Q(f"{given}. What is ${q}$?", r, W, ["The integrals over neighbouring intervals add up.", "Subtract the integral over the first part.", rf"${k} \cdot {pr(I)} + {m} \cdot {b - a} = {k * I + m * (b - a)}$."][w])
@tpl("c_accum", 2)
def _(R):
    vs = [R.randint(-4, 5) for _ in range(5)]; ts = [0, 2, 4, 6, 8]; w = R.choice([0, 1]); k = R.choice([1, 2, 3]); p = ts[k]
    if vs[k] == 0: return None
    tot = sum(vs[i] + vs[i + 1] for i in range(k)); return Q(rf"The graph of $f$ is shown, and $g(x) = \int_0^x f(t)\,dt$. What is ${f'g{chr(39)}({p})' if w else f'g({p})'}$?", vs[k] if w else tot, [tot if w else vs[k], vs[k] - vs[0], F(vs[k + 1] - vs[k], 2), tot + 1, -tot if tot else 2], (f"$g'(x) = f(x)$, so $g'({p}) = f({p}) = {vs[k]}$." if w else f"$g({p})$ is the signed area from 0 to {p}: ${tot}$."), g=plot((0, 8), (-5, 6), [list(zip(ts, vs))], dots=list(zip(ts, vs)), yl="f"))
@tpl("c_anti1", 1)
def _(R):
    a, b, c = R.randint(1, 4) * 3, R.randint(-4, 4) * 2, nz(R, -7, 7); k = R.choice([0, 1, 2]); e = a * x ** 2 + b * x + c; A = sp.integrate(e, x); ad = [None, (r"\cos x", r"\sin x", r"-\sin x"), (r"e^x", "e^x", "xe^x")][k]
    T = lambda p, q="": f"${tx(p)}{' + ' + q if q and q[0] != '-' else ' - ' + q[1:] if q else ''} + C$"
    return mc(rf"$\int \left({tx(e)}{' + ' + ad[0] if ad else ''}\right)dx =$", T(A, ad[1] if ad else ""), [T(sp.diff(e, x), ad[1] if ad else ""), T(A, ad[2]) if ad else T(a * x ** 3 + b * x ** 2 + c * x), T(A + c * x if c else A + x, ad[1] if ad else ""), T(A - 2 * c * x, ad[1] if ad else "")], "Integrate each term: raise the power by 1 and divide by the new power.")
@tpl("c_anti2", 2)
def _(R):
    a = R.randint(2, 9); w = R.choice([0, 1, 2, 3, 4]); f, r, W = [(rf"\frac{{{a}}}{{x}}", rf"{a}\ln|x|", [rf"-\frac{{{a}}}{{x^2}}", rf"\frac{{{a}}}{{2}}x^2", rf"\ln|{a}x|"]), (rf"{a}\sec^2 x", rf"{a}\tan x", [rf"{a}\sec x \tan x", rf"{a}\cot x", rf"\frac{{{a}}}{{3}}\sec^3 x"]), (rf"{3 * a}\sqrt{{x}}", rf"{2 * a}x^{{3/2}}", [rf"{3 * a}x^{{3/2}}", rf"\frac{{{3 * a}}}{{2\sqrt{{x}}}}", rf"{a}x^{{3/2}}"]), (rf"\frac{{{a}}}{{x^2}}", rf"-\frac{{{a}}}{{x}}", [rf"\frac{{{a}}}{{x}}", rf"-\frac{{{2 * a}}}{{x^3}}", rf"{a}\ln(x^2)"]), (rf"\frac{{{a}}}{{1 + x^2}}", rf"{a}\arctan x", [rf"{a}\ln(1 + x^2)", rf"{a}\arcsin x", rf"-\frac{{{2 * a}x}}{{(1 + x^2)^2}}"])][w]
    return mc(rf"$\int {f}\,dx =$", f"${r} + C$", [f"${z} + C$" for z in W], f"Check by differentiating: $\\left({r}\\right)' = {f}$.")
@tpl("c_defi", 2)
def _(R):
    a, b, c = R.randint(0, 2) * 3, nz(R, -3, 4) * 2, nz(R, -5, 6); lo = R.randint(-2, 2); hi = lo + R.randint(1, 3); e = a * x ** 2 + b * x + c; A = sp.integrate(e, x); v = A.subs(x, hi) - A.subs(x, lo)
    return Q(rf"$\int_{{{lo}}}^{{{hi}}} ({tx(e)})\,dx =$", v, [e.subs(x, hi) - e.subs(x, lo), A.subs(x, hi), A.subs(x, hi) + A.subs(x, lo), -v if v else 1, v + 1], f"$\\left[{tx(A)}\\right]_{{{lo}}}^{{{hi}}} = {A.subs(x, hi)} - {pr(int(A.subs(x, lo)))} = {v}$.")
@tpl("c_defi2", 3)
def _(R):
    a = R.randint(1, 9); k = R.randint(1, 5); o = R.choice([(a * sp.cos(x), 0, sp.pi / R.choice([2, 6, 3, 4])), (a * sp.sin(x), 0, sp.pi / R.choice([1, 2, 3])), (a * sp.exp(x), 0, sp.log(k + 1)), (a / x, 1, sp.E ** k), (2 * a * sp.sqrt(x) * 3 / 2, 0, k * k), (a * sp.sec(x) ** 2, 0, sp.pi / R.choice([4, 3])), (a / x ** 2, 1, k + 1)]); A = sp.integrate(o[0], x); v = sp.nsimplify(sp.simplify(A.subs(x, o[2]) - A.subs(x, o[1]))); W = [A.subs(x, o[2]), o[0].subs(x, o[2]) - (o[0].subs(x, o[1])), -v, 2 * v, v + a]
    return Q(rf"$\int_{{{tx(o[1])}}}^{{{tx(o[2])}}} {tx(o[0])}\,dx =$", v, [sp.simplify(z) for z in W], f"An antiderivative is ${tx(A)}$. Its change over the interval is {X(v)}.")
@tpl("c_sub1", 1)
def _(R):
    a, b = R.randint(2, 7), nz(R, -7, 7); n_ = R.randint(2, 6); U = poly([a, b]); w = R.choice([0, 1, 2, 3]); q = lambda z: fr(F(1, a * z))
    f, r, W = [(rf"({U})^{n_}", rf"\frac{{({U})^{{{n_ + 1}}}}}{{{a * (n_ + 1)}}}", [rf"\frac{{({U})^{{{n_ + 1}}}}}{{{n_ + 1}}}", rf"{a * n_}({U})^{{{n_ - 1}}}", rf"\frac{{{a}({U})^{{{n_ + 1}}}}}{{{n_ + 1}}}"]), (rf"\cos({U})", rf"\frac{{1}}{{{a}}}\sin({U})", [rf"\sin({U})", rf"{a}\sin({U})", rf"-\frac{{1}}{{{a}}}\sin({U})"]), (rf"e^{{{U}}}", rf"\frac{{1}}{{{a}}}e^{{{U}}}", [rf"e^{{{U}}}", rf"{a}e^{{{U}}}", rf"\frac{{1}}{{{a + 1}}}e^{{{U}}}"]), (rf"\frac{{1}}{{{U}}}", rf"\frac{{1}}{{{a}}}\ln|{U}|", [rf"\ln|{U}|", rf"{a}\ln|{U}|", rf"-\frac{{1}}{{{a}({U})^2}}"])][w]
    return mc(rf"$\int {f}\,dx =$", f"${r} + C$", [f"${z} + C$" for z in W], f"Let $u = {U}$, then $du = {a}\\,dx$.")
@tpl("c_sub2", 2)
def _(R):
    p = R.choice([2, 3, 4]); c = nz(R, -9, 9); k = R.randint(1, 5); I = f"x^{p} {sg(c)}"; m = k * p; xp = "x" if p == 2 else f"x^{p - 1}"; w = R.choice([0, 1, 2, 3]); n_ = R.randint(2, 5)
    f, r, W = [(rf"{m}{xp}\,e^{{{I}}}", rf"{co(k, '')}e^{{{I}}}", [rf"{m}e^{{{I}}}", rf"{co(k, '')}x^{p}e^{{{I}}}", rf"{m}{xp}e^{{{I}}}"]), (rf"\frac{{{m}{xp}}}{{{I}}}", rf"{co(k, '')}\ln|{I}|", [rf"{m}\ln|{I}|", rf"{co(k, '')}({I})^{{-2}}", rf"\frac{{{k}x^{p}}}{{{I}}}"]), (rf"{m}{xp}\cos({I})", rf"{co(k, '')}\sin({I})", [rf"{m}\sin({I})", rf"-{co(k, '')}\sin({I})", rf"{co(k, '')}x^{p}\sin({I})"]), (rf"{m * (n_ + 1)}{xp}({I})^{n_}", rf"{co(k, '')}({I})^{{{n_ + 1}}}", [rf"{k * (n_ + 1)}({I})^{{{n_ + 1}}}", rf"{m}({I})^{{{n_ + 1}}}", rf"{co(k, '')}x^{p}({I})^{{{n_ + 1}}}"])][w]
    return mc(rf"$\int {f}\,dx =$", f"${r} + C$", [f"${z} + C$" for z in W], f"Let $u = {I}$, then $du = {p}{xp}\\,dx$.")
@tpl("c_sub3", 3)
def _(R):
    a = R.randint(0, 2); b = a + R.randint(1, 2); c = R.randint(1, 6); k = R.randint(1, 4); w = R.choice([0, 1]); u0, u1 = a * a + c, b * b + c
    if w: return mc(rf"The substitution $u = x^2 + {c}$ changes $\int_{{{a}}}^{{{b}}} {2 * k}x(x^2 + {c})^3\,dx$ into", rf"$\int_{{{u0}}}^{{{u1}}} {co(k, '')}u^3\,du$", [rf"$\int_{{{a}}}^{{{b}}} {co(k, '')}u^3\,du$", rf"$\int_{{{u0}}}^{{{u1}}} {2 * k}u^3\,du$", rf"$\int_{{{a}}}^{{{b}}} {2 * k}u^3\,du$"], f"$du = 2x\\,dx$, and the limits change too: $u({a}) = {u0}$, $u({b}) = {u1}$.")
    v = F(u1 ** 3 - u0 ** 3, 3) * k; return Q(rf"$\int_{{{a}}}^{{{b}}} {2 * k}x(x^2 + {c})^2\,dx =$", v, [2 * v, F(b ** 3 - a ** 3, 3) * k, F(u1 ** 3, 3) * k, v / 2], rf"$u = x^2 + {c}$: $\int_{{{u0}}}^{{{u1}}} {co(k, '')}u^2\,du = {fr(v)}$.")
@tpl("c_sub_trig", 2)
def _(R):
    n_, k = R.randint(2, 6), R.randint(1, 4); w = R.choice([0, 1, 2, 3]); m = (n_ + 1) * k; f, r, W = [(rf"{m}\sin^{n_} x \cos x", rf"{co(k, '')}\sin^{{{n_ + 1}}} x", [rf"{co(k, '')}\cos^{{{n_ + 1}}} x", rf"{m}\sin^{{{n_ + 1}}} x", rf"-{co(k, '')}\sin^{{{n_ + 1}}} x"]), (rf"{m}\cos^{n_} x \sin x", rf"-{co(k, '')}\cos^{{{n_ + 1}}} x", [rf"{co(k, '')}\cos^{{{n_ + 1}}} x", rf"-{co(k, '')}\sin^{{{n_ + 1}}} x", rf"-{m}\cos^{{{n_ + 1}}} x"]), (rf"{m}\tan^{n_} x \sec^2 x", rf"{co(k, '')}\tan^{{{n_ + 1}}} x", [rf"{m}\tan^{{{n_ + 1}}} x", rf"{co(k, '')}\sec^{{{n_ + 1}}} x", rf"-{co(k, '')}\tan^{{{n_ + 1}}} x"]), (rf"\frac{{{m}(\ln x)^{n_}}}{{x}}", rf"{co(k, '')}(\ln x)^{{{n_ + 1}}}", [rf"{m}(\ln x)^{{{n_ + 1}}}", rf"{co(k, '')}\ln(x^{{{n_ + 1}}})" if k > 1 or n_ else "", rf"\frac{{{k}(\ln x)^{{{n_ + 1}}}}}{{x^2}}"])][w]
    return mc(rf"$\int {f}\,dx =$", f"${r} + C$", [f"${z} + C$" for z in W], rf"Let $u = {[chr(92) + 'sin x', chr(92) + 'cos x', chr(92) + 'tan x', chr(92) + 'ln x'][w]}$." + (" Then $du = -\\sin x\\,dx$." if w == 1 else ""))

# ---- 7 differential equations ----
def field(f):
    s = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            try: m = float(f(i, j))
            except ZeroDivisionError: m = None
            if m is None: s.append((i, j - 0.32, i, j + 0.32)); continue
            h = 0.32 / (1 + m * m) ** 0.5; s.append((i - h, j - m * h, i + h, j + m * h))
    return s
FLD = [("x", lambda a, b: a), ("y", lambda a, b: b), ("x + y", lambda a, b: a + b), ("x - y", lambda a, b: a - b), ("-x", lambda a, b: -a), ("-y", lambda a, b: -b), (r"-\frac{x}{y}", lambda a, b: -a / b), (r"\frac{x}{y}", lambda a, b: a / b), ("xy", lambda a, b: a * b), ("x^2", lambda a, b: a * a), ("1 - y", lambda a, b: 1 - b), ("y - 1", lambda a, b: b - 1), (r"\frac{x}{2}", lambda a, b: a / 2), ("y^2", lambda a, b: b * b), ("2 - x", lambda a, b: 2 - a), (r"\frac{y}{2}", lambda a, b: b / 2), ("x + 1", lambda a, b: a + 1), ("-xy", lambda a, b: -a * b), ("y - x", lambda a, b: b - a), ("1 + y", lambda a, b: 1 + b)]
@tpl("c_slope_match", 2)
def _(R):
    i = R.randrange(len(FLD)); k = R.choice([1, 1, 2, F(1, 2)]); n_, f = FLD[i]; o = R.sample([z for j, z in enumerate(FLD) if j != i], 3); a = lambda s: "$" + rf"\frac{{dy}}{{dx}} = {s}" + "$"
    return mc(f"The slope field of which differential equation is shown?", a(n_), [a(z[0]) for z in o], f"Check a few points, for example $(1, 1)$: the slope there is ${dec(f(1, 1))}$, and at $(-2, 1)$ it is ${dec(f(-2, 1))}$. Look where the segments are horizontal.", g=plot((-3.6, 3.6), (-3.6, 3.6), segs=field(f)))
@tpl("c_slope_pt", 1)
def _(R):
    a, b = nz(R, -4, 4), nz(R, -4, 4); p, q = nz(R, -3, 3), nz(R, -3, 3); E, v, W = R.choice([(f"{co(p)} {'+' if q > 0 else '-'} {co(abs(q), 'y')}", p * a + q * b, [p * b + q * a, p * a - q * b, p + q]), (rf"{co(p, 'xy')}", p * a * b, [p * a + b, -p * a * b, a * b if p != 1 else a + b]), (rf"\frac{{{co(p)}}}{{y}}", F(p * a, b), [F(p * b, a), F(-p * a, b), p * a * b]), (f"{co(p, 'x^2')} {'+' if q > 0 else '-'} {co(abs(q), 'y')}", p * a * a + q * b, [2 * p * a + q, p * a * a - q * b, p * a + q * b])])
    return Q(rf"In the slope field of $\frac{{dy}}{{dx}} = {E}$, what is the slope of the segment at $({a}, {b})$?", v, W + [v + 1], f"Substitute $x = {a}$, $y = {b}$: ${fr(v)}$.")
@tpl("c_slope_horiz", 2)
def _(R):
    a, b = nz(R, -5, 5), nz(R, -4, 4); w = R.choice([0, 1, 2])
    E, r, W = [(f"y {sg(-a)}", f"$y = {a}$", [f"$x = {a}$", f"$y = {-a}$", "$y = x$"]), (f"{co(abs(b))} {sg(-a * abs(b))}", f"$x = {a}$", [f"$y = {a}$", f"$x = {-a}$", "$x = 0$"]), (f"{co(b)} + y", f"$y = {co(-b)}$", [f"$y = {co(b)}$", f"$x = {co(-b, 'y')}$" if abs(b) != 1 else "$x = 1$", "$y = 0$"])][w]
    return mc(rf"In the slope field of $\frac{{dy}}{{dx}} = {E}$, along which line are all the segments horizontal?", r, W, "The slope must be 0. Solve this for the line.")
@tpl("c_slope_sol", 2)
def _(R):
    k = R.randint(2, 6); o = R.choice([(rf"\frac{{dy}}{{dx}} = {k}y", rf"$y = e^{{{k}x}}$", [f"$y = {k}e^x$", rf"$y = e^{{-{k}x}}$", f"$y = x^{k}$"], rf"$y' = {k}e^{{{k}x}} = {k}y$"), (rf"\frac{{dy}}{{dx}} = -{k}y", rf"$y = e^{{-{k}x}}$", [rf"$y = e^{{{k}x}}$", f"$y = -{k}e^x$", rf"$y = \frac{{1}}{{x^{k}}}$"], rf"$y' = -{k}e^{{-{k}x}} = -{k}y$"), (rf"\frac{{d^2y}}{{dx^2}} = -{k * k}y", rf"$y = \sin {k}x$", [rf"$y = e^{{{k}x}}$", rf"$y = \sin x$", rf"$y = {k}\cos x$"], rf"$y'' = -{k * k}\sin {k}x = -{k * k}y$"), (rf"x\frac{{dy}}{{dx}} = {k}y", f"$y = x^{k}$", [rf"$y = e^{{{k}x}}$", f"$y = {k}x$", rf"$y = \ln({k}x)$"], rf"$x \cdot {k}x^{{{k - 1}}} = {k}x^{k} = {k}y$"), (rf"\frac{{dy}}{{dx}} = y + {k}", f"$y = e^x - {k}$", [f"$y = e^x + {k}$", rf"$y = e^{{{k}x}}$", f"$y = {k}e^x$"], rf"$y' = e^x = (e^x - {k}) + {k}$")])
    return mc(f"Which function is a solution of ${o[0]}$?", o[1], o[2], f"Check: {o[3]}.")
@tpl("c_sep1", 2)
def _(R):
    p = R.choice([1, 2, 3]); k = R.randint(1, 4); m = k * (p + 1); w = R.choice([0, 1, 2]); xp = "x" if p == 1 else f"x^{p}"; XP = f"x^{p + 1}"
    E, r, W, e = [(rf"{m}{xp}y", rf"y = Ae^{{{co(k, XP)}}}", [rf"y = {co(k, XP)} + C", rf"y = e^{{{co(k, XP)}}} + C", rf"y = Ae^{{{m}{xp}}}"], rf"\frac{{dy}}{{y}} = {m}{xp}\,dx"), (rf"\frac{{{m}{xp}}}{{y}}", rf"y^2 = {2 * k}{XP} + C", [rf"y^2 = {co(k, XP)} + C", rf"y = {2 * k}{XP} + C", rf"\ln|y| = {co(k, XP)} + C"], rf"y\,dy = {m}{xp}\,dx"), (rf"{m}{xp}y^2", rf"y = -\frac{{1}}{{{co(k, XP)} + C}}", [rf"y = \frac{{1}}{{{co(k, XP)} + C}}", rf"y = Ae^{{{co(k, XP)}}}", rf"y^3 = {co(k, XP)} + C"], rf"\frac{{dy}}{{y^2}} = {m}{xp}\,dx")][w]
    return mc(rf"The general solution of $\frac{{dy}}{{dx}} = {E}$ is", f"${r}$", [f"${z}$" for z in W], f"Separate the variables: ${e}$. Integrate both sides.")
@tpl("c_sep2", 2)
def _(R):
    k = R.randint(1, 4); y0 = nz(R, -5, 6); w = R.choice([0, 1]); 
    if w: return mc(rf"If $\frac{{dy}}{{dx}} = {2 * k}xy$ and $y(0) = {y0}$, then $y =$", rf"${co(y0, '')}e^{{{co(k, 'x^2')}}}$", [rf"$e^{{{co(k, 'x^2')}}} {sg(y0 - 1) if y0 != 1 else '+ 1'}$", rf"${co(k, 'x^2')} {sg(y0)}$", rf"${co(y0, '')}e^{{{2 * k}x}}$"], rf"$\ln|y| = {co(k, 'x^2')} + C$, so $y = Ae^{{{co(k, 'x^2')}}}$ and $A = y(0) = {y0}$.")
    a = R.randint(1, 5); c = a * a; X0 = R.randint(1, 4); v2 = c + k * X0 * X0; s = R.choice([1, -1]); return Q(rf"If $\frac{{dy}}{{dx}} = \frac{{{co(k)}}}{{y}}$ and $y(0) = {s * a}$, what is $y({X0})$?", s * sp.sqrt(v2), [-s * sp.sqrt(v2), s * sp.Integer(v2), s * sp.sqrt(c + 2 * k * X0 * X0), s * sp.Integer(a + k * X0)], f"$y\\,dy = {co(k)}\\,dx$, $y^2 = {co(k, 'x^2')} + {c}$. At $x = {X0}$, $y^2 = {v2}$, and $y$ keeps the sign of $y(0)$.")
@tpl("c_sep3", 3)
def _(R):
    a = R.randint(2, 9); b = R.choice([z for z in range(0, 12) if z != a]); k = R.randint(1, 4); w = R.choice([0, 1]); D = b - a
    if w: return mc(rf"If $\frac{{dy}}{{dt}} = {-k}(y - {a})$ and $y(0) = {b}$, then $y =$".replace("-1(", "-("), rf"${a} {'+' if D > 0 else '-'} {co(abs(D), '')}e^{{-{co(k, 't')}}}$", [rf"${a} {'-' if D > 0 else '+'} {co(abs(D), '')}e^{{-{co(k, 't')}}}$", rf"${b}e^{{-{co(k, 't')}}}$" if b else rf"${a}e^{{-{co(k, 't')}}}$", rf"${a} {'+' if D > 0 else '-'} {co(abs(D), '')}e^{{{co(k, 't')}}}$"], rf"$\frac{{dy}}{{y - {a}}} = {-k}\,dt$, $y - {a} = Ae^{{-{co(k, 't')}}}$, $A = {b} - {a} = {D}$.")
    return Q(rf"$\frac{{dy}}{{dt}} = {co(k, '')}({a} - y)$ and $y(0) = {b}$. What is $\lim_{{t \to \infty}} y(t)$?", a, [b, 0 if b else k + a, a + b if b else 2 * a, r"$\infty$"] , f"The solution is ${a} {sg(D)}e^{{-{co(k, 't')}}}$, and the exponential term tends to 0.")
@tpl("c_exp1", 1)
def _(R):
    P = R.randint(2, 30) * 10; T_ = R.randint(2, 9); m = R.choice([2, 3]); k = R.randint(2, 4); w = R.choice([0, 1])
    if w: return Q(f"A population grows at a rate proportional to its size. It is {P} at first and {P * m} after {T_} hours. What is it after {k * T_} hours?", P * m ** k, [P * m * k, P + k * P * (m - 1), P * m ** (k + 1), P * (m + k)], f"It is multiplied by {m} every {T_} hours: ${P} \\cdot {m}^{k} = {P * m ** k}$.", pos=1)
    return mc(rf"If $\frac{{dP}}{{dt}} = kP$, $P(0) = {P}$ and $P({T_}) = {P * m}$, then $k =$", rf"$\frac{{\ln {m}}}{{{T_}}}$", [rf"$\ln {m * T_}$" if m * T_ != m else "$1$", rf"${T_}\ln {m}$", rf"$\frac{{{m}}}{{{T_}}}$"], rf"$P = {P}e^{{kt}}$, $e^{{{T_}k}} = {m}$, $k = \frac{{\ln {m}}}{{{T_}}}$.")
@tpl("c_half", 2)
def _(R):
    h = R.randint(2, 40); k = R.randint(2, 5); w = R.choice([0, 1, 2]); A = R.randint(1, 12) * 2 ** k
    if w == 0: return mc(f"A radioactive substance decays by $\\frac{{dA}}{{dt}} = -kA$ and has a half-life of {h} years. What is $k$?", rf"$\frac{{\ln 2}}{{{h}}}$", [rf"$-\frac{{\ln 2}}{{{h}}}$", rf"${h}\ln 2$", rf"$\frac{{1}}{{{2 * h}}}$"], rf"$\frac{{1}}{{2}} = e^{{-{h}k}}$, $k = \frac{{\ln 2}}{{{h}}}$.")
    if w == 1: return Q(f"The half-life of a substance is {h} days. Of {A} grams, how many grams are left after {k * h} days?", F(A, 2 ** k), [F(A, 2 * k), F(A, k) if k != 2 else F(A, 8), F(A, 2 ** (k - 1)), F(A, 2 ** (k + 1))], f"{k} half-lives pass: ${A} : 2^{k} = {A // 2 ** k}$.", pos=1)
    return Q(f"The half-life of a substance is {h} days. After how many days is $\\frac{{1}}{{{2 ** k}}}$ of it left?", k * h, [2 ** k * h, (k - 1) * h if k > 2 else 3 * h, F(h, k), (k + 1) * h], rf"$\frac{{1}}{{{2 ** k}}} = \left(\frac{{1}}{{2}}\right)^{k}$, so {k} half-lives pass.", pos=1)
@tpl("c_exp_model", 2)
def _(R):
    k = R.randint(2, 9); o = R.choice([("The rate of change of the temperature $T$ is proportional to the difference between $T$ and the room temperature {a}.", r"\frac{{dT}}{{dt}} = k(T - {a})", [r"\frac{{dT}}{{dt}} = kT - {a}", r"\frac{{dT}}{{dt}} = \frac{{k}}{{T - {a}}}", r"\frac{{dT}}{{dt}} = k(t - {a})"]), ("The number $N$ of people who know a rumor grows at a rate proportional to the product of $N$ and the number who do not know it. There are {a} people in all.", r"\frac{{dN}}{{dt}} = kN({a} - N)", [r"\frac{{dN}}{{dt}} = k({a} - N)", r"\frac{{dN}}{{dt}} = kN", r"\frac{{dN}}{{dt}} = \frac{{kN}}{{{a} - N}}"]), ("The depth $h$ of water in a tank falls at a rate proportional to the square root of the depth. At the start $h = {a}$.", r"\frac{{dh}}{{dt}} = -k\sqrt{{h}}", [r"\frac{{dh}}{{dt}} = -k\sqrt{{t}}", r"\frac{{dh}}{{dt}} = -\frac{{k}}{{\sqrt{{h}}}}", r"\frac{{dh}}{{dt}} = -kh^2"]), ("The rate at which a quantity $Q$ changes is inversely proportional to $Q$, and $Q(0) = {a}$.", r"\frac{{dQ}}{{dt}} = \frac{{k}}{{Q}}", [r"\frac{{dQ}}{{dt}} = kQ", r"\frac{{dQ}}{{dt}} = \frac{{k}}{{t}}", r"\frac{{dQ}}{{dt}} = k - Q"])]); a = R.randint(16, 30) if "temperature" in o[0] else R.randint(3, 60) * 5
    return mc(o[0].format(a=a) + " Which differential equation describes this ($k > 0$ or $k < 0$ is a constant)?", "$" + o[1].format(a=a) + "$", ["$" + z.format(a=a) + "$" for z in o[2]], "“Proportional to” means “a constant times”; “inversely proportional to” means “a constant divided by”.")

# ---- 8 applications ----
@tpl("c_avgval", 1)
def _(R):
    a = R.randint(-2, 2); b = a + R.randint(1, 4); p, q, r0 = R.choice([0, 3, 6]), nz(R, -3, 4) * 2, R.randint(-5, 6); e = p * x ** 2 + q * x + r0; I = sp.integrate(e, (x, a, b)); v = I / (b - a)
    return Q(f"What is the average value of $f(x) = {tx(e)}$ on $[{a}, {b}]$?", v, [I if b - a > 1 else v + 2, (e.subs(x, a) + e.subs(x, b)) / 2, (e.subs(x, b) - e.subs(x, a)) / sp.Integer(b - a), v + 1], rf"$\frac{{1}}{{{b} - {pr(a)}}}\int_{{{a}}}^{{{b}}} f(x)\,dx = \frac{{{tx(I)}}}{{{b - a}}} = {tx(v)}$.")
@tpl("c_avgval2", 2)
def _(R):
    a = R.randint(1, 9); k = R.randint(1, 4); o = R.choice([(a * sp.sin(x), 0, sp.pi), (a * sp.cos(x), 0, sp.pi / 2), (a * sp.exp(x), 0, sp.Integer(k)), (a / x, 1, sp.E), (3 * a * sp.sqrt(x), 0, sp.Integer(k * k)), (a * x ** 3, 0, sp.Integer(k))]); I = sp.integrate(o[0], (x, o[1], o[2])); v = sp.simplify(I / (o[2] - o[1]))
    return Q(rf"What is the average value of $y = {tx(o[0])}$ on the interval $[{o[1]}, {tx(o[2])}]$?", v, [I, v / 2, (o[0].subs(x, o[1]) + o[0].subs(x, o[2])) / 2 if o[1] or not o[0].has(1 / x) else 2 * v, 2 * v, v + a], rf"The integral over the interval is {X(I)}. Divide it by the length ${tx(o[2] - o[1])}$.")
@tpl("c_avg_inv", 2)
def _(R):
    a = R.randint(-4, 4); b = a + R.randint(2, 9); m = nz(R, -7, 9); k = R.randint(2, 4); w = R.random() < 0.5
    return Q(rf"The average value of $f$ on $[{a}, {b}]$ is {m}. What is $\int_{{{a}}}^{{{b}}} {co(k, '') if w else ''}f(x)\,dx$?", m * (b - a) * (k if w else 1), [m, F(m, b - a), m * (a + b) if a + b != b - a else m + 1, m * (b - a + 1), m * (b - a) if w else -m * (b - a)], rf"The integral is the average value times the length: ${m} \cdot {b - a} = {m * (b - a)}$" + (f", times {k}." if w else "."))
@tpl("c_motint1", 2)
def _(R):
    a, b = R.randint(1, 3), R.randint(-6, 6); T_ = R.randint(1, 4); x0 = R.randint(-9, 9); v = 3 * a * t ** 2 + 2 * b * t; D = a * T_ ** 3 + b * T_ ** 2; w = R.random() < 0.6
    return Q(f"A particle moves along a line with velocity $v(t) = {tx(v)}$ and is at $x = {x0}$ when $t = 0$. What is its position at $t = {T_}$?" if w else f"A particle moves along a line with velocity $v(t) = {tx(v)}$. What is its displacement from $t = 0$ to $t = {T_}$?", D + x0 if w else D, [D if w else v.subs(t, T_), v.subs(t, T_) + x0, D - x0 if w else D + T_, sp.diff(v, t).subs(t, T_), D + x0 + 1], rf"$\int_0^{T_} v(t)\,dt = {D}$." + (f" Add the starting position: ${D + x0}$." if w else ""))
@tpl("c_dist", 3)
def _(R):
    p = R.randint(1, 4); T_ = p + R.randint(1, 4); k = R.choice([2, 4, 6]); h = k // 2; I1, I2 = h * p * p, h * (T_ - p) ** 2
    return Q(f"A particle moves with velocity $v(t) = {k}t - {k * p}$. What total distance does it travel from $t = 0$ to $t = {T_}$?", I1 + I2, [abs(I2 - I1) if I1 != I2 else 0, I2, I1, k * T_ - k * p], rf"$v$ changes sign at $t = {p}$. $\int_0^{p} |v|\,dt = {I1}$, $\int_{p}^{{{T_}}} |v|\,dt = {I2}$.", pos=1 if I1 != I2 else None)
@tpl("c_dist_graph", 2)
def _(R):
    a, b, c = R.randint(1, 5), R.randint(1, 5), R.choice([2, 4]); d1, d2 = 2 * a, None; ts = [(0, 0), (2, a), (4, 0), (4 + c, -b), (4 + 2 * c if c == 2 else 8, 0) if c == 2 else (8, -b)]; A1 = F(4 * a, 2); A2 = F(4 * b, 2) if c == 2 else F(4 * b, 2); w = R.random() < 0.5
    if c == 4: ts = [(0, 0), (2, a), (4, 0), (8, -b)]
    return Q(f"The graph shows the velocity of a particle in meters per second. What is the {'total distance it travels' if w else 'displacement'} from $t = 0$ to $t = 8$, in meters?", A1 + A2 if w else A1 - A2, [A1 - A2 if w else A1 + A2, A1, A2, 2 * (A1 + A2)], f"The triangle above the axis has area {A1}, the one below has area {A2}. " + ("Distance adds them." if w else "Displacement subtracts the second."), g=plot((0, 8), (-6, 6), [ts], xl="t", yl="v"))
@tpl("c_flow", 2)
def _(R):
    V = R.randint(5, 60); a, b = R.randint(1, 4), R.randint(1, 9); out = R.randint(1, 6); T_ = R.randint(2, 5); r = V + a * T_ ** 2 + b * T_ - out * T_
    return Q(f"A tank holds {V} liters. Water flows in at $R(t) = {2 * a}t + {b}$ liters per minute and out at {out} liters per minute. How many liters are in the tank at $t = {T_}$?", r, [r - V, V + a * T_ ** 2 + b * T_, V + 2 * a * T_ + b - out, r + out], rf"${V} + \int_0^{T_} ({2 * a}t + {b} - {out})\,dt = {r}$.", pos=1)
@tpl("c_area1", 2)
def _(R):
    p = R.randint(-4, 3); q = p + R.randint(1, 6); s = F((q - p) ** 3, 6); w = R.choice([0, 1, 2]); k = R.randint(1, 3)
    if w == 0: return Q(f"What is the area of the region between $y = x^2$ and $y = {poly([p + q, -p * q])}$?", s, [2 * s, s / 2, F((q - p) ** 2, 2), s + 1], rf"The graphs meet at $x = {p}$ and $x = {q}$. $\int_{{{p}}}^{{{q}}} ({poly([-1, p + q, -p * q])})\,dx = {fr(s)}$.", pos=1)
    if w == 1: return Q(f"What is the area of the region between the $x$-axis and $y = {poly([-k, k * (p + q), -k * p * q])}$?", k * s, [2 * k * s, k * s / 2, F(k * (q - p) ** 2, 2), k * s + 1], rf"The graph crosses the axis at $x = {p}$ and $x = {q}$. The integral between them is ${fr(k * s)}$.", pos=1)
    a = R.randint(1, 6); return Q(rf"What is the area of the region in the first quadrant between $y = {co(a)}$ and $y = x^3$, if they meet at $x = 0$ and $x = \sqrt{{{a}}}$?".replace(r"\sqrt{1}", "1").replace(r"\sqrt{4}", "2"), F(a * a, 4), [F(a * a, 2), F(a, 4) if a > 1 else F(1, 2), F(a * a, 6), a * a], rf"$\int_0^{{\sqrt{{{a}}}}} ({co(a)} - x^3)\,dx = \frac{{{a * a}}}{{2}} - \frac{{{a * a}}}{{4}} = {fr(F(a * a, 4))}$.", pos=1)
@tpl("c_area_set", 1)
def _(R):
    a = R.randint(1, 4); b = a + R.randint(1, 4); f, g, top = R.choice([("e^x", "x", 0), (r"\ln x", "x", 1), ("x^3", r"\sqrt{x}", 0), ("2^x", "1", 0), (r"\frac{1}{x}", "x^2", 1), ("x^2 + 1", r"\sqrt{x}", 0), ("x^3", "x", 0), ("3^x", "x + 1", 0)]); a = max(a, 1); u, v = (f, g) if top == 0 else (g, f); P = lambda p: f"({p})" if "+" in p or "-" in p else p; I = lambda s: rf"$\int_{{{a}}}^{{{b}}} \left({s}\right)dx$"
    return mc(f"Which integral gives the area between $y = {f}$ and $y = {g}$ from $x = {a}$ to $x = {b}$?", I(f"{u} - {P(v)}"), [I(f"{v} - {P(u)}"), I(f"{u} + {P(v)}"), rf"$\pi\int_{{{a}}}^{{{b}}} \left({u} - {P(v)}\right)^2dx$"], f"On this interval $y = {u}$ lies above $y = {v}$. Area is the integral of top minus bottom.")
@tpl("c_area_y", 3)
def _(R):
    p = R.randint(-3, 2); q = p + R.randint(1, 5); s = F((q - p) ** 3, 6); 
    return Q(f"What is the area of the region between $x = y^2$ and $x = {poly([p + q, -p * q], 'y')}$?", s, [2 * s, s / 2, F((q - p) ** 2, 2), s + F(1, 2)], rf"The curves meet at $y = {p}$ and $y = {q}$. Integrate right minus left: $\int_{{{p}}}^{{{q}}} ({poly([-1, p + q, -p * q], 'y')})\,dy = {fr(s)}$.", pos=1)
@tpl("c_vol1", 2)
def _(R):
    b = R.randint(1, 5); k = R.randint(1, 3); pi_ = lambda v: rf"${fr(v)}\pi$" if F(v) != 1 else r"$\pi$"; w = R.choice([0, 1, 2]); e, v = [(rf"{co(k, '')}\sqrt{{x}}", F(k * k * b * b, 2)), (co(k), F(k * k * b ** 3, 3)), ("x^2" if k == 1 else f"{k}x^2", F(k * k * b ** 5, 5))][w]
    return mc(f"The region between $y = {e}$ and the $x$-axis from $x = 0$ to $x = {b}$ is rotated about the $x$-axis. What is the volume of the solid?", pi_(v), [pi_(2 * v), pi_(v / 2), d(v), pi_(v + 1)], rf"$V = \pi\int_0^{b} \left({e}\right)^2dx = {fr(v)}\pi$.")
@tpl("c_washer", 3)
def _(R):
    k = R.randint(1, 5); w = R.choice([0, 1]); pi_ = lambda v: rf"${fr(v)}\pi$" if F(v) != 1 else r"$\pi$"
    # between y = kx and y = x^2, 0..k
    v = F(k ** 5, 3) - F(k ** 5, 5)
    if w: return mc(f"The region between $y = {co(k)}$ and $y = x^2$ is rotated about the $x$-axis. What is the volume?", pi_(v), [pi_(F(k ** 5, 30)), pi_(F(k ** 3, 6)), pi_(F(8 * k ** 5, 15)), pi_(F(k ** 5, 3))], rf"$V = \pi\int_0^{k} \left(({co(k)})^2 - (x^2)^2\right)dx = {fr(v)}\pi$.")
    c = R.randint(1, 4); I = lambda s: rf"$\pi\int_0^{k} \left({s}\right)dx$"; return mc(f"The region between $y = {co(k)}$ and $y = x^2$ is rotated about the line $y = {-c}$. Which integral gives the volume?", I(rf"({co(k)} + {c})^2 - (x^2 + {c})^2"), [I(rf"({co(k)} - {c})^2 - (x^2 - {c})^2"), I(rf"({co(k)} - x^2 + {c})^2"), I(rf"({co(k)})^2 - (x^2)^2 + {c * c}")], f"Distances to the line $y = {-c}$ are ${co(k)} + {c}$ (outer) and $x^2 + {c}$ (inner).")
@tpl("c_cross", 2)
def _(R):
    k = R.randint(1, 6); w = R.choice(["squares", "semicircles", "equilateral triangles", "isosceles right triangles with a leg in the base"]); L_ = R.choice([0, 1]); I2 = F(k * k, 2) if L_ == 0 else F(k ** 3, 3); side = r"\sqrt{x}" if L_ == 0 else "x"; c, cs = {"squares": (1, ""), "semicircles": (sp.pi / 8, r"\frac{\pi}{8}"), "equilateral triangles": (sp.sqrt(3) / 4, r"\frac{\sqrt{3}}{4}"), "isosceles right triangles with a leg in the base": (sp.Rational(1, 2), r"\frac{1}{2}")}[w]; v = c * sp.Rational(I2.numerator, I2.denominator)
    return Q(f"The base of a solid is the region between $y = {side}$, the $x$-axis and $x = {k}$. Cross sections perpendicular to the $x$-axis are {w}. What is the volume?", v, [sp.Rational(I2.numerator, I2.denominator) if c != 1 else sp.pi * sp.Rational(I2.numerator, I2.denominator), 2 * v, v / 2, 4 * v], rf"The side of each section is ${side}$, its area is ${cs}({side})^2$. $V = {cs}\int_0^{k} ({side})^2dx = {tx(v)}$.")

# ---- free response: a model answer and nine points to check yourself against ----
def frq(stem, parts, pts, **k): return openq(stem, "\n\n".join(f"**({'abcdef'[i]})** {z}" for i, z in enumerate(parts)), pts, **k)
@tpl("c_frq_rate", 3)
def _(R):
    a, b, c = R.randint(1, 3), R.randint(2, 9), R.randint(5, 40); T_ = R.choice([4, 6]); o = a * T_ // 2 * 2 + R.randint(1, 3) * 2 - 2; o = 2 * a * R.randint(1, T_ - 1) + b - 0
    # inflow 2a t + b... use inflow R=b (const) + 2at, outflow constant o
    t0 = F(o - b, 2 * a); A = lambda z: c + a * z * z + (b - o) * z
    if A(t0) <= 0 or t0 <= 0: return None
    I = a * T_ ** 2 + b * T_; return frq(f"Rainwater flows into a barrel at the rate $R(t) = {2 * a}t + {b}$ liters per hour, and water leaks out at a constant {o} liters per hour. At $t = 0$ the barrel holds {c} liters.\n\n**(a)** How many liters of rainwater flow into the barrel during $0 \\le t \\le {T_}$?\n\n**(b)** Is the amount of water in the barrel increasing or decreasing at $t = {T_}$? Give a reason.\n\n**(c)** Write an expression for $A(t)$, the amount of water in the barrel at time $t$.\n\n**(d)** At what time on $0 \\le t \\le {T_}$ is the amount of water the least, and what is that amount? Justify your answer.",
        [rf"$\int_0^{T_} ({2 * a}t + {b})\,dt = \left[{co(a, 't^2')} + {b}t\right]_0^{T_} = {I}$ liters.", f"$R({T_}) = {2 * a * T_ + b}$ and the leak is {o} liters per hour. ${2 * a * T_ + b} > {o}$, so the amount is increasing.", rf"$A(t) = {c} + \int_0^t ({2 * a}x + {b} - {o})\,dx = {poly([a, b - o, c], 't')}$.", rf"$A'(t) = {poly([2 * a, b - o], 't')} = 0$ at $t = {fr(t0)}$. $A(0) = {c}$, $A\left({fr(t0)}\right) = {fr(A(t0))}$, $A({T_}) = {A(T_)}$. The least amount is ${fr(A(t0))}$ liters at $t = {fr(t0)}$."],
        ["(a) The integral of $R(t)$ with the right limits", f"(a) The answer {I} with units", "(b) Compares the two rates at the given time", "(b) The conclusion “increasing” follows from the comparison", "(c) The initial amount is included", "(c) The integral of (rate in − rate out)", "(d) Sets $A'(t) = 0$", "(d) Finds the critical time", "(d) Compares the values at the critical time and at both endpoints"])
@tpl("c_frq_table", 2)
def _(R):
    ts = [0]; 
    for _i in range(4): ts.append(ts[-1] + R.randint(1, 4))
    vs = [R.randint(4, 30)]
    for _i in range(4): vs.append(vs[-1] + R.randint(1, 9))
    i = R.randint(1, 2); dx = [q - p for p, q in zip(ts, ts[1:])]; L_ = sum(h * v for h, v in zip(dx, vs)); tp = sum(F(h * (p + q), 2) for h, p, q in zip(dx, vs, vs[1:])); s = F(vs[i + 1] - vs[i], dx[i]); mid = F(ts[i] + ts[i + 1], 2); E_ = ts[-1]
    tab = "\n\n| $t$ (seconds) | " + " | ".join(map(str, ts)) + " |\n|" + "---|" * 6 + "\n| $v(t)$ (meters per second) | " + " | ".join(map(str, vs)) + " |\n\n"
    return frq(f"A cyclist moves along a straight road. The velocity $v(t)$ is a differentiable, strictly increasing function. Selected values are given in the table." + tab + f"**(a)** Use the table to estimate $v'({dec(mid)})$. Show the work, and give the units.\n\n**(b)** Use a left Riemann sum with the four subintervals in the table to approximate $\\int_0^{{{E_}}} v(t)\\,dt$.\n\n**(c)** Is the approximation in part (b) an overestimate or an underestimate? Give a reason.\n\n**(d)** Explain the meaning of $\\frac{{1}}{{{E_}}}\\int_0^{{{E_}}} v(t)\\,dt$ in this situation.\n\n**(e)** Must there be a time in $(0, {E_})$ when the acceleration equals ${fr(F(vs[-1] - vs[0], E_))}$? Justify your answer.",
        [rf"$v'({dec(mid)}) \approx \frac{{{vs[i + 1]} - {vs[i]}}}{{{ts[i + 1]} - {ts[i]}}} = {fr(s)}$ meters per second per second.", "$" + " + ".join(rf"{h} \cdot {v}" for h, v in zip(dx, vs)) + f" = {L_}$ meters.", "An underestimate, because $v$ is increasing: on each subinterval the left value is the smallest.", f"It is the average velocity of the cyclist, in meters per second, over the first {E_} seconds.", rf"Yes. $v$ is differentiable, so the mean value theorem applies: there is a time $c$ with $v'(c) = \frac{{{vs[-1]} - {vs[0]}}}{{{E_}}} = {fr(F(vs[-1] - vs[0], E_))}$."],
        ["(a) The difference quotient with the two nearest values", "(a) The answer with units m/s²", "(b) The left sum is set up with the right widths", f"(b) The answer {L_}", "(c) “Underestimate”", "(c) The reason: $v$ is increasing", "(d) “Average velocity” with the time interval and units", "(e) States that $v$ is differentiable (and so continuous)", "(e) Names or uses the mean value theorem correctly"])
@tpl("c_frq_area", 3)
def _(R):
    k = R.randint(1, 5); c = R.randint(1, 4); A = F(k ** 3, 6); V = F(k ** 5, 3) - F(k ** 5, 5); sq_ = F(k ** 5, 30)
    return frq(f"Let $S$ be the region enclosed by the graphs of $y = {co(k)}$ and $y = x^2$. No calculator is allowed.\n\n**(a)** Find the area of $S$.\n\n**(b)** Find the volume of the solid generated when $S$ is rotated about the $x$-axis.\n\n**(c)** Write, but do not evaluate, an integral for the volume of the solid generated when $S$ is rotated about the line $y = {-c}$.\n\n**(d)** $S$ is the base of a solid whose cross sections perpendicular to the $x$-axis are squares. Find the volume of this solid.",
        [rf"The graphs meet at $x = 0$ and $x = {k}$. $\int_0^{k} ({co(k)} - x^2)\,dx = \frac{{{k ** 3}}}{{2}} - \frac{{{k ** 3}}}{{3}} = {fr(A)}$.", rf"$\pi\int_0^{k} \left(({co(k)})^2 - (x^2)^2\right)dx = {fr(V)}\pi$.", rf"$\pi\int_0^{k} \left(({co(k)} + {c})^2 - (x^2 + {c})^2\right)dx$.", rf"$\int_0^{k} ({co(k)} - x^2)^2\,dx = {fr(sq_)}$."],
        ["(a) The integrand: top minus bottom", "(a) The limits of integration", f"(a) The answer", "(b) The integrand: outer radius squared minus inner radius squared", "(b) The answer with $\\pi$", "(c) Both radii are measured from the new axis", "(c) The constant $\\pi$ and the limits", "(d) The integrand is the side squared", "(d) The answer"])
@tpl("c_frq_de", 3)
def _(R):
    k = R.randint(1, 3); y0 = R.choice([1, 2, 3, 4, 5, -1, -2, -3]); h = F(1, 10) * R.choice([1, 2]); m = 2 * k * 1 * y0
    return frq(rf"Consider the differential equation $\frac{{dy}}{{dx}} = {2 * k}xy$." + f"\n\n**(a)** Find the slopes of the slope field at the points $(0, 1)$, $(1, 1)$ and $(-1, 2)$.\n\n**(b)** Let $y = f(x)$ be the solution with $f(1) = {y0}$. Write an equation of the line tangent to its graph at $x = 1$ and use it to approximate $f({dec(1 + h)})$.\n\n**(c)** Find $\\frac{{d^2y}}{{dx^2}}$ in terms of $x$ and $y$.\n\n**(d)** Find the particular solution $y = f(x)$ with $f(1) = {y0}$.",
        [f"$0$, ${2 * k}$ and ${-4 * k}$.", rf"$\frac{{dy}}{{dx}} = {2 * k} \cdot 1 \cdot {pr(y0)} = {m}$: $y = {y0} + {pr(m)}(x - 1)$, $f({dec(1 + h)}) \approx {dec(y0 + m * h)}$.", rf"$\frac{{d^2y}}{{dx^2}} = {2 * k}y + {2 * k}x\frac{{dy}}{{dx}} = {2 * k}y + {4 * k * k}x^2y$.", rf"$\frac{{dy}}{{y}} = {2 * k}x\,dx$, $\ln|y| = {co(k, 'x^2')} + C$. From $f(1) = {y0}$: $C = {'0' if abs(y0) == 1 else chr(92) + 'ln ' + str(abs(y0))} - {k}$. $y = {co(y0, '')}e^{{{co(k, 'x^2')} - {k}}}$."],
        ["(a) All three slopes", "(b) The slope of the tangent line", "(b) The approximation", "(c) The product rule", "(c) $\\frac{dy}{dx}$ is replaced by its expression", "(d) The variables are separated", "(d) Both antiderivatives", "(d) The constant $C$ and the initial condition", "(d) The solution is solved for $y$"])
@tpl("c_frq_motion", 2)
def _(R):
    p, q = sorted(R.sample(range(1, 7), 2)); k = 1 if (p + q) % 2 == 0 else 2; x0 = R.randint(-6, 9); v = sp.expand(3 * k * (t - p) * (t - q)); X_ = sp.integrate(v, t) + x0; T_ = q + R.randint(1, 2); P = [int(X_.subs(t, z)) for z in (0, p, q, T_)]; D = sum(abs(b - a) for a, b in zip(P, P[1:])); tm = R.choice([z for z in range(0, T_ + 1) if z not in (p, q) and 2 * z != p + q]); vv, aa = v.subs(t, tm), sp.diff(v, t).subs(t, tm)
    return frq(f"For $0 \\le t \\le {T_}$, a particle moves along the $x$-axis with velocity $v(t) = {tx(v)}$. At $t = 0$ it is at $x = {x0}$.\n\n**(a)** When is the particle moving to the left?\n\n**(b)** Find the acceleration at $t = {tm}$. Is the speed increasing or decreasing at that time? Give a reason.\n\n**(c)** Find the position $x(t)$.\n\n**(d)** Find the total distance traveled from $t = 0$ to $t = {T_}$.",
        [f"$v(t) = {3 * k}(t - {p})(t - {q}) < 0$ for ${p} < t < {q}$.", f"$a(t) = {tx(sp.diff(v, t))}$, $a({tm}) = {aa}$. $v({tm}) = {vv}$. The signs are {'the same, so the speed is increasing' if vv * aa > 0 else 'different, so the speed is decreasing'}.", rf"$x(t) = {x0} + \int_0^t v(z)\,dz = {tx(X_)}$.", f"$x(0) = {P[0]}$, $x({p}) = {P[1]}$, $x({q}) = {P[2]}$, $x({T_}) = {P[3]}$. The distance is $|{P[1]} - {pr(P[0])}| + |{P[2]} - {pr(P[1])}| + |{P[3]} - {pr(P[2])}| = {D}$."],
        ["(a) $v(t) = 0$ is solved", "(a) The interval with a reason (the sign of $v$)", "(b) The acceleration", "(b) The signs of $v$ and $a$ are compared", "(b) The conclusion about speed", "(c) The antiderivative", "(c) The initial position is used", "(d) The path is split where $v$ changes sign", "(d) The answer"])
@tpl("c_frq_graph", 3)
def _(R):
    p, q = R.sample(range(2, 6), 2); a, b = R.randint(2, 5), R.randint(2, 5); c = R.randint(-5, 9); e1 = 2; z1 = 2 * e1; z2 = z1 + 2 * 2; pts = [(0, 0), (e1, a), (z1, 0), (z1 + 2, -b), (z2, 0)]; S1, S2 = F(z1 * a, 2), F(4 * b, 2); G = [c, c + F(e1 * a, 2), c + S1, c + S1 - F(2 * b, 2), c + S1 - S2]
    return frq(f"The graph of $f'$, the derivative of a continuous function $f$, consists of line segments and is shown for $0 \\le x \\le {z2}$. It is known that $f(0) = {c}$.\n\n**(a)** Find $f({z1})$ and $f({z2})$.\n\n**(b)** On which interval is $f$ increasing? Give a reason.\n\n**(c)** On which intervals is the graph of $f$ concave down? Give a reason.\n\n**(d)** Find the absolute maximum of $f$ on $[0, {z2}]$. Justify your answer.",
        [rf"$f({z1}) = {c} + \int_0^{z1} f'(x)\,dx = {c} + {S1} = {G[2]}$. $f({z2}) = {G[2]} - {S2} = {G[4]}$.", f"On $[0, {z1}]$, because $f'(x) > 0$ there.", f"On $({e1}, {z1 + 2})$, because $f'$ is decreasing there.", f"$f'$ changes from positive to negative at $x = {z1}$. $f(0) = {c}$, $f({z1}) = {G[2]}$, $f({z2}) = {G[4]}$. The absolute maximum is {G[2]}."],
        ["(a) Uses $f(b) = f(a) + \\int_a^b f'(x)\\,dx$", "(a) $f$ at the first point", "(a) $f$ at the second point", "(b) The interval", "(b) The reason: $f' > 0$", "(c) The interval", "(c) The reason: $f'$ is decreasing", "(d) The critical point is found", "(d) The values at the critical point and the endpoints are compared"], g=plot((0, z2), (-6, 6), [pts], dots=pts, yl="f'"))
