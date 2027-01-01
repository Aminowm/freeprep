"""Plane and solid geometry, trigonometry, coordinates, vectors, conics."""
from .core import *
from .algebra import nz, SYS
from math import gcd, isqrt
CALC = lambda e: L(f"What is the value of ${e}$?", f"Вычислите: ${e}$", f"Есептеңіз: ${e}$")
CM, CM2, CM3 = L(" cm", " см", " см"), L(" cm²", " см²", " см²"), L(" cm³", " см³", " см³")
TRIP = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37)]
def pi(v): return rf"${co(F(v), chr(92) + 'pi')}$" if F(v).denominator == 1 else rf"$\frac{{{co(F(v).numerator, chr(92) + 'pi')}}}{{{F(v).denominator}}}$"
def rt(c, n):
    """c·sqrt(n) as a choice, simplified."""
    k = max(i for i in range(1, isqrt(n) + 1) if n % (i * i) == 0); m = n // (k * k); c = F(c) * k
    if m == 1: return f"${fr(c)}$"
    nu = ("" if abs(c.numerator) == 1 else str(abs(c.numerator))) + rf"\sqrt{{{m}}}"; sgn = "-" if c < 0 else ""
    return f"${sgn}{nu}$" if c.denominator == 1 else rf"${sgn}\frac{{{nu}}}{{{c.denominator}}}$"

# ---- area and volume ----
@tpl("tri_area", 1)
def _(R):
    b, h = R.randint(4, 30), R.randint(3, 24); r = F(b * h, 2)
    return mc(L(f"A triangle has a base of {b} cm and a height of {h} cm. What is its area?", f"Основание треугольника {b} см, высота к нему {h} см. Найдите площадь.", f"Үшбұрыштың табаны {b} см, оған түсірілген биіктігі {h} см. Ауданын табыңыз."), dd(r), [b * h, b + h, dd(F(b * h, 4)), 2 * (b + h)], rf"$S = \frac{{1}}{{2}} \cdot {b} \cdot {h} = {dec(r)}$.", unit=CM2)
def dd(v): v = F(v); return float(v) if v.denominator in (2, 4, 5, 8, 10, 20, 25, 50, 100) else v
@tpl("rect_per", 1)
def _(R):
    a, b = R.randint(3, 25), R.randint(3, 25); w = R.random() < 0.5
    if a == b: return None
    return mc(L(f"The perimeter of a rectangle is {2 * (a + b)} cm and one side is {a} cm. What is its area?", f"Периметр прямоугольника {2 * (a + b)} см, одна сторона {a} см. Найдите площадь.", f"Тіктөртбұрыштың периметрі {2 * (a + b)} см, бір қабырғасы {a} см. Ауданын табыңыз.") if w else L(f"The area of a rectangle is {a * b} cm² and one side is {a} cm. What is its perimeter?", f"Площадь прямоугольника {a * b} см², одна сторона {a} см. Найдите периметр.", f"Тіктөртбұрыштың ауданы {a * b} см², бір қабырғасы {a} см. Периметрін табыңыз."),
        a * b if w else 2 * (a + b), [a * (2 * b + a), a * (a + b), 2 * (a + b)] if w else [a + b, a * b, 2 * a + b], (f"${2 * (a + b)} : 2 - {a} = {b}$, ${a} \\cdot {b} = {a * b}$." if w else f"${a * b} : {a} = {b}$, $2 \\cdot ({a} + {b}) = {2 * (a + b)}$."), unit=CM2 if w else CM)
@tpl("trap_area", 2)
def _(R):
    a, b, h = R.randint(4, 20), R.randint(4, 24), R.randint(3, 15); r = F((a + b) * h, 2)
    if a == b: return None
    return mc(L(f"The parallel sides of a trapezoid are {a} cm and {b} cm, and its height is {h} cm. What is its area?", f"Основания трапеции {a} см и {b} см, высота {h} см. Найдите площадь.", f"Трапецияның табандары {a} см және {b} см, биіктігі {h} см. Ауданын табыңыз."), dd(r), [(a + b) * h, dd(F(a * b * h, 2)), a + b + h, dd(F(abs(a - b) * h, 2))], rf"$S = \frac{{{a} + {b}}}{{2}} \cdot {h} = {dec(r)}$.", unit=CM2)
@tpl("circ_area", 1)
def _(R):
    r = R.randint(2, 15); w = R.choice([0, 1]); dia = R.random() < 0.5
    return mc(L(f"A circle has a {'diameter' if dia else 'radius'} of {2 * r if dia else r} cm. What is its {'circumference' if w else 'area'}?", f"{'Диаметр' if dia else 'Радиус'} круга {2 * r if dia else r} см. Найдите {'длину окружности' if w else 'площадь круга'}.", f"Дөңгелектің {'диаметрі' if dia else 'радиусы'} {2 * r if dia else r} см. {'Шеңбердің ұзындығын' if w else 'Дөңгелектің ауданын'} табыңыз."),
        pi(2 * r if w else r * r), [pi(r if w else 2 * r), pi(r * r if w else 4 * r * r), pi(4 * r if w else F(r * r, 2))], (rf"$C = 2\pi r = {2 * r}\pi$." if w else rf"$S = \pi r^2 = {r * r}\pi$."), unit=CM if w else CM2)
@tpl("box_vol", 1)
def _(R):
    a, b, c = sorted(R.sample(range(2, 13), 3)); w = R.random() < 0.5; V, S = a * b * c, 2 * (a * b + b * c + a * c)
    return mc(L(f"A rectangular box measures {a} cm by {b} cm by {c} cm. What is its {'volume' if w else 'surface area'}?", f"Измерения прямоугольного параллелепипеда {a} см, {b} см и {c} см. Найдите {'объём' if w else 'площадь поверхности'}.", f"Тікбұрышты параллелепипедтің өлшемдері {a} см, {b} см және {c} см. {'Көлемін' if w else 'Бетінің ауданын'} табыңыз."), V if w else S, [S, V * 2, a + b + c, V + a] if w else [S // 2, V, 4 * (a + b + c), S + 2 * a], (f"$V = {a} \\cdot {b} \\cdot {c} = {V}$." if w else f"$S = 2({a} \\cdot {b} + {b} \\cdot {c} + {a} \\cdot {c}) = {S}$."), unit=CM3 if w else CM2)
@tpl("cyl_vol", 2)
def _(R):
    r, h = R.randint(2, 9), R.randint(3, 15); w = R.choice(["cyl", "cone"]); v = F(r * r * h, 1 if w == "cyl" else 3)
    n = {"cyl": ("cylinder", "цилиндра", "Цилиндрдің"), "cone": ("cone", "конуса", "Конустың")}[w]
    return mc(L(f"A {n[0]} has a base radius of {r} cm and a height of {h} cm. What is its volume?", f"Радиус основания {n[1]} {r} см, высота {h} см. Найдите объём.", f"{n[2]} табан радиусы {r} см, биіктігі {h} см. Көлемін табыңыз."), pi(v), [pi(2 * r * h), pi(r * r * h if w == "cone" else F(r * r * h, 3)), pi(r * h * h), pi(4 * r * r * h)], (rf"$V = \pi r^2 h = {fr(v)}\pi$." if w == "cyl" else rf"$V = \frac{{1}}{{3}}\pi r^2 h = {fr(v)}\pi$."), unit=CM3)
@tpl("sphere", 2)
def _(R):
    r = R.randint(1, 12); w = R.random() < 0.5; v = F(4 * r ** 3, 3) if w else 4 * r * r
    return mc(L(f"A sphere has a radius of {r} cm. What is its {'volume' if w else 'surface area'}?", f"Радиус шара {r} см. Найдите {'объём' if w else 'площадь поверхности'}.", f"Шардың радиусы {r} см. {'Көлемін' if w else 'Бетінің ауданын'} табыңыз."), pi(v), [pi(F(4 * r * r, 3)) if w else pi(r * r), pi(4 * r ** 3) if w else pi(2 * r * r), pi(F(r ** 3, 3)) if w else pi(8 * r), pi(F(2 * r ** 3, 3)) if w else pi(F(4 * r * r, 3))], (rf"$V = \frac{{4}}{{3}}\pi r^3 = {fr(v)}\pi$." if w else rf"$S = 4\pi r^2 = {v}\pi$."), unit=CM3 if w else CM2)
@tpl("pyr_vol", 2)
def _(R):
    a, h = R.randint(3, 15), R.randint(3, 18); v = F(a * a * h, 3)
    if v.denominator > 1: return None
    return mc(L(f"A pyramid has a square base with side {a} cm and a height of {h} cm. What is its volume?", f"В основании пирамиды квадрат со стороной {a} см, высота {h} см. Найдите объём.", f"Пирамиданың табаны қабырғасы {a} см квадрат, биіктігі {h} см. Көлемін табыңыз."), v, [a * a * h, dd(F(a * a * h, 2)), F(4 * a * h, 3), a * a + h], rf"$V = \frac{{1}}{{3}} \cdot {a}^2 \cdot {h} = {v}$.", unit=CM3)
@tpl("scale_area", 3)
def _(R):
    k = R.choice([2, 3, 4, 5, F(3, 2), F(5, 2)]); S = R.randint(2, 20) * 4; w = R.random() < 0.5; p = 2 if w else 3; r = S * F(k) ** p
    return mc(L(f"Two {'triangles' if w else 'solids'} are similar. Each side of the larger one is {dec(k)} times the matching side of the smaller one. The smaller one has {'an area of ' + str(S) + ' cm²' if w else 'a volume of ' + str(S) + ' cm³'}. What is the {'area' if w else 'volume'} of the larger one?", f"Два {'треугольника' if w else 'тела'} подобны, стороны большего в {dec(k)} раза больше. {'Площадь' if w else 'Объём'} меньшего {S} {'см²' if w else 'см³'}. Найдите {'площадь' if w else 'объём'} большего.", f"Екі {'үшбұрыш' if w else 'дене'} ұқсас, үлкенінің қабырғалары {dec(k)} есе үлкен. Кішісінің {'ауданы' if w else 'көлемі'} {S} {'см²' if w else 'см³'}. Үлкенінің {'ауданын' if w else 'көлемін'} табыңыз."),
        dd(r), [dd(S * F(k)), dd(S * F(k) ** (5 - p)), dd(S * F(k) * 2), dd(S + F(k) ** p)], L("Areas change $k^2$ times, volumes $k^3$ times", "Площади меняются в $k^2$ раз, объёмы в $k^3$ раз", "Аудандардың қатынасы $k^2$, көлемдердің қатынасы $k^3$") + f". ${S} \\cdot {dec(k)}^{p} = {dec(r)}$.", unit=CM2 if w else CM3)
@tpl("shaded", 3)
def _(R):
    r = R.randint(2, 24); a = 2 * r
    return mc(L(f"A circle touches all four sides of a square with side {a} cm. What is the area of the part of the square outside the circle?", f"Круг касается всех сторон квадрата со стороной {a} см. Найдите площадь части квадрата вне круга.", f"Дөңгелек қабырғасы {a} см квадраттың барлық қабырғасын жанайды. Квадраттың дөңгелектен тыс бөлігінің ауданын табыңыз."), rf"${a * a} - {r * r}\pi$", [rf"${a * a} - {a * a}\pi$", rf"${4 * a} - {a}\pi$", rf"${a * a} - {2 * r}\pi$", rf"${r * r}\pi$"], rf"${a}^2 - \pi \cdot {r}^2 = {a * a} - {r * r}\pi$.", unit=CM2)
@tpl("fill_cyl", 3)
def _(R):
    a, b, h = R.randint(2, 6) * 10, R.randint(2, 6) * 10, R.randint(2, 6) * 10; v = R.choice([2, 3, 4, 5, 6]); V = a * b * h // 1000
    if a * b * h % 1000 or V % v: return None
    return mc(L(f"An empty tank is {a} cm long, {b} cm wide and {h} cm high. Water flows in at {v} liters per minute. In how many minutes is the tank full?", f"Пустой бак имеет длину {a} см, ширину {b} см и высоту {h} см. Вода поступает со скоростью {v} л/мин. Через сколько минут бак наполнится?", f"Бос бактың ұзындығы {a} см, ені {b} см, биіктігі {h} см. Су {v} л/мин жылдамдықпен құйылады. Бак неше минутта толады?"), V // v, [V, V * v, V // v * 10, V // v + v], f"$V = {a} \\cdot {b} \\cdot {h} = {a * b * h}$ " + L("cm³", "см³", "см³") + f" $= {V}$ " + L("liters", "л", "л") + f". ${V} : {v} = {V // v}$.", pos=1)

# ---- lines, angles, triangles ----
@tpl("ang_tri", 1)
def _(R):
    a, b = R.randint(25, 95), R.randint(20, 75)
    if a + b > 160: return None
    return mc(L(f"Two angles of a triangle measure ${a}^\\circ$ and ${b}^\\circ$. What is the measure of the third angle?", f"Два угла треугольника равны ${a}^\\circ$ и ${b}^\\circ$. Найдите третий угол.", f"Үшбұрыштың екі бұрышы ${a}^\\circ$ және ${b}^\\circ$. Үшінші бұрышын табыңыз."), 180 - a - b, [a + b if a + b != 90 else 100, abs(90 - a) or 15, 360 - a - b, 180 - a], f"$180 - {a} - {b} = {180 - a - b}$.", unit="°")
@tpl("ang_iso", 2)
def _(R):
    b = R.randint(20, 80); t = 180 - 2 * b; w = R.random() < 0.5
    if b == t: return None
    return mc(L(f"An isosceles triangle has a base angle of ${b}^\\circ$. What is the angle between its equal sides?", f"Угол при основании равнобедренного треугольника ${b}^\\circ$. Найдите угол между боковыми сторонами.", f"Тең бүйірлі үшбұрыштың табанындағы бұрышы ${b}^\\circ$. Бүйір қабырғалары арасындағы бұрышты табыңыз.") if w else L(f"The angle between the equal sides of an isosceles triangle is ${t}^\\circ$. What is the measure of a base angle?", f"Угол между боковыми сторонами равнобедренного треугольника ${t}^\\circ$. Найдите угол при основании.", f"Тең бүйірлі үшбұрыштың бүйір қабырғалары арасындағы бұрыш ${t}^\\circ$. Табанындағы бұрышты табыңыз."),
        t if w else b, [b if w else t, 180 - b if w else 180 - t, 90 - b if w and b != 45 else 2 * b], (f"$180 - 2 \\cdot {b} = {t}$." if w else f"$(180 - {t}) : 2 = {b}$."), unit="°")
@tpl("ang_ext", 2)
def _(R):
    a, b = R.randint(25, 80), R.randint(25, 80)
    return mc(L(f"An exterior angle of a triangle measures ${a + b}^\\circ$. One of the interior angles not next to it measures ${a}^\\circ$. What is the other one?", f"Внешний угол треугольника ${a + b}^\\circ$. Один из не смежных с ним внутренних углов ${a}^\\circ$. Найдите второй.", f"Үшбұрыштың сыртқы бұрышы ${a + b}^\\circ$. Онымен сыбайлас емес ішкі бұрыштардың бірі ${a}^\\circ$. Екіншісін табыңыз."), b, [180 - a - b, 180 - a, 180 - b, a + b - 90 if a + b > 90 else a + b + 10], L("An exterior angle equals the sum of the two interior angles that are not next to it", "Внешний угол равен сумме двух внутренних, не смежных с ним", "Сыртқы бұрыш онымен сыбайлас емес екі ішкі бұрыштың қосындысына тең") + f": ${a + b} - {a} = {b}$.", unit="°")
@tpl("ang_par", 1)
def _(R):
    a = R.randint(35, 145); w = R.random() < 0.5
    if a == 90: return None
    return mc(L(f"A line crosses two parallel lines. One of the angles formed is ${a}^\\circ$. What is the measure of its {'alternate interior' if w else 'same-side interior'} angle?", f"Прямая пересекает две параллельные прямые. Один из внутренних углов равен ${a}^\\circ$. Найдите {'накрест лежащий' if w else 'односторонний'} с ним угол.", f"Түзу екі параллель түзуді қияды. Ішкі бұрыштардың бірі ${a}^\\circ$. Онымен {'ішкі айқыш' if w else 'ішкі тұстас'} бұрышты табыңыз."), a if w else 180 - a, [180 - a if w else a, abs(a - 90) or 20, 360 - a], (L("Alternate interior angles are equal.", "Накрест лежащие углы равны.", "Ішкі айқыш бұрыштар тең.") if w else L("Same-side interior angles add up to", "Сумма односторонних углов", "Ішкі тұстас бұрыштардың қосындысы") + f" $180^\\circ$: $180 - {a} = {180 - a}$."), unit="°")
@tpl("ang_alg", 2)
def _(R):
    x = R.randint(8, 30); a, b = R.randint(2, 5), R.randint(1, 4); p = a * x; rest = 180 - p; c = rest - b * x
    if a == b or rest <= 5 or not -40 <= c <= 90 or c == 0 or b * x + c <= 0: return None
    return mc(L(f"Two angles form a straight line. They measure $({a}x)^\\circ$ and $({poly([b, c])})^\\circ$. What is the value of $x$?", f"Смежные углы равны $({a}x)^\\circ$ и $({poly([b, c])})^\\circ$. Найдите $x$.", f"Сыбайлас бұрыштар $({a}x)^\\circ$ және $({poly([b, c])})^\\circ$. $x$ мәнін табыңыз."), x, [F(c, a - b) if a != b and F(c, a - b) > 0 else x + 3, dd(F(180 + c, a + b)), p, F(90 - c, a + b) if 90 - c > 0 else x + 5], f"${a}x {'+' if b > 0 else ''} {poly([b, c])} = 180$, ${a + b}x = {180 - c}$, $x = {x}$.", pos=1)
@tpl("poly_ang", 2)
def _(R):
    n = R.randint(5, 20); w = R.random() < 0.5; s = 180 * (n - 2)
    if w: return mc(L(f"What is the sum of the interior angles of a polygon with {n} sides?", f"Найдите сумму внутренних углов выпуклого {n}-угольника.", f"Дөңес {n} бұрыштың ішкі бұрыштарының қосындысын табыңыз."), s, [180 * n, 180 * (n - 1), 360, 180 * (n - 3)], f"$180 \\cdot ({n} - 2) = {s}$.", unit="°")
    if 360 % n: return None
    return mc(L(f"Each exterior angle of a regular polygon is ${360 // n}^\\circ$. How many sides does it have?", f"Внешний угол правильного многоугольника ${360 // n}^\\circ$. Сколько у него сторон?", f"Дұрыс көпбұрыштың сыртқы бұрышы ${360 // n}^\\circ$. Оның неше қабырғасы бар?"), n, [n + 2, n - 2, 180 // (360 // n) if 180 % (360 // n) == 0 and 180 // (360 // n) > 2 else n + 1, 2 * n], L("The exterior angles add up to", "Сумма внешних углов", "Сыртқы бұрыштардың қосындысы") + f" $360^\\circ$: $360 : {360 // n} = {n}$.", pos=1)
@tpl("similar", 2)
def _(R):
    a, b = R.randint(3, 12), R.randint(3, 14); k = R.choice([2, 3, F(3, 2), F(5, 2), 4]); c, r = a * k, b * k
    if a == b or F(c).denominator > 1: return None
    return mc(L(f"Triangles $ABC$ and $DEF$ are similar, and $AB$ matches $DE$. $AB = {a}$, $BC = {b}$, $DE = {c}$. What is the length of $EF$?", f"Треугольники $ABC$ и $DEF$ подобны, $AB$ соответствует $DE$. $AB = {a}$, $BC = {b}$, $DE = {c}$. Найдите $EF$.", f"$ABC$ және $DEF$ үшбұрыштары ұқсас, $AB$ мен $DE$ сәйкес қабырғалар. $AB = {a}$, $BC = {b}$, $DE = {c}$. $EF$ ұзындығын табыңыз."), dd(r), [b + c - a, dd(F(a * c, b)), dd(F(a * b, c)), dd(r + k)], rf"$\frac{{EF}}{{BC}} = \frac{{DE}}{{AB}} = {fr(F(k))}$, $EF = {b} \cdot {fr(F(k))} = {dec(r)}$.", pos=1)
@tpl("shadow", 2)
def _(R):
    h, s = R.choice([(2, 3), (F(3, 2), 2), (F(9, 5), 3), (F(8, 5), 2), (F(6, 5), 2), (2, 5), (F(9, 5), 2)]); k = R.randint(3, 12); S = s * k; r = h * k
    return mc(L(f"A person who is {dec(h)} m tall casts a shadow {s} m long. At the same time a tree casts a shadow {S} m long. How tall is the tree?", f"Человек ростом {dec(h)} м отбрасывает тень длиной {s} м. В это же время тень дерева {S} м. Какова высота дерева?", f"Бойы {dec(h)} м адамның көлеңкесі {s} м. Сол сәтте ағаштың көлеңкесі {S} м. Ағаштың биіктігі қандай?"), dd(r), [dd(F(S * s) / F(h)), dd(F(S) - s + h), dd(F(S, 2) if F(S, 2) != r else F(S)), dd(r + h)], rf"$\frac{{x}}{{{S}}} = \frac{{{dec(h)}}}{{{s}}}$, $x = {dec(r)}$.", unit=L(" m", " м", " м"))
@tpl("tri_ineq", 2)
def _(R):
    a, b = R.randint(3, 12), R.randint(5, 20)
    if a == b: return None
    lo, hi = abs(a - b), a + b; ok = R.randint(lo + 1, hi - 1)
    return mc(L(f"Two sides of a triangle are {a} and {b}. Which of these could be the length of the third side?", f"Две стороны треугольника {a} и {b}. Какой может быть длина третьей стороны?", f"Үшбұрыштың екі қабырғасы {a} және {b}. Үшінші қабырғасы қандай болуы мүмкін?"), ok, [hi, lo if lo > 0 else hi + 3, hi + R.randint(1, 6), max(1, lo - R.randint(1, 3)) if lo > 1 else hi + 8], L("The third side is greater than the difference and less than the sum", "Третья сторона больше разности и меньше суммы двух других", "Үшінші қабырға қалған екеуінің айырмасынан үлкен, қосындысынан кіші") + f": ${lo} < x < {hi}$.", pos=1)
@tpl("midline", 2)
def _(R):
    a, b = R.randint(4, 30), R.randint(4, 30); w = R.random() < 0.5; m = F(a + b, 2)
    if a == b: return None
    if w: return mc(L(f"The midline of a trapezoid is {dec(m)} cm, and one base is {a} cm. What is the other base?", f"Средняя линия трапеции {dec(m)} см, одно основание {a} см. Найдите другое основание.", f"Трапецияның орта сызығы {dec(m)} см, бір табаны {a} см. Екінші табанын табыңыз."), b, [dd(abs(m - a)), dd(m + a), dd(2 * m), dd(F(b, 2))], f"$2 \\cdot {dec(m)} - {a} = {b}$.", unit=CM)
    p = R.randint(6, 20) * 2 + a
    return mc(L(f"A segment joins the midpoints of two sides of a triangle. It is {a} cm long. How long is the third side?", f"Средняя линия треугольника равна {a} см. Найдите сторону, которой она параллельна.", f"Үшбұрыштың орта сызығы {a} см. Ол параллель болатын қабырғаны табыңыз."), 2 * a, [a, dd(F(a, 2)), 3 * a, a + 2], f"$2 \\cdot {a} = {2 * a}$.", unit=CM)
@tpl("rhombus", 2)
def _(R):
    a, b, c = R.choice(TRIP[:5]); k = R.choice([1, 2]); a, b, c = a * k, b * k, c * k; w = R.random() < 0.5
    return mc(L(f"The diagonals of a rhombus are {2 * a} cm and {2 * b} cm. What is its {'side' if w else 'area'}?", f"Диагонали ромба {2 * a} см и {2 * b} см. Найдите {'сторону' if w else 'площадь'}.", f"Ромбтың диагональдары {2 * a} см және {2 * b} см. {'Қабырғасын' if w else 'Ауданын'} табыңыз."), c if w else 2 * a * b, [a + b, 2 * c, c + 1, dd(F(a + b, 2))] if w else [4 * a * b, a * b, 2 * (a + b), c * c], (rf"$\sqrt{{{a}^2 + {b}^2}} = {c}$." if w else rf"$S = \frac{{{2 * a} \cdot {2 * b}}}{{2}} = {2 * a * b}$."), unit=CM if w else CM2)
@tpl("par_area", 1)
def _(R):
    a, b = R.randint(4, 20), R.randint(4, 20); an = R.choice([30, 150]); s = F(a * b, 2)
    return mc(L(f"The sides of a parallelogram are {a} cm and {b} cm, and the angle between them is ${an}^\\circ$. What is its area?", f"Стороны параллелограмма {a} см и {b} см, угол между ними ${an}^\\circ$. Найдите площадь.", f"Параллелограмның қабырғалары {a} см және {b} см, арасындағы бұрыш ${an}^\\circ$. Ауданын табыңыз."), dd(s), [a * b, dd(F(a * b, 4)), 2 * (a + b), dd(s + a)], rf"$S = ab\sin\alpha = {a} \cdot {b} \cdot \frac{{1}}{{2}} = {dec(s)}$.", unit=CM2)
@tpl("heron", 3)
def _(R):
    (p, h, c1), (q, h2, c2) = R.sample(TRIP[:4], 2); m = h * h2 // gcd(h, h2); k1, k2 = m // h, m // h2; base = p * k1 + q * k2; a, b = c1 * k1, c2 * k2
    if base > 120: return None
    S = base * m // 2; s = (a + b + base) // 2
    return mc(L(f"The sides of a triangle are {a}, {b} and {base}. What is its area?", f"Стороны треугольника {a}, {b} и {base}. Найдите площадь.", f"Үшбұрыштың қабырғалары {a}, {b} және {base}. Ауданын табыңыз."), S, [a * b // 2, 2 * S, a + b + base, S + base], rf"$p = {s}$, $S = \sqrt{{p(p-a)(p-b)(p-c)}} = \sqrt{{{s} \cdot {s - a} \cdot {s - b} \cdot {s - base}}} = {S}$.", pos=1)

# ---- right triangles and trigonometry ----
@tpl("pyth", 1)
def _(R):
    a, b, c = R.choice(TRIP); k = R.randint(1, 4); a, b, c = a * k, b * k, c * k; w = R.random() < 0.5
    if c > 110: return None
    return mc(L(f"The legs of a right triangle are {a} and {b}. What is the length of the hypotenuse?", f"Катеты прямоугольного треугольника {a} и {b}. Найдите гипотенузу.", f"Тікбұрышты үшбұрыштың катеттері {a} және {b}. Гипотенузасын табыңыз.") if w else L(f"The hypotenuse of a right triangle is {c} and one leg is {a}. What is the length of the other leg?", f"Гипотенуза прямоугольного треугольника {c}, один катет {a}. Найдите второй катет.", f"Тікбұрышты үшбұрыштың гипотенузасы {c}, бір катеті {a}. Екінші катетін табыңыз."), c if w else b, [a + b if w else c - a, rt(1, a * a + b * b + 1) if False else c + k if w else b + k, b - a + c if w else dd(F(a + c, 2)), c - k if w and c - k > b else b - k], (rf"$\sqrt{{{a}^2 + {b}^2}} = \sqrt{{{c * c}}} = {c}$." if w else rf"$\sqrt{{{c}^2 - {a}^2}} = \sqrt{{{b * b}}} = {b}$."), pos=1)
@tpl("pyth_irr", 2)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); n = a * a + b * b
    if isqrt(n) ** 2 == n: return None
    return mc(L(f"The legs of a right triangle are {a} and {b}. What is the length of the hypotenuse?", f"Катеты прямоугольного треугольника {a} и {b}. Найдите гипотенузу.", f"Тікбұрышты үшбұрыштың катеттері {a} және {b}. Гипотенузасын табыңыз."), rt(1, n), [rt(1, abs(a * a - b * b)) if a != b else rt(2, n), f"${a + b}$", f"${n}$", rt(1, n + 2)], rf"$\sqrt{{{a * a} + {b * b}}} = \sqrt{{{n}}}$" + (f" $= {sq(n)}$." if sq(n) != rf"\sqrt{{{n}}}" else "."), keep=0)
@tpl("sohcah", 1)
def _(R):
    a, b, c = R.choice(TRIP); k = R.choice([1, 1, 2]); f = R.choice(["sin", "cos", "tan"]); v = {"sin": F(a, c), "cos": F(b, c), "tan": F(a, b)}[f]; tg = lambda s: L(s, s.replace("tan", "tg"), s.replace("tan", "tg"))
    s = rf"\{f} A" if f != "tan" else r"\tan A"
    return mc(L(f"In right triangle $ABC$ the right angle is at $C$, $BC = {a * k}$, $AC = {b * k}$ and $AB = {c * k}$. What is the value of ${s}$?", f"В треугольнике $ABC$ угол $C$ прямой, $BC = {a * k}$, $AC = {b * k}$, $AB = {c * k}$. Найдите ${s}$.", f"$ABC$ үшбұрышында $C$ бұрышы тік, $BC = {a * k}$, $AC = {b * k}$, $AB = {c * k}$. ${s}$ мәнін табыңыз."), v, [F(b, c) if f != "cos" else F(a, c), F(b, a), F(a, b) if f != "tan" else F(a, c), F(c, b)], {"sin": L("Sine is the opposite leg over the hypotenuse", "Синус это противолежащий катет к гипотенузе", "Синус қарсы жатқан катеттің гипотенузаға қатынасы"), "cos": L("Cosine is the adjacent leg over the hypotenuse", "Косинус это прилежащий катет к гипотенузе", "Косинус іргелес катеттің гипотенузаға қатынасы"), "tan": L("Tangent is the opposite leg over the adjacent leg", "Тангенс это противолежащий катет к прилежащему", "Тангенс қарсы жатқан катеттің іргелес катетке қатынасы")}[f] + f": ${fr(v)}$.")
@tpl("cofunc", 2)
def _(R):
    a, b, c = R.choice(TRIP); s = R.choice(["sin", "cos"]); o = "cos" if s == "sin" else "sin"; x, y = R.choice([(a, b), (b, a)])
    return mc(L(rf"In a right triangle, $A$ and $B$ are the acute angles and $\{s} A = \frac{{{x}}}{{{c}}}$. What is the value of $\{o} B$?", rf"$A$ и $B$ острые углы прямоугольного треугольника, $\{s} A = \frac{{{x}}}{{{c}}}$. Найдите $\{o} B$.", rf"$A$ мен $B$ тікбұрышты үшбұрыштың сүйір бұрыштары, $\{s} A = \frac{{{x}}}{{{c}}}$. $\{o} B$ мәнін табыңыз."), F(x, c), [F(y, c), F(x, y), F(c, x)], rf"$A + B = 90^\circ$, $\{o} B = \{s} A = \frac{{{x}}}{{{c}}}$.")
@tpl("pythid", 2)
def _(R):
    a, b, c = R.choice(TRIP); x, y = R.choice([(a, b), (b, a)]); s = R.choice(["sin", "cos"]); o = "cos" if s == "sin" else "sin"; sec = R.random() < 0.6; want = R.choice([o, "tan"]); neg = sec
    # second quadrant: sin > 0, cos < 0
    sv = F(x, c) * (-1 if s == "cos" and sec else 1); ov = F(y, c) * (-1 if o == "cos" and sec else 1); tv = sv / ov if s == "sin" else ov / sv; r = ov if want == o else tv
    q = r"\frac{\pi}{2} < \alpha < \pi" if sec else r"0 < \alpha < \frac{\pi}{2}"
    return mc(L(rf"Given that $\{s} \alpha = {fr(sv)}$ and ${q}$, what is the value of $\{want} \alpha$?", rf"Известно, что $\{s} \alpha = {fr(sv)}$ и ${q}$. Найдите $\{want} \alpha$.", rf"$\{s} \alpha = {fr(sv)}$ және ${q}$ екені белгілі. $\{want} \alpha$ мәнін табыңыз."), r, [-r, 1 / r, F(x, y) * (-1 if r < 0 else 1) if want == o else F(y, c), 1 - abs(sv)], rf"$\sin^2\alpha + \cos^2\alpha = 1$, $\{o} \alpha = {fr(ov)}$. " + L(f"The angle is in quadrant {'II' if sec else 'I'}.", f"Угол {'во II' if sec else 'в I'} четверти.", f"Бұрыш {'II' if sec else 'I'} ширекте.") + (rf" $\tan\alpha = \frac{{\sin\alpha}}{{\cos\alpha}} = {fr(tv)}$." if want == "tan" else ""))
SPEC = {0: (F(0), 1, F(1), 1), 30: (F(1, 2), 1, F(1, 2), 3), 45: (F(1, 2), 2, F(1, 2), 2), 60: (F(1, 2), 3, F(1, 2), 1), 90: (F(1), 1, F(0), 1)}
def trig(f, deg):
    """Exact sine, cosine or tangent as (coefficient, number under the root), or None."""
    g = deg % 360; q = g // 90; r = g % 90
    if f == "tan":
        s, c = trig("sin", deg), trig("cos", deg)
        if c[0] == 0: return None
        return (s[0] / c[0] / c[1] * 1, s[1] * c[1]) if s[1] * c[1] not in (4, 9) else (s[0] / c[0] / c[1] * isqrt(s[1] * c[1]), 1)
    base = r if q % 2 == 0 else 90 - r
    if f == "sin": a, n = SPEC[base][:2]; return (a if q < 2 else -a, n)
    a, n = SPEC[base][2:]; return (a if q in (0, 3) else -a, n)
def tv(x): return rt(*x) if x[0] else "$0$"
@tpl("trigval", 1)
def _(R):
    f = R.choice(["sin", "cos", "tan"]); g = R.choice([30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330, 90, 180, 270]); v = trig(f, g)
    if v is None: return None
    rad = R.random() < 0.4; fr_ = F(g, 180); a = (rf"\frac{{{co(fr_.numerator, chr(92) + 'pi')}}}{{{fr_.denominator}}}" if fr_.denominator > 1 else co(fr_.numerator, r"\pi")) if rad else rf"{g}^\circ"
    al = [tv(x) for x in [(F(1, 2), 1), (-F(1, 2), 1), (F(1, 2), 2), (-F(1, 2), 2), (F(1, 2), 3), (-F(1, 2), 3), (F(1), 1), (-F(1), 1), (F(0), 1), (F(1), 3), (-F(1), 3)]]; w = [tv((-v[0], v[1]))] if v[0] else []; w += R.sample([x for x in al if x != tv(v) and x not in w], 3)
    return mc(CALC(rf"\{f} {a}"), tv(v), w, rf"$\{f} {a} = {tv(v)[1:-1]}$. " + L("Use the sign of the quadrant and the value for the acute angle.", "Знак берём по четверти, значение по острому углу.", "Таңбасын ширек бойынша, мәнін сүйір бұрыш бойынша аламыз."))
@tpl("elev", 2)
def _(R):
    g = R.choice([30, 45, 60]); d_ = R.randint(4, 40) * 3; c, n = trig("tan", g); v = rt(c * d_, n)
    return mc(L(f"From a point {d_} m from the foot of a tower, the top is seen at an angle of ${g}^\\circ$ to the ground. How tall is the tower?", f"Из точки в {d_} м от основания башни её вершина видна под углом ${g}^\\circ$ к земле. Какова высота башни?", f"Мұнара табанынан {d_} м қашықтықтағы нүктеден оның ұшы жерге ${g}^\\circ$ бұрышпен көрінеді. Мұнараның биіктігі қандай?"), v, [rt(F(d_, 2), 1), rt(F(d_, 2), 3), rt(d_, 2) if g == 45 else rt(F(d_), 1), rt(d_, 3) if g != 60 else rt(F(d_, 3), 3)], rf"$h = {d_} \cdot \tan {g}^\circ = {v[1:-1]}$.", unit=L(" m", " м", " м"))
@tpl("t3060", 2)
def _(R):
    s = R.randint(2, 15); k = R.choice(["hyp", "long", "iso"])
    if k == "iso": return mc(L(f"The legs of an isosceles right triangle are {s} each. What is the length of the hypotenuse?", f"Катеты равнобедренного прямоугольного треугольника равны {s}. Найдите гипотенузу.", f"Тең бүйірлі тікбұрышты үшбұрыштың катеттері {s} санына тең. Гипотенузасын табыңыз."), rt(s, 2), [rt(s, 3), f"${2 * s}$", rt(F(s, 2), 2), rt(2 * s, 2)], rf"$\sqrt{{{s}^2 + {s}^2}} = {s}\sqrt{{2}}$.")
    if k == "hyp": return mc(L(f"In a right triangle the leg opposite the $30^\\circ$ angle is {s}. What is the length of the other leg?", f"В прямоугольном треугольнике катет против угла $30^\\circ$ равен {s}. Найдите другой катет.", f"Тікбұрышты үшбұрышта $30^\\circ$ бұрышқа қарсы катет {s}. Екінші катетті табыңыз."), rt(s, 3), [f"${2 * s}$", rt(s, 2), rt(F(s, 2), 3), rt(F(s, 3), 3)], L("The hypotenuse is twice this leg", "Гипотенуза вдвое больше этого катета", "Гипотенуза бұл катеттен екі есе үлкен") + rf": ${2 * s}$. $\sqrt{{{4 * s * s} - {s * s}}} = {s}\sqrt{{3}}$.")
    return mc(L(f"The hypotenuse of a right triangle is {2 * s} and one angle is $60^\\circ$. What is the length of the leg opposite this angle?", f"Гипотенуза прямоугольного треугольника {2 * s}, один из углов $60^\\circ$. Найдите катет против этого угла.", f"Тікбұрышты үшбұрыштың гипотенузасы {2 * s}, бір бұрышы $60^\\circ$. Осы бұрышқа қарсы катетті табыңыз."), rt(s, 3), [f"${s}$", rt(2 * s, 3), rt(s, 2), rt(F(s, 2), 3)], rf"${2 * s} \cdot \sin 60^\circ = {2 * s} \cdot \frac{{\sqrt{{3}}}}{{2}} = {s}\sqrt{{3}}$.")
@tpl("lawcos", 3)
def _(R):
    a, b = R.randint(3, 15), R.randint(3, 15); g = R.choice([60, 120]); n = a * a + b * b - a * b * (1 if g == 60 else -1)
    if a == b: return None
    return mc(L(f"Two sides of a triangle are {a} and {b}, and the angle between them is ${g}^\\circ$. What is the length of the third side?", f"Две стороны треугольника {a} и {b}, угол между ними ${g}^\\circ$. Найдите третью сторону.", f"Үшбұрыштың екі қабырғасы {a} және {b}, арасындағы бұрыш ${g}^\\circ$. Үшінші қабырғасын табыңыз."), rt(1, n), [rt(1, a * a + b * b), rt(1, a * a + b * b + a * b * (1 if g == 60 else -1)), rt(1, n + a) if n + a != a * a + b * b else rt(1, n + 2 * a), f"${a + b}$"], rf"$c^2 = {a}^2 + {b}^2 - 2 \cdot {a} \cdot {b} \cdot \cos {g}^\circ = {n}$, $c = {sq(n)}$.")
@tpl("lawsin", 3)
def _(R):
    A, B = R.sample([30, 45, 60, 90, 120, 135], 2)
    if A + B >= 180: return None
    k = R.randint(2, 10) * 2; a, b = trig("sin", A), trig("sin", B); side = lambda t: rt(t[0] * k, t[1])
    av = side(a); bv = side(b)
    return mc(L(rf"In triangle $ABC$, $BC = {av[1:-1]}$, $\angle A = {A}^\circ$ and $\angle B = {B}^\circ$. What is the length of $AC$?", rf"В треугольнике $ABC$ $BC = {av[1:-1]}$, $\angle A = {A}^\circ$, $\angle B = {B}^\circ$. Найдите $AC$.", rf"$ABC$ үшбұрышында $BC = {av[1:-1]}$, $\angle A = {A}^\circ$, $\angle B = {B}^\circ$. $AC$ қабырғасын табыңыз."), bv, [av, rt(F(k, 2), 6), rt(k, 3) if bv != rt(k, 3) else rt(k, 2), rt(F(k, 2), 1)], rf"$\frac{{AC}}{{\sin B}} = \frac{{BC}}{{\sin A}} = {k}$, $AC = {k} \cdot \sin {B}^\circ = {bv[1:-1]}$.")
@tpl("trigeq", 2)
def _(R):
    f = R.choice(["sin", "cos", "tan"]); g = R.choice([30, 45, 60]); s = R.choice([1, -1]); v = trig(f, g); V = tv((s * v[0], v[1]))[1:-1]; p = {30: r"\frac{\pi}{6}", 45: r"\frac{\pi}{4}", 60: r"\frac{\pi}{3}"}
    nn = r",\ n \in \mathbb{Z}"; A = {"sin": lambda g, s: rf"$x = (-1)^{{{'n' if s > 0 else 'n+1'}}} {p[g]} + \pi n{nn}$", "cos": lambda g, s: rf"$x = \pm {p[g] if s > 0 else {30: r'frac{5\pi}{6}', 45: r'frac{3\pi}{4}', 60: r'frac{2\pi}{3}'}[g].join([chr(92), ''])} + 2\pi n{nn}$", "tan": lambda g, s: rf"$x = {'' if s > 0 else '-'}{p[g]} + \pi n{nn}$"}[f]
    o = [x for x in (30, 45, 60) if x != g]
    return mc(L(rf"Solve the equation $\{f} x = {V}$.", rf"Решите уравнение: $\{f} x = {V}$", rf"Теңдеуді шешіңіз: $\{f} x = {V}$"), A(g, s), [A(g, -s), A(o[0], s), A(o[1], s)], rf"$\{f} {p[g]} = {tv(v)[1:-1]}$. " + {"sin": L("General solution", "Общее решение", "Жалпы шешімі") + rf": $x = (-1)^n \arcsin a + \pi n$.", "cos": L("General solution", "Общее решение", "Жалпы шешімі") + rf": $x = \pm \arccos a + 2\pi n$.", "tan": L("General solution", "Общее решение", "Жалпы шешімі") + rf": $x = \arctan a + \pi n$."}[f])
@tpl("trigsimp", 2)
def _(R):
    k = R.randint(2, 9); a = R.choice(["1", "2", "3", "4", "5"]); A = "x" if a == "1" else a + "x"; A2 = f"{2 * int(a)}x"
    opts = [(rf"{k}\sin^2 {A} + {k}\cos^2 {A}", f"${k}$", ["$1$", f"${2 * k}$", rf"${k}\sin {A2}$"], r"\sin^2 t + \cos^2 t = 1"),
            (rf"{2 * k}\sin {A} \cos {A}", rf"${k}\sin {A2}$", [rf"${2 * k}\sin {A2}$", rf"${k}\cos {A2}$", rf"${k}\sin {A}$"], r"2\sin t \cos t = \sin 2t"),
            (rf"{k}\cos^2 {A} - {k}\sin^2 {A}", rf"${k}\cos {A2}$", [f"${k}$", rf"${k}\sin {A2}$", rf"$-{k}\cos {A2}$"], r"\cos^2 t - \sin^2 t = \cos 2t"),
            (rf"\frac{{{k} - {k}\cos^2 {A}}}{{\sin {A}}}", rf"${k}\sin {A}$", [rf"${k}\cos {A}$", rf"$\sin {A}$", f"${k}$"], r"1 - \cos^2 t = \sin^2 t"),
            (rf"{k}\tan {A} \cdot \cos {A}", rf"${k}\sin {A}$", [rf"${k}\cos {A}$", f"${k}$", rf"$\frac{{{k}}}{{\sin {A}}}$"], r"\tan t = \frac{\sin t}{\cos t}"),
            (rf"{k} - {2 * k}\sin^2 {A}", rf"${k}\cos {A2}$", [rf"${k}\cos^2 {A}$", rf"${k}\sin {A2}$", rf"$-{k}\cos {A2}$"], r"1 - 2\sin^2 t = \cos 2t")]
    e, r, w, f = R.choice(opts)
    return mc(L(f"Which expression is equivalent to ${e}$?", f"Упростите выражение: ${e}$", f"Өрнекті ықшамдаңыз: ${e}$"), r, w, f"${f}$.")
@tpl("trigrange", 2)
def _(R):
    a, b, c = R.randint(2, 7), R.randint(2, 6), nz(R, -6, 6); f = R.choice(["sin", "cos"]); w = R.choice(["max", "min", "per", "range"]); e = rf"y = {a}\{f} {b}x {sg(c)}"; P = F(2, b); pp = lambda v: pi(v)
    if w == "per": return mc(L(f"What is the smallest positive period of ${e}$?", f"Найдите наименьший положительный период функции ${e}$.", f"${e}$ функциясының ең кіші оң периодын табыңыз."), pp(P), [pp(P / 2) if b != 2 else pp(2), pp(2 * b), pp(F(2, a)) if a != b else pp(F(1, b)), pp(2) if b != 1 else pp(1)], rf"$T = \frac{{2\pi}}{{{b}}} = {pp(P)[1:-1]}$.")
    if w == "range": return mc(L(f"What is the range of ${e}$?", f"Найдите множество значений функции ${e}$.", f"${e}$ функциясының мәндер жиынын табыңыз."), f"$[{c - a}§{c + a}]$", [f"$[{-a}§{a}]$", f"$[{c}§{c + a}]$", f"$[{c - a * b}§{c + a * b}]$"], rf"$-1 \le \{f} {b}x \le 1$, ${c - a} \le y \le {c + a}$.")
    r = c + a if w == "max" else c - a
    return mc(L(f"What is the {'greatest' if w == 'max' else 'least'} value of ${e}$?", f"Найдите {'наибольшее' if w == 'max' else 'наименьшее'} значение функции ${e}$.", f"${e}$ функциясының ең {'үлкен' if w == 'max' else 'кіші'} мәнін табыңыз."), r, [a if w == "max" else -a, c - a if w == "max" else c + a, c + a * b if w == "max" else c - a * b], rf"$-1 \le \{f} {b}x \le 1$: ${a} \cdot {'1' if w == 'max' else '(-1)'} {sg(c)} = {r}$.")
@tpl("doubleang", 3)
def _(R):
    a, b, c = R.choice(TRIP); x, y = R.choice([(a, b), (b, a)]); w = R.choice(["sin", "cos"]); r = F(2 * x * y, c * c) if w == "sin" else F(y * y - x * x, c * c)
    return mc(L(rf"$\alpha$ is an acute angle and $\sin \alpha = \frac{{{x}}}{{{c}}}$. What is the value of $\{w} 2\alpha$?", rf"$\alpha$ острый угол, $\sin \alpha = \frac{{{x}}}{{{c}}}$. Найдите $\{w} 2\alpha$.", rf"$\alpha$ сүйір бұрыш, $\sin \alpha = \frac{{{x}}}{{{c}}}$. $\{w} 2\alpha$ мәнін табыңыз."), r, [F(2 * x, c) if w == "sin" else -r, F(x * y, c * c), F(2 * y, c) if w == "sin" else F(2 * x * y, c * c), 1 - r], rf"$\cos\alpha = \frac{{{y}}}{{{c}}}$. " + (rf"$\sin 2\alpha = 2\sin\alpha\cos\alpha = {fr(r)}$." if w == "sin" else rf"$\cos 2\alpha = \cos^2\alpha - \sin^2\alpha = {fr(r)}$."))

# ---- circles ----
@tpl("circ_eq", 1)
def _(R):
    h, k, r = nz(R, -9, 9), nz(R, -9, 9), R.randint(2, 11); w = R.random() < 0.5; E = lambda h, k, q: f"$(x {sg(-h)})^2 + (y {sg(-k)})^2 = {q}$"
    if w: return mc(L(f"What is the equation of the circle with center ${pt(h, k)}$ and radius {r}?", f"Запишите уравнение окружности с центром ${pt(h, k)}$ и радиусом {r}.", f"Центрі ${pt(h, k)}$, радиусы {r} болатын шеңбердің теңдеуін жазыңыз."), E(h, k, r * r), [E(-h, -k, r * r), E(h, k, r), E(h, k, 2 * r), E(k, h, r * r)], "$(x - a)^2 + (y - b)^2 = r^2$.")
    return mc(L(f"What is the center of the circle {E(h, k, r * r)}?", f"Найдите центр окружности {E(h, k, r * r)}.", f"{E(h, k, r * r)} шеңберінің центрін табыңыз."), f"${pt(h, k)}$", [f"${pt(-h, -k)}$", f"${pt(k, h)}$", f"${pt(-h, k)}$"], "$(x - a)^2 + (y - b)^2 = r^2$: " + L("the center is", "центр", "центрі") + " $(a§b)$.")
@tpl("circ_gen", 3)
def _(R):
    h, k, r = nz(R, -7, 7), nz(R, -7, 7), R.randint(2, 9); c = h * h + k * k - r * r
    if c == 0: return None
    return mc(L(f"What is the radius of the circle ${poly([1, -2 * h, 0])} + y^2 {sg(-2 * k)}y {sg(c)} = 0$?", f"Найдите радиус окружности ${poly([1, -2 * h, 0])} + y^2 {sg(-2 * k)}y {sg(c)} = 0$.", f"${poly([1, -2 * h, 0])} + y^2 {sg(-2 * k)}y {sg(c)} = 0$ шеңберінің радиусын табыңыз."), r, [r * r, abs(c) if abs(c) != r else r + 2, abs(h) + abs(k), r + 1], L("Complete both squares", "Выделим полные квадраты", "Толық квадраттарды бөлеміз") + f": $(x {sg(-h)})^2 + (y {sg(-k)})^2 = {r * r}$, $r = {r}$.", pos=1)
@tpl("arc", 2)
def _(R):
    r = R.randint(3, 18); g = R.choice([30, 40, 45, 60, 72, 80, 90, 100, 120, 135, 144, 150, 160, 240]); w = R.random() < 0.5; f = F(g, 360); v = 2 * r * f if w else r * r * f
    return mc(L(f"In a circle of radius {r}, a central angle measures ${g}^\\circ$. What is the {'length of its arc' if w else 'area of its sector'}?", f"В круге радиуса {r} центральный угол равен ${g}^\\circ$. Найдите {'длину его дуги' if w else 'площадь сектора'}.", f"Радиусы {r} дөңгелекте центрлік бұрыш ${g}^\\circ$. {'Оның доғасының ұзындығын' if w else 'Сектордың ауданын'} табыңыз."), pi(v), [pi(r * r * f if w else 2 * r * f), pi(r * f), pi(v * 2), pi(2 * r if w else r * r)], (rf"$\frac{{{g}}}{{360}} \cdot 2\pi \cdot {r} = {pi(v)[1:-1]}$." if w else rf"$\frac{{{g}}}{{360}} \cdot \pi \cdot {r}^2 = {pi(v)[1:-1]}$."))
@tpl("inscr", 1)
def _(R):
    a = R.randint(20, 85); w = R.random() < 0.5
    return mc(L(f"An inscribed angle and a central angle cut off the same arc. The {'central' if w else 'inscribed'} angle measures ${2 * a if w else a}^\\circ$. What is the {'inscribed' if w else 'central'} angle?", f"Вписанный и центральный углы опираются на одну дугу. {'Центральный' if w else 'Вписанный'} угол равен ${2 * a if w else a}^\\circ$. Найдите {'вписанный' if w else 'центральный'} угол.", f"Іштей сызылған және центрлік бұрыштар бір доғаға тіреледі. {'Центрлік' if w else 'Іштей сызылған'} бұрыш ${2 * a if w else a}^\\circ$. {'Іштей сызылған' if w else 'Центрлік'} бұрышты табыңыз."), a if w else 2 * a, [2 * a if w else a, 180 - 2 * a, 90 - a if w and a != 45 else 180 - a, 4 * a if w else dd(F(a, 2))], L("An inscribed angle is half the central angle on the same arc.", "Вписанный угол вдвое меньше центрального.", "Іштей сызылған бұрыш центрлік бұрыштан екі есе кіші."), unit="°")
@tpl("tangent", 2)
def _(R):
    a, b, c = R.choice(TRIP[:5]); k = R.choice([1, 2, 3]); a, b, c = a * k, b * k, c * k; x, y = R.choice([(a, b), (b, a)])
    return mc(L(f"A point is {c} cm from the center of a circle with radius {x} cm. How long is the tangent from this point to the circle?", f"Точка находится в {c} см от центра окружности радиуса {x} см. Найдите длину касательной из этой точки.", f"Нүкте радиусы {x} см шеңбердің центрінен {c} см қашықтықта. Осы нүктеден жүргізілген жанаманың ұзындығын табыңыз."), y, [c - x, y + k, dd(F(c + x, 2)), x], L("The radius is perpendicular to the tangent", "Радиус перпендикулярен касательной", "Радиус жанамаға перпендикуляр") + rf": $\sqrt{{{c}^2 - {x}^2}} = {y}$.", unit=CM)
@tpl("chord", 2)
def _(R):
    a, b, c = R.choice(TRIP[:5]); k = R.choice([1, 2]); a, b, c = a * k, b * k, c * k; x, y = R.choice([(a, b), (b, a)])
    return mc(L(f"A chord is {2 * x} cm long in a circle with radius {c} cm. How far is the chord from the center?", f"Длина хорды {2 * x} см, радиус окружности {c} см. Найдите расстояние от центра до хорды.", f"Хорданың ұзындығы {2 * x} см, шеңбер радиусы {c} см. Центрден хордаға дейінгі қашықтықты табыңыз."), y, [x, c - x, y + k, 2 * y], L("The perpendicular from the center halves the chord", "Перпендикуляр из центра делит хорду пополам", "Центрден түсірілген перпендикуляр хорданы қақ бөледі") + rf": $\sqrt{{{c}^2 - {x}^2}} = {y}$.", unit=CM)
@tpl("incirc", 2)
def _(R):
    a, b, c = R.choice(TRIP); k = R.randint(1, 3); a, b, c = a * k, b * k, c * k; w = R.random() < 0.5; r = F(a + b - c, 2) if w else F(c, 2)
    return mc(L(f"The sides of a right triangle are {a}, {b} and {c}. What is the radius of its {'inscribed' if w else 'circumscribed'} circle?", f"Стороны прямоугольного треугольника {a}, {b} и {c}. Найдите радиус {'вписанной' if w else 'описанной'} окружности.", f"Тікбұрышты үшбұрыштың қабырғалары {a}, {b} және {c}. {'Іштей' if w else 'Сырттай'} сызылған шеңбердің радиусын табыңыз."), dd(r), [dd(F(c, 2) if w else F(a + b - c, 2)), dd(F(a, 2)), dd(F(a + b, 2)), dd(r + k)], (rf"$r = \frac{{a + b - c}}{{2}} = \frac{{{a} + {b} - {c}}}{{2}} = {dec(r)}$." if w else L("The center is the midpoint of the hypotenuse", "Центр лежит в середине гипотенузы", "Центрі гипотенузаның ортасында") + rf": $R = \frac{{{c}}}{{2}} = {dec(r)}$."), pos=1)
@tpl("rad_deg", 1)
def _(R):
    g = R.choice([15, 18, 20, 24, 36, 40, 50, 54, 75, 80, 100, 108, 110, 140, 144, 160, 200, 220, 250, 260, 280, 320, 340, 105, 165, 195]); f = F(g, 180); w = R.random() < 0.5
    if w: return mc(L(f"What is ${g}^\\circ$ in radians?", f"Выразите ${g}^\\circ$ в радианах.", f"${g}^\\circ$ бұрышын радианмен өрнектеңіз."), pi(f), [pi(2 * f), pi(f / 2), pi(1 / f), pi(1 - f) if f < 1 and f != F(1, 2) else pi(2 - f)], rf"${g} \cdot \frac{{\pi}}{{180}} = {pi(f)[1:-1]}$.")
    return mc(L(f"What is {pi(f)} radians in degrees?", f"Выразите {pi(f)} рад в градусах.", f"{pi(f)} рад бұрышын градуспен өрнектеңіз."), g, [2 * g, dd(F(g, 2)), abs(180 - g), g + 30], rf"${pi(f)[1:-1]} \cdot \frac{{180^\circ}}{{\pi}} = {g}^\circ$.", unit="°")

# ---- solids (advanced) ----
@tpl("cube_diag", 2)
def _(R):
    a = R.randint(2, 14); w = R.choice(["d", "f", "box"])
    if w == "box":
        x, y, z, D = R.choice([(1, 2, 2, 3), (2, 3, 6, 7), (4, 4, 7, 9), (1, 4, 8, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 5, 14, 15), (2, 10, 11, 15)]); k = R.choice([1, 2]); x, y, z, D = x * k, y * k, z * k, D * k
        return mc(L(f"The edges of a rectangular box are {x}, {y} and {z}. What is the length of its diagonal?", f"Рёбра прямоугольного параллелепипеда {x}, {y} и {z}. Найдите его диагональ.", f"Тікбұрышты параллелепипедтің қырлары {x}, {y} және {z}. Диагоналін табыңыз."), D, [x + y + z, D + 1, D * D, D - 1], rf"$\sqrt{{{x}^2 + {y}^2 + {z}^2}} = \sqrt{{{D * D}}} = {D}$.", pos=1)
    n = 3 if w == "d" else 2
    return mc(L(f"The edge of a cube is {a}. What is the length of {'the diagonal of the cube' if w == 'd' else 'the diagonal of one face'}?", f"Ребро куба {a}. Найдите диагональ {'куба' if w == 'd' else 'его грани'}.", f"Кубтың қыры {a}. {'Кубтың' if w == 'd' else 'Оның жағының'} диагоналін табыңыз."), rt(a, n), [rt(a, 5 - n), f"${n * a}$", rt(F(a, 2), n), rt(2 * a, n)], rf"$\sqrt{{{n} \cdot {a}^2}} = {a}\sqrt{{{n}}}$.")
@tpl("cone_slant", 2)
def _(R):
    a, b, c = R.choice(TRIP[:5]); r, h = R.choice([(a, b), (b, a)]); w = R.choice(["lat", "tot"]); v = r * c + (r * r if w == "tot" else 0)
    return mc(L(f"A cone has a base radius of {r} cm and a height of {h} cm. What is its {'lateral' if w == 'lat' else 'total'} surface area?", f"Радиус основания конуса {r} см, высота {h} см. Найдите площадь {'боковой' if w == 'lat' else 'полной'} поверхности.", f"Конустың табан радиусы {r} см, биіктігі {h} см. {'Бүйір' if w == 'lat' else 'Толық'} бетінің ауданын табыңыз."), pi(v), [pi(r * h + (r * r if w == "tot" else 0)), pi(2 * r * c), pi(r * c if w == "tot" else r * c + r * r), pi(F(r * r * h, 3))], rf"$l = \sqrt{{{r}^2 + {h}^2}} = {c}$, $S = \pi r l" + (rf" + \pi r^2" if w == "tot" else "") + rf" = {v}\pi$.", unit=CM2)
@tpl("cyl_surf", 2)
def _(R):
    r, h = R.randint(2, 10), R.randint(3, 15); w = R.choice([0, 1]); v = 2 * r * h + (2 * r * r if w else 0)
    return mc(L(f"A cylinder has a radius of {r} cm and a height of {h} cm. What is its {'total' if w else 'lateral'} surface area?", f"Радиус цилиндра {r} см, высота {h} см. Найдите площадь {'полной' if w else 'боковой'} поверхности.", f"Цилиндрдің радиусы {r} см, биіктігі {h} см. {'Толық' if w else 'Бүйір'} бетінің ауданын табыңыз."), pi(v), [pi(2 * r * h if w else 2 * r * h + 2 * r * r), pi(r * r * h), pi(r * h), pi(2 * r * h + r * r)], (rf"$S = 2\pi r h + 2\pi r^2 = {v}\pi$." if w else rf"$S = 2\pi r h = {v}\pi$."), unit=CM2)
@tpl("pyr_apoth", 3)
def _(R):
    a, b, c = R.choice(TRIP[:4]); h, m = R.choice([(a, b), (b, a)]); s = 2 * m; lat = 2 * s * c
    return mc(L(f"A regular square pyramid has a base side of {s} cm and a height of {h} cm. What is its lateral surface area?", f"Сторона основания правильной четырёхугольной пирамиды {s} см, высота {h} см. Найдите площадь боковой поверхности.", f"Дұрыс төртбұрышты пирамида табанының қабырғасы {s} см, биіктігі {h} см. Бүйір бетінің ауданын табыңыз."), lat, [2 * s * h, lat + s * s, lat // 2, 4 * s * c], L("The height of a side face is", "Апофема равна", "Апофемасы") + rf" $\sqrt{{{h}^2 + {m}^2}} = {c}$. $S = 4 \cdot \frac{{{s} \cdot {c}}}{{2}} = {lat}$.", unit=CM2)
@tpl("prism", 2)
def _(R):
    a = R.randint(2, 12); h = R.randint(3, 15); v = rt(F(a * a * h, 4), 3)
    return mc(L(f"The base of a right prism is an equilateral triangle with side {a}, and the height of the prism is {h}. What is its volume?", f"В основании прямой призмы правильный треугольник со стороной {a}, высота призмы {h}. Найдите объём.", f"Тік призманың табаны қабырғасы {a} болатын дұрыс үшбұрыш, призманың биіктігі {h}. Көлемін табыңыз."), v, [rt(F(a * a * h, 2), 3), rt(F(a * a * h, 12), 3), f"${fr(F(a * a * h, 2))}$", rt(F(a * a * h, 4), 2)], rf"$S = \frac{{a^2\sqrt{{3}}}}{{4}} = {rt(F(a * a, 4), 3)[1:-1]}$, $V = S \cdot {h} = {v[1:-1]}$.")
@tpl("inscr_solid", 3)
def _(R):
    r = R.randint(1, 9); w = R.choice([0, 1])
    if w: return mc(L(f"A sphere touches all faces of a cube with edge {2 * r}. What is the volume of the sphere?", f"Шар вписан в куб с ребром {2 * r}. Найдите объём шара.", f"Шар қыры {2 * r} кубқа іштей сызылған. Шардың көлемін табыңыз."), pi(F(4 * r ** 3, 3)), [pi(F(32 * r ** 3, 3)), pi(4 * r * r), pi(F(r ** 3, 3)), pi(8 * r ** 3)], rf"$r = {r}$, $V = \frac{{4}}{{3}}\pi r^3 = {pi(F(4 * r ** 3, 3))[1:-1]}$.")
    return mc(L(f"A cone and a cylinder have the same base and the same height. The volume of the cylinder is {3 * r * 7}. What is the volume of the cone?", f"Конус и цилиндр имеют общее основание и равные высоты. Объём цилиндра {3 * r * 7}. Найдите объём конуса.", f"Конус пен цилиндрдің табаны ортақ, биіктіктері тең. Цилиндрдің көлемі {3 * r * 7}. Конустың көлемін табыңыз."), 7 * r, [dd(F(21 * r, 2)), 63 * r, 14 * r, 21 * r], f"${21 * r} : 3 = {7 * r}$.", pos=1)

# ---- coordinates and vectors ----
@tpl("dist", 1)
def _(R):
    a, b, c = R.choice(TRIP[:4]); x, y = R.randint(-6, 6), R.randint(-6, 6); s, t = R.choice([1, -1]), R.choice([1, -1]); a, b = R.choice([(a, b), (b, a)])
    return mc(L(f"What is the distance between ${pt(x, y)}$ and ${pt(x + s * a, y + t * b)}$?", f"Найдите расстояние между точками ${pt(x, y)}$ и ${pt(x + s * a, y + t * b)}$.", f"${pt(x, y)}$ және ${pt(x + s * a, y + t * b)}$ нүктелерінің арақашықтығын табыңыз."), c, [a + b, c * c, abs(a - b), c + 1], rf"$\sqrt{{{a}^2 + {b}^2}} = {c}$.", pos=1)
@tpl("midpoint", 1)
def _(R):
    a, b, m, n = [R.randint(-9, 9) for _ in range(4)]; c, e = 2 * m - a, 2 * n - b
    if (a, b) == (c, e): return None
    return mc(L(f"$M$ is the midpoint of $AB$. $A{pt(a, b)}$ and $M{pt(m, n)}$. What are the coordinates of $B$?", f"$M$ середина отрезка $AB$, $A{pt(a, b)}$, $M{pt(m, n)}$. Найдите координаты точки $B$.", f"$M$ нүктесі $AB$ кесіндісінің ортасы, $A{pt(a, b)}$, $M{pt(m, n)}$. $B$ нүктесінің координаталарын табыңыз."), f"${pt(c, e)}$", [f"${pt(a + 2 * m, b + 2 * n)}$", f"${pt(F(a + m, 2), F(b + n, 2))}$", f"${pt(m - a, n - b)}$", f"${pt(-c, -e)}$"], f"$x = 2 \\cdot {pr(m)} - {pr(a)} = {c}$, $y = 2 \\cdot {pr(n)} - {pr(b)} = {e}$.")
@tpl("vec_lin", 1)
def _(R):
    a, b = (R.randint(-6, 6), R.randint(-6, 6)), (R.randint(-6, 6), R.randint(-6, 6)); k, m = R.randint(2, 4), nz(R, -3, 3); r = tuple(k * x + m * y for x, y in zip(a, b)); v = r"\vec{a}", r"\vec{b}"
    return mc(L(rf"Given $\vec{{a}} = {pt(*a)}$ and $\vec{{b}} = {pt(*b)}$, what is ${k}\vec{{a}} {'+' if m > 0 else '-'} {co(abs(m), v[1])}$?", rf"Даны векторы $\vec{{a}} = {pt(*a)}$ и $\vec{{b}} = {pt(*b)}$. Найдите ${k}\vec{{a}} {'+' if m > 0 else '-'} {co(abs(m), v[1])}$.", rf"$\vec{{a}} = {pt(*a)}$ және $\vec{{b}} = {pt(*b)}$ векторлары берілген. ${k}\vec{{a}} {'+' if m > 0 else '-'} {co(abs(m), v[1])}$ векторын табыңыз."), f"${pt(*r)}$", [f"${pt(*[k * x - m * y for x, y in zip(a, b)])}$", f"${pt(*[x + y for x, y in zip(a, b)])}$", f"${pt(*[k * (x + y) for x, y in zip(a, b)])}$", f"${pt(r[1], r[0])}$"], f"$({k} \\cdot {pr(a[0])} {'+' if m > 0 else '-'} {abs(m)} \\cdot {pr(b[0])}§{k} \\cdot {pr(a[1])} {'+' if m > 0 else '-'} {abs(m)} \\cdot {pr(b[1])}) = {pt(*r)}$.")
@tpl("vec_dot", 1)
def _(R):
    a, b = (nz(R, -7, 7), nz(R, -7, 7)), (nz(R, -7, 7), nz(R, -7, 7)); r = a[0] * b[0] + a[1] * b[1]
    return mc(L(rf"What is the dot product of $\vec{{a}} = {pt(*a)}$ and $\vec{{b}} = {pt(*b)}$?", rf"Найдите скалярное произведение векторов $\vec{{a}} = {pt(*a)}$ и $\vec{{b}} = {pt(*b)}$.", rf"$\vec{{a}} = {pt(*a)}$ және $\vec{{b}} = {pt(*b)}$ векторларының скаляр көбейтіндісін табыңыз."), r, [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0], sum(a) * sum(b), -r if r else 1], f"${pr(a[0])} \\cdot {pr(b[0])} + {pr(a[1])} \\cdot {pr(b[1])} = {r}$.")
@tpl("vec_perp", 2)
def _(R):
    a = (nz(R, -6, 6), nz(R, -6, 6)); y = nz(R, -6, 6); par = R.random() < 0.5; x = F(a[0] * y, a[1]) if par else F(-a[1] * y, a[0])
    if x.denominator > 2: return None
    return mc(L(rf"For what value of $x$ are $\vec{{a}} = {pt(*a)}$ and $\vec{{b}} = (x§{y})$ {'parallel' if par else 'perpendicular'}?", rf"При каком $x$ векторы $\vec{{a}} = {pt(*a)}$ и $\vec{{b}} = (x§{y})$ {'коллинеарны' if par else 'перпендикулярны'}?", rf"$x$-тің қандай мәнінде $\vec{{a}} = {pt(*a)}$ және $\vec{{b}} = (x§{y})$ векторлары {'коллинеар' if par else 'перпендикуляр'} болады?"), x, [-x, F(-a[1] * y, a[0]) if par else F(a[0] * y, a[1]), a[0], x + 1], (rf"$\frac{{x}}{{{a[0]}}} = \frac{{{y}}}{{{a[1]}}}$, $x = {fr(x)}$." if par else rf"$\vec{{a}} \cdot \vec{{b}} = 0$: ${co(a[0])} {sg(a[1] * y)} = 0$, $x = {fr(x)}$."))
@tpl("vec_len", 1)
def _(R):
    a, b, c = R.choice(TRIP[:5]); k = R.choice([1, 2]); s, t = R.choice([1, -1]), R.choice([1, -1]); a, b, c = a * k, b * k, c * k
    if R.random() < 0.5: a, b = b, a
    return mc(L(rf"What is the length of the vector ${pt(s * a, t * b)}$?", rf"Найдите длину вектора ${pt(s * a, t * b)}$.", rf"${pt(s * a, t * b)}$ векторының ұзындығын табыңыз."), c, [a + b, abs(s * a + t * b) or 1, c * c, c + k], rf"$\sqrt{{{pr(s * a)}^2 + {pr(t * b)}^2}} = {c}$.", pos=1)
@tpl("vec_angle", 3)
def _(R):
    k, m = R.randint(1, 6), R.randint(1, 6); a = R.choice([((1, 0), (1, 1), 45), ((1, 0), (-1, 1), 135), ((1, 1), (-1, 1), 90), ((2, 1), (-1, 2), 90), ((3, 1), (1, 2), 45), ((2, 1), (1, 3), 45), ((1, 2), (-3, -1), 135), ((3, 2), (-5, 1), 135), ((1, 3), (-3, 1), 90), ((4, 3), (1, 7), 45)]); u, v = tuple(k * x for x in a[0]), tuple(m * x for x in a[1])
    d_ = u[0] * v[0] + u[1] * v[1]; n = (u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2); cs = {45: r"\frac{\sqrt{2}}{2}", 135: r"-\frac{\sqrt{2}}{2}", 90: "0"}[a[2]]
    return mc(L(f"What is the angle between the vectors ${pt(*u)}$ and ${pt(*v)}$?", f"Найдите угол между векторами ${pt(*u)}$ и ${pt(*v)}$.", f"${pt(*u)}$ және ${pt(*v)}$ векторларының арасындағы бұрышты табыңыз."), a[2], [180 - a[2] if a[2] != 90 else 60, 60, 30, 120], rf"$\cos\varphi = \frac{{{d_}}}{{\sqrt{{{n}}}}} = {cs}$.", unit="°")

# ---- conics ----
@tpl("ellipse", 2)
def _(R):
    c, b, a = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 6, 10), (6, 8, 10)]) ; w = R.choice(["foc", "ecc", "maj"]); eq = rf"\frac{{x^2}}{{{a * a}}} + \frac{{y^2}}{{{b * b}}} = 1"; f = lambda p: rf"$(\pm {p}§0)$"
    if w == "foc": return mc(L(f"What are the foci of the ellipse ${eq}$?", f"Найдите фокусы эллипса ${eq}$.", f"${eq}$ эллипсінің фокустарын табыңыз."), f(c), [f(a), f(b) if b != c else f(1), rf"$(0§\pm {c})$"], rf"$c = \sqrt{{{a * a} - {b * b}}} = {c}$.")
    if w == "ecc": return mc(L(f"What is the eccentricity of the ellipse ${eq}$?", f"Найдите эксцентриситет эллипса ${eq}$.", f"${eq}$ эллипсінің эксцентриситетін табыңыз."), F(c, a), [F(b, a), F(a, c), F(c, b) if F(c, b) != F(a, c) else F(1, a)], rf"$c = \sqrt{{{a * a} - {b * b}}} = {c}$, $e = \frac{{c}}{{a}} = {fr(F(c, a))}$.", pos=1)
    return mc(L(f"A point lies on the ellipse ${eq}$. What is the sum of its distances to the two foci?", f"Точка лежит на эллипсе ${eq}$. Чему равна сумма расстояний от неё до фокусов?", f"Нүкте ${eq}$ эллипсінде жатыр. Одан фокустарға дейінгі қашықтықтардың қосындысы неге тең?"), 2 * a, [a, 2 * b, 2 * c, a * a], rf"$2a = 2 \cdot {a} = {2 * a}$.", pos=1)
@tpl("hyper", 2)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 6, 10), (6, 8, 10), (8, 15, 17), (15, 8, 17)]); w = R.choice(["asy", "ecc", "foc"]); eq = rf"\frac{{x^2}}{{{a * a}}} - \frac{{y^2}}{{{b * b}}} = 1"; g = lambda v: rf"$y = \pm {fr(v)}x$" if F(v).denominator > 1 else rf"$y = \pm {co(F(v))}$"
    if w == "asy": return mc(L(f"What are the asymptotes of the hyperbola ${eq}$?", f"Найдите асимптоты гиперболы ${eq}$.", f"${eq}$ гиперболасының асимптоталарын табыңыз."), g(F(b, a)), [g(F(a, b)), g(F(c, a)), g(F(b * b, a * a))], rf"$y = \pm \frac{{b}}{{a}}x$, $a = {a}$, $b = {b}$.")
    if w == "ecc": return mc(L(f"What is the eccentricity of the hyperbola ${eq}$?", f"Найдите эксцентриситет гиперболы ${eq}$.", f"${eq}$ гиперболасының эксцентриситетін табыңыз."), F(c, a), [F(a, c), F(b, a), F(c, b)], rf"$c = \sqrt{{{a * a} + {b * b}}} = {c}$, $e = {fr(F(c, a))}$.", pos=1)
    f = lambda p: rf"$(\pm {p}§0)$"
    return mc(L(f"What are the foci of the hyperbola ${eq}$?", f"Найдите фокусы гиперболы ${eq}$.", f"${eq}$ гиперболасының фокустарын табыңыз."), f(c), [f(a), f(b), rf"$(0§\pm {c})$"], rf"$c = \sqrt{{{a * a} + {b * b}}} = {c}$.")
@tpl("parab", 2)
def _(R):
    p = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]); w = R.random() < 0.5; k = 2 * p; f = F(p, 2); x = R.random() < 0.6; eq = f"y^2 = {k}x" if x else f"x^2 = {k}y"; P = lambda v: f"$({fr(v)}§0)$" if x else f"$(0§{fr(v)})$"; var = "x" if x else "y"
    if w: return mc(L(f"What is the focus of the parabola ${eq}$?", f"Найдите фокус параболы ${eq}$.", f"${eq}$ параболасының фокусын табыңыз."), P(f), [P(-f), P(F(p)), P(F(k)), f"$(0§{fr(f)})$" if x else f"$({fr(f)}§0)$"], rf"$2p = {k}$, $\frac{{p}}{{2}} = {fr(f)}$.")
    D = lambda v: f"${var} = {fr(v)}$"
    return mc(L(f"What is the directrix of the parabola ${eq}$?", f"Найдите директрису параболы ${eq}$.", f"${eq}$ параболасының директрисасын табыңыз."), D(-f), [D(f), D(F(-p)), D(F(-k)), f"${'y' if x else 'x'} = {fr(-f)}$"], rf"$2p = {k}$, " + L("directrix", "директриса", "директриса") + rf" ${var} = -\frac{{p}}{{2}} = {fr(-f)}$.")
@tpl("line_circle", 3)
def _(R):
    a, b, c = R.choice(TRIP[:4]); k = nz(R, -6, 6) * c; r = R.randint(1, 9); d_ = abs(k) // c; o = [L("They touch at one point", "Касаются в одной точке", "Бір нүктеде жанасады"), L("They meet at two points", "Пересекаются в двух точках", "Екі нүктеде қиылысады"), L("They have no common points", "Не имеют общих точек", "Ортақ нүктесі жоқ")]; i = 0 if d_ == r else 1 if d_ < r else 2
    return mc(L(f"How are the line ${a}x + {b}y {sg(k)} = 0$ and the circle $x^2 + y^2 = {r * r}$ placed?", f"Как расположены прямая ${a}x + {b}y {sg(k)} = 0$ и окружность $x^2 + y^2 = {r * r}$?", f"${a}x + {b}y {sg(k)} = 0$ түзуі мен $x^2 + y^2 = {r * r}$ шеңбері қалай орналасқан?"), o[i], [x for j, x in enumerate(o) if j != i] + [L("The line passes through the center", "Прямая проходит через центр", "Түзу центр арқылы өтеді")], rf"$d = \frac{{{abs(k)}}}{{\sqrt{{{a}^2 + {b}^2}}}} = {d_}$, $r = {r}$.")
