"""Expressions, quadratics, nonlinear functions, powers, logarithms."""
from .core import *
from .algebra import SOLVE, nz, SYS
from math import gcd, isqrt, comb

EQUIV = lambda e: L(f"Which expression is equivalent to ${e}$?", f"Преобразуйте выражение: ${e}$", f"Өрнекті түрлендіріңіз: ${e}$")
SIMP = lambda e: L(f"Which expression is equivalent to ${e}$?", f"Упростите выражение: ${e}$", f"Өрнекті ықшамдаңыз: ${e}$")
CALC = lambda e: L(f"What is the value of ${e}$?", f"Вычислите: ${e}$", f"Есептеңіз: ${e}$")
def lf(a, b, v="x"): return f"({poly([a, b], v)})"

@tpl("expand", 1)
def _(R):
    a, c = R.choice([1, 1, 2, 3]), R.choice([1, 1, 2, 4]); b, e = nz(R, -8, 8), nz(R, -8, 8); p = lambda *c: f"${poly(c)}$"
    return mc(EQUIV(lf(a, b) + lf(c, e)), p(a * c, a * e + b * c, b * e), [p(a * c, a * e - b * c, b * e), p(a * c, a * e + b * c, -b * e), p(a * c, 0, b * e), p(a * c, b + e, b * e), p(a * c, -(a * e + b * c), b * e)],
        L("Multiply each term by each term", "Умножим каждый член на каждый", "Әр мүшені әр мүшеге көбейтеміз") + f": ${poly([a * c, a * e, 0])} {sg(b * c)}x {sg(b * e)} = {poly([a * c, a * e + b * c, b * e])}$.")
@tpl("sqbin", 1)
def _(R):
    a, b = R.randint(1, 6), nz(R, -9, 9); p = lambda *c: f"${poly(c)}$"
    return mc(EQUIV(lf(a, b) + "^2"), p(a * a, 2 * a * b, b * b), [p(a * a, 0, b * b), p(a * a, a * b, b * b), p(a * a, -2 * a * b, b * b), p(a * a, 2 * a * b, -b * b)],
        f"$(u + v)^2 = u^2 + 2uv + v^2$: ${poly([a * a, 0, 0])} {sg(2 * a * b)}x + {b * b}$.")
@tpl("polysub", 1)
def _(R):
    A = [R.randint(2, 9), nz(R, -9, 9), nz(R, -12, 12)]; B = [R.randint(1, 8), nz(R, -9, 9), nz(R, -12, 12)]; D = [a - b for a, b in zip(A, B)]
    if D[0] == 0: return None
    p = lambda c: f"${poly(c)}$"
    return mc(SIMP(f"({poly(A)}) - ({poly(B)})"), p(D), [p([D[0], A[1] + B[1], A[2] + B[2]]), p([D[0], D[1], A[2] + B[2]]), p([A[0] + B[0], D[1], D[2]]), p([D[0], A[1] + B[1], D[2]])],
        L("The minus sign changes every sign in the second bracket", "Минус перед скобкой меняет все знаки внутри неё", "Жақша алдындағы минус ішіндегі барлық таңбаны өзгертеді") + f": ${poly(A)} {'-' if B[0] > 0 else '+'} {poly([abs(B[0]), 0, 0])} {sg(-B[1])}x {sg(-B[2])} = {poly(D)}$.")
@tpl("factor", 1)
def _(R):
    a, b = nz(R, -9, 9), nz(R, -9, 9)
    if a == -b or a == b: return None
    t = lambda p, q: f"${lf(1, p)}{lf(1, q)}$"; a, b = sorted((a, b), reverse=True)
    return mc(L(f"Which expression is a factored form of ${poly([1, a + b, a * b])}$?", f"Разложите на множители: ${poly([1, a + b, a * b])}$", f"Көбейткіштерге жіктеңіз: ${poly([1, a + b, a * b])}$"), t(a, b), [t(-a, -b) if a + b else t(a + 1, b - 1), t(a, -b), t(-a, b), t(1, a * b)],
        L("We need two numbers with the product", "Нужны два числа с произведением", "Екі сан керек, көбейтіндісі") + f" ${a * b}$ " + L("and the sum", "и суммой", "және қосындысы") + f" ${a + b}$: ${a}$ " + L("and", "и", "және") + f" ${b}$.")
@tpl("factor2", 2)
def _(R):
    a = R.choice([2, 3, 4, 5]); b, c = nz(R, -7, 7), nz(R, -6, 6)
    if gcd(a, b) > 1 or a * c + b == 0: return None
    full = poly([a, a * c + b, b * c]); t = lambda p, q: f"${poly([p, q])}$"; opts = [(a, -b), (1, -c), (a, c), (1, b), (a, -c)]
    wrong = [t(p, q) for p, q in opts if a * F(-q, p) ** 2 + (a * c + b) * F(-q, p) + b * c != 0]
    return mc(L(f"Which of the following is a factor of ${full}$?", f"На какой двучлен делится ${full}$?", f"${full}$ өрнегі қай екімүшеге бөлінеді?"), t(a, b), wrong, f"${full} = {lf(a, b)}{lf(1, c)}$.")
@tpl("powers", 1)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); k, m = R.randint(2, 6), R.randint(2, 4); c = R.randint(1, 5); x = lambda p: f"${k}x^{{{p}}}$" if p != 1 else f"${k}x$"
    r = a + b - c
    if r < 2: return None
    return mc(SIMP(rf"\frac{{{k * m}x^{{{a}}} \cdot x^{{{b}}}}}{{{m}x^{{{c}}}}}"), x(r), [x(a * b - c), x(a + b + c), f"${k * m - m}x^{{{r}}}$", x(abs(a - b) + c)],
        L("Add exponents when multiplying, subtract when dividing", "При умножении показатели складываются, при делении вычитаются", "Көбейткенде дәреже көрсеткіштері қосылады, бөлгенде азайтылады") + f": ${a} + {b} - {c} = {r}$, ${k * m} : {m} = {k}$.")
@tpl("powpow", 2)
def _(R):
    k = R.randint(2, 4); a, b = R.randint(2, 5), R.randint(1, 4); n = R.choice([2, 3]); m = lambda c, p, q: f"${c}x^{{{p}}}y^{{{q}}}$"
    return mc(SIMP(f"({k}x^{{{a}}}y^{{{b}}})^{n}".replace("^{1}", "")), m(k ** n, a * n, b * n), [m(k * n, a * n, b * n), m(k, a * n, b * n), m(k ** n, a + n, b + n), m(k * n, a + n, b + n)],
        L("Raise every factor to the power", "Возводим в степень каждый множитель", "Әр көбейткішті дәрежеге шығарамыз") + f": ${k}^{n} = {k ** n}$, $x^{{{a} \\cdot {n}}} = x^{{{a * n}}}$, $y^{{{b} \\cdot {n}}} = y^{{{b * n}}}$.")
@tpl("ratexp", 2)
def _(R):
    b = R.choice([2, 3, 4, 5]); n, m = R.choice([(3, 2), (2, 3), (3, 4), (2, 5), (4, 3), (3, 1), (2, 1), (4, 1), (5, 2), (4, 5), (5, 3)]); base = b ** n
    if base > 1100 or b ** m > 1100: return None
    neg = R.random() < 0.35; r = F(1, b ** m) if neg else F(b ** m)
    e = rf"{base}^{{{'-' if neg else ''}\frac{{{m}}}{{{n}}}}}"
    return mc(CALC(e), r, [-r if neg else F(base * m, n), 1 / r, F(base, n) if m == 1 else b ** (m + 1), b * m], rf"${base} = {b}^{n}$, ${base}^{{\frac{{{m}}}{{{n}}}}} = {b}^{m} = {b ** m}$." + ((" " + L("A negative exponent gives the reciprocal", "Отрицательный показатель даёт обратное число", "Теріс көрсеткіш кері санды береді") + f": ${fr(r)}$.") if neg else ""))
@tpl("radsum", 2)
def _(R):
    r = R.choice([2, 3, 5, 6, 7]); a, b, c = R.randint(2, 6), R.randint(1, 5), R.randint(1, 4)
    v = a + b - c
    if v < 2 or len({a, b, c}) < 3: return None
    t = lambda n: rf"\sqrt{{{n * n * r}}}"; s = lambda n: rf"${'' if n == 1 else n}\sqrt{{{r}}}$"
    return mc(CALC(f"{t(a)} + {t(b)} - {t(c)}"), s(v), [s(a + b + c), rf"$\sqrt{{{(a * a + b * b - c * c) * r}}}$" if a * a + b * b > c * c else None, s(v + 1), s(v - 1), s(a * b)],
        L("Take out the square factors", "Вынесем множители из-под корня", "Көбейткіштерді түбір астынан шығарамыз") + f": ${sq(a * a * r)} + {sq(b * b * r)} - {sq(c * c * r)} = {sq(v * v * r)}$.")
@tpl("radrat", 2)
def _(R):
    r = R.choice([2, 3, 5, 6, 7, 10]); k = R.randint(2, 8); n = k * r
    return mc(SIMP(rf"\frac{{{n}}}{{\sqrt{{{r}}}}}"), rf"${k}\sqrt{{{r}}}$", [rf"$\sqrt{{{r}}}$", rf"${n}\sqrt{{{r}}}$", rf"${k}$", rf"$\frac{{\sqrt{{{r}}}}}{{{k}}}$"],
        L("Multiply the top and bottom by", "Умножим числитель и знаменатель на", "Алымы мен бөлімін мынаған көбейтеміз:") + rf" $\sqrt{{{r}}}$: $\frac{{{n}\sqrt{{{r}}}}}{{{r}}} = {k}\sqrt{{{r}}}$.")
@tpl("ratsimp", 3)
def _(R):
    a, b, c = nz(R, -7, 7), nz(R, -7, 7), nz(R, -7, 7)
    if len({a, b, c}) < 3 or a == -b or a == -c: return None
    f = lambda p, q: rf"$\frac{{{poly([1, p])}}}{{{poly([1, q])}}}$"
    return mc(L(rf"Which expression is equivalent to $\frac{{{poly([1, a + b, a * b])}}}{{{poly([1, a + c, a * c])}}}$ where the denominator is not 0?", rf"Сократите дробь: $\frac{{{poly([1, a + b, a * b])}}}{{{poly([1, a + c, a * c])}}}$", rf"Бөлшекті қысқартыңыз: $\frac{{{poly([1, a + b, a * b])}}}{{{poly([1, a + c, a * c])}}}$"), f(b, c), [f(a, c), f(-b, -c), f(c, b), f(a + b, a + c)],
        rf"$\frac{{{lf(1, a)}{lf(1, b)}}}{{{lf(1, a)}{lf(1, c)}}} = \frac{{{poly([1, b])}}}{{{poly([1, c])}}}$.")
@tpl("fracadd", 3)
def _(R):
    a, b = R.randint(1, 7), R.randint(1, 7); p, q = nz(R, -6, 6), nz(R, -6, 6)
    if p == q or a + b == 0: return None
    den = rf"{lf(1, p)}{lf(1, q)}"; g = lambda *c: rf"$\frac{{{poly(c)}}}{{{den}}}$"
    return mc(L(rf"Which expression is equivalent to $\frac{{{a}}}{{{poly([1, p])}}} + \frac{{{b}}}{{{poly([1, q])}}}$?", rf"Сложите дроби: $\frac{{{a}}}{{{poly([1, p])}}} + \frac{{{b}}}{{{poly([1, q])}}}$", rf"Бөлшектерді қосыңыз: $\frac{{{a}}}{{{poly([1, p])}}} + \frac{{{b}}}{{{poly([1, q])}}}$"),
        g(a + b, a * q + b * p), [rf"$\frac{{{a + b}}}{{{poly([2, p + q])}}}$", g(a + b, a * p + b * q), rf"$\frac{{{a + b}}}{{{den}}}$", g(a + b, p + q)],
        L("Bring to a common denominator", "Приведём к общему знаменателю", "Ортақ бөлімге келтіреміз") + rf": ${a}{lf(1, q)} + {b}{lf(1, p)} = {poly([a + b, a * q + b * p])}$.")
@tpl("ident", 3)
def _(R):
    a, b = R.randint(2, 6), nz(R, -7, 7); c, e = R.randint(1, 5), nz(R, -8, 8); A, B, C = a * c, a * e + b * c, b * e
    return mc(L(f"The equation $(ax {sg(b)})({poly([c, e])}) = {poly([A, B, C])}$ is true for all values of $x$, where $a$ is a constant. What is the value of $a$?", f"Равенство $(ax {sg(b)})({poly([c, e])}) = {poly([A, B, C])}$ верно при всех $x$. Найдите $a$.", f"$(ax {sg(b)})({poly([c, e])}) = {poly([A, B, C])}$ теңдігі барлық $x$ үшін дұрыс. $a$-ны табыңыз."),
        a, [A, A - c, c, a + 1], L("Compare the coefficients of $x^2$", "Сравним коэффициенты при $x^2$", "$x^2$ коэффициенттерін салыстырамыз") + f": ${co(c, 'a')} = {A}$, $a = {a}$. " + L("Check the $x$ term", "Проверка по члену с $x$", "$x$ мүшесі бойынша тексеру") + f": ${a} \\cdot {pr(e)} + {pr(b)} \\cdot {c} = {B}$.", pos=1)
@tpl("complsq", 3)
def _(R):
    h, k = nz(R, -7, 7), nz(R, -15, 15); v = lambda p, q: f"$(x {sg(p)})^2 {sg(q)}$"; c = h * h + k
    return mc(L(f"Which expression is equivalent to ${poly([1, 2 * h, c])}$?", f"Выделите полный квадрат: ${poly([1, 2 * h, c])}$", f"Толық квадратты бөліп алыңыз: ${poly([1, 2 * h, c])}$"), v(h, k), [v(h, c), v(2 * h, k), v(-h, k), v(h, c + h * h)],
        L("Half of", "Половина от", "Мына санның жартысы:") + f" ${2 * h}$: ${h}$. $(x {sg(h)})^2 = {poly([1, 2 * h, h * h])}$, ${c} - {h * h} = {k}$.")
@tpl("diffsq", 2)
def _(R):
    a = R.randint(2, 9); b = R.randint(2, 9); t = R.randint(1, 9)
    return mc(L(f"If $x - y = {a}$ and $x + y = {b + a}$, what is the value of $x^2 - y^2$?", f"Известно, что $x - y = {a}$ и $x + y = {b + a}$. Найдите $x^2 - y^2$.", f"$x - y = {a}$ және $x + y = {b + a}$ екені белгілі. $x^2 - y^2$ мәнін табыңыз."), a * (a + b), [a * a + (a + b) ** 2, 2 * a + b, (a + b) ** 2 - a * a], f"$x^2 - y^2 = (x - y)(x + y) = {a} \\cdot {a + b} = {a * (a + b)}$.", pos=1)

# ---- quadratics ----
def roots(p, q): return f"${p}$§${q}$"
AND = L(" and ", " и ", " және ")
def two(p, q): p, q = sorted((F(p), F(q))); return L(f"${fr(p)}$") + AND + f"${fr(q)}$"
@tpl("quadroots", 1)
def _(R):
    p, q = nz(R, -9, 9), nz(R, -9, 9)
    if p == q or p == -q: return None
    return mc(L(f"What are the solutions to the equation ${poly([1, -(p + q), p * q])} = 0$?", f"Решите уравнение: ${poly([1, -(p + q), p * q])} = 0$", f"Теңдеуді шешіңіз: ${poly([1, -(p + q), p * q])} = 0$"), two(p, q), [two(-p, -q), two(p, -q), two(-p, q), two(p + q, p * q)],
        f"$(x {sg(-p)})(x {sg(-q)}) = 0$. " + L("A product is 0 when one of the factors is 0.", "Произведение равно 0, когда один из множителей равен 0.", "Көбейткіштердің бірі 0-ге тең болса, көбейтінді 0-ге тең."))
@tpl("quada", 2)
def _(R):
    a = R.choice([2, 3, 5]); p = nz(R, -7, 7); q = nz(R, -5, 5)
    if gcd(a, p) > 1: return None
    r1, r2 = F(p, a), F(q); c = [a, -(p + a * q), p * q]
    if c[1] == 0: return None
    return mc(L(f"What are the solutions to ${poly(c)} = 0$?", f"Решите уравнение: ${poly(c)} = 0$", f"Теңдеуді шешіңіз: ${poly(c)} = 0$"), two(r1, r2), [two(-r1, -r2), two(p, q), two(r1, -r2), two(1 / r1, r2)],
        f"$D = {pr(c[1])}^2 - 4 \\cdot {a} \\cdot {pr(c[2])} = {c[1] ** 2 - 4 * a * c[2]}$, $x = \\frac{{{-c[1]} \\pm {isqrt(c[1] ** 2 - 4 * a * c[2])}}}{{{2 * a}}}$.")
@tpl("quadirr", 2)
def _(R):
    h = nz(R, -6, 6); m = R.choice([2, 3, 5, 6, 7, 8, 10, 11, 12, 13]); s = lambda p, q: rf"${p} \pm {sq(q)}$"
    return mc(L(f"What are the solutions to ${poly([1, -2 * h, h * h - m])} = 0$?", f"Решите уравнение: ${poly([1, -2 * h, h * h - m])} = 0$", f"Теңдеуді шешіңіз: ${poly([1, -2 * h, h * h - m])} = 0$"), s(h, m), [s(-h, m), s(h, 4 * m), s(2 * h, m), s(h, h * h + m)],
        L("Complete the square", "Выделим полный квадрат", "Толық квадратты бөлеміз") + f": $(x {sg(-h)})^2 = {m}$, $x = {h} \\pm {sq(m)}$.")
@tpl("vieta", 2)
def _(R):
    a = R.choice([1, 1, 2, 3, 4]); b, c = nz(R, -15, 15), nz(R, -20, -1); w = R.random() < 0.5; r = F(-b, a) if w else F(c, a)
    return mc(L(f"What is the {'sum' if w else 'product'} of the solutions to ${poly([a, b, c])} = 0$?", f"Найдите {'сумму' if w else 'произведение'} корней уравнения ${poly([a, b, c])} = 0$.", f"${poly([a, b, c])} = 0$ теңдеуі түбірлерінің {'қосындысын' if w else 'көбейтіндісін'} табыңыз."), r, [-r, F(c, a) if w else F(-b, a), F(b, a) if not w else F(-c, a), -b if w else c],
        L("By Vieta's formulas", "По теореме Виета", "Виет теоремасы бойынша") + rf": $x_1 + x_2 = -\frac{{b}}{{a}}$, $x_1x_2 = \frac{{c}}{{a}}$. ${'x_1 + x_2' if w else 'x_1x_2'} = {fr(r)}$.")
NUMSOL = [L("None", "Ни одного", "Шешімі жоқ"), L("Exactly one", "Ровно одно", "Дәл бір"), L("Exactly two", "Ровно два", "Дәл екі"), L("Infinitely many", "Бесконечно много", "Шексіз көп")]
@tpl("disc", 2)
def _(R):
    k = R.randint(0, 2); a = R.choice([1, 2, 3, 4]); b = R.choice([-12, -10, -8, -6, -4, 4, 6, 8, 10, 12])
    if k == 1:
        if b * b % (4 * a): return None
        c = b * b // (4 * a)
    else: c = nz(R, -9, 30)
    D = b * b - 4 * a * c
    if (D > 0) - (D < 0) + 1 != k and not (k == 1 and D == 0): return None
    if (k == 2 and D <= 0) or (k == 0 and D >= 0): return None
    return mc(L(f"How many real solutions does ${poly([a, b, c])} = 0$ have?", f"Сколько действительных корней имеет уравнение ${poly([a, b, c])} = 0$?", f"${poly([a, b, c])} = 0$ теңдеуінің неше нақты түбірі бар?"), NUMSOL[k], [x for i, x in enumerate(NUMSOL) if i != k],
        f"$D = b^2 - 4ac = {b * b} - {4 * a * c if c > 0 else f'({4 * a * c})'} = {D}$. " + [L("It is negative: no real solutions.", "Он отрицателен: действительных корней нет.", "Ол теріс: нақты түбір жоқ."), L("It is 0: one solution.", "Он равен 0: один корень.", "Ол 0-ге тең: бір түбір."), L("It is positive: two solutions.", "Он положителен: два корня.", "Ол оң: екі түбір.")][k], keep=1)
@tpl("discpar", 3)
def _(R):
    a = R.choice([1, 2, 3, 4]); m = R.randint(1, 6); b = 2 * a * m * R.choice([1, -1]); c = a * m * m
    return mc(L(f"For what value of $c$ does the equation ${poly([a, b, 0])} + c = 0$ have exactly one real solution?", f"При каком $c$ уравнение ${poly([a, b, 0])} + c = 0$ имеет ровно один корень?", f"$c$-ның қандай мәнінде ${poly([a, b, 0])} + c = 0$ теңдеуінің дәл бір түбірі бар?"), c, [c * 4, F(b * b, 2 * a), b * b, m], L("The discriminant must be 0", "Дискриминант должен равняться 0", "Дискриминант 0-ге тең болуы керек") + f": ${b * b} - {4 * a}c = 0$, $c = {c}$.", pos=1)
@tpl("linquad", 3)
def _(R):
    p, q = nz(R, -5, 6), nz(R, -5, 6); m, b = nz(R, -4, 5), R.randint(-6, 6)
    if p == q: return None
    B, C = m - (p + q), b + p * q; pts = lambda u, v: f"${u}$", ; s = p + q
    return mc(L("The system has two solutions $(x§y)$. What is the sum of their $x$-coordinates?" + SYS(f"y = {poly([1, B, C])}", f"y = {poly([m, b])}"), "Система имеет два решения. Найдите сумму значений $x$." + SYS(f"y = {poly([1, B, C])}", f"y = {poly([m, b])}"), "Жүйенің екі шешімі бар. $x$ мәндерінің қосындысын табыңыз." + SYS(f"y = {poly([1, B, C])}", f"y = {poly([m, b])}")),
        s, [-s if s else 1, p * q, -B, m * s + 2 * b], L("Set the right sides equal", "Приравняем правые части", "Оң жақтарын теңестіреміз") + f": ${poly([1, -s, p * q])} = 0$, $x = {min(p, q)}$ " + L("or", "или", "немесе") + f" $x = {max(p, q)}$, " + L("sum", "сумма", "қосындысы") + f" ${s}$.")
@tpl("radeq", 3)
def _(R):
    x = R.randint(3, 12); k = R.randint(1, x - 1); r = x - k; a = R.randint(1, 5); b = r * r - a * x
    # second root of x^2 - (2k + a)x + k^2 - b = 0
    o = 2 * k + a - x
    if b == 0 or o == x or o >= k: return None
    eq = rf"\sqrt{{{poly([a, b])}}} = x - {k}"
    return mc(L(f"What is the solution to the equation ${eq}$?", f"Решите уравнение: ${eq}$", f"Теңдеуді шешіңіз: ${eq}$"), x, [o, x + o, r, k], L("Square both sides", "Возведём обе части в квадрат", "Екі жағын квадраттаймыз") + f": ${poly([1, -(2 * k + a), k * k - b])} = 0$, $x = {x}$ " + L("or", "или", "немесе") + f" $x = {o}$. " + L(f"The root ${o}$ does not fit: it makes the right side negative.", f"Корень ${o}$ не подходит: правая часть становится отрицательной.", f"${o}$ түбірі сәйкес келмейді: оң жағы теріс болады."))
@tpl("abseq", 2)
def _(R):
    a = R.choice([1, 2, 3]); p, h = R.randint(1, 9), nz(R, -6, 6); c = a * p; b = -a * h
    return mc(L(f"What are the solutions to $|{poly([a, b])}| = {c}$?", f"Решите уравнение: $|{poly([a, b])}| = {c}$", f"Теңдеуді шешіңіз: $|{poly([a, b])}| = {c}$"), two(h - p, h + p), [two(-h - p, p - h), two(-(h + p), h + p) if h + p else two(0, p), two(h - c, h + c), two(0, h + p)],
        f"${poly([a, b])} = {c}$ " + L("or", "или", "немесе") + f" ${poly([a, b])} = {-c}$: $x = {h + p}$, $x = {h - p}$.")
@tpl("rateq", 3)
def _(R):
    x = nz(R, -6, 9); k = nz(R, -7, 7); n = R.randint(2, 9); m = R.choice([i for i in range(2, 10) if i != n])
    # m/(x+k) = n/(x+j)
    if x + k == 0: return None
    j = F(n * (x + k), m) - x
    if j.denominator > 1 or j == k or x + j == 0 or j == 0: return None
    j = int(j)
    return mc(L(rf"What value of $x$ satisfies $\frac{{{m}}}{{x {sg(k)}}} = \frac{{{n}}}{{x {sg(j)}}}$?", rf"Решите уравнение: $\frac{{{m}}}{{x {sg(k)}}} = \frac{{{n}}}{{x {sg(j)}}}$", rf"Теңдеуді шешіңіз: $\frac{{{m}}}{{x {sg(k)}}} = \frac{{{n}}}{{x {sg(j)}}}$"), x, [-x, -k, -j, n - m], L("Cross-multiply", "Перемножим крест-накрест", "Айқастыра көбейтеміз") + f": ${m}(x {sg(j)}) = {n}(x {sg(k)})$, ${co(m - n)} = {n * k - m * j}$, $x = {x}$. " + L("No denominator is 0.", "Знаменатели не равны 0.", "Бөлімдері 0-ге тең емес."))
@tpl("expeq", 1)
def _(R):
    b = R.choice([2, 3, 4, 5, 10]); x = nz(R, -3, 5); a = R.choice([1, 2, 3]); c = nz(R, -4, 5); p = a * x + c
    if not 1 <= p <= {2: 9, 3: 5, 4: 4, 5: 4, 10: 5}[b]: return None
    return mc(L(f"What value of $x$ satisfies ${b}^{{{poly([a, c])}}} = {b ** p}$?", f"Решите уравнение: ${b}^{{{poly([a, c])}}} = {b ** p}$", f"Теңдеуді шешіңіз: ${b}^{{{poly([a, c])}}} = {b ** p}$"), x, [p, F(p + c, a), -x, x + 1], f"${b ** p} = {b}^{{{p}}}$, ${poly([a, c])} = {p}$, $x = {x}$.")
@tpl("expeq2", 2)
def _(R):
    b = R.choice([2, 3, 5]); m, n = R.choice([(2, 3), (1, 2), (3, 2), (2, 1), (1, 3)]); x = nz(R, -4, 6); k = nz(R, -5, 5); r = F(m * (x + k), n) - x
    if r.denominator > 1 or m == n: return None
    r = int(r); l, q = b ** m, b ** n
    return mc(L(f"What value of $x$ satisfies ${l}^{{{poly([1, k])}}} = {q}^{{{poly([1, r])}}}$?", f"Решите уравнение: ${l}^{{{poly([1, k])}}} = {q}^{{{poly([1, r])}}}$", f"Теңдеуді шешіңіз: ${l}^{{{poly([1, k])}}} = {q}^{{{poly([1, r])}}}$"), x, [r - k, -x, x + k, x - 1],
        L("Write both sides as powers of", "Запишем обе части как степени числа", "Екі жағын да мына санның дәрежесі түрінде жазамыз:") + f" {b}: ${m}(x {sg(k)}) = {n}(x {sg(r)})$".replace("1(", "(") + f", $x = {x}$.")

# ---- nonlinear functions ----
@tpl("quadval", 1)
def _(R):
    a, b, c = nz(R, -3, 4), nz(R, -6, 6), nz(R, -9, 9); k = nz(R, -4, 5); v = a * k * k + b * k + c
    return mc(L(f"The function $f$ is defined by $f(x) = {poly([a, b, c])}$. What is $f({k})$?", f"Дана функция $f(x) = {poly([a, b, c])}$. Найдите $f({k})$.", f"$f(x) = {poly([a, b, c])}$ функциясы берілген. $f({k})$ мәнін табыңыз."), v, [-a * k * k + b * k + c, a * k * k - b * k + c, (a * k) ** 2 + b * k + c, a * 2 * k + b * k + c], f"$f({k}) = {fr(a)} \\cdot {pr(k)}^2 {sg(b)} \\cdot {pr(k)} {sg(c)} = {a * k * k} {sg(b * k)} {sg(c)} = {v}$.")
@tpl("zeros", 1)
def _(R):
    p, q = R.randint(1, 9), -R.randint(1, 9); a = R.choice([1, 2, 3])
    if p == -q: return None
    return mc(L(f"The graph of $y = {'' if a == 1 else a}(x - {p})(x + {-q})$ crosses the $x$-axis at which values of $x$?", f"В каких точках график $y = {'' if a == 1 else a}(x - {p})(x + {-q})$ пересекает ось $Ox$? Укажите значения $x$.", f"$y = {'' if a == 1 else a}(x - {p})(x + {-q})$ графигі $Ox$ осін қай нүктелерде қияды? $x$ мәндерін көрсетіңіз."), two(p, q), [two(-p, -q), two(p, -q), two(0, p), two(a * p, a * q) if a > 1 else two(-p, q)], f"$y = 0$: $x - {p} = 0$ " + L("or", "или", "немесе") + f" $x + {-q} = 0$.")
@tpl("vertex", 2)
def _(R):
    a = R.choice([1, 1, 2, -1, -2, 3]); h, k = nz(R, -6, 6), nz(R, -9, 9)
    return mc(L(f"What is the vertex of the parabola $y = {poly([a, -2 * a * h, a * h * h + k])}$?", f"Найдите вершину параболы $y = {poly([a, -2 * a * h, a * h * h + k])}$.", f"$y = {poly([a, -2 * a * h, a * h * h + k])}$ параболасының төбесін табыңыз."), f"${pt(h, k)}$", [f"${pt(-h, k)}$", f"${pt(h, -k)}$", f"${pt(2 * h, a * h * h + k)}$", f"${pt(k, h)}$"],
        rf"$x_0 = -\frac{{b}}{{2a}} = {h}$, $y_0 = f({h}) = {k}$.")
@tpl("quadmin", 2)
def _(R):
    a = R.choice([1, 2, 3, -1, -2, -3]); h, k = nz(R, -6, 6), R.randint(-15, 20); m = a > 0
    return mc(L(f"What is the {'minimum' if m else 'maximum'} value of $f(x) = {poly([a, -2 * a * h, a * h * h + k])}$?", f"Найдите {'наименьшее' if m else 'наибольшее'} значение функции $f(x) = {poly([a, -2 * a * h, a * h * h + k])}$.", f"$f(x) = {poly([a, -2 * a * h, a * h * h + k])}$ функциясының ең {'кіші' if m else 'үлкен'} мәнін табыңыз."), k, [h, a * h * h + k, -k if k else 1, k + a], rf"$x_0 = -\frac{{b}}{{2a}} = {h}$. $f({h}) = {k}$.")
@tpl("ballmax", 2)
def _(R):
    t = R.randint(1, 4); h0 = R.randint(1, 12); H = 5 * t * t + h0
    return mc(L(f"A ball is thrown upward. Its height in meters after $t$ seconds is $h(t) = -5t^2 + {10 * t}t + {h0}$. What is the greatest height of the ball?", f"Мяч бросили вверх. Его высота в метрах через $t$ секунд равна $h(t) = -5t^2 + {10 * t}t + {h0}$. Найдите наибольшую высоту.", f"Доп жоғары лақтырылды. $t$ секундтан кейінгі биіктігі метрмен $h(t) = -5t^2 + {10 * t}t + {h0}$. Доптың ең үлкен биіктігін табыңыз."), H, [t, h0, 10 * t + h0, 5 * t * t], rf"$t_0 = -\frac{{{10 * t}}}{{2 \cdot (-5)}} = {t}$, $h({t}) = -{5 * t * t} + {10 * t * t} + {h0} = {H}$.", unit=L(" m", " м", " м"))
@tpl("shift", 2)
def _(R):
    h, k = R.randint(1, 8), R.randint(1, 8); lr, ud = R.choice([1, -1]), R.choice([1, -1]); f = lambda p, q: f"$y = (x {sg(p)})^2 {sg(q)}$"
    return mc(L(f"The graph of $y = x^2$ is shifted {h} units to the {'right' if lr > 0 else 'left'} and {k} units {'up' if ud > 0 else 'down'}. What is the equation of the new graph?", f"График $y = x^2$ сдвинули на {h} {'вправо' if lr > 0 else 'влево'} и на {k} {'вверх' if ud > 0 else 'вниз'}. Какое уравнение у нового графика?", f"$y = x^2$ графигін {h} бірлікке {'оңға' if lr > 0 else 'солға'} және {k} бірлікке {'жоғары' if ud > 0 else 'төмен'} жылжытты. Жаңа графиктің теңдеуі қандай?"), f(-lr * h, ud * k), [f(lr * h, ud * k), f(-lr * h, -ud * k), f(ud * k, -lr * h), f(lr * h, -ud * k)],
        L("A shift to the right replaces $x$ with $x - h$. A shift up adds to $y$.", "Сдвиг вправо заменяет $x$ на $x - h$, сдвиг вверх прибавляет число ко всей функции.", "Оңға жылжыту $x$-ті $x - h$-қа ауыстырады, жоғары жылжыту функцияға сан қосады."))
@tpl("growth", 1)
def _(R):
    P = R.randint(2, 90) * 100; r = R.choice([2, 3, 4, 5, 6, 8, 12, 15, 20]); up = R.random() < 0.5; n = lambda b: f"$N(t) = {P}({dec(b)})^t$"; m = F(100 + (r if up else -r), 100)
    return mc(L(f"A town has {P} people, and the number {'grows' if up else 'falls'} by {r}% each year. Which function gives the number of people after $t$ years?", f"В городе {P} жителей, каждый год их число {'растёт' if up else 'уменьшается'} на {r}%. Какая функция задаёт число жителей через $t$ лет?", f"Қалада {P} тұрғын бар, олардың саны жыл сайын {r}%-ға {'өседі' if up else 'кемиді'}. $t$ жылдан кейінгі тұрғындар санын қай функция береді?"), n(m), [n(F(100 - (r if up else -r), 100)), n(F(r, 100)), f"$N(t) = {P} {'+' if up else '-'} {dec(F(r, 100))}t$", n(F(100 + 10 * (r if up else -r), 100)) if r < 10 else None],
        L("Each year the number is multiplied by", "Каждый год число умножается на", "Жыл сайын сан мынаған көбейтіледі:") + f" $1 {'+' if up else '-'} {dec(F(r, 100))} = {dec(m)}$.")
@tpl("halflife", 3)
def _(R):
    h = R.choice([2, 3, 4, 5, 6, 8, 10, 12]); n = R.randint(2, 5); left = R.choice([1, 2, 3, 5, 6, 10, 15]); A = left * 2 ** n
    return mc(L(f"The mass of a substance halves every {h} days. A sample has a mass of {A} grams. What is its mass, in grams, after {h * n} days?", f"Масса вещества уменьшается вдвое каждые {h} дней. Образец весит {A} г. Сколько граммов останется через {h * n} дней?", f"Заттың массасы әр {h} күн сайын екі есе азаяды. Үлгінің массасы {A} г. {h * n} күннен кейін неше грамм қалады?"), left, [left * 2, F(A, 2 * n), F(A, h), F(A, n)], rf"${h * n} : {h} = {n}$. ${A} \cdot \left(\frac{{1}}{{2}}\right)^{n} = {left}$.", pos=1)
@tpl("exptab", 2)
def _(R):
    a = R.choice([2, 3, 4, 5, 6, 7]); b = R.choice([2, 3, 4, F(1, 2)]); a = a * 8 if b == F(1, 2) else a; ys = [a * b ** i for i in range(4)]
    tab = "\n\n| $x$ | 0 | 1 | 2 | 3 |\n|---|---|---|---|---|\n| $f(x)$ | " + " | ".join(map(str, ys)) + " |\n\n"; g = lambda p, q: rf"$f(x) = {p} \cdot {fr(q) if F(q).denominator == 1 else chr(92) + 'left(' + fr(q) + chr(92) + 'right)'}^x$"
    return mc(L("Which function fits the table?" + tab, "Какая функция соответствует таблице?" + tab, "Кестеге қай функция сәйкес келеді?" + tab), g(a, b), [g(b if F(b).denominator == 1 else 2, a), g(a, b + 1), f"$f(x) = {a} {sg(ys[1] - ys[0])}x$", g(a, 1 / F(b))],
        L("Each value is multiplied by the same number", "Каждое значение умножается на одно и то же число", "Әр мән бірдей санға көбейтіледі") + f": ${fr(b)}$. $f(0) = {a}$.")
@tpl("compose", 2)
def _(R):
    a, b = nz(R, -4, 5), nz(R, -6, 6); c = nz(R, -5, 5); k = R.randint(-3, 4); g = k * k + c; v = a * g + b
    return mc(L(f"If $f(x) = {poly([a, b])}$ and $g(x) = {poly([1, 0, c])}$, what is $f(g({k}))$?", f"Даны функции $f(x) = {poly([a, b])}$ и $g(x) = {poly([1, 0, c])}$. Найдите $f(g({k}))$.", f"$f(x) = {poly([a, b])}$ және $g(x) = {poly([1, 0, c])}$ функциялары берілген. $f(g({k}))$ мәнін табыңыз."), v, [(a * k + b) ** 2 + c, g * (a * k + b), g + a * k + b, a * g - b], f"$g({k}) = {g}$, $f({g}) = {v}$.")
@tpl("remainder", 3)
def _(R):
    c = [R.randint(1, 3), nz(R, -5, 5), nz(R, -6, 6), nz(R, -9, 9)]; k = nz(R, -3, 3); v = sum(q * k ** (3 - i) for i, q in enumerate(c)); w = sum(q * (-k) ** (3 - i) for i, q in enumerate(c))
    return mc(L(f"What is the remainder when ${poly(c)}$ is divided by $x {sg(-k)}$?", f"Найдите остаток от деления многочлена ${poly(c)}$ на $x {sg(-k)}$.", f"${poly(c)}$ көпмүшесін $x {sg(-k)}$ екімүшесіне бөлгендегі қалдықты табыңыз."), v, [w, c[3], -v, v + k], L("By the remainder theorem the remainder is", "По теореме Безу остаток равен", "Безу теоремасы бойынша қалдық:") + f" $p({k}) = {v}$.")
@tpl("polyzero", 3)
def _(R):
    k = nz(R, -4, 4); a, b = nz(R, -6, 6), nz(R, -8, 8); c = -(k ** 3 + a * k * k + b * k)
    if c == 0: return None
    return mc(L(f"The polynomial $p(x) = {poly([1, a, b])}x + c$ has the factor $x {sg(-k)}$. What is the value of $c$?".replace(poly([1, a, b]) + "x", poly([1, a, b, 0])), f"Многочлен $p(x) = {poly([1, a, b, 0])} + c$ делится на $x {sg(-k)}$ без остатка. Найдите $c$.", f"$p(x) = {poly([1, a, b, 0])} + c$ көпмүшесі $x {sg(-k)}$ екімүшесіне қалдықсыз бөлінеді. $c$ мәнін табыңыз."), c, [-c, k ** 3 - a * k * k + b * k, k, c + k], f"$p({k}) = 0$: ${k ** 3} {sg(a * k * k)} {sg(b * k)} + c = 0$, $c = {c}$.")

# ---- logarithms ----
@tpl("logval", 1)
def _(R):
    b = R.choice([2, 3, 4, 5, 6, 10]); p = nz(R, -3, 5)
    if b ** abs(p) > 1300: return None
    x = F(b) ** p
    return mc(CALC(rf"\log_{{{b}}} {fr(x)}"), p, [-p, x / b, p + 1, p - 1], rf"${b}^{{{p}}} = {fr(x)}$.")
@tpl("logsum", 2)
def _(R):
    b = R.choice([2, 3, 4, 5, 6, 10, 12]); p = R.choice([1, 2, 3]); N = b ** p; m = R.choice([2, 3, 4, 5, 8, 9])
    if R.random() < 0.5:
        ds = [i for i in range(2, N) if N % i == 0]
        if not ds: return None
        u = R.choice(ds); e, why = rf"\log_{{{b}}} {u} + \log_{{{b}}} {N // u}", rf"\log_{{{b}}} ({u} \cdot {N // u}) = \log_{{{b}}} {N}"
    else: e, why = rf"\log_{{{b}}} {N * m} - \log_{{{b}}} {m}", rf"\log_{{{b}}} \frac{{{N * m}}}{{{m}}} = \log_{{{b}}} {N}"
    return mc(CALC(e), p, [N, p + 1, F(p, 2), b], f"${why} = {p}$.")
@tpl("logeq", 2)
def _(R):
    b = R.choice([2, 3, 4, 5]); p = R.randint(1, 4); a = R.choice([1, 2, 3, 5]); c = nz(R, -9, 12); N = b ** p
    if (N - c) % a or N > 260: return None
    x = (N - c) // a
    return mc(L(rf"What value of $x$ satisfies $\log_{{{b}}} ({poly([a, c])}) = {p}$?", rf"Решите уравнение: $\log_{{{b}}} ({poly([a, c])}) = {p}$", rf"Теңдеуді шешіңіз: $\log_{{{b}}} ({poly([a, c])}) = {p}$"), x, [F(b * p - c, a), F(p - c, a), N, F(N + c, a)], rf"${poly([a, c])} = {b}^{p} = {N}$, $x = {x}$.")
@tpl("logeq2", 3)
def _(R):
    b = R.choice([2, 3, 4, 6, 10]); p = R.choice([1, 2, 3]); x = R.randint(2, 20); N = b ** p
    ds = [u for u in range(1, N + 1) if N % u == 0]; u = R.choice(ds); v = N // u
    if u <= v or u - v > 40: return None
    k = u - v; x = u
    if N > 220: return None
    eq = rf"\log_{{{b}}} x + \log_{{{b}}} (x - {k}) = {p}"
    return mc(L(f"What is the solution to ${eq}$?", f"Решите уравнение: ${eq}$", f"Теңдеуді шешіңіз: ${eq}$"), x, [-v, F(N + k, 2), N, k], rf"$x(x - {k}) = {N}$, $x^2 - {k}x - {N} = 0$, $x = {x}$ " + L("or", "или", "немесе") + f" $x = {-v}$. " + L("The argument of a logarithm is positive, so only", "Под логарифмом должно быть положительное число, подходит только", "Логарифм астында оң сан болуы керек, сондықтан тек") + f" $x = {x}$.")
@tpl("logbase", 3)
def _(R):
    b = R.choice([2, 3, 5]); m, n = R.choice([(2, 3), (3, 2), (2, 5), (4, 3), (3, 4), (2, 1), (3, 5), (4, 1), (4, 6), (5, 2), (2, 7)])
    if b ** max(m, n) > 1100: return None
    r = F(n, m)
    return mc(CALC(rf"\log_{{{b ** m}}} {b ** n}"), r, [1 / r, n, m * n, -r], rf"${b ** m} = {b}^{m}$, ${b ** n} = {b}^{n}$: $\log_{{{b}^{m}}} {b}^{n} = \frac{{{n}}}{{{m}}}" + (f" = {fr(r)}$." if gcd(m, n) > 1 or r.denominator == 1 else "$."))
@tpl("logineq", 3)
def _(R):
    b = R.choice([2, 3, 4, 5]); p = R.randint(1, 3); c = nz(R, -6, 6); N = b ** p; lo, hi = -c, N - c; i = lambda u, v: f"$({u}§{v})$"
    return mc(L(rf"What is the solution set of $\log_{{{b}}} (x {sg(c)}) < {p}$?", rf"Решите неравенство: $\log_{{{b}}} (x {sg(c)}) < {p}$", rf"Теңсіздікті шешіңіз: $\log_{{{b}}} (x {sg(c)}) < {p}$"), i(lo, hi), [i(r"-\infty", hi), i(hi, r"+\infty"), i(0, hi) if hi > 0 and lo else i(lo, hi + 1), i(lo, p * b - c) if p * b != N else i(lo - 1, hi)], L("The base is greater than 1, so the sign stays. The argument must be positive", "Основание больше 1, знак сохраняется. Число под логарифмом положительно", "Негіз 1-ден үлкен, таңба сақталады. Логарифм астындағы өрнек оң") + rf": $0 < x {sg(c)} < {N}$, ${lo} < x < {hi}$.")
@tpl("expineq", 2)
def _(R):
    b = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)]); p = R.randint(1, 4); a, c = R.choice([1, 1, 2]), nz(R, -5, 5)
    if (p - c) % a: return None
    x = (p - c) // a; s = R.choice(["<", ">", r"\le", r"\ge"]); o = {"<": ">", ">": "<", r"\le": r"\ge", r"\ge": r"\le"}[s]; f = b if b >= 1 else None
    B = str(b) if f else rf"\left({fr(b)}\right)"; rs = s if f else o
    return mc(L(f"What is the solution to ${B}^{{{poly([a, c])}}} {s} {fr(F(b) ** p)}$?", f"Решите неравенство: ${B}^{{{poly([a, c])}}} {s} {fr(F(b) ** p)}$", f"Теңсіздікті шешіңіз: ${B}^{{{poly([a, c])}}} {s} {fr(F(b) ** p)}$"), f"$x {rs} {x}$", [f"$x {s if rs == o else o} {x}$", f"$x {rs} {p}$", f"$x {rs} {x + 1}$", f"$x {rs} {-x}$"],
        f"${fr(F(b) ** p)} = {B}^{{{p}}}$. " + (L("The base is greater than 1, so the sign stays", "Основание больше 1, знак сохраняется", "Негіз 1-ден үлкен, таңба сақталады") if f else L("The base is less than 1, so the sign turns around", "Основание меньше 1, знак меняется", "Негіз 1-ден кіші, таңба өзгереді")) + f": ${poly([a, c])} {rs} {p}$, $x {rs} {x}$.")
@tpl("quadineq", 2)
def _(R):
    p = R.randint(-7, 4); q = p + R.randint(2, 9); s = R.choice(["<", ">", r"\le", r"\ge"]); eq = "e" in s; l, r = ("[", "]") if eq else ("(", ")")
    ins, out = f"${l}{p}§{q}{r}$", rf"$(-\infty§{p}{r} \cup {l}{q}§+\infty)$"; less = s in ("<", r"\le")
    return mc(L(f"What is the solution set of ${poly([1, -(p + q), p * q])} {s} 0$?", f"Решите неравенство: ${poly([1, -(p + q), p * q])} {s} 0$", f"Теңсіздікті шешіңіз: ${poly([1, -(p + q), p * q])} {s} 0$"), ins if less else out, [out if less else ins, f"${l}{-q}§{-p}{r}$", rf"$(-\infty§{-q}{r} \cup {l}{-p}§+\infty)$", rf"$(-\infty§{q}{r}$"],
        L("The roots are", "Корни", "Түбірлері") + f" ${p}$, ${q}$. " + L("The parabola opens upward, so the expression is", "Ветви параболы направлены вверх, поэтому выражение", "Парабола тармақтары жоғары бағытталған, сондықтан өрнек") + " " + (L("negative between the roots.", "отрицательно между корнями.", "түбірлер арасында теріс.") if less else L("positive outside the roots.", "положительно вне промежутка между корнями.", "түбірлер аралығынан тыс жерде оң.")))
@tpl("absineq", 2)
def _(R):
    h, r = nz(R, -6, 7), R.randint(1, 8); s = R.choice(["<", ">"]); ins, out = f"$({h - r}§{h + r})$", rf"$(-\infty§{h - r}) \cup ({h + r}§+\infty)$"
    return mc(L(f"What is the solution set of $|x {sg(-h)}| {s} {r}$?", f"Решите неравенство: $|x {sg(-h)}| {s} {r}$", f"Теңсіздікті шешіңіз: $|x {sg(-h)}| {s} {r}$"), ins if s == "<" else out, [out if s == "<" else ins, f"$({-h - r}§{-h + r})$", rf"$(-\infty§{h + r})$", rf"$(-\infty§{-h - r}) \cup ({-h + r}§+\infty)$"],
        L(f"The distance from $x$ to ${h}$ is {'less' if s == '<' else 'greater'} than {r}", f"Расстояние от $x$ до ${h}$ {'меньше' if s == '<' else 'больше'} {r}", f"$x$-тен ${h}$ санына дейінгі қашықтық {r} санынан {'кіші' if s == '<' else 'үлкен'}") + ".")
@tpl("ratineq", 3)
def _(R):
    p, q = nz(R, -7, 7), nz(R, -7, 7)
    if p >= q: return None
    s = R.choice([r"\le", r"\ge"]); num, den = R.choice([(p, q), (q, p)]); lo, hi = p, q; lb = "[" if num == lo else "("; rb = "]" if num == hi else ")"
    ins = f"${lb}{lo}§{hi}{rb}$"; out = rf"$(-\infty§{lo}{']' if num == lo else ')'} \cup {'[' if num == hi else '('}{hi}§+\infty)$"; r = ins if s == r"\le" else out
    return mc(L(rf"What is the solution set of $\frac{{x {sg(-num)}}}{{x {sg(-den)}}} {s} 0$?", rf"Решите неравенство: $\frac{{x {sg(-num)}}}{{x {sg(-den)}}} {s} 0$", rf"Теңсіздікті шешіңіз: $\frac{{x {sg(-num)}}}{{x {sg(-den)}}} {s} 0$"), r, [out if r == ins else ins, f"$[{lo}§{hi}]$", rf"$(-\infty§{lo}] \cup [{hi}§+\infty)$", f"$({lo}§{hi})$"],
        L(f"The numerator is 0 at ${num}$, the denominator at ${den}$, and ${den}$ is never included. Check the sign on each interval.", f"Числитель равен 0 при ${num}$, знаменатель при ${den}$, поэтому ${den}$ не входит в ответ. Проверим знак на каждом промежутке.", f"Алымы ${num}$ болғанда, бөлімі ${den}$ болғанда 0-ге тең, сондықтан ${den}$ жауапқа кірмейді. Әр аралықтағы таңбаны тексереміз."))
