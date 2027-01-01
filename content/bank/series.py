"""AP Calculus BC, unit 10: series. Sums and radii are checked with numbers."""
from math import factorial, comb
import sympy as sp
import math
from .core import *
from .algebra import nz
from .calc import x, tx, X, n, Q, frq
from .calc_bc import cf, lim, rep, ln, ve, PI
N_, S8 = sp.Symbol("n"), r"\sum_{n=1}^{\infty}"; S0 = r"\sum_{n=0}^{\infty}"; DIV = "The series diverges"
m_ = lambda s: f"$\\displaystyle {s}$"
pw = lambda b, e: f"{b}^{{{e}}}" if len(str(e)) > 1 else f"{b}^{e}"
# ---- 10.1 convergence tests ----
@tpl("s_geo", 1)
def _(R):
    a = nz(R, -6, 12); q = R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(-1, 2), F(-1, 3), F(2, 5), F(-2, 3), F(1, 5), F(3, 5), F(-1, 4)]); k = R.randint(0, 1); v = a * q ** k / (1 - q); S = S0 if k == 0 else S8; B = rf"\left({fr(q)}\right)^n"
    return Q(rf"$\displaystyle {S} {co(a, '')}{B} =$", v, rep(v, a / (1 - q) if k else a * q / (1 - q), a / (1 + q), F(a), DIV), rf"Geometric series: first term ${fr(a * q ** k)}$, ratio ${fr(q)}$, $|r| < 1$. The sum is $\frac{{\text{{first term}}}}{{1 - r}} = {fr(v)}$.")
@tpl("s_geo_x", 2)
def _(R):
    c, d = nz(R, -6, 6), R.randint(2, 7); w = R.random() < .5; I = lambda a, b, l="<", r="<": f"${a} {l} x {r} {b}$".replace("<=", r"\le"); lo, hi = c - d, c + d
    if w: return mc(rf"For which values of $x$ does $\displaystyle {S0} \left(\frac{{x {sg(-c)}}}{{{d}}}\right)^n$ converge?", I(lo, hi), [I(lo, hi, "<=", "<="), I(c - 1, c + 1), I(-hi, -lo) if -hi != lo else I(-d, d), I(lo, hi, "<=", "<")], rf"A geometric series converges only for $|r| < 1$: $|x {sg(-c)}| < {d}$. At both ends the terms do not go to 0.")
    v = F(d, d - 0); k = R.randint(1, d - 1); val = F(d, d - k); return Q(rf"What is the sum of the series $\displaystyle {S0} \left(\frac{{x {sg(-c)}}}{{{d}}}\right)^n$ at $x = {c + k}$?", val, rep(val, F(k, d), F(d, d + k), F(k, d - k), F(d)), rf"At $x = {c + k}$ the ratio is $\frac{{{k}}}{{{d}}}$, so the sum is $\frac{{1}}{{1 - {fr(F(k, d))}}} = {fr(val)}$.")
@tpl("s_nth", 1)
def _(R):
    a, b, c = R.randint(1, 9), R.randint(2, 9), R.randint(1, 9); bad = R.choice([rf"\frac{{{a}n}}{{{b}n + {c}}}", rf"\frac{{{a}n^2 + {c}}}{{{b}n^2}}", rf"\cos\frac{{{a}}}{{n}}", rf"\left(1 + \frac{{{a}}}{{n}}\right)^n", rf"\frac{{{b}^n}}{{n^{a}}}"]); good = R.sample([rf"\frac{{{a}}}{{n}}", rf"\frac{{{a}}}{{\sqrt{{n}}}}", rf"\frac{{{a}}}{{n^{b}}}", rf"\frac{{n}}{{n^2 + {c}}}", rf"\sin\frac{{{a}}}{{n}}", rf"\frac{{{a}}}{{\ln(n + {c})}}", rf"\frac{{n^{a}}}{{{b}^n}}"], 3)
    return mc("The $n$th-term test shows that one of these series diverges. Which one?", m_(f"{S8} {bad}"), [m_(f"{S8} {g}") for g in good], "The test works only when $\\lim_{n \\to \\infty} a_n \\ne 0$. In the other three series the terms go to 0, so this test says nothing about them, even if some of them diverge.")
@tpl("s_p", 1)
def _(R):
    c = R.randint(1, 20); p = R.choice([F(1, 2), F(2, 3), F(3, 4), F(9, 10), F(1), F(11, 10), F(4, 3), F(3, 2), F(5, 4), F(2), F(3), F(5)]); e = "n" if p == 1 else f"n^{p}" if p.denominator == 1 else f"n^{{{dec(p) if p.denominator in (10, 2, 4) else str(p)}}}"; con = p > 1; z = fr(p)
    return mc(rf"What is true of the series $\displaystyle {S8} \frac{{{c}}}{{{e}}}$?", f"It {'converges' if con else 'diverges'}, because it is a $p$-series with $p = {z} {'> 1' if con else chr(92) + 'le 1'}$".replace("1 \\le 1", "1$ and $p \\le 1"), [f"It {'diverges' if con else 'converges'}, because its terms {'are positive' if con else 'go to 0'}", "It converges by the alternating series test", f"It {'diverges' if con else 'converges'}, because it is a geometric series with $r = {c}$"], f"$\\sum \\frac{{1}}{{n^p}}$ converges for $p > 1$ and diverges for $p \\le 1$. The factor {c} does not change this.")
def pool(R):
    a, b, c = R.randint(1, 9), R.randint(2, 9), R.randint(1, 9)
    good = [(rf"\frac{{{a}n}}{{n^3 + {c}}}", "like $\\frac{1}{n^2}$"), (rf"\frac{{{a}}}{{n\sqrt{{n}}}}", "$p = \\frac{3}{2}$"), (rf"\frac{{n^{b}}}{{n!}}", "ratio test"), (rf"\frac{{{b}^n}}{{{b + R.randint(1, 4)}^n}}", "geometric"), (rf"\frac{{(-1)^n}}{{n + {c}}}", "alternating"), (rf"\frac{{{a}^n}}{{n!}}", "ratio test"), (rf"\frac{{n}}{{{b}^n}}", "ratio test"), (rf"\frac{{1}}{{n^2 + {c}n}}", "like $\\frac{1}{n^2}$"), (rf"\frac{{(-1)^n}}{{\sqrt{{n}}}}", "alternating")]
    bad = [(rf"\frac{{{a}n^2}}{{n^3 + {c}}}", "like $\\frac{1}{n}$"), (rf"\frac{{{a}}}{{\sqrt[3]{{n}}}}", "$p = \\frac{1}{3}$"), (rf"\frac{{n!}}{{{b}^n}}", "ratio test"), (rf"\frac{{{b + 1}^n}}{{{b}^n}}", "geometric"), (rf"\frac{{(-1)^n n}}{{n + {c}}}", "the terms do not go to 0"), (rf"\frac{{1}}{{n + {c}}}", "like $\\frac{1}{n}$"), (rf"\frac{{n + {c}}}{{{a}n}}", "the terms do not go to 0"), (rf"\frac{{1}}{{\sqrt{{n^2 + {c}}}}}", "like $\\frac{1}{n}$")]
    return good, bad
@tpl("s_which", 2)
def _(R):
    good, bad = pool(R); w = R.random() < .5; A, B = (good, bad) if w else (bad, good); r = R.choice(A); W = R.sample(B, 3); f = lambda z: m_(f"{S8} {z[0]}")
    return mc(f"Which series {'converges' if w else 'diverges'}?", f(r), [f(z) for z in W], f"The {'convergent' if w else 'divergent'} one: {r[1]}. The others {'diverge' if w else 'converge'}: " + "; ".join(z[1] for z in W) + ".", key=" ".join(sorted(f(z) for z in W + [r])))
@tpl("s_ratio", 2)
def _(R):
    b, k, c = R.randint(2, 9), R.randint(1, 4), R.randint(2, 9); nk = "n" if k == 1 else f"n^{k}"; o = [(rf"\frac{{{nk}}}{{{b}^n}}", F(1, b)), (rf"\frac{{{b}^n}}{{{nk}}}", F(b)), (rf"\frac{{{b}^n}}{{n!}}", F(0)), (rf"\frac{{n!}}{{{b}^n}}", None), (rf"\frac{{{b}^n {nk}}}{{{c}^n}}", F(b, c)), (rf"\frac{{{b}^{{n + {k}}}}}{{{c}^n n}}", F(b, c)), (rf"\frac{{(n!)^2}}{{(2n)!}}", F(1, 4))]; s, L = R.choice(o)
    if L == 1: return None
    con = L is not None and L < 1; z = lambda L, c: f"The limit is ${fr(L) if L is not None else chr(92) + 'infty'}$, and the series {'converges' if c else 'diverges'}"
    return mc(rf"What does the ratio test give for $\displaystyle {S8} {s}$?", z(L, con), [z(L, not con), z(1 / L if L else None if L == 0 else F(0), not con), "The limit is $1$, and the test gives no answer"], rf"$\lim_{{n \to \infty}} \left|\frac{{a_{{n+1}}}}{{a_n}}\right| = {fr(L) if L is not None else chr(92) + 'infty'}$. A limit less than 1 means convergence, a limit greater than 1 means divergence.")
@tpl("s_alt", 2)
def _(R):
    a, c, b = R.randint(1, 9), R.randint(1, 9), R.randint(2, 5); K = ["converges absolutely", "converges conditionally", "diverges"]; s, i, e = R.choice([(rf"\frac{{(-1)^n \cdot {a}}}{{n + {c}}}", 1, "The terms decrease to 0, so the series converges, but without the signs it behaves like $\\frac{1}{n}$ and diverges"), (rf"\frac{{(-1)^n \cdot {a}}}{{\sqrt{{n + {c}}}}}", 1, "The terms decrease to 0, so the series converges, but without the signs it behaves like $\\frac{1}{\\sqrt{n}}$ and diverges"), (rf"\frac{{(-1)^n \cdot {a}}}{{n^{b} + {c}}}", 0, f"Without the signs it still converges, because it behaves like $\\frac{{1}}{{n^{b}}}$"), (rf"\frac{{(-1)^n \cdot {a}n}}{{{b}n + {c}}}", 2, f"The terms do not go to 0: $\\frac{{{a}n}}{{{b}n + {c}}} \\to {fr(F(a, b))}$"), (rf"\frac{{(-1)^n \cdot {a}n}}{{n^2 + {c}}}", 1, "The terms decrease to 0 from some $n$ on, so the series converges, but without the signs it behaves like $\\frac{1}{n}$ and diverges"), (rf"\frac{{(-1)^n n}}{{{b}^n}}", 0, "Without the signs it converges by the ratio test"), (rf"\frac{{(-{b})^n}}{{n!}}", 0, "Without the signs it converges by the ratio test"), (rf"\frac{{(-{b})^n}}{{n^{a}}}", 2, "The terms grow without bound")])
    return fixed(rf"The series $\displaystyle {S8} {s}$", K + ["cannot be tested, because the signs change"], i, e + ".")
@tpl("s_comp", 2)
def _(R):
    a, b, c = R.randint(1, 9), R.randint(1, 9), R.randint(2, 9); p, q = R.choice([(1, 3), (2, 3), (1, 2), (2, 5), (3, 5), (2, 4), (0, 2)]); P = lambda k, co_, d: f"{d}" if k == 0 else f"{co_ if co_ > 1 else ''}n{'^' + str(k) if k > 1 else ''} + {d}"; r = q - p; E = lambda k: r"\frac{1}{n}" if k == 1 else rf"\frac{{1}}{{n^{k}}}"; con = r > 1
    f = lambda k, c_: f"${E(k)}$, so it {'converges' if c_ else 'diverges'}"
    return mc(rf"Use the limit comparison test for $\displaystyle {S8} \frac{{{P(p, a, b)}}}{{{P(q, c, b)}}}$. With which terms should it be compared, and what follows?", f(r, con), [f(r, not con), f(q, True), f(1 if r > 1 else 2, r == 1), f(r + 1, True)], f"For large $n$ only the highest powers matter: $\\frac{{{'n^' + str(p) if p > 1 else 'n' if p else 1}}}{{n^{q}}} = {E(r)}$." + (" The $p$-series with $p > 1$ converges." if con else " The harmonic series diverges."))
@tpl("s_tel", 3)
def _(R):
    k, c = R.randint(1, 3), R.randint(1, 8); a = R.randint(1, 4); v = c * sum(F(1, a + i) for i in range(k)) * F(1, 1); num = c * k; A, B = f"n + {a - 1}" if a > 1 else "n", f"n + {a + k - 1}"; val = v
    assert abs(sum(num / ((j + a - 1) * (j + a + k - 1)) for j in range(1, 200000)) - float(val)) < 1e-3
    return Q(rf"What is $\displaystyle {S8} \frac{{{num}}}{{{'(' + A + ')' if a > 1 else A}({B})}}$?", val, rep(val, c, F(c, a + k), val * k if k > 1 else val + 1, DIV, F(num, a * (a + k))), rf"$\frac{{{num}}}{{{'(' + A + ')' if a > 1 else A}({B})}} = {co(c, '')}\left(\frac{{1}}{{{A}}} - \frac{{1}}{{{B}}}\right)$. In the partial sums everything cancels except the first {'term' if k == 1 else f'{k} terms'}: ${co(c, '')}{'(' if k > 1 or c > 1 else ''}{' + '.join(fr(F(1, a + i)) for i in range(k))}{')' if k > 1 or c > 1 else ''} = {fr(val)}$.")
@tpl("s_part", 2)
def _(R):
    a, b, c = R.randint(1, 9), R.randint(1, 9), R.randint(1, 6); Sn = lambda m: F(a * m + b, m + c); w = R.random() < .5; k = R.randint(2, 6)
    if a * c == b: return None
    head = rf"The $n$th partial sum of the series $\displaystyle {S8} a_n$ is $S_n = \frac{{{co(a, 'n')} + {b}}}{{n + {c}}}$."
    if w: return Q(head + " What is the sum of the series?", F(a), [0, F(b, c) if F(b, c) != a else a + 2, DIV, F(a + b, 1 + c) if F(a + b, 1 + c) != a else a + 1], rf"The sum of a series is the limit of its partial sums: $\lim_{{n \to \infty}} S_n = {a}$.")
    v = Sn(k) - Sn(k - 1); return Q(head + f" What is $a_{k}$?", v, rep(v, Sn(k), -v, Sn(k) + Sn(k - 1), Sn(k + 1) - Sn(k)), rf"$a_{k} = S_{k} - S_{k - 1} = {fr(Sn(k))} - {fr(Sn(k - 1))} = {fr(v)}$.")
@tpl("s_pval", 3)
def _(R):
    k, c = R.randint(1, 4), R.randint(2, 6); a = R.randint(1, 9); I = lambda s: f"${s}$"; w = R.randrange(3)
    if w == 0: return mc(rf"For which values of $p$ does $\displaystyle {S8} \frac{{n^{k}}}{{n^{{{c}p}} + {a}}}$ converge?".replace("n^1}", "n}"), I(f"p > {fr(F(k + 1, c))}"), [I(f"p > {fr(F(k, c))}"), I(f"p > {k + 1}") if c > 1 else None, I(f"p > {fr(F(1, c))}"), I(f"p < {fr(F(k + 1, c))}")], rf"The terms behave like $\frac{{1}}{{n^{{{c}p - {k}}}}}$. We need ${c}p - {k} > 1$.")
    if w == 1: return mc(rf"For which values of $p$ does the series $\displaystyle {S8} \frac{{(-1)^n {a}}}{{n^{{p/{c}}}}}$ converge conditionally?", I(rf"0 < p \le {c}"), [I(rf"0 < p \le 1"), I(f"p > {c}"), I("p > 0"), I(rf"p \le {c}")], rf"It converges for every $\frac{{p}}{{{c}}} > 0$ by the alternating series test. It converges absolutely only for $\frac{{p}}{{{c}}} > 1$.")
    return mc(rf"For which positive values of $k$ does $\displaystyle {S8} \frac{{{a}n}}{{\left(k/{c}\right)^n}}$ converge?", I(f"k > {c}"), [I(f"0 < k < {c}"), I(rf"k \ge {c}"), I("k > 1"), I(f"k > {fr(F(1, c))}")], rf"The ratio test gives $\frac{{{c}}}{{k}}$, which is less than 1 for $k > {c}$. At $k = {c}$ the terms ${co(a, 'n')}$ do not go to 0.")
# ---- 10.2 Taylor polynomials ----
def pol(cs, c=0, var="x"):
    """polynomial from coefficients c0, c1, … in powers of (x - c)"""
    b = var if c == 0 else f"({var} {sg(-c)})"; out = ""
    for i, k in enumerate(cs):
        if k == 0: continue
        k = F(k); t = fr(abs(k)) if i == 0 else (fr(abs(k)) if abs(k) != 1 else "") + b + (f"^{i}" if 1 < i < 10 else f"^{{{i}}}" if i > 9 else ""); out += (("-" if k < 0 else "") if not out else (" - " if k < 0 else " + ")) + t
    return out or "0"
def fn(R):
    k = R.randint(2, 5); w = R.randrange(5); return [(f"e^{{{k}x}}", lambda i: F(k ** i, factorial(i)), sp.exp(k * x)), (rf"\cos {k}x", lambda i: F((-1) ** (i // 2) * k ** i, factorial(i)) if i % 2 == 0 else F(0), sp.cos(k * x)), (rf"\sin {k}x", lambda i: F((-1) ** (i // 2) * k ** i, factorial(i)) if i % 2 else F(0), sp.sin(k * x)), (rf"\frac{{1}}{{1 - {k}x}}", lambda i: F(k ** i), 1 / (1 - k * x)), (rf"\ln(1 + {k}x)", lambda i: F((-1) ** (i + 1) * k ** i, i) if i else F(0), sp.log(1 + k * x))][w]
def series_ok(f, c, m):
    e = sp.series(f, x, 0, m + 1).removeO()
    for i in range(m + 1): assert sp.Rational(c(i).numerator, c(i).denominator) == e.coeff(x, i), (f, i)
@tpl("t_coef", 1)
def _(R):
    s, c, f = fn(R); i = R.choice([j for j in range(2, 6) if c(j) != 0]); v = c(i); series_ok(f, c, i); return Q(rf"What is the coefficient of $x^{i}$ in the Maclaurin series for $f(x) = {s}$?", v, rep(v, v * factorial(i), -v, F(v.numerator, 1) if v.denominator > 1 else v / i, v * i, F(1, factorial(i))), rf"The coefficient of $x^n$ is $\frac{{f^{{(n)}}(0)}}{{n!}}$. Use the known series and replace $x$ by the inner expression: ${fr(v)}$.")
@tpl("t_tab", 1)
def _(R):
    c = R.randint(-2, 3); d = [nz(R, -6, 8) for _ in range(4)]; w = R.random() < .5; i = R.choice([2, 3]); k = [F(d[j], factorial(j)) for j in range(4)]; L = [f"f({c})", f"f'({c})", f"f''({c})", f"f'''({c})"]; head = "$" + "$, $".join(f"{L[j]} = {d[j]}" for j in range(4)) + "$"
    if w: return Q(rf"{head}. What is the coefficient of $({'x ' + sg(-c)})^{i}$ in the Taylor polynomial for $f$ about $x = {c}$?" if c else rf"{head}. What is the coefficient of $x^{i}$ in the Taylor polynomial for $f$ about $x = 0$?", k[i], rep(k[i], F(d[i]), F(d[i], i) if i > 2 else -k[i], k[i] / 2, F(d[i] * 2)), rf"$\frac{{f^{{({i})}}({c})}}{{{i}!}} = \frac{{{d[i]}}}{{{factorial(i)}}}$.")
    return mc(f"{head}. What is the second-degree Taylor polynomial for $f$ about $x = {c}$?", f"${pol(k[:3], c)}$", [f"${z}$" for z in dict.fromkeys([pol([d[0], d[1], d[2]], c), pol([d[0], d[1], F(d[2], 2)], -c) if c else pol([d[0], F(d[1], 2), F(d[2], 2)]), pol([d[0], d[1]], c), pol([d[0], d[1], -F(d[2], 2)], c)])], rf"$P_2(x) = f({c}) + f'({c})(x - c) + \frac{{f''({c})}}{{2!}}(x - c)^2$ with $c = {c}$.")
@tpl("t_back", 2)
def _(R):
    c = R.randint(-3, 3); k = [nz(R, -7, 9) for _ in range(4)]; i = R.choice([2, 3]); v = k[i] * factorial(i); return Q(rf"The third-degree Taylor polynomial for $f$ about $x = {c}$ is $P_3(x) = {pol(k, c)}$. What is $f{chr(39) * i}({c})$?", v, rep(v, k[i], F(k[i], factorial(i)), k[i] * i if i > 2 else k[i] * 4, -v), rf"The coefficient is $\frac{{f^{{({i})}}({c})}}{{{i}!}} = {k[i]}$, so $f^{{({i})}}({c}) = {k[i]} \cdot {factorial(i)} = {v}$.")
@tpl("t_appr", 2)
def _(R):
    c = R.randint(0, 3); h = R.choice([F(1, 10), F(-1, 10), F(1, 5), F(1, 2), F(-1, 5)]); d = [nz(R, -5, 9), nz(R, -6, 8), nz(R, -8, 8)]; v = d[0] + d[1] * h + F(d[2], 2) * h * h; o = [d[0] + d[1] * h + d[2] * h * h, d[0] + d[1] * h, d[0] - d[1] * h + F(d[2], 2) * h * h, v + h]
    return mc(rf"$f({c}) = {d[0]}$, $f'({c}) = {d[1]}$ and $f''({c}) = {d[2]}$. What approximation of $f({dec(c + h)})$ does the second-degree Taylor polynomial about $x = {c}$ give?", f"${dec(v)}$", [f"${dec(z)}$" for z in dict.fromkeys(o) if z != v], rf"${d[0]} {'+' if d[1] > 0 else '-'} {abs(d[1])} \cdot {pr(h) if h > 0 else '(' + dec(h) + ')'} {'+' if d[2] > 0 else '-'} \frac{{{abs(d[2])}}}{{2}} \cdot ({dec(h)})^2 = {dec(v)}$.".replace(pr(h) if h > 0 else "§§", dec(h)))
@tpl("t_poly", 2)
def _(R):
    s, c, f = fn(R); m = 3 if "sin" in s or "cos" not in s else 4; series_ok(f, c, m); k = [c(i) for i in range(m + 1)]; A = pol(k); W = [pol([z * factorial(i) for i, z in enumerate(k)]), pol([abs(z) if z < 0 else z if i < 2 else -z for i, z in enumerate(k)]), pol([z / (1 if i < 2 else 2) for i, z in enumerate(k)]), pol([z * (1 if i < 1 else F(1, 2)) for i, z in enumerate(k)])]
    return mc(rf"Which is the Maclaurin polynomial of degree {m} for $f(x) = {s}$?", f"${A}$", [f"${z}$" for z in dict.fromkeys(W) if z != A], "Start from the known series for $e^u$, $\\sin u$, $\\cos u$, $\\frac{1}{1 - u}$ or $\\ln(1 + u)$, replace $u$, and keep the powers up to $x^%d$." % m)
@tpl("t_comp", 2)
def _(R):
    a, p, k = R.randint(1, 3), R.randint(2, 3), R.randint(1, 6); xa = "x" if a == 1 else f"x^{a}"; w = R.randrange(4); f, es, ex = [(rf"{co(k, xa)}\sin(x^{p})", [(a + p, F(k)), (a + 3 * p, F(-k, 6))], k * x ** a * sp.sin(x ** p)), (rf"{co(k, xa)}\cos(x^{p})", [(a, F(k)), (a + 2 * p, F(-k, 2))], k * x ** a * sp.cos(x ** p)), (rf"{co(k, xa)}e^{{x^{p}}}", [(a, F(k)), (a + p, F(k)), (a + 2 * p, F(k, 2))], k * x ** a * sp.exp(x ** p)), (rf"\frac{{{co(k, xa)}}}{{1 - x^{p}}}", [(a, F(k)), (a + p, F(k))], k * x ** a / (1 - x ** p))][w]
    e = sp.series(ex, x, 0, es[-1][0] + 1).removeO(); assert sp.simplify(e - sum(sp.Rational(c.numerator, c.denominator) * x ** i for i, c in es)) == 0
    i, v = es[1] if w < 2 else es[-1]; return Q(rf"What is the coefficient of $x^{{{i}}}$ in the Maclaurin series for $f(x) = {f}$?".replace(f"^{{{i}}}", f"^{i}" if i < 10 else f"^{{{i}}}"), v, rep(v, -v, F(k) if v != k else 2 * k, F(k, factorial(i)), F(0), v / 2), rf"Write the series for the inner function with $u = x^{p}$, then multiply every term by ${co(k, xa)}$. The power $x^{{{i}}}$ has the coefficient ${fr(v)}$.")
@tpl("t_ode", 3)
def _(R):
    a, b = nz(R, -3, 4), nz(R, -3, 4); y0 = nz(R, -4, 5); x0 = R.choice([0, 0, 1, 2]); y1 = a * x0 + b * y0; y2 = a + b * y1; k = [F(y0), F(y1), F(y2, 2)]
    if y1 == 0 or y2 == 0: return None
    return mc(rf"$y = f(x)$ is the solution of $\frac{{dy}}{{dx}} = {co(a)} {'+' if b > 0 else '-'} {co(abs(b), 'y')}$ with $f({x0}) = {y0}$. What is the second-degree Taylor polynomial for $f$ about $x = {x0}$?", f"${pol(k, x0)}$", [f"${z}$" for z in dict.fromkeys([pol([y0, y1, y2], x0), pol([y0, y1, F(a + b, 2)], x0), pol([y0, y1, -F(y2, 2)], x0), pol([y0, y1, F(y1, 2)], x0), pol([y0, y2, F(y1, 2)], x0)]) if z != pol(k, x0)], rf"$f'({x0}) = {y1}$. Differentiate the equation: $\frac{{d^2y}}{{dx^2}} = {a} {'+' if b > 0 else '-'} {co(abs(b), '')}\frac{{dy}}{{dx}}$, so $f''({x0}) = {y2}$. Divide it by $2!$.")
# ---- 10.3 error bounds ----
@tpl("e_alt", 1)
def _(R):
    k = R.randint(3, 9); w = R.randrange(3); a = R.randint(1, 3); s, f = [(rf"\frac{{(-1)^{{n+1}}}}{{n^{a}}}".replace("n^1}", "n}"), lambda j: F(1, j ** a)), (r"\frac{(-1)^{n+1}}{n!}", lambda j: F(1, factorial(j))), (rf"\frac{{(-1)^{{n+1}}}}{{{a + 1}n + 1}}", lambda j: F(1, (a + 1) * j + 1))][w]
    if w == 1 and k > 6: return None
    v = f(k + 1); return Q(rf"The sum of the first {k} terms is used to approximate $\displaystyle {S8} {s}$. What is the least bound that the alternating series error bound gives for the error?", v, [f(k), f(k + 2), F(1, 2) * v if v != F(1, 2) else F(1, 7), 1 - v], rf"The error is at most the absolute value of the first term that is left out: $|a_{{{k + 1}}}| = {fr(v)}$.")
@tpl("e_altn", 2)
def _(R):
    p = R.choice([1, 2, 3]); m = R.randint(3, 20) if p == 1 else R.randint(3, 12) if p == 2 else R.randint(2, 6); c = R.randint(1, 3); E = F(c, m ** p); ks = [k for k in range(1, 400) if F(c, (k + 1) ** p) < E]; v = ks[0]; assert v == m
    e = "n" if p == 1 else f"n^{p}"; return Q(rf"What is the least number of terms of $\displaystyle {S8} \frac{{(-1)^{{n+1}} {chr(92) + 'cdot ' + str(c) if c > 1 else ''}}}{{{e}}}$ for which the alternating series error bound guarantees an error **less than** ${fr(E)}$?".replace("(-1)^{n+1} }", "(-1)^{n+1}}"), v, [v - 1, v + 1, m ** p if m ** p not in (v, v + 1) else v + 3, v + 2], rf"After $k$ terms the error is at most $\frac{{{c}}}{{{'k + 1' if p == 1 else f'(k + 1)^{p}'}}}$. It must be less than $\frac{{{c}}}{{{m ** p}}}${'' if E.denominator == m ** p else f' (that is, ${fr(E)}$)'}, so $k + 1 > {m}$ and $k = {v}$.")
@tpl("e_lag", 2)
def _(R):
    d = R.randint(1, 4); M = R.randint(2, 30); c = R.randint(0, 3); h = R.choice([F(1, 2), F(1), F(1, 10), F(1, 5), F(2)]); v = M * h ** (d + 1) / factorial(d + 1); th_ = ["", "", "second", "third", "fourth", "fifth"][d + 1]; dg = ["", "first", "second", "third", "fourth"][d]
    return Q(rf"The {th_} derivative of $f$ satisfies $|f^{{({d + 1})}}(x)| \le {M}$ for all $x$. The {dg}-degree Taylor polynomial about $x = {c}$ is used to approximate $f({dec(c + h)})$. What is the Lagrange error bound?", v, rep(v, M * h ** (d + 1), M * h ** d / factorial(d) if h ** d / factorial(d) != h ** (d + 1) / factorial(d + 1) else v * 2, M * h ** (d + 1) / factorial(d) if d > 1 else v * 3, F(M, factorial(d + 1)) if h != 1 else v / 2), rf"$\frac{{M|x - c|^{{n+1}}}}{{(n+1)!}} = \frac{{{M} \cdot {dec(h)}^{d + 1}}}{{{d + 1}!}} = {fr(v)}$.")
@tpl("e_lagm", 2)
def _(R):
    d = R.randint(2, 4); k = R.randint(2, 4); w = R.randrange(2); h = R.choice([F(1, 2), F(1, 4), F(1, 10), F(1)]); s = rf"\sin {k}x" if w else rf"\cos {k}x"; M = k ** (d + 1); v = M * h ** (d + 1) / factorial(d + 1); dg = ["", "first", "second", "third", "fourth"][d]
    return Q(rf"The {dg}-degree Maclaurin polynomial for $f(x) = {s}$ is used to approximate $f({dec(h)})$. Every derivative of $f$ has the largest possible absolute value for its formula. What is the Lagrange error bound?".replace(" Every derivative of $f$ has the largest possible absolute value for its formula.", f" Use the greatest possible value of $|f^{{({d + 1})}}|$."), v, rep(v, h ** (d + 1) / factorial(d + 1), M * h ** (d + 1) / factorial(d), k ** d * h ** d / factorial(d) if k ** d * h ** d / factorial(d) != v else v * 2, M * h ** (d + 1) if M * h ** (d + 1) != v else v / 3), rf"$|f^{{({d + 1})}}(x)| \le {k}^{d + 1} = {M}$, because sine and cosine are at most 1. The bound is $\frac{{{M} \cdot {dec(h)}^{d + 1}}}{{{d + 1}!}} = {fr(v)}$.")
@tpl("e_fn", 2)
def _(R):
    h = R.choice([F(1, 2), F(1, 3), F(1, 5), F(1, 10), F(1), F(1, 4)]); w = R.randrange(3); m = R.choice([2, 3] if h == 1 else [1, 2]); nm = {1: "nonzero term", 2: "two nonzero terms", 3: "three nonzero terms"}[m]; f, e = [(r"\sin", 2 * m + 1), (r"\cos", 2 * m), ("e", m)][w]; v = h ** e / factorial(e); q = rf"{f} {fr(h)}" if w < 2 else rf"e^{{-{fr(h)}}}"
    return Q(rf"${q}$ is approximated by the first {nm} of the Maclaurin series. By the alternating series error bound, the error is at most", v, rep(v, h ** e, h ** (e - 1) / factorial(e - 1) if h ** (e - 1) / factorial(e - 1) != v else v * 2, v * e if e > 1 else v * 3, v / 2, h ** (e + 1) / factorial(e + 1)), rf"The first term that is left out is $\frac{{x^{e}}}{{{e}!}}$ in absolute value. At $x = {fr(h)}$ it is ${fr(v)}$.".replace("x^1", "x"))
@tpl("e_sign", 2)
def _(R):
    k = R.randint(2, 20); a = R.randint(1, 3); first = R.random() < .5; last = (k % 2 == 1) == first; e = "n" if a == 1 else f"n^{a}"; s = rf"\frac{{(-1)^{{{'n+1' if first else 'n'}}}}}{{{e}}}"; r = "greater" if last else "less"; o = "less" if last else "greater"
    return mc(rf"$S$ is the sum of the series $\displaystyle {S8} {s}$, and $S_{{{k}}}$ is the sum of its first {k} terms. How does $S_{{{k}}}$ compare with $S$?", f"$S_{{{k}}}$ is {r} than $S$, because the first omitted term is {'negative' if last else 'positive'}", [f"$S_{{{k}}}$ is {o} than $S$, because the first omitted term is {'negative' if last else 'positive'}", f"$S_{{{k}}}$ is {o} than $S$, because the first omitted term is {'positive' if last else 'negative'}", f"$S_{{{k}}} = S$, because the series converges"], f"The remainder of such a series has the sign of its first term, which is $a_{{{k + 1}}}$. It is {'negative' if last else 'positive'}, so the partial sum is too {'large' if last else 'small'}.")
@tpl("e_int", 3)
def _(R):
    d = R.randint(2, 3); M = R.randint(2, 12); lo, hi = R.randint(-9, -1), M; h = R.choice([F(1), F(1, 2), F(2)]); c = R.randint(0, 2); v0 = nz(R, -5, 9); B = M * h ** (d + 1) / factorial(d + 1); P = v0; a, b = P - B, P + B; f = lambda p, q: rf"${fr(p)} \le f({dec(c + h)}) \le {fr(q)}$"; w = M * h ** (d + 1)
    return mc(rf"$P(x)$ is the Taylor polynomial of degree {d} for $f$ about $x = {c}$, and $P({dec(c + h)}) = {v0}$. For all $x$, $|f^{{({d + 1})}}(x)| \le {M}$. What can be concluded?", f(a, b), [f(P - w, P + w), f(F(P), b), f(P - B / 2, P + B / 2), f(P - 2 * B, P + 2 * B)], rf"The error is at most $\frac{{{M} \cdot {dec(h)}^{d + 1}}}{{{d + 1}!}} = {fr(B)}$, so $f({dec(c + h)})$ lies within ${fr(B)}$ of {v0}.")
# ---- 10.4 power series ----
@tpl("w_rad", 1)
def _(R):
    c, b, k = R.randint(-5, 5), R.randint(2, 9), R.randint(1, 3); z = "x^n" if c == 0 else f"(x {sg(-c)})^n"; nk = "n" if k == 1 else f"n^{k}"; w = R.randrange(5); s, r, e = [(rf"\frac{{{z}}}{{{b}^n}}", F(b), rf"\frac{{|x {sg(-c)}|}}{{{b}}}"), (rf"\frac{{{b}^n {z}}}{{{nk}}}", F(1, b), rf"{b}|x {sg(-c)}|"), (rf"\frac{{{nk} {z}}}{{{b}^n}}", F(b), rf"\frac{{|x {sg(-c)}|}}{{{b}}}"), (rf"\frac{{{z}}}{{n!}}", None, "0"), (rf"\frac{{{z}}}{{{nk}}}", F(1), rf"|x {sg(-c)}|")][w]; e = e.replace("|x 0|", "|x|").replace("|x + 0|", "|x|").replace("|x - 0|", "|x|")
    return Q(rf"What is the radius of convergence of $\displaystyle {S8} {s}$?", r if r is not None else r"$\infty$", rep(r, *( [1 / r, 2 * r, F(1) if r != 1 else F(0), r"$\infty$"] if r is not None else [0, 1, b])), rf"The ratio test gives ${e}$" + (f", which is less than 1 when $|x{' ' + sg(-c) if c else ''}| < {fr(r)}$." if r is not None else " for every $x$, so the series converges everywhere."))
@tpl("w_int", 2)
def _(R):
    c, b = R.randint(-4, 5), R.randint(1, 6); w = R.randrange(4); z = "x^n" if c == 0 else f"(x {sg(-c)})^n"; bn = "" if b == 1 else f"{b}^n"; lo, hi = c - b, c + b
    s, l, r, e = [(rf"\frac{{{z}}}{{n{' ' + chr(92) + 'cdot ' + bn if bn else ''}}}", r"\le", "<", "the harmonic series diverges on the right, and the alternating harmonic series converges on the left"), (rf"\frac{{(-1)^n {z}}}{{n{' ' + chr(92) + 'cdot ' + bn if bn else ''}}}", "<", r"\le", "the harmonic series diverges on the left, and the alternating harmonic series converges on the right"), (rf"\frac{{{z}}}{{n^2{' ' + chr(92) + 'cdot ' + bn if bn else ''}}}", r"\le", r"\le", r"at both ends the series converges absolutely like $\sum \frac{1}{n^2}$"), (rf"\frac{{n {z}}}{{{bn}}}" if bn else f"n {z}", "<", "<", "at both ends the terms do not go to 0")][w]
    I = lambda l, r: f"${lo} {l} x {r} {hi}$"; A = [I(p, q) for p in ("<", r"\le") for q in ("<", r"\le")]
    return mc(rf"What is the interval of convergence of $\displaystyle {S8} {s}$?", I(l, r), [q for q in A if q != I(l, r)], f"The radius is {b}, the center is ${c}$. Check the ends: {e}.")
@tpl("w_known", 1)
def _(R):
    k = R.randint(2, 6); s, r, W = R.choice([(rf"{S0} \frac{{{k}^n x^n}}{{n!}}", f"e^{{{k}x}}", [f"{k}e^x", rf"\cos {k}x", rf"\frac{{1}}{{1 - {k}x}}"]), (rf"{S0} \frac{{(-1)^n ({k}x)^{{2n}}}}{{(2n)!}}", rf"\cos {k}x", [rf"\sin {k}x", f"e^{{-{k}x}}", rf"{k}\cos x"]), (rf"{S0} \frac{{(-1)^n ({k}x)^{{2n+1}}}}{{(2n+1)!}}", rf"\sin {k}x", [rf"\cos {k}x", rf"{k}\sin x", f"e^{{-{k}x}}"]), (rf"{S0} (-1)^n x^{{{k}n}}", rf"\frac{{1}}{{1 + x^{k}}}", [rf"\frac{{1}}{{1 - x^{k}}}", f"e^{{-x^{k}}}", rf"\frac{{x^{k}}}{{1 + x^{k}}}"]), (rf"{S0} \frac{{(-1)^n x^{{{k}n}}}}{{n!}}", f"e^{{-x^{k}}}", [f"e^{{x^{k}}}", rf"\cos(x^{k})", rf"\frac{{1}}{{1 + x^{k}}}"]), (rf"{S0} {k}^n x^n", rf"\frac{{1}}{{1 - {k}x}}", [f"e^{{{k}x}}", rf"\frac{{{k}}}{{1 - x}}", rf"\frac{{1}}{{1 + {k}x}}"])])
    return mc(rf"Inside its interval of convergence, $\displaystyle {s}$ is equal to", f"${r}$", [f"${z}$" for z in W], r"Compare with $e^u = \sum \frac{u^n}{n!}$, $\cos u = \sum \frac{(-1)^n u^{2n}}{(2n)!}$, $\sin u = \sum \frac{(-1)^n u^{2n+1}}{(2n+1)!}$ and $\frac{1}{1 - u} = \sum u^n$.")
@tpl("w_sub", 2)
def _(R):
    a, p, q = R.randint(0, 3), R.randint(2, 4), R.randint(2, 6); xa = {0: "", 1: "x"}.get(a, f"x^{a}"); E = lambda k, c: f"x^{{{k}n{' + ' + str(c) if c else ''}}}"; w = R.randrange(3)
    f, r, W = [(f"{xa}e^{{-x^{p}}}", rf"\frac{{(-1)^n {E(p, a)}}}{{n!}}", [rf"\frac{{{E(p, a)}}}{{n!}}", rf"\frac{{(-1)^n {E(p, a)}}}{{({p}n)!}}", rf"\frac{{(-1)^n x^{{n + {p + a}}}}}{{n!}}"]), (rf"{xa}\cos(x^{p})", rf"\frac{{(-1)^n {E(2 * p, a)}}}{{(2n)!}}", [rf"\frac{{(-1)^n {E(2 * p, a)}}}{{({2 * p}n)!}}", rf"\frac{{(-1)^n x^{{2n + {p + a}}}}}{{(2n)!}}", rf"\frac{{{E(2 * p, a)}}}{{(2n)!}}"]), (rf"\frac{{{xa or 1}}}{{1 + {q}x^{p}}}", rf"(-{q})^n {E(p, a)}", [rf"{q}^n {E(p, a)}", rf"(-1)^n \cdot {q} {E(p, a)}", rf"\frac{{(-{q})^n {E(p, a)}}}{{n!}}"])][w]
    s = lambda z: m_(f"{S0} {z}"); return mc(f"Which is the Maclaurin series for $f(x) = {f}$?", s(r), [s(z) for z in W], f"Substitute $u = {['-x^%d' % p, 'x^%d' % p, '-%dx^%d' % (q, p)][w]}$ in the series for ${['e^u', chr(92) + 'cos u', chr(92) + 'frac{1}{1 - u}'][w]}$" + (f" and multiply every term by ${xa}$." if a else "."))
@tpl("w_term", 2)
def _(R):
    b, c = R.randint(2, 6), R.randint(1, 5); i = R.randint(2, 4); w = R.random() < .5; nm = {2: "second", 3: "third", 4: "fourth"}[i]
    if w: k = [F(1, (j + 1) * b ** j) for j in range(6)]; v = k[i] * i; return Q(rf"$f(x) = \displaystyle {S0} \frac{{x^n}}{{(n + 1){b}^n}}$ for $|x| < {b}$. What is the coefficient of $x^{i - 1}$ in the series for $f'(x)$?".replace("x^1$", "x$"), v, rep(v, k[i], k[i - 1], v / i / i, k[i] / i), rf"Differentiate term by term: the term with $x^{i}$ gives ${i} \cdot {fr(k[i])}\,x^{i - 1}$.".replace("x^1$", "x$"))
    k = F(c * b ** (i - 1)); v = k / i; return Q(rf"$f(x) = \displaystyle {S0} {c if c > 1 else ''}{' ' + chr(92) + 'cdot ' if c > 1 else ''}{b}^n x^n$ for $|x| < \frac{{1}}{{{b}}}$, and $g(x) = \int_0^x f(t)\,dt$. What is the coefficient of $x^{i}$ in the series for $g$?", v, rep(v, k, k * b / i, k * i, F(c * b ** i)), rf"Integrate term by term: $\int_0^x {fr(k)}t^{i - 1}\,dt = {fr(v)}x^{i}$.".replace("t^1", "t"))
@tpl("w_geo", 2)
def _(R):
    a, b = R.choice([(p, q) for p in range(2, 10) for q in range(1, 6) if math.gcd(p, q) == 1]); k = R.randint(1, 6); s = lambda z: m_(f"{S0} {z}"); plus = R.random() < .5; r = F(a, b)
    bx = co(b); top = lambda sg_, c: (("(-1)^n " if sg_ else "") + (rf"\frac{{{c} \cdot {b}^n x^n}}{{{a}^{{n+1}}}}" if b > 1 else rf"\frac{{{c} x^n}}{{{a}^{{n+1}}}}")).replace("1 \\cdot ", "" if c == 1 else "1 \\cdot ").replace("{1 x", "{x"); w = rf"\frac{{{k}}}{{{a} {'+' if plus else '-'} {bx}}}"
    return mc(rf"Which is the power series for $f(x) = {w}$ about $x = 0$, and for which $x$ does it converge?", f"{s(top(plus, k))} for $|x| < {fr(r)}$", [f"{s(top(not plus, k))} for $|x| < {fr(r)}$", f"{s(top(plus, k))} for $|x| < {fr(1 / r) if r != 1 else 2}$", f"{s(top(plus, k).replace('^{n+1}', '^n'))} for $|x| < {fr(r)}$"], rf"${w} = \frac{{{fr(F(k, a)) if F(k, a).denominator == 1 else f'{k}/{a}'}}}{{1 {'+' if plus else '-'} \frac{{{bx}}}{{{a}}}}}$ is the sum of a geometric series with ratio ${'-' if plus else ''}\frac{{{bx}}}{{{a}}}$. It converges when $\left|\frac{{{bx}}}{{{a}}}\right| < 1$.")
@tpl("w_must", 2)
def _(R):
    c, d = R.randint(-3, 4), R.randint(3, 7); e = d + R.randint(1, 3); z = "x^n" if c == 0 else f"(x {sg(-c)})^n"; L = R.random() < .5; p1 = c - d if L else c + d; p2 = c + e if L else c - e; ins = [v for v in range(c - d + 1, c + d)]; mid = [v for v in (p1 + (1 if not L else -1),) if d < abs(v - c) < e] + [2 * c - p1, c - e if L else c + e]; out = [c + e + 1, c - e - 1, c + e + 2, c - e - 2]
    w = R.random() < .5; f = lambda v: f"$x = {v}$"
    if w: return mc(rf"The power series $\displaystyle {S0} a_n {z}$ converges at $x = {p1}$ and diverges at $x = {p2}$. At which of these points **must** it converge?", f(R.choice([v for v in ins if v != c] or ins)), [f(v) for v in [2 * c - p1, c - e if L else c + e] + R.sample(out, 1)], rf"The center is {c}. Convergence at $x = {p1}$ means that the radius is at least {d}, so the series converges wherever $|x{' ' + sg(-c) if c else ''}| < {d}$. At a distance of exactly {d} or more, nothing is certain.")
    return mc(rf"The power series $\displaystyle {S0} a_n {z}$ converges at $x = {p1}$ and diverges at $x = {p2}$. At which of these points **must** it diverge?", f(R.choice(out)), [f(2 * c - p1), f(c - e if L else c + e), f(R.choice([v for v in ins if v != c] or ins))], rf"The center is {c}. Divergence at $x = {p2}$ means that the radius is at most {e}, so the series diverges wherever $|x{' ' + sg(-c) if c else ''}| > {e}$. At a distance of exactly {e} it can go either way.")
@tpl("w_sum", 3)
def _(R):
    b = R.randint(2, 6); w = R.randrange(4); E = lambda s: f"${s}$"
    if w == 0: k = R.randint(1, 4); return mc(rf"$\displaystyle {S0} \frac{{(-1)^n {b}^n}}{{n!}} =$", E(f"e^{{-{b}}}"), [E(f"e^{b}"), E(rf"\cos {b}"), E(rf"\frac{{1}}{{{b + 1}}}"), E(rf"\ln {b + 1}")], rf"This is $e^u$ at $u = -{b}$.")
    if w == 1: q = R.choice([2, 3, 4, 6]); v = {2: 0, 3: sp.Rational(1, 2), 4: sp.sqrt(2) / 2, 6: sp.sqrt(3) / 2}[q]; u_ = {2: 1, 3: sp.sqrt(3) / 2, 4: None, 6: sp.Rational(1, 2)}[q]; m = R.choice([1, 2]); P = rf"\pi^{{2n}}"; return Q(rf"$\displaystyle {S0} \frac{{(-1)^n \pi^{{2n}}}}{{{q}^{{2n}}(2n)!}} =$", v if v != 0 else 0, rep(v, u_, -1, sp.exp(-sp.pi / q), 1 if q != 2 else 2), rf"This is the series for $\cos u$ at $u = \frac{{\pi}}{{{q}}}$.")
    if w == 2: v = F(b, (b - 1) ** 2); assert abs(sum(j / b ** j for j in range(1, 400)) - float(v)) < 1e-9; return Q(rf"For $|x| < 1$, $\displaystyle {S8} nx^n = \frac{{x}}{{(1 - x)^2}}$. What is $\displaystyle {S8} \frac{{n}}{{{b}^n}}$?", v, rep(v, F(1, b - 1) if F(1, b - 1) != v else F(7), F(1, (b - 1) ** 2), F(b, b - 1), F(b * b, (b - 1) ** 2)), rf"Put $x = \frac{{1}}{{{b}}}$: $\frac{{1/{b}}}{{\left(1 - 1/{b}\right)^2}} = {fr(v)}$.")
    return mc(rf"For $-1 < x \le 1$, $\displaystyle \ln(1 + x) = {S8} \frac{{(-1)^{{n+1}} x^n}}{{n}}$. What is $\displaystyle {S8} \frac{{(-1)^{{n+1}}}}{{n \cdot {b}^n}}$?", E(ln(F(b + 1, b))), [E(ln(F(b + 1))), E(ln(F(b, b + 1))), E(ln(F(b - 1, b))) if b > 2 else E(r"\ln 2"), E(f"e^{{-{b}}}")], rf"Put $x = \frac{{1}}{{{b}}}$: $\ln\left(1 + \frac{{1}}{{{b}}}\right) = {ln(F(b + 1, b))}$.")

# ---- free response, BC only ----
@tpl("b_frq_vec", 3)
def _(R):
    a, k = R.randint(1, 3), R.randint(1, 3); T_ = R.randint(2, 4); x0, y0 = nz(R, -5, 6), nz(R, -5, 6); p = R.randint(1, T_ - 1) if T_ > 1 else 1; b = 2 * a * p; q, h = R.choice([(3, 5), (5, 13), (8, 17)]); t_ = sp.Symbol("t"); vx = 2 * a * t_ - b; vy = 3 * k * t_ ** 2 + R.randint(1, 5); X_ = sp.integrate(vx, t_) + x0; Y_ = sp.integrate(vy, t_) + y0; g = lambda f, v: f.subs(t_, v); px, py = g(X_, T_), g(Y_, T_); sl = F(int(g(vy, T_)), int(g(vx, T_))); s2 = g(vx, T_) ** 2 + g(vy, T_) ** 2; sp_ = sp.sqrt(s2)
    return frq(rf"A particle moves in the $xy$-plane. Its velocity at time $t \ge 0$ is $v(t) = {ve(tx(vx), tx(vy))}$, and at $t = 0$ it is at the point $({x0}, {y0})$." + f"\n\n**(a)** Find the speed of the particle at $t = {T_}$.\n\n**(b)** Find the slope of the line tangent to the path of the particle at $t = {T_}$.\n\n**(c)** Find the position of the particle at $t = {T_}$.\n\n**(d)** At what time is the line tangent to the path vertical? Find the $x$-coordinate of the particle at that time.",
        [rf"$v({T_}) = {ve(g(vx, T_), g(vy, T_))}$. The speed is $\sqrt{{{g(vx, T_)}^2 + {g(vy, T_)}^2}} = {tx(sp_)}$.", rf"$\frac{{dy}}{{dx}} = \frac{{{g(vy, T_)}}}{{{g(vx, T_)}}}" + (f" = {fr(sl)}$." if fr(sl) != rf"\frac{{{g(vy, T_)}}}{{{g(vx, T_)}}}" else "$."), rf"$x({T_}) = {x0} + \int_0^{T_} ({tx(vx)})\,dt = {px}$ and $y({T_}) = {y0} + \int_0^{T_} ({tx(vy)})\,dt = {py}$. The position is $({px}, {py})$.", rf"The tangent is vertical when $x'(t) = {tx(vx)} = 0$ and $y'(t) \ne 0$: $t = {p}$, and $y'({p}) = {g(vy, p)} \ne 0$. $x({p}) = {g(X_, p)}$."],
        ["(a) The velocity components at the given time", "(a) The speed as the length of the velocity vector", "(b) $\\frac{dy}{dx} = \\frac{y'(t)}{x'(t)}$ with the answer", "(c) An integral for $x$ or $y$ with the right limits", "(c) The initial position is used", "(c) Both coordinates are correct", "(d) $x'(t) = 0$", "(d) The time, with the remark that $y'(t) \\ne 0$", "(d) The $x$-coordinate"])
@tpl("b_frq_polar", 3)
def _(R):
    a, b = R.choice([(a, b) for a in range(2, 7) for b in range(1, a)]); th = sp.Symbol("theta"); A = sp.Rational(2 * a * a + b * b, 2) * sp.pi; H = PI(F(a * a, 4)) + PI(F(b * b, 8)) + a * b; assert abs(float(H) - float(sp.Integral((a + b * sp.cos(th)) ** 2 / 2, (th, 0, sp.pi / 2)).evalf(12))) < 1e-7
    return frq(rf"A curve has the polar equation $r = {a} + {co(b, '')}\cos\theta$ for $0 \le \theta \le 2\pi$." + f"\n\n**(a)** Find the area of the region in the first quadrant that is bounded by the curve, the $x$-axis and the $y$-axis.\n\n**(b)** Find the area of the whole region enclosed by the curve.\n\n**(c)** Find $\\frac{{dr}}{{d\\theta}}$ at $\\theta = \\frac{{\\pi}}{{2}}$. What does its sign say about the curve?\n\n**(d)** Find the slope of the line tangent to the curve at $\\theta = \\frac{{\\pi}}{{2}}$.",
        [rf"$\frac{{1}}{{2}}\int_0^{{\pi/2}} ({a} + {co(b, '')}\cos\theta)^2\,d\theta = \frac{{1}}{{2}}\int_0^{{\pi/2}} \left({a * a} + {2 * a * b}\cos\theta + {co(b * b, '')}\cos^2\theta\right)d\theta = {tx(H)}$.", rf"$\frac{{1}}{{2}}\int_0^{{2\pi}} ({a} + {co(b, '')}\cos\theta)^2\,d\theta = \frac{{1}}{{2}}\left({2 * a * a}\pi + {co(b * b, '')}\pi\right) = {tx(A)}$.", rf"$\frac{{dr}}{{d\theta}} = -{co(b, '')}\sin\theta = -{b}$. It is negative and $r > 0$, so the curve is coming closer to the origin as $\theta$ increases.", rf"$y = r\sin\theta$, $x = r\cos\theta$. At $\theta = \frac{{\pi}}{{2}}$: $r = {a}$, $\frac{{dy}}{{d\theta}} = r' = -{b}$, $\frac{{dx}}{{d\theta}} = -r = -{a}$. The slope is ${fr(F(b, a))}$."],
        ["(a) $\\frac{1}{2}\\int r^2\\,d\\theta$ with the right limits", "(a) $\\cos^2\\theta$ is integrated correctly", "(a) The answer", "(b) The integral from $0$ to $2\\pi$", "(b) The answer", "(c) The value of $\\frac{dr}{d\\theta}$", "(c) “Closer to the origin”, with the reason that $r > 0$ and $\\frac{dr}{d\\theta} < 0$", "(d) $x = r\\cos\\theta$ and $y = r\\sin\\theta$ are differentiated", "(d) The slope"])
@tpl("b_frq_ser", 3)
def _(R):
    b = R.randint(2, 6); c = R.choice([0, 1, 2, 3, -1, -2]); z = "x" if c == 0 else f"(x {sg(-c)})"; i3 = F(1, 3 * b ** 3); lo, hi = c - b, c + b; z_ = lambda e: f"{z}^{e}" if e != 1 else (z if c == 0 else z); x1 = c + 1; er = F(1, 3 * b ** 3); ap = F(1, b) - F(1, 2 * b * b)
    return frq(rf"The function $f$ is given by the power series $\displaystyle f(x) = {S8} \frac{{(-1)^{{n+1}} {z}^n}}{{n \cdot {b}^n}}$ for all $x$ for which the series converges." + f"\n\n**(a)** Use the ratio test to find the interval of convergence. Check both ends.\n\n**(b)** Write the first three nonzero terms of the series for $f'(x)$.\n\n**(c)** The series for $f'$ is geometric. Find a formula without a sum for $f'(x)$ inside the interval of convergence.\n\n**(d)** Use the first two terms of the series for $f$ to approximate $f({x1})$, and show that the error is at most ${fr(er)}$.",
        [rf"$\lim_{{n \to \infty}} \left|\frac{{{z}^{{n+1}}}}{{(n + 1){b}^{{n+1}}}} \cdot \frac{{n \cdot {b}^n}}{{{z}^n}}\right| = \frac{{|x{' ' + sg(-c) if c else ''}|}}{{{b}}} < 1$ for ${lo} < x < {hi}$. At $x = {hi}$ we get $\sum \frac{{(-1)^{{n+1}}}}{{n}}$, which converges by the alternating series test. At $x = {lo}$ we get $-\sum \frac{{1}}{{n}}$, which diverges. The interval is ${lo} < x \le {hi}$.", rf"$f'(x) = \frac{{1}}{{{b}}} - \frac{{{z}}}{{{b ** 2}}} + \frac{{{z}^2}}{{{b ** 3}}} - \dots$", rf"The first term is $\frac{{1}}{{{b}}}$ and the ratio is $-\frac{{{z}}}{{{b}}}$: $f'(x) = \frac{{1/{b}}}{{1 + {z}/{b}}} = \frac{{1}}{{{'x + ' + str(b - c) if b != c else 'x'}}}$." if b - c >= 0 else "", rf"$f({x1}) \approx \frac{{1}}{{{b}}} - \frac{{1}}{{2 \cdot {b * b}}} = {fr(ap)}$. At $x = {x1}$ the series is alternating and its terms decrease to 0, so the error is at most the next term: $\frac{{1}}{{3 \cdot {b}^3}} = {fr(er)}$."],
        ["(a) The ratio is set up", "(a) The limit and the open interval", "(a) Both ends are checked with reasons", "(b) Two correct terms", "(b) The third term", "(c) The ratio of the geometric series", "(c) The formula", "(d) The approximation", "(d) The error bound with the alternating series argument"])
@tpl("b_frq_log", 3)
def _(R):
    L = R.choice([20, 40, 60, 80, 100, 120]); k = R.choice([F(1, 5), F(2, 5), F(1, 10), F(1, 2)]); P0 = L // R.choice([4, 5, 10]); s1 = k * P0 * (1 - F(P0, L)); h = 1; y1 = P0 + s1; A = F(L - P0, P0)
    return frq(rf"A rumor spreads in a school. The number of students, $P$, who have heard it $t$ days after the start satisfies $\frac{{dP}}{{dt}} = {dec(k)}P\left(1 - \frac{{P}}{{{L}}}\right)$, and $P(0) = {P0}$." + f"\n\n**(a)** Find $\\displaystyle\\lim_{{t \\to \\infty}} P(t)$ and explain what it means.\n\n**(b)** For which value of $P$ does the rumor spread fastest? What is the rate then?\n\n**(c)** Use Euler's method with one step of size 1 to approximate $P(1)$. Is the approximation too large or too small? Give a reason.\n\n**(d)** Write the solution $P(t)$.",
        [rf"$\lim_{{t \to \infty}} P(t) = {L}$. In the long run the number of students who have heard the rumor approaches {L}.", rf"At half of {L}: $P = {L // 2}$. The rate is ${dec(k)} \cdot {L // 2} \cdot \frac{{1}}{{2}} = {dec(k * L / 4)}$ students per day.", rf"$P'(0) = {dec(k)} \cdot {P0} \cdot \left(1 - \frac{{{P0}}}{{{L}}}\right) = {dec(s1)}$, so $P(1) \approx {P0} + 1 \cdot {dec(s1)} = {dec(y1)}$. For $P < {L // 2}$ the rate $\frac{{dP}}{{dt}}$ increases as $P$ increases, so the graph is concave up, lies above its tangent line, and the approximation is too small.", rf"$P(t) = \frac{{{L}}}{{1 + {fr(A)}e^{{-{dec(k)}t}}}}$, because $\frac{{{L} - {P0}}}{{{P0}}} = {fr(A)}$."],
        ["(a) The limit", "(a) The meaning in the context", "(b) $P$ equal to half of the limit", "(b) The greatest rate", "(c) The slope at $t = 0$", "(c) The approximation", "(c) “Too small”, with a reason from concavity", "(d) The form $\\frac{L}{1 + Ae^{-kt}}$", "(d) The right value of $A$"])
