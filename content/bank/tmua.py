"""TMUA, paper 1 and the mathematics of paper 2. English only, no calculator."""
import math
from .core import *
rt = lambda n: fr(n) if isinstance(n, F) else sq(n)
def isq(n): return n >= 0 and math.isqrt(n) ** 2 == n
def lin(a, b, v="x"): return poly([a, b], v)
def pim(q):
    """A multiple of pi: 2/3 is 2\\pi/3."""
    q = F(q)
    if q == 0: return "0"
    n, d_ = abs(q.numerator), q.denominator; s = ("" if n == 1 else str(n)) + r"\pi"
    return ("-" if q < 0 else "") + (s if d_ == 1 else rf"\frac{{{s}}}{{{d_}}}")
def out(p, q, v="k"): return f"${v} < {fr(p)}$ or ${v} > {fr(q)}$"
def ins(p, q, v="k"): return f"${fr(p)} < {v} < {fr(q)}$"

# ================= 1.1 Algebra and functions =================
@tpl("tm_discrange", 2)
def _(R):
    b, m = R.choice([1, 2, 3, -1, -2, -3]), R.choice([1, 2, 3, 4, 5]); a = m * m - b * b; p, q = 2 * b - 2 * m, 2 * b + 2 * m; r = R.random() < .5
    if a == 0: return None
    return mc(f"The equation $x^2 + kx + ({lin(b, a, 'k')}) = 0$ has {'two different real solutions' if r else 'no real solutions'}. What is the complete set of values of $k$?", out(p, q) if r else ins(p, q), [ins(p, q) if r else out(p, q), f"$k > {q}$", f"$k < {p}$", ins(-q, -p) if r else out(-q, -p) if p != -q else f"$k > {p}$"],
      f"The discriminant is $k^2 - 4({lin(b, a, 'k')}) = {poly([1, -4 * b, -4 * a], 'k')} = (k {sg(-p)})(k {sg(-q)})$. It must be {'positive' if r else 'negative'}.")
@tpl("tm_always", 3)
def _(R):
    p, q = R.choice([(1, 4), (2, 8), (1, 9), (4, 9), (2, 18), (3, 12), (1, 16), (4, 16), (9, 16), (3, 27), (4, 25), (5, 20), (2, 2), (3, 3), (4, 4), (9, 4), (4, 1), (9, 1), (16, 1), (8, 2), (12, 3)]); b, c = math.isqrt(p * q), q - p; gr = R.random() < .5; s = R.choice([1, -1])
    if gr: return mc(f"The inequality $kx^2 {sg(2 * b * s)}x + {'(' + lin(1, c, 'k') + ')' if c else 'k'} > 0$ is true for all real $x$. What is the complete set of values of $k$?", f"$k > {p}$", [f"$k < {-q}$ or $k > {p}$", "$k > 0$", ins(-q, p), ins(0, p), f"$k > {q}$" if q != p else None],
      f"The parabola must open upward and have no common points with the $x$-axis: $k > 0$ and ${4 * b * b} - 4k{'(' + lin(1, c, 'k') + ')' if c else '^2'} < 0$. The second condition gives $(k {sg(-p)})(k {sg(q)}) > 0$. Together with $k > 0$: $k > {p}$.")
    return mc(f"The inequality $kx^2 {sg(2 * b * s)}x + {'(' + lin(1, -c, 'k') + ')' if c else 'k'} < 0$ is true for all real $x$. What is the complete set of values of $k$?", f"$k < {-p}$", [f"$k < {-p}$ or $k > {q}$", "$k < 0$", ins(-p, q), ins(-p, 0), f"$k < {-q}$" if q != p else None],
      f"The parabola must open downward and have no common points with the $x$-axis: $k < 0$ and ${4 * b * b} - 4k{'(' + lin(1, -c, 'k') + ')' if c else '^2'} < 0$. The second condition gives $(k {sg(p)})(k {sg(-q)}) > 0$. Together with $k < 0$: $k < {-p}$.")
@tpl("tm_minexp", 3)
def _(R):
    a, b, base = R.randint(-5, 7), R.randint(-10, 30), R.choice([2, 3, 5]); big = base * base
    if a in (0, 1): return None
    if a > 0: return mc(f"What is the least value of ${big}^x - {2 * a} \\cdot {base}^x {sg(b)}$ for real $x$?" if b else f"What is the least value of ${big}^x - {2 * a} \\cdot {base}^x$ for real $x$?", b - a * a, [b, b + a * a, 1 - 2 * a + b, b - 4 * a * a, b - 2 * a], f"Let $t = {base}^x$, $t > 0$. Then ${poly([1, -2 * a, b], 't')} = (t - {a})^2 {sg(b - a * a)}$. The value $t = {a}$ is possible, because it is positive.")
    return mc(f"Which statement about $f(x) = {big}^x + {-2 * a} \\cdot {base}^x {sg(b)}$ is true for all real $x$?" if b else f"Which statement about $f(x) = {big}^x + {-2 * a} \\cdot {base}^x$ is true for all real $x$?", f"$f(x) > {b}$, and $f$ has no least value", [f"The least value of $f$ is ${b - a * a}$", f"The least value of $f$ is ${b}$", f"The least value of $f$ is ${1 - 2 * a + b}$", "$f$ takes all real values"], f"Let $t = {base}^x$, $t > 0$. Then $f = (t + {-a})^2 {sg(b - a * a)}$ grows with $t$. When $t$ gets close to 0, $f$ gets close to ${b}$ but never reaches it.")
@tpl("tm_expquad", 2)
def _(R):
    p, q, b = R.randint(2, 9), R.randint(2, 12), R.choice([2, 3, 5])
    if p == q: return None
    k = round(math.log(p * q, b)); nice = b ** k == p * q; ans = d(k) if nice else f"$\\log_{{{b}}} {p * q}$"
    return mc(f"What is the sum of the solutions of ${b * b}^x - {p + q} \\cdot {b}^x + {p * q} = 0$?", ans, [f"$\\log_{{{b}}} {p + q}$", d(p + q), d(p * q), f"$\\log_{{{b * b}}} {p * q}$", f"$\\log_{{{b}}} {p} \\cdot \\log_{{{b}}} {q}$"], f"With $t = {b}^x$: $t^2 - {p + q}t + {p * q} = 0$, $t = {p}$ or $t = {q}$. The sum is $\\log_{{{b}}} {p} + \\log_{{{b}}} {q} = \\log_{{{b}}} {p * q}$" + (f" $= {k}$." if nice else "."))
@tpl("tm_logbase", 2)
def _(R):
    b, j, k, s = R.choice([2, 3, 5]), R.choice([2, 3, 4]), R.choice([0, 0, 4, 6]), R.choice([1, 1, -1]); e = R.choice([-6, -4, -3, -2, 2, 3, 4, 6, 8]); tot = F(1) + F(s, j) + (F(1, k) if k and k != j else 0); k = 0 if k == j else k; r = tot * e
    if abs(e) > {2: 8, 3: 4, 5: 3}[b]: return None
    return mc(f"Solve $\\log_{{{b}}} x {'+' if s > 0 else '-'} \\log_{{{b ** j}}} x{f' + {chr(92)}log_{{{b ** k}}} x' if k else ''} = {fr(r)}$.", d(F(b) ** e), [d(F(b) ** -e), d(F(b) ** (e // 2)) if e % 2 == 0 else d(F(b) ** (e + 1)), d(F(b) ** (e - 1)), d(F(b) ** (e + 2)), d(b * e)], f"$\\log_{{{b ** j}}} x = \\frac{{1}}{{{j}}}\\log_{{{b}}} x${f' and {chr(92)}log_{{{b ** k}}} x = {chr(92)}frac{{1}}{{{k}}}{chr(92)}log_{{{b}}} x$'.replace('and ', 'and $') if k else ''}. So ${fr(tot)}\\log_{{{b}}} x = {fr(r)}$, $\\log_{{{b}}} x = {e}$.")
@tpl("tm_remfac", 2)
def _(R):
    a, b, p, q = R.randint(-5, 5), R.randint(-9, 9), R.choice([1, 2, -1, -2, 3, -3]), R.choice([1, 2, -1, -2, 3, -3]); c = -(p ** 3 + a * p * p + b * p); f = lambda x: x ** 3 + a * x * x + b * x + c
    if p in (q, -q) and p * p == q * q and p == q or not a or not b or not c or abs(c) > 30 or abs(f(q)) > 60 or not f(q): return None
    eq = lambda x, v: f"${co(x * x, 'a')} {'+' if x > 0 else '-'} {co(abs(x), 'b')} = {v - x ** 3 - c}$"
    return mc(f"The polynomial $x^3 + ax^2 + bx {sg(c)}$ is divisible by $(x {sg(-p)})$ and leaves the remainder ${f(q)}$ when it is divided by $(x {sg(-q)})$. What is $a + b$?", a + b, [a - b, -a - b, a + b + c, a, b], f"By the remainder theorem the polynomial is 0 at $x = {p}$ and ${f(q)}$ at $x = {q}$: {eq(p, 0)} and {eq(q, f(q))}. So $a = {a}$, $b = {b}$.")
@tpl("tm_intcount", 2)
def _(R):
    a, b, c = R.randint(-6, 0), R.randint(1, 5), R.randint(3, 9); k = R.randrange(3)
    if k == 0:
        s, p = a + c, a * c; n = [x for x in range(-60, 60) if (x - a) * (x - c) <= 0 and x * x > b * b]; st = f"$x^2 {sg(-s)}x {sg(p)} \\le 0$ and $x^2 > {b * b}$" if s else f"$x^2 \\le {c * c}$ and $x^2 > {b * b}$"; w = f"The first inequality gives ${a} \\le x \\le {c}$, the second one gives $x < {-b}$ or $x > {b}$."
    elif k == 1:
        if b >= c: return None
        n = [x for x in range(-60, 60) if (x * x - c * c) * (x - b) < 0 and x > -c - 6]; lo = -c - 6; n = [x for x in n if x >= lo]; st = f"$(x^2 - {c * c})(x - {b}) < 0$ and $x > {lo - 1}$"; w = f"The product is negative for $x < {-c}$ and for ${b} < x < {c}$."
    else:
        n = [x for x in range(-60, 60) if x != b and F(x + c, x - b) <= 0]; st = f"$\\frac{{x + {c}}}{{x - {b}}} \\le 0$"; w = f"The signs of $x + {c}$ and $x - {b}$ must be different: ${-c} \\le x < {b}$. The value $x = {b}$ is not allowed."
    m = len(n)
    return mc(f"How many integers $x$ satisfy {st}?", m, [m + 1, m - 1, m + 2, m - 2 if m > 2 else m + 3, 2 * m], w + f" The integers are {f'from ${n[0]}$ to ${n[-1]}$' if m > 3 and n == list(range(n[0], n[-1] + 1)) else ', '.join(f'${x}$' for x in n)}.", pos=1) if m > 1 else None
@tpl("tm_symm", 2)
def _(R):
    s, p, k = R.choice([-5, -4, -3, 2, 3, 4, 5, 6]), R.choice([-4, -3, -2, -1, 1, 2, 3, 5]), R.randrange(4); s2 = s * s - 2 * p; s3 = s ** 3 - 3 * s * p; s4 = s2 * s2 - 2 * p * p
    if s * s < 4 * p: return None
    ex, v, ws, e = [("x^3 + y^3", s3, [s ** 3, s ** 3 - s * p, s ** 3 + 3 * s * p, s * s2], f"$x^3 + y^3 = (x + y)^3 - 3xy(x + y) = {s ** 3} {sg(-3 * p * s)}$"), ("x^4 + y^4", s4, [s ** 4, s2 * s2, s2 * s2 - p * p, s ** 4 - 2 * p * p], f"$x^2 + y^2 = {s2}$, $x^4 + y^4 = {s2}^2 - 2 \\cdot {pr(p)}^2$"), (r"\frac{x}{y} + \frac{y}{x}", F(s2, p), [F(s * s, p), F(s, p), F(s2, s) if s else None, F(s * s + 2 * p, p)], f"$\\frac{{x^2 + y^2}}{{xy}} = {fr(F(s2, p))}$"), (r"\frac{1}{x^2} + \frac{1}{y^2}", F(s2, p * p), [F(s * s, p * p), F(1, s2) if s2 else None, F(s, p), F(s2, p)], f"$\\frac{{x^2 + y^2}}{{(xy)^2}} = {fr(F(s2, p * p))}$")][k]
    return mc(f"Real numbers $x$ and $y$ satisfy $x + y = {s}$ and $xy = {p}$. What is ${ex}$?", v, ws, e + ".")
@tpl("tm_modcount", 3)
def _(R):
    k, a = R.randrange(2), R.randint(1, 9); b = R.choice([0, a, R.randint(1, 12), R.randint(1, 12)]); n = 2 if b == 0 or b > a else 3 if b == a else 4; h = R.randint(-4, 4)
    if k: return fixed(f"How many real solutions does $\\big||x{f' {sg(-h)}' if h else ''}| - {a}\\big| = {b}$ have?", ["0", "1", "2", "3", "4"], n, f"$|x{f' {sg(-h)}' if h else ''}|$ must be ${a + b}$" + (f" or ${a - b}$" if b else "") + ". " + (f"The number ${a - b}$ is negative and gives no solutions." if b > a else "Zero gives one solution and a positive number gives two." if b == a else "Each positive number gives two solutions."))
    c = h * h - a
    return fixed(f"How many real solutions does $|{poly([1, -2 * h, c])}| = {b}$ have?", ["0", "1", "2", "3", "4"], n, f"${poly([1, -2 * h, c])} = {f'(x {sg(-h)})^2' if h else 'x^2'} - {a}$, so {f'$(x {sg(-h)})^2$' if h else '$x^2$'} must be ${a + b}$" + (f" or ${a - b}$" if b else "") + ". " + (f"The number ${a - b}$ is negative and gives no solutions." if b > a else "Zero gives one solution and a positive number gives two." if b == a else "Each positive number gives two solutions."))
@tpl("tm_fshift", 1)
def _(R):
    h, a, b, k = R.choice([1, 2, 3, -1, -2, -3]), R.randint(-5, 5), R.randint(-9, 9), R.randint(-3, 6); g = lambda x: x * x + a * x + b; v = g(k - h)
    return mc(f"For all real $x$, $f(x {sg(h)}) = {poly([1, a, b])}$. What is $f({k})$?", v, [g(k), g(k + h), g(k) + h, g(k) - h, v + h], f"Take $x = {k - h}$: then $x {sg(h)} = {k}$, and $f({k}) = {v}$.")
@tpl("tm_quadsq", 2)
def _(R):
    a, k = R.randint(1, 7), R.choice([F(1, 1), 2, 3, 5, 6, 10]); m = R.choice([1, -1]); num = R.choice([1, 6, 12, 20, 30, 60]) ; c = a * a + k
    return mc(f"What is the greatest value of $\\frac{{{num}}}{{x^2 {sg(2 * a * m)}x + {fr(c)}}}$ for real $x$?", F(num) / k, [F(num) / c, num, F(num) / (a * a), F(num) / (k + 1), F(num) * k if k != 1 else None], f"The denominator is $(x {sg(a * m)})^2 + {fr(k)}$. Its least value is {fr(k)}, and it is never zero. The fraction is the greatest when the denominator is the least.")

# ================= 1.2 Sequences =================
@tpl("tm_tele", 3)
def _(R):
    k, n, t = R.randint(1, 4), R.randint(5, 12), R.randrange(3)
    if t == 0: return mc(f"What is the value of $\\frac{{1}}{{\\sqrt{{{k * k}}} + \\sqrt{{{k * k + 1}}}}} + \\frac{{1}}{{\\sqrt{{{k * k + 1}}} + \\sqrt{{{k * k + 2}}}}} + \\ldots + \\frac{{1}}{{\\sqrt{{{n * n - 1}}} + \\sqrt{{{n * n}}}}}$?", n - k, [n, n + k, n * n - k * k, n - k - 1, n - k + 1, f"$\\frac{{1}}{{{n - k}}}$"], f"$\\frac{{1}}{{\\sqrt{{m}} + \\sqrt{{m + 1}}}} = \\sqrt{{m + 1}} - \\sqrt{{m}}$. All the middle terms cancel: $\\sqrt{{{n * n}}} - \\sqrt{{{k * k}}} = {n - k}$.")
    if t == 1:
        m = R.randint(9, 40); return mc(f"What is the value of $\\frac{{1}}{{{k} \\cdot {k + 1}}} + \\frac{{1}}{{{k + 1} \\cdot {k + 2}}} + \\ldots + \\frac{{1}}{{{m - 1} \\cdot {m}}}$?", F(1, k) - F(1, m), [F(1, k), F(1, k) + F(1, m), F(1, k) - F(1, m - 1), F(1, k * m), F(1, k + 1) - F(1, m)], f"$\\frac{{1}}{{r(r + 1)}} = \\frac{{1}}{{r}} - \\frac{{1}}{{r + 1}}$. All the middle terms cancel: $\\frac{{1}}{{{k}}} - \\frac{{1}}{{{m}}}$.")
    b = R.choice([2, 3]); p = R.randint(3, 6 if b == 2 else 5); N = b ** p - 1; return mc(f"What is the value of $\\log_{{{b}}}\\left(1 + \\frac{{1}}{{1}}\\right) + \\log_{{{b}}}\\left(1 + \\frac{{1}}{{2}}\\right) + \\ldots + \\log_{{{b}}}\\left(1 + \\frac{{1}}{{{N}}}\\right)$?", p, [p + 1, p - 1, N, f"$\\log_{{{b}}} {N}$", 1], f"$1 + \\frac{{1}}{{r}} = \\frac{{r + 1}}{{r}}$. The product of these fractions is {N + 1}, and $\\log_{{{b}}} {N + 1} = {p}$.")
@tpl("tm_geoap", 3)
def _(R):
    p, q = R.randint(2, 7), R.randint(4, 22); A, B = p - 1, q - 1
    if B <= A or B == 2 * A: return None
    r = F(B - A, A); W = ["", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]; o = lambda n: W[n] if n < 11 else f"{n}" + ("th" if n % 100 in (11, 12, 13) else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))
    return mc(f"The first, {o(p)} and {o(q)} terms of an arithmetic sequence are three consecutive terms of a geometric sequence. The common difference is not zero. What is the common ratio?", r, [F(A, B - A), F(q, p), F(B, A), r + 1, F(q - p, p)], f"Let the terms be $a$, $ar$, $ar^2$. In the arithmetic sequence $ar - a = {co(A, 'd')}$ and $ar^2 - ar = {co(B - A, 'd')}$. Divide: $r = {fr(r)}$.")
@tpl("tm_infcond", 3)
def _(R):
    k, c, m = R.choice([2, 3, 4, 5]), R.randint(-7, 7), R.randrange(2)
    if c == 0: return None
    lo, hi = F(c - 1, k), F(c + 1, k)
    if m: return mc(f"For which values of $x$ does the series $1 + ({lin(k, -c)}) + ({lin(k, -c)})^2 + \\ldots$ have a sum to infinity?", ins(lo, hi, "x"), [ins(-hi, -lo, "x"), ins(-1, 1, "x"), f"$x < {fr(hi)}$", ins(F(-1, k), F(1, k), "x"), out(lo, hi, "x")], f"The common ratio is ${lin(k, -c)}$. It must be between $-1$ and 1: ${c - 1} < {k}x < {c + 1}$.")
    s = R.choice([2, 3, 4, 5, F(3, 2), F(4, 3), F(2, 3), F(3, 4)]); r = 1 - 1 / F(s); x = (r + c) / k
    return mc(f"The sum to infinity of $1 + ({lin(k, -c)}) + ({lin(k, -c)})^2 + \\ldots$ is ${fr(s)}$. What is $x$?", x, [(-r + c) / k, (F(s) + c) / k, (F(s) - 1 + c) / k, r, (1 + 1 / F(s) + c) / k], f"$\\frac{{1}}{{1 - r}} = {fr(s)}$, so $r = {fr(r)}$. From ${lin(k, -c)} = {fr(r)}$ we get $x = {fr(x)}$.")
@tpl("tm_infsq", 3)
def _(R):
    r = F(*R.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (-1, 2), (-1, 3), (-1, 4), (-2, 3)])); a = R.choice([1, 2, 3, 4, 6, 8, 10, 12]); S = a / (1 - r); T_ = a * a / (1 - r * r); k = R.randrange(2)
    if k: return mc(f"The sum to infinity of a geometric sequence is ${fr(S)}$. The sum to infinity of the squares of its terms is ${fr(T_)}$. What is the common ratio?", r, [-r, r * r, 1 - r, 1 / (1 + r), (1 - r) / (1 + r)], f"$\\frac{{a}}{{1 - r}} = {fr(S)}$ and $\\frac{{a^2}}{{1 - r^2}} = {fr(T_)}$. Divide the second one by the square of the first one: $\\frac{{1 - r}}{{1 + r}} = {fr(T_ / S ** 2)}$, so $r = {fr(r)}$.")
    O = a / (1 - r * r); return mc(f"A geometric sequence has the sum to infinity ${fr(S)}$. Its first, third, fifth and all the other odd-numbered terms have the sum ${fr(O)}$. What is the common ratio?", r, [-r, r * r, 1 - r, O / S, 1 / (1 + r) + 1], f"The odd-numbered terms have the ratio $r^2$. $\\frac{{a}}{{1 - r}} : \\frac{{a}}{{1 - r^2}} = 1 + r = {fr(S / O)}$, so $r = {fr(r)}$.")
@tpl("tm_period", 3)
def _(R):
    k, a, n = R.randrange(3), F(R.choice([2, 3, 4, 5, -2, -3, F(1, 2), F(1, 3)])), R.randint(50, 130); u = [a]; c = R.choice([2, 3, 6, 12])
    if k == 1 and a in (1, -1) or n % 3 == 1 and k == 0: return None
    f, st, per = [(lambda x: 1 - 1 / x, r"1 - \frac{1}{u_n}", 3), (lambda x: (1 + x) / (1 - x), r"\frac{1 + u_n}{1 - u_n}", 4), (lambda x: 1 / (1 - x), r"\frac{1}{1 - u_n}", 3)][k]
    for _ in range(per): u.append(f(u[-1]))
    assert u[per] == a; v = u[(n - 1) % per]
    if R.random() < .6: return mc(f"A sequence is defined by $u_1 = {fr(a)}$ and $u_{{n+1}} = {st}$. What is $u_{{{n}}}$?", v, [x for x in u[:per] if x != v] + [-v, v + 1, 1 / v], f"The first terms are ${'$, $'.join(fr(x) for x in u[:per + 1])}$. The sequence repeats every {per} terms, and {n} leaves the remainder {n % per} when divided by {per}.")
    N = R.choice([30, 60, 90, 120]) ; s = sum(u[:per]) * (N // per) if N % per == 0 else None
    return mc(f"A sequence is defined by $u_1 = {fr(a)}$ and $u_{{n+1}} = {st}$. What is the sum of its first {N} terms?", s, [N * a, sum(u[:per]), s + a, s / 2, s - a], f"The first terms are ${'$, $'.join(fr(x) for x in u[:per + 1])}$. The sequence repeats every {per} terms. One period has the sum ${fr(sum(u[:per]))}$, and there are {N // per} periods.") if s is not None else None
@tpl("tm_sumnot", 2)
def _(R):
    p, q, N = R.choice([(2, 3), (3, 2), (2, 5), (5, 2), (3, 5), (5, 3), (4, 3), (3, 4), (2, 7)]) + (R.choice([60, 90, 100, 120, 150, 200, 210, 300]),); l = p * q // math.gcd(p, q); S = lambda m: sum(range(m, N + 1, m)); v = S(p) - S(l)
    return mc(f"What is the sum of all positive integers up to {N} that are divisible by {p} but not by {q}?", v, [S(p), S(p) - S(q) if S(p) > S(q) else S(p) + S(q), S(p) + S(l), v + p, S(1) - S(q)], f"The multiples of {p} up to {N} have the sum {S(p)}. Among them the multiples of {l} have the sum {S(l)}. ${S(p)} - {S(l)} = {v}$.", pos=1)
@tpl("tm_apmax", 2)
def _(R):
    e, a = R.choice([2, 3, 4, 5, 6, 7]), R.randint(15, 60); n = (a + e - 1) // e; s = lambda m: m * (2 * a - (m - 1) * e) // 2; v = max(s(m) for m in range(1, 60)); z = a % e == 0
    return mc(f"An arithmetic sequence has the first term {a} and the common difference $-{e}$. What is the greatest possible value of the sum of its first $n$ terms?", v, [s(n + 1) if not z else s(n + 2), s(n - 1), a * n, v + e, v + a], f"Add terms while they are positive. The last positive term is ${a - (n - 1) * e}$, the term number {n}. $S_{{{n}}} = \\frac{{{n}({a} + {a - (n - 1) * e})}}{{2}} = {v}$." + (" The next term is 0 and does not change the sum." if z else ""), pos=1)
@tpl("tm_bincoef", 2)
def _(R):
    k, n = R.randrange(3), R.randint(4, 8); a, b = R.choice([1, 2, 3, -1, -2]), R.choice([1, 2, -1, -2, 3]); C = math.comb
    if k == 0:
        m = R.randint(2, 3); v = C(n, m) * b ** m + a * C(n, m - 1) * b ** (m - 1); return mc(f"What is the coefficient of $x^{m}$ in the expansion of $(1 {sg(a) if abs(a) > 1 else '+ ' if a > 0 else '- '}x)(1 {sg(b) if abs(b) > 1 else '+ ' if b > 0 else '- '}x)^{n}$?", v, [C(n, m) * b ** m, a * C(n, m - 1) * b ** (m - 1), C(n, m) * b ** m - a * C(n, m - 1) * b ** (m - 1), a * C(n, m) * b ** m, -v], f"The term $x^{m}$ comes from $1 \\cdot {C(n, m) * b ** m}x^{m}$ and from ${co(a)} \\cdot {pr(C(n, m - 1) * b ** (m - 1))}{'x' if m == 2 else 'x^2'}$. Together: ${v}$.") if v else None
    if k == 1:
        n = R.choice([3, 6, 9]); j = n // 3 * 2; v = C(n, j) * a ** j; return mc(f"What is the constant term in the expansion of $\\left(x^2 {'+' if a > 0 else '-'} \\frac{{{abs(a)}}}{{x}}\\right)^{n}$?", v, [C(n, j), -v, C(n, j) * a ** (n - j), C(n, n // 2) * a ** (n // 2), a ** n], f"The general term is $\\binom{{{n}}}{{r}}(x^2)^{{{n} - r}}\\left({'-' if a < 0 else ''}\\frac{{{abs(a)}}}{{x}}\\right)^r$ with the power of $x$ equal to ${2 * n} - 3r$. It is zero for $r = {j}$: $\\binom{{{n}}}{{{j}}} \\cdot {pr(a)}^{j} = {v}$.") if abs(v) < 20000 else None
    p, q = n * b, C(n, 2) * b * b; return mc(f"The expansion of $(1 + ax)^n$ starts with $1 {sg(p)}x + {q}x^2$. The number $n$ is a positive integer. What is $n$?", n, [n + 1, n - 1, 2 * n, abs(p), n + 2], f"$na = {p}$ and $\\frac{{n(n - 1)}}{{2}}a^2 = {q}$. Then $n^2a^2 - na^2 = {2 * q}$, ${p * p} - {pr(p)}a = {2 * q}$, $a = {b}$ and $n = {n}$.", pos=1)
@tpl("tm_sigma", 1)
def _(R):
    a, b, m, n = R.randint(2, 7), R.randint(-9, 9), R.randint(1, 9), R.randint(12, 40); s = sum(a * r + b for r in range(m, n + 1)); c = n - m + 1
    return mc(f"What is $\\displaystyle\\sum_{{r={m}}}^{{{n}}} ({lin(a, b, 'r')})$?", s, [s - (a * m + b), s + a * n + b, sum(a * r + b for r in range(1, n + 1)) if m > 1 else s + a, s - b * c + b if b else s - a, c * (a * n + b)], f"There are ${n} - {m} + 1 = {c}$ terms of an arithmetic sequence. The first is {a * m + b}, and the last is {a * n + b}. The sum is $\\frac{{{c}({a * m + b} + {a * n + b})}}{{2}} = {s}$.")

# ================= 1.3 Trigonometry =================
SPEC = {F(1, 2): (30, 150), F(-1, 2): (210, 330), F(1): (90,), F(-1): (270,), F(0): (0, 180)}
CSP = {F(1, 2): (60, 300), F(-1, 2): (120, 240), F(1): (0,), F(-1): (180,), F(0): (90, 270)}
@tpl("tm_trcount", 2)
def _(R):
    f, k, c = R.choice(["sin", "cos", "tan"]), R.randint(2, 7), R.choice([F(1), F(-1), F(0), F(1, 2), F(-1, 3), F(2, 5), F(3, 2), 2]); pi2 = R.choice([1, 2])
    if f != "tan" and abs(c) > 1: return None
    N = 0; K = k * pi2  # kx runs from 0 to K*pi
    if f == "tan": N = K + 1 if c == 0 else K
    elif f == "sin": N = K + 1 if c == 0 else len([m for m in range(K + 1) if (m + F(1, 2)) <= K and m % 2 == (0 if c > 0 else 1)]) * (1 if abs(c) == 1 else 2)
    else:
        per = [0] * 3
        if c == 0: N = K
        elif c == 1: N = K // 2 + 1
        elif c == -1: N = (K + 1) // 2
        else: N = K       # one solution in every half period, never at its ends
    u = f"{k}x"
    return mc(f"How many solutions does $\\{f} {u} = {fr(c)}$ have for $0 \\le x \\le {'2' if pi2 == 2 else ''}\\pi$?", N, [N + 1, N - 1, 2 * N, k, N + 2, K // 2 if K // 2 != N else None], f"The angle ${u}$ goes from 0 to ${K}\\pi$. Count on the graph of $\\{f}$ how many times the value ${fr(c)}$ is taken there" + (", with the ends of the interval." if c in (0, 1, -1) else "."), pos=1) if N else None
@tpl("tm_trquad", 3)
def _(R):
    sn = R.random() < .5; r1, r2 = R.choice([F(1, 2), F(-1, 2), F(1), F(-1), F(0)]), R.choice([F(1, 2), F(-1, 2), F(1), F(-1), F(0), F(2), F(-2), F(3), F(-3)]); m = R.randrange(2)
    if r1 == r2: return None
    D = r1.denominator * r2.denominator; A, B, C_ = D, -D * (r1 + r2), D * r1 * r2; f, g = ("sin", "cos") if sn else ("cos", "sin"); tb = SPEC if sn else CSP; sol = sorted(set(tb[r1]) | set(tb.get(r2, ())))
    # A f^2 + B f + C = 0 is written with g^2 = 1 - f^2
    if B == 0: return None
    lhs = f"{co(A, chr(92) + g + '^2 x')}"; rhs = poly([B, A + C_], "@").replace("@", f"\\{f} x"); bad = [r for r in (r1, r2) if abs(r) > 1]
    a = len(sol) if m else sum(sol); ask = "How many solutions does the equation have" if m else "What is the sum of its solutions"
    wr = [a + 1, a - 1, a + 2, 2 * a] if m else [a + 180, abs(a - 180), sum(tb[r1]), 360, 540]
    return mc(f"{ask.replace('the equation', f'${lhs} = {rhs}$') if m else f'The equation ${lhs} = {rhs}$ is solved for $0^{chr(92)}circ {chr(92)}le x < 360^{chr(92)}circ$. ' + ask}{' for $0^' + chr(92) + 'circ ' + chr(92) + 'le x < 360^' + chr(92) + 'circ$' if m else ''}?", a, wr, f"Use $\\{g}^2 x = 1 - \\{f}^2 x$: ${poly([A, B, C_], '@').replace('@^2', chr(92) + f + '^2 x').replace('@', chr(92) + f + ' x')} = 0$, so $\\{f} x = {fr(r1)}$ or $\\{f} x = {fr(r2)}$." + (f" The value ${fr(bad[0])}$ is impossible." if bad else "") + f" The solutions are {', '.join(f'{z}°' for z in sol)}.", "" if m else "°", pos=1)
@tpl("tm_trmax", 3)
def _(R):
    k, m, sn, big = R.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]), R.randint(-4, 6), R.random() < .5, R.random() < .5; f, g = ("sin", "cos") if sn else ("cos", "sin"); h = lambda u: 1 - u * u + k * u + m; tip = F(k, 2)
    v = (h(tip) if abs(tip) <= 1 else max(h(1), h(-1))) if big else min(h(F(1)), h(F(-1))); v = F(v)
    return mc(f"What is the {'greatest' if big else 'least'} value of $\\{g}^2 x {sg(k) if abs(k) > 1 else '+' if k > 0 else '-'}\\{f} x{f' {sg(m)}' if m else ''}$ for real $x$?", v, [h(tip) if h(tip) != v else h(F(1)), min(h(F(1)), h(F(-1))) if big else max(h(F(1)), h(F(-1))), 1 + abs(k) + m, m - abs(k), m, 1 + m], f"Let $u = \\{f} x$, $-1 \\le u \\le 1$. The expression is $1 - u^2 {sg(k) if abs(k) > 1 else '+' if k > 0 else '-'}u{f' {sg(m)}' if m else ''}$, a parabola with the top at $u = {fr(tip)}$. " + ("This point is inside the interval." if big and abs(tip) <= 1 else "This point is outside the interval, so the greatest value is at an end." if big else "The least value is at an end of the interval.") + f" The value is ${fr(v)}$.")
@tpl("tm_trgiven", 1)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (7, 24, 25), (24, 7, 25), (20, 21, 29), (21, 20, 29)]); k = R.randrange(4); rg = lambda a_, b_: f"${a_}^\\circ < \\theta < {b_}^\\circ$"
    S, C_, T_ = F(a, c), F(b, c), F(a, b)
    st, v, ws, e = [(f"$\\sin\\theta = {fr(S)}$ and {rg(90, 180)}. What is $\\cos\\theta$?", -C_, [C_, -S, -T_, -1 / T_], "In the second quadrant the cosine is negative"), (f"$\\cos\\theta = {fr(-C_)}$ and {rg(180, 270)}. What is $\\tan\\theta$?", T_, [-T_, 1 / T_, S, -1 / T_], "In the third quadrant the sine and the cosine are negative, so the tangent is positive"), (f"$\\tan\\theta = {fr(-T_)}$ and {rg(270, 360)}. What is $\\sin\\theta$?", -S, [S, -C_, C_, -1 / T_], "In the fourth quadrant the sine is negative"), (f"$\\sin\\theta = {fr(-S)}$ and {rg(270, 360)}. What is $\\tan\\theta$?", -T_, [T_, -1 / T_, C_, -C_], "In the fourth quadrant the sine is negative and the cosine is positive")][k]
    return mc(st, v, ws, f"{e}. The right triangle with the sides {min(a, b)}, {max(a, b)}, {c} gives the size: ${fr(v)}$.")
@tpl("tm_triarea", 3)
def _(R):
    a, b, (s, c_) = R.randint(3, 12), R.randint(3, 12), R.choice([(F(3, 5), F(4, 5)), (F(4, 5), F(3, 5)), (F(5, 13), F(12, 13)), (F(12, 13), F(5, 13))]); K = F(a * b) * s / 2; big = R.random() < .6; z = F(a * a + b * b) + (2 if big else -2) * a * b * c_; o = F(a * a + b * b) - (2 if big else -2) * a * b * c_
    if z.denominator > 1 or K.denominator > 1 or o <= 0 or b < a: return None
    R_ = lambda q: f"${sq(int(q))}$"
    return mc(f"Two sides of a triangle are {a} cm and {b} cm long, and its area is {fr(K)} cm². What is the {'greatest' if big else 'least'} possible length of the third side?", R_(z), [R_(o), R_(a * a + b * b), d(a + b) if big else d(abs(a - b) or 1), R_(z + 2 * a if z + 2 * a != o else z + a)], f"$\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} \\cdot \\sin C = {fr(K)}$, $\\sin C = {fr(s)}$. Then $\\cos C = \\pm{fr(c_)}$: the angle can be acute or obtuse. The third side is {'greatest for the obtuse' if big else 'least for the acute'} angle: $c^2 = {a * a} + {b * b} {'+' if big else '-'} 2 \\cdot {a} \\cdot {b} \\cdot {fr(c_)} = {fr(z)}$.", " cm")
@tpl("tm_segment", 2)
def _(R):
    r, (q, s) = R.choice([2, 3, 4, 6, 8, 10, 12]), R.choice([(F(1, 3), r"\sqrt{3}"), (F(1, 2), "1"), (F(2, 3), r"\sqrt{3}"), (F(1, 6), "h")]); A = r * r * q / 2
    tr = {r"\sqrt{3}": (F(r * r, 4), r"\sqrt{3}"), "1": (F(r * r, 2), ""), "h": (F(r * r, 4), "")}[s]; t = lambda k: (co(k, r"\sqrt{3}") if tr[1] else fr(k)) if F(k).denominator == 1 else (rf"\frac{{{co(F(k).numerator, tr[1]) if tr[1] else F(k).numerator}}}{{{F(k).denominator}}}"); v = lambda A_, k: f"${pim(A_)} - {t(k)}$"
    return mc(f"A chord cuts a circle with a radius of {r} cm. The angle between the radii to its ends is ${pim(q)}$ radians. What is the area of the smaller segment that the chord cuts off?", v(A, tr[0]), [v(2 * A, tr[0]), v(A, 2 * tr[0]), f"${pim(A)}$", v(q * r, tr[0]), v(A, tr[0] / 2)], f"The sector: $\\frac{{1}}{{2}}r^2\\theta = {pim(A)}$. The triangle: $\\frac{{1}}{{2}}r^2\\sin\\theta = {t(tr[0])}$. Subtract.", " cm²")
@tpl("tm_trjoint", 3)
def _(R):
    B = [("\\sin x > \\frac{1}{2}", lambda t: math.sin(t) > .5), ("\\cos x < 0", lambda t: math.cos(t) < 0), ("\\cos x > \\frac{1}{2}", lambda t: math.cos(t) > .5), ("\\sin x < 0", lambda t: math.sin(t) < 0), ("\\tan x > 1", lambda t: math.tan(t) > 1), ("\\cos x > -\\frac{1}{2}", lambda t: math.cos(t) > -.5), ("\\sin x > -\\frac{1}{2}", lambda t: math.sin(t) > -.5), ("\\tan x < 0", lambda t: math.tan(t) < 0), ("\\cos x < \\frac{\\sqrt{2}}{2}", lambda t: math.cos(t) < math.sqrt(.5)), ("\\sin x < \\frac{\\sqrt{3}}{2}", lambda t: math.sin(t) < math.sqrt(.75)), ("\\tan x < \\sqrt{3}", lambda t: math.tan(t) < math.sqrt(3))]
    (a, f), (b, g) = R.sample(B, 2); M = [math.radians(7.5 + 15 * i) for i in range(24)]; n = lambda h: sum(map(h, M)); both = n(lambda t: f(t) and g(t)); any_ = n(lambda t: f(t) or g(t)); q = lambda k: f"${pim(F(k, 12))}$"
    if both in (0, 24): return None
    iv = []; 
    for i in range(24):
        if f(M[i]) and g(M[i]):
            if iv and iv[-1][1] == i: iv[-1][1] = i + 1
            else: iv.append([i, i + 1])
    return mc(f"For $0 \\le x \\le 2\\pi$, what is the total length of the intervals where ${a}$ and ${b}$ are both true?", q(both), [q(any_) if any_ != both else q(both + 2), q(n(f)) if n(f) != both else None, q(n(g)) if n(g) != both else None, q(24 - both), q(both + 2), q(both + 4)], "Mark both conditions on one unit circle. Together they are true for " + " and ".join(f"${pim(F(i, 12))} < x < {pim(F(j, 12))}$" for i, j in iv) + ".")

# ================= 1.4 Calculus =================
@tpl("tm_tantri", 2)
def _(R):
    a, b, c, p = R.choice([1, 1, 2, -1]), R.randint(-5, 5), R.randint(-6, 8), R.choice([-2, -1, 1, 2, 3]); m = 2 * a * p + b; y = a * p * p + b * p + c; k = y - m * p
    if m == 0 or k == 0: return None
    A = F(k * k, 2 * abs(m)); return mc(f"The tangent to $y = {poly([a, b, c])}$ at the point with $x = {p}$ and the coordinate axes form a triangle. What is its area?", A, [2 * A, F(k * k, abs(m) * 4), F(abs(k), 2 * abs(m)), F(k * k * abs(m), 2), F(y * y, 2 * abs(m)) if y else None], f"The slope is ${lin(2 * a, b).replace('x', chr(92) + 'cdot ' + pr(p))} = {m}$, and the point is $({p}§{y})$. The tangent $y = {lin(m, k)}$ meets the axes at $(0§{k})$ and $({fr(F(-k, m))}§0)$. The area is $\\frac{{1}}{{2}} \\cdot {abs(k)} \\cdot {fr(abs(F(k, m)))}$.", pos=1)
@tpl("tm_incr", 3)
def _(R):
    m, e, s = R.choice([1, 2, 3, 4, 5]), R.randint(-9, 9), R.choice([1, -1]); c = 3 * m * m; w = "increasing" if s > 0 else "decreasing"; t = f"{'-' if s < 0 else ''}x^3 + kx^2 {'+' if s > 0 else '-'} {c}x" + (f" {sg(e)}" if e else "")
    return mc(f"The function $f(x) = {t}$ is {w} for all real $x$. What is the complete set of values of $k$?", f"$-{3 * m} \\le k \\le {3 * m}$", [f"$k \\le -{3 * m}$ or $k \\ge {3 * m}$", f"$k \\ge {3 * m}$", f"$-{6 * m} \\le k \\le {6 * m}$", f"$0 \\le k \\le {3 * m}$", f"$-{m} \\le k \\le {m}$"], f"$f'(x) = {'-' if s < 0 else ''}3x^2 + 2kx {'+' if s > 0 else '-'} {c}$ must never be {'negative' if s > 0 else 'positive'}, so its discriminant is not positive: $4k^2 - 4 \\cdot 3 \\cdot {c} \\le 0$, $k^2 \\le {9 * m * m}$.")
@tpl("tm_cubroots", 3)
def _(R):
    p, q = sorted(R.sample(range(-3, 5), 2)); f = lambda x: 2 * x ** 3 - 3 * (p + q) * x * x + 6 * p * q * x; hi, lo = f(p), f(q); k = R.randrange(2)
    if hi - lo > 130: return None
    pl = poly([2, -3 * (p + q), 6 * p * q, 0])
    if k: return mc(f"The equation ${pl} = k$ has three different real solutions. What is the complete set of values of $k$?", ins(lo, hi), [out(lo, hi), ins(-hi, -lo) if -hi != lo else f"$k > {lo}$", ins(p, q), f"$k < {hi}$", f"$k > {hi}$"], f"The left side has the derivative $6(x {sg(-p)})(x {sg(-q)})$".replace("(x + 0)", "x").replace("(x - 0)", "x") + f". It has a maximum of {hi} at $x = {p}$ and a minimum of ${lo}$ at $x = {q}$. The horizontal line $y = k$ must be between them.")
    c = R.randint(lo - 12, hi + 12); n = 3 if lo < c < hi else 2 if c in (lo, hi) else 1
    return fixed(f"How many different real solutions does ${poly([2, -3 * (p + q), 6 * p * q, -c])} = 0$ have?", ["0", "1", "2", "3"], n, f"$f(x) = {poly([2, -3 * (p + q), 6 * p * q, -c])}$ has a maximum at $x = {p}$ with the value {hi - c} and a minimum at $x = {q}$ with the value {lo - c}. " + ("The signs are different, so the curve crosses the axis three times." if n == 3 else "One of them is zero, so the curve touches the axis there and crosses it once more." if n == 2 else "They have the same sign, so the curve crosses the axis only once."))
@tpl("tm_selfint", 3)
def _(R):
    p, q, b = R.choice([1, 2, 3, 6, 9]), R.choice([1, 3, 4, 6, -2, -4, -1]), R.choice([1, 2]); t = R.randrange(2)
    # f(x) = p x^2 + q x I or p x^2 + q I, where I is the integral from 0 to b
    k = F(q * b * b, 2) if t else F(q * b); z = F(p * b ** 3, 3)
    if k == 1: return None
    I = z / (1 - k); v = f"{co(q, 'x' if t else '')}".strip() or "1"; term = ("+ " if q > 0 else "- ") + ("" if abs(q) == 1 else str(abs(q))) + ("x" if t else "")
    return mc(f"A function $f$ satisfies $f(x) = {co(p, 'x^2')} {term}\\displaystyle\\int_0^{b} f(t)\\,dt$ for all real $x$. What is the value of $\\displaystyle\\int_0^{b} f(t)\\,dt$?", I, [z, z / (1 + k) if k != -1 else None, -I, z * (1 - k), z + k], f"The integral is a number, call it $I$. Integrate both sides from 0 to {b}: $I = {fr(z)} {sg(k) if abs(k) != 1 else '+ ' if k > 0 else '- '}I$. So $I = {fr(I)}$.")
@tpl("tm_areatwo", 3)
def _(R):
    p, q = sorted(R.sample(range(-3, 5), 2)); a, t = R.choice([1, 1, 2, 3]), R.randrange(2); m, c = R.randint(-3, 3), R.randint(-4, 6); A = F(a * (q - p) ** 3, 6)
    if t: y1 = poly([a, -a * (p + q) + m, a * p * q + c]); y2 = poly([m, c]) if m or c else None; yn = f"the line $y = {y2}$"
    else:
        b = R.choice([1, 2]); y1 = poly([a - b, -a * (p + q) + m, a * p * q + c]); y2 = poly([-b, m, c]); yn = f"$y = {y2}$"
        if a == b: return None
    if y2 is None: return None
    return mc(f"What is the area of the region between $y = {y1}$ and {yn}?", A, [2 * A, A / 2, F(a * (q - p) ** 2, 2), F((q - p) ** 3, 3), F(a * (q - p) ** 3, 3)], f"The curves meet where ${poly([a, -a * (p + q), a * p * q])} = 0$: $x = {p}$ and $x = {q}$. The area is $\\int_{{{p}}}^{{{q}}} {'' if a == 1 else a}(x {sg(-p)})({q} - x)\\,dx = {fr(A)}$.".replace("(x + 0)", "x").replace("(x - 0)", "x"), pos=1)
@tpl("tm_areacub", 2)
def _(R):
    p, q = R.randint(1, 4), R.randint(1, 4); I = lambda x: F(x ** 4, 4) - F((q - p) * x ** 3, 3) - F(p * q * x * x, 2); L1, L2 = I(0) - I(-p), I(q) - I(0); A = abs(L1) + abs(L2)
    return mc(f"What is the total area of the regions between the curve $y = x(x + {p})(x - {q})$ and the $x$-axis?", A, [abs(L1 + L2) if L1 + L2 else A / 2, abs(L1), abs(L2), A + 1, 2 * A], f"The curve is above the axis from $-{p}$ to 0 and below it from 0 to {q}. The two integrals are ${fr(L1)}$ and ${fr(L2)}$. Areas are positive, so add the sizes: ${fr(A)}$.", pos=1)
@tpl("tm_trap", 2)
def _(R):
    fs = [(r"2^x", lambda x: F(2) ** x, 1), (r"3^x", lambda x: F(3) ** x, 1), (r"x^2", lambda x: F(x * x), 1), (r"x^3", lambda x: F(x ** 3), 1), (r"\frac{1}{x}", lambda x: F(1, x), 1), (r"\frac{12}{x}", lambda x: F(12, x), 1), (r"10 - 2^x", lambda x: 10 - F(2) ** x, -1), (r"20x - x^2", lambda x: F(20 * x - x * x), -1), (r"x^4", lambda x: F(x ** 4), 1), (r"\frac{60}{x}", lambda x: F(60, x), 1), (r"30 - x^2", lambda x: F(30 - x * x), -1), (r"(\frac{1}{2})^x", lambda x: F(1, 2) ** x, 1)]
    s, f, cv = R.choice(fs); a, n = R.randint(1, 2) if "{x}" in s else R.randint(0, 2), R.choice([2, 3, 4]); b = a + n; ys = [f(a + i) for i in range(n + 1)]; T_ = (ys[0] + ys[-1]) / 2 + sum(ys[1:-1])
    if s == "10 - 2^x" and b > 3: return None
    o = lambda v, w: f"${fr(v)}$, which is too {w}"; g, l = ("large", "small") if cv > 0 else ("small", "large"); S = sum(ys) if sum(ys) != T_ else T_ + 1
    return mc(f"The trapezium rule with {n} strips of equal width is used to estimate $\\displaystyle\\int_{{{a}}}^{{{b}}} {s.replace('(', chr(92) + 'left(').replace(')', chr(92) + 'right)')}\\,dx$. What is the estimate, and how does it compare with the exact value?", o(T_, g), [o(T_, l), o(S, g), o(S, l), o(2 * T_, g)], f"Each strip has a width of 1: $\\frac{{1}}{{2}}({fr(ys[0])} + {fr(ys[-1])}) + {' + '.join(fr(y) for y in ys[1:-1])} = {fr(T_)}$. The curve bends {'up, so the chords lie above it' if cv > 0 else 'down, so the chords lie below it'}.")
@tpl("tm_optrect", 3)
def _(R):
    m, b = R.choice([1, 2, 3, 4, 5]), R.choice([1, 1, 2, 3, F(1, 3)]); a = 3 * b * m * m; A = 4 * b * m ** 3
    return mc(f"A rectangle has two vertices on the $x$-axis and two on the curve $y = {fr(F(a))} - {co(F(b), 'x^2') if F(b) != 1 else 'x^2'}$, above the axis. What is the greatest possible area of the rectangle?", A, [A / F(2), F(a) * m, 2 * A, F(2 * a * m), A + m], f"Let the vertices on the axis be $\\pm x$. The area is $2x({fr(F(a))} - {co(F(b), 'x^2') if F(b) != 1 else 'x^2'})$. Its derivative ${fr(F(2 * a))} - {fr(F(6 * b))}x^2$ is zero at $x = {m}$. The area is $2 \\cdot {m} \\cdot {fr(F(a - b * m * m))} = {fr(F(A))}$.", pos=1)
@tpl("tm_fracpow", 1)
def _(R):
    s, a, k = R.choice([1, 2, 3, 4]), R.randint(-9, 9), R.randrange(2); x = s * s
    if a == 0: return None
    if k: v = F(3 * s, 2) - F(a, 2 * s ** 3); return mc(f"$y = \\frac{{x^2 {sg(a)}}}{{\\sqrt{{x}}}}$ for $x > 0$. What is $\\frac{{dy}}{{dx}}$ at $x = {x}$?", v, [F(3 * s, 2) + F(a, 2 * s ** 3), F(2 * x * 2 * s, 1), F(3 * s, 2) - F(a, s), F(3 * s, 2) - F(a, 2 * s)], f"$y = x^{{\\frac{{3}}{{2}}}} {sg(a) if abs(a) > 1 else '+ ' if a > 0 else '- '}x^{{-\\frac{{1}}{{2}}}}$, $y' = \\frac{{3}}{{2}}\\sqrt{{x}} {'-' if a > 0 else '+'} \\frac{{{abs(a)}}}{{2x\\sqrt{{x}}}}$. At $x = {x}$ it is ${fr(v)}$.")
    v = F(2 * s ** 3, 3) * 1 + 2 * a * s; return mc(f"What is $\\displaystyle\\int_0^{{{x}}} \\frac{{x {sg(a)}}}{{\\sqrt{{x}}}}\\,dx$?", v, [F(3 * s, 2) + a * s, F(2 * s ** 3, 3) + a * s, F(2 * s ** 3, 3) - 2 * a * s, F(s ** 3, 3) + 2 * a * s], f"The function is $x^{{\\frac{{1}}{{2}}}} {sg(a) if abs(a) > 1 else '+ ' if a > 0 else '- '}x^{{-\\frac{{1}}{{2}}}}$, and its integral is $\\frac{{2}}{{3}}x\\sqrt{{x}} {sg(2 * a)}\\sqrt{{x}}$. At $x = {x}$ it is ${fr(v)}$.")
@tpl("tm_minfrac", 2)
def _(R):
    k, m = R.randrange(3), R.choice([1, 2, 3, 4, 5])
    c, v, x, ws = [(2 * m ** 3, 3 * m * m, "x^2", [m * m, 2 * m * m, 4 * m * m, 2 * m ** 3 + 1]), (m * m, 2 * m, "x", [m, m * m, m * m + 1, 4 * m]), (3 * m ** 4, 4 * m ** 3, "x^3", [m ** 3, 3 * m ** 3, 2 * m ** 3, 3 * m ** 4 + 1])][k]; dv = ["2x", "1", "3x^2"][k]; t = R.choice([0, 1, 5, -2]); ts = f" {sg(t)}" if t else ""
    return mc(f"What is the least value of ${x} + \\frac{{{c}}}{{x}}{ts}$ for $x > 0$?", v + t, [w + t for w in ws if w != v] + [m + t], f"The derivative ${dv} - \\frac{{{c}}}{{x^2}}$ is zero at $x = {m}$. It is negative before this point and positive after it. The value there is ${v + t}$.", pos=1)

# ================= 1.5 Graphs =================
@tpl("tm_transf", 2)
def _(R):
    a, k, o = R.choice([1, 2, 3, 4, 5]), R.choice([2, 3, 4]), R.randrange(4); K = F(1, k); base, s = R.choice([("f(%s)", 0), (r"\sin(%s)", 0), (r"2^{%s}", 1), (r"\log_{10}(%s)", 0)]); g = lambda u: f"$y = {base % u}$"
    xk = rf"\frac{{x}}{{{k}}}"; T1 = f"a translation by {a} units in the positive $x$-direction"; S1 = f"a stretch with the scale factor {k} parallel to the $x$-axis"; S2 = rf"a stretch with the scale factor $\frac{{1}}{{{k}}}$ parallel to the $x$-axis"
    first, second, r, e = [(T1, S1, f"{xk} - {a}", f"The translation replaces $x$ with $x - {a}$. The stretch then replaces $x$ with ${xk}$"), (S1, T1, rf"\frac{{x - {a}}}{{{k}}}", f"The stretch replaces $x$ with ${xk}$. The translation then replaces $x$ with $x - {a}$"), (T1, S2, f"{k}x - {a}", f"The translation replaces $x$ with $x - {a}$. The stretch then replaces $x$ with ${k}x$"), (S2, T1, f"{k}x - {k * a}", f"The stretch replaces $x$ with ${k}x$. The translation then replaces $x$ with $x - {a}$: ${k}(x - {a}) = {k}x - {k * a}$")][o]
    al = [f"{xk} - {a}", rf"\frac{{x - {a}}}{{{k}}}", f"{k}x - {a}", f"{k}x - {k * a}", f"{xk} + {a}", f"{k}x + {a}"]
    return mc(f"The graph of ${'y = ' + base % 'x'}$ goes through two transformations: first {first}, then {second}. What is the equation of the new graph?", g(r), [g(z) for z in al if z != r], e + ".", key=f"{a}{k}{o}{base}")
@tpl("tm_linepar", 2)
def _(R):
    a, b, c, m, k = R.choice([1, 1, 2, -1]), R.randint(-5, 5), R.randint(-5, 6), R.randint(-5, 5), R.randrange(3)
    v = c - F((b - m) ** 2, 4 * a); w = ["meets the curve at two different points", "does not meet the curve", "touches the curve"][k]
    gt = (k == 0) == (a > 0)
    if k == 2: return mc(f"The line $y = {co(m) + ' + ' if m else ''}k$ touches the curve $y = {poly([a, b, c])}$. What is $k$?", v, [c, -v, c + F((b - m) ** 2, 4 * a), c - F((b - m) ** 2, 2), F((b - m) ** 2, 4 * a)], f"The equation ${poly([a, b - m, 0])} + ({c} - k) = 0$ must have one solution: ${pr(b - m)}^2 - 4 \\cdot {pr(a)} \\cdot ({c} - k) = 0$. So $k = {fr(v)}$.") if b != m else None
    S = lambda s, x: f"$k {s} {fr(x)}$"
    return mc(f"The line $y = {co(m) + ' + ' if m else ''}k$ {w} $y = {poly([a, b, c])}$. What is the complete set of values of $k$?", S(">" if gt else "<", v), [S("<" if gt else ">", v), S(">" if gt else "<", c) if v != c else S(">", v + 1), S(">" if gt else "<", -v) if v else S("<", v + 2), S("<" if gt else ">", c) if v != c else S(">", v - 1)], f"The equation ${poly([a, b - m, 0])} + ({c} - k) = 0$ must have {'two different solutions' if k == 0 else 'no real solutions'}. Its discriminant ${pr(b - m)}^2 - 4 \\cdot {pr(a)} \\cdot ({c} - k)$ must be {'positive' if k == 0 else 'negative'}.")
@tpl("tm_circdist", 2)
def _(R):
    (u, v, h), k = R.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10), (12, 5, 13), (8, 15, 17), (9, 12, 15)]), R.randrange(3); a, b = R.randint(-4, 4), R.randint(-4, 4); r = R.randint(1, h - 1); su, sv = R.choice([1, -1]), R.choice([1, -1]); px, py = a + su * u, b + sv * v; e = a * a + b * b - r * r; eq = f"x^2 + y^2{f' {sg(-2 * a)}x' if a else ''}{f' {sg(-2 * b)}y' if b else ''}{f' {sg(e)}' if e else ''} = 0"
    if k < 2:
        z = h - r if k == 0 else h + r; return mc(f"What is the {'shortest' if k == 0 else 'greatest'} distance from the point $({px}§{py})$ to a point of the circle ${eq}$?", z, [h, h + r if k == 0 else h - r, r, h - r * r if h > r * r else h + 2 * r, 2 * r], f"The circle has the center $({a}§{b})$ and the radius {r}. The distance from the point to the center is $\\sqrt{{{u * u} + {v * v}}} = {h}$. {'Subtract' if k == 0 else 'Add'} the radius.", pos=1)
    D = R.randint(r + 1, r + 9); cc = su * u * a + sv * v * b + D * h; g = math.gcd(math.gcd(u, v), cc); A, B, C_ = su * u // g, sv * v // g, cc // g
    return mc(f"What is the shortest distance between the circle ${eq}$ and the line ${co(A)} {'+' if B > 0 else '-'} {co(abs(B), 'y')} = {C_}$?", D - r, [D, D + r, D - r + 1, r, D - 1 if r > 1 else D + 2], f"The center is $({a}§{b})$, and the radius is {r}. The distance from the center to the line is $\\frac{{|{A} \\cdot {pr(a)} + {pr(B)} \\cdot {pr(b)} {sg(-C_)}|}}{{\\sqrt{{{A * A} + {B * B}}}}} = {D}$. Subtract the radius.", pos=1)
@tpl("tm_circaxes", 2)
def _(R):
    a, b, r = R.choice([-5, -4, -3, -2, 2, 3, 4, 5]), R.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]), R.randint(1, 7); nx = 2 if r > abs(b) else 1 if r == abs(b) else 0; ny = 2 if r > abs(a) else 1 if r == abs(a) else 0; o = a * a + b * b == r * r; n = nx + ny - o; e = a * a + b * b - r * r
    return fixed(f"How many points does the circle $x^2 + y^2 {sg(-2 * a)}x {sg(-2 * b)}y{f' {sg(e)}' if e else ''} = 0$ have in common with the coordinate axes?", ["0", "1", "2", "3", "4"], n, f"The center is $({a}§{b})$, and the radius is {r}. The distance to the $x$-axis is {abs(b)}, the number of common points with it is {nx}. The distance to the $y$-axis is {abs(a)}, the number is {ny}." + (" The circle passes through the origin, and this point is counted once." if o else ""))
@tpl("tm_circtouch", 3)
def _(R):
    P = [(x, y) for x in range(1, 26) for y in range(1, 26) if x < y and isq(2 * x * y)]; x, y = R.choice(P); x, y = R.choice([(x, y), (y, x)]); s = math.isqrt(2 * x * y); r1, r2 = x + y - s, x + y + s; k = R.randrange(2); sx, sy = R.choice([1, -1]), R.choice([1, -1])
    return mc(f"A circle touches both coordinate axes and passes through the point $({sx * x}§{sy * y})$. What is {'the greatest possible radius' if k else 'the sum of all possible radii'}?", r2 if k else r1 + r2, [r1, r1 + r2 if k else r2, x + y, s, r2 - r1 if r2 - r1 not in (s,) else r2 + 1], f"The center is as far from each axis as the radius: $(x {'-' if sx > 0 else '+'} r)^2 + (y {'-' if sy > 0 else '+'} r)^2 = r^2$. The point gives $r^2 - {2 * (x + y)}r + {x * x + y * y} = 0$, so $r = {r1}$ or $r = {r2}$.", pos=1)
@tpl("tm_sinline", 3)
def _(R):
    N, f = R.randint(4, 40), R.choice(["sin", "cos"]); h = (lambda x: math.sin(x) - x / N) if f == "sin" else (lambda x: math.cos(x) - x / N); M = 6000; xs = [-N - 1 + (2 * N + 2) * (i + .5) / M + 1e-7 for i in range(M)]; n = sum((h(p) > 0) != (h(q) > 0) for p, q in zip(xs, xs[1:]))
    # skip the numbers for which the line almost touches the curve
    big = [m for m in (h(x) for x in [(math.asin(0) + math.pi / 2 if f == "sin" else 0) + math.pi * j for j in range(-15, 16)]) if abs(m) < .03]
    if big: return None
    return mc(f"How many real solutions does $\\{f} x = \\frac{{x}}{{{N}}}$ have? The angle $x$ is in radians.", n, [n + 1, n - 1, n + 2, n - 2 if n > 3 else n + 3, N], f"The line $y = \\frac{{x}}{{{N}}}$ is between $-1$ and 1 only for $-{N} \\le x \\le {N}$, which is about ${dec(round(2 * N / math.pi, 1), 1)}$ half-periods long. Draw both graphs and count the common points" + (": the same number on each side and one at the origin." if f == "sin" else ", on the right and on the left of the $y$-axis."), pos=1)
@tpl("tm_reflect", 2)
def _(R):
    b, c, h, k = R.randint(-6, 6), R.randint(-5, 9), R.choice([-2, -1, 1, 2, 3, 4]), R.randrange(4)
    if b == 0: return None
    f = [1, b, c]; neg = lambda q: [-z for z in q]; v = [1, -4 * h - b, 4 * h * h + 2 * h * b + c]; u = [-1, -b, 2 * h - c]
    al = {"x": neg(f), "y": [1, -b, c], "v": v, "h": u}; w, r, e = [("the $x$-axis", "x", "$y$ is replaced with $-y$"), ("the $y$-axis", "y", "$x$ is replaced with $-x$"), (f"the line $x = {h}$", "v", f"$x$ is replaced with ${2 * h} - x$"), (f"the line $y = {h}$", "h", f"$y$ is replaced with ${2 * h} - y$")][k]; E = lambda q: f"$y = {poly(q)}$"
    return mc(f"The curve $y = {poly(f)}$ is reflected in {w}. What is the equation of its image?", E(al[r]), [E(al[z]) for z in "xyvh" if z != r] + [E([1, b, -c]) if c else E([-1, b, c]), E([-1, b, c])], f"For this reflection {e}.")
@tpl("tm_region", 2)
def _(R):
    a, b, k = R.randint(1, 8), R.randint(1, 8), R.randrange(3)
    if k == 0: L_ = math.lcm(a, b); p, q = L_ // a, L_ // b; return mc(f"What is the area of the region of the $xy$-plane where ${co(p, '|x|')} + {co(q, '|y|')} \\le {L_}$?", 2 * a * b, [a * b, 4 * a * b, F(a * b, 2), F(L_ * L_), 2 * L_ if 2 * L_ != 2 * a * b else None], f"The region is symmetric in both axes. In the first quadrant it is a right triangle with the legs {a} and {b}. Four such triangles: $4 \\cdot \\frac{{{a} \\cdot {b}}}{{2}} = {2 * a * b}$.", pos=1)
    if k == 1:
        m = R.choice([1, 2, 3]); A = F(a * a, m); return mc(f"What is the area of the region where ${co(m, '|x|')} \\le y \\le {a}$?", A, [A / 2, 2 * A, F(a * a * m) if m > 1 else A * 4, F(a * a, m + 1)], f"The region is a triangle with the vertex at the origin. Its height is {a}, and its base on the line $y = {a}$ goes from ${fr(F(-a, m))}$ to ${fr(F(a, m))}$. The area is $\\frac{{1}}{{2}} \\cdot {fr(F(2 * a, m))} \\cdot {a}$.", pos=1)
    r = R.randint(2, 9); q = R.choice([(r"$y \ge |x|$", F(1, 4), "The lines $y = x$ and $y = -x$ form a right angle, a quarter of the full angle"), (r"$y \ge x$", F(1, 2), "The line passes through the center and cuts the disc in half"), (r"$x \ge 0$ and $y \ge x$", F(1, 8), r"Between the line $y = x$ and the positive $y$-axis there is an angle of $\frac{\pi}{4}$, one eighth of the full angle"), (r"$y \le \sqrt{3}x$ and $y \ge 0$", F(1, 6), r"The line $y = \sqrt{3}x$ makes an angle of $\frac{\pi}{3}$ with the $x$-axis, one sixth of the full angle")]); S = r * r * q[1]
    return mc(f"What is the area of the region where $x^2 + y^2 \\le {r * r}$ and {q[0]}?", f"${pim(S)}$", [f"${pim(S * 2)}$", f"${pim(S / 2)}$", f"${pim(F(r * r))}$", f"${pim(S * F(3, 2))}$"], f"{q[2]}. The area is ${fr(q[1])} \\cdot {r * r}\\pi = {pim(S)}$.")
@tpl("tm_mindist", 3)
def _(R):
    (a, b, h) = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (1, 1, 0), (1, 2, 0), (2, 1, 0), (1, 3, 0), (3, 1, 0), (8, 6, 10), (2, 3, 0)]); t = R.randint(1, 6); n = a * a + b * b; c = n * t if not h else h * t if R.random() < .5 else n * t; s = R.choice([1, -1]); v = F(c * c, n)
    return mc(f"Real numbers $x$ and $y$ satisfy ${co(a)} {'+' if s > 0 else '-'} {co(b, 'y')} = {c}$. What is the least possible value of $x^2 + y^2$?", v, [c, c * c, F(c * c, (a + b) ** 2), F(c, n) if F(c, n) != v else None, F(min(c // max(a, b), c)) ** 2 if c // max(a, b) else None, 2 * v], f"$x^2 + y^2$ is the square of the distance from the origin to a point of the line. The shortest distance is $\\frac{{{c}}}{{\\sqrt{{{n}}}}}$, and its square is ${fr(v)}$.", pos=1)
@tpl("tm_root", 2)
def _(R):
    a, b, n = R.choice([-3, -2, -1, 0, 1]), R.choice([1, 2, 3, 4]), R.randrange(3); p, q = R.choice([1, 2]), R.choice([1, 2, 3]); deg = p + q; f = f"(x {sg(-a)})^{p}".replace("^1", "") if a else ("x" if p == 1 else "x^2"); g = f"(x - {b})^{q}".replace("^1", ""); s = R.choice([1, -1])
    if p == 2 and q == 1 or p == 1: pass
    else: return None
    T1 = {1: "crosses the $x$-axis", 2: "touches the $x$-axis without crossing it", 3: "crosses the $x$-axis with a zero slope"}; r = f"It {T1[p]} at $x = {a}$, and it {T1[q]} at $x = {b}$"
    al = [f"It {T1[i]} at $x = {a}$, and it {T1[j]} at $x = {b}$" for i in (1, 2, 3) for j in (1, 2, 3) if (i, j) != (p, q)]; R.shuffle(al)
    return mc(f"Which description fits the graph of $y = {'-' if s < 0 else ''}{f}{g}$?", r, al[:5], "A simple factor means a crossing. A squared factor does not change its sign, so the graph only touches the axis. A cubed factor changes its sign and has a zero derivative at the root.")
