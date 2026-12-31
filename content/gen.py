"""Practice generators for the maths courses.

Each template returns several variants with a computed answer, so the key and
the distractors come from the same formula. Text is written in English and
Russian; the course decides which one it uses.
"""
import random
from fractions import Fraction as F
from math import comb, gcd, isqrt

def fr(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"
def d(v): return f"${fr(v)}$"
def sg(v): return f"+ {v}" if v >= 0 else f"- {-v}"
def co(v, var="x"): return ("" if v == 1 else "-" if v == -1 else str(v)) + var
def pr(v): return f"({v})" if v < 0 else str(v)
def deg(v): return rf"${v}^\circ$"

T = {}
def tpl(name):
    def w(f): T[name] = f; return f
    return w

# A template yields (stem_en, stem_ru, [right, wrong, wrong, wrong], explain_en, explain_ru)
@tpl("lin1")
def _(R):
    x = R.randint(-9, 12); a = R.randint(3, 9); c = R.randint(1, a - 1); b = R.randint(-15, 15) or 4
    e = a * x + b - c * x
    return (f"What is the solution to the equation ${co(a)} {sg(b)} = {co(c)} {sg(e)}$?", f"Решите уравнение: ${co(a)} {sg(b)} = {co(c)} {sg(e)}$",
        [d(x), d(-x if x else 1), d(F(e + b, a - c)), d(F(e - b, a + c))],
        f"Move the $x$ terms to one side: ${co(a - c)} = {e} {sg(-b)} = {e - b}$, so $x = {x}$.", f"Соберём $x$ слева: ${co(a - c)} = {e} {sg(-b)} = {e - b}$, значит $x = {x}$.")
@tpl("linfrac")
def _(R):
    p, q = R.choice([(2, 3), (3, 4), (2, 5), (3, 5), (5, 6), (4, 7)]); k = R.randint(2, 9); b = R.randint(2, 12); x = q * k
    return (rf"If $\frac{{{p}}}{{{q}}}x + {b} = {p * k + b}$, what is the value of $x$?", rf"Решите уравнение: $\frac{{{p}}}{{{q}}}x + {b} = {p * k + b}$",
        [d(x), d(F(p * k * p, q)), d(p * k), d(F((p * k + 2 * b) * q, p))],
        rf"Subtract {b}: $\frac{{{p}}}{{{q}}}x = {p * k}$. Multiply by $\frac{{{q}}}{{{p}}}$: $x = {x}$.", rf"Вычтем {b}: $\frac{{{p}}}{{{q}}}x = {p * k}$. Умножим на $\frac{{{q}}}{{{p}}}$: $x = {x}$.")
@tpl("slope")
def _(R):
    x1, y1 = R.randint(-5, 4), R.randint(-6, 6); dx = R.randint(2, 6); m = R.choice([-4, -3, -2, 2, 3, 4, 5]); dy = m * dx
    return (f"A line passes through the points $({x1}, {y1})$ and $({x1 + dx}, {y1 + dy})$. What is its slope?", f"Прямая проходит через точки $({x1}; {y1})$ и $({x1 + dx}; {y1 + dy})$. Найдите её угловой коэффициент.",
        [d(m), d(-m), d(F(1, m)), d(F(-1, m))],
        rf"$m = \frac{{y_2 - y_1}}{{x_2 - x_1}} = \frac{{{dy}}}{{{dx}}} = {m}$.", rf"$k = \frac{{y_2 - y_1}}{{x_2 - x_1}} = \frac{{{dy}}}{{{dx}}} = {m}$.")
@tpl("linefn")
def _(R):
    m = R.choice([-5, -3, -2, 2, 3, 4, 6]); b = R.randint(-9, 9) or 5; k = R.randint(3, 8)
    return (f"The linear function $f$ satisfies $f(0) = {b}$ and $f(1) = {m + b}$. What is $f({k})$?", f"Линейная функция $f$ такова, что $f(0) = {b}$ и $f(1) = {m + b}$. Найдите $f({k})$.",
        [d(m * k + b), d(m * k), d((m + b) * k), d(m * k - b)],
        f"$f(0)$ gives the constant term ${b}$. The slope is ${m + b} - {pr(b)} = {m}$. So $f({k}) = {m} \\cdot {k} {sg(b)} = {m * k + b}$.", f"$f(0)$ это свободный член ${b}$. Угловой коэффициент ${m + b} - {pr(b)} = {m}$. $f({k}) = {m} \\cdot {k} {sg(b)} = {m * k + b}$.")
@tpl("perp")
def _(R):
    p, q = R.choice([(2, 3), (3, 4), (1, 2), (4, 3), (5, 2), (1, 3), (3, 5)]); b = R.randint(1, 9)
    return (rf"Line $\ell$ is perpendicular to the line $y = \frac{{{p}}}{{{q}}}x + {b}$. What is the slope of line $\ell$?", rf"Прямая перпендикулярна прямой $y = \frac{{{p}}}{{{q}}}x + {b}$. Найдите её угловой коэффициент.",
        [d(F(-q, p)), d(F(q, p)), d(F(-p, q)), d(F(p, q))],
        rf"Slopes of perpendicular lines multiply to $-1$: $\frac{{{p}}}{{{q}}} \cdot m = -1$, so $m = {fr(F(-q, p))}$.", rf"Произведение угловых коэффициентов перпендикулярных прямых равно $-1$, поэтому $k = {fr(F(-q, p))}$.")
@tpl("system")
def _(R):
    x, y = R.randint(-4, 8), R.randint(-5, 7); a, b = R.randint(2, 5), R.randint(1, 4); c = R.randint(1, 3)
    if x == y or x == -y: x += 1 if x + 1 not in (y, -y) else 2
    return (f"What is the solution $(x, y)$ to the system?\n$${co(a)} + {co(b, 'y')} = {a * x + b * y}$$\n$${co(c)} - {co(b, 'y')} = {c * x - b * y}$$", f"Решите систему и найдите $(x; y)$:\n$${co(a)} + {co(b, 'y')} = {a * x + b * y}$$\n$${co(c)} - {co(b, 'y')} = {c * x - b * y}$$",
        [f"$({x}, {y})$", f"$({y}, {x})$", f"$({x}, {-y})$" if y else f"$({x}, 1)$", f"$({-x}, {y})$" if x else f"$(1, {y})$"],
        f"Add the equations: ${co(a + c)} = {(a + c) * x}$, so $x = {x}$. Substitute to get $y = {y}$.", f"Сложим уравнения: ${co(a + c)} = {(a + c) * x}$, значит $x = {x}$. Подставим и получим $y = {y}$.")
@tpl("ineq")
def _(R):
    a = R.randint(2, 7); x = R.randint(-6, 8); b = R.randint(1, 12)
    return (f"Which inequality is equivalent to ${b} - {co(a)} > {b - a * x}$?", f"Решите неравенство: ${b} - {co(a)} > {b - a * x}$",
        [f"$x < {x}$", f"$x > {x}$", f"$x < {-x if x else 1}$", f"$x > {-x if x else 1}$"],
        f"Subtract {b}: $-{co(a)} > {-a * x}$. Dividing by a negative number reverses the sign: $x < {x}$.", f"Вычтем {b}: $-{co(a)} > {-a * x}$. При делении на отрицательное число знак меняется: $x < {x}$.")
@tpl("factor")
def _(R):
    p, q = R.randint(2, 9), R.randint(1, 8)
    while p == q: q = R.randint(1, 8)
    b, c = p - q, -p * q; bx = f"{'+ ' if b > 0 else '- '}{co(abs(b))}"
    return (f"Which expression is equivalent to $x^2 {bx} - {p * q}$?", f"Разложите на множители: $x^2 {bx} - {p * q}$",
        [f"$(x + {p})(x - {q})$", f"$(x - {p})(x + {q})$", f"$(x + {p})(x + {q})$", f"$(x - {p})(x - {q})$"],
        f"We need two numbers with product $-{p * q}$ and sum ${b}$: ${p}$ and $-{q}$.", f"Нужны два числа с произведением $-{p * q}$ и суммой ${b}$: ${p}$ и $-{q}$.")
@tpl("quadroots")
def _(R):
    p, q = R.randint(1, 9), R.randint(2, 9)
    while p == q: q = R.randint(2, 9)
    s = p - q; bx = f"{'- ' if s > 0 else '+ '}{co(abs(s))}"
    return (f"What are the solutions to $x^2 {bx} - {p * q} = 0$?", f"Решите уравнение: $x^2 {bx} - {p * q} = 0$",
        [f"${p}$ and ${-q}$|${p}$ и ${-q}$", f"${-p}$ and ${q}$|${-p}$ и ${q}$", f"${p}$ and ${q}$|${p}$ и ${q}$", f"${-p}$ and ${-q}$|${-p}$ и ${-q}$"],
        f"Factor: $(x - {p})(x + {q}) = 0$. The roots are ${p}$ and ${-q}$.", f"Разложим: $(x - {p})(x + {q}) = 0$. Корни ${p}$ и ${-q}$.")
@tpl("disc")
def _(R):
    k = R.randint(2, 9); a = R.choice([1, 2, 4])
    c = F(k * k * 4, 4 * a)
    return (f"For what value of $c$ does ${co(a, 'x^2')} + {2 * k}x + c = 0$ have exactly one real solution?", f"При каком $c$ уравнение ${co(a, 'x^2')} + {2 * k}x + c = 0$ имеет ровно один корень?",
        [d(c), d(c * 4), d(c * 2), d(-c)],
        f"The discriminant must be 0: ${4 * k * k} - {4 * a}c = 0$, so $c = {fr(c)}$.", f"Дискриминант равен 0: ${4 * k * k} - {4 * a}c = 0$, поэтому $c = {fr(c)}$.")
@tpl("vertex")
def _(R):
    h, k = R.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6]), R.randint(-9, 9); a = R.choice([1, 2, 3])
    b, c = -2 * a * h, a * h * h + k
    return (f"What is the minimum value of $f(x) = {co(a, 'x^2')} {sg(b)}x {sg(c)}$?", f"Найдите наименьшее значение функции $f(x) = {co(a, 'x^2')} {sg(b)}x {sg(c)}$.",
        [d(k), d(h), d(c), d(-k if k else 1)],
        rf"The vertex is at $x = -\frac{{b}}{{2a}} = {h}$, and $f({h}) = {k}$.", rf"Вершина в точке $x = -\frac{{b}}{{2a}} = {h}$, $f({h}) = {k}$.")
@tpl("powers")
def _(R):
    b = R.choice([2, 3, 5]); m, n = R.randint(5, 9), R.randint(2, 4); k = R.randint(2, 3); e = m * k - n - (m * k - n - R.randint(2, 4))
    q = m * k - e
    return (rf"What is the value of $\dfrac{{({b}^{{{m}}})^{{{k}}}}}{{{b}^{{{q}}}}}$?", rf"Вычислите: $\dfrac{{({b}^{{{m}}})^{{{k}}}}}{{{b}^{{{q}}}}}$",
        [d(b ** e), d(b ** (e + 1)), d(b * e), d(b ** (e - 1))],
        rf"$({b}^{{{m}}})^{{{k}}} = {b}^{{{m * k}}}$, then ${b}^{{{m * k} - {q}}} = {b}^{{{e}}} = {b ** e}$.", rf"$({b}^{{{m}}})^{{{k}}} = {b}^{{{m * k}}}$, затем ${b}^{{{m * k} - {q}}} = {b}^{{{e}}} = {b ** e}$.")
@tpl("roots")
def _(R):
    r = R.choice([2, 3, 5, 6, 7]); a, b = R.sample([2, 3, 4, 5, 6], 2)
    return (rf"Simplify: $\sqrt{{{a * a * r}}} + \sqrt{{{b * b * r}}}$", rf"Упростите: $\sqrt{{{a * a * r}}} + \sqrt{{{b * b * r}}}$",
        [rf"${a + b}\sqrt{{{r}}}$", rf"$\sqrt{{{(a * a + b * b) * r}}}$", rf"${a * b}\sqrt{{{r}}}$", rf"${a + b}\sqrt{{{2 * r}}}$"],
        rf"$\sqrt{{{a * a * r}}} = {a}\sqrt{{{r}}}$ and $\sqrt{{{b * b * r}}} = {b}\sqrt{{{r}}}$. Add the coefficients.", rf"$\sqrt{{{a * a * r}}} = {a}\sqrt{{{r}}}$ и $\sqrt{{{b * b * r}}} = {b}\sqrt{{{r}}}$. Складываем коэффициенты.")
@tpl("logs")
def _(R):
    b = R.choice([2, 3, 5]); m, n = R.randint(3, 5), R.randint(1, 2); k = R.randint(2, 6)
    return (rf"What is the value of $\log_{{{b}}} {b ** m * k} - \log_{{{b}}} {b ** n * k}$?", rf"Вычислите: $\log_{{{b}}} {b ** m * k} - \log_{{{b}}} {b ** n * k}$",
        [d(m - n), d(m + n), d(b ** (m - n)), d(F(m, n)) if F(m, n) != m - n else d(m * n + 7)],
        rf"The difference of logarithms is the logarithm of the quotient: $\log_{{{b}}} {b ** (m - n)} = {m - n}$.", rf"Разность логарифмов равна логарифму частного: $\log_{{{b}}} {b ** (m - n)} = {m - n}$.")
@tpl("expeq")
def _(R):
    b = R.choice([2, 3, 5]); p = R.randint(2, 4); s = R.randint(1, 5); x = p + s
    return (rf"Solve for $x$: ${b}^{{x - {s}}} = {b ** p}$", rf"Решите уравнение: ${b}^{{x - {s}}} = {b ** p}$",
        [d(x), d(p), d(p - s), d(p * s if p * s not in (x, p, p - s) else x + 9)],
        f"${b ** p} = {b}^{p}$, so $x - {s} = {p}$ and $x = {x}$.", f"${b ** p} = {b}^{p}$, значит $x - {s} = {p}$ и $x = {x}$.")
@tpl("growth")
def _(R):
    a = R.choice([200, 400, 500, 800, 1000]); p = R.choice([10, 20, 50]); n = 2; v = F(a) * (1 + F(p, 100)) ** n
    return (f"A quantity starts at {a} and grows by {p}% each year. What is its value after {n} years?", f"Величина равна {a} и каждый год растёт на {p}%. Чему она равна через {n} года?",
        [d(v), d(a * (1 + F(2 * p, 100))), d(a * F(p, 100) * 2), d(a * (1 + F(p, 100)))],
        rf"${a} \cdot \left(1 + \frac{{{p}}}{{100}}\right)^{n} = {fr(v)}$. The second increase is taken from the new value.", rf"${a} \cdot \left(1 + \frac{{{p}}}{{100}}\right)^{n} = {fr(v)}$. Второй процент берётся от нового значения.")
@tpl("percent")
def _(R):
    p = R.choice([15, 20, 25, 30, 40]); full = R.randint(3, 20) * 20 * (5 if p == 15 else 1); new = F(full) * (1 - F(p, 100))
    return (f"After a {p}% discount, a price is {fr(new)} dollars. What was the original price, in dollars?", f"После скидки {p}% товар стоит {fr(new)} долларов. Сколько он стоил до скидки?",
        [d(full), d(new * (1 + F(p, 100))), d(new + p), d(new * F(p, 100))],
        rf"The new price is {100 - p}% of the original: $\frac{{{fr(new)}}}{{{(100 - p) / 100}}} = {full}$.", rf"Новая цена это {100 - p}% старой: $\frac{{{fr(new)}}}{{{(100 - p) / 100}}} = {full}$.")
@tpl("ratio")
def _(R):
    a, b = R.choice([(2, 3), (3, 4), (3, 5), (2, 7), (4, 5), (5, 7)]); k = R.randint(4, 15)
    return (f"The ratio of red to blue tiles is {a} to {b}. There are {(a + b) * k} tiles in total. How many are blue?", f"Красных и синих плиток {a} : {b}. Всего плиток {(a + b) * k}. Сколько синих?",
        [d(b * k), d(a * k), d((b - a) * k), d((a + b) * k - b)],
        f"There are ${a} + {b} = {a + b}$ parts of {k} tiles. Blue: ${b} \\cdot {k} = {b * k}$.", f"Всего ${a} + {b} = {a + b}$ частей по {k}. Синих ${b} \\cdot {k} = {b * k}$.")
@tpl("rate")
def _(R):
    v = R.choice([40, 50, 60, 70, 80, 90]); h, mi = R.randint(1, 4), R.choice([15, 30, 45]); s = F(v) * (h + F(mi, 60))
    return (f"A car travels at {v} kilometers per hour for {h} hours {mi} minutes. How many kilometers does it travel?", f"Автомобиль едет {h} ч {mi} мин со скоростью {v} км/ч. Сколько километров он проедет?",
        [d(s), d(v * h), d(v * (h + 1)), d(F(v) * (h + F(mi, 100)))],
        rf"{mi} minutes is ${fr(F(mi, 60))}$ of an hour: ${v} \cdot {fr(h + F(mi, 60))} = {fr(s)}$.", rf"{mi} минут это ${fr(F(mi, 60))}$ часа: ${v} \cdot {fr(h + F(mi, 60))} = {fr(s)}$.")
@tpl("mean")
def _(R):
    m = R.randint(8, 20); xs = [m + R.randint(-6, 6) for _ in range(4)]; last = 5 * m - sum(xs)
    return (f"The mean of five numbers is {m}. Four of them are {', '.join(map(str, xs))}. What is the fifth?", f"Среднее пяти чисел равно {m}. Четыре из них: {', '.join(map(str, xs))}. Найдите пятое.",
        [d(last), d(m), d(last + m), d(last - 2 if last - 2 != m else last - 3)],
        f"The sum is $5 \\cdot {m} = {5 * m}$. Subtract ${sum(xs)}$: ${last}$.", f"Сумма $5 \\cdot {m} = {5 * m}$. Вычтем ${sum(xs)}$: ${last}$.")
@tpl("median")
def _(R):
    xs = sorted(R.sample(range(2, 30), 6)); med = F(xs[2] + xs[3], 2); sh = xs[:]; R.shuffle(sh)
    return (f"What is the median of the data set {', '.join(map(str, sh))}?", f"Найдите медиану ряда: {', '.join(map(str, sh))}.",
        [d(med), d(xs[2]), d(xs[3]), d(F(sh[2] + sh[3], 2)) if F(sh[2] + sh[3], 2) not in (med, xs[2], xs[3]) else d(xs[5])],
        f"In order: {', '.join(map(str, xs))}. The median is the mean of the two middle values, {xs[2]} and {xs[3]}.", f"По порядку: {', '.join(map(str, xs))}. Медиана это среднее двух средних чисел, {xs[2]} и {xs[3]}.")
@tpl("variance")
def _(R):
    m = R.randint(4, 12); s = R.choice([[-3, -1, 1, 3], [-4, -2, 2, 4], [-2, -2, 2, 2], [-5, -1, 1, 5], [-3, -3, 3, 3]]); v = F(sum(i * i for i in s), 4)
    return (f"What is the variance of the data {', '.join(str(m + i) for i in s)}?", f"Найдите дисперсию ряда {', '.join(str(m + i) for i in s)}.",
        [d(v), d(v * 4), d(m if m != v else m + 1), d(F(sum(abs(i) for i in s), 4))],
        f"The mean is {m}. The average of the squared deviations is ${fr(v)}$.", f"Среднее {m}. Среднее квадратов отклонений равно ${fr(v)}$.")
@tpl("prob1")
def _(R):
    a, b, c = R.randint(3, 9), R.randint(3, 9), R.randint(2, 8); t = a + b + c
    return (f"A bag holds {a} red, {b} blue and {c} green balls. One is drawn at random. What is the probability that it is not red?", f"В мешке {a} красных, {b} синих и {c} зелёных шаров. Наугад берут один. Какова вероятность, что он не красный?",
        [d(F(b + c, t)), d(F(a, t)) if F(a, t) != F(b + c, t) else d(F(1, t)), d(F(a, b + c)), d(F(b, t))],
        rf"${b} + {c} = {b + c}$ of the {t} balls are not red: $\frac{{{b + c}}}{{{t}}}{'' if gcd(b + c, t) == 1 else ' = ' + fr(F(b + c, t))}$.", rf"Не красных ${b} + {c} = {b + c}$ из {t}: $\frac{{{b + c}}}{{{t}}}{'' if gcd(b + c, t) == 1 else ' = ' + fr(F(b + c, t))}$.")
@tpl("prob2")
def _(R):
    a, b = R.randint(3, 7), R.randint(3, 7); t = a + b; p = F(comb(a, 2), comb(t, 2))
    return (f"Two people are chosen at random from {a} boys and {b} girls. What is the probability that both are boys?", f"Из {a} мальчиков и {b} девочек наугад выбирают двоих. Какова вероятность, что это два мальчика?",
        [d(p), d(F(a * a, t * t)), d(F(a, t)), d(F(2, a))  if F(2, a) not in (p, F(a, t), F(a * a, t * t)) else d(F(1, t))],
        rf"$\frac{{C_{{{a}}}^2}}{{C_{{{t}}}^2}} = \frac{{{comb(a, 2)}}}{{{comb(t, 2)}}}{'' if gcd(comb(a, 2), comb(t, 2)) == 1 else ' = ' + fr(p)}$.",) * 1 + (rf"$\frac{{C_{{{a}}}^2}}{{C_{{{t}}}^2}} = \frac{{{comb(a, 2)}}}{{{comb(t, 2)}}}{'' if gcd(comb(a, 2), comb(t, 2)) == 1 else ' = ' + fr(p)}$.",)
@tpl("comb")
def _(R):
    n, k = R.randint(6, 10), R.randint(2, 3); from math import perm
    return (f"In how many ways can {k} people be chosen from a group of {n} if the order does not matter?", f"Сколькими способами можно выбрать {k} человек из {n}, если порядок не важен?",
        [d(comb(n, k)), d(perm(n, k)), d(n * k), d(n ** k)],
        rf"$C_{{{n}}}^{k} = {comb(n, k)}$. The number {perm(n, k)} counts different orders separately.", rf"$C_{{{n}}}^{k} = {comb(n, k)}$. Число {perm(n, k)} считает разные порядки отдельно.")
@tpl("moe")
def _(R):
    p = R.randint(35, 70); e = R.randint(2, 5)
    return (f"In a random sample, {p}% of residents supported a plan, with a margin of error of {e} percentage points. Which conclusion is most reasonable?", f"В случайной выборке план поддержали {p}% жителей, погрешность {e} процентных пункта. Какой вывод разумнее всего?",
        [f"Between {p - e}% and {p + e}% of all residents probably support the plan.|План, вероятно, поддерживают от {p - e}% до {p + e}% всех жителей.", f"Exactly {p}% of all residents support the plan.|План поддерживают ровно {p}% всех жителей.", f"At least {p + e}% of all residents support the plan.|План поддерживают не менее {p + e}% жителей.", f"{e}% of the people in the sample gave a wrong answer.|{e}% опрошенных ответили неверно."],
        "The margin of error gives a likely range for the whole population around the sample result.", "Погрешность задаёт вероятный диапазон для всех жителей вокруг результата выборки.")
@tpl("pyth")
def _(R):
    a, b, c = R.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]); k = R.randint(1, 3); a, b, c = a * k, b * k, c * k
    return (f"In a right triangle, the hypotenuse is {c} and one leg is {a}. What is the length of the other leg?", f"В прямоугольном треугольнике гипотенуза {c}, один катет {a}. Найдите второй катет.",
        [d(b), d(c - a), d(c + a), rf"$\sqrt{{{c * c + a * a}}}$"],
        rf"$\sqrt{{{c}^2 - {a}^2}} = \sqrt{{{b * b}}} = {b}$.", rf"$\sqrt{{{c}^2 - {a}^2}} = \sqrt{{{b * b}}} = {b}$.")
@tpl("trig")
def _(R):
    a, b, c = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)])
    return (rf"In a right triangle, $\sin A = \frac{{{a}}}{{{c}}}$. What is $\tan A$?", rf"В прямоугольном треугольнике $\sin A = \frac{{{a}}}{{{c}}}$. Найдите $\tan A$.",
        [d(F(a, b)), d(F(b, a)), d(F(b, c)), d(F(c, a))],
        rf"The opposite leg is {a} and the hypotenuse {c}, so the adjacent leg is {b}. $\tan A = \frac{{{a}}}{{{b}}}$.", rf"Противолежащий катет {a}, гипотенуза {c}, прилежащий катет {b}. $\tan A = \frac{{{a}}}{{{b}}}$.")
@tpl("angles")
def _(R):
    a, b = R.randint(35, 70), R.randint(40, 65)
    if a == b: b += 3
    return (f"Two angles of a triangle measure {deg(a)} and {deg(b)}. What is the measure of the exterior angle at the third vertex?", f"Два угла треугольника равны {deg(a)} и {deg(b)}. Найдите внешний угол при третьей вершине.",
        [deg(a + b), deg(180 - a - b), deg(180 - a), deg(180 - b)],
        rf"An exterior angle equals the sum of the two remote interior angles: ${a} + {b} = {a + b}$.", rf"Внешний угол равен сумме двух не смежных с ним углов: ${a} + {b} = {a + b}$.")
@tpl("circle")
def _(R):
    h, k = R.choice([-5, -3, -2, 2, 4, 6]), R.choice([-6, -4, -1, 1, 3, 5]); r = R.randint(2, 9)
    return (f"A circle has the equation $(x {sg(-h)})^2 + (y {sg(-k)})^2 = {r * r}$. What are its center and radius?", f"Окружность задана уравнением $(x {sg(-h)})^2 + (y {sg(-k)})^2 = {r * r}$. Найдите центр и радиус.",
        [f"$({h}, {k})$, ${r}$", f"$({-h}, {-k})$, ${r}$", f"$({h}, {k})$, ${r * r}$", f"$({-h}, {-k})$, ${r * r}$"],
        f"Compare with $(x - a)^2 + (y - b)^2 = r^2$: the center is $({h}, {k})$ and $r = {r}$.", f"Сравним с $(x - a)^2 + (y - b)^2 = r^2$: центр $({h}; {k})$, $r = {r}$.")
@tpl("arc")
def _(R):
    r, an = R.randint(3, 12), R.choice([30, 45, 60, 90, 120]); v = F(an, 360) * 2 * r; ar = F(an, 360) * r * r
    f = lambda q: "$" + ("" if q == 1 else fr(q)) + r"\pi$"
    ch = [f(v), f(ar) if ar != v else f(v * 3), f(2 * r), f(v / 2)]
    return (rf"A circle has radius {r}. What is the length of an arc with a central angle of {deg(an)}?", rf"Радиус окружности {r}. Найдите длину дуги с центральным углом {deg(an)}.", ch,
        rf"$\frac{{{an}}}{{360}} \cdot 2\pi \cdot {r} = {f(v)[1:-1]}$.", rf"$\frac{{{an}}}{{360}} \cdot 2\pi \cdot {r} = {f(v)[1:-1]}$.")
@tpl("volume")
def _(R):
    r, h = R.randint(2, 6), R.randint(2, 5) * 3; v = F(r * r * h, 3)
    f = lambda q: "$" + fr(q) + r"\pi$"
    return (f"A right circular cone has radius {r} and height {h}. What is its volume?", f"Радиус основания конуса {r}, высота {h}. Найдите объём.",
        [f(v), f(v * 3), f(F(r * h, 3)) if F(r * h, 3) != v else f(v + 1), f(v * 2)],
        rf"$V = \frac{{1}}{{3}}\pi r^2 h = \frac{{1}}{{3}}\pi \cdot {r * r} \cdot {h} = {fr(v)}\pi$.", rf"$V = \frac{{1}}{{3}}\pi r^2 h = \frac{{1}}{{3}}\pi \cdot {r * r} \cdot {h} = {fr(v)}\pi$.")
@tpl("arith")
def _(R):
    a, dd, n = R.randint(-5, 9), R.randint(2, 7), R.randint(10, 25); v = a + (n - 1) * dd
    return (f"In an arithmetic sequence $a_1 = {a}$ and $d = {dd}$. What is $a_{{{n}}}$?", f"В арифметической прогрессии $a_1 = {a}$, $d = {dd}$. Найдите $a_{{{n}}}$.",
        [d(v), d(a + n * dd), d(a + (n - 2) * dd), d(n * dd)] if n * dd != v and n * dd != a + n * dd and n*dd != a+(n-2)*dd else [d(v), d(v + dd), d(v - dd), d(v + 2 * dd)],
        f"$a_{{{n}}} = a_1 + {n - 1}d = {a} + {(n - 1) * dd} = {v}$.", f"$a_{{{n}}} = a_1 + {n - 1}d = {a} + {(n - 1) * dd} = {v}$.")
@tpl("asum")
def _(R):
    a, dd, n = R.randint(1, 9), R.randint(2, 5), R.choice([10, 12, 15, 20]); l = a + (n - 1) * dd; s = F(n * (a + l), 2)
    return (f"In an arithmetic sequence $a_1 = {a}$ and $d = {dd}$. What is the sum of the first {n} terms?", f"В арифметической прогрессии $a_1 = {a}$, $d = {dd}$. Найдите сумму первых {n} членов.",
        [d(s), d(2 * s), d(s + F(n * dd, 2)), d(n * l)],
        rf"$a_{{{n}}} = {l}$, $S = \frac{{{n}({a} + {l})}}{{2}} = {fr(s)}$.", rf"$a_{{{n}}} = {l}$, $S = \frac{{{n}({a} + {l})}}{{2}} = {fr(s)}$.")
@tpl("geom")
def _(R):
    b, q, n = R.randint(1, 5), R.choice([2, 3]), R.randint(4, 6)
    return (f"In a geometric sequence $b_1 = {b}$ and $q = {q}$. What is $b_{{{n}}}$?", f"В геометрической прогрессии $b_1 = {b}$, $q = {q}$. Найдите $b_{{{n}}}$.",
        [d(b * q ** (n - 1)), d(b * q ** n), d(b + (n - 1) * q), d(b * q * (n - 1)) if b * q * (n - 1) not in (b * q ** (n - 1), b + (n - 1) * q, b * q ** n) else d(b * q ** (n - 2))],
        f"$b_{{{n}}} = b_1q^{{{n - 1}}} = {b} \\cdot {q ** (n - 1)} = {b * q ** (n - 1)}$.", f"$b_{{{n}}} = b_1q^{{{n - 1}}} = {b} \\cdot {q ** (n - 1)} = {b * q ** (n - 1)}$.")
@tpl("vec")
def _(R):
    a, b, c, e = R.randint(-5, 6) or 2, R.randint(-5, 6) or 3, R.randint(-5, 6) or -1, R.randint(-5, 6) or 4; v = a * c + b * e
    o = [v, a * c - b * e, a * e + b * c, a + b + c + e]
    while len(set(o)) < 4: o = [v] + [v + R.choice([-9, -7, -4, -3, 3, 5, 6, 8]) for _ in range(3)]
    return (rf"Vectors $\vec a = ({a}, {b})$ and $\vec b = ({c}, {e})$ are given. What is $\vec a \cdot \vec b$?", rf"Даны векторы $\vec a({a}; {b})$ и $\vec b({c}; {e})$. Найдите $\vec a \cdot \vec b$.",
        [d(i) for i in o], rf"${a} \cdot {pr(c)} + {pr(b)} \cdot {pr(e)} = {v}$.", rf"${a} \cdot {pr(c)} + {pr(b)} \cdot {pr(e)} = {v}$.")
@tpl("complex")
def _(R):
    a, b, c, e = R.randint(1, 5), R.randint(1, 4), R.randint(1, 5), R.randint(1, 4); re_, im = a * c + b * e, b * c - a * e
    def f(p, q): return "$" + (str(p) if q == 0 else f"{p} {'+' if q > 0 else '-'} {'' if abs(q) == 1 else abs(q)}i") + "$"
    o = [f(re_, im), f(a * c - b * e, im), f(re_, b * c + a * e), f(a * c - b * e, b * c + a * e)]
    return (f"Calculate $({a} + {co(b, 'i')})({c} - {co(e, 'i')})$.", f"Вычислите $({a} + {co(b, 'i')})({c} - {co(e, 'i')})$.", o if len(set(o)) == 4 else [f(re_, im), f(re_, -im - 1), f(re_ + 1, im), f(re_ - 2, im + 1)],
        f"Multiply out and use $i^2 = -1$: the real part is ${a * c} + {b * e} = {re_}$ and the coefficient of $i$ is ${b * c} - {a * e} = {im}$.", f"Раскроем скобки, $i^2 = -1$: действительная часть ${a * c} + {b * e} = {re_}$, коэффициент при $i$: ${b * c} - {a * e} = {im}$.")
@tpl("ellipse")
def _(R):
    a, b, c = R.choice([(5, 4, 3), (5, 3, 4), (13, 12, 5), (13, 5, 12), (10, 8, 6), (10, 6, 8), (17, 15, 8)])
    return (rf"What are the foci of the ellipse $\dfrac{{x^2}}{{{a * a}}} + \dfrac{{y^2}}{{{b * b}}} = 1$?", rf"Найдите фокусы эллипса $\dfrac{{x^2}}{{{a * a}}} + \dfrac{{y^2}}{{{b * b}}} = 1$.",
        [rf"$(\pm {c}, 0)$", rf"$(0, \pm {c})$", rf"$(\pm {a}, 0)$", rf"$(\pm {b}, 0)$"],
        rf"$c^2 = a^2 - b^2 = {a * a} - {b * b} = {c * c}$, so $c = {c}$. The longer axis lies on the $x$-axis.", rf"$c^2 = a^2 - b^2 = {c * c}$, $c = {c}$. Большая ось лежит на оси $x$.")
@tpl("sets")
def _(R):
    a = sorted(R.sample(range(1, 10), 5)); b = sorted(R.sample(range(1, 10), 4)); i = sorted(set(a) & set(b))
    if not i or i == a or i == b: return None
    f = lambda s: r"$\{" + ", ".join(map(str, sorted(s))) + r"\}$"
    return (rf"Let $A = {f(a)[1:-1]}$ and $B = {f(b)[1:-1]}$. What is $A \cap B$?", rf"Даны множества $A = {f(a)[1:-1]}$ и $B = {f(b)[1:-1]}$. Найдите $A \cap B$.",
        [f(i), f(set(a) | set(b)), f(set(a) - set(b)), f(set(b) - set(a))], "The intersection contains only the elements that are in both sets.", "Пересечение содержит только общие элементы.")
@tpl("quadineq")
def _(R):
    p = R.randint(-6, 3); q = p + R.randint(2, 8); b, c = -(p + q), p * q
    bx = "" if b == 0 else f" {'+' if b > 0 else '-'} {co(abs(b))}"; cx = "" if c == 0 else f" {sg(c)}"
    return (f"What is the solution set of $x^2{bx}{cx} < 0$?", f"Решите неравенство: $x^2{bx}{cx} < 0$",
        [f"$({p}, {q})$", rf"$(-\infty, {p}) \cup ({q}, +\infty)$", f"$({-q}, {-p})$" if -q != p else f"$[{p}, {q}]$", rf"$(-\infty, {q})$"],
        f"The roots are ${p}$ and ${q}$. The parabola opens upward, so it is negative between them.", f"Корни ${p}$ и ${q}$. Ветви параболы направлены вверх, она отрицательна между корнями.")
@tpl("normal")
def _(R):
    m = R.randint(4, 20); k = R.randint(1, 4); p = R.choice([1, 15, 2, 25, 3]); P = F(p, 100) if p > 9 else F(p, 10)
    dd = lambda q: f"${float(q):g}$"
    return (rf"$X$ has the normal distribution $N({m}, \sigma^2)$ and $P(X > {m + k}) = {float(P):g}$. What is $P({m - k} < X < {m + k})$?", rf"$X$ имеет нормальное распределение $N({m}, \sigma^2)$, $P(X > {m + k}) = {float(P):g}$. Найдите $P({m - k} < X < {m + k})$.",
        [dd(1 - 2 * P), dd(1 - P), dd(P * 2) if P * 2 != 1 - 2 * P else dd(P), dd(F(1, 2) - P)],
        f"By symmetry both tails equal {float(P):g}, so the middle part is $1 - 2 \\cdot {float(P):g} = {float(1 - 2 * P):g}$.", f"По симметрии оба хвоста равны {float(P):g}, середина $1 - 2 \\cdot {float(P):g} = {float(1 - 2 * P):g}$.")
@tpl("dpoly")
def _(R):
    a, b, c = R.randint(2, 6), R.randint(2, 9), R.randint(1, 9); n = R.randint(3, 5); x = R.choice([1, 2, -1]); v = a * n * x ** (n - 1) - b
    return (f"If $f(x) = {a}x^{n} - {b}x + {c}$, what is $f'({x})$?", f"Дана функция $f(x) = {a}x^{n} - {b}x + {c}$. Найдите $f'({x})$.",
        [d(v), d(v + c), d(a * x ** n - b * x + c) if a * x ** n - b * x + c not in (v, v + c, v + b) else d(v - 1), d(v + b)],
        f"$f'(x) = {a * n}x^{{{n - 1}}} - {b}$, so $f'({x}) = {v}$.", f"$f'(x) = {a * n}x^{{{n - 1}}} - {b}$, поэтому $f'({x}) = {v}$.")
@tpl("tangent")
def _(R):
    a, x0 = R.randint(1, 4), R.choice([-2, -1, 1, 2, 3]); b = R.randint(-5, 5); m = 2 * a * x0 + b; y0 = a * x0 * x0 + b * x0; k = y0 - m * x0
    if m == 0 or k == 0 or b == 0: return None
    f = lambda m, k: f"$y = {co(m)} {sg(k)}$"
    return (f"What is the equation of the line tangent to $y = {co(a, 'x^2')} {'+' if b > 0 else '-'} {co(abs(b))}$ at $x = {x0}$?", f"Напишите уравнение касательной к графику $y = {co(a, 'x^2')} {'+' if b > 0 else '-'} {co(abs(b))}$ в точке $x = {x0}$.",
        [f(m, k), f(m, -k), f(m, y0) if y0 not in (k, -k) else f(m, k + 1), f(-m, k)],
        f"$y'({x0}) = {m}$ and $y({x0}) = {y0}$. The line is $y {sg(-y0) if y0 else ''} = {m}(x {sg(-x0)})$.", f"$y'({x0}) = {m}$, $y({x0}) = {y0}$. Касательная: $y {sg(-y0) if y0 else ''} = {m}(x {sg(-x0)})$.")
@tpl("extrema")
def _(R):
    p = R.randint(-4, 2); q = p + 2 * R.randint(1, 3)
    b, c = -F(3 * (p + q), 2), 3 * p * q
    bx = "" if b == 0 else f" {'+' if b > 0 else '-'} {co(int(abs(b)), 'x^2')}"; cx = "" if c == 0 else f" {'+' if c > 0 else '-'} {co(abs(c))}"
    return (f"At what value of $x$ does $f(x) = x^3{bx}{cx}$ have a local minimum?", f"В какой точке функция $f(x) = x^3{bx}{cx}$ имеет минимум?",
        [d(q), d(p), d(F(p + q, 2)), d(q + 1)],
        f"$f'(x) = 3({'x' if p == 0 else f'(x {sg(-p)})'})({'x' if q == 0 else f'x {sg(-q)}'})$. It changes from negative to positive at $x = {q}$.".replace("3(x)", "3x").replace("((", "(").replace("))", ")"), f"$f'(x) = 3({'x' if p == 0 else f'(x {sg(-p)})'})({'x' if q == 0 else f'x {sg(-q)}'})$. Знак меняется с минуса на плюс в точке $x = {q}$.".replace("3(x)", "3x").replace("((", "(").replace("))", ")"))
@tpl("defint")
def _(R):
    a, b, u = R.randint(1, 4), R.randint(1, 6), R.randint(1, 3); v = a * u ** 3 + b * u
    return (rf"What is $\displaystyle\int_0^{u} ({3 * a}x^2 + {b})\,dx$?", rf"Вычислите: $\displaystyle\int_0^{u} ({3 * a}x^2 + {b})\,dx$",
        [d(v), d(3 * a * u * u + b) if 3 * a * u * u + b != v else d(v + 5), d(a * u ** 3 + b) if u > 1 else d(v + 2), d(6 * a * u) if 6 * a * u not in (v, 3 * a * u * u + b, a * u ** 3 + b, v + 2, v + 5) else d(v + 7)],
        rf"An antiderivative is ${co(a, 'x^3')} + {b}x$. At {u} it equals ${v}$, and at 0 it equals 0.", rf"Первообразная ${co(a, 'x^3')} + {b}x$. При {u} она равна ${v}$, при 0 равна 0.")
@tpl("chain")
def _(R):
    a, b, n = R.randint(2, 6), R.randint(1, 9), R.randint(3, 6)
    return (f"If $y = ({a}x + {b})^{n}$, then $y' =$", f"Найдите производную функции $y = ({a}x + {b})^{n}$.",
        [f"${a * n}({a}x + {b})^{{{n - 1}}}$", f"${n}({a}x + {b})^{{{n - 1}}}$", f"${a * n}({a}x + {b})^{{{n}}}$", f"${n}({a})^{{{n - 1}}}$"],
        f"Derivative of the outside, ${n}(\\dots)^{{{n - 1}}}$, times the derivative of the inside, ${a}$.", f"Производная внешней функции ${n}(\\dots)^{{{n - 1}}}$, умноженная на производную внутренней, ${a}$.")
@tpl("limfac")
def _(R):
    a, b = R.randint(1, 7), R.randint(1, 8); s = b - a
    if s == 0: return None
    return (rf"$\displaystyle\lim_{{x \to {a}}} \frac{{x^2 {'+' if s > 0 else '-'} {co(abs(s))} - {a * b}}}{{x - {a}}}$ is", "",
        [d(a + b), "$0$", d(b - a), "nonexistent"], f"The numerator is $(x - {a})(x + {b})$. Cancel and substitute: ${a} + {b} = {a + b}$.", "")
@tpl("limsin")
def _(R):
    a, b = R.sample(range(2, 9), 2)
    return (rf"$\displaystyle\lim_{{x \to 0}} \frac{{\sin {a}x}}{{{b}x}}$ is", "", [d(F(a, b)), d(F(b, a)), "$1$", "$0$"], rf"$\frac{{\sin {a}x}}{{{a}x}} \to 1$, so the limit is $\frac{{{a}}}{{{b}}}{'' if gcd(a, b) == 1 else ' = ' + fr(F(a, b))}$.", "")
@tpl("liminf")
def _(R):
    a, b = R.sample(range(2, 10), 2); c, e = R.randint(1, 9), R.randint(1, 9)
    return (rf"$\displaystyle\lim_{{x \to \infty}} \frac{{{a}x^2 - {c}x}}{{{b}x^2 + {e}}}$ is", "", [d(F(a, b)), "$0$", r"$\infty$", d(F(-c, e))], "The degrees are equal, so the limit is the ratio of the leading coefficients.", "")
@tpl("cont")
def _(R):
    a, m, b = R.randint(1, 4), R.randint(2, 6), R.randint(-5, 6); k = m * a + b - a * a
    return ("For what value of $k$ is the function continuous at $x = " + str(a) + "$?\n$$f(x) = \\begin{cases} x^2 + k, & x \\le " + str(a) + " \\\\ " + f"{m}x {sg(b)}, & x > {a}" + " \\end{cases}$$", "",
        [d(k), d(m * a + b), d(-k if k else 3), d(k + a * a * 2)], f"The one-sided limits must agree: ${a * a} + k = {m * a + b}$, so $k = {k}$.", "")
@tpl("avgval")
def _(R):
    a, u = R.randint(1, 4), R.randint(2, 4); c = R.randint(1, 6); v = a * u * u + c
    return (f"What is the average value of $f(x) = {3 * a}x^2 + {c}$ on the interval $[0, {u}]$?", "", [d(v), d(v * u) if u > 1 else d(v + 4), d(3 * a * u * u + c), d(F(3 * a * u * u + 2 * c, 2))],
        rf"$\frac{{1}}{{{u}}}\int_0^{u} ({3 * a}x^2 + {c})\,dx = \frac{{1}}{{{u}}} \cdot {a * u ** 3 + c * u} = {v}$.", "")
@tpl("areabt")
def _(R):
    m = R.randint(2, 9); v = F(m ** 3, 6)
    return (f"What is the area of the region enclosed by $y = {m}x$ and $y = x^2$?", "", [d(v), d(F(m ** 3, 3)), d(F(m ** 3, 2)), d(F(m * m, 2)) if F(m * m, 2) not in (v, F(m ** 3, 3), F(m ** 3, 2)) else d(v + 1)],
        rf"They meet at 0 and {m}. $\int_0^{m} ({m}x - x^2)\,dx = {fr(F(m ** 3, 2))} - {fr(F(m ** 3, 3))} = {fr(v)}$.", "")
@tpl("volrev")
def _(R):
    u, k = R.randint(2, 6), R.randint(1, 3); v = F(k * u * u, 2); f = lambda q: "$" + ("" if q == 1 else fr(q)) + r"\pi$"
    return (rf"The region under $y = \sqrt{{{'' if k == 1 else k}x}}$ from $x = 0$ to $x = {u}$ is revolved about the $x$-axis. What is the volume?", "", [f(v), f(2 * v), d(v), f(v / 2)],
        rf"Disks: $\pi \int_0^{u} {'' if k == 1 else k}x\,dx = {fr(v)}\pi$.", "")
@tpl("particle")
def _(R):
    p = R.randint(1, 3); q = p + 2 * R.randint(1, 2); b = 3 * (p + q) // 2; c = 3 * p * q
    return (f"A particle moves along the $x$-axis with position $s(t) = t^3 - {b}t^2 + {c}t$. At what times is it at rest?", "", [f"$t = {p}$ and $t = {q}$", f"$t = {q}$ only", f"$t = {fr(F(p + q, 2))}$ only", f"$t = 0$ and $t = {q}$"],
        f"$v(t) = 3t^2 - {2 * b}t + {c} = 3(t - {p})(t - {q})$. It is zero at both times.", "")
@tpl("related")
def _(R):
    r, k = R.randint(3, 12), R.randint(2, 5)
    return (f"The radius of a circle increases at {k} centimeters per second. How fast, in square centimeters per second, is the area increasing when the radius is {r} centimeters?", "",
        [rf"${2 * r * k}\pi$", rf"${r * r * k}\pi$" if r != 2 else r"$\pi$", rf"${r * k}\pi$", rf"${2 * r}\pi$"], rf"$\frac{{dA}}{{dt}} = 2\pi r\frac{{dr}}{{dt}} = 2\pi \cdot {r} \cdot {k} = {2 * r * k}\pi$.", "")
@tpl("linapp")
def _(R):
    n = R.randint(3, 10); s = n * n; e = R.choice([1, 2, -1]); v = n + F(e, 2 * n)
    return (rf"Use the line tangent to $y = \sqrt{{x}}$ at $x = {s}$ to approximate $\sqrt{{{s + e}}}$.", "", [d(v), d(n + F(e, n)), d(n - F(e, 2 * n)), d(n + F(1, 2 * s)) if n + F(1, 2 * s) != v else d(n + 1)],
        rf"The slope is $\frac{{1}}{{2\sqrt{{{s}}}}} = \frac{{1}}{{{2 * n}}}$, so $\sqrt{{{s + e}}} \approx {n} {'+' if e > 0 else '-'} {abs(e) if abs(e) != 1 else 1} \cdot \frac{{1}}{{{2 * n}}} = {fr(v)}$.", "")
@tpl("decay")
def _(R):
    h = R.choice([4, 5, 8, 10, 12]); a = R.choice([80, 160, 240, 320]); k = R.randint(2, 4)
    return (f"A substance has a half-life of {h} days. How much of a {a}-gram sample is left after {h * k} days?", "", [f"{d(q)} grams" for q in (F(a, 2 ** k), F(a, 2 * k) if 2 * k != 2 ** k else F(a, 2 ** (k + 1)), F(a, 2 ** (k - 1)), F(a, k * 3))],
        f"{h * k} days is {k} half-lives: ${a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{k} = {fr(F(a, 2 ** k))}$.", "")
@tpl("sepvar")
def _(R):
    k, c = R.randint(2, 6), R.randint(2, 9)
    return (rf"If $\dfrac{{dy}}{{dx}} = {k}y$ and $y(0) = {c}$, then $y =$", "", [f"${c}e^{{{k}x}}$", f"${k}e^{{{c}x}}$" if k != c else "$e^{x}$", f"$e^{{{k}x}} + {c - 1}$", f"${c} + {k}x$"],
        rf"Separate: $\frac{{dy}}{{y}} = {k}\,dx$, so $y = Ae^{{{k}x}}$ and $A = y(0) = {c}$.", "")
@tpl("usub")
def _(R):
    a, n = R.randint(1, 9), R.randint(2, 5)
    return (rf"$\displaystyle\int 2x(x^2 + {a})^{n}\,dx =$", "", [rf"$\frac{{(x^2 + {a})^{{{n + 1}}}}}{{{n + 1}}} + C$", rf"$(x^2 + {a})^{{{n + 1}}} + C$", rf"$\frac{{x^2(x^2 + {a})^{{{n + 1}}}}}{{{n + 1}}} + C$", rf"${n}(x^2 + {a})^{{{n - 1}}} + C$"],
        rf"Let $u = x^2 + {a}$, $du = 2x\,dx$: $\int u^{n}\,du = \frac{{u^{{{n + 1}}}}}{{{n + 1}}}$.", "")
@tpl("ftc")
def _(R):
    n, a = R.randint(2, 4), R.randint(1, 5)
    return (rf"If $g(x) = \displaystyle\int_{a}^{{x^2}} \sqrt{{t^{n} + 1}}\,dt$, then $g'(x) =$", "", [rf"$2x\sqrt{{x^{{{2 * n}}} + 1}}$", rf"$\sqrt{{x^{{{2 * n}}} + 1}}$", rf"$2x\sqrt{{x^{{{n}}} + 1}}$", rf"$\sqrt{{x^{{{n}}} + 1}}$"],
        r"Substitute the upper limit for $t$ and multiply by its derivative, $2x$.", "")
@tpl("riemann")
def _(R):
    ys = [R.randint(1, 9) for _ in range(4)]; w = R.choice([1, 2, 3]); xs = [i * w for i in range(4)]; L, Rr = w * sum(ys[:3]), w * sum(ys[1:])
    if L == Rr: return None
    tz = F(L + Rr, 2)
    return (f"| $x$ | {' | '.join(map(str, xs))} |\n|---|---|---|---|---|\n| $f(x)$ | {' | '.join(map(str, ys))} |\n\n" + rf"Approximate $\int_0^{{{xs[3]}}} f(x)\,dx$ with a left Riemann sum with three equal subintervals.", "", [d(L), d(Rr), d(tz), d(w * sum(ys))],
        f"Width {w}, left values {ys[0]}, {ys[1]}, {ys[2]}: ${w} \\cdot {sum(ys[:3])} = {L}$.", "")
@tpl("mvt")
def _(R):
    a = R.randint(1, 5); u = R.randint(2, 8)
    return (f"What value of $c$ satisfies the mean value theorem for $f(x) = {co(a, 'x^2')} + 3$ on $[0, {u}]$?", "", [d(F(u, 2)), d(F(u, 3)), d(F(u, 4)), d(F(a * u, 2)) if a not in (1,) and F(a * u, 2) not in (F(u, 3), F(u, 4)) else d(u)],
        rf"The average rate of change is ${fr(F(a * u))}$. Solve ${2 * a}c = {a * u}$: $c = {fr(F(u, 2))}$.", "")
@tpl("concave")
def _(R):
    k = R.randint(1, 5)
    return (f"The graph of $y = x^3 - {3 * k}x^2 + 5$ is concave up on which interval?", "", [rf"$({k}, \infty)$", rf"$(-\infty, {k})$", f"$(0, {2 * k})$", rf"$({2 * k}, \infty)$"], f"$y'' = 6x - {6 * k}$ is positive when $x > {k}$.", "")
@tpl("secondd")
def _(R):
    a, n = R.randint(2, 5), R.randint(3, 5)
    return (f"If $y = {a}x^{n}$, then $y'' =$", "", [f"${a * n * (n - 1)}x^{{{n - 2}}}$".replace("x^{1}", "x"), f"${a * n}x^{{{n - 1}}}$", f"${a * n * n}x^{{{n - 2}}}$".replace("x^{1}", "x"), f"${a * n * (n - 1)}x^{{{n - 1}}}$"], f"$y' = {a * n}x^{{{n - 1}}}$. Differentiate once more.", "")
@tpl("implicit")
def _(R):
    a, b, c = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (6, 8, 10), (8, 6, 10)])
    return (rf"If $x^2 + y^2 = {c * c}$, what is $\dfrac{{dy}}{{dx}}$ at the point $({a}, {b})$?", "", [d(F(-a, b)), d(F(a, b)), d(F(-b, a)), d(F(b, a))], rf"$2x + 2y\frac{{dy}}{{dx}} = 0$, so $\frac{{dy}}{{dx}} = -\frac{{x}}{{y}} = {fr(F(-a, b))}$.", "")
@tpl("lhop")
def _(R):
    a, b = R.sample(range(2, 9), 2)
    return (rf"$\displaystyle\lim_{{x \to 0}} \frac{{e^{{{a}x}} - 1}}{{\sin {b}x}}$ is", "", [d(F(a, b)), d(F(b, a)), "$1$", "$0$"], rf"The form is $\frac{{0}}{{0}}$. Differentiate top and bottom: $\frac{{{a}e^{{{a}x}}}}{{{b}\cos {b}x}} \to {fr(F(a, b))}$.", "")
@tpl("work")
def _(R):
    a, b = R.choice([(3, 6), (4, 12), (6, 12), (10, 15), (12, 24), (20, 30), (5, 20)]); t = 1 / (F(1, a) + F(1, b))
    return ("", f"Один кран наполняет бак за {a} мин, другой за {b} мин. За сколько минут они наполнят бак вместе?", [d(t), d(F(a + b, 2)), d(a + b), d(b - a) if b - a not in (t, a + b) else d(t + 3)],
        "", rf"За минуту: $\frac{{1}}{{{a}}} + \frac{{1}}{{{b}}} = \frac{{1}}{{{fr(t)}}}$ бака, значит нужно ${fr(t)}$ минут.")
@tpl("units")
def _(R):
    v = R.choice([18, 36, 54, 90, 108, 126, 144])
    return ("", f"Скорость {v} км/ч. Чему она равна в метрах в секунду?", [d(F(v * 10, 36)), d(F(v, 10)), d(F(v * 36, 10)), d(F(v, 6))], "", rf"${v} \cdot 1000 : 3600 = {fr(F(v * 10, 36))}$ м/с. Короче: разделить на 3,6.")
@tpl("pattern")
def _(R):
    a, k, c = R.randint(1, 5), R.choice([2, 3]), R.choice([1, 2, 3, -1]); s = [a]
    for _ in range(4): s.append(s[-1] * k + c)
    return ("", f"Найдите следующее число ряда: {', '.join(map(str, s[:4]))}, …", [d(s[4]), d(s[4] - c), d(s[3] + s[3] - s[2]), d(s[4] + k)], "", f"Каждое число умножают на {k} и {'прибавляют ' + str(c) if c > 0 else 'вычитают ' + str(-c)}: ${s[3]} \\cdot {k} {sg(c)} = {s[4]}$.")
@tpl("rect")
def _(R):
    a, k = R.randint(3, 12), R.choice([2, 3, 4]); P = 2 * (a + a * k); S = a * a * k
    return (f"The length of a rectangle is {k} times its width, and its perimeter is {P}. What is its area?", f"Длина прямоугольника в {k} раза больше ширины, периметр {P} см. Найдите площадь в см².", [d(S), d(P * k) if P * k != S else d(S + 4), d(F(P * P, 16)), d(a + a * k) if a + a * k != S else d(S + 9)],
        f"Let the width be $w$: ${2 * (k + 1)}w = {P}$, $w = {a}$. The area is ${a} \\cdot {a * k} = {S}$.", f"Пусть ширина $x$: ${2 * (k + 1)}x = {P}$, $x = {a}$. Площадь ${a} \\cdot {a * k} = {S}$.")
@tpl("table")
def _(R):
    base = [R.randrange(20, 60, 5) for _ in range(5)]; i, j = R.sample(range(5), 2)
    if base[i] == base[j]: return None
    D = ["Пн", "Вт", "Ср", "Чт", "Пт"]; full = ["понедельник", "вторник", "среду", "четверг", "пятницу"]; p = F(abs(base[j] - base[i]) * 100, base[i])
    if p.denominator != 1: return None
    w = "больше" if base[j] > base[i] else "меньше"; q = F(abs(base[j] - base[i]) * 100, base[j])
    return ("", "| День | " + " | ".join(D) + " |\n|---|---|---|---|---|---|\n| Продано | " + " | ".join(map(str, base)) + f" |\n\nНа сколько процентов в {full[j]} продали {w}, чем в {full[i]}?".replace("чем в вторник", "чем во вторник").replace("в вторник", "во вторник"),
        [f"{p}%", f"{abs(base[j] - base[i])}%", f"{round(q)}%", f"{p + 10}%"], "", rf"Разница {abs(base[j] - base[i])}. Сравниваем с тем днём, который стоит после «чем»: $\frac{{{abs(base[j] - base[i])}}}{{{base[i]}}} = {p}\%$.")
@tpl("domain")
def _(R):
    a, k = R.randint(2, 6), R.randint(-6, 8); b = a * k
    return (rf"What is the domain of $f(x) = \sqrt{{{a}x {sg(-b)}}}$?", rf"Найдите область определения функции $y = \sqrt{{{a}x {sg(-b)}}}$.", [rf"$[{k}, +\infty)$", rf"$({k}, +\infty)$", rf"$(-\infty, {k}]$", rf"$[{-k if k else 1}, +\infty)$"],
        rf"The expression under the root must not be negative: ${a}x \ge {b}$, so $x \ge {k}$.", rf"Выражение под корнем неотрицательно: ${a}x \ge {b}$, $x \ge {k}$.")
@tpl("trigval")
def _(R):
    V = {30: (r"\frac{1}{2}", r"\frac{\sqrt{3}}{2}"), 45: (r"\frac{\sqrt{2}}{2}",) * 2, 60: (r"\frac{\sqrt{3}}{2}", r"\frac{1}{2}")}
    a = R.choice([120, 135, 150, 210, 225, 240, 300, 315, 330]); fn = R.choice([0, 1]); ref = min(a % 180, 180 - a % 180)
    s = (a > 180) if fn == 0 else (90 < a < 270); v = V[ref][fn]; o = V[ref][1 - fn] if ref != 45 else r"\frac{1}{2}"; n = [r"\sin", r"\cos"][fn]; m = "-" if s else ""; w = "" if s else "-"
    return (rf"What is the value of ${n} {a}^\circ$?", rf"Вычислите ${n} {a}^\circ$.", [f"${m}{v}$", f"${w}{v}$", f"${m}{o}$", f"${w}{o}$"],
        rf"The reference angle is {deg(ref)}, and ${n}$ is {'negative' if s else 'positive'} in this quadrant.", rf"Острый угол приведения {deg(ref)}, в этой четверти ${n}$ {'отрицателен' if s else 'положителен'}.")
@tpl("rhombus")
def _(R):
    a, b, c = R.choice([(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15)])
    return ("", f"Диагонали ромба равны {2 * a} см и {2 * b} см. Найдите периметр ромба.", [f"{4 * c} см", f"{2 * (a + b) * 2} см", f"{c} см", f"{2 * a * b} см"], "", rf"Половины диагоналей {a} и {b}, сторона $\sqrt{{{a * a} + {b * b}}} = {c}$. Периметр $4 \cdot {c} = {4 * c}$ см.")
@tpl("dist")
def _(R):
    a, b, c = R.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10)]); x, y = R.randint(-5, 5), R.randint(-5, 5)
    return (f"What is the distance between the points $({x}, {y})$ and $({x + a}, {y - b})$?", f"Найдите расстояние между точками $({x}; {y})$ и $({x + a}; {y - b})$.", [d(c), d(a + b), d(abs(b - a)), d(c * c)],
        rf"$\sqrt{{{a}^2 + {b}^2}} = \sqrt{{{c * c}}} = {c}$.", rf"$\sqrt{{{a}^2 + {b}^2}} = \sqrt{{{c * c}}} = {c}$.")

COURSES = {
 "sat-math": ("en", 10, {"1.1": ["lin1", "linfrac"], "1.2": ["linefn"], "1.3": ["slope", "perp"], "1.4": ["system"], "1.5": ["ineq"], "2.1": ["factor", "powers"], "2.2": ["quadroots", "disc"], "2.3": ["vertex", "growth"],
   "3.1": ["ratio", "rate"], "3.2": ["percent"], "3.3": ["mean", "median"], "3.4": ["linefn"], "3.5": ["prob1"], "3.6": ["moe"], "4.1": ["volume", "rect"], "4.2": ["angles"], "4.3": ["pyth", "trig"], "4.4": ["circle", "arc"]}),
 "csca-math": ("en", 10, {"1.1": ["sets"], "1.2": ["quadineq", "ineq"], "2.1": ["domain", "vertex"], "2.2": ["logs", "expeq"], "2.3": ["trigval", "trig"], "2.4": ["arith", "asum", "geom"], "2.5": ["dpoly", "tangent", "extrema"],
   "3.1": ["circle", "perp"], "3.2": ["ellipse"], "3.3": ["vec"], "3.4": ["complex"], "3.5": ["volume"], "4.1": ["prob2", "comb"], "4.2": ["variance", "mean"], "4.3": ["normal"]}),
 "ent-math": ("ru", 9, {"1.1": ["powers", "roots"], "1.2": ["factor"], "1.3": ["logs"], "2.1": ["quadroots", "quadineq", "disc"], "2.2": ["expeq"], "2.3": ["system"], "2.4": ["trigval"], "3.1": ["domain", "vertex"], "3.2": ["dpoly", "extrema", "tangent", "chain"], "3.3": ["defint"], "3.4": ["arith", "asum", "geom"],
   "4.1": ["pyth", "angles"], "4.2": ["rhombus", "arc"], "4.3": ["vec", "dist"], "4.4": ["volume"], "5.1": ["comb"], "5.2": ["prob1", "prob2", "median"]}),
 "ent-mathlit": ("ru", 9, {"1.1": ["percent", "ratio", "growth"], "1.2": ["work", "rate"], "1.3": ["units"], "2.1": ["table"], "2.2": ["mean", "median"], "2.3": ["prob1"], "3.1": ["pattern"], "3.2": ["rect"]}),
 "ap-calculus-ab": ("en", 9, {"1.1": ["riemann"], "1.2": ["limfac"], "1.3": ["limsin"], "1.4": ["cont"], "1.5": ["liminf"], "2.1": ["tangent"], "2.2": ["dpoly"], "2.3": ["tangent"], "2.4": ["dpoly"], "3.1": ["chain"], "3.2": ["implicit"], "3.3": ["linapp"], "3.4": ["secondd"],
   "4.1": ["particle"], "4.2": ["related"], "4.3": ["linapp"], "4.4": ["lhop"], "5.1": ["mvt"], "5.2": ["extrema"], "5.3": ["concave"], "5.4": ["rect"], "6.1": ["riemann"], "6.2": ["defint", "ftc"], "6.3": ["defint"], "6.4": ["usub"], "7.1": ["sepvar"], "7.2": ["sepvar"], "7.3": ["decay"], "8.1": ["avgval"], "8.2": ["particle"], "8.3": ["areabt"], "8.4": ["volrev"]}),
}
# Topics whose generator above would be off-topic get handwritten questions instead (see extra.py).
SKIP = {("ap-calculus-ab", t) for t in ("1.1", "2.1", "2.3", "2.4", "3.3", "5.4", "7.1", "8.2")} | {("sat-math", "3.4")}

def run(course):
    lang, count, topics = COURSES[course]; out = []; seen = set(); i = 0
    for topic, names in topics.items():
        if (course, topic) in SKIP: continue
        for name in names:
            R = random.Random(f"{course}{topic}{name}"); made = tries = 0
            while made < count and tries < 400:
                tries += 1; r = T[name](R)
                if not r: continue
                en, ru, ch, ee, er = r; s, e = (en, ee) if lang == "en" else (ru, er)
                ch = [c.split("|")[0 if lang == "en" else 1] if "|" in c else c for c in ch]
                if lang == "ru": ch = [c.replace(r"+\infty)", r"+\infty)") for c in ch]
                if s in seen or len(set(ch)) < 4: continue
                assert s and e, (name, lang)
                seen.add(s); made += 1; i += 1
                out.append((topic, 1 if name in ("lin1", "slope", "sets", "powers", "arith", "dpoly", "pyth", "units", "mean", "quadroots") else 2, s, ch, e))
    return out
if __name__ == "__main__":
    for c in COURSES:
        o = run(c); print(c, len(o))
        for it in random.Random(4).sample(o, 4): print("  ", it)
