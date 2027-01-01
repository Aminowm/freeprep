"""AP Calculus BC: the topics that AB does not have. Every answer is computed twice where a formula could be mistyped."""
from math import factorial, comb
import sympy as sp
from .core import *
from .algebra import nz
from .calc import x, y, t, tx, X, n, Q, frq
th = sp.Symbol("theta")
DIV = "It diverges"
def chk(f, v, a, b, var=x): assert abs(float(sp.Integral(f, (var, a, b)).evalf(12)) - float(v)) < 1e-6, (f, v, a, b); return v
def same_der(G, f, var=x):
    for p in (0.37, 1.91): assert abs(float(sp.diff(G, var).subs(var, p) - f.subs(var, p))) < 1e-7, (G, f)
    return G
def lim(v): return str(v) if 0 <= v < 10 else f"{{{v}}}"
def cf(v): v = F(v); return "" if v == 1 else "-" if v == -1 else fr(v)
def rep(k, *xs): return [z for z in xs if z is not None and z != k]
def ln(v): return rf"\ln {fr(v)}" if F(v).denominator == 1 else rf"\ln\left({fr(v)}\right)"

# ---- 6.3 integration by parts ----
@tpl("b_parts_u", 1)
def _(R):
    k = R.randint(2, 9); m = R.randint(2, 6); f, u, dv, W = R.choice([(rf"x\,e^{{{k}x}}", "x", rf"e^{{{k}x}}\,dx", [(rf"e^{{{k}x}}", r"x\,dx"), (rf"x\,e^{{{k}x}}", "dx"), (f"{k}x", r"e^x\,dx")]), (rf"x\cos {k}x", "x", rf"\cos {k}x\,dx", [(rf"\cos {k}x", r"x\,dx"), (rf"x\cos {k}x", "dx"), (r"\cos x", rf"{k}x\,dx")]), (rf"x^{m}\ln x", r"\ln x", rf"x^{m}\,dx", [(rf"x^{m}", r"\ln x\,dx"), (rf"x^{m}\ln x", "dx"), ("x", rf"x^{{{m - 1}}}\ln x\,dx")]), (rf"\ln {k}x", rf"\ln {k}x", "dx", [("1", rf"\ln {k}x\,dx"), (f"{k}x", rf"\ln x\,dx"), (r"\ln x", rf"{k}\,dx")]), (r"\arctan %dx" % k, r"\arctan %dx" % k, "dx", [("1", r"\arctan %dx\,dx" % k), ("x", r"\arctan %d\,dx" % k), (r"\arctan x", rf"{k}\,dx")])])
    s = lambda a, b: f"$u = {a}$, $dv = {b}$"
    return mc(rf"Which choice makes $\displaystyle\int {f}\,dx$ easy to find by integration by parts?", s(u, dv), [s(*z) for z in W], f"$u$ should become simpler when it is differentiated, and $dv$ must be easy to integrate. With $u = {u}$ the new integral $\\int v\\,du$ is simpler than the old one.")
@tpl("b_parts1", 1)
def _(R):
    a = R.choice([-5, -4, -3, -2, 2, 3, 4, 5]); c = R.randint(1, 6); w = R.randrange(3)
    if w == 0: f = c * x * sp.exp(a * x); G = c * sp.exp(a * x) * (x / a - sp.Rational(1, a * a)); s = rf"{co(c)}e^{{{a}x}}"; g = lambda p, q: rf"{cf(F(c, a) * p)}xe^{{{a}x}} {'+' if q > 0 else '-'} {cf(abs(q))}e^{{{a}x}} + C"; r = g(1, F(-c, a * a)); W = [g(1, F(c, a * a)), g(a, F(-c)), g(1, F(-c, a) if abs(a) != 1 else F(c, 7))]
    elif w == 1: a = abs(a); f = c * x * sp.cos(a * x); G = sp.Rational(c, a) * x * sp.sin(a * x) + sp.Rational(c, a * a) * sp.cos(a * x); g = lambda p, q: rf"{cf(p)}x\sin {a}x {'+' if q > 0 else '-'} {cf(abs(q))}\cos {a}x + C"; s = rf"{co(c)}\cos {a}x"; r = g(F(c, a), F(c, a * a)); W = [g(F(c, a), F(-c, a * a)), g(F(-c, a), F(c, a * a)), g(F(c * a), F(c))]
    else: a = abs(a); f = c * x * sp.sin(a * x); G = -sp.Rational(c, a) * x * sp.cos(a * x) + sp.Rational(c, a * a) * sp.sin(a * x); g = lambda p, q: rf"{cf(p)}x\cos {a}x {'+' if q > 0 else '-'} {cf(abs(q))}\sin {a}x + C"; s = rf"{co(c)}\sin {a}x"; r = g(F(-c, a), F(c, a * a)); W = [g(F(c, a), F(-c, a * a)), g(F(-c, a), F(-c, a * a)), g(F(-c * a), F(c))]
    same_der(G, f); return mc(rf"$\displaystyle\int {s}\,dx =$", f"${r}$", [f"${z}$" for z in W], rf"Take $u = {co(c)}$ and $dv$ = the rest. Then $\int u\,dv = uv - \int v\,du$. Differentiate the answer to check the signs.")
@tpl("b_parts2", 2)
def _(R):
    w = R.randrange(4); k = R.randint(1, 4); c = R.randint(1, 5)
    if w == 0: v = c; f = c * x * sp.exp(x); return Q(rf"$\displaystyle\int_0^1 {co(c)}e^x\,dx =$", chk(f, v, 0, 1), rep(v, c * sp.E, c * (sp.E - 1), 0, c * (2 * sp.E - 1)), rf"$\left[{co(c)}e^x - {co(c, '')}e^x\right]_0^1 = 0 - (-{c}) = {c}$." if c > 1 else r"$\left[xe^x - e^x\right]_0^1 = 0 - (-1) = 1$.")
    if w == 1: v = sp.Rational(c, k) * sp.pi; f = c * x * sp.sin(k * x); v = v if k % 2 else -v; return Q(rf"$\displaystyle\int_0^{{\pi}} {co(c)}\sin {co(k)}\,dx =$", chk(f, v, 0, sp.pi), rep(v, -v, 0, 2 * v, sp.Rational(2 * c, k * k)), rf"$\left[-{fr(F(c, k)) if F(c, k) != 1 else ''}x\cos {co(k)} + {fr(F(c, k * k)) if c != k * k else ''}\sin {co(k)}\right]_0^{{\pi}} = {tx(v)}$.")
    if w == 2: k = R.choice([1, 2, 3, 4, 6]); v = sp.Rational(c, k) * sp.pi / 2 * sp.sin(k * sp.pi / 2) + sp.Rational(c, k * k) * (sp.cos(k * sp.pi / 2) - 1); f = c * x * sp.cos(k * x); return Q(rf"$\displaystyle\int_0^{{\pi/2}} {co(c)}\cos {co(k)}\,dx =$", chk(f, v, 0, sp.pi / 2), rep(v, -v, sp.Rational(c, k) * sp.pi / 2, 0, v + 1, sp.Rational(c, k * k)), rf"$uv - \int v\,du$ with $u = {co(c)}$ and $v = {fr(F(1, k)) if k > 1 else ''}\sin {co(k)}$ gives ${tx(v)}$.")
    m = R.randint(1, 4); v = c * (sp.Rational(1, m + 1) * sp.E ** (m + 1) - sp.Rational(1, (m + 1) ** 2) * sp.E ** (m + 1) + sp.Rational(1, (m + 1) ** 2)); f = c * x ** m * sp.log(x); chk(f, v, 1, sp.E)
    fm = lambda a, b: f"$\\frac{{{fr(a)}e^{{{m + 1}}} {sg(b)}}}{{{(m + 1) ** 2}}}$".replace("1e^", "e^") if a != 11 else None
    return mc(rf"$\displaystyle\int_1^e {co(c, 'x' if m == 1 else f'x^{m}')}\ln x\,dx =$", fm(c * m, c), [fm(c * m, -c), fm(c * (m + 2), c), fm(c * (m + 1), c)], rf"$u = \ln x$ and $v = \frac{{x^{{{m + 1}}}}}{{{m + 1}}}$: $\left[\frac{{x^{{{m + 1}}}\ln x}}{{{m + 1}}} - \frac{{x^{{{m + 1}}}}}{{{(m + 1) ** 2}}}\right]_1^e$, multiplied by {c}.")
@tpl("b_parts_tab", 2)
def _(R):
    a, b = 0, R.randint(1, 5); fa, fb, ga, gb = [R.randint(-4, 8) for _ in range(4)]; I = nz(R, -9, 12); v = fb * gb - fa * ga - I
    return Q(rf"The functions $f$ and $g$ have continuous derivatives. $f({a}) = {fa}$, $f({b}) = {fb}$, $g({a}) = {ga}$, $g({b}) = {gb}$, and $\int_{a}^{b} f'(x)g(x)\,dx = {I}$. What is $\int_{a}^{b} f(x)g'(x)\,dx$?", v, rep(v, fb * gb - fa * ga + I, I - fb * gb + fa * ga, fb * gb + fa * ga - I, -I, v + 3), rf"$\int_{a}^{b} fg'\,dx = f({b})g({b}) - f({a})g({a}) - \int_{a}^{b} f'g\,dx = {fb * gb} - {pr(fa * ga)} - {pr(I)} = {v}$.")
@tpl("b_parts_twice", 3)
def _(R):
    a = R.choice([-3, -2, -1, 1, 2, 3]); f = x ** 2 * sp.exp(a * x); E = "e^{%s}" % co(a)
    g = lambda p, q, r: rf"{fr(p) if p not in (1, -1) else '-' if p == -1 else ''}x^2{E} {'+' if q > 0 else '-'} {fr(abs(q)) if abs(q) != 1 else ''}x{E} {'+' if r > 0 else '-'} {fr(abs(r)) if abs(r) != 1 else ''}{E} + C"; A, B, D = F(1, a), F(-2, a * a), F(2, a ** 3)
    G = sp.exp(a * x) * (x ** 2 * sp.Rational(1, a) - x * sp.Rational(2, a * a) + sp.Rational(2, a ** 3)); same_der(G, f)
    return mc(rf"$\displaystyle\int x^2{E}\,dx =$", f"${g(A, B, D)}$", [f"${z}$" for z in dict.fromkeys([g(A, -B, D), g(A, B, -D), g(A, -B, -D), g(-A, B, D)])], rf"Use integration by parts twice. The powers of $x$ are differentiated ($x^2, 2x, 2$), the exponential is integrated, and the signs alternate $+, -, +$.")
@tpl("b_parts_ln", 2)
def _(R):
    b = R.randint(2, 6); k = R.randint(1, 5); f = k * sp.log(x); v = k * (b * sp.log(b) - b + 1); chk(f, v, 1, b); s = lambda p, q: rf"${p}\ln {b} {sg(q)}$"
    return mc(rf"$\displaystyle\int_1^{lim(b)} {co(k, '')}\ln x\,dx =$", s(k * b, -k * (b - 1)), [s(k * b, -k * b), s(k * b, k * (b - 1)), s(k, 0) if False else s(k * b, -k * (b + 1)), rf"${fr(F(k, b))}$"], rf"$u = \ln x$, $dv = dx$: $\int \ln x\,dx = x\ln x - x + C$. From 1 to {b}: ${b}\ln {b} - {b} + 1$" + (f", multiplied by {k}." if k > 1 else "."))

# ---- 6.4 partial fractions ----
def two(R, lo=-5, hi=6):
    while True:
        a, b = R.randint(lo, hi), R.randint(lo, hi)
        if a != b: return a, b
lin = lambda a: "x" if a == 0 else f"x {sg(-a)}"
par = lambda a: "x" if a == 0 else f"({lin(a)})"
@tpl("b_pf_dec", 1)
def _(R):
    a, b = two(R); A, B = nz(R, -6, 7), nz(R, -6, 7)
    if A == B or A + B == 0: return None
    N = [A + B, -A * b - B * a]; first = R.random() < .5; r, o = (A, B) if first else (B, A); return Q(rf"$\displaystyle\frac{{{poly(N)}}}{{{par(a)}{par(b)}}} = \frac{{A}}{{{lin(a)}}} + \frac{{B}}{{{lin(b)}}}$. What is ${'A' if first else 'B'}$?", r, [o, -r, A + B, r + 1, -o], f"Cover the factor ${par(a if first else b)}$ and put $x = {a if first else b}$ in the rest: ${'A' if first else 'B'} = {r}$." )
def logs(A, a, B, b):
    """A ln|x-a| + B ln|x-b|"""
    p = lambda k, c: rf"{fr(abs(k)) if abs(k) != 1 else ''}\ln|{lin(c)}|"; return ("-" if A < 0 else "") + p(A, a) + (" + " if B > 0 else " - ") + p(B, b) + " + C"
@tpl("b_pf_int", 2)
def _(R):
    a, b = two(R); A, B = nz(R, -5, 6), nz(R, -5, 6)
    if A == B or A + B == 0 or -A * b - B * a == 0: return None
    N = poly([A + B, -A * b - B * a]); same_der(A * sp.log(sp.Abs(x - a)) if False else A * sp.log((x - a) ** 2) / 2 + B * sp.log((x - b) ** 2) / 2, sp.Rational(1) * ((A + B) * x - A * b - B * a) / ((x - a) * (x - b)))
    return mc(rf"$\displaystyle\int \frac{{{N}}}{{{par(a)}{par(b)}}}\,dx =$", f"${logs(A, a, B, b)}$", [f"${z}$" for z in (logs(B, a, A, b), logs(A, a, -B, b), rf"\ln|{par(a)}{par(b)}| + C")], rf"$\frac{{{N}}}{{{par(a)}{par(b)}}} = \frac{{{A}}}{{{lin(a)}}} {'+' if B > 0 else '-'} \frac{{{abs(B)}}}{{{lin(b)}}}$. Each part gives a logarithm.")
@tpl("b_pf_expand", 2)
def _(R):
    a, b = two(R, -6, 6); k = R.randint(1, 4) * (b - a) if R.random() < .5 else R.randint(1, 6); A = F(k, a - b)
    if a + b == 0 and False: return None
    D = poly([1, -a - b, a * b]); hi, lo = max(a, b), min(a, b); K = F(k, hi - lo); s = lambda c, p, q: rf"${fr(c) if c != 1 else ''}\ln\left|\frac{{{lin(p)}}}{{{lin(q)}}}\right| + C$"
    return mc(rf"$\displaystyle\int \frac{{{k}}}{{{D}}}\,dx =$", s(K, hi, lo), [s(K, lo, hi), s(F(k), hi, lo) if K != k else s(F(k, 2), hi, lo), rf"${fr(k) if k > 1 else ''}\ln|{D}| + C$", s(K * 2, hi, lo)], rf"${D} = {par(hi)}{par(lo)}$ and $\frac{{{k}}}{{{par(hi)}{par(lo)}}} = {fr(K) if K != 1 else ''}\left(\frac{{1}}{{{lin(hi)}}} - \frac{{1}}{{{lin(lo)}}}\right)$.")
@tpl("b_pf_def", 2)
def _(R):
    b = R.randint(1, 5); c = R.randint(1, 5); lo = R.randint(1, 3); hi = lo + R.randint(1, 4); k = c * b; f = k / (x * (x + b)); ra = F(hi * (lo + b), lo * (hi + b)); v = c * sp.log(sp.Rational(ra.numerator, ra.denominator)); chk(f, v, lo, hi); s = lambda q, m=c: f"${co(m, '')}{ln(q)}$"
    return mc(rf"$\displaystyle\int_{{{lo}}}^{{{hi}}} \frac{{{k}}}{{x(x + {b})}}\,dx =$", s(ra), rep(s(ra), s(1 / ra), s(F(hi, lo)), s(F(hi + b, lo + b)), s(ra, k) if b > 1 else s(ra, k + 1)), rf"$\frac{{{k}}}{{x(x + {b})}} = {co(c, '')}\left(\frac{{1}}{{x}} - \frac{{1}}{{x + {b}}}\right)$, so the integral is ${co(c, '')}\left[\ln\frac{{x}}{{x + {b}}}\right]_{{{lo}}}^{{{hi}}} = {co(c, '')}{ln(ra)}$.")
@tpl("b_pf_long", 3)
def _(R):
    a, b = two(R, -4, 4); q = R.randint(1, 4); A, B = nz(R, -4, 5), nz(R, -4, 5)
    if A == B or A + B == 0: return None
    N = sp.expand(q * (x - a) * (x - b) + A * (x - b) + B * (x - a)); G = q * x + A * sp.log((x - a) ** 2) / 2 + B * sp.log((x - b) ** 2) / 2; same_der(G, N / ((x - a) * (x - b))); D = poly([1, -a - b, a * b])
    return mc(rf"$\displaystyle\int \frac{{{tx(N)}}}{{{D}}}\,dx =$", f"${co(q)} {'+ ' if A > 0 else ''}{logs(A, a, B, b)}$".replace("x -", "x - ", 1).replace("-  ", "- "), [f"${z}$" for z in (logs(A, a, B, b), f"{co(q)} {'+ ' if B > 0 else ''}{logs(B, a, A, b)}".replace("x -", "x - ", 1).replace("-  ", "- "), rf"{co(q)} + \ln|{D}| + C")], f"The degrees are equal, so divide first: the quotient is {q}. Then split the remainder: $\\frac{{{poly([A + B, -A * b - B * a])}}}{{{D}}} = \\frac{{{A}}}{{{lin(a)}}} {'+' if B > 0 else '-'} \\frac{{{abs(B)}}}{{{lin(b)}}}$.")

# ---- 6.5 improper integrals ----
@tpl("b_imp_p", 1)
def _(R):
    k = R.randint(1, 9); p = R.choice([F(1, 2), F(2, 3), F(1), F(3, 2), F(4, 3), F(2), F(3), F(4), F(5)]); e = "x" if p == 1 else f"x^{p}" if p.denominator == 1 else rf"x^{{{p}}}"; v = F(k) / (p - 1) if p > 1 else None
    return mc(rf"$\displaystyle\int_1^\infty \frac{{{k}}}{{{e}}}\,dx$", "diverges" if v is None else f"converges to ${fr(v)}$", rep(None, "diverges" if v is not None else f"converges to ${k}$", f"converges to ${fr(F(k) / p)}$" if v != F(k) / p else f"converges to ${fr(F(k) / p + 1)}$", f"converges to ${fr(F(k) / (p + 1))}$", "converges to $0$"), (f"$p = {fr(p)} \\le 1$, so the integral grows without bound." if v is None else f"$p = {fr(p)} > 1$, so the integral converges to $\\frac{{{k}}}{{p - 1}} = {fr(v)}$."))
@tpl("b_imp_exp", 1)
def _(R):
    a, k, b = R.randint(2, 9), R.randint(1, 12), R.choice([0, 0, 1, 2]); v = F(k, a); s = lambda c, sgn="-": f"${fr(c) if b == 0 or c != 1 else ''}" + (f"e^{{{sgn}{a * b}}}$" if b else "$")
    return mc(rf"$\displaystyle\int_{b}^\infty {co(k, '')}e^{{-{a}x}}\,dx =$", s(v), [s(F(k * a)), DIV, s(-v), s(F(k)) if v != k else s(F(k + 1))], rf"$\lim_{{N \to \infty}} \left[-{fr(v)}e^{{-{a}x}}\right]_{b}^N = 0 + {fr(v)}" + (f"e^{{-{a * b}}}$." if b else "$."))
@tpl("b_imp_xexp", 2)
def _(R):
    a, k = R.randint(1, 8), R.randint(1, 9); v = F(k, a * a); chk(k * x * sp.exp(-a * x), v, 0, 60); return Q(rf"$\displaystyle\int_0^\infty {co(k)}e^{{-{co(a)}}}\,dx =$", v, [DIV, F(k, a), -v, F(2 * k, a ** 3), 0], rf"By parts, $\int_0^N {co(k)}e^{{-{co(a)}}}\,dx = \left[-{fr(F(k, a)) if k != a else ''}xe^{{-{co(a)}}} - {fr(v) if v != 1 else ''}e^{{-{co(a)}}}\right]_0^N \to {fr(v)}$, because $xe^{{-{co(a)}}} \to 0$.")
@tpl("b_imp_atan", 2)
def _(R):
    a, k = R.randint(1, 7), R.randint(1, 8); w = R.random() < .3; v = sp.Rational(k, a) * sp.pi / (1 if w else 2); return Q(rf"$\displaystyle\int_{{{'-' + chr(92) + 'infty' if w else 0}}}^\infty \frac{{{k}}}{{x^2 + {a * a}}}\,dx =$", v, rep(v, v * 2, v / 2, v * a if a > 1 else v * 3, DIV), rf"An antiderivative is ${fr(F(k, a)) if k != a else ''}\arctan{chr(92)}frac{{x}}{{{a}}}$." .replace(r"\frac{x}{1}", " x") + f" The arctangent tends to $\\frac{{\\pi}}{{2}}$" + (" on the right and to $-\\frac{\\pi}{2}$ on the left." if w else "."))
@tpl("b_imp_disc", 2)
def _(R):
    k = R.randint(1, 6); w = R.randrange(4); m = R.randint(1, 5)
    if w == 0: v = 2 * k * m; return Q(rf"$\displaystyle\int_0^{lim(m * m)} \frac{{{k}}}{{\sqrt{{x}}}}\,dx =$", v, [DIV, k * m, F(k, m) if m > 1 else k + 7, 2 * k * m * m if m > 1 else v + 1], rf"The function is unbounded at 0: $\lim_{{a \to 0^+}} \left[{2 * k}\sqrt{{x}}\right]_a^{lim(m * m)} = {v}$.")
    if w == 1: v = F(3 * k * m * m, 2); return Q(rf"$\displaystyle\int_0^{lim(m ** 3)} \frac{{{k}}}{{\sqrt[3]{{x}}}}\,dx =$", v, [DIV, 3 * k * m * m, F(3 * k * m, 2) if m > 1 else k, F(2 * k * m * m, 3)], rf"$\lim_{{a \to 0^+}} \left[{fr(F(3 * k, 2))}x^{{2/3}}\right]_a^{lim(m ** 3)} = {fr(v)}$.")
    p = R.choice([1, 2, 3]); lo, hi = (0, m) if w == 2 else (-m, m + 1); e = "x" if p == 1 else f"x^{p}"; naive = F(-k, 1) if p == 2 else 0
    return mc(rf"$\displaystyle\int_{lim(lo)}^{lim(hi)} \frac{{{k}}}{{{e}}}\,dx$", "diverges", ["equals $0$", f"equals ${fr(F(k, hi))}$", f"equals ${fr(F(-k, hi) - (F(k, m) if lo else 0))}$", f"equals ${k * hi}$"], f"The function is unbounded at $x = 0$, and $\\int_0^1 \\frac{{dx}}{{x^p}}$ diverges for $p \\ge 1$. Substituting the limits without looking at $x = 0$ gives a wrong number.")
@tpl("b_imp_which", 2)
def _(R):
    a = R.randint(2, 9); good = [rf"\int_1^\infty \frac{{dx}}{{x^{{{1 + R.randint(1, 4)}}}}}", rf"\int_0^\infty e^{{-{a}x}}\,dx", rf"\int_0^1 \frac{{{a}}}{{\sqrt{{x}}}}\,dx", rf"\int_0^\infty \frac{{{a}}}{{1 + x^2}}\,dx", rf"\int_1^\infty \frac{{{a}}}{{x\sqrt{{x}}}}\,dx"]; bad = [rf"\int_1^\infty \frac{{{a}}}{{x}}\,dx", rf"\int_0^1 \frac{{{a}}}{{x^2}}\,dx", rf"\int_1^\infty \frac{{{a}}}{{\sqrt{{x}}}}\,dx", rf"\int_0^\infty \frac{{{a}x}}{{1 + x^2}}\,dx", rf"\int_0^\infty e^{{{a}x}}\,dx", rf"\int_0^1 \frac{{{a}}}{{x}}\,dx"]; w = R.random() < .5; A, B = (good, bad) if w else (bad, good); f = lambda z: f"$\\displaystyle {z}$"
    return mc(f"Which of these integrals {'converges' if w else 'diverges'}?", f(R.choice(A)), [f(z) for z in R.sample(B, 3)], r"$\int_1^\infty \frac{dx}{x^p}$ converges for $p > 1$, $\int_0^1 \frac{dx}{x^p}$ converges for $p < 1$, and $e^{-ax}$ with $a > 0$ goes to 0 fast enough.")
@tpl("b_imp_pf", 3)
def _(R):
    b, c, lo = R.randint(1, 5), R.randint(1, 4), R.randint(1, 4); k = b * c; q = F(lo + b, lo); s = lambda z, m=c: f"${co(m, '')}{ln(z)}$"
    return mc(rf"$\displaystyle\int_{{{lo}}}^\infty \frac{{{k}}}{{x(x + {b})}}\,dx =$", s(q), rep(s(q), DIV, s(1 / q), s(q, k) if b > 1 else s(q, k + 1), f"${fr(F(k, lo))}$"), rf"$\frac{{{k}}}{{x(x + {b})}} = {co(c, '')}\left(\frac{{1}}{{x}} - \frac{{1}}{{x + {b}}}\right)$, so the value is ${co(c, '')}\lim_{{N \to \infty}} \left[\ln\frac{{x}}{{x + {b}}}\right]_{{{lo}}}^N = {co(c, '')}\left(0 - \ln{fr(1 / q)}\right) = {co(c, '')}{ln(q)}$.")

# ---- 7.2 Euler's method ----
def slope(R):
    """dy/dx as text and as a function."""
    p, q, c = nz(R, -3, 4), nz(R, -3, 4), R.randint(-4, 5); k = R.randrange(4)
    if k == 0: return f"{co(p)} {'+' if q > 0 else '-'} {co(abs(q), 'y')}", lambda a, b: p * a + q * b
    if k == 1: return f"{co(p, 'xy')}", lambda a, b: p * a * b
    if k == 2: return f"{co(p)} {'+' if q > 0 else '-'} {co(abs(q), 'y')}" + (f" {sg(c)}" if c else ""), lambda a, b: p * a + q * b + c
    return f"{co(p, 'y')} {'+' if q > 0 else '-'} {co(abs(q), 'x^2')}", lambda a, b: p * b + q * a * a
D_ = lambda v: f"${dec(v)}$"
@tpl("b_eul1", 1)
def _(R):
    e, f = slope(R); a, b = R.randint(-2, 3), R.randint(-3, 5); h = R.choice([F(1, 10), F(1, 5), F(1, 2), F(1, 4)]); m = f(a, b); v = b + h * m
    if m == 0: return None
    return mc(rf"Let $y = f(x)$ be the solution of $\frac{{dy}}{{dx}} = {e}$ with $f({a}) = {b}$. What is the approximation of $f({dec(a + h)})$ by Euler's method with one step?", D_(v), [D_(z) for z in dict.fromkeys([F(b + m), b - h * m, h * m, v + h]) if z != v], f"The slope at $({a}, {b})$ is ${m}$. ${b} + {dec(h)} \\cdot {pr(m)} = {dec(v)}$.")
@tpl("b_eul2", 2)
def _(R):
    e, f = slope(R); a, b = R.randint(-1, 2), R.randint(-2, 4); h = R.choice([F(1, 2), F(1, 5), F(1, 10), F(1)]); m1 = f(a, b); y1 = b + h * m1; m2 = f(a + h, y1); v = y1 + h * m2
    if m1 == 0 or m2 == 0 or len(dec(v)) > 8: return None
    return mc(rf"Let $y = f(x)$ be the solution of $\frac{{dy}}{{dx}} = {e}$ with $f({a}) = {b}$. Euler's method starts at $x = {a}$ and takes two steps of size {dec(h)}. What approximation of $f({dec(a + 2 * h)})$ does it give?", D_(v), [D_(z) for z in dict.fromkeys([b + 2 * h * m1, y1, y1 + h * f(a, y1), y1 + h * f(a + h, b), v + h]) if z != v], f"Step 1: the slope is ${dec(m1)}$, so $y_1 = {b} + {dec(h)} \\cdot {'(' + dec(m1) + ')' if m1 < 0 else dec(m1)} = {dec(y1)}$. Step 2: the slope at $({dec(a + h)}§{dec(y1)})$ is ${dec(m2)}$, so $y_2 = {dec(v)}$.")
@tpl("b_eul_tab", 2)
def _(R):
    a = R.randint(0, 3); h = R.choice([F(1, 2), F(1), F(2), F(1, 5)]); y0 = R.randint(-5, 9); m = [nz(R, -6, 8) for _ in range(4)]; v = y0 + h * (m[0] + m[1] + m[2]); xs = [a + i * h for i in range(4)]
    return mc(f"Selected values of $f'$, the derivative of $f$, are given, and $f({a}) = {y0}$.\n\n| $x$ | " + " | ".join(dec(z) for z in xs) + " |\n|---|---|---|---|---|\n| $f'(x)$ | " + " | ".join(map(str, m)) + f" |\n\nWhat is the approximation of $f({dec(xs[3])})$ by Euler's method with three steps of equal size?", D_(v), [D_(z) for z in dict.fromkeys([y0 + h * sum(m[1:]), y0 + h * sum(m), y0 + sum(m[:3]), h * sum(m[:3]), v + h]) if z != v], f"Each step uses the slope at its **left** end: ${y0} + {dec(h) if h != 1 else ''}({m[0]} {sg(m[1])} {sg(m[2])}) = {dec(v)}$. The last slope is not used.")
@tpl("b_eul_over", 2)
def _(R):
    k = R.randint(2, 9); inc, up_ = R.random() < .5, R.random() < .5; a = R.randint(0, 4); s1, s2 = ("positive" if inc else "negative"), ("positive" if up_ else "negative")
    r = f"It is less than $f({a + 1})$, because the graph lies above its tangent lines" if up_ else f"It is greater than $f({a + 1})$, because the graph lies below its tangent lines"
    W = [f"It is greater than $f({a + 1})$, because the graph lies below its tangent lines" if up_ else f"It is less than $f({a + 1})$, because the graph lies above its tangent lines", f"It is less than $f({a + 1})$, because $f'$ is {s1}" if not up_ else f"It is greater than $f({a + 1})$, because $f'$ is {s1}", f"It is equal to $f({a + 1})$, because the steps are small"]
    return mc(f"On the interval $[{a}, {a + 1}]$, $f'(x)$ is {s1} and $f''(x)$ is {s2}. Euler's method starts at the point $({a}, f({a}))$ and uses {k} equal steps to approximate $f({a + 1})$. What is true of the approximation?", r, W, f"$f'' {'>' if up_ else '<'} 0$ means that the graph is concave {'up' if up_ else 'down'} and lies {'above' if up_ else 'below'} its tangent lines. Euler's method moves along such lines, so its result is too {'small' if up_ else 'large'}. The sign of $f'$ does not matter.")
@tpl("b_eul_back", 3)
def _(R):
    k = nz(R, -6, 9); a, b = R.randint(1, 3), R.randint(1, 5); h = R.choice([F(1, 2), F(1), F(1, 5)]); m = k * a + b; v = b + h * m
    return Q(rf"Let $y = f(x)$ be the solution of $\frac{{dy}}{{dx}} = kx + y$ with $f({a}) = {b}$, where $k$ is a constant. Euler's method with one step of size {dec(h)} gives $f({dec(a + h)}) \approx {dec(v)}$. What is $k$?", k, [m, k + 1, -k, F(v - b) / a if F(v - b) / a != k else k + 2, k - 1], f"${b} + {dec(h) if h != 1 else ''}({a if a > 1 else ''}k + {b}) = {dec(v)}$, so ${a if a > 1 else ''}k + {b} = {dec(m)}$ and $k = {k}$.")

# ---- 7.4 logistic models ----
def logistic(R):
    L = R.choice([60, 80, 100, 120, 200, 240, 300, 400, 500, 600, 800, 1000, 1200, 2000]); k = R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), F(3, 10), F(1, 4), F(3, 5), F(1), F(2)]); f = R.randrange(3)
    s = [rf"{dec(k) if k != 1 else ''}P\left(1 - \frac{{P}}{{{L}}}\right)", rf"\frac{{P}}{{{L * k.denominator}}}({co(k.numerator, '') + '(' if False else ''}{k.numerator * L} - {co(k.numerator, 'P')})".replace("((", "("), rf"{dec(k) if k != 1 else ''}P - {dec(k / L, 9)}P^2"][f]; return L, k, s
WHO = ["fish in a lake", "deer in a park", "bacteria in a dish (in thousands)", "people who have heard a rumor", "rabbits on an island", "trees of a new species in a forest"]
@tpl("b_log_cap", 1)
def _(R):
    L, k, s = logistic(R); w = R.choice(WHO); P0 = R.choice([L // 10, L // 5, L // 4, L + L // 2]); a = R.random() < .5
    return Q(rf"The number $P$ of {w} satisfies $\frac{{dP}}{{dt}} = {s}$" + (rf", and $P(0) = {P0}$. What is $\displaystyle\lim_{{t \to \infty}} P(t)$?" if a else ". What is the carrying capacity?"), L, [L // 2, 2 * L, P0 if a and P0 != L // 2 else L // 4, L * k if L * k not in (L, L // 2, 2 * L) else L + 10, L // 10 * 9], f"$\\frac{{dP}}{{dt}} = 0$ for $P = 0$ and $P = {L}$. Every solution with $P(0) > 0$ approaches {L}.")
@tpl("b_log_fast", 1)
def _(R):
    L, k, s = logistic(R); w = R.choice(WHO); P0 = L // R.choice([10, 5, 20]); return Q(rf"The number $P$ of {w} satisfies $\frac{{dP}}{{dt}} = {s}$ with $P(0) = {P0}$. What is $P$ when it is growing the fastest?", L // 2, [L, P0, L // 4, F(3 * L, 4)], f"A logistic solution grows fastest at half of the carrying capacity: ${L} : 2 = {L // 2}$. The graph has its point of inflection there.")
@tpl("b_log_rate", 2)
def _(R):
    L, k, s = logistic(R); w = R.choice(WHO); v = k * L / 4; return mc(rf"The number $P$ of {w} satisfies $\frac{{dP}}{{dt}} = {s}$, where $t$ is measured in days and $P(0) < {L // 2}$. What is the greatest rate of growth, per day?", D_(v), [D_(z) for z in dict.fromkeys([F(L, 2), k * L / 2, k * L, F(L, 4), v * 3]) if z != v], f"The rate is greatest at $P = {L // 2}$: ${dec(k)} \\cdot {L // 2} \\cdot \\left(1 - \\frac{{1}}{{2}}\\right) = {dec(v)}$.")
@tpl("b_log_sol", 2)
def _(R):
    A = R.choice([1, 2, 3, 4, 5, 7, 9, 19]); P0 = R.choice([10, 20, 25, 30, 40, 50, 60]); L = P0 * (A + 1); k = R.choice([F(1, 10), F(1, 5), F(1, 2), F(3, 10), F(2, 5), F(3, 5)])
    if A == 1: return None
    f = lambda a, c, l=L: rf"$P(t) = \frac{{{l}}}{{1 + {co(a, '')}e^{{{c}t}}}}$"; return mc(rf"$\frac{{dP}}{{dt}} = {dec(k)}P\left(1 - \frac{{P}}{{{L}}}\right)$ and $P(0) = {P0}$. Which function is the solution?", f(A, f"-{dec(k)}"), [f(A, dec(k)), f(A + 1, f"-{dec(k)}"), f(P0, f"-{dec(k)}"), rf"$P(t) = {P0}e^{{{dec(k)}t}}$"], f"$P(t) = \\frac{{L}}{{1 + Ae^{{-kt}}}}$ with $L = {L}$, $k = {dec(k)}$ and $A = \\frac{{L - P(0)}}{{P(0)}} = \\frac{{{L - P0}}}{{{P0}}} = {A}$. Check: $P(0) = \\frac{{{L}}}{{{A + 1}}} = {P0}$.")
@tpl("b_log_read", 2)
def _(R):
    A = R.choice([3, 4, 5, 7, 9, 11, 19]); P0 = R.randint(2, 30); L = P0 * (A + 1); k = R.choice([F(1, 10), F(1, 5), F(1, 2), F(3, 10), F(2, 5)]); w = R.randrange(3); head = rf"A population is modeled by $P(t) = \frac{{{L}}}{{1 + {A}e^{{-{dec(k)}t}}}}$."
    if w == 0: return Q(head + " What is $P(0)$?", P0, [L, F(L, A), 0, F(L, 2)], rf"$e^0 = 1$, so $P(0) = \frac{{{L}}}{{{A + 1}}} = {P0}$.")
    if w == 1: return Q(head + r" What value does $P(t)$ approach as $t \to \infty$?", L, [P0, F(L, A), F(L, 2), L * 2], f"$e^{{-{dec(k)}t}} \\to 0$, so $P(t) \\to {L}$.")
    m = 1 / k; s = lambda z: rf"$t = {z}$"; return mc(head + " At what time is the population growing fastest?", s(rf"{fr(m)}\ln {A}"), [s(rf"{dec(k)}\ln {A}"), s(rf"\ln {A}"), s(rf"{fr(m)}\ln {A + 1}"), s(f"{fr(F(A) * m)}")], rf"At $P = {fr(F(L, 2))}$, that is, when ${A}e^{{-{dec(k)}t}} = 1$. Then $t = \frac{{\ln {A}}}{{{dec(k)}}} = {fr(m)}\ln {A}$.")
@tpl("b_log_conc", 3)
def _(R):
    L, k, s = logistic(R); c = R.randrange(3); P0 = [L // 5, L * 7 // 10, L * 3 // 2][c]; T_ = ["increasing, first concave up and then concave down", "increasing and concave down for all $t > 0$", "decreasing and concave up for all $t > 0$"]; W = T_[:c] + T_[c + 1:] + ["increasing and concave up for all $t > 0$", "decreasing and concave down for all $t > 0$"]
    return mc(rf"Let $P(t)$ be the solution of $\frac{{dP}}{{dt}} = {s}$ with $P(0) = {P0}$. The graph of $P$ is", T_[c], W[:3], f"The carrying capacity is {L} and the point of inflection lies at $P = {L // 2}$. " + [f"The solution starts below {L // 2} and passes it.", f"The solution starts between {L // 2} and {L}, so it never passes the point of inflection.", f"The solution starts above {L} and falls toward it more and more slowly."][c])

# ---- 8.3 arc length ----
@tpl("b_arc_set", 1)
def _(R):
    a = R.randint(0, 2); b = a + R.randint(1, 4); k, p = R.randint(1, 5), R.randint(2, 5); w = R.randrange(3); f, g = [(co(k, f"x^{p}"), k * x ** p), (rf"\sin {co(k)}", sp.sin(k * x)), (f"e^{{{co(k)}}}", sp.exp(k * x))][w]; dg = sp.diff(g, x); s = lambda q: rf"$\displaystyle\int_{a}^{b} {q}\,dx$"; sq_ = tx(dg ** 2) if w == 0 else [None, rf"{co(k * k, '')}\cos^2 {co(k)}", rf"{co(k * k, '')}e^{{{2 * k}x}}"][w]; fs = tx(g ** 2) if w == 0 else [None, rf"\sin^2 {co(k)}", rf"e^{{{2 * k}x}}"][w]; d1 = tx(dg) if w == 0 else [None, rf"{co(k, '')}\cos {co(k)}", rf"{co(k, '')}e^{{{co(k)}}}"][w]
    W = [s(rf"\sqrt{{1 + {d1}}}"), s(rf"\sqrt{{1 + {fs}}}"), s(rf"\left(1 + {sq_}\right)")]; r = s(rf"\sqrt{{1 + {sq_}}}")
    return mc(f"Which integral gives the length of the graph of $y = {f}$ from $x = {a}$ to $x = {b}$?", r, rep(r, *W, s(rf"\pi\sqrt{{1 + {sq_}}}")), rf"$L = \int_a^b \sqrt{{1 + (y')^2}}\,dx$ and $y' = {d1}$.")
@tpl("b_arc_val", 2)
def _(R):
    k = R.choice([1, 2, 3, 4, 5, 8]); m = R.choice([m for m in range(2, 7) if (m * m - 1) % k == 0] or [0])
    if not m: return None
    b = (m * m - 1) // k; v = F(2 * (m ** 3 - 1), 3 * k); chk(sp.sqrt(1 + k * x), v, 0, b); c = sp.Rational(2, 3) * sp.sqrt(k)
    return Q(rf"What is the length of the graph of $y = {tx(c) if c != 1 else ''}x^{{3/2}}$ from $x = 0$ to $x = {b}$?", v, [F(2 * m ** 3, 3 * k), F(2 * (m ** 3 - 1), 3), F(m ** 3 - 1, k), F(2 * (m * m - 1), 3 * k), v + 1], rf"$y' = {tx(sp.sqrt(k)) if k > 1 else ''}\sqrt{{x}}$, so $L = \int_0^{lim(b)} \sqrt{{1 + {co(k)}}}\,dx = \left[{fr(F(2, 3 * k))}(1 + {co(k)})^{{3/2}}\right]_0^{lim(b)} = {fr(F(2, 3 * k))}({m ** 3} - 1) = {fr(v)}$.")
@tpl("b_arc_nice", 3)
def _(R):
    p = R.choice([2, 3, 4]); a = 1; b = R.randint(2, 4 if p < 4 else 3); c = R.randint(1, 3)
    # y = x^(p+1)/(2c(p+1))·... built so that 1 + y'^2 is a square: y' = (c x^p - x^-p / c)/2
    f = (c * x ** p - x ** (-p) / sp.Integer(c)) / 2; Y = sp.integrate(sp.expand(f), x); L = sp.integrate(sp.expand((c * x ** p + x ** (-p) / sp.Integer(c)) / 2), (x, a, b)); chk(sp.sqrt(1 + f ** 2), L, a, b); v = n(L); A, B = F(c, 2 * (p + 1)), F(1, 2 * c * (p - 1)); ys = rf"\frac{{{co(A.numerator, f'x^{p + 1}')}}}{{{A.denominator}}} + \frac{{1}}{{{2 * c * (p - 1)}{'x' if p == 2 else f'x^{p - 1}'}}}"
    return Q(rf"What is the length of the graph of $y = {ys}$ from $x = 1$ to $x = {b}$?", v, [n(sp.integrate(sp.expand(f), (x, a, b))), v + 1, v * 2, v - F(1, 2)], rf"$y' = \frac{{1}}{{2}}\left({co(c, f'x^{p}')} - \frac{{1}}{{{co(c, f'x^{p}')}}}\right)$, and $1 + (y')^2 = \frac{{1}}{{4}}\left({co(c, f'x^{p}')} + \frac{{1}}{{{co(c, f'x^{p}')}}}\right)^2$ is a complete square. The root is easy to integrate: $L = {fr(v)}$.")
@tpl("b_arc_which", 2)
def _(R):
    k, p = R.randint(2, 5), R.randint(2, 4); b = R.randint(1, 5); c = k * p; f = lambda q: f"$y = {q}$"; r = co(k, f"x^{p}"); e = 2 * (p - 1)
    return mc(rf"The length of the graph of a function from $x = 0$ to $x = {b}$ is $\displaystyle\int_0^{b} \sqrt{{1 + {c * c}x^{e}}}\,dx$. Which function could it be?", f(f"{r} + {R.randint(1, 9)}"), [f(f"{c * c}x^{e}"), f(f"{c}x^{p - 1}" if p > 2 else f"{c}x"), f(f"{k}x^{p + 1}")], rf"$(y')^2 = {c * c}x^{e}$, so $y' = {c}{'x' if p == 2 else f'x^{p - 1}'}$ and $y = {r} + C$.")
@tpl("b_arc_par", 2)
def _(R):
    c = R.randint(1, 5); b = R.randint(1, 4); w = R.randrange(3)
    if w == 0: v = c * (F(b ** 3, 3) + b); chk(sp.sqrt((c * (t ** 2 - 1)) ** 2 + (2 * c * t) ** 2), v, 0, b, t); X_, Y_ = (rf"{fr(F(c, 3)) if c != 3 else ''}t^3 - {co(c, 't')}", co(c, "t^2")); e = rf"$\sqrt{{(x')^2 + (y')^2}} = {co(c, '')}{'(t^2 + 1)' if c > 1 else 't^2 + 1'}$"; W = [c * (F(b ** 3, 3) - b) if b > 1 else v + 1, c * (b * b + 1), v * 2]
    elif w == 1: p, q = R.choice([(3, 4), (5, 12), (4, 3), (8, 15)]); h = {(3, 4): 5, (4, 3): 5, (5, 12): 13, (8, 15): 17}[(p, q)]; v = h * b * b; X_, Y_ = f"{p}t^2 + {c}", f"{q}t^2 - {c}"; e = rf"$\sqrt{{({2 * p}t)^2 + ({2 * q}t)^2}} = {2 * h}t$"; W = [2 * h * b if b > 1 else h + 1, (p + q) * b * b, 2 * v]
    else: v = F(8 * 0 + 1); m = R.choice([2, 3, 4]); r = c; v = r * m; X_, Y_ = rf"{co(r, '')}\cos {m}t", rf"{co(r, '')}\sin {m}t"; b = 1; e = rf"$\sqrt{{(x')^2 + (y')^2}} = {r * m}$"; W = [r, m if m != r else m + 1, r * m * m, 2 * r * m]
    return Q(rf"A curve is given by $x = {X_}$ and $y = {Y_}$. What is its length for $0 \le t \le {b}$?", v, rep(v, *W) + [v + 2], f"{e}. Integrate from 0 to {b}: ${fr(v)}$.")

# ---- 9.1 parametric derivatives ----
def curve2(R):
    a, b = R.randint(1, 4), nz(R, -5, 6); c, e = R.randint(1, 3), nz(R, -6, 6); return a * t ** 2 + b * t, c * t ** 3 + e * t
@tpl("b_par_slope", 1)
def _(R):
    X_, Y_ = curve2(R); t0 = R.randint(-2, 3); dx, dy = sp.diff(X_, t), sp.diff(Y_, t); p, q = dx.subs(t, t0), dy.subs(t, t0)
    if p == 0 or q == 0: return None
    v = n(q / p); return Q(rf"If $x = {tx(X_)}$ and $y = {tx(Y_)}$, what is $\frac{{dy}}{{dx}}$ at $t = {t0}$?", v, rep(v, n(p / q), n(q), n(p * q), -v, v + 1), rf"$\frac{{dy}}{{dx}} = \frac{{dy/dt}}{{dx/dt}} = \frac{{{tx(dy)}}}{{{tx(dx)}}}$. At $t = {t0}$ this is $\frac{{{q}}}{{{p}}}" + (f" = {fr(v)}$." if fr(v) != rf"\frac{{{q}}}{{{p}}}" else "$."))
@tpl("b_par_trig", 2)
def _(R):
    a, b = R.randint(1, 9), R.randint(1, 9); t0, cot, ts = R.choice([(4, sp.Integer(1), r"\frac{\pi}{4}"), (3, 1 / sp.sqrt(3), r"\frac{\pi}{3}"), (6, sp.sqrt(3), r"\frac{\pi}{6}"), (34, sp.Integer(-1), r"\frac{3\pi}{4}")])
    if a == b: return None
    v = -sp.Rational(b, a) * cot; return Q(rf"A curve is given by $x = {co(a, '')}\cos t$ and $y = {co(b, '')}\sin t$. What is the slope of the curve at $t = {ts}$?", v, rep(v, -v, sp.nsimplify(-sp.Rational(a, b) * cot), sp.radsimp(1 / v), sp.Rational(b, a)), rf"$\frac{{dy}}{{dx}} = \frac{{{co(b, '')}\cos t}}{{-{co(a, '')}\sin t}}$. At $t = {ts}$ this is ${tx(v)}$.")
@tpl("b_par_second", 3)
def _(R):
    a = R.randint(1, 3); c, e = R.randint(1, 4), nz(R, -6, 6); t0 = R.choice([1, 2, -1, 3]); X_, Y_ = a * t ** 2 + R.randint(-5, 5), c * t ** 3 + e * t; f = sp.diff(Y_, t) / sp.diff(X_, t); v = n(sp.nsimplify((sp.diff(f, t) / sp.diff(X_, t)).subs(t, t0))); w1 = n(sp.nsimplify(sp.diff(f, t).subs(t, t0))); w2 = n(sp.nsimplify((sp.diff(Y_, t, 2) / sp.diff(X_, t, 2)).subs(t, t0)))
    return Q(rf"If $x = {tx(X_)}$ and $y = {tx(Y_)}$, what is $\frac{{d^2y}}{{dx^2}}$ at $t = {t0}$?", v, rep(v, w1, w2, n(f.subs(t, t0)), -v, v + 1), rf"First $\frac{{dy}}{{dx}} = \frac{{{tx(sp.diff(Y_, t))}}}{{{tx(sp.diff(X_, t))}}}$. Differentiate this with respect to $t$ and divide by $\frac{{dx}}{{dt}}$ **again**: at $t = {t0}$ the result is $\frac{{{fr(w1)}}}{{{sp.diff(X_, t).subs(t, t0)}}} = {fr(v)}$.")
@tpl("b_par_line", 2)
def _(R):
    X_, Y_ = curve2(R); t0 = R.randint(-1, 2); p, q = sp.diff(X_, t).subs(t, t0), sp.diff(Y_, t).subs(t, t0)
    if p == 0 or q == 0: return None
    m = n(q / p); x0, y0 = int(X_.subs(t, t0)), int(Y_.subs(t, t0)); L_ = lambda m, a, b: f"$y{' ' + sg(-b) if b else ''} = {co(m, '')}{'(x ' + sg(-a) + ')' if a else 'x'}$"; r = L_(m, x0, y0)
    return mc(rf"A curve is given by $x = {tx(X_)}$ and $y = {tx(Y_)}$. Which is an equation of the tangent line at $t = {t0}$?", r, rep(r, L_(1 / m, x0, y0) if abs(m) != 1 else L_(m + 1, x0, y0), L_(m, y0, x0) if x0 != y0 else L_(m, x0 + 1, y0), L_(-m, x0, y0), L_(m, t0, y0)), rf"The point is $({x0}, {y0})$ and the slope is $\frac{{dy/dt}}{{dx/dt}} = \frac{{{q}}}{{{p}}}$.")
@tpl("b_par_vert", 2)
def _(R):
    a, b = nz(R, -4, 5), R.randint(1, 4); p = nz(R, -5, 5); w = R.random() < .5; X_, Y_ = t ** 2 - 2 * a * t, t ** 3 - 3 * b * b * t
    if abs(a) == b: return None
    if w: return mc(rf"A curve is given by $x = {tx(X_)}$ and $y = {tx(Y_)}$. For which value of $t$ does it have a vertical tangent line?", f"$t = {a}$", [f"$t = {b}$", f"$t = {-b}$", f"$t = {-a}$", f"$t = {2 * a}$"], rf"$\frac{{dx}}{{dt}} = 2t {sg(-2 * a)} = 0$ for $t = {a}$, and there $\frac{{dy}}{{dt}} = 3t^2 - {3 * b * b} \ne 0$.")
    return mc(rf"A curve is given by $x = {tx(X_)}$ and $y = {tx(Y_)}$. For which values of $t$ does it have a horizontal tangent line?", f"$t = {-b}$ and $t = {b}$", [f"$t = {a}$ only", f"$t = {b}$ only", f"$t = {-b}$, $t = {b}$ and $t = {a}$"], rf"$\frac{{dy}}{{dt}} = 3t^2 - {3 * b * b} = 0$ for $t = \pm {b}$, and $\frac{{dx}}{{dt}} \ne 0$ there. At $t = {a}$ the tangent is vertical.")
@tpl("b_par_elim", 1)
def _(R):
    a, b, c = R.randint(1, 5), nz(R, -6, 6), nz(R, -6, 6); w = R.randrange(3)
    if w == 0: return mc(rf"The curve $x = t {sg(-a)}$, $y = t^2 {sg(b)}$ can also be written as", f"$y = (x + {a})^2 {sg(b)}$", [f"$y = (x - {a})^2 {sg(b)}$", f"$y = x^2 {sg(b + a)}$" if b + a else f"$y = x^2 + {a}$", f"$y = x^2 + {a} {sg(b)}$" if False else f"$y = (x + {a})^2 {sg(-b)}$"], f"$t = x + {a}$. Substitute this into $y$.")
    if w == 1: p, q = R.sample(range(2, 9), 2); return mc(rf"Which curve is given by $x = {p}\cos t$, $y = {q}\sin t$?", rf"$\frac{{x^2}}{{{p * p}}} + \frac{{y^2}}{{{q * q}}} = 1$", [rf"$\frac{{x^2}}{{{q * q}}} + \frac{{y^2}}{{{p * p}}} = 1$", rf"$\frac{{x^2}}{{{p}}} + \frac{{y^2}}{{{q}}} = 1$", rf"$\frac{{x^2}}{{{p * p}}} - \frac{{y^2}}{{{q * q}}} = 1$"], r"$\cos t = \frac{x}{%d}$ and $\sin t = \frac{y}{%d}$. Now use $\cos^2 t + \sin^2 t = 1$." % (p, q))
    k = R.randint(2, 5); return mc(rf"The curve $x = e^t$, $y = {co(abs(c), "")}e^{{{k}t}}$ is part of the graph of", f"$y = {co(abs(c), f'x^{k}')}$", [f"$y = {co(abs(c), '')}e^{{{k}x}}$", f"$y = {abs(c) * k}x$", rf"$y = {co(abs(c), '')}\ln({k}x)$"], f"$e^{{{k}t}} = (e^t)^{k} = x^{k}$.")

# ---- 9.2 vector-valued functions ----
ve = lambda a, b: rf"\langle {a}, {b} \rangle"
@tpl("b_vec_vel", 1)
def _(R):
    X_, Y_ = curve2(R); t0 = R.randint(0, 3); acc = R.random() < .5; k = 2 if acc else 1; g = lambda f, j: sp.diff(f, t, j).subs(t, t0) if j else f.subs(t, t0); V = lambda j: f"${ve(g(X_, j), g(Y_, j))}$"; r = V(k)
    return mc(rf"The position of a particle at time $t$ is ${ve(tx(X_), tx(Y_))}$. What is its {'acceleration' if acc else 'velocity'} vector at $t = {t0}$?", r, rep(r, V(0), V(3 - k), f"${ve(g(Y_, k), g(X_, k))}$", f"${ve(g(X_, k) + 1, g(Y_, k))}$"), f"Differentiate each component {'twice' if acc else 'once'}: ${ve(tx(sp.diff(X_, t, k)), tx(sp.diff(Y_, t, k)))}$. Then put $t = {t0}$.")
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29)]
@tpl("b_vec_speed", 1)
def _(R):
    p, q, h = R.choice(TRI); p, q = R.choice([(p, q), (q, p), (-p, q), (p, -q)]); t0 = R.randint(1, 3); a, b = R.randint(1, 3), R.randint(1, 2); X_ = a * t ** 2 + (p - 2 * a * t0) * t; Y_ = b * t ** 3 + (q - 3 * b * t0 ** 2) * t
    return Q(rf"A particle moves so that its position at time $t$ is ${ve(tx(X_), tx(Y_))}$. What is its speed at $t = {t0}$?", h, [p + q, abs(p) + abs(q), h * h, sp.sqrt(abs(p) + abs(q)), h + 1], rf"The velocity at $t = {t0}$ is ${ve(p, q)}$, so the speed is $\sqrt{{{pr(p)}^2 + {pr(q)}^2}} = {h}$.")
@tpl("b_vec_pos", 2)
def _(R):
    a, b, c = R.randint(1, 4), nz(R, -4, 5), R.randint(1, 3); x0, y0 = nz(R, -6, 7), nz(R, -6, 7); T_ = R.randint(1, 3); X_, Y_ = a * t ** 2 + b * t, c * t ** 3; r = (X_.subs(t, T_) + x0, Y_.subs(t, T_) + y0); P = lambda p, q: f"$({p}, {q})$"; vx, vy = sp.diff(X_, t), sp.diff(Y_, t)
    return mc(rf"The velocity of a particle is ${ve(tx(vx), tx(vy))}$, and at $t = 0$ it is at the point $({x0}, {y0})$. Where is it at $t = {T_}$?", P(*r), rep(P(*r), P(r[0] - x0, r[1] - y0), P(vx.subs(t, T_) + x0, vy.subs(t, T_) + y0), P(r[0] - 2 * x0, r[1] - 2 * y0), P(r[0] + 1, r[1])), rf"$x = {x0} + \int_0^{T_} ({tx(vx)})\,dt = {r[0]}$ and $y = {y0} + \int_0^{T_} {tx(vy)}\,dt = {r[1]}$.")
@tpl("b_vec_dist", 2)
def _(R):
    a, b = R.randint(1, 5), R.randint(2, 5); T_ = R.randint(1, 6); c = R.randint(1, 6); f, g = R.choice([(co(a, "t^2"), rf"\cos {b}t"), (rf"e^{{{b}t}}", f"{a}t + {c}"), (rf"\sin {b}t", f"t^{b}")]); s = lambda z: rf"$\displaystyle\int_0^{T_} {z}\,dt$"; f2, g2 = f"({f})^2", f"({g})^2"
    return mc(rf"The velocity of a particle at time $t$ is ${ve(f, g)}$. Which expression gives the total distance it travels for $0 \le t \le {T_}$?", s(rf"\sqrt{{{f2} + {g2}}}"), [s(rf"\left({f} + {g}\right)"), rf"$\sqrt{{\left(\int_0^{T_} {f}\,dt\right)^2 + \left(\int_0^{T_} ({g})\,dt\right)^2}}$", s(rf"\left({f2} + {g2}\right)")], "Distance is the integral of the speed, and the speed is the length of the velocity vector. The second root expression would give only the distance between the first and the last point.".replace("The second root expression", "The root of two squared integrals"))
@tpl("b_vec_time", 2)
def _(R):
    a, b = R.sample(range(1, 7), 2); w = R.randrange(2); c = R.choice([z for z in range(1, 8) if z not in (a, b)]); vx = sp.expand((t - a) * (t - b)); 
    if w == 0: vy = sp.expand((t - a) * (t - c)); return mc(rf"The velocity of a particle at time $t \ge 0$ is ${ve(tx(vx), tx(vy))}$. At what time is the particle at rest?", f"$t = {a}$ only", [f"$t = {a}$ and $t = {b}$", f"$t = {a}$, $t = {b}$ and $t = {c}$", f"$t = {b}$ and $t = {c}$"], f"At rest means that **both** components are 0. $x' = 0$ for $t = {min(a, b)}$ and ${max(a, b)}$, $y' = 0$ for $t = {min(a, c)}$ and ${max(a, c)}$. The common value is {a}.")
    lo, hi = sorted((a, b)); return mc(rf"The velocity of a particle at time $t \ge 0$ is ${ve(tx(vx), f'{c}t')}$. During which time is the particle moving to the left?", f"${lo} < t < {hi}$", [f"$0 < t < {lo}$", f"$t > {hi}$", f"$0 < t < {hi}$", "It never moves to the left"], f"The particle moves left when $x'(t) < 0$: $(t - {lo})(t - {hi}) < 0$ for ${lo} < t < {hi}$.")

# ---- 9.3 polar area ----
def PI(v): return sp.Rational(v.numerator, v.denominator) * sp.pi if isinstance(v, F) else v * sp.pi
@tpl("b_pol_conv", 1)
def _(R):
    r = R.choice([2, 4, 6, 8, 10, 12]); k, c, s = R.choice([(r"\frac{\pi}{6}", sp.sqrt(3) / 2, sp.Rational(1, 2)), (r"\frac{\pi}{3}", sp.Rational(1, 2), sp.sqrt(3) / 2), (r"\frac{2\pi}{3}", -sp.Rational(1, 2), sp.sqrt(3) / 2), (r"\frac{5\pi}{6}", -sp.sqrt(3) / 2, sp.Rational(1, 2)), (r"\frac{3\pi}{4}", -sp.sqrt(2) / 2, sp.sqrt(2) / 2), (r"\frac{\pi}{4}", sp.sqrt(2) / 2, sp.sqrt(2) / 2), (r"\frac{4\pi}{3}", -sp.Rational(1, 2), -sp.sqrt(3) / 2), (r"\frac{3\pi}{2}", sp.Integer(0), sp.Integer(-1))]); P = lambda a, b: f"$({tx(r * a)}, {tx(r * b)})$"
    return mc(rf"What are the rectangular coordinates of the point with polar coordinates $\left({r}, {k}\right)$?", P(c, s), rep(P(c, s), P(s, c), P(-c, s), P(c, -s), P(-c, -s), P(2 * c, s)), rf"$x = r\cos\theta = {tx(r * c)}$ and $y = r\sin\theta = {tx(r * s)}$.")
@tpl("b_pol_set", 1)
def _(R):
    a, b = R.randint(2, 7), R.randint(1, 6); f = R.choice([rf"{a} + {co(b, '')}\cos\theta", rf"{a}\sin {b + 1}\theta", rf"{a} - {co(b, '')}\sin\theta", rf"{a}\theta"]); lo, hi = R.choice([("0", r"\frac{\pi}{2}"), (r"\frac{\pi}{6}", r"\frac{\pi}{3}"), ("0", r"\pi"), (r"\frac{\pi}{4}", r"\frac{\pi}{2}")]); s = lambda p, q: rf"$\displaystyle {p}\int_{{{lo}}}^{{{hi}}} {q}\,d\theta$"; h = r"\frac{1}{2}"
    return mc(rf"Which integral gives the area of the region bounded by $r = {f}$ and the rays $\theta = {lo}$ and $\theta = {hi}$?", s(h, rf"\left({f}\right)^2"), [s("", rf"\left({f}\right)^2"), s(h, rf"\left({f}\right)"), s(r"\pi", rf"\left({f}\right)^2")], r"The area in polar coordinates is $\frac{1}{2}\int_\alpha^\beta r^2\,d\theta$: small sectors with area $\frac{1}{2}r^2\,d\theta$.")
@tpl("b_pol_full", 2)
def _(R):
    b = R.randint(1, 6); a = R.randint(b, 8); tr = R.choice(["cos", "sin"]); s = R.choice("+-"); v = F(2 * a * a + b * b, 2); chk((a + b * sp.cos(th)) ** 2 / 2, PI(v), 0, 2 * sp.pi, th); V = PI(v); return Q(rf"What is the area of the region enclosed by the polar curve $r = {a} {s} {co(b, '')}\{tr}\theta$?", V, rep(V, 2 * V, PI(F(a * a)), PI(F(a * a + b * b)), V / 2, PI(v + 1)), rf"$\frac{{1}}{{2}}\int_0^{{2\pi}} ({a} {s} {co(b, '')}\{tr}\theta)^2\,d\theta = \frac{{1}}{{2}}\left({a * a} \cdot 2\pi + {b * b} \cdot \pi\right) = {tx(V)}$. The middle term gives 0 over a full turn.")
@tpl("b_pol_petal", 2)
def _(R):
    a, k = R.randint(1, 8), R.randint(2, 6); tr = R.choice(["sin", "cos"]); v = F(a * a, 4 * k); chk((a * sp.sin(k * th)) ** 2 / 2, PI(v), 0, sp.pi / k, th); num = k if k % 2 else 2 * k; w = R.random() < .5; V = PI(v if w else v * num)
    return Q(rf"What is the area enclosed by {'**one** petal' if w else '**all** petals'} of the rose $r = {co(a, '')}\{tr} {k}\theta$?", V, rep(V, 2 * V, V / 2, PI(v * num) if w else PI(v), PI(F(a * a)), PI(F(a * a, k))), rf"One petal: $\frac{{1}}{{2}}\int {co(a * a, '')}\{tr}^2 {k}\theta\,d\theta$ over an interval of length $\frac{{\pi}}{{{k}}}$ is ${tx(PI(v))}$." + ("" if w else f" The rose has {num} petals, because {k} is {'odd' if k % 2 else 'even'}."))
@tpl("b_pol_btw", 3)
def _(R):
    a = R.randint(1, 6); w = R.randrange(2); tr = R.choice(["sin", "cos"])
    if w == 0: V = a * a * (sp.pi / 3 + sp.sqrt(3) / 2); chk(((2 * a * sp.sin(th)) ** 2 - a * a) / 2, V, sp.pi / 6, 5 * sp.pi / 6, th); return Q(rf"What is the area of the region inside $r = {2 * a}\{tr}\theta$ and outside $r = {a}$?", sp.expand(V), [sp.expand(a * a * (sp.pi / 3 - sp.sqrt(3) / 2)) if False else sp.expand(a * a * (2 * sp.pi / 3 - sp.sqrt(3) / 2)), sp.expand(2 * V), sp.expand(a * a * sp.pi / 3)], rf"The circles meet where $2\{tr}\theta = 1$. The area is $\frac{{1}}{{2}}\int \left(({2 * a}\{tr}\theta)^2 - {a}^2\right)d\theta$ over an interval of length $\frac{{2\pi}}{{3}}$: ${tx(sp.expand(V))}$.".replace("- 1^2", "- 1"))
    b = R.randint(1, a); V = PI(F(b * b, 2)) + 0; A = a + b; V = PI(F(b * b, 4)) + 2 * a * b; chk(((a + b * sp.cos(th)) ** 2 - a * a) / 2, V, -sp.pi / 2, sp.pi / 2, th)
    return Q(rf"What is the area of the region inside $r = {a} + {co(b, '')}\cos\theta$ and outside the circle $r = {a}$?", V, rep(V, 2 * V, PI(F(b * b, 2)), PI(F(b * b, 2)) + 2 * a * b, PI(F(b * b, 4)) + a * b), rf"The curves meet where $\cos\theta = 0$. $\frac{{1}}{{2}}\int_{{-\pi/2}}^{{\pi/2}} \left(({a} + {co(b, '')}\cos\theta)^2 - {a * a}\right)d\theta = \frac{{1}}{{2}}\int_{{-\pi/2}}^{{\pi/2}} \left({2 * a * b}\cos\theta + {co(b * b, '')}\cos^2\theta\right)d\theta = {tx(V)}$.")
@tpl("b_pol_slope", 3)
def _(R):
    a, b = R.randint(1, 7), R.randint(1, 7); w = R.randrange(3)
    # r = a + b cos(theta) at pi/2; r = a + b sin(theta) at 0; r = a*theta at pi
    if w == 0: v = F(b, a); q, p = rf"{a} + {co(b, '')}\cos\theta", r"\frac{\pi}{2}"; e = rf"$r = {a}$ and $r' = {-b}$"
    elif w == 1: v = F(a, b); q, p = rf"{a} + {co(b, '')}\sin\theta", "0"; e = rf"$r = {a}$ and $r' = {b}$"
    else: q, p = rf"{co(a, '')}\theta", r"\pi"; e = rf"$r = {co(a, '')}\pi$ and $r' = {a}$"; return Q(rf"What is the slope of the tangent line to the polar curve $r = {q}$ at $\theta = {p}$?", sp.pi, [1 / sp.pi, -sp.pi, a if a > 1 else 0, sp.pi + 1], rf"$\frac{{dy}}{{dx}} = \frac{{r'\sin\theta + r\cos\theta}}{{r'\cos\theta - r\sin\theta}}$ with {e}: $\frac{{-{co(a, '')}\pi}}{{-{a}}} = \pi$.")
    return Q(rf"What is the slope of the tangent line to the polar curve $r = {q}$ at $\theta = {p}$?", v, rep(v, -v, 1 / v, -1 / v, F(b) if w == 0 and v != b else F(a) if v != a else v + 1, 0), rf"$\frac{{dy}}{{dx}} = \frac{{r'\sin\theta + r\cos\theta}}{{r'\cos\theta - r\sin\theta}}$. At $\theta = {p}$, {e}, so the slope is ${fr(v)}$.")
