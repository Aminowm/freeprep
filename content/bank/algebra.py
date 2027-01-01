"""Linear and quadratic algebra: SAT, CSCA, ЕНТ."""
from .core import *
from math import gcd, isqrt

SOLVE = L("Solve the equation: ", "Решите уравнение: ", "Теңдеуді шешіңіз: ")
SO = L(", so ", ", значит, ", ", сондықтан ")
VALX = lambda eq: L(f"If {eq}, what is the value of $x$?", f"Решите уравнение: {eq}", f"Теңдеуді шешіңіз: {eq}")
nz = lambda R, a, b: R.choice([i for i in range(a, b + 1) if i])

@tpl("lin_both", 1)
def _(R):
    x = R.randint(-9, 12); a = R.randint(3, 9); c = R.randint(1, a - 1); b = nz(R, -15, 15); e = a * x + b - c * x
    return mc(VALX(f"${co(a)} {sg(b)} = {co(c)} {sg(e)}$"), x, [-x, F(e + b, a - c), F(e - b, a + c)],
        L("Move the $x$ terms to one side", "Соберём $x$ слева, числа справа", "$x$ бар мүшелерді солға, сандарды оңға жинаймыз") + f": ${co(a - c)} = {e} {sg(-b)} = {e - b}$, $x = {x}$.")
@tpl("lin_frac", 1)
def _(R):
    p, q = R.choice([(2, 3), (3, 4), (2, 5), (3, 5), (5, 6), (4, 7), (3, 7), (5, 8)]); k = R.randint(2, 9); b = R.randint(2, 15); x = q * k
    return mc(VALX(rf"$\frac{{{p}}}{{{q}}}x + {b} = {p * k + b}$"), x, [F(p * k * p, q), p * k, F((p * k + 2 * b) * q, p)],
        L(f"Subtract {b} from both sides", f"Вычтем {b} из обеих частей", f"Екі жағынан да {b} санын азайтамыз") + rf": $\frac{{{p}}}{{{q}}}x = {p * k}$. " + L("Multiply by the reciprocal", "Умножим на обратную дробь", "Кері бөлшекке көбейтеміз") + rf": $x = {p * k} \cdot \frac{{{q}}}{{{p}}} = {x}$.")
@tpl("lin_paren", 2)
def _(R):
    x = R.randint(-6, 10); a = R.randint(2, 6); b = nz(R, -7, 7); c = R.randint(2, 7)
    if c == a: return None
    e = a * (x + b) - c * x
    return mc(VALX(f"${a}(x {sg(b)}) = {co(c)} {sg(e)}$"), x, [F(e - b, a - c), -x, F(e + a * b, a - c)],
        L("Open the brackets", "Раскроем скобки", "Жақшаны ашамыз") + f": ${co(a)} {sg(a * b)} = {co(c)} {sg(e)}$. " + L("Then", "Тогда", "Сонда") + f" ${co(a - c)} = {e - a * b}$, $x = {x}$.")
@tpl("lin_expr", 2)
def _(R):
    a = R.randint(2, 7); b = nz(R, -9, 9); v = R.randint(3, 30); k = R.randint(2, 5); m = nz(R, -6, 6)
    return mc(L(f"If ${co(a)} {sg(b)} = {v}$, what is the value of ${co(a * k)} {sg(b * k + m)}$?", f"Известно, что ${co(a)} {sg(b)} = {v}$. Найдите значение выражения ${co(a * k)} {sg(b * k + m)}$.", f"${co(a)} {sg(b)} = {v}$ екені белгілі. ${co(a * k)} {sg(b * k + m)}$ өрнегінің мәнін табыңыз."),
        v * k + m, [v * k, v * k - m, v + m], L("You do not need $x$", "Искать $x$ не нужно", "$x$-ті іздеудің қажеті жоқ") + f": ${co(a * k)} {sg(b * k + m)} = {k}({co(a)} {sg(b)}) {sg(m)} = {k} \\cdot {v} {sg(m)} = {v * k + m}$.")
@tpl("lin_inf", 3)
def _(R):
    a = R.randint(2, 9); b = R.randint(1, 9); k = R.randint(2, 6)
    return mc(L(f"In the equation $a({co(b)} + {k}) = {a * b}x + {a * k}$, $a$ is a constant. For what value of $a$ does the equation have infinitely many solutions?", f"При каком значении $a$ уравнение $a({co(b)} + {k}) = {a * b}x + {a * k}$ имеет бесконечно много решений?", f"$a$-ның қандай мәнінде $a({co(b)} + {k}) = {a * b}x + {a * k}$ теңдеуінің шексіз көп шешімі бар?"),
        a, [a * b, F(a * k, b), a * k], L("Both sides must be the same expression", "Обе части должны совпадать при любом $x$", "Кез келген $x$ үшін екі жағы бірдей болуы керек") + f": ${a * b}x + {a * k} = {a}({co(b)} + {k})$, $a = {a}$.", pos=1)
@tpl("lin_none", 3)
def _(R):
    a = R.randint(2, 9); b = nz(R, -12, 12); c = nz(R, -12, 12); k = R.randint(2, 4)
    if b * k == c: return None
    return mc(L(f"In the equation $kx {sg(c)} = {k}({co(a)} {sg(b)})$, $k$ is a constant. For what value of $k$ does the equation have no solution?", f"При каком значении $k$ уравнение $kx {sg(c)} = {k}({co(a)} {sg(b)})$ не имеет решений?", f"$k$-ның қандай мәнінде $kx {sg(c)} = {k}({co(a)} {sg(b)})$ теңдеуінің шешімі жоқ?"),
        a * k, [a, k, -a * k], L("There is no solution when the coefficients of $x$ are equal and the numbers are not", "Решений нет, когда коэффициенты при $x$ равны, а свободные члены разные", "$x$-тің коэффициенттері тең, ал бос мүшелері әртүрлі болса, шешім жоқ") + f": ${k}({co(a)} {sg(b)}) = {a * k}x {sg(k * b)}$, $k = {a * k}$, ${c} \\ne {k * b}$.", pos=1)
@tpl("lin_twofrac", 3)
def _(R):
    a, b = R.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 6), (4, 5)]); t = R.randint(1, 5); x = a * b * t // gcd(a, b); s = x // a + x // b
    return mc(VALX(rf"$\frac{{x}}{{{a}}} + \frac{{x}}{{{b}}} = {s}$"), x, [F(s * (a + b), 2), F(s, a + b), s * a],
        L(f"Multiply both sides by {a * b}", f"Умножим обе части на {a * b}", f"Екі жағын да {a * b} санына көбейтеміз") + f": ${b}x + {a}x = {s * a * b}$, ${a + b}x = {s * a * b}$, $x = {x}$.")
@tpl("literal", 2)
def _(R):
    k = R.choice([2, 3, 4, 5]); V, a, b = R.choice([("P", "l", "w"), ("S", "a", "h"), ("T", "m", "n"), ("A", "p", "q"), ("C", "u", "v"), ("M", "r", "t")])
    return mc(L(f"The formula ${V} = {k}{a} + {k}{b}$ relates ${V}$, ${a}$ and ${b}$. Which equation gives ${a}$ in terms of ${V}$ and ${b}$?", f"Выразите ${a}$ из формулы ${V} = {k}{a} + {k}{b}$.", f"${V} = {k}{a} + {k}{b}$ формуласынан ${a}$ айнымалысын өрнектеңіз."),
        rf"${a} = \frac{{{V}}}{{{k}}} - {b}$", [rf"${a} = \frac{{{V} - {b}}}{{{k}}}$", rf"${a} = {V} - {k}{b}$", rf"${a} = \frac{{{V}}}{{{k}}} + {b}$"],
        L("Divide everything by", "Разделим всё на", "Барлығын бөлеміз:") + f" {k}: $\\frac{{{V}}}{{{k}}} = {a} + {b}$. " + L("Then subtract", "Затем вычтем", "Содан кейін азайтамыз:") + f" ${b}$.")
@tpl("lin_word", 2)
def _(R):
    fee = R.choice([15, 20, 25, 30, 40]); rate = R.randint(4, 12); n = R.randint(3, 12); tot = fee + rate * n
    return mc(L(rf"A bike rental costs \${fee} plus \${rate} per hour. Aida paid \${tot}. For how many hours did she rent the bike?", f"Прокат велосипеда стоит {fee} долларов сразу и ещё {rate} долларов за каждый час. Аида заплатила {tot} долларов. На сколько часов она взяла велосипед?", f"Велосипед жалдау бірден {fee} доллар және әр сағатына тағы {rate} доллар тұрады. Аида барлығы {tot} доллар төледі. Ол велосипедті неше сағатқа алды?"),
        n, [F(tot, rate), n + 2, F(tot, rate + fee) + 3], f"${fee} + {rate}h = {tot}$, ${rate}h = {tot - fee}$, $h = {n}$.", pos=1)
@tpl("lin_consec", 2)
def _(R):
    m = R.randint(7, 60); step = R.choice([1, 2]); n = 3; s = 3 * m
    w = (("consecutive integers", "последовательных целых чисел", "қатар келген бүтін санның"), ("consecutive even integers", "последовательных чётных чисел", "қатар келген жұп санның"), ("consecutive odd integers", "последовательных нечётных чисел", "қатар келген тақ санның"))[0 if step == 1 else 1 if m % 2 == 0 else 2]
    return mc(L(f"The sum of three {w[0]} is {s}. What is the greatest of them?", f"Сумма трёх {w[1]} равна {s}. Найдите наибольшее из них.", f"Үш {w[2]} қосындысы {s}. Олардың ең үлкенін табыңыз."),
        m + step, [m, m - step, m + 2 * step], L("The middle number is the sum divided by 3", "Среднее число равно сумме, делённой на 3", "Ортаңғы сан қосындының үштен біріне тең") + f": ${s} : 3 = {m}$. ${m} + {step} = {m + step}$.", pos=1)

# ---- functions ----
@tpl("fn_eval", 1)
def _(R):
    m = nz(R, -6, 7); b = nz(R, -12, 12); k = R.randint(-6, 9)
    return mc(L(f"The function $f$ is defined by $f(x) = {co(m)} {sg(b)}$. What is the value of $f({k})$?", f"Дана функция $f(x) = {co(m)} {sg(b)}$. Найдите $f({k})$.", f"$f(x) = {co(m)} {sg(b)}$ функциясы берілген. $f({k})$ мәнін табыңыз."),
        m * k + b, [m * k - b, m * k, m + k + b], f"$f({k}) = {fr(m)} \\cdot {pr(k)} {sg(b)} = {m * k + b}$.")
@tpl("fn_find", 1)
def _(R):
    m = nz(R, -6, 7); b = nz(R, -12, 12); x = R.randint(-5, 9); v = m * x + b
    return mc(L(f"For the function $f(x) = {co(m)} {sg(b)}$, what value of $x$ gives $f(x) = {v}$?", f"При каком $x$ функция $f(x) = {co(m)} {sg(b)}$ принимает значение {v}?", f"$x$-тің қандай мәнінде $f(x) = {co(m)} {sg(b)}$ функциясының мәні {v} болады?"),
        x, [m * v + b, -x, F(v + b, m)], f"${co(m)} {sg(b)} = {v}$, ${co(m)} = {v - b}$, $x = {x}$.")
@tpl("fn_two", 2)
def _(R):
    m = nz(R, -5, 6); b = nz(R, -9, 9); k = R.randint(3, 9)
    return mc(L(f"The linear function $f$ satisfies $f(0) = {b}$ and $f(1) = {m + b}$. What is $f({k})$?", f"Линейная функция $f$ такова, что $f(0) = {b}$ и $f(1) = {m + b}$. Найдите $f({k})$.", f"$f$ сызықтық функциясы үшін $f(0) = {b}$ және $f(1) = {m + b}$. $f({k})$ мәнін табыңыз."),
        m * k + b, [m * k, (m + b) * k, m * k - b], L(f"$f(0)$ is the constant term ${b}$. The slope is", f"$f(0)$ это свободный член, ${b}$. Угловой коэффициент", f"$f(0)$ бос мүше, ${b}$. Бұрыштық коэффициент") + f" ${m + b} - {pr(b)} = {m}$. $f({k}) = {m} \\cdot {k} {sg(b)} = {m * k + b}$.")
@tpl("fn_table", 2)
def _(R):
    m = nz(R, -5, 6); b = nz(R, -9, 12); x0 = R.randint(0, 3); st = R.randint(1, 3); xs = [x0 + i * st for i in range(4)]
    tab = "\n\n| $x$ | " + " | ".join(map(str, xs)) + " |\n|" + "---|" * 5 + "\n| $f(x)$ | " + " | ".join(str(m * x + b) for x in xs) + " |\n\n"
    eq = lambda p, q: f"$f(x) = {poly([p, q])}$"
    return mc(L("The table shows values of a linear function $f$." + tab + "Which equation defines $f$?", "В таблице даны значения линейной функции $f$." + tab + "Какой формулой она задана?", "Кестеде $f$ сызықтық функциясының мәндері берілген." + tab + "Функция қандай формуламен берілген?"),
        eq(m, b), [eq(m * st, b) if st > 1 else eq(m, b + m), eq(m, m * xs[0] + b) if xs[0] else eq(-m, b), eq(b, m), eq(m, -b)],
        L("Slope", "Угловой коэффициент", "Бұрыштық коэффициент") + rf": $\frac{{{m * xs[1] + b} - {pr(m * xs[0] + b)}}}{{{xs[1]} - {xs[0]}}} = {m}$. " + L("Constant term", "Свободный член", "Бос мүше") + f": ${m * xs[0] + b} - {pr(m)} \\cdot {xs[0]} = {b}$.")
@tpl("fn_mean", 1)
def _(R):
    a = R.randint(20, 90); m = R.randint(2, 15); i = R.randint(0, 3)
    c = [("A plant is {a} centimeters tall when it is bought, and $h(w) = {m}w + {a}$ gives its height in centimeters after $w$ weeks.", "Высота растения при покупке {a} см, а формула $h(w) = {m}w + {a}$ даёт высоту в сантиметрах через $w$ недель.", "Өсімдіктің сатып алғандағы биіктігі {a} см, ал $h(w) = {m}w + {a}$ формуласы $w$ аптадан кейінгі биіктігін сантиметрмен береді.", "week", "неделю", "аптасына", "centimeters", "сантиметров", "сантиметр"),
         ("The function $C(w) = {m}w + {a}$ gives the total cost in dollars of a gym card used for $w$ months.", "Функция $C(w) = {m}w + {a}$ показывает полную цену абонемента в долларах за $w$ месяцев.", "$C(w) = {m}w + {a}$ функциясы $w$ айға алынған абонементтің толық бағасын доллармен көрсетеді.", "month", "месяц", "айына", "dollars", "долларов", "доллар"),
         ("A tank is being filled. $V(w) = {m}w + {a}$ gives the volume of water in liters after $w$ minutes.", "Бак наполняют водой. $V(w) = {m}w + {a}$ показывает объём воды в литрах через $w$ минут.", "Бакқа су құйылып жатыр. $V(w) = {m}w + {a}$ формуласы $w$ минуттан кейінгі су көлемін литрмен көрсетеді.", "minute", "минуту", "минутына", "liters", "литров", "литр"),
         ("The function $S(w) = {m}w + {a}$ gives the number of pages Dana has read after $w$ days.", "Функция $S(w) = {m}w + {a}$ показывает, сколько страниц прочитала Дана через $w$ дней.", "$S(w) = {m}w + {a}$ функциясы Дананың $w$ күннен кейін неше бет оқығанын көрсетеді.", "day", "день", "күніне", "pages", "страниц", "бет")][i]
    s = L(c[0].format(a=a, m=m) + f" What does {m} mean?", c[1].format(a=a, m=m) + f" Что означает число {m}?", c[2].format(a=a, m=m) + f" {m} саны нені білдіреді?")
    return mc(s, L(f"The increase for each {c[3]}: {m} {c[6]}", f"Прирост за каждую единицу времени, то есть за {c[4]}: {m} {c[7]}", f"{c[5].capitalize()} өсу шамасы: {m} {c[8]}"),
        [L(f"The value at the start: {m} {c[6]}", f"Начальное значение: {m} {c[7]}", f"Бастапқы мән: {m} {c[8]}"), L(f"The value after one {c[3]}: {m} {c[6]}", f"Полное значение через один шаг: {m} {c[7]}", f"Бір қадамнан кейінгі толық мән: {m} {c[8]}"), L(f"The number of {c[3]}s: {m}", f"Число прошедших шагов: {m}", f"Өткен қадамдар саны: {m}")],
        L(f"The coefficient of $w$ shows how much the value changes when $w$ grows by 1. The starting value is {a}.", f"Коэффициент при $w$ показывает, на сколько меняется величина, когда $w$ растёт на 1. Начальное значение {a}.", f"$w$-ның коэффициенті $w$ бірге артқанда шаманың қаншаға өзгеретінін көрсетеді. Бастапқы мән {a}."))
@tpl("fn_model", 2)
def _(R):
    a = R.randint(12, 60) * 10; m = R.randint(3, 19); k = R.randint(4, 12)
    if a - m * k <= 0: return None
    return mc(L(f"A water tank holds {a} liters and loses {m} liters every hour. Which function gives the volume $V$, in liters, after $t$ hours?", f"В баке {a} литров воды, каждый час вытекает {m} литров. Какая функция задаёт объём $V$ (в литрах) через $t$ часов?", f"Бакта {a} литр су бар, сағат сайын {m} литр су ағып кетеді. $t$ сағаттан кейінгі $V$ көлемін (литр) қай функция береді?"),
        f"$V = {a} - {m}t$", [f"$V = {a} + {m}t$", f"$V = {m}t - {a}$", f"$V = {a - m}t$"], L(f"The volume starts at {a} and falls by {m} each hour.", f"В начале {a} литров, каждый час становится на {m} меньше.", f"Басында {a} литр, сағат сайын {m} литрге азаяды."))
@tpl("fn_comb", 3)
def _(R):
    a = nz(R, 2, 5); b = nz(R, -7, 7); k = R.randint(2, 6); v = R.randint(-4, 8)
    r = a * (k * v + 1) + b
    return mc(L(f"For the linear function $f$, $f(x) = {co(a)} {sg(b)}$. What is the value of $f({k}v + 1)$ when $v = {v}$?", f"Дана функция $f(x) = {co(a)} {sg(b)}$. Найдите $f({k}v + 1)$ при $v = {v}$.", f"$f(x) = {co(a)} {sg(b)}$ функциясы берілген. $v = {v}$ болғанда $f({k}v + 1)$ мәнін табыңыз."),
        r, [a * k * v + b, k * (a * v + b) + 1, a * k * v + 1 + b], f"${k} \\cdot {pr(v)} + 1 = {k * v + 1}$, $f({k * v + 1}) = {a} \\cdot {pr(k * v + 1)} {sg(b)} = {r}$.")
@tpl("fn_param", 3)
def _(R):
    m = nz(R, -4, 6); b = nz(R, -9, 9); p = R.randint(2, 7); c = R.randint(1, 5); v = m * p + b
    return mc(L(f"In the function $f(x) = ax {sg(b)}$, $a$ is a constant and $f({p}) = {v}$. What is $f({-c})$?", f"Функция задана формулой $f(x) = ax {sg(b)}$, и $f({p}) = {v}$. Найдите $f({-c})$.", f"Функция $f(x) = ax {sg(b)}$ формуласымен берілген және $f({p}) = {v}$. $f({-c})$ мәнін табыңыз."),
        -m * c + b, [m * c + b, -v, -m * c - b], f"${p}a {sg(b)} = {v}$, $a = {m}$. $f({-c}) = {m} \\cdot ({-c}) {sg(b)} = {-m * c + b}$.")

# ---- lines ----
SLOPE = L("Slope", "Угловой коэффициент", "Бұрыштық коэффициент")
@tpl("slope", 1)
def _(R):
    x1, y1 = R.randint(-5, 4), R.randint(-6, 6); dx = R.randint(1, 6); dy = nz(R, -9, 9); m = F(dy, dx)
    return mc(L(f"What is the slope of the line through the points ${pt(x1, y1)}$ and ${pt(x1 + dx, y1 + dy)}$?", f"Найдите угловой коэффициент прямой, проходящей через точки ${pt(x1, y1)}$ и ${pt(x1 + dx, y1 + dy)}$.", f"${pt(x1, y1)}$ және ${pt(x1 + dx, y1 + dy)}$ нүктелері арқылы өтетін түзудің бұрыштық коэффициентін табыңыз."),
        m, [1 / m, -m, -1 / m], rf"$k = \frac{{y_2 - y_1}}{{x_2 - x_1}} = \frac{{{dy}}}{{{dx}}}$" + (f" $= {fr(m)}$." if gcd(dy, dx) > 1 or dx == 1 else "."))
@tpl("line_ps", 2)
def _(R):
    m = nz(R, -5, 5); x, y = nz(R, -4, 5), R.randint(-7, 8); b = y - m * x; e = lambda p, q: f"$y = {poly([p, q])}$"
    if b == 0: return None
    return mc(L(f"Which equation represents the line with slope ${m}$ that passes through ${pt(x, y)}$?", f"Какое уравнение задаёт прямую с угловым коэффициентом ${m}$, проходящую через точку ${pt(x, y)}$?", f"Бұрыштық коэффициенті ${m}$ және ${pt(x, y)}$ нүктесі арқылы өтетін түзудің теңдеуі қайсы?"),
        e(m, b), [e(m, y) if y else e(m, -b), e(m, y + m * x), e(-m, y + m * x), e(m, -b)], f"$y = {co(m)} + b$, ${y} = {m} \\cdot {pr(x)} + b$, $b = {b}$.")
@tpl("perp", 2)
def _(R):
    p, q = R.choice([(2, 3), (3, 4), (1, 2), (4, 3), (5, 2), (1, 3), (3, 5), (1, 4), (2, 5), (5, 3), (7, 2)]); b = R.randint(1, 9); s = R.choice([1, -1]); m = F(s * p, q)
    return mc(L(f"Line $p$ is perpendicular to the line $y = {fr(m)}x + {b}$. What is the slope of line $p$?", f"Прямая перпендикулярна прямой $y = {fr(m)}x + {b}$. Найдите её угловой коэффициент.", f"Түзу $y = {fr(m)}x + {b}$ түзуіне перпендикуляр. Оның бұрыштық коэффициентін табыңыз."),
        -1 / m, [1 / m, -m, m], L("The slopes of perpendicular lines multiply to $-1$", "Произведение угловых коэффициентов перпендикулярных прямых равно $-1$", "Перпендикуляр түзулердің бұрыштық коэффициенттерінің көбейтіндісі $-1$-ге тең") + f": ${fr(m)} \\cdot k = -1$, $k = {fr(-1 / m)}$.")
@tpl("parallel", 2)
def _(R):
    a, b = R.randint(1, 7), R.randint(2, 7); c = R.randint(1, 20); x, y = R.randint(-3, 5), R.randint(-5, 6)
    if gcd(a, b) > 1: return None
    m = F(-a, b)
    return mc(L(f"Line $n$ is parallel to the line ${co(a)} + {b}y = {c}$. What is the slope of line $n$?", f"Прямая параллельна прямой ${co(a)} + {b}y = {c}$. Найдите её угловой коэффициент.", f"Түзу ${co(a)} + {b}y = {c}$ түзуіне параллель. Оның бұрыштық коэффициентін табыңыз."),
        m, [-m, -1 / m, 1 / m, F(c, b)], L("Express $y$. Parallel lines have equal slopes", "Выразим $y$. У параллельных прямых угловые коэффициенты равны", "$y$-ті өрнектейміз. Параллель түзулердің бұрыштық коэффициенттері тең") + rf": $y = {fr(m)}x + {fr(F(c, b))}$, $k = {fr(m)}$.")
@tpl("intercept", 1)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); k = R.randint(1, 6); s = R.choice([1, -1]); c = a * b * k // gcd(a, b); ax = R.choice("xy")
    r = F(c, a) if ax == "x" else F(s * c, b); o = F(s * c, b) if ax == "x" else F(c, a)
    return mc(L(f"The graph of ${a}x {'+' if s > 0 else '-'} {b}y = {c}$ crosses the ${ax}$-axis at one point. What is the ${ax}$-coordinate of that point?", f"График уравнения ${a}x {'+' if s > 0 else '-'} {b}y = {c}$ пересекает ось $O{ax}$. Найдите координату ${ax}$ этой точки.", f"${a}x {'+' if s > 0 else '-'} {b}y = {c}$ теңдеуінің графигі $O{ax}$ осін қияды. Осы нүктенің ${ax}$ координатасын табыңыз."),
        r, [o, -r, c], L("On this axis the other coordinate is 0", "На этой оси вторая координата равна 0", "Бұл осьте екінші координата 0-ге тең") + f": ${a if ax == 'x' else s * b}{ax} = {c}$, ${ax} = {fr(r)}$.")
@tpl("line_tri", 3)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); k = R.randint(1, 5); c = a * b * k // gcd(a, b); S = F(c, a) * F(c, b) / 2
    return mc(L(f"The line ${a}x + {b}y = {c}$ and the coordinate axes form a triangle. What is its area?", f"Найдите площадь треугольника, ограниченного прямой ${a}x + {b}y = {c}$ и осями координат.", f"${a}x + {b}y = {c}$ түзуімен және координаталар осьтерімен шектелген үшбұрыштың ауданын табыңыз."),
        S, [2 * S, F(c, a) + F(c, b), F(c, 2)], L("The line crosses the axes at", "Прямая пересекает оси в точках", "Түзу осьтерді мына нүктелерде қияды:") + rf" ${pt(F(c, a), 0)}$, ${pt(0, F(c, b))}$. $S = \frac{{1}}{{2}} \cdot {fr(F(c, a))} \cdot {fr(F(c, b))} = {fr(S)}$.", pos=1)
@tpl("line_onk", 3)
def _(R):
    m = nz(R, -4, 5); x1, y1 = R.randint(-4, 4), R.randint(-5, 6); dx = R.randint(2, 7)
    x2, k = x1 + dx, y1 + m * dx
    return mc(L(f"The points ${pt(x1, y1)}$ and $({x2}§k)$ lie on a line with slope ${m}$. What is the value of $k$?", f"Точки ${pt(x1, y1)}$ и $({x2}§k)$ лежат на прямой с угловым коэффициентом ${m}$. Найдите $k$.", f"${pt(x1, y1)}$ және $({x2}§k)$ нүктелері бұрыштық коэффициенті ${m}$ болатын түзуде жатыр. $k$ мәнін табыңыз."),
        k, [y1 - m * dx, m * dx, y1 + m], rf"$\frac{{k - {pr(y1)}}}{{{x2} - {pr(x1)}}} = {m}$, $k = {y1} + {pr(m)} \cdot {dx} = {k}$.")
@tpl("line_std", 2)
def _(R):
    p, q = R.randint(3, 15), R.randint(3, 15); tot = R.randint(10, 40) * 10
    if p == q: return None
    return mc(L(rf"A shop sells notebooks for \${p} and pens for \${q}. Yerlan spends exactly \${tot} on $x$ notebooks and $y$ pens. Which equation describes this?", f"Тетрадь стоит {p} долларов, ручка {q} долларов. Ерлан потратил ровно {tot} долларов на $x$ тетрадей и $y$ ручек. Какое уравнение это описывает?", f"Дәптер {p} доллар, қалам {q} доллар тұрады. Ерлан $x$ дәптер мен $y$ қаламға тура {tot} доллар жұмсады. Мұны қай теңдеу сипаттайды?"),
        f"${p}x + {q}y = {tot}$", [f"${q}x + {p}y = {tot}$", f"${p + q}(x + y) = {tot}$", f"${p}x - {q}y = {tot}$"], L(f"$x$ notebooks cost ${p}x$, $y$ pens cost ${q}y$.", f"За $x$ тетрадей платят ${p}x$, за $y$ ручек ${q}y$.", f"$x$ дәптерге ${p}x$, $y$ қаламға ${q}y$ төленеді."))

# ---- systems ----
SYS = lambda e1, e2: f"\n$$\\begin{{cases}} {e1} \\\\ {e2} \\end{{cases}}$$"
def lin2(a, b, c): return f"{co(a)} {'+' if b > 0 else '-'} {co(abs(b), 'y')} = {c}"
@tpl("sys_add", 1)
def _(R):
    x, y = R.randint(-4, 9), R.randint(-5, 8); a, c, b = R.randint(1, 5), R.randint(1, 5), R.randint(1, 4)
    e1, e2 = lin2(a, b, a * x + b * y), lin2(c, -b, c * x - b * y)
    return mc(L("What is the solution $(x§y)$ to the system?" + SYS(e1, e2), "Решите систему уравнений." + SYS(e1, e2), "Теңдеулер жүйесін шешіңіз." + SYS(e1, e2)),
        f"${pt(x, y)}$", [f"${pt(y, x)}$", f"${pt(x, -y)}$", f"${pt(-x, y)}$", f"${pt(x + 1, y - 1)}$"], L("Add the equations, and $y$ disappears", "Сложим уравнения, $y$ исчезнет", "Теңдеулерді қоссақ, $y$ жойылады") + f": ${co(a + c)} = {(a + c) * x}$, $x = {x}$. " + L("Substitute", "Подставим", "Орнына қоямыз") + f": $y = {y}$.")
@tpl("sys_sub", 1)
def _(R):
    x = R.randint(-4, 8); m = nz(R, -4, 5); b = nz(R, -8, 8); y = m * x + b; a, c = R.randint(2, 5), R.randint(1, 3)
    if a + c * m == 0: return None
    e1, e2 = f"y = {co(m)} {sg(b)}", lin2(a, c, a * x + c * y)
    return mc(L("If $(x§y)$ is the solution to the system, what is the value of $x$?" + SYS(e1, e2), "Решите систему и укажите $x$." + SYS(e1, e2), "Жүйені шешіп, $x$ мәнін көрсетіңіз." + SYS(e1, e2)),
        x, [y, -x, F(a * x + c * y, a + c * m)], L("Substitute $y$ into the second equation", "Подставим $y$ во второе уравнение", "$y$-ті екінші теңдеуге қоямыз") + f": ${co(a)} + {c}({co(m)} {sg(b)}) = {a * x + c * y}$, ${co(a + c * m)} = {(a + c * m) * x}$, $x = {x}$.")
@tpl("sys_word", 2)
def _(R):
    p, q = R.randint(3, 9), R.randint(10, 18); n = R.randint(15, 40); a = R.randint(4, n - 4); tot = q * a + p * (n - a)
    return mc(L(rf"Tickets to a play cost \${p} for students and \${q} for adults. A group bought {n} tickets for \${tot}. How many adult tickets did it buy?", f"Билет для школьника стоит {p} долларов, для взрослого {q} долларов. Группа купила {n} билетов за {tot} долларов. Сколько было взрослых билетов?", f"Оқушы билеті {p} доллар, ересектер билеті {q} доллар. Топ {n} билетті {tot} долларға сатып алды. Ересектер билеті нешеу болды?"),
        a, [n - a, a + 2, F(tot, p + q)], f"${q}a + {p}({n} - a) = {tot}$, ${q - p}a = {tot - p * n}$, $a = {a}$.", pos=1)
@tpl("sys_sum", 2)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); k = R.randint(2, 6); s = R.randint(3, 15)
    if a == b or a >= s: return None
    e1, e2 = lin2(a, b, (a + b) * 0 + 0), ""
    x = R.randint(-5, 9); y = s - x; c1, c2 = a * x + b * y, b * x + a * y
    e1, e2 = lin2(a, b, c1), lin2(b, a, c2)
    return mc(L("If $(x§y)$ is the solution to the system, what is the value of $x + y$?" + SYS(e1, e2), "Найдите $x + y$, если" + SYS(e1, e2), "$x + y$ мәнін табыңыз, егер" + SYS(e1, e2)),
        s, [c1 + c2, F(c1 + c2, 2), x - y], L("Add the equations", "Сложим уравнения", "Теңдеулерді қосамыз") + f": ${a + b}x + {a + b}y = {c1 + c2}$, $x + y = {s}$.")
@tpl("sys_none", 3)
def _(R):
    a, b = R.randint(1, 6), R.randint(2, 7); m = R.randint(2, 5); c = R.randint(1, 12); e = R.randint(1, 30)
    if e == c * m or gcd(a, b) > 1: return None
    return mc(L(f"In the system below, $k$ is a constant. For what value of $k$ does the system have no solution?" + SYS(lin2(a, -b, c), f"kx - {b * m}y = {e}"), "При каком значении $k$ система не имеет решений?" + SYS(lin2(a, -b, c), f"kx - {b * m}y = {e}"), "$k$-ның қандай мәнінде жүйенің шешімі жоқ?" + SYS(lin2(a, -b, c), f"kx - {b * m}y = {e}")),
        a * m, [-a * m, a, F(a, m), b * m], L("The lines must be parallel, so the coefficients are proportional and the numbers on the right are not", "Прямые должны быть параллельны: коэффициенты пропорциональны, а правые части нет", "Түзулер параллель болуы керек: коэффициенттер пропорционал, ал оң жақтары пропорционал емес") + rf": $\frac{{k}}{{{a}}} = \frac{{{b * m}}}{{{b}}} = {m}$, $k = {a * m}$, $\frac{{{e}}}{{{c}}} \ne {m}$.", pos=1)
@tpl("sys_inf", 3)
def _(R):
    a, b = R.randint(1, 7), nz(R, -7, 7); m = R.randint(2, 6); c = R.randint(2, 12)
    return mc(L("In the system below, $c$ is a constant. For what value of $c$ does the system have infinitely many solutions?" + SYS(lin2(a, b, c), lin2(a * m, b * m, "c")), "При каком значении $c$ система имеет бесконечно много решений?" + SYS(lin2(a, b, c), lin2(a * m, b * m, "c")), "$c$-ның қандай мәнінде жүйенің шексіз көп шешімі бар?" + SYS(lin2(a, b, c), lin2(a * m, b * m, "c"))),
        c * m, [c, F(c, m), c + m], L("The second equation must be the first one multiplied by", "Второе уравнение должно быть первым, умноженным на", "Екінші теңдеу біріншісін мына санға көбейткенге тең болуы керек:") + f" {m}: $c = {c} \\cdot {m} = {c * m}$.", pos=1)
@tpl("sys_mix", 3)
def _(R):
    p, q = R.choice([(10, 40), (20, 50), (15, 45), (10, 30), (20, 60), (5, 25)]); V = R.choice([10, 20, 30, 40, 60]); k = R.choice([F(1, 4), F(1, 2), F(3, 4), F(1, 5), F(2, 5), F(3, 5)])
    a = V * k; r = (p * (V - a) + q * a) / V
    if a.denominator > 1 or r.denominator > 1: return None
    return mc(L(f"A {p}% salt solution is mixed with a {q}% salt solution to make {V} liters of a {r}% solution. How many liters of the {q}% solution are used?", f"Смешали {p}-процентный и {q}-процентный растворы соли и получили {V} литров {r}-процентного. Сколько литров {q}-процентного раствора взяли?", f"Тұздың {p} пайыздық және {q} пайыздық ерітінділерін араластырып, {V} литр {r} пайыздық ерітінді алды. {q} пайыздық ерітіндіден неше литр алынды?"),
        int(a), [int(V - a), F(V, 2), F(V * r, 100), a + 2], rf"${dec(F(q, 100))}v + {dec(F(p, 100))}({V} - v) = {dec(r / 100)} \cdot {V}$, ${dec(F(q - p, 100))}v = {dec((r - p) * V / 100)}$, $v = {a}$.", pos=1)

# ---- inequalities ----
def cmp(R): return R.choice([("<", ">"), (">", "<"), (r"\le", r"\ge"), (r"\ge", r"\le")])
@tpl("ineq", 1)
def _(R):
    x = R.randint(-6, 9); a = R.randint(2, 7); b = nz(R, -9, 9); s, o = cmp(R)
    return mc(L(f"Which inequality is equivalent to ${co(a)} {sg(b)} {s} {a * x + b}$?", f"Решите неравенство: ${co(a)} {sg(b)} {s} {a * x + b}$", f"Теңсіздікті шешіңіз: ${co(a)} {sg(b)} {s} {a * x + b}$"), f"$x {s} {x}$", [f"$x {o} {x}$", f"$x {s} {a * x}$", f"$x {s} {fr(F(a * x + 2 * b, a))}$", f"$x {s} {-x}$"],
        f"${co(a)} {s} {a * x}$, $x {s} {x}$.")
@tpl("ineq_flip", 1)
def _(R):
    x = nz(R, -6, 9); a = R.randint(2, 7); b = nz(R, -9, 12); s, o = cmp(R); v = -a * x + b
    return mc(L(f"Which inequality is equivalent to ${b} - {co(a)} {s} {v}$?", f"Решите неравенство: ${b} - {co(a)} {s} {v}$", f"Теңсіздікті шешіңіз: ${b} - {co(a)} {s} {v}$"), f"$x {o} {x}$", [f"$x {s} {x}$", f"$x {o} {-x}$", f"$x {s} {-x}$"],
        f"$-{co(a)} {s} {v - b}$. " + L("Dividing by a negative number reverses the sign", "При делении на отрицательное число знак меняется", "Теріс санға бөлгенде таңба өзгереді") + f": $x {o} {x}$.")
@tpl("ineq_max", 2)
def _(R):
    lim = R.randint(30, 90) * 10; w = R.randint(60, 90); b = R.randint(12, 38); n = (lim - w) // b
    if (lim - w) % b == 0: return None
    return mc(L(f"An elevator can carry at most {lim} kilograms. A worker who weighs {w} kilograms loads boxes of {b} kilograms each. What is the greatest number of boxes the worker can take at once?", f"Лифт поднимает не больше {lim} кг. Рабочий весит {w} кг, каждая коробка {b} кг. Какое наибольшее число коробок он может взять за один раз?", f"Лифт ең көбі {lim} кг көтереді. Жұмысшының салмағы {w} кг, әр қораптың салмағы {b} кг. Ол бір жолы ең көп дегенде неше қорап ала алады?"),
        n, [n + 1, lim // b, n - 1], rf"${w} + {b}n \le {lim}$, $n \le \frac{{{lim - w}}}{{{b}}} \approx {dec(F(lim - w, b), 2)}$. " + L("The number is whole, so", "Число коробок целое, поэтому", "Қорап саны бүтін, сондықтан") + f" $n = {n}$.", pos=1)
@tpl("ineq_min", 2)
def _(R):
    goal = R.randint(20, 80) * 10; have = R.randint(4, 15) * 10; w = R.choice([12, 15, 18, 22, 25, 35]); need = goal - have; n = -(-need // w)
    if need <= 0 or need % w == 0: return None
    return mc(L(rf"Madi has \${have} and saves \${w} each week. What is the smallest number of weeks after which he will have at least \${goal}?", f"У Мади {have} долларов, каждую неделю он откладывает {w} долларов. Через какое наименьшее число недель у него будет не меньше {goal} долларов?", f"Мәдиде {have} доллар бар, ол апта сайын {w} доллар жинайды. Кемінде {goal} доллар жиналуы үшін ең аз дегенде неше апта керек?"),
        n, [n - 1, -(-goal // w), n + 1], rf"${have} + {w}n \ge {goal}$, $n \ge \frac{{{need}}}{{{w}}} \approx {dec(F(need, w), 2)}$, $n = {n}$.", pos=1)
@tpl("ineq_two", 2)
def _(R):
    a = R.randint(2, 5); lo = R.randint(-5, 2); hi = lo + R.randint(2, 8); b = nz(R, -7, 7)
    i = lambda p, q: f"$({p}§{q})$"
    return mc(L(f"What is the solution set of ${a * lo + b} < {co(a)} {sg(b)} < {a * hi + b}$?", f"Решите двойное неравенство: ${a * lo + b} < {co(a)} {sg(b)} < {a * hi + b}$", f"Қос теңсіздікті шешіңіз: ${a * lo + b} < {co(a)} {sg(b)} < {a * hi + b}$"), i(lo, hi), [i(-hi, -lo), i(a * lo, a * hi), i(lo + b, hi + b), i(lo - 1, hi)],
        L(f"Subtract ${b}$ from all three parts and divide by {a}", f"Вычтем ${b}$ из всех трёх частей и разделим на {a}", f"Үш бөліктен де ${b}$ азайтып, {a} санына бөлеміз") + f": ${a * lo} < {co(a)} < {a * hi}$, ${lo} < x < {hi}$.")
@tpl("ineq_pt", 2)
def _(R):
    m = nz(R, -3, 4); b = R.randint(-5, 5); s = R.choice(["<", ">"]); ok = lambda x, y: (y < m * x + b) if s == "<" else (y > m * x + b)
    P = [(R.randint(-4, 5), R.randint(-7, 9)) for _ in range(30)]; good = [p for p in P if ok(*p)]; bad = list(dict.fromkeys(p for p in P if not ok(*p)))
    if not good or len(bad) < 3: return None
    g = good[0]
    return mc(L(f"Which point is a solution to the inequality $y {s} {poly([m, b])}$?", f"Какая точка удовлетворяет неравенству $y {s} {poly([m, b])}$?", f"$y {s} {poly([m, b])}$ теңсіздігін қай нүкте қанағаттандырады?"), f"${pt(*g)}$", [f"${pt(*p)}$" for p in bad[:3]],
        L("Substitute the coordinates", "Подставим координаты", "Координаталарды қоямыз") + f": ${g[1]} {s} {m * g[0] + b}$ " + L("is true. The other points do not satisfy the inequality.", "верно. Остальные точки неравенству не удовлетворяют.", "дұрыс. Қалған нүктелер теңсіздікті қанағаттандырмайды."))
@tpl("ineq_syspt", 3)
def _(R):
    m, n = R.choice([1, 2, 3]), R.choice([-1, -2, 1]); b, c = R.randint(-4, 2), R.randint(3, 9)
    if m == n: return None
    ok = lambda p: p[1] > m * p[0] + b and p[1] <= n * p[0] + c
    P = list(dict.fromkeys((R.randint(-4, 6), R.randint(-6, 10)) for _ in range(40))); good = [p for p in P if ok(p)]; bad = [p for p in P if not ok(p) and (p[1] > m * p[0] + b or p[1] <= n * p[0] + c)]
    if not good or len(bad) < 3: return None
    g = good[0]; sy = SYS(f"y > {poly([m, b])}", rf"y \le {poly([n, c])}")
    return mc(L("Which point $(x§y)$ is a solution to the system?" + sy, "Какая точка является решением системы неравенств?" + sy, "Қай нүкте теңсіздіктер жүйесінің шешімі болады?" + sy), f"${pt(*g)}$", [f"${pt(*p)}$" for p in bad[:3]],
        L("Both inequalities must be true", "Должны выполняться оба неравенства", "Екі теңсіздік те орындалуы керек") + rf": ${g[1]} > {m * g[0] + b}$, ${g[1]} \le {n * g[0] + c}$. " + L("Each of the other points breaks one of them.", "Каждая из остальных точек нарушает одно из них.", "Қалған нүктелердің әрқайсысы біреуін бұзады."))
@tpl("ineq_int", 3)
def _(R):
    a, b = R.randint(2, 5), nz(R, -9, 9); lo, hi = R.randint(-6, 1), R.randint(4, 11); k = R.randint(1, a - 1)
    L1, H1 = a * lo + b - k, a * hi + b + k; cnt = hi - lo + 1
    return mc(L(rf"How many integers $x$ satisfy ${L1} \le {co(a)} {sg(b)} \le {H1}$?", rf"Сколько целых чисел удовлетворяют неравенству ${L1} \le {co(a)} {sg(b)} \le {H1}$?", rf"${L1} \le {co(a)} {sg(b)} \le {H1}$ теңсіздігін қанша бүтін сан қанағаттандырады?"),
        cnt, [hi - lo, cnt + 1, hi - lo - 1], rf"${fr(F(L1 - b, a))} \le x \le {fr(F(H1 - b, a))}$. " + L("The integers are from", "Целые числа от", "Бүтін сандар:") + f" ${lo}$ " + L("to", "до", "бастап, соңғысы") + f" ${hi}$: ${hi} - {pr(lo)} + 1 = {cnt}$.", pos=1)
