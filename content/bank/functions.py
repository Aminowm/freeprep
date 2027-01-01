"""Sets, domain and properties of functions, sequences, complex numbers, derivatives and integrals at school level."""
from .core import *
from .algebra import nz
from .geometry import dd, rt
from math import gcd, isqrt
CALC = lambda e: L(f"What is the value of ${e}$?", f"Вычислите: ${e}$", f"Есептеңіз: ${e}$")
def st(xs): return r"$\{" + "§".join(map(str, sorted(xs))) + r"\}$" if xs else r"$\varnothing$"
# ---- sets ----
@tpl("set_ops", 1)
def _(R):
    U = list(range(1, 10)); A, B = set(R.sample(U, R.randint(3, 5))), set(R.sample(U, R.randint(3, 5))); w = R.choice(["cap", "cup", "diff"]); r = {"cap": A & B, "cup": A | B, "diff": A - B}[w]; sym = {"cap": r"A \cap B", "cup": r"A \cup B", "diff": r"A \setminus B"}[w]
    if not r or A == B: return None
    return mc(L(f"$A = {st(A)[1:-1]}$ and $B = {st(B)[1:-1]}$. What is ${sym}$?", f"Даны множества $A = {st(A)[1:-1]}$ и $B = {st(B)[1:-1]}$. Найдите ${sym}$.", f"$A = {st(A)[1:-1]}$ және $B = {st(B)[1:-1]}$ жиындары берілген. ${sym}$ жиынын табыңыз."), st(r), [st(x) for x in (A & B, A | B, A - B, B - A, A ^ B) if x != r], {"cap": L("Take the elements that are in both sets.", "Берём элементы, которые есть в обоих множествах.", "Екі жиында да бар элементтерді аламыз."), "cup": L("Take the elements that are in at least one of the sets.", "Берём элементы, которые есть хотя бы в одном множестве.", "Кемінде бір жиында бар элементтерді аламыз."), "diff": L("Take the elements of $A$ that are not in $B$.", "Берём элементы $A$, которых нет в $B$.", "$A$ жиынының $B$-да жоқ элементтерін аламыз.")}[w])
@tpl("set_comp", 2)
def _(R):
    n = R.randint(7, 10); U = set(range(1, n + 1)); A, B = set(R.sample(sorted(U), R.randint(3, 5))), set(R.sample(sorted(U), R.randint(3, 5))); w = R.choice([0, 1, 2]); r = [(U - A) & B, U - (A | B), U - (A & B)][w]; sym = [r"(\complement_U A) \cap B", r"\complement_U (A \cup B)", r"\complement_U (A \cap B)"][w]
    if not r: return None
    return mc(L(f"$U = \\{{1§2§\\dots§{n}\\}}$, $A = {st(A)[1:-1]}$, $B = {st(B)[1:-1]}$. What is ${sym}$?", f"$U = \\{{1§2§\\dots§{n}\\}}$, $A = {st(A)[1:-1]}$, $B = {st(B)[1:-1]}$. Найдите ${sym}$.", f"$U = \\{{1§2§\\dots§{n}\\}}$, $A = {st(A)[1:-1]}$, $B = {st(B)[1:-1]}$. ${sym}$ жиынын табыңыз."), st(r), [st(x) for x in (U - A, U - B, A & B, (U - B) & A, A | B, U - (A & B), U - (A | B)) if x and x != r][:5], (L("The complement of $A$ is", "Дополнение $A$", "$A$ жиынының толықтауышы") + f": {st(U - A)}." if w == 0 else (r"$A \cup B = " if w == 1 else r"$A \cap B = ") + st(A | B if w == 1 else A & B)[1:-1] + "$."))
@tpl("set_sub", 1)
def _(R):
    n = R.randint(3, 6); w = R.choice([0, 1, 2]); xs = R.sample(range(1, 15), n); r = [2 ** n, 2 ** n - 1, 2 ** n - 2][w]; t = [("subsets", "подмножеств", "ішкі жиын"), ("proper subsets", "собственных подмножеств (не равных самому множеству)", "меншікті ішкі жиын (жиынның өзіне тең емес)"), ("non-empty proper subsets", "непустых подмножеств, не равных самому множеству,", "бос емес және жиынның өзіне тең емес ішкі жиын")][w]
    return mc(L(f"How many {t[0]} does the set {st(xs)} have?", f"Сколько {t[1]} у множества {st(xs)}?", f"{st(xs)} жиынында неше {t[2]} бар?"), r, [2 * n, n * n, 2 ** n if w else 2 ** n - 1, 2 ** n - 2 if w == 1 else 2 ** (n - 1)], f"$2^{{{n}}} = {2 ** n}$" + (f", ${2 ** n} - {w} = {r}$." if w else "."), pos=1)
@tpl("set_int", 2)
def _(R):
    a = R.randint(-6, 2); b = a + R.randint(3, 7); c = R.randint(a + 1, b - 1); d_ = b + R.randint(1, 6); w = R.random() < 0.5; i = lambda l, u, v, r: f"${l}{u}§{v}{r}$"
    return mc(L(f"$A = \\{{x \\mid {a} < x \\le {b}\\}}$ and $B = \\{{x \\mid {c} \\le x < {d_}\\}}$. What is $A {chr(92)}{'cap' if w else 'cup'} B$?", f"$A = \\{{x \\mid {a} < x \\le {b}\\}}$, $B = \\{{x \\mid {c} \\le x < {d_}\\}}$. Найдите $A {chr(92)}{'cap' if w else 'cup'} B$.", f"$A = \\{{x \\mid {a} < x \\le {b}\\}}$, $B = \\{{x \\mid {c} \\le x < {d_}\\}}$. $A {chr(92)}{'cap' if w else 'cup'} B$ жиынын табыңыз."), i("[", c, b, "]") if w else i("(", a, d_, ")"), [i("(", a, d_, ")") if w else i("[", c, b, "]"), i("(", c, b, ")") if w else i("[", a, d_, "]"), i("(", a, c, "]"), i("[", b, d_, ")")], L("Draw both intervals on a number line.", "Отметим оба промежутка на числовой прямой.", "Екі аралықты да сан түзуінде белгілейміз."))
@tpl("set_count", 2)
def _(R):
    a, b, c = R.randint(4, 20), R.randint(4, 20), R.randint(2, 10); z = R.randint(0, 8); n = a + b + c + z; w = R.random() < 0.5
    return mc(L(f"In a class of {n} students, {a + c} play football, {b + c} play chess and {c} do both. How many do {'neither' if w else 'only football'}?", f"В классе {n} человек. Футболом занимаются {a + c}, шахматами {b + c}, и тем и другим {c}. Сколько человек {'не занимаются ничем из этого' if w else 'занимаются только футболом'}?", f"Сыныпта {n} оқушы бар. Футболмен {a + c}, шахматпен {b + c}, екеуімен де {c} оқушы айналысады. {'Ешқайсысымен айналыспайтын' if w else 'Тек футболмен айналысатын'} неше оқушы бар?"), z if w else a, [n - a - b - c - c if n - a - b - c - c > 0 and w else c, a + b if not w else abs(n - a - c), b, a + c if not w else c + 1], (f"${a + c} + {b + c} - {c} = {a + b + c}$, ${n} - {a + b + c} = {z}$." if w else f"${a + c} - {c} = {a}$."))

# ---- domain, range, properties ----
@tpl("domain", 2)
def _(R):
    a, b = nz(R, -7, 7), nz(R, -7, 7); w = R.choice(["root", "rootfrac", "log", "both"]); inf = r"\infty"
    if w == "root": k = R.choice([1, 2, -1]); z = F(-a, k); f = rf"\sqrt{{{poly([k, a])}}}"; r = rf"$[{fr(z)}§+{inf})$" if k > 0 else rf"$(-{inf}§{fr(z)}]$"; W = [rf"$({fr(z)}§+{inf})$" if k > 0 else rf"$(-{inf}§{fr(z)})$", rf"$(-{inf}§{fr(z)}]$" if k > 0 else rf"$[{fr(z)}§+{inf})$", rf"$[{fr(-z)}§+{inf})$" if k > 0 else rf"$(-{inf}§{fr(-z)}]$"]; e = rf"${poly([k, a])} \ge 0$."
    elif w == "log": z = -a; f = rf"\log_{{{R.choice([2, 3, 5])}}} ({poly([1, a])})"; r = rf"$({z}§+{inf})$"; W = [rf"$[{z}§+{inf})$", rf"$(0§+{inf})$", rf"$({-z}§+{inf})$"]; e = f"${poly([1, a])} > 0$."
    elif w == "rootfrac":
        if a == b: return None
        lo, p = -a, -b; f = rf"\frac{{\sqrt{{{poly([1, a])}}}}}{{{poly([1, b])}}}"
        if p <= lo: return None
        r = rf"$[{lo}§{p}) \cup ({p}§+{inf})$"; W = [rf"$[{lo}§+{inf})$", rf"$({p}§+{inf})$", rf"$({lo}§{p}) \cup ({p}§+{inf})$"]; e = rf"${poly([1, a])} \ge 0$, ${poly([1, b])} \ne 0$."
    else:
        lo, hi = sorted((a, b))
        if lo == hi: return None
        f = rf"\sqrt{{{poly([1, -lo])}}} + \sqrt{{{hi} - x}}"; r = f"$[{lo}§{hi}]$"; W = [f"$({lo}§{hi})$", rf"$[{lo}§+{inf})$", rf"$(-{inf}§{lo}] \cup [{hi}§+{inf})$"]; e = rf"${poly([1, -lo])} \ge 0$, ${hi} - x \ge 0$."
    return mc(L(f"What is the domain of $f(x) = {f}$?", f"Найдите область определения функции $f(x) = {f}$.", f"$f(x) = {f}$ функциясының анықталу облысын табыңыз."), r, W, e)
@tpl("parity", 2)
def _(R):
    odd = [r"x^3 - {k}x", r"x^5 + {k}x^3", r"{k}x + \sin x", r"\frac{{{k}}}{{x}}", r"x\cos {k}x", r"{k}\sin x"]; ev = [r"x^4 - {k}x^2", r"x^2 + {k}", r"\cos {k}x", r"|x| - {k}", r"x\sin {k}x", r"{k}x^6 + x^2"]; no = [r"x^2 + {k}x", r"x^3 + {k}", r"2^x - {k}", r"(x - {k})^2", r"\sin x + {k}", r"|x - {k}|"]
    w = R.choice([0, 1]); k = R.randint(2, 9); t = lambda s: "$y = " + s.format(k=k) + "$"; r = R.choice((odd, ev)[w]); W = [t(x) for x in R.sample(no, 2)] + [t(R.choice((ev, odd)[w]))]
    return mc(L(f"Which function is {'even' if w else 'odd'}?", f"Какая функция {'чётная' if w else 'нечётная'}?", f"Қай функция {'жұп' if w else 'тақ'}?"), t(r), W, L("For this function", "Для этой функции", "Бұл функция үшін") + (" $f(-x) = f(x)$." if w else " $f(-x) = -f(x)$."))
@tpl("oddval", 2)
def _(R):
    a, b, k, v = nz(R, -5, 5), nz(R, -9, 9), R.randint(2, 7), nz(R, -12, 12); c = R.randint(1, 9)
    return mc(L(f"$f(x) = ax^3 + bx + {c}$ and $f({k}) = {v}$. What is $f(-{k})$?", f"$f(x) = ax^3 + bx + {c}$, $f({k}) = {v}$. Найдите $f(-{k})$.", f"$f(x) = ax^3 + bx + {c}$, $f({k}) = {v}$. $f(-{k})$ мәнін табыңыз."), 2 * c - v, [-v, v - 2 * c if v != c else v + 1, v, c - v], f"$f(x) + f(-x) = 2 \\cdot {c} = {2 * c}$, $f(-{k}) = {2 * c} - {pr(v)} = {2 * c - v}$.")
@tpl("inverse", 2)
def _(R):
    a, b = R.choice([2, 3, 4, 5, -2, -3]), nz(R, -9, 9); y = nz(R, -5, 6); v = a * y + b; w = R.random() < 0.5
    if w: return mc(L(f"$f(x) = {poly([a, b])}$. What is $f^{{-1}}({v})$?", f"$f(x) = {poly([a, b])}$. Найдите $f^{{-1}}({v})$.", f"$f(x) = {poly([a, b])}$. $f^{{-1}}({v})$ мәнін табыңыз."), y, [a * v + b, -y, v - b, F(1, v) if v else 2], f"${poly([a, b])} = {v}$, $x = {y}$.")
    g = lambda n, s: rf"$y = \frac{{x {sg(n)}}}{{{s}}}$"
    if a < 0: return None
    return mc(L(f"What is the inverse of $y = {poly([a, b])}$?", f"Найдите функцию, обратную к $y = {poly([a, b])}$.", f"$y = {poly([a, b])}$ функциясына кері функцияны табыңыз."), g(-b, a), [g(b, a), rf"$y = \frac{{1}}{{{poly([a, b])}}}$", rf"$y = \frac{{x}}{{{a}}} {sg(-b)}$"], f"$x = {co(a, 'y')} {sg(b)}$, $y = \\frac{{x {sg(-b)}}}{{{a}}}$.")
@tpl("monot", 2)
def _(R):
    h = nz(R, -7, 7); k = R.randint(-9, 9); a = R.choice([1, -1, 2, -2]); up = R.random() < 0.5; inf = r"\infty"; right = (a > 0) == up
    return mc(L(f"On which interval is $y = {poly([a, -2 * a * h, a * h * h + k])}$ {'increasing' if up else 'decreasing'}?", f"На каком промежутке функция $y = {poly([a, -2 * a * h, a * h * h + k])}$ {'возрастает' if up else 'убывает'}?", f"$y = {poly([a, -2 * a * h, a * h * h + k])}$ функциясы қай аралықта {'өседі' if up else 'кемиді'}?"), rf"$[{h}§+{inf})$" if right else rf"$(-{inf}§{h}]$", [rf"$(-{inf}§{h}]$" if right else rf"$[{h}§+{inf})$", rf"$[{-h}§+{inf})$", rf"$(-{inf}§{-h}]$"], rf"$x_0 = -\frac{{b}}{{2a}} = {h}$. " + L(f"The parabola opens {'upward' if a > 0 else 'downward'}.", f"Ветви параболы направлены {'вверх' if a > 0 else 'вниз'}.", f"Парабола тармақтары {'жоғары' if a > 0 else 'төмен'} бағытталған."))
@tpl("piecewise", 1)
def _(R):
    c = R.randint(-2, 3); a, b, e, g = nz(R, -4, 5), nz(R, -6, 6), nz(R, -3, 3), nz(R, -6, 6); x = c + R.choice([-3, -2, -1, 0, 1, 2, 3]); left = x < c; v = a * x + b if left else e * x * x + g; o = e * x * x + g if left else a * x + b
    if v == o: return None
    f = rf"f(x) = \begin{{cases}} {poly([a, b])}, & x < {c} \\ {poly([e, 0, g])}, & x \ge {c} \end{{cases}}"
    return mc(L(f"${f}$ What is $f({x})$?", f"${f}$ Найдите $f({x})$.", f"${f}$ $f({x})$ мәнін табыңыз."), v, [o, v + o if o else v + 2, -v if v else 1], (f"${x} < {c}$: " if left else rf"${x} \ge {c}$: ") + (f"${fr(a)} \\cdot {pr(x)} {sg(b)} = {v}$." if left else f"${fr(e)} \\cdot {pr(x)}^2 {sg(g)} = {v}$."))
@tpl("periodic", 3)
def _(R):
    T_, k = R.randint(3, 7), R.randint(2, 9); r = R.randint(1, T_ - 1); n = T_ * k + r; a, b = R.choice([1, 2, 3]), nz(R, -5, 5); v = a * r + b
    return mc(L(f"$f$ has period {T_}, and $f(x) = {poly([a, b])}$ for $0 \\le x < {T_}$. What is $f({n})$?", f"Период функции $f$ равен {T_}, при $0 \\le x < {T_}$ $f(x) = {poly([a, b])}$. Найдите $f({n})$.", f"$f$ функциясының периоды {T_}, $0 \\le x < {T_}$ болғанда $f(x) = {poly([a, b])}$. $f({n})$ мәнін табыңыз."), v, [a * n + b, a * k + b, a * (T_ - r) + b, v + 1], f"${n} = {T_} \\cdot {k} + {r}$, $f({n}) = f({r}) = {v}$.")

# ---- sequences ----
@tpl("arith_n", 1)
def _(R):
    a, q = R.randint(-9, 15), nz(R, -6, 8); n = R.randint(8, 30); v = a + (n - 1) * q
    return mc(L(f"In an arithmetic sequence $a_1 = {a}$ and the common difference is {q}. What is $a_{{{n}}}$?", f"В арифметической прогрессии $a_1 = {a}$, $d = {q}$. Найдите $a_{{{n}}}$.", f"Арифметикалық прогрессияда $a_1 = {a}$, $d = {q}$. $a_{{{n}}}$ мүшесін табыңыз."), v, [a + n * q, a + (n - 2) * q, a * n + q, n * q], f"$a_n = a_1 + (n-1)d = {a} + {n - 1} \\cdot {pr(q)} = {v}$.")
@tpl("arith_d", 2)
def _(R):
    a, q = R.randint(-9, 15), nz(R, -6, 8); i = R.randint(2, 6); j = i + R.randint(2, 7); k = j + R.randint(2, 8); u, v = a + (i - 1) * q, a + (j - 1) * q; r = a + (k - 1) * q
    return mc(L(f"In an arithmetic sequence $a_{{{i}}} = {u}$ and $a_{{{j}}} = {v}$. What is $a_{{{k}}}$?", f"В арифметической прогрессии $a_{{{i}}} = {u}$, $a_{{{j}}} = {v}$. Найдите $a_{{{k}}}$.", f"Арифметикалық прогрессияда $a_{{{i}}} = {u}$, $a_{{{j}}} = {v}$. $a_{{{k}}}$ мүшесін табыңыз."), r, [r + q, r - q, u + v, v + q * k], rf"$d = \frac{{{v} - {pr(u)}}}{{{j} - {i}}} = {q}$, $a_{{{k}}} = {v} + {k - j} \cdot {pr(q)} = {r}$.")
@tpl("arith_sum", 2)
def _(R):
    a, q = R.randint(-5, 12), nz(R, -3, 6); n = R.randint(8, 25); s = n * (2 * a + (n - 1) * q) // 2; l = a + (n - 1) * q
    return mc(L(f"What is the sum of the first {n} terms of the arithmetic sequence ${a}§{a + q}§{a + 2 * q}§\\dots$?", f"Найдите сумму первых {n} членов арифметической прогрессии ${a}§{a + q}§{a + 2 * q}§\\dots$", f"${a}§{a + q}§{a + 2 * q}§\\dots$ арифметикалық прогрессиясының алғашқы {n} мүшесінің қосындысын табыңыз."), s, [2 * s, s - l, s + l + q, n * l], rf"$S_{{{n}}} = \frac{{2a_1 + (n-1)d}}{{2}} \cdot n = \frac{{{2 * a} {sg((n - 1) * q)}}}{{2}} \cdot {n} = {s}$.")
@tpl("arith_prop", 2)
def _(R):
    m = R.randint(3, 15); i = R.randint(1, 6); q = R.randint(1, 4); mid = i + q; v = m * 2
    return mc(L(f"In an arithmetic sequence $a_{{{i}}} + a_{{{i + 2 * q}}} = {v}$. What is $a_{{{mid}}}$?", f"В арифметической прогрессии $a_{{{i}}} + a_{{{i + 2 * q}}} = {v}$. Найдите $a_{{{mid}}}$.", f"Арифметикалық прогрессияда $a_{{{i}}} + a_{{{i + 2 * q}}} = {v}$. $a_{{{mid}}}$ мүшесін табыңыз."), m, [v, 2 * v, m + q, dd(F(v, 4))], f"$a_{{{i}}} + a_{{{i + 2 * q}}} = 2a_{{{mid}}}$, $a_{{{mid}}} = {m}$.")
@tpl("geo_n", 1)
def _(R):
    a, q = R.choice([1, 2, 3, 4, 5, 6, 64, 81, 128, 243]), R.choice([2, 3, -2, F(1, 2), F(1, 3), 4, -3]); n = R.randint(4, 7); v = a * F(q) ** (n - 1)
    if v.denominator > 9 or abs(v) > 5000: return None
    return mc(L(f"In a geometric sequence $b_1 = {a}$ and the common ratio is ${fr(q)}$. What is $b_{n}$?", f"В геометрической прогрессии $b_1 = {a}$, $q = {fr(q)}$. Найдите $b_{n}$.", f"Геометриялық прогрессияда $b_1 = {a}$, $q = {fr(q)}$. $b_{n}$ мүшесін табыңыз."), v, [v * q, v / q, a + (n - 1) * q, -v], rf"$b_{n} = b_1 q^{{{n - 1}}} = {fr(v)}$.")
@tpl("geo_sum", 2)
def _(R):
    a, q = R.randint(1, 7), R.choice([2, 3, -2, 4]); n = R.randint(4, 7); s = a * (q ** n - 1) // (q - 1)
    if abs(s) > 9000: return None
    return mc(L(f"What is the sum of the first {n} terms of the geometric sequence ${a}§{a * q}§{a * q * q}§\\dots$?", f"Найдите сумму первых {n} членов геометрической прогрессии ${a}§{a * q}§{a * q * q}§\\dots$", f"${a}§{a * q}§{a * q * q}§\\dots$ геометриялық прогрессиясының алғашқы {n} мүшесінің қосындысын табыңыз."), s, [s - a * q ** (n - 1), a * q ** n, s + a, s + a * q ** n], rf"$S_{n} = \frac{{b_1(q^{n} - 1)}}{{q - 1}} = \frac{{{a} \cdot {pr(q ** n - 1)}}}{{{q - 1}}} = {s}$.")
@tpl("geo_inf", 3)
def _(R):
    p, q = R.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (-1, 2), (-1, 3)]); a = R.randint(1, 12); r = F(p, q); s = a / (1 - r); w = R.random() < 0.5
    if w: return mc(L(f"What is the sum of the infinite geometric series with first term {a} and ratio ${fr(r)}$?", f"Найдите сумму бесконечно убывающей геометрической прогрессии: $b_1 = {a}$, $q = {fr(r)}$.", f"Шексіз кемімелі геометриялық прогрессияның қосындысын табыңыз: $b_1 = {a}$, $q = {fr(r)}$."), s, [a / (1 + r), a * (1 - r), a * r, a + r], rf"$S = \frac{{b_1}}{{1 - q}} = {fr(s)}$.")
    if s.denominator > 1: return None
    return mc(L(f"An infinite geometric series has first term {a} and sum {s}. What is its common ratio?", f"Сумма бесконечно убывающей геометрической прогрессии {s}, первый член {a}. Найдите знаменатель.", f"Шексіз кемімелі геометриялық прогрессияның қосындысы {s}, бірінші мүшесі {a}. Еселігін табыңыз."), r, [1 - r, F(a, int(s)) if F(a, int(s)) != r else 1 / r, -r, r / 2], rf"$1 - q = \frac{{{a}}}{{{s}}}$, $q = {fr(r)}$.")
@tpl("geo_mean", 2)
def _(R):
    a, q = R.randint(1, 6), R.choice([2, 3, 4, 5]); x = a * q; y = a * q * q
    return mc(L(f"The numbers ${a}§x§{y}$ form a geometric sequence, and $x > 0$. What is $x$?", f"Числа ${a}§x§{y}$ образуют геометрическую прогрессию, $x > 0$. Найдите $x$.", f"${a}§x§{y}$ сандары геометриялық прогрессия құрайды, $x > 0$. $x$-ті табыңыз."), x, [dd(F(a + y, 2)), x * x, y - a, x + a], rf"$x^2 = {a} \cdot {y} = {a * y}$, $x = {x}$.", pos=1)
@tpl("recur", 2)
def _(R):
    a, k, c = R.randint(1, 6), R.choice([2, 3]), nz(R, -5, 6); xs = [a]
    for _i in range(4): xs.append(k * xs[-1] + c)
    n = R.choice([4, 5]); v = xs[n - 1]
    if len(set(xs)) < 5: return None
    return mc(L(f"$a_1 = {a}$ and $a_{{n+1}} = {k}a_n {sg(c)}$. What is $a_{n}$?", f"$a_1 = {a}$, $a_{{n+1}} = {k}a_n {sg(c)}$. Найдите $a_{n}$.", f"$a_1 = {a}$, $a_{{n+1}} = {k}a_n {sg(c)}$. $a_{n}$ мүшесін табыңыз."), v, [xs[n - 2], k * v + c, v + k, v - c], ", ".join(f"$a_{i + 2} = {x}$" for i, x in enumerate(xs[1:n])) + ".")
@tpl("sn_to_an", 3)
def _(R):
    p, q = R.randint(1, 4), nz(R, -6, 6); n = R.randint(4, 15); S = lambda m: p * m * m + q * m; v = S(n) - S(n - 1)
    return mc(L(f"The sum of the first $n$ terms of a sequence is $S_n = {poly([p, q, 0], 'n')}$. What is $a_{{{n}}}$?", f"Сумма первых $n$ членов последовательности $S_n = {poly([p, q, 0], 'n')}$. Найдите $a_{{{n}}}$.", f"Тізбектің алғашқы $n$ мүшесінің қосындысы $S_n = {poly([p, q, 0], 'n')}$. $a_{{{n}}}$ мүшесін табыңыз."), v, [S(n), v + 2 * p, v - 2 * p, S(n - 1)], f"$a_{{{n}}} = S_{{{n}}} - S_{{{n - 1}}} = {S(n)} - {pr(S(n - 1))} = {v}$.")

# ---- complex numbers ----
def cz(a, b):
    if b == 0: return f"${fr(a)}$"
    i = co(abs(F(b)), "i") if F(b).denominator == 1 else fr(abs(F(b))) + "i"
    return f"${(fr(a) + (' + ' if b > 0 else ' - ')) if a else ('-' if b < 0 else '')}{i}$"
@tpl("cx_mul", 1)
def _(R):
    a, b, c, e = [nz(R, -5, 5) for _ in range(4)]; w = R.choice(["*", "-", "+"]); t = lambda x, y: cz(x, y)[1:-1]; r = {"*": (a * c - b * e, a * e + b * c), "-": (a - c, b - e), "+": (a + c, b + e)}[w]; W = {"*": [(a * c + b * e, a * e + b * c), (a * c, b * e), (a * c - b * e, a * e - b * c)], "-": [(a + c, b + e), (a - c, b + e), (c - a, e - b)], "+": [(a - c, b - e), (a + c, b - e), (-a - c, b + e)]}[w]
    return mc(L(f"What is $({t(a, b)}){'' if w == '*' else ' ' + w + ' '}({t(c, e)})$?", f"Вычислите: $({t(a, b)}){'' if w == '*' else ' ' + w + ' '}({t(c, e)})$", f"Есептеңіз: $({t(a, b)}){'' if w == '*' else ' ' + w + ' '}({t(c, e)})$"), cz(*r), [cz(*x) for x in W] + [cz(r[1], r[0]), cz(-r[0], r[1])], "$i^2 = -1$." if w == "*" else L("Add or subtract the real and imaginary parts separately.", "Действительные и мнимые части складываем отдельно.", "Нақты және жорамал бөліктерді бөлек қосамыз."), keep=0)
@tpl("cx_div", 2)
def _(R):
    a, b, c, e = nz(R, -6, 6), nz(R, -6, 6), R.randint(1, 3), nz(R, -3, 3); n = c * c + e * e; x, y = F(a * c + b * e, n), F(b * c - a * e, n)
    if x.denominator > 1 or y.denominator > 1 or y == 0: return None
    t = lambda p, q: cz(p, q)[1:-1]
    return mc(L(rf"What is $\frac{{{t(a, b)}}}{{{t(c, e)}}}$?", rf"Вычислите: $\frac{{{t(a, b)}}}{{{t(c, e)}}}$", rf"Есептеңіз: $\frac{{{t(a, b)}}}{{{t(c, e)}}}$"), cz(x, y), [cz(x, -y), cz(-x, y) if x else cz(y, 1), cz(y, x) if x and x != y else cz(x + 1, y), cz(a * c + b * e, b * c - a * e)], L("Multiply the top and bottom by the conjugate", "Умножим числитель и знаменатель на сопряжённое число", "Алымы мен бөлімін түйіндес санға көбейтеміз") + f" ${t(c, -e)}$: " + L("denominator", "знаменатель", "бөлімі") + f" ${n}$.")
@tpl("cx_mod", 1)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]); k = R.choice([1, 2]); s, u = R.choice([1, -1]), R.choice([1, -1]); a, b, c = a * k, b * k, c * k
    if R.random() < 0.5: a, b = b, a
    return mc(L(f"What is $|{cz(s * a, u * b)[1:-1]}|$?", f"Найдите модуль числа {cz(s * a, u * b)}.", f"{cz(s * a, u * b)} санының модулін табыңыз."), c, [a + b, c * c, abs(a - b), b if b > a else a], rf"$\sqrt{{{a}^2 + {b}^2}} = {c}$.", pos=1)
@tpl("cx_pow", 2)
def _(R):
    n = R.randint(5, 99); r = ["$1$", "$i$", "$-1$", "$-i$"][n % 4]
    if n % 4 == 1 and R.random() < 0.5: return None
    return mc(CALC(f"i^{{{n}}}"), r, [x for x in ("$1$", "$i$", "$-1$", "$-i$") if x != r], f"${n} = 4 \\cdot {n // 4} + {n % 4}$, $i^{{{n}}} = i^{{{n % 4}}} = {r[1:-1]}$.", keep=1)
@tpl("cx_quad", 2)
def _(R):
    x, y, z = R.choice([1, -1]), R.choice([1, -1]), 0; a, b = R.randint(1, 9), R.randint(1, 9); q = {(1, 1): 1, (-1, 1): 2, (-1, -1): 3, (1, -1): 4}[(x, y)]; c = R.choice([1, 2, 3]); A, B = x * a + c, y * b; t = cz(A, B)[1:-1]
    return mc(L(f"$z = ({t}) - {c}$. In which quadrant of the complex plane is the point of $z$?", f"$z = ({t}) - {c}$. В какой четверти комплексной плоскости лежит точка $z$?", f"$z = ({t}) - {c}$. $z$ нүктесі комплекс жазықтықтың қай ширегінде жатыр?"), L(f"Quadrant {['I', 'II', 'III', 'IV'][q - 1]}", ["I", "II", "III", "IV"][q - 1], ["I", "II", "III", "IV"][q - 1]), [L(f"Quadrant {['I', 'II', 'III', 'IV'][i]}", ["I", "II", "III", "IV"][i], ["I", "II", "III", "IV"][i]) for i in range(4) if i != q - 1], f"$z = {cz(x * a, y * b)[1:-1]}$: " + L("point", "точка", "нүкте") + f" ${pt(x * a, y * b)}$.")
@tpl("cx_eq", 3)
def _(R):
    p, q = nz(R, -5, 5), R.randint(1, 7); c = [1, -2 * p, p * p + q * q]; s = lambda u, v: rf"${u} \pm {co(v, 'i')}$"
    return mc(L(f"What are the complex roots of ${poly(c)} = 0$?", f"Найдите комплексные корни уравнения ${poly(c)} = 0$.", f"${poly(c)} = 0$ теңдеуінің комплекс түбірлерін табыңыз."), s(p, q), [s(-p, q), s(p, 2 * q), s(2 * p, q), s(q, abs(p)) if abs(p) != q or p < 0 else s(p + 1, q)], rf"$D = {4 * p * p} - {4 * c[2]} = {-4 * q * q}$, $x = \frac{{{2 * p} \pm {2 * q}i}}{{2}}$.")
@tpl("cx_real", 3)
def _(R):
    a, b = nz(R, -5, 5), nz(R, -5, 5); w = R.choice([0, 1]); r = F(-a * 1, b) if w else None; m = nz(R, -6, 6)
    # (m + i·t)(a + bi): real part ma - tb, imaginary mb + ta
    t = F(-m * b, a) if w else F(m * a, b)
    if t.denominator > 1: return None
    return mc(L(f"$t$ is a real number, and $({fr(m)} + ti)({cz(a, b)[1:-1]})$ is {'real' if w else 'purely imaginary'}. What is $t$?", f"$t$ действительное число, $({fr(m)} + ti)({cz(a, b)[1:-1]})$ {'действительное' if w else 'чисто мнимое'} число. Найдите $t$.", f"$t$ нақты сан, $({fr(m)} + ti)({cz(a, b)[1:-1]})$ саны {'нақты' if w else 'таза жорамал'}. $t$-ны табыңыз."), t, [-t, F(m * a, b) if w else F(-m * b, a), m, t + 1], L(f"The {'imaginary' if w else 'real'} part is 0", f"{'Мнимая' if w else 'Действительная'} часть равна 0", f"{'Жорамал' if w else 'Нақты'} бөлігі 0-ге тең") + ": " + (f"${m * b} {sg(a)}t = 0$." if w else f"${m * a} {sg(-b)}t = 0$."))

# ---- derivatives and integrals (school level) ----
@tpl("der_poly", 1)
def _(R):
    a, b, c, e = R.randint(1, 5), nz(R, -6, 6), nz(R, -9, 9), nz(R, -9, 9); k = nz(R, -2, 3); v = 3 * a * k * k + 2 * b * k + c
    return mc(L(f"$f(x) = {poly([a, b, c, e])}$. What is $f'({k})$?", f"$f(x) = {poly([a, b, c, e])}$. Найдите $f'({k})$.", f"$f(x) = {poly([a, b, c, e])}$. $f'({k})$ мәнін табыңыз."), v, [a * k ** 3 + b * k * k + c * k + e, v + e, 3 * a * k * k + 2 * b * k, a * k * k + b * k + c], f"$f'(x) = {poly([3 * a, 2 * b, c])}$, $f'({k}) = {v}$.")
@tpl("der_rule", 2)
def _(R):
    k, n = R.randint(2, 7), R.randint(2, 6); a = R.randint(2, 6)
    f, r, W, why = R.choice([(rf"x^{n} e^x", rf"x^{{{n - 1}}}e^x(x + {n})" if n > 2 else rf"xe^x(x + 2)", [rf"{n}x^{{{n - 1}}}e^x", rf"x^{n}e^x + {n}x^{n}", rf"{n}x^{{{n - 1}}}e^x - x^{n}e^x"], r"(uv)' = u'v + uv'"), (rf"\sin {a}x", rf"{a}\cos {a}x", [rf"\cos {a}x", rf"-{a}\cos {a}x", rf"{a}\sin {a}x"], r"(f(kx))' = k f'(kx)"), (rf"\cos {a}x", rf"-{a}\sin {a}x", [rf"{a}\sin {a}x", rf"-\sin {a}x", rf"{a}\cos {a}x"], r"(f(kx))' = k f'(kx)"), (rf"e^{{{a}x}}", rf"{a}e^{{{a}x}}", [rf"e^{{{a}x}}", rf"{a}xe^{{{a}x - 1}}", rf"\frac{{1}}{{{a}}}e^{{{a}x}}"], r"(f(kx))' = k f'(kx)"), (rf"x^{n}\ln x", rf"x^{{{n - 1}}}({n}\ln x + 1)" if n > 2 else r"x(2\ln x + 1)", [rf"{n}x^{{{n - 1}}}\ln x", rf"{n}x^{{{n - 2}}}" if n > 2 else "2", rf"x^{{{n - 1}}}({n}\ln x - 1)"], r"(uv)' = u'v + uv'"), (rf"({a}x + {k})^{n}", rf"{n * a}({a}x + {k})^{{{n - 1}}}" if n > 2 else rf"{2 * a}({a}x + {k})", [rf"{n}({a}x + {k})^{{{n - 1}}}" if n > 2 else rf"2({a}x + {k})", rf"{n * a}({a}x + {k})^{n}", rf"{a}({a}x + {k})^{{{n - 1}}}"], r"(u^n)' = nu^{n-1}u'"), (rf"\frac{{x}}{{x + {k}}}", rf"\frac{{{k}}}{{(x + {k})^2}}", [rf"\frac{{1}}{{(x + {k})^2}}", rf"-\frac{{{k}}}{{(x + {k})^2}}", rf"\frac{{x}}{{(x + {k})^2}}"], r"\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}"), (rf"{k}\sqrt{{x}}", rf"\frac{{{k}}}{{2\sqrt{{x}}}}", [rf"\frac{{{k}}}{{\sqrt{{x}}}}", rf"{k}\sqrt{{x}}", rf"\frac{{{2 * k}}}{{\sqrt{{x}}}}"], r"(\sqrt{x})' = \frac{1}{2\sqrt{x}}"), (rf"\tan {a}x", rf"\frac{{{a}}}{{\cos^2 {a}x}}", [rf"\frac{{1}}{{\cos^2 {a}x}}", rf"-\frac{{{a}}}{{\sin^2 {a}x}}", rf"{a}\cot {a}x"], r"(\tan x)' = \frac{1}{\cos^2 x}")])
    return mc(L(f"What is the derivative of $y = {f}$?", f"Найдите производную функции $y = {f}$.", f"$y = {f}$ функциясының туындысын табыңыз."), f"${r}$", [f"${x}$" for x in W], f"${why}$: $y' = {r}$.")
@tpl("tan_slope", 1)
def _(R):
    a, b, c = nz(R, -4, 5), nz(R, -8, 8), nz(R, -9, 9); x = nz(R, -3, 4); m = 2 * a * x + b; y = a * x * x + b * x + c; w = R.random() < 0.5
    if w: return mc(L(f"What is the slope of the tangent to $y = {poly([a, b, c])}$ at $x = {x}$?", f"Найдите угловой коэффициент касательной к графику $y = {poly([a, b, c])}$ в точке $x_0 = {x}$.", f"$y = {poly([a, b, c])}$ графигіне $x_0 = {x}$ нүктесінде жүргізілген жанаманың бұрыштық коэффициентін табыңыз."), m, [y, 2 * a * x, a * x + b, -m], f"$y' = {poly([2 * a, b])}$, $y'({x}) = {m}$.")
    if m == 0: return None
    ln = lambda p, q: f"$y = {poly([p, q])}$"
    return mc(L(f"What is the equation of the tangent to $y = {poly([a, b, c])}$ at $x = {x}$?", f"Запишите уравнение касательной к графику $y = {poly([a, b, c])}$ в точке $x_0 = {x}$.", f"$y = {poly([a, b, c])}$ графигіне $x_0 = {x}$ нүктесінде жүргізілген жанаманың теңдеуін жазыңыз."), ln(m, y - m * x), [ln(m, y), ln(m, m * x - y if m * x != y else 1), ln(-m, y + m * x), ln(y, m) if y else ln(m, y - m * x + 1)], f"$y({x}) = {y}$, $y'({x}) = {m}$, $y = {m}(x {sg(-x)}) {sg(y)}$.")
@tpl("extrema", 2)
def _(R):
    p = R.randint(-4, 3); q = p + R.randint(1, 5); a = 1; w = R.random() < 0.5
    # f' = 3(x-p)(x-q) -> f = x^3 - 3(p+q)/2 x^2 + 3pq x + e
    if (p + q) % 2: 
        k = 2
    else: k = 1
    c = [k, -3 * k * (p + q) // 2, 3 * k * p * q, R.randint(-9, 9)]; f = lambda x: sum(u * x ** (3 - i) for i, u in enumerate(c)); r = p if w else q
    return mc(L(f"At which value of $x$ does $f(x) = {poly(c)}$ have a local {'maximum' if w else 'minimum'}?", f"Найдите точку {'максимума' if w else 'минимума'} функции $f(x) = {poly(c)}$.", f"$f(x) = {poly(c)}$ функциясының {'максимум' if w else 'минимум'} нүктесін табыңыз."), r, [q if w else p, -r, f(r), r + 1], f"$f'(x) = {poly([3 * c[0], 2 * c[1], c[2]])} = {'' if 3 * k == 1 else 3 * k}(x {sg(-p)})(x {sg(-q)})$".replace("(x + 0)", "x").replace("(x - 0)", "x") + ". " + L(f"At $x = {r}$ the derivative changes from {'plus to minus' if w else 'minus to plus'}.", f"При $x = {r}$ производная меняет знак с {'плюса на минус' if w else 'минуса на плюс'}.", f"$x = {r}$ болғанда туынды таңбасын {'плюстен минуске' if w else 'минустен плюске'} өзгертеді."))
@tpl("maxseg", 3)
def _(R):
    p = R.choice([1, 2, 3]); c = R.randint(-9, 9); lo, hi = R.choice([(-3, 2), (-2, 3), (0, 3), (-1, 4), (-4, 1), (0, 4), (-3, 3)]); f = lambda x: x ** 3 - 3 * p * p * x + c; xs = [lo, hi] + [x for x in (-p, p) if lo <= x <= hi]; w = R.random() < 0.5; v = (max if w else min)(map(f, xs))
    return mc(L(f"What is the {'greatest' if w else 'least'} value of $f(x) = {poly([1, 0, -3 * p * p, c])}$ on $[{lo}, {hi}]$?", f"Найдите {'наибольшее' if w else 'наименьшее'} значение функции $f(x) = {poly([1, 0, -3 * p * p, c])}$ на отрезке $[{lo}§{hi}]$.", f"$f(x) = {poly([1, 0, -3 * p * p, c])}$ функциясының $[{lo}§{hi}]$ кесіндісіндегі ең {'үлкен' if w else 'кіші'} мәнін табыңыз."), v, [f(x) for x in xs if f(x) != v] + [f(p), f(-p), c], f"$f'(x) = {poly([3, 0, -3 * p * p])}$. " + ", ".join(f"$f({x}) = {f(x)}$" for x in sorted(set(xs))) + ".")
@tpl("motion_der", 2)
def _(R):
    a, b, c = R.randint(1, 4), R.randint(1, 9), R.randint(0, 12); t = R.randint(1, 5); w = R.choice(["v", "a", "stop"])
    if w == "stop":
        k = R.randint(2, 8); return mc(L(f"A body moves along a line by $s(t) = {poly([-a, 2 * a * k, c], 't')}$ (meters, seconds). After how many seconds does it stop?", f"Тело движется по закону $s(t) = {poly([-a, 2 * a * k, c], 't')}$ (м, с). Через сколько секунд оно остановится?", f"Дене $s(t) = {poly([-a, 2 * a * k, c], 't')}$ заңы бойынша қозғалады (м, с). Ол неше секундтан кейін тоқтайды?"), k, [2 * k, a * k * k + c, 2 * a * k if 2 * a * k != 2 * k else k + 1, k + 2], f"$v(t) = s'(t) = {poly([-2 * a, 2 * a * k], 't')} = 0$, $t = {k}$.", pos=1)
    v, ac = 3 * a * t * t + b, 6 * a * t
    return mc(L(f"A body moves by $s(t) = {poly([a, 0, b, c], 't')}$ (meters, seconds). What is its {'velocity' if w == 'v' else 'acceleration'} at $t = {t}$?", f"Тело движется по закону $s(t) = {poly([a, 0, b, c], 't')}$ (м, с). Найдите {'скорость' if w == 'v' else 'ускорение'} при $t = {t}$.", f"Дене $s(t) = {poly([a, 0, b, c], 't')}$ заңы бойынша қозғалады (м, с). $t = {t}$ болғандағы {'жылдамдығын' if w == 'v' else 'үдеуін'} табыңыз."), v if w == "v" else ac, [ac if w == "v" else v, a * t ** 3 + b * t + c, 3 * a * t * t if w == "v" else 6 * a, v + c], (f"$v = s'(t) = {poly([3 * a, 0, b], 't')}$, $v({t}) = {v}$." if w == "v" else f"$a = s''(t) = {6 * a}t$, $a({t}) = {ac}$."), unit=L(" m/s", " м/с", " м/с") if w == "v" else L(" m/s²", " м/с²", " м/с²"))
@tpl("antider", 1)
def _(R):
    a, b, c = R.randint(1, 5) * 3, R.randint(-4, 4) * 2, nz(R, -7, 7); p = lambda *k: f"${poly(k)} + C$"
    return mc(L(f"What is the general antiderivative of $f(x) = {poly([a, b, c])}$?", f"Найдите общий вид первообразных функции $f(x) = {poly([a, b, c])}$.", f"$f(x) = {poly([a, b, c])}$ функциясының алғашқы функцияларының жалпы түрін табыңыз."), p(a // 3, b // 2, c, 0), [p(2 * a, b) if b else p(2 * a, 1), p(a, b, c, 0), p(a // 3, b // 2, c), p(a // 3, b // 2, -c, 0)], rf"$\int x^n dx = \frac{{x^{{n+1}}}}{{n+1}} + C$.")
@tpl("antipoint", 2)
def _(R):
    a, b = R.randint(1, 4) * 2, nz(R, -6, 6); x, y = nz(R, -3, 3), R.randint(-9, 12); C = y - a // 2 * x * x - b * x
    return mc(L(f"$F$ is an antiderivative of $f(x) = {poly([a, b])}$ and $F({x}) = {y}$. What is $F(0)$?", f"$F$ первообразная функции $f(x) = {poly([a, b])}$, $F({x}) = {y}$. Найдите $F(0)$.", f"$F$ функциясы $f(x) = {poly([a, b])}$ функциясының алғашқы функциясы, $F({x}) = {y}$. $F(0)$ мәнін табыңыз."), C, [y, -C if C else 1, b, y + a // 2 * x * x + b * x], f"$F(x) = {poly([a // 2, b, 0])} + C$, $C = {y} - {pr(a // 2 * x * x + b * x)} = {C}$.")
@tpl("defint", 2)
def _(R):
    a, b, c = R.randint(0, 3) * 3, nz(R, -3, 4) * 2, nz(R, -5, 6); lo = R.randint(-2, 2); hi = lo + R.randint(1, 3); A = lambda x: a // 3 * x ** 3 + b // 2 * x * x + c * x; v = A(hi) - A(lo); f = lambda x: a * x * x + b * x + c
    return mc(CALC(rf"\int_{{{lo}}}^{{{hi}}} ({poly([a, b, c])})\,dx"), v, [f(hi) - f(lo), A(hi), A(hi) + A(lo), -v if v else 1], f"$F(x) = {poly([a // 3, b // 2, c, 0])}$, $F({hi}) - F({lo}) = {A(hi)} - {pr(A(lo))} = {v}$.")
@tpl("area_par", 3)
def _(R):
    p = R.randint(-3, 2); q = p + R.randint(1, 4); m = nz(R, -3, 3); k = R.randint(-3, 3); w = R.random() < 0.5; s = F((q - p) ** 3, 6)
    if w: return mc(L(f"What is the area of the region between $y = {poly([-1, p + q, -p * q])}$ and the $x$-axis?", f"Найдите площадь фигуры, ограниченной линией $y = {poly([-1, p + q, -p * q])}$ и осью $Ox$.", f"$y = {poly([-1, p + q, -p * q])}$ сызығымен және $Ox$ осімен шектелген фигураның ауданын табыңыз."), s, [2 * s, s / 2, F((q - p) ** 2, 2), F((q - p) ** 3, 3) if 2 * s != F((q - p) ** 3, 3) else s + 1], rf"$\int_{{{p}}}^{{{q}}} ({poly([-1, p + q, -p * q])})\,dx = {fr(s)}$.", pos=1)
    return mc(L(f"What is the area of the region between $y = {poly([1, 0, 0])}$ and $y = {poly([p + q, -p * q])}$?", f"Найдите площадь фигуры, ограниченной линиями $y = x^2$ и $y = {poly([p + q, -p * q])}$.", f"$y = x^2$ және $y = {poly([p + q, -p * q])}$ сызықтарымен шектелген фигураның ауданын табыңыз."), s, [2 * s, s / 2, F((q - p) ** 2, 2), s + F(1, 2)], f"$x^2 = {poly([p + q, -p * q])}$: $x = {p}$, $x = {q}$. " + rf"$\int_{{{p}}}^{{{q}}} ({poly([-1, p + q, -p * q])})\,dx = {fr(s)}$.", pos=1)
@tpl("inttrig", 2)
def _(R):
    k = R.choice([1, 2, 3, 4]); c = R.randint(1, 9); kx = "x" if k == 1 else f"{k}x"
    q = R.choice([(rf"\int_0^{{\frac{{\pi}}{{{2 * k}}}}} {co(c * k, '')}\cos {kx}\,dx", c, [c * k, 0, -c, 2 * c], rf"\left. {co(c, '')}\sin {kx} \right|_0^{{\frac{{\pi}}{{{2 * k}}}}} = {c} - 0"),
        (rf"\int_0^{{\frac{{\pi}}{{{k}}}}} {co(c * k, '')}\sin {kx}\,dx" if k > 1 else rf"\int_0^{{\pi}} {co(c, '')}\sin x\,dx", 2 * c, [0, c, -2 * c, 2 * c * k], rf"\left. -{co(c, '')}\cos {kx} \right|_0^{{{chr(92)}frac{{\pi}}{{{k}}}}} = {c} - (-{c})" if k > 1 else rf"\left. -{co(c, '')}\cos x \right|_0^{{\pi}} = {c} - (-{c})"),
        (rf"\int_1^{{e^{{{k}}}}} \frac{{{c}}}{{x}}\,dx", c * k, [c * k * 2, 0, c * k + 1, c + k], rf"\left. {co(c, '')}\ln x \right|_1^{{e^{{{k}}}}} = {c * k} - 0"),
        (rf"\int_0^{{\ln {k + 1}}} {co(c, '')}e^x\,dx", c * k, [c * (k + 1), c, c * (k + 2), k], rf"\left. {co(c, '')}e^x \right|_0^{{\ln {k + 1}}} = {c * (k + 1)} - {c}")])
    return mc(CALC(q[0]), q[1], q[2], L("By the Newton–Leibniz formula", "По формуле Ньютона–Лейбница", "Ньютон–Лейбниц формуласы бойынша") + f": ${q[3]} = {q[1]}$.")
