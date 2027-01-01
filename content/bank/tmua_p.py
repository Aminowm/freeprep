"""TMUA, paper 2: errors in proofs and methods of proof. English only."""
import math, itertools
from .core import *
from .tmua import isq
from .tmua_r import three, isp, cap, example
LINES = lambda ls: "\n\n".join(f"**Line {i}.** {l}" for i, l in enumerate(ls, 1))

# ================= 2.3 Errors in proofs =================
# Each function gives: what is solved or proved, the lines, the number of the first wrong line (0 = none), what is wrong there.
def p_div0(R):
    a, k = R.randint(2, 9), R.randint(2, 6); ok = R.random() < .2
    if ok: return f"A student solves $x^2 - {a * a} = {k}(x - {a})$.", [f"$(x - {a})(x + {a}) = {k}(x - {a})$", f"$(x - {a})(x + {a} - {k}) = 0$", f"$x - {a} = 0$ or $x + {a} - {k} = 0$", f"$x = {a}$ or $x = {k - a}$"], 0, None
    return f"A student solves $x^2 - {a * a} = {k}(x - {a})$.", [f"$(x - {a})(x + {a}) = {k}(x - {a})$", f"$x + {a} = {k}$", f"$x = {k} - {a}$", f"The only solution is $x = {k - a}$"], 2, f"both sides are divided by $x - {a}$, which can be zero"
def p_eq12(R):
    a, b = R.choice([(3, 5), (7, 4), (10, 9)])
    return f"A student “proves” that ${a} = {b}$.", ["Let $a = b$, where $a \\ne 0$", "Then $a^2 = ab$", "So $a^2 - b^2 = ab - b^2$", "So $(a - b)(a + b) = b(a - b)$", "So $a + b = b$, and with $a = b$ this is $2b = b$", f"So $2 = 1$, $1 = 0$, and after multiplying by ${a - b}$ and adding {b}: ${a} = {b}$"], 5, "both sides are divided by $a - b$, which is zero"
def p_ineqx(R):
    k = R.randint(2, 9); ok = R.random() < .3
    if ok: return f"A student solves $\\frac{{1}}{{x}} < {k}$ for $x \\ne 0$.", [f"Multiply by $x^2 > 0$: $x < {k}x^2$", f"$x({k}x - 1) > 0$", f"$x < 0$ or $x > \\frac{{1}}{{{k}}}$"], 0, None
    return f"A student solves $\\frac{{1}}{{x}} < {k}$ for $x \\ne 0$.", [f"Multiply by $x$: $1 < {k}x$", f"Divide by {k}: $\\frac{{1}}{{{k}}} < x$", f"The solution is $x > \\frac{{1}}{{{k}}}$"], 1, "the inequality is multiplied by $x$, which can be negative"
def p_sqrt(R):
    a, b = R.randint(1, 8), R.randint(1, 9); ok = R.random() < .25
    if ok: return f"A student solves $(x - {a})^2 = {b * b}$.", [f"$|x - {a}| = {b}$", f"$x - {a} = {b}$ or $x - {a} = -{b}$", f"$x = {a + b}$ or $x = {a - b}$"], 0, None
    return f"A student solves $(x - {a})^2 = {b * b}$.", [f"$\\sqrt{{(x - {a})^2}} = \\sqrt{{{b * b}}}$", f"$x - {a} = {b}$", f"$x = {a + b}$", "This is the only solution"], 2, f"$\\sqrt{{(x - {a})^2}}$ is $|x - {a}|$, not $x - {a}$"
def p_rad(R):
    r, e = R.randint(3, 9), R.randint(1, 6)   # sqrt(x + c) = x - b has the roots r (true) and s (false)
    b = r - e; c = e * e - r; s = b - (e - 1) + 0; s = 2 * b + 1 - r
    if b < 1 or s + c < 0 or s == r: return None
    c_ = f"{sg(c)}" if c else ""
    L1 = f"Square both sides: $x {c_} = (x - {b})^2$"; L2 = f"$x^2 - {2 * b + 1}x {sg(b * b - c)} = 0$" if b * b - c else f"$x^2 - {2 * b + 1}x = 0$"; L3 = f"$x = {r}$ or $x = {s}$"; h = f"A student solves $\\sqrt{{x {c_}}} = x - {b}$."
    if R.random() < .25: return h, [L1, L2, L3, f"For $x = {s}$ the right side is ${s - b}$, which is negative, so only $x = {r}$ is a solution"] if s - b < 0 else None, 0, None
    return (h, [L1, L2, L3, f"So the equation has two solutions, ${r}$ and ${s}$"], 4, "squaring can add solutions, and they were not checked in the first equation") if s - b < 0 else None
def p_log(R):
    a, b = R.randint(2, 9), R.choice([2, 3, 5, 10]); k = R.randint(1, 3); z = b ** k
    return f"A student solves $\\log_{{{b}}} (x + {a}) = {k}$ for $x > 0$.", [f"$\\log_{{{b}}} x + \\log_{{{b}}} {a} = {k}$", f"$\\log_{{{b}}} {a}x = {k}$", f"${a}x = {z}$", f"$x = {fr(F(z, a))}$"], 1, "the logarithm of a sum is not the sum of logarithms"
def p_logneg(R):
    k, n = R.randint(2, 6), R.choice([2, 3, 4, 5]); ok = R.random() < .35; h = f"A student solves $\\left(\\frac{{1}}{{{n}}}\\right)^x < \\frac{{1}}{{{n ** k}}}$."
    if n ** k > 1100: return None
    a = [f"Take logarithms: $x\\log_{{10}} \\frac{{1}}{{{n}}} < {k}\\log_{{10}} \\frac{{1}}{{{n}}}$"]
    if ok: return h, a + [f"$\\log_{{10}} \\frac{{1}}{{{n}}}$ is negative, so after dividing by it $x > {k}$", f"The solution is $x > {k}$"], 0, None
    return h, a + [f"Divide by $\\log_{{10}} \\frac{{1}}{{{n}}}$: $x < {k}$", f"The solution is $x < {k}$"], 2, f"the inequality is divided by $\\log_{{10}} \\frac{{1}}{{{n}}}$, which is negative, and the sign is not turned around"
def p_sin(R):
    k, a = R.choice([(2, 30), (3, 30), (2, 40), (3, 60), (2, 50), (4, 20), (2, 20), (3, 15), (4, 60), (2, 70)]); h = f"A student solves $\\sin {k}x = \\sin {a}^\\circ$ for $0^\\circ \\le x \\le 90^\\circ$."
    return h, [f"The sines are equal, so ${k}x = {a}^\\circ$", f"$x = {fr(F(a, k))}^\\circ$", "This number is in the given interval, so it is the only solution"], 1, "equal sines do not give equal angles"
def p_parity(R):
    w, r, s, p = R.choice([("odd", "1", "2", "even"), ("even", "", "", "even")]); h = f"A student proves that the sum of two {w} integers is {p}."; t = " + 1" if w == "odd" else ""
    m = R.randint(1, 3)
    if R.random() < .4: return h, [f"Let the numbers be $2a{t}$ and $2b{t}$, where $a$ and $b$ are integers", f"The sum is $2a + 2b{' + 2' if t else ''}$", f"It is equal to $2(a + b{t})$", f"$a + b{t}$ is an integer, so the sum is {p}"], 0, None
    return h, [f"Let the numbers be $2a{t}$ and $2a{t}$, where $a$ is an integer", f"The sum is $4a{' + 2' if t else ''}$", f"It is equal to $2(2a{t})$", f"$2a{t}$ is an integer, so the sum is {p}"], 1, "the same letter stands for two numbers that can be different"
def p_examples(R):
    f, n, v = R.choice([("n^2 + n + 17", 16, 289), ("n^2 + n + 11", 10, 121), ("n^2 + n + 5", 4, 25), ("n^2 + n + 41", 40, 1681)]); e = {17: (19, 23, 29), 11: (13, 17, 23), 5: (7, 11, 17), 41: (43, 47, 53)}[int(f.split()[-1])]
    return f"A student proves that ${f}$ is prime for every positive integer $n$.", [f"For $n = 1$ the value is {e[0]}, which is prime", f"For $n = 2$ the value is {e[1]}, which is prime", f"For $n = 3$ the value is {e[2]}, which is prime", "The pattern goes on, so the value is always prime"], 4, f"a few examples do not prove a statement about all $n$ (for $n = {n}$ the value is ${v} = {math.isqrt(v)}^2$)"
def p_conv(R):
    a, b = R.randint(2, 9), R.randint(1, 9); v = R.choice([("$x^2 + %d \\ge %dx$" % (a * a, 2 * a), f"$x^2 - {2 * a}x + {a * a} \\ge 0$", f"$(x - {a})^2 \\ge 0$"), (f"$4x^2 + {a * a} \\ge {4 * a}x$", f"$4x^2 - {4 * a}x + {a * a} \\ge 0$", f"$(2x - {a})^2 \\ge 0$")])
    if R.random() < .5: return f"A student proves that {v[0]} for every real $x$.", [f"A square is never negative: {v[2]}", f"Expand: {v[1]}", f"Move the middle term to the right side: {v[0]}"], 0, None
    c = a * a + b; return f"A student proves that $x^2 + {c} = {2 * a}x$ has a real solution.", [f"Suppose that $x$ is a solution", f"Then $x^2 - {2 * a}x + {c} = 0$", f"Then $(x - {a})^2 = -{b}$", "We found what $(x - %d)^2$ is, so a solution exists" % a], 4, "the proof starts from what must be proved, and a real square cannot be negative"
def p_cos(R):
    k, t = R.choice([("2", 30), ("1", 90), (r"\sqrt{3}", 60)]); c = "" if k == "1" else k; h = f"A student solves $2\\sin x\\cos x = {c}\\cos x$ for $0^\\circ \\le x < 360^\\circ$".replace("2\\cos x$ for", "\\cos x$ for") if k == "2" else f"A student solves $2\\sin x\\cos x = {c}\\cos x$ for $0^\\circ \\le x < 360^\\circ$"
    v = {"2": ("\\frac{1}{2}", "30^\\circ$ or $x = 150^\\circ"), "1": ("\\frac{1}{2}", "30^\\circ$ or $x = 150^\\circ"), r"\sqrt{3}": ("\\frac{\\sqrt{3}}{2}", "60^\\circ$ or $x = 120^\\circ")}[k]; rhs = r"\sqrt{3}" if k == r"\sqrt{3}" else "1"
    if R.random() < .5: return h + ".", [f"$\\cos x(2\\sin x - {rhs}) = 0$", f"$\\cos x = 0$ or $\\sin x = {v[0]}$", f"$x = 90^\\circ$, $x = 270^\\circ$, $x = {v[1]}$"], 0, None
    return h + ".", [f"Divide by $\\cos x$: $2\\sin x = {rhs}$", f"$\\sin x = {v[0]}$", f"$x = {v[1]}$"], 1, "both sides are divided by $\\cos x$, which can be zero"
def p_ineqsq(R):
    a = R.randint(2, 9); h = f"A student solves $x^2 > {a * a}$."
    if R.random() < .3: return h, [f"$x^2 - {a * a} > 0$", f"$(x - {a})(x + {a}) > 0$", "Both factors are positive or both are negative", f"$x > {a}$ or $x < -{a}$"], 0, None
    return h, [f"$x^2 - {a * a} > 0$", f"$(x - {a})(x + {a}) > 0$", f"$x - {a} > 0$ and $x + {a} > 0$", f"$x > {a}$"], 3, "a product is also positive when both factors are negative"
def p_zero(R):
    a, b = R.randint(1, 6), R.randint(2, 7); c = R.choice([2, 3, 5, 6, 7]); h = f"A student solves $(x - {a})(x - {a + b}) = {c}$."
    return h, [f"$x - {a} = {c}$ or $x - {a + b} = {c}$", f"$x = {a + c}$ or $x = {a + b + c}$", "So the equation has two solutions"], 1, "only a product equal to zero splits into separate equations"
PROOFS = [p_div0, p_eq12, p_ineqx, p_sqrt, p_rad, p_log, p_logneg, p_sin, p_parity, p_examples, p_conv, p_cos, p_ineqsq, p_zero]
WHY = ["both sides are divided by an expression that can be zero", "an inequality is multiplied by a number that can be negative", "the solutions are not checked after squaring", "a wrong rule for logarithms is used", "equal sines do not mean equal angles", "one letter stands for two different numbers", "examples are used in place of a proof", "the proof starts from what must be proved", "one of two possible cases is forgotten", "an inequality is divided by a negative number and its sign is not changed"]
KIND = {"p_div0": 0, "p_eq12": 0, "p_cos": 0, "p_ineqx": 1, "p_rad": 2, "p_log": 3, "p_sin": 4, "p_parity": 5, "p_examples": 6, "p_conv": 7, "p_sqrt": 8, "p_ineqsq": 8, "p_logneg": 9}
@tpl("tr_line", 3)
def _(R):
    z = R.choice(PROOFS)(R)
    if z is None or z[1] is None: return None
    h, ls, bad, why = z; n = len(ls)
    return fixed(f"{h}\n\n{LINES(ls)}\n\nIn which line is the first mistake?", [f"Line {i}" for i in range(1, n + 1)] + ["There is no mistake"], bad - 1 if bad else n, f"In line {bad} {why}." if bad else "Every line follows from the previous ones, and no case is lost.", key=h + ls[-1] + str(len(ls)) + ls[0])
@tpl("tr_why", 2)
def _(R):
    f = R.choice([x for x in PROOFS if x.__name__ in KIND]); z = f(R)
    if z is None or z[1] is None or not z[2]: return None
    h, ls, bad, why = z; k = KIND[f.__name__]; near_ = {0: [2, 9], 1: [9, 0], 2: [8, 0], 8: [0, 2], 9: [1]}.get(k, []); w = [WHY[i] for i in near_] + R.sample([x for i, x in enumerate(WHY) if i != k and i not in near_ and not (i == 8 and k in (0, 1, 4))], 4)
    return mc(f"{h}\n\n{LINES(ls)}\n\nThe argument is wrong. What is the mistake?", cap(WHY[k]), [cap(x) for x in w[:4]], f"The mistake is in line {bad}: {why}.", key=h + ls[0])
@tpl("tr_sol", 2)
def _(R):
    k = R.randrange(4)
    if k == 0:
        a, b, c = R.randint(1, 8), R.randint(-6, 6), R.randint(1, 9); r = c - b
        if r == a or b == 0 or a == -b: return None
        eq = f"$(x - {a})(x {sg(b)}) = {c}(x - {a})$"; how = f"divides both sides by $x - {a}$ and gets $x = {r}$"; res = f"The solution $x = {a}$ is missing"; e = f"$x - {a}$ can be zero. For $x = {a}$ both sides are 0, so it is a solution too."; w = [f"The answer is complete and correct", f"The number ${r}$ is not a solution, and $x = {a}$ is the only solution", f"The solution $x = {-a}$ is missing", f"The solution $x = {-b}$ is missing"]
    elif k == 1:
        r, e_ = R.randint(3, 12), R.randint(1, 6); b = r - e_; c = e_ * e_ - r; s = 2 * b + 1 - r
        if s == r or s - b >= 0: return None
        eq = f"$\\sqrt{{x{f' {sg(c)}' if c else ''}}} = x{f' {sg(-b)}' if b else ''}$"; how = f"squares both sides and gets $x = {r}$ or $x = {s}$"; res = f"The number ${s}$ is not a solution"; e = f"For $x = {s}$ the left side is ${fr(abs(s - b))}$, and the right side is ${s - b}$. Squaring has added this number."; w = ["The answer is complete and correct", f"The number ${r}$ is not a solution", "Neither of the numbers is a solution", "One more solution is missing"]
    elif k == 2:
        b, a = R.choice([2, 3]), R.randint(1, 8); p = R.randint(1, 4); z = b ** p; D = a * a + 4 * z
        if not isq(D): return None
        q = math.isqrt(D); r, s = (a + q) // 2, (a - q) // 2
        eq = f"$\\log_{{{b}}} x + \\log_{{{b}}} (x - {a}) = {p}$"; how = f"writes $x(x - {a}) = {z}$ and gets $x = {r}$ or $x = {s}$"; res = f"The number ${s}$ is not a solution"; e = f"The logarithm of a negative number does not exist, so $x$ must be greater than {a}."; w = ["The answer is complete and correct", f"The number ${r}$ is not a solution", "Neither of the numbers is a solution", "One more solution is missing"]
    else:
        a, b = R.randint(2, 12), R.randint(2, 9); eq = f"$x^2 = {a}x$" if R.random() < .5 else f"$x^3 = {a * a}x$"; c = "^3" in eq
        how = f"divides both sides by $x$ and gets $x = {a}$" if not c else f"divides both sides by $x$ and gets $x = {a}$ or $x = -{a}$"; res = "The solution $x = 0$ is missing"; e = "$x$ can be zero, and for $x = 0$ both sides are 0."; w = ["The answer is complete and correct", f"The number ${a}$ is not a solution", f"The solution $x = {a * a}$ is missing", "The solution $x = 1$ is missing"]
    ok = R.random() < .2
    if ok and k == 1: how = f"squares both sides, gets $x = {r}$ or $x = {s}$, checks both and keeps only $x = {r}$"; w = [res.replace("is not a solution", "should also be kept"), f"The number ${r}$ is not a solution", "The equation has no solutions", "One more solution is missing"]; res = "The answer is complete and correct"
    elif ok: return None
    return mc(f"A student solves the equation {eq}. The student {how}. What is true about this answer?", res, w, e)
GOOD = ["$a = b$, so $a^2 = b^2$", "$a < b$, so $a + {c} < b + {c}$", "$ab = 0$, so $a = 0$ or $b = 0$", "$a^3 = b^3$, so $a = b$", "$2^a = 2^b$, so $a = b$", "$a < b$, so $-{c}a > -{c}b$", "$a^2 + b^2 = 0$, so $a = b = 0$", "$|a| < {c}$, so $a^2 < {c2}$", "$a < b$, so $2^a < 2^b$", "$a = b$, so $\\sin a = \\sin b$", "$0 < a < b$, so $\\frac{{1}}{{a}} > \\frac{{1}}{{b}}$", "$a < b$, so $a^3 < b^3$", "$a > b > 0$, so $\\sqrt{{a}} > \\sqrt{{b}}$", "${c}a = {c}b$, so $a = b$", "$a > {c}$, so $a^2 > {c2}$"]
BAD = [("$a^2 = b^2$, so $a = b$", "$a = 1$ and $b = -1$"), ("$ac = bc$, so $a = b$", "$c = 0$"), ("$a < b$, so $a^2 < b^2$", "$a = -2$ and $b = 1$"), ("$a < b$, so $ac < bc$", "$c = -1$"), ("$\\sin a = \\sin b$, so $a = b$", "$a = 0$ and $b = \\pi$"), ("$a < b$ and $ab \\ne 0$, so $\\frac{{1}}{{a}} > \\frac{{1}}{{b}}$", "$a = -1$ and $b = 1$"), ("$a^2 > {c2}$, so $a > {c}$", "a large negative $a$"), ("$a^2 = {c2}$, so $a = {c}$", "$a = -{c}$"), ("$|a| = |b|$, so $a = b$", "$a = 1$ and $b = -1$"), ("$ab > 0$, so $a > 0$ and $b > 0$", "two negative numbers"), ("$a + b > {c}$, so $a > {c}$ or $b > {c}$", "two equal numbers that are a little over half of {c}"), ("$ab < {c}b$, so $a < {c}$", "a negative $b$"), ("$a^2 < a + {c}$, so $a < 1$", "$a = 1$"), ("$\\cos a = 1$, so $a = 0$", "$a = 2\\pi$")]
@tpl("tr_step", 1)
def _(R):
    c = R.randint(2, 9); f = lambda s: s.format(c=c, c2=c * c)
    if R.random() < .55: b, e = R.choice(BAD); g = R.sample(GOOD, 4); return mc("The letters are any real numbers for which the expressions make sense. In which case does the conclusion **not** always follow?", f(b), [f(z) for z in g], f"It fails for {f(e)}.", key=f(b) + "".join(sorted(f(z) for z in g[:3])))
    g, b = R.choice(GOOD), R.sample(BAD, 4); return mc("The letters are any real numbers for which the expressions make sense. In which case does the conclusion **always** follow?", f(g), [f(z[0]) for z in b], "The others can fail: " + "; ".join(f"“{f(z[0])}” fails for {f(z[1])}" for z in b[:3]) + ".", key=f(g) + "".join(sorted(f(z[0]) for z in b[:3])))

# ================= 2.4 Proof =================
def ipred(R):
    m, k = R.choice([3, 4, 5, 6, 7, 8, 9]), R.randint(1, 3); nd = lambda n: sum(n % j == 0 for j in range(1, n + 1)); ds = lambda n: sum(map(int, str(n)))
    return R.choice([(f"$n$ is divisible by {m}", lambda n: n % m == 0), ("$n$ is prime", isp), ("$n$ is a square", isq), ("$n$ is odd", lambda n: n % 2 == 1), ("$n$ is even", lambda n: n % 2 == 0), (f"$n$ leaves the remainder {k} when it is divided by {m + k}", lambda n: n % (m + k) == k), ("$n + 2$ is prime", lambda n: isp(n + 2)), ("$n^2 + 1$ is prime", lambda n: isp(n * n + 1)), ("$2^n - 1$ is prime", lambda n: isp(2 ** n - 1) if n < 32 else False), (f"$n^2$ is divisible by {m}", lambda n: n * n % m == 0), ("$6n - 1$ is prime", lambda n: isp(6 * n - 1)), ("$6n + 1$ is prime", lambda n: isp(6 * n + 1)), ("the sum of the digits of $n$ is even", lambda n: ds(n) % 2 == 0), ("$n$ has exactly three positive divisors", lambda n: nd(n) == 3), ("$n$ has exactly four positive divisors", lambda n: nd(n) == 4)])
@tpl("tp_counter", 1)
def _(R):
    (a, f), (b, g) = ipred(R), ipred(R); N = range(2, 31); C = [n for n in N if f(n) and not g(n)]; Y = [n for n in N if f(n) and g(n)]; Z = [n for n in N if not f(n)]
    if a == b or not C or len(Y) < 2 or len(Z) < 3: return None
    c = R.choice(C); w = R.sample(Y, 2) + R.sample(Z, 2); R.shuffle(w); return mc(f"Which number is a counterexample to this statement about positive integers $n$?\n\n**If {a}, then {b}.**", c, w, f"A counterexample makes the first part true and the second part false. For $n = {c}$ it is true that {a}, but it is false that {b}. The other numbers either make both parts true or do not fit the first part at all.", key=f"{a}{b}{c}")
@tpl("tp_poly", 2)
def _(R):
    a, b = R.choice([1, 1, 2, 3]), R.randint(1, 41); s = R.choice([1, -1]); f = lambda n: a * n * n + s * n + b; v = [n for n in range(1, 60) if not isp(f(n))]
    if b % 2 == 0 or not v or v[0] < 3 or v[0] > 41: return None
    c = v[0]; x = f(c); q = next(k for k in range(2, x) if x % k == 0)
    return mc(f"Consider the statement: **${poly([a, s, b], 'n')}$ is prime for every positive integer $n$**. What is the smallest $n$ that disproves it?", c, [c - 1, c + 1, c - 2 if c > 3 else c + 3, c + 2, b if b != c else c + 4], f"For $n = {c}$ the value is ${x} = {q} \\cdot {x // q}$. For smaller $n$ the values are {', '.join(str(f(n)) for n in range(1, min(c, 7)))}{' and so on' if c > 7 else ''}, and they are all prime.", pos=1)
GS = [("$ab$ is odd", lambda a, b: a * b % 2), ("$a + b$ is odd", lambda a, b: (a + b) % 2), ("$a + b$ is even", lambda a, b: (a + b) % 2 == 0), ("$ab$ is even", lambda a, b: a * b % 2 == 0), ("$a - b$ is divisible by 3", lambda a, b: (a - b) % 3 == 0), ("$ab$ is divisible by 6", lambda a, b: a * b % 6 == 0), ("$a^2$ is divisible by 12", lambda a, b: a * a % 12 == 0), ("$a + b$ is divisible by 4", lambda a, b: (a + b) % 4 == 0), ("$a^2 + b^2$ is divisible by 3", lambda a, b: (a * a + b * b) % 3 == 0), ("$b$ is divisible by $a$", lambda a, b: b % a == 0), ("$a$ and $b$ are consecutive integers", lambda a, b: abs(a - b) == 1), ("$ab$ is divisible by 5", lambda a, b: a * b % 5 == 0), ("$a$ and $b$ are both primes greater than 3", lambda a, b: isp(a) and isp(b) and a > 3 and b > 3), ("$a^2 - b^2$ is odd", lambda a, b: (a * a - b * b) % 2)]
HS = [("$a$ is even", lambda a, b: a % 2 == 0), ("$a$ and $b$ are both odd", lambda a, b: a % 2 and b % 2), ("$ab$ is even", lambda a, b: a * b % 2 == 0), ("$a + b$ is even", lambda a, b: (a + b) % 2 == 0), ("$a^2 + b^2$ is even", lambda a, b: (a * a + b * b) % 2 == 0), ("$a^2 - b^2$ is divisible by 4", lambda a, b: (a * a - b * b) % 4 == 0), ("$a^2 - b^2$ is divisible by 3", lambda a, b: (a * a - b * b) % 3 == 0), ("$ab$ is divisible by 3", lambda a, b: a * b % 3 == 0), ("at least one of $a$ and $b$ is divisible by 3", lambda a, b: a % 3 == 0 or b % 3 == 0), ("$a$ is divisible by 6", lambda a, b: a % 6 == 0), ("$a^2 - b^2$ is divisible by 8", lambda a, b: (a * a - b * b) % 8 == 0), ("$a^2b^2$ is divisible by 4", lambda a, b: (a * b) ** 2 % 4 == 0), ("$ab(a + b)$ is even", lambda a, b: a * b * (a + b) % 2 == 0), ("$a + 3b$ is even", lambda a, b: (a + 3 * b) % 2 == 0), ("$a$ and $b$ have no common divisor greater than 1", lambda a, b: math.gcd(a, b) == 1), ("$a^2 + b^2$ is divisible by 9", lambda a, b: (a * a + b * b) % 9 == 0), ("$a \\le b$", lambda a, b: a <= b), ("at least one of $a$ and $b$ is divisible by 5", lambda a, b: a % 5 == 0 or b % 5 == 0)]
PAIRS = [(a, b) for a in range(1, 41) for b in range(1, 41)]
@tpl("tp_must", 3)
def _(R):
    g, f = R.choice(GS); D = [z for z in PAIRS if f(*z)]; hs = R.sample(HS, 3); ce = [next((z for z in sorted(D, key=sum) if not h(*z)), None) for _, h in hs]
    if any(h[0] == g for h in hs) or all(ce) and R.random() < .8: return None
    return three((f"$a$ and $b$ are positive integers, and **{g}**. Consider three statements.", "Which of them must be true?"), [h[0] for h in hs], [c is None for c in ce], " ".join(f"{n} {'must be true' if c is None else f'can be false: take $a = {c[0]}$, $b = {c[1]}$'}." for n, c in zip(("I", "II", "III"), ce)))
VALS = [F(s * p, q) for p, q in [(1, 4), (1, 3), (1, 2), (2, 3), (1, 1), (3, 2), (2, 1), (3, 1), (4, 1), (5, 1)] for s in (1, -1)]
RG = [("$a > b$", lambda a, b: a > b, 1), ("$a > b > 0$", lambda a, b: a > b > 0, 0), ("$a < b < 0$", lambda a, b: a < b < 0, 0), ("$a > 1 > b > 0$", lambda a, b: a > 1 > b > 0, 0), ("$a^2 > b^2$", lambda a, b: a * a > b * b, 1), ("$0 < a < b < 1$", lambda a, b: 0 < a < b < 1, 0), ("$a > 0 > b$", lambda a, b: a > 0 > b, 0), ("$a^3 > b^3$", lambda a, b: a ** 3 > b ** 3, 1), ("$ab > b^2$", lambda a, b: a * b > b * b, 1), ("$|a| < |b|$", lambda a, b: abs(a) < abs(b), 1)]
RH = [("$a^2 > b^2$", lambda a, b: a * a > b * b), ("$a^3 > b^3$", lambda a, b: a ** 3 > b ** 3), ("$\\frac{1}{a} < \\frac{1}{b}$", lambda a, b: 1 / a < 1 / b), ("$a + b > 0$", lambda a, b: a + b > 0), ("$ab > b^2$", lambda a, b: a * b > b * b), ("$a^2 > ab$", lambda a, b: a * a > a * b), ("$|a| > |b|$", lambda a, b: abs(a) > abs(b)), ("$2^a > 2^b$", lambda a, b: a > b), ("$a - b > 0$", lambda a, b: a > b), ("$a^2 + b^2 > 2ab$", lambda a, b: a != b), ("$a^2 - b^2 > 0$", lambda a, b: a * a > b * b), ("$ab > 0$", lambda a, b: a * b > 0), ("$a^2 < a$", lambda a, b: a * a < a), ("$a^2b < ab^2$", lambda a, b: a * a * b < a * b * b), ("$a + b < 2b$", lambda a, b: a < b)]
@tpl("tp_real", 3)
def _(R):
    g, f, _ = R.choice(RG); D = [(a, b) for a in VALS for b in VALS if f(a, b)]; hs = R.sample(RH, 3); sz = lambda z: (z[0].denominator + z[1].denominator, abs(z[0]) + abs(z[1])); ce = [next((z for z in sorted(D, key=sz) if not h(*z)), None) for _, h in hs]
    if any(h[0] == g for h in hs) or all(ce) and R.random() < .8 or {"$|a| > |b|$", "$a^2 > b^2$", "$a^2 - b^2 > 0$"} & {h[0] for h in hs} and len({h[0] for h in hs} - {"$|a| > |b|$", "$a^2 > b^2$", "$a^2 - b^2 > 0$"}) < 2: return None
    return three((f"$a$ and $b$ are real numbers that are not zero, and **{g}**. Consider three statements.", "Which of them must be true?"), [h[0] for h in hs], [c is None for c in ce], " ".join(f"{n} {'must be true' if c is None else f'can be false: take $a = {fr(c[0])}$, $b = {fr(c[1])}$'}." for n, c in zip(("I", "II", "III"), ce)))
def orders(R):
    p = R.choice([2, 3, 5, 7, 11, 13]); a, b = R.choice([(2, 3), (2, 5), (2, 7), (3, 5), (3, 2), (2, 9), (4, 3), (6, 5), (10, 3)]); k = R.choice([1, 2, 3]); m = R.choice([2, 3, 4, 5, 6])
    return R.choice([(f"$\\sqrt{{{p}}}$ is irrational", [f"Suppose $\\sqrt{{{p}}} = \\frac{{a}}{{b}}$, where $a$ and $b$ are integers with no common divisor greater than 1", f"Then $a^2 = {p}b^2$, so $a$ is divisible by {p}: $a = {p}k$", f"Put this in: $b^2 = {p}k^2$, so $b$ is divisible by {p} too", "This contradicts the choice of $a$ and $b$"]),
      (f"$\\log_{{{a}}} {b}$ is irrational", [f"Suppose $\\log_{{{a}}} {b} = \\frac{{p}}{{q}}$, where $p$ and $q$ are positive integers", f"Then ${a}^{{p/q}} = {b}$", f"Raise both sides to the power $q$: ${a}^p = {b}^q$", "The prime divisors of the two sides are different, so this is impossible"]),
      ("there are infinitely many primes", ["Suppose there are only finitely many primes: $p_1, p_2, \\ldots, p_n$", "Let $N = p_1p_2 \\cdots p_n + 1$", "$N$ leaves the remainder 1 when it is divided by any of these primes", "So a prime divisor of $N$ is not in the list, and this is a contradiction"]),
      (f"if $n^2$ is even, then $n$ is even", ["Suppose $n$ is odd: $n = 2k + 1$", "Then $n^2 = 4k^2 + 4k + 1$", "This is $2(2k^2 + 2k) + 1$, an odd number", "So for an odd $n$ the number $n^2$ is odd, and an even $n^2$ needs an even $n$"]),
      (f"$x + \\frac{{{k * k}}}{{x}} \\ge {2 * k}$ for every $x > 0$", [f"A square is not negative: $(x - {k})^2 \\ge 0$", f"Expand: $x^2 - {2 * k}x + {k * k} \\ge 0$", f"Move one term: $x^2 + {k * k} \\ge {2 * k}x$", f"Divide by the positive number $x$: $x + \\frac{{{k * k}}}{{x}} \\ge {2 * k}$"]),
      ("the difference of the squares of two consecutive odd numbers is divisible by 8", ["Let the numbers be $2k + 1$ and $2k - 1$", "The difference of the squares is $(2k + 1)^2 - (2k - 1)^2$", "Expand: $(4k^2 + 4k + 1) - (4k^2 - 4k + 1)$", "This is $8k$, which is divisible by 8"]),
      (f"$1 + {m} + {m}^2 + \\ldots + {m}^{{n-1}} = \\frac{{{m}^n - 1}}{{{m - 1}}}$" if m > 2 else "$1 + 2 + 2^2 + \\ldots + 2^{n-1} = 2^n - 1$", [f"Let $S$ be the sum on the left side", f"Multiply it by {m}: ${m}S = {m} + {m}^2 + \\ldots + {m}^n$", f"Subtract $S$: the middle terms cancel, and ${co(m - 1, 'S')} = {m}^n - 1$" if m > 2 else "Subtract $S$: the middle terms cancel, and $2S - S = 2^n - 1$", f"Divide by {m - 1}" if m > 2 else "The left side is $S$, so $S = 2^n - 1$"]),
      (f"the sum of a rational number and $\\sqrt{{{p}}}$ is irrational", [f"Suppose $r$ is rational and $r + \\sqrt{{{p}}} = s$ is rational too", f"Then $\\sqrt{{{p}}} = s - r$", "This is a difference of two rational numbers, so it is rational too", f"But $\\sqrt{{{p}}}$ is known to be irrational, so this is a contradiction"]),
      (f"$n^3 - n$ is divisible by 6 for every integer $n$", ["Factor: $n^3 - n = (n - 1)n(n + 1)$", "These are three consecutive integers", "So one of them is divisible by 3, and at least one is even", "So the product is divisible by 3 and by 2, and therefore by 6"])])
@tpl("tp_order", 3)
def _(R):
    c, ls = orders(R); pm = list(range(4)); R.shuffle(pm); L_ = "PQRS"; sh = [ls[i] for i in pm]; lab = {i: L_[pm.index(i)] for i in range(4)}; r = ", ".join(lab[i] for i in range(4)); w = [", ".join(z) for z in itertools.permutations(L_) if ", ".join(z) != r]
    last = [z for z in w if z[-1] == r[-1]]; R.shuffle(w); R.shuffle(last)
    return mc(f"The steps of a proof that {c} are mixed up.\n\n" + "\n\n".join(f"**{a}.** {s}." for a, s in zip(L_, sh)) + "\n\nWhat is the right order?", r, last[:2] + w, "The right order: " + " ".join(f"({i + 1}) {l}." for i, l in enumerate(ls)))
@tpl("tp_assume", 1)
def _(R):
    p, k = R.choice([2, 3, 5, 6, 7, 10, 11]), R.randint(2, 30); s = R.choice([2, 3, 5]); n = R.randint(13, 40)
    c, r, w = R.choice([(f"$\\sqrt{{{p}}}$ is irrational", f"$\\sqrt{{{p}}} = \\frac{{a}}{{b}}$ for some integers $a$ and $b$", [f"$\\sqrt{{{p}}}$ is irrational", f"$\\sqrt{{{p}}}$ is not equal to any fraction", f"$\\sqrt{{{p}}}$ is an integer", f"$\\sqrt{{a}}$ is rational for every integer $a$"]),
      (f"if $n^2$ is divisible by {s}, then $n$ is divisible by {s}", f"$n^2$ is divisible by {s}, and $n$ is not divisible by {s}", [f"$n^2$ is not divisible by {s}", f"$n$ is divisible by {s}, and $n^2$ is not", f"If $n$ is divisible by {s}, then $n^2$ is divisible by {s}", f"Neither $n$ nor $n^2$ is divisible by {s}"]),
      (f"the equation $x^2 - y^2 = {4 * k + 2}$ has no integer solutions", f"There are integers $x$ and $y$ with $x^2 - y^2 = {4 * k + 2}$", [f"$x^2 - y^2 = {4 * k + 2}$ for all integers $x$ and $y$", f"$x^2 - y^2 \\ne {4 * k + 2}$ for all integers $x$ and $y$", f"There are integers $x$ and $y$ with $x^2 - y^2 \\ne {4 * k + 2}$", "$x$ and $y$ are not integers"]),
      (f"$x + \\frac{{{k}}}{{x}} \\ge 2\\sqrt{{{k}}}$ for every $x > 0$", f"There is an $x > 0$ with $x + \\frac{{{k}}}{{x}} < 2\\sqrt{{{k}}}$", [f"$x + \\frac{{{k}}}{{x}} < 2\\sqrt{{{k}}}$ for every $x > 0$", f"There is an $x \\le 0$ with $x + \\frac{{{k}}}{{x}} \\ge 2\\sqrt{{{k}}}$", f"There is an $x > 0$ with $x + \\frac{{{k}}}{{x}} \\ge 2\\sqrt{{{k}}}$", f"$x + \\frac{{{k}}}{{x}} \\ge 2\\sqrt{{{k}}}$ for every $x \\le 0$"]),
      (f"there is no greatest multiple of {k}", f"There is a greatest multiple of {k}", [f"There is a least multiple of {k}", f"Every multiple of {k} has a greater one", f"There are no multiples of {k}", f"There is a number greater than all multiples of other numbers"]),
      (f"among any {n} people there are at least {(n + 11) // 12} who were born in the same month", f"In every month at most {(n + 11) // 12 - 1} of these {n} people were born", [f"In every month at least {(n + 11) // 12} of these {n} people were born", f"In some month at most {(n + 11) // 12 - 1} of these {n} people were born", f"All {n} people were born in different months", f"In some month nobody was born"]),
      (f"if $a + b > {2 * k}$, then $a > {k}$ or $b > {k}$", f"$a + b > {2 * k}$, and $a \\le {k}$ and $b \\le {k}$", [f"$a + b \\le {2 * k}$", f"$a + b > {2 * k}$, and $a \\le {k}$ or $b \\le {k}$", f"$a + b \\le {2 * k}$, and $a > {k}$ or $b > {k}$", f"$a > {k}$ and $b > {k}$"])])
    return mc(f"We want to prove by contradiction that {c}. What should we suppose at the start?", r, w, "A proof by contradiction starts from the negation of the whole statement and comes to something impossible.")
@tpl("tp_remain", 2)
def _(R):
    m = R.choice([3, 4, 5, 6, 7, 8, 9, 10, 11]); k = R.randrange(3)
    if k == 0:
        j, e = R.randint(1, m - 1), R.choice([2, 2, 3]); v = j ** e % m
        return mc(f"An integer $n$ leaves the remainder {j} when it is divided by {m}. What is the remainder when $n^{e}$ is divided by {m}?", v, [(v + 1) % m, j, (m - v) % m, (v + 2) % m, 0], f"$n = {m}k + {j}$. In the expansion of $({m}k + {j})^{e}$ every term except ${j}^{e} = {j ** e}$ is divisible by {m}. So the remainder is that of {j ** e}: it is {v}.")
    f, tx = (lambda n: n * n, "a square of an integer") if k == 1 else (lambda n: n * (n + 1), "a product of two consecutive integers"); S = {f(n) % m for n in range(m)}; N = [x for x in range(m) if x not in S]; Y = sorted(S)
    if len(N) < 1 or len(Y) < 3: return None
    x = R.choice(N); return mc(f"Which remainder is **impossible** when {tx} is divided by {m}?", x, R.sample(Y, min(4, len(Y))), f"It is enough to check the remainders of $n$ from 0 to {m - 1}. {cap(tx)} gives only the remainders {', '.join(map(str, Y))}.", key=f"{m}{k}{x}{R.random():.1f}")
@tpl("tp_conj", 2)
def _(R):
    n = R.choice([8, 10, 12, 15, 20, 24, 25, 30, 40, 50, 60, 99, 100]); k = R.randrange(7); s = lambda f, a=1: sum(f(i) for i in range(a, n + 1))
    if k == 3: n = R.randint(8, 13)
    if k == 4: n = min(n, 20)
    st, v, w, e = [(f"$1 = 1^2$, $1 + 3 = 2^2$, $1 + 3 + 5 = 3^2$. This pattern goes on. What is $1 + 3 + 5 + \\ldots + {2 * n - 1}$?", n * n, [(2 * n - 1) ** 2, n * (n + 1), (n - 1) ** 2, (n + 1) ** 2], f"The sum of the first $m$ odd numbers is $m^2$. The number {2 * n - 1} is the odd number {n} in a row."),
      (f"$\\frac{{1}}{{1 \\cdot 2}} = \\frac{{1}}{{2}}$, $\\frac{{1}}{{1 \\cdot 2}} + \\frac{{1}}{{2 \\cdot 3}} = \\frac{{2}}{{3}}$, $\\frac{{1}}{{1 \\cdot 2}} + \\frac{{1}}{{2 \\cdot 3}} + \\frac{{1}}{{3 \\cdot 4}} = \\frac{{3}}{{4}}$. This pattern goes on. What is the sum of the first {n} such fractions?", F(n, n + 1), [F(n - 1, n), F(n + 1, n + 2), F(1, n + 1), F(n, 2 * n + 1)], f"The sum of the first $m$ fractions is $\\frac{{m}}{{m + 1}}$, because each fraction is $\\frac{{1}}{{m}} - \\frac{{1}}{{m + 1}}$."),
      (f"$1^3 = 1^2$, $1^3 + 2^3 = (1 + 2)^2$, $1^3 + 2^3 + 3^3 = (1 + 2 + 3)^2$. This pattern goes on. What is $1^3 + 2^3 + \\ldots + {n}^3$?", s(lambda i: i ** 3), [s(lambda i: i), s(lambda i: i) * 2, s(lambda i: i * i), (n * n) ** 2], f"$1 + 2 + \\ldots + {n} = {n * (n + 1) // 2}$, and the sum of the cubes is the square of this number."),
      (f"$1 = 2^1 - 1$, $1 + 2 = 2^2 - 1$, $1 + 2 + 4 = 2^3 - 1$. This pattern goes on. What is the sum of the first {n} powers of 2, from $1$ to $2^{{{n - 1}}}$?", 2 ** n - 1, [2 ** n, 2 ** (n - 1) - 1, 2 ** (n + 1) - 1, 2 ** (n - 1)], f"The sum of the first $m$ powers, from $2^0$, is $2^m - 1$. $2^{{{n}}} - 1 = {2 ** n - 1}$."),
      (f"$\\left(1 - \\frac{{1}}{{2}}\\right) = \\frac{{1}}{{2}}$, $\\left(1 - \\frac{{1}}{{2}}\\right)\\left(1 - \\frac{{1}}{{3}}\\right) = \\frac{{1}}{{3}}$. This pattern goes on. What is the product of such brackets from $1 - \\frac{{1}}{{2}}$ to $1 - \\frac{{1}}{{{n}}}$?", F(1, n), [F(1, n + 1), F(1, n - 1), F(n - 1, n), F(1, 2 * n)], f"Each bracket is $\\frac{{m - 1}}{{m}}$. In the product everything cancels except the first numerator and the last denominator."),
      (f"$1 - 2 = -1$, $1 - 2 + 3 = 2$, $1 - 2 + 3 - 4 = -2$, $1 - 2 + 3 - 4 + 5 = 3$. This pattern goes on. What is the value of the sum with {n} terms?", -(n // 2) if n % 2 == 0 else (n + 1) // 2, [n // 2 if n % 2 == 0 else -(n + 1) // 2, -n if n % 2 == 0 else n, (n + 2) // 2, -(n + 2) // 2], "For an even number of terms $m$ they form $\\frac{m}{2}$ pairs, each with the sum $-1$. For an odd $m$ the value is $\\frac{m + 1}{2}$."),
      (f"Two straight lines cut a plane into at most 4 parts, three lines into at most 7 parts, and four lines into at most 11 parts. This pattern goes on. What is the greatest number of parts for {n} lines?", n * (n + 1) // 2 + 1, [n * (n + 1) // 2, n * n - n + 2, n * (n - 1) // 2 + 1, 2 ** min(n, 12)], f"The line number $m$ adds $m$ new parts. $1 + (1 + 2 + \\ldots + {n}) = {n * (n + 1) // 2 + 1}$.")][k]
    return mc(st, v, w, e)
DECK = [("To show that “all primes are odd” is false, a student names the number 2", 3), ("A student writes $n = 2k + 1$, squares it and gets $4(k^2 + k) + 1$. So the square of an odd number leaves the remainder 1 when divided by 4", 0), ("To prove that $n^2 + n$ is even, a student looks at an even $n$ first and then at an odd $n$", 1), ("A student supposes that $\\sqrt{2}$ is a fraction in its lowest terms and shows that both its parts are even", 2), ("A student supposes that there is a least positive number $x$ and then looks at $\\frac{x}{2}$", 2), ("To show that “$n^2 \\ge n$ for all real $n$” is false, a student takes $n = 0.5$", 3), ("To prove $|xy| = |x||y|$, a student looks at positive and negative $x$ and $y$ separately", 1), ("A student starts from $(a - b)^2 \\ge 0$, expands it and gets $a^2 + b^2 \\ge 2ab$", 0), ("To prove that a square never leaves the remainder 2 when divided by 3, a student checks $n = 3k$, $n = 3k + 1$ and $n = 3k + 2$", 1), ("A student supposes that a triangle has two right angles and finds that the third angle is zero", 2), ("A student names $x = -3$ to show that “if $x^2 = 9$, then $x = 3$” is false", 3), ("A student writes two even numbers as $2a$ and $2b$, adds them and gets $2(a + b)$", 0), ("A student supposes that there are only 10 primes and builds a number that none of them divides", 2), ("To show that “$2^n + 1$ is prime for all $n$” is false, a student computes $2^3 + 1 = 9$", 3), ("To solve $|x - 2| > 5$, a student looks at $x \\ge 2$ and at $x < 2$", 1), ("A student adds the sum $1 + 2 + \\ldots + n$ to itself in reverse order, gets $n(n + 1)$ and divides by 2", 0)]
@tpl("tp_method", 1)
def _(R):
    s, k = R.choice(DECK); M = ["Direct proof", "Proof by cases", "Proof by contradiction", "Disproof by a counterexample"]
    return fixed(f"{s}. Which method is this?", M, k, ["The student goes from known facts to the result step by step.", "All the possibilities are divided into groups, and each group is checked.", "The student supposes the opposite and comes to something impossible.", "One example is enough to show that a statement about all cases is false."][k], key=s)
