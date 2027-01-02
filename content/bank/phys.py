"""Physics, part 1: helpers and mechanics. Used by AP Physics 1, CSCA Physics and ЕНТ physics (Russian and Kazakh).

Numbers are chosen so that answers are exact. Every wrong choice is a typical mistake:
a forgotten square, a missing half, a product instead of a quotient.
"""
from .core import *
import math

BIG = 1e5   # from here on a number is written with a power of ten
def n_(v):
    """A number the way it is written in physics: 12, 0.35, 2.4 \\times 10^{5}."""
    if isinstance(v, str): return v
    v = F(v).limit_denominator(10 ** 15) if not isinstance(v, F) else v
    if v == 0: return "0"
    a = abs(float(v))
    if 1e-3 <= a < BIG:
        s = f"{float(v):.6f}".rstrip("0").rstrip("."); return s
    e = math.floor(math.log10(a) + 1e-12); m = f"{float(v) / 10 ** e:.4f}".rstrip("0").rstrip(".")
    return (rf"{m} \times 10^{{{e}}}" if m not in ("1", "-1") else ("-" if m[0] == "-" else "") + rf"10^{{{e}}}")
def m_(v): return f"${n_(v)}$"
def ok(v, k=3):
    """True if the number can be written exactly with k digits."""
    v = F(v)
    if v == 0: return True
    s = f"{abs(float(v)):.12e}".split("e")[0].replace(".", "").rstrip("0"); return len(s) <= k
def U(en, ru=None, kk=None): return L(" " + en, " " + (ru or en), " " + (kk or ru or en))
MS, MS2, M, KM, KG, N, J, W, S, PA, KPA = U("m/s", "м/с"), U("m/s²", "м/с²"), U("m", "м"), U("km", "км"), U("kg", "кг"), U("N", "Н"), U("J", "Дж"), U("W", "Вт"), U("s", "с"), U("Pa", "Па"), U("kPa", "кПа")
NM, KW, HZ, KGM, KGMS, RAD, RADS, RADS2 = U("N/m", "Н/м"), U("kW", "кВт"), U("Hz", "Гц"), U("kg/m³", "кг/м³"), U("kg·m/s", "кг·м/с"), U("rad", "рад"), U("rad/s", "рад/с"), U("rad/s²", "рад/с²")
NMT, KGM2, KGM2S, CM, PCT, KMH = U("N·m", "Н·м"), U("kg·m²", "кг·м²"), U("kg·m²/s", "кг·м²/с"), U("cm", "см"), U("%"), U("km/h", "км/ч", "км/сағ")

LAW = {k: L(a + ": ", b + ": ", c + ": ") for k, (a, b, c) in {
 "pyth": ("The vectors are perpendicular", "Векторы перпендикулярны", "Векторлар өзара перпендикуляр"), "comp": ("Component along the axis", "Проекция на ось", "Оське түсірілген проекция"), "def_v": ("Average velocity", "Средняя скорость", "Орташа жылдамдық"), "def_a": ("Acceleration", "Ускорение", "Үдеу"),
 "uat": ("Motion with constant acceleration", "Равноускоренное движение", "Бірқалыпты үдемелі қозғалыс"), "v2": ("Without time", "Формула без времени", "Уақыт қатыспайтын формула"), "fall": ("Free fall", "Свободное падение", "Еркін түсу"), "area": ("The area under the graph", "Площадь под графиком", "График астындағы аудан"), "slope": ("The slope of the graph", "Наклон графика", "Графиктің көлбеулігі"),
 "proj": ("The two directions are independent", "Движения по осям независимы", "Осьтер бойымен қозғалыс бір-біріне тәуелсіз"), "n2": ("Newton's second law", "Второй закон Ньютона", "Ньютонның екінші заңы"), "n3": ("Newton's third law", "Третий закон Ньютона", "Ньютонның үшінші заңы"), "bal": ("The forces balance", "Силы уравновешены", "Күштер теңгерілген"),
 "fric": ("Friction", "Сила трения", "Үйкеліс күші"), "hooke": ("Hooke's law", "Закон Гука", "Гук заңы"), "cent": ("Centripetal acceleration", "Центростремительное ускорение", "Центрге тартқыш үдеу"), "centf": ("The net force points to the center", "Равнодействующая направлена к центру", "Тең әрекетті күш центрге бағытталған"), "grav": ("Law of gravitation", "Закон всемирного тяготения", "Бүкіләлемдік тартылыс заңы"),
 "work": ("Work", "Работа", "Жұмыс"), "ke": ("Kinetic energy", "Кинетическая энергия", "Кинетикалық энергия"), "pe": ("Potential energy", "Потенциальная энергия", "Потенциалдық энергия"), "wke": ("The work of the net force changes the kinetic energy", "Работа всех сил меняет кинетическую энергию", "Барлық күштің жұмысы кинетикалық энергияны өзгертеді"), "econ": ("Energy is conserved", "Энергия сохраняется", "Энергия сақталады"),
 "power": ("Power", "Мощность", "Қуат"), "eff": ("Efficiency", "КПД", "ПӘК"), "mom": ("Momentum", "Импульс тела", "Дене импульсі"), "imp": ("Impulse equals the change of momentum", "Импульс силы равен изменению импульса", "Күш импульсі дене импульсінің өзгерісіне тең"), "pcon": ("Momentum is conserved", "Импульс сохраняется", "Импульс сақталады"),
 "rot": ("Rotation works like straight motion", "Вращение похоже на прямолинейное движение", "Айналу түзусызықты қозғалысқа ұқсас"), "torq": ("Torque", "Момент силы", "Күш моменті"), "iner": ("Rotational inertia", "Момент инерции", "Инерция моменті"), "n2r": ("Newton's second law for rotation", "Второй закон Ньютона для вращения", "Айналу үшін Ньютонның екінші заңы"), "tbal": ("The torques balance", "Моменты сил равны", "Күш моменттері тең"),
 "rke": ("Rotational energy", "Энергия вращения", "Айналу энергиясы"), "L": ("Angular momentum", "Момент импульса", "Импульс моменті"), "Lcon": ("Angular momentum is conserved", "Момент импульса сохраняется", "Импульс моменті сақталады"), "orb": ("Gravity keeps the satellite on the orbit", "Спутник удерживает сила тяготения", "Серікті тартылыс күші ұстап тұрады"), "kep": ("Kepler's third law", "Третий закон Кеплера", "Кеплердің үшінші заңы"),
 "per": ("Period", "Период", "Период"), "shm": ("Compare with the general form", "Сравним с общим видом", "Жалпы түрімен салыстырамыз"), "rho": ("Density", "Плотность", "Тығыздық"), "pres": ("Pressure", "Давление", "Қысым"), "hyd": ("Pressure of a liquid", "Давление жидкости", "Сұйық қысымы"), "pasc": ("Pascal's law", "Закон Паскаля", "Паскаль заңы"), "arch": ("Buoyant force", "Сила Архимеда", "Архимед күші"),
 "cont": ("The same volume passes every second", "За секунду проходит одинаковый объём", "Секундына бірдей көлем өтеді"), "bern": ("Bernoulli's equation", "Уравнение Бернулли", "Бернулли теңдеуі")}.items()}
def X(law, *formula, u="."):
    """Explanation: the law by name, then the numbers, then the unit if it is not in the answer."""
    return LAW[law] + "; ".join(formula) + u

def an(R, stem, v, wrong, why, unit="", zero=False, **kw):
    """A numerical question. Wrong answers too close to the right one, or not positive, are dropped."""
    if not ok(v, 4): return None
    v, out = F(v), []
    pool = [F(x).limit_denominator(10 ** 12) if not isinstance(x, F) else x for x in wrong if x is not None]
    more = [v * k for k in (2, F(1, 2), F(3, 2), 4, F(1, 4), 3, F(5, 4), F(3, 4))]; head = more[:4]; R.shuffle(head)
    for x in pool + head + more[4:]:
        if len(out) == 4: break   # the fourth is used only where a question has five choices
        if len(out) == 3 and v <= 100 < x and getattr(unit, "v", [unit])[0].strip() == "%": continue
        if x <= 0 < v or x == v or not ok(x, 3) or any(abs(x - y) <= abs(y) / 25 for y in [v] + out): continue
        out.append(x)
    if len(out) < 3: return None
    return mc(stem, m_(v) + unit if unit else m_(v), [m_(x) + unit if unit else m_(x) for x in out], why, **kw)
def word(stem, right, wrong, why, **kw): return mc(stem, right, wrong, why, **kw)
def raz(k):
    """Russian plural: в 2 раза, в 5 раз, в 1,5 раза."""
    k = F(k)
    return "раз" if k.denominator == 1 and not (k % 10 in (2, 3, 4) and k % 100 not in (12, 13, 14)) else "раза"
def times(k):
    """"2 times greater" in three languages; k > 1 grows, k < 1 falls."""
    k = F(k)
    if k == 1: return L("It stays the same", "Не изменится", "Өзгермейді")
    g = k > 1; z = k if g else 1 / k; q = n_(z)
    return L(f"It becomes ${q}$ times {'greater' if g else 'smaller'}", f"{'Увеличится' if g else 'Уменьшится'} в ${q}$ {raz(z)}", f"${q}$ есе {'артады' if g else 'кемиді'}")
def ratio(R, stem, k, wrong, why):
    k, out = F(k), []
    for x in list(wrong) + [1 / k, k ** 2, 1, 2 * k, k / 2, 3 * k]:
        x = F(x)
        if x != k and x not in out and len(out) < 3 and ok(max(x, 1 / x), 3): out.append(x)
    return mc(stem, times(k), [times(x) for x in out], why) if ok(max(k, 1 / k), 3) else None
ANG = {30: (F(1, 2), None), 37: (F(3, 5), F(4, 5)), 53: (F(4, 5), F(3, 5)), 60: (None, F(1, 2))}
def trig(a): s, c = ANG[a]; return "(" + ", ".join(x for x in (rf"$\sin {a}^\circ = {n_(s)}$" if s else "", rf"$\cos {a}^\circ = {n_(c)}$" if c else "") if x) + ")"
G = L(" Take $g = 10$ m/s².", " Примите $g = 10$ м/с².", " $g = 10$ м/с² деп алыңыз.")
WHO = [("A car", "Автомобиль", "Автомобиль"), ("A cyclist", "Велосипедист", "Велосипедші"), ("A train", "Поезд", "Пойыз"), ("A motorcycle", "Мотоцикл", "Мотоцикл"), ("A bus", "Автобус", "Автобус")]
BOD = [("box", "ящик", "жәшік"), ("crate", "контейнер", "контейнер"), ("sled", "сани", "шана"), ("block", "брусок", "білеуше"), ("cart", "тележка", "арба")]

# ---- 1. kinematics ----
TRI = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20), (7, 24, 25), (15, 20, 25), (10, 24, 26), (18, 24, 30), (20, 21, 29), (30, 40, 50), (12, 35, 37), (27, 36, 45)]
@tpl("p_vec_sum", 1)
def _(R):
    a, b, c = R.choice(TRI); a, b = R.choice([(a, b), (b, a)]); k = R.choice([0, 1, 2])
    st = [L(f"Two perpendicular forces of {a} N and {b} N act on an object. What is the magnitude of their sum?", f"На тело действуют две взаимно перпендикулярные силы {a} Н и {b} Н. Чему равен модуль их равнодействующей?", f"Денеге өзара перпендикуляр {a} Н және {b} Н екі күш әрекет етеді. Олардың тең әрекетті күшінің модулі неге тең?"),
          L(f"A hiker walks {a} km east and then {b} km north. What is the magnitude of the displacement?", f"Турист прошёл {a} км на восток, а потом {b} км на север. Чему равен модуль перемещения?", f"Турист шығысқа қарай {a} км, содан кейін солтүстікке қарай {b} км жүрді. Орын ауыстыру модулі неге тең?"),
          L(f"A plane flies north at {a * 10} km/h relative to the air. A wind blows east at {b * 10} km/h. What is the speed of the plane relative to the ground?", f"Самолёт летит на север со скоростью {a * 10} км/ч относительно воздуха. Ветер дует на восток со скоростью {b * 10} км/ч. Какова скорость самолёта относительно земли?", f"Ұшақ ауаға қатысты солтүстікке {a * 10} км/сағ жылдамдықпен ұшады. Жел шығысқа {b * 10} км/сағ жылдамдықпен соғады. Ұшақтың жерге қатысты жылдамдығы қандай?")][k]
    f = 10 if k == 2 else 1; return an(R, st, c * f, [(a + b) * f, abs(a - b) * f, F(a + b, 2) * f], X("pyth", rf"$\sqrt{{{a * f}^2 + {b * f}^2}} = {c * f}$"), [N, KM, KMH][k])
@tpl("p_vec_comp", 2)
def _(R):
    a = R.choice([30, 37, 53, 60]); s, c = ANG[a]; v = R.choice([10, 20, 30, 40, 50, 60, 80, 100]); h = R.choice([0, 1]); z = c if h else s
    if z is None: return None
    ax = [("vertical", "вертикальную", "тік"), ("horizontal", "горизонтальную", "көлденең")][h]; fn = [r"\sin", r"\cos"][h]
    return an(R, L(f"A rope pulls a box with a force of {v} N at ${a}^\\circ$ above the horizontal. What is the {ax[0]} component of the force? ", f"Верёвка тянет ящик с силой {v} Н под углом ${a}^\\circ$ к горизонту. Найдите {ax[1]} составляющую силы. ", f"Арқан жәшікті көкжиекке ${a}^\\circ$ бұрыш жасай {v} Н күшпен тартады. Күштің {ax[2]} құраушысын табыңыз. ") + trig(a), v * z, [v * (1 - z), v * (s or F(87, 100)) if h else v * (c or F(87, 100)), v, v / z], X("comp", rf"${v}{fn} {a}^\circ = {v} \cdot {n_(z)} = {n_(v * z)}$"), N)
@tpl("p_vec_range", 2)
def _(R):
    a, b = R.randint(3, 15), R.randint(3, 15)
    if abs(a - b) < 2: return None
    lo, hi = abs(a - b), a + b; bad = R.choice([hi + R.randint(1, 5), lo - 1]); good = R.sample(range(lo, hi + 1), 3)
    return mc(L(f"Two forces have magnitudes {a} N and {b} N. Which value cannot be the magnitude of their sum?", f"Модули двух сил равны {a} Н и {b} Н. Какое значение не может принимать модуль их равнодействующей?", f"Екі күштің модулі {a} Н және {b} Н. Тең әрекетті күштің модулі қандай мәнді қабылдай алмайды?"), m_(bad) + N, [m_(x) + N for x in good], L(f"The sum lies between ${lo}$ N (opposite directions) and ${hi}$ N (the same direction).", f"Сумма лежит между ${lo}$ Н (силы противоположны) и ${hi}$ Н (силы сонаправлены).", f"Қосынды ${lo}$ Н (қарама-қарсы бағытта) мен ${hi}$ Н (бағыттас) аралығында жатады."))
@tpl("p_vec_boat", 3)
def _(R):
    v, u = R.choice([(4, 3), (5, 2), (4, 2), (6, 3), (8, 6), (5, 3), (2, 1), (8, 2), (10, 4), (5, 4)]); t = R.choice([10, 15, 20, 25, 30, 40, 50]); w = v * t
    return an(R, L(f"A river is {w} m wide and flows at {u} m/s. A boat crosses it, always pointing straight at the other bank, at {v} m/s relative to the water. How far downstream does the boat land?", f"Ширина реки {w} м, скорость течения {u} м/с. Лодка плывёт со скоростью {v} м/с относительно воды и всё время направлена перпендикулярно берегу. На сколько метров её снесёт течением?", f"Өзеннің ені {w} м, ағыс жылдамдығы {u} м/с. Қайық суға қатысты {v} м/с жылдамдықпен жүзіп, үнемі жағаға перпендикуляр бағытталған. Ағыс оны неше метрге ығыстырады?"), u * t, [w, F(w, u), (u + v) * t, t], X("proj", rf"$t = \frac{{{w}}}{{{v}}} = {t}$", rf"${u} \cdot {t} = {u * t}$"), M)
VEC = [("velocity", "скорость", "жылдамдық"), ("acceleration", "ускорение", "үдеу"), ("force", "сила", "күш"), ("momentum", "импульс", "импульс"), ("displacement", "перемещение", "орын ауыстыру"), ("weight", "вес", "салмақ")]
SCA = [("mass", "масса", "масса"), ("time", "время", "уақыт"), ("energy", "энергия", "энергия"), ("distance traveled", "пройденный путь", "жүрілген жол"), ("temperature", "температура", "температура"), ("work", "работа", "жұмыс"), ("power", "мощность", "қуат"), ("density", "плотность", "тығыздық")]
@tpl("p_scalar", 1)
def _(R):
    v = R.choice([0, 1]); a, b = (VEC, SCA) if v else (SCA, VEC); r, ws = R.choice(a), R.sample(b, 3)
    return mc(L(f"Which of these quantities is a {['scalar', 'vector'][v]}: {', '.join(x[0] for x in sorted([r] + ws))}?", f"Какая из этих величин {['скалярная', 'векторная'][v]}: {', '.join(x[1] for x in sorted([r] + ws))}?", f"Мына шамалардың қайсысы {['скалярлық', 'векторлық'][v]}: {', '.join(x[2] for x in sorted([r] + ws))}?"), L(*r), [L(*x) for x in ws], L("A vector has a magnitude and a direction, a scalar has only a magnitude.", "У вектора есть модуль и направление, у скаляра только значение.", "Вектордың модулі де, бағыты да бар, ал скалярдың тек мәні бар."))
@tpl("p_avg_v", 1)
def _(R):
    v, t = R.randint(3, 30), R.choice([4, 5, 8, 10, 12, 15, 20, 30]); s = v * t; w = R.randint(0, 2); a = WHO[R.randint(0, 4)]
    if w == 0: return an(R, L(f"{a[0]} covers {s} m in {t} s at constant speed. What is the speed?", f"{a[1]} проезжает {s} м за {t} с с постоянной скоростью. Чему равна скорость?", f"{a[2]} {s} м жолды {t} с ішінде тұрақты жылдамдықпен жүріп өтеді. Жылдамдығы неге тең?"), v, [s * t, F(t, v), v + t], X("def_v", rf"$v = \frac{{s}}{{t}} = \frac{{{s}}}{{{t}}} = {v}$"), MS)
    if w == 1: return an(R, L(f"{a[0]} moves at a constant {v} m/s. How long does it take to cover {s} m?", f"{a[1]} движется с постоянной скоростью {v} м/с. За какое время он проедет {s} м?", f"{a[2]} тұрақты {v} м/с жылдамдықпен қозғалады. Ол {s} м жолды қанша уақытта жүріп өтеді?"), t, [s * v, F(v, t), t + v], X("def_v", rf"$t = \frac{{s}}{{v}} = \frac{{{s}}}{{{v}}} = {t}$"), S)
    k = R.choice([36, 54, 72, 90, 108, 18, 126, 144]); return an(R, L(f"{a[0]} moves at {k} km/h. How many meters does it cover in {t} s?", f"{a[1]} движется со скоростью {k} км/ч. Сколько метров он проедет за {t} с?", f"{a[2]} {k} км/сағ жылдамдықпен қозғалады. Ол {t} с ішінде неше метр жүреді?"), F(k * 5, 18) * t, [k * t, F(k * 18, 5) * t, F(k * 5, 18)], L(f"${k}$ km/h is ${n_(F(k * 5, 18))}$ m/s. ${n_(F(k * 5, 18))} \\cdot {t} = {n_(F(k * 5, 18) * t)}$.", f"${k}$ км/ч это ${n_(F(k * 5, 18))}$ м/с. ${n_(F(k * 5, 18))} \\cdot {t} = {n_(F(k * 5, 18) * t)}$.", f"${k}$ км/сағ — бұл ${n_(F(k * 5, 18))}$ м/с. ${n_(F(k * 5, 18))} \\cdot {t} = {n_(F(k * 5, 18) * t)}$."), M)
@tpl("p_disp_dist", 2)
def _(R):
    a, b = R.randint(4, 40) * 5, R.randint(2, 30) * 5; t = R.choice([10, 20, 25, 40, 50, 100]); w = R.randint(0, 3)
    if a <= b: return None
    st = L(f"A runner goes {a} m east and then {b} m back to the west. The whole run takes {t} s. ", f"Бегун пробежал {a} м на восток, а потом {b} м обратно на запад. Весь бег занял {t} с. ", f"Жүгіруші шығысқа {a} м, содан кейін кері батысқа {b} м жүгірді. Барлығына {t} с кетті. "); g = lambda en, ru, kk, v, ws, why, u: an(R, st + L(en, ru, kk), v, ws, why, u)
    if w == 0: return g("What is the magnitude of the displacement?", "Чему равен модуль перемещения?", "Орын ауыстыру модулі неге тең?", a - b, [a + b, a, b], L(f"Displacement goes from start to finish: ${a} - {b} = {a - b}$.", f"Перемещение идёт от начала до конца пути: ${a} - {b} = {a - b}$.", f"Орын ауыстыру бастапқы нүктеден соңғы нүктеге бағытталған: ${a} - {b} = {a - b}$."), M)
    if w == 1: return g("What distance does the runner cover?", "Какой путь пробежал бегун?", "Жүгіруші қандай жол жүрді?", a + b, [a - b, a, b], L(f"Distance adds all parts: ${a} + {b} = {a + b}$.", f"Путь складывает все участки: ${a} + {b} = {a + b}$.", f"Жол барлық бөліктің қосындысы: ${a} + {b} = {a + b}$."), M)
    if w == 2: return g("What is the average speed?", "Чему равна средняя путевая скорость?", "Жолдық орташа жылдамдық неге тең?", F(a + b, t), [F(a - b, t), F(a, t), F(b, t)], X("def_v", rf"$\frac{{{a} + {b}}}{{{t}}} = {n_(F(a + b, t))}$"), MS)
    return g("What is the magnitude of the average velocity?", "Чему равен модуль средней скорости перемещения?", "Орын ауыстырудың орташа жылдамдығының модулі неге тең?", F(a - b, t), [F(a + b, t), F(a, t), F(b, t)], X("def_v", rf"$\frac{{{a} - {b}}}{{{t}}} = {n_(F(a - b, t))}$"), MS)
@tpl("p_acc", 1)
def _(R):
    u, a, t = R.randint(0, 15), R.choice([1, 2, 3, 4, 5, F(1, 2), F(3, 2), F(5, 2)]), R.randint(2, 12); v = u + a * t; w = R.randint(0, 2); z = WHO[R.randint(0, 4)]
    if v.denominator != 1 if isinstance(v, F) else False: return None
    if w == 0: return an(R, L(f"{z[0]} speeds up from {u} m/s to {n_(v)} m/s in {t} s. What is its acceleration?", f"{z[1]} за {t} с увеличил скорость с {u} м/с до {n_(v)} м/с. С каким ускорением он двигался?", f"{z[2]} жылдамдығын {t} с ішінде {u} м/с-тен {n_(v)} м/с-ке дейін арттырды. Ол қандай үдеумен қозғалды?"), a, [F(v) / t, F(v + u) / t, (v - u) * t], X("def_a", rf"$a = \frac{{v - v_0}}{{t}} = \frac{{{n_(v)} - {u}}}{{{t}}} = {n_(a)}$"), MS2)
    if w == 1: return an(R, L(f"{z[0]} moves at {u} m/s and starts to accelerate at {n_(a)} m/s². What is its speed after {t} s?", f"{z[1]} движется со скоростью {u} м/с и начинает разгоняться с ускорением {n_(a)} м/с². Какой будет скорость через {t} с?", f"{z[2]} {u} м/с жылдамдықпен келе жатып, {n_(a)} м/с² үдеумен жылдамдай бастады. {t} с өткенде жылдамдығы қандай болады?"), v, [a * t, u + a, u + a * t * t / 2, abs(u - a * t)], X("uat", rf"$v = v_0 + at = {u} + {n_(a)} \cdot {t} = {n_(v)}$"), MS)
    return an(R, L(f"{z[0]} moving at {n_(a * t)} m/s brakes with a constant acceleration of {n_(a)} m/s². How long does it take to stop?", f"{z[1]} движется со скоростью {n_(a * t)} м/с и тормозит с ускорением {n_(a)} м/с². За какое время он остановится?", f"{z[2]} {n_(a * t)} м/с жылдамдықпен келе жатып, {n_(a)} м/с² үдеумен тежеледі. Ол қанша уақытта тоқтайды?"), t, [a * t * a, t * 2, F(t, 2)], X("uat", rf"$t = \frac{{v_0}}{{a}} = \frac{{{n_(a * t)}}}{{{n_(a)}}} = {t}$"), S)
@tpl("p_s_uat", 2)
def _(R):
    u, a, t = R.choice([0, 0, 2, 3, 4, 5, 6, 8, 10, 12]), R.choice([1, 2, 3, 4, 5, 6]), R.randint(2, 10); s = u * t + F(a * t * t, 2); z = WHO[R.randint(0, 4)]
    if u == 0 and R.random() < .4: return an(R, L(f"{z[0]} starts from rest and covers {n_(s)} m in {t} s with constant acceleration. What is the acceleration?", f"{z[1]} трогается с места и за {t} с проезжает {n_(s)} м с постоянным ускорением. Чему равно ускорение?", f"{z[2]} орнынан қозғалып, тұрақты үдеумен {t} с ішінде {n_(s)} м жол жүреді. Үдеуі неге тең?"), a, [s / t, s / (t * t), 2 * s / t], X("uat", rf"$a = \frac{{2s}}{{t^2}} = \frac{{2 \cdot {n_(s)}}}{{{t}^2}} = {a}$"), MS2)
    first = L(f"{z[0]} starts from rest" if u == 0 else f"{z[0]} moving at {u} m/s", f"{z[1]} трогается с места" if u == 0 else f"{z[1]}, который ехал со скоростью {u} м/с,", f"{z[2]} орнынан қозғалып," if u == 0 else f"{u} м/с жылдамдықпен келе жатқан {z[2].lower()}")
    return an(R, first + L(f" and accelerates at {a} m/s² for {t} s. What distance does it cover in this time?" if u == 0 else f" accelerates at {a} m/s² for {t} s. What distance does it cover in this time?", f" и {t} с движется с ускорением {a} м/с². Какой путь он пройдёт за это время?" if u == 0 else f" {t} с движется с ускорением {a} м/с². Какой путь он пройдёт за это время?", f" {t} с бойы {a} м/с² үдеумен қозғалады. Осы уақытта ол қандай жол жүреді?"), s, [u * t + a * t * t, F(a * t * t, 2) if u else a * t, (u + a * t) * t, u * t + a * t], X("uat", rf"$s = v_0 t + \frac{{at^2}}{{2}} = {u} \cdot {t} + \frac{{{a} \cdot {t}^2}}{{2}} = {n_(s)}$"), M)
@tpl("p_v2", 2)
def _(R):
    v, a = R.choice([4, 6, 8, 10, 12, 14, 15, 16, 18, 20, 24, 25, 30]), R.choice([1, 2, 3, 4, 5, 6, 8]); s = F(v * v, 2 * a); z = WHO[R.randint(0, 4)]; w = R.randint(0, 2)
    if not ok(s): return None
    if w == 0: return an(R, L(f"{z[0]} moving at {v} m/s brakes at a constant {a} m/s². What distance does it cover before it stops?", f"{z[1]} движется со скоростью {v} м/с и тормозит с ускорением {a} м/с². Какой путь он пройдёт до остановки?", f"{z[2]} {v} м/с жылдамдықпен келе жатып, {a} м/с² үдеумен тежеледі. Тоқтағанша қандай жол жүреді?"), s, [2 * s, F(v, a), F(v, 2 * a), v * a], X("v2", rf"$s = \frac{{v_0^2}}{{2a}} = \frac{{{v}^2}}{{2 \cdot {a}}} = {n_(s)}$"), M)
    if w == 1: return an(R, L(f"{z[0]} starts from rest and accelerates at {a} m/s² over {n_(s)} m. What speed does it reach?", f"{z[1]} трогается с места и проезжает {n_(s)} м с ускорением {a} м/с². Какую скорость он наберёт?", f"{z[2]} орнынан қозғалып, {a} м/с² үдеумен {n_(s)} м жол жүреді. Ол қандай жылдамдыққа жетеді?"), v, [v * v, a * s, 2 * v, F(v, 2)], X("v2", rf"$v = \sqrt{{2as}} = \sqrt{{2 \cdot {a} \cdot {n_(s)}}} = {v}$"), MS)
    k = R.choice([2, 3, 4]); return an(R, L(f"At {v} m/s a car needs {n_(s)} m to stop. What stopping distance does it need at {k * v} m/s with the same braking acceleration?", f"При скорости {v} м/с тормозной путь автомобиля {n_(s)} м. Каким будет тормозной путь при скорости {k * v} м/с и том же ускорении?", f"Жылдамдығы {v} м/с болғанда автомобильдің тежелу жолы {n_(s)} м. Үдеуі сондай болып, жылдамдығы {k * v} м/с болса, тежелу жолы қандай болады?"), s * k * k, [s * k, s * k * 2 if k != 2 else s * 3, s * (k + 1), s], L(f"The distance grows as $v^2$: ${n_(s)} \\cdot {k}^2 = {n_(s * k * k)}$.", f"Путь растёт как $v^2$: ${n_(s)} \\cdot {k}^2 = {n_(s * k * k)}$.", f"Жол $v^2$ сияқты өседі: ${n_(s)} \\cdot {k}^2 = {n_(s * k * k)}$."), M)
@tpl("p_fall", 2)
def _(R):
    t = R.choice([1, 2, 3, 4, 5, 6, F(1, 2), F(3, 2), F(5, 2), F(2, 5), F(3, 5), F(4, 5), F(6, 5)]); h = 5 * t * t; w = R.randint(0, 2); b = R.choice([("stone", "Камень", "Тас"), ("ball", "Мяч", "Доп"), ("wrench", "Гаечный ключ", "Сомын кілті")])
    if w == 0: return an(R, L(f"A {b[0]} is dropped from rest and falls for {n_(t)} s. What distance does it fall? Ignore air resistance.", f"{b[1]} падает без начальной скорости {n_(t)} с. Какое расстояние он пролетит? Сопротивлением воздуха пренебречь.", f"{b[2]} бастапқы жылдамдықсыз {n_(t)} с түседі. Ол қандай қашықтық ұшып өтеді? Ауа кедергісі ескерілмейді.") + G, h, [2 * h, 10 * t, 5 * t], X("fall", rf"$h = \frac{{gt^2}}{{2}} = \frac{{10 \cdot {n_(t)}^2}}{{2}} = {n_(h)}$"), M)
    if w == 1: return an(R, L(f"A {b[0]} falls from rest from a height of {n_(h)} m. How long does it fall? Ignore air resistance.", f"{b[1]} падает без начальной скорости с высоты {n_(h)} м. Сколько секунд он падает? Сопротивлением воздуха пренебречь.", f"{b[2]} {n_(h)} м биіктіктен бастапқы жылдамдықсыз түседі. Ол неше секунд түседі? Ауа кедергісі ескерілмейді.") + G, t, [h / 10, h / 5, 2 * t], X("fall", rf"$t = \sqrt{{\frac{{2h}}{{g}}}} = \sqrt{{\frac{{2 \cdot {n_(h)}}}{{10}}}} = {n_(t)}$"), S)
    return an(R, L(f"A {b[0]} falls from rest from a height of {n_(h)} m. At what speed does it reach the ground? Ignore air resistance.", f"{b[1]} падает без начальной скорости с высоты {n_(h)} м. С какой скоростью он достигнет земли? Сопротивлением воздуха пренебречь.", f"{b[2]} {n_(h)} м биіктіктен бастапқы жылдамдықсыз түседі. Ол жерге қандай жылдамдықпен жетеді? Ауа кедергісі ескерілмейді.") + G, 10 * t, [10 * h, 5 * t, 20 * t, h], X("v2", rf"$v = \sqrt{{2gh}} = \sqrt{{2 \cdot 10 \cdot {n_(h)}}} = {n_(10 * t)}$"), MS)
@tpl("p_up", 2)
def _(R):
    v = R.choice([4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 35, 40, 50]); w = R.randint(0, 3); st = L(f"A ball is thrown straight up at {v} m/s. Ignore air resistance. ", f"Мяч бросили вертикально вверх со скоростью {v} м/с. Сопротивлением воздуха пренебречь. ", f"Доп тік жоғары {v} м/с жылдамдықпен лақтырылды. Ауа кедергісі ескерілмейді. ")
    if w == 0: return an(R, st + L("How high does it rise?", "На какую высоту он поднимется?", "Ол қандай биіктікке көтеріледі?") + G, F(v * v, 20), [F(v * v, 10), F(v, 10), v * 10], X("v2", rf"$h = \frac{{v_0^2}}{{2g}} = \frac{{{v}^2}}{{20}} = {n_(F(v * v, 20))}$"), M)
    if w == 1: return an(R, st + L("How long does it take to reach the top?", "За какое время он достигнет верхней точки?", "Ол ең жоғарғы нүктеге қанша уақытта жетеді?") + G, F(v, 10), [F(v, 5), F(v, 20), F(v * v, 20)], X("uat", rf"$t = \frac{{v_0}}{{g}} = \frac{{{v}}}{{10}} = {n_(F(v, 10))}$"), S)
    if w == 2: return an(R, st + L("How long does it take to return to the thrower's hand?", "Через какое время он вернётся в руку?", "Ол қанша уақыттан кейін қолға қайтып оралады?") + G, F(v, 5), [F(v, 10), F(v, 20), F(2 * v, 5)], L(f"The way up and the way down take the same time: $\\frac{{2v_0}}{{g}} = {n_(F(v, 5))}$.", f"Время подъёма и падения одинаково: $\\frac{{2v_0}}{{g}} = {n_(F(v, 5))}$.", f"Көтерілу мен түсу уақыты бірдей: $\\frac{{2v_0}}{{g}} = {n_(F(v, 5))}$."), S)
    t = R.randint(1, max(1, v // 10)); u = v - 10 * t
    if u <= 0: return None
    return an(R, st + L(f"What is its speed after {t} s?", f"Какой будет его скорость через {t} с?", f"{t} с өткенде жылдамдығы қандай болады?") + G, u, [v + 10 * t, 10 * t, v - 5 * t], X("uat", rf"$v = v_0 - gt = {v} - 10 \cdot {t} = {u}$"), MS)
@tpl("p_nth", 3)
def _(R):
    a, n = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.randint(2, 8); s = F(a * (2 * n - 1), 2)
    return an(R, L(f"An object starts from rest and moves with a constant acceleration of {a} m/s². What distance does it cover during second number {n} only?", f"Тело начинает движение из состояния покоя с ускорением {a} м/с². Какой путь оно пройдёт только за {n}-ю секунду?", f"Дене тыныштықтан {a} м/с² үдеумен қозғала бастады. Ол тек {n}-секундта қандай жол жүреді?"), s, [F(a * n * n, 2), a * n, F(a * (2 * n + 1), 2), F(a * n, 2)], X("uat", rf"$\frac{{{a} \cdot {n}^2}}{{2}} - \frac{{{a} \cdot {n - 1}^2}}{{2}} = {n_(s)}$"), M)
@tpl("p_two_legs", 3)
def _(R):
    a, b = R.choice([(30, 60), (40, 60), (20, 30), (60, 90), (40, 120), (12, 24), (10, 15), (60, 120), (20, 80), (15, 30), (6, 12), (24, 48), (10, 40), (45, 90), (12, 6), (30, 20), (80, 120), (60, 30), (4, 12), (5, 20), (6, 3), (36, 72), (50, 75), (70, 30)]); v = F(2 * a * b, a + b); z = WHO[R.randint(0, 4)]
    return an(R, L(f"{z[0]} covers the first half of the distance at {a} km/h and the second half at {b} km/h. What is the average speed for the whole trip?", f"{z[1]} проехал первую половину пути со скоростью {a} км/ч, а вторую со скоростью {b} км/ч. Чему равна средняя скорость на всём пути?", f"{z[2]} жолдың бірінші жартысын {a} км/сағ, екінші жартысын {b} км/сағ жылдамдықпен жүріп өтті. Бүкіл жолдағы орташа жылдамдығы неге тең?"), v, [F(a + b, 2), a + b, abs(a - b)], L(f"The halves take different times, so $v = \\frac{{2v_1v_2}}{{v_1 + v_2}} = \\frac{{2 \\cdot {a} \\cdot {b}}}{{{a} + {b}}} = {n_(v)}$.", f"Половины пути заняли разное время, поэтому $v = \\frac{{2v_1v_2}}{{v_1 + v_2}} = \\frac{{2 \\cdot {a} \\cdot {b}}}{{{a} + {b}}} = {n_(v)}$.", f"Жолдың жартыларына әртүрлі уақыт кетті, сондықтан $v = \\frac{{2v_1v_2}}{{v_1 + v_2}} = \\frac{{2 \\cdot {a} \\cdot {b}}}{{{a} + {b}}} = {n_(v)}$."), KMH)
TX, VY, XY = L("t, s", "t, с"), L("v, m/s", "v, м/с"), L("x, m", "x, м")
@tpl("p_vt_area", 2)
def _(R):
    a, b, c = R.randint(1, 4), R.randint(2, 5), R.randint(1, 4); v = R.choice([2, 4, 6, 8, 10, 12]); T_ = a + b + c; s = F(v * (T_ + b), 2)
    return an(R, L("The graph shows the velocity of an object moving along a line. What is its displacement for the whole time shown?", "На графике показана скорость тела, которое движется по прямой. Найдите его перемещение за всё показанное время.", "Графикте түзу бойымен қозғалған дененің жылдамдығы көрсетілген. Көрсетілген бүкіл уақыттағы орын ауыстыруын табыңыз."), s, [v * T_, v * b, F(v * T_, 2)], X("area", rf"$\frac{{{T_} + {b}}}{{2}} \cdot {v} = {n_(s)}$"), M, g=plot((0, T_ + 1), (0, v + 2), lines=[[(0, 0), (a, v), (a + b, v), (T_, 0)]], xl=TX, yl=VY))
@tpl("p_vt_slope", 1)
def _(R):
    t, a, u = R.randint(2, 8), R.choice([1, 2, 3, F(1, 2), F(3, 2)]), R.randint(0, 6); v = u + a * t
    if F(v).denominator != 1: return None
    return an(R, L("The graph shows the velocity of an object. What is its acceleration?", "На графике показана скорость тела. Чему равно его ускорение?", "Графикте дененің жылдамдығы көрсетілген. Оның үдеуі неге тең?"), a, [F(v) / t, v, F(u + v) * t / 2], X("slope", rf"$a = \frac{{{n_(v)} - {u}}}{{{t}}} = {n_(a)}$"), MS2, g=plot((0, t + 1), (0, int(v) + 2), lines=[[(0, u), (t, v)]], dots=[(0, u), (t, v)], xl=TX, yl=VY))
@tpl("p_xt_slope", 1)
def _(R):
    t, v, x0 = R.randint(2, 6), R.randint(1, 5), R.randint(0, 6); x = x0 + v * t
    return an(R, L("The graph shows the position of an object. What is its velocity?", "На графике показана координата тела. Чему равна его скорость?", "Графикте дененің координатасы көрсетілген. Оның жылдамдығы неге тең?"), v, [F(x, t), x, F(t, v)], X("slope", rf"$v = \frac{{{x} - {x0}}}{{{t}}} = {v}$"), MS, g=plot((0, t + 1), (0, x + 2), lines=[[(0, x0), (t, x)]], dots=[(0, x0), (t, x)], xl=TX, yl=XY))
@tpl("p_xt_parts", 2)
def _(R):
    ts = [0]; 
    for _ in range(4): ts.append(ts[-1] + R.randint(1, 3))
    sl = R.sample([-2, -1, 1, 2, 3], 3); z = R.randint(0, 3); sl.insert(z, 0); xs = [R.randint(2, 7)]
    for i in range(4): xs.append(xs[-1] + sl[i] * (ts[i + 1] - ts[i]))
    if min(xs) < 0 or max(xs) > 14: return None
    w = R.randint(0, 2); iv = [L(f"From ${ts[i]}$ to ${ts[i + 1]}$ s", f"От ${ts[i]}$ до ${ts[i + 1]}$ с", f"${ts[i]}$-ден ${ts[i + 1]}$ с-қа дейін".replace("-ден", "") .replace(" с-қа дейін", " с аралығында").replace(f"${ts[i]}$ ", f"${ts[i]}$ пен ")) for i in range(4)]
    a = [abs(x) for x in sl]; i = z if w == 0 else a.index(max(a)) if w == 1 else min(range(4), key=lambda j: sl[j])
    if (w == 1 and a.count(max(a)) > 1) or (w == 2 and sum(x < 0 for x in sl) != 1): return None
    q = [L("When is the object at rest?", "Когда тело покоится?", "Дене қашан тыныштықта тұр?"), L("When does the object move fastest?", "Когда тело движется быстрее всего?", "Дене қашан ең жылдам қозғалады?"), L("When does the object move in the negative direction?", "Когда тело движется против оси $x$?", "Дене қашан $x$ осіне қарсы қозғалады?")][w]
    return mc(L("The graph shows the position of an object. ", "На графике показана координата тела. ", "Графикте дененің координатасы көрсетілген. ") + q, iv[i], [iv[j] for j in range(4) if j != i], [L("At rest the position does not change, so the graph is horizontal.", "В покое координата не меняется, поэтому график горизонтален.", "Тыныштықта координата өзгермейді, сондықтан график көлденең."), L("Speed is the steepness of the position graph.", "Скорость это крутизна графика координаты.", "Жылдамдық — координата графигінің тіктігі."), L("The graph goes down when the velocity is negative.", "График идёт вниз, когда проекция скорости отрицательна.", "Жылдамдық проекциясы теріс болғанда график төмен түседі.")][w], g=plot((0, ts[-1] + 1), (0, max(xs) + 1), lines=[list(zip(ts, xs))], dots=list(zip(ts, xs)), xl=TX, yl=XY))
@tpl("p_vt_back", 3)
def _(R):
    a, b = R.randint(2, 5), R.randint(1, 4); k = R.choice([1, 2, 3]); v, u = k * a, k * b; s1, s2 = F(v * a, 2), F(u * b, 2); w = R.choice([0, 1])
    return an(R, L("The graph shows the velocity of an object moving along a line. ", "На графике показана скорость тела, которое движется по прямой. ", "Графикте түзу бойымен қозғалған дененің жылдамдығы көрсетілген. ") + [L("What total distance does it travel in the time shown?", "Какой путь оно прошло за показанное время?", "Көрсетілген уақытта ол қандай жол жүрді?"), L("How far from the starting point is it at the end?", "На каком расстоянии от начальной точки оно окажется в конце?", "Соңында ол бастапқы нүктеден қандай қашықтықта болады?")][w], [s1 + s2, abs(s1 - s2)][w], [[abs(s1 - s2), s1, 2 * (s1 + s2)], [s1 + s2, s1, s2]][w], L(f"Areas: ${n_(s1)}$ above the axis and ${n_(s2)}$ below it. " + ["For distance add them.", "For displacement subtract them."][w], f"Площади: ${n_(s1)}$ над осью и ${n_(s2)}$ под осью. " + ["Для пути их складывают.", "Для перемещения их вычитают."][w], f"Аудандар: осьтен жоғары ${n_(s1)}$, осьтен төмен ${n_(s2)}$. " + ["Жол үшін оларды қосады.", "Орын ауыстыру үшін оларды шегереді."][w]), M, g=plot((0, a + b + 1), (-u - 1, v + 1), lines=[[(0, v), (a + b, -u)]], dots=[(0, v), (a, 0), (a + b, -u)], xl=TX, yl=VY)) if s1 != s2 else None
@tpl("p_at_dv", 2)
def _(R):
    a, t, b, s, u = R.randint(1, 5), R.randint(2, 5), R.randint(1, 5), R.randint(1, 4), R.randint(0, 9)
    if a == b: return None
    return an(R, L(f"The graph shows the acceleration of an object that moves at {u} m/s when $t = 0$. What is its velocity at the end of the time shown?", f"На графике показано ускорение тела. При $t = 0$ его скорость {u} м/с. Какой будет скорость в конце показанного времени?", f"Графикте дененің үдеуі көрсетілген. $t = 0$ болғанда оның жылдамдығы {u} м/с. Көрсетілген уақыттың соңында жылдамдығы қандай болады?"), u + a * t + b * s, [a * t + b * s if u else 2 * (a * t + b * s), u + (a + b) * (t + s), u + a * t, u + b], X("area", rf"$\Delta v = {a} \cdot {t} + {b} \cdot {s} = {a * t + b * s}$", rf"${u} + {a * t + b * s} = {u + a * t + b * s}$"), MS, g=plot((0, t + s + 1), (0, max(a, b) + 1), lines=[[(0, a), (t, a)], [(t, b), (t + s, b)]], xl=TX, yl=L("a, m/s²", "a, м/с²")))
@tpl("p_proj_h", 2)
def _(R):
    t, v = R.choice([1, 2, 3, 4, F(1, 2), F(2, 5), F(3, 5), F(4, 5), F(3, 2)]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20]); h = 5 * t * t; w = R.randint(0, 2); st = L(f"A ball rolls off a table or cliff horizontally at {v} m/s from a height of {n_(h)} m. Ignore air resistance. ".replace("rolls off a table or cliff", "is thrown"), f"Мяч бросили горизонтально со скоростью {v} м/с с высоты {n_(h)} м. Сопротивлением воздуха пренебречь. ", f"Доп {n_(h)} м биіктіктен көлденең {v} м/с жылдамдықпен лақтырылды. Ауа кедергісі ескерілмейді. ")
    if w == 0: return an(R, st + L("How far from the starting point, measured horizontally, does it land?", "На каком расстоянии по горизонтали он упадёт?", "Ол көлденең бағытта қандай қашықтыққа барып түседі?") + G, v * t, [v * h, v * t * 2, F(v) * h / 10, v * t / 2], X("proj", rf"$t = \sqrt{{\frac{{2h}}{{g}}}} = {n_(t)}$", rf"$x = vt = {v} \cdot {n_(t)} = {n_(v * t)}$"), M)
    if w == 1: return an(R, st + L("How long is it in the air?", "Сколько времени он летит?", "Ол қанша уақыт ұшады?") + G, t, [F(h) / v, h / 10, 2 * t, F(v, 10)], L(f"The horizontal velocity does not change the time of fall: $t = \\sqrt{{\\frac{{2h}}{{g}}}} = {n_(t)}$.", f"Горизонтальная скорость не влияет на время падения: $t = \\sqrt{{\\frac{{2h}}{{g}}}} = {n_(t)}$.", f"Көлденең жылдамдық түсу уақытына әсер етпейді: $t = \\sqrt{{\\frac{{2h}}{{g}}}} = {n_(t)}$."), S)
    return an(R, L(f"A ball is thrown horizontally from a height of {n_(h)} m and lands {n_(v * t)} m away, measured horizontally. What was its initial speed? Ignore air resistance.", f"Мяч бросили горизонтально с высоты {n_(h)} м, и он упал на расстоянии {n_(v * t)} м по горизонтали. Какой была начальная скорость? Сопротивлением воздуха пренебречь.", f"Доп {n_(h)} м биіктіктен көлденең лақтырылып, көлденең бағытта {n_(v * t)} м қашықтыққа түсті. Бастапқы жылдамдығы қандай болды? Ауа кедергісі ескерілмейді.") + G, v, [v * t * t, F(v) * t / h, 10 * t, 2 * v], X("proj", rf"$t = \sqrt{{\frac{{2h}}{{g}}}} = {n_(t)}$", rf"$v = \frac{{x}}{{t}} = \frac{{{n_(v * t)}}}{{{n_(t)}}} = {v}$"), MS)
@tpl("p_proj_speed", 3)
def _(R):
    a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (15, 20, 25), (9, 12, 15), (8, 15, 17), (12, 16, 20), (7, 24, 25), (10, 24, 26), (20, 15, 25), (4, 3, 5), (24, 10, 26), (30, 40, 50), (21, 20, 29)]); vx, vy = R.choice([(a, b), (b, a)]); h = F(vy * vy, 20)
    if not ok(h, 4): return None
    return an(R, L(f"A stone is thrown horizontally at {vx} m/s from a height of {n_(h)} m. What is its speed just before it hits the ground? Ignore air resistance.", f"Камень бросили горизонтально со скоростью {vx} м/с с высоты {n_(h)} м. Какой будет его скорость у самой земли? Сопротивлением воздуха пренебречь.", f"Тас {n_(h)} м биіктіктен көлденең {vx} м/с жылдамдықпен лақтырылды. Жерге түсер алдындағы жылдамдығы қандай болады? Ауа кедергісі ескерілмейді.") + G, c, [vx + vy, vy, vx, abs(vx - vy)], X("proj", rf"$v_y = \sqrt{{2gh}} = {vy}$", rf"$v = \sqrt{{{vx}^2 + {vy}^2}} = {c}$"), MS)
@tpl("p_proj_ang", 3)
def _(R):
    a = R.choice([37, 53, 30]); s, c = ANG[a]; v = R.choice([10, 20, 30, 40, 50, 25, 60]); vy = v * s; w = R.randint(0, 2)
    st = L(f"A ball is kicked from level ground at {v} m/s, ${a}^\\circ$ above the horizontal. Ignore air resistance. ", f"Мяч вылетел с ровной земли со скоростью {v} м/с под углом ${a}^\\circ$ к горизонту. Сопротивлением воздуха пренебречь. ", f"Доп тегіс жерден көкжиекке ${a}^\\circ$ бұрышпен {v} м/с жылдамдықпен ұшып шықты. Ауа кедергісі ескерілмейді. ")
    if w == 0: return an(R, st + L("What is its greatest height? ", "На какую наибольшую высоту он поднимется? ", "Ол ең үлкен қандай биіктікке көтеріледі? ") + trig(a) + "." + G, vy * vy / 20, [F(v * v, 20), vy * vy / 10, vy / 10], X("v2", rf"$v_y = {v} \cdot {n_(s)} = {n_(vy)}$", rf"$h = \frac{{v_y^2}}{{2g}} = {n_(vy * vy / 20)}$"), M)
    if w == 1: return an(R, st + L("How long is it in the air? ", "Сколько времени он летит? ", "Ол қанша уақыт ұшады? ") + trig(a) + "." + G, vy / 5, [vy / 10, F(v, 5), v * (c or F(9, 10)) / 5], X("proj", rf"$v_y = {v} \cdot {n_(s)} = {n_(vy)}$", rf"$t = \frac{{2v_y}}{{g}} = {n_(vy / 5)}$"), S)
    if not c: return None
    return an(R, st + L("How far away does it land? ", "На каком расстоянии он упадёт? ", "Ол қандай қашықтыққа түседі? ") + trig(a) + "." + G, v * c * vy / 5, [v * c * vy / 10, v * vy / 5, F(v * v, 10)], X("proj", rf"$t = \frac{{2v_y}}{{g}} = {n_(vy / 5)}$", rf"$x = {v} \cdot {n_(c)} \cdot {n_(vy / 5)} = {n_(v * c * vy / 5)}$"), M)
@tpl("p_proj_top", 1)
def _(R):
    v, a = R.choice([10, 20, 30, 40, 50]), R.choice([37, 53, 60]); c = ANG[a][1]
    return an(R, L(f"A ball is thrown at {v} m/s, ${a}^\\circ$ above the horizontal. What is its speed at the highest point? Ignore air resistance. ", f"Мяч бросили со скоростью {v} м/с под углом ${a}^\\circ$ к горизонту. Какова его скорость в верхней точке? Сопротивлением воздуха пренебречь. ", f"Доп көкжиекке ${a}^\\circ$ бұрышпен {v} м/с жылдамдықпен лақтырылды. Ең жоғарғы нүктедегі жылдамдығы қандай? Ауа кедергісі ескерілмейді. ") + trig(a), v * c, [v, v * (1 - c), v * c / 2], L(f"At the top the vertical velocity is zero and the horizontal one has not changed: ${v} \\cdot {n_(c)} = {n_(v * c)}$.", f"Вверху вертикальная скорость равна нулю, а горизонтальная не изменилась: ${v} \\cdot {n_(c)} = {n_(v * c)}$.", f"Жоғарғы нүктеде тік жылдамдық нөлге тең, ал көлденеңі өзгермеген: ${v} \\cdot {n_(c)} = {n_(v * c)}$."), MS)

# ---- 2. dynamics ----
@tpl("p_f_ma", 1)
def _(R):
    m, a = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 40, 50, F(1, 2)]), R.choice([2, 3, 4, 5, 6, F(1, 2), F(3, 2), F(5, 2), 8]); f = m * a; w = R.randint(0, 2)
    if w == 0: return an(R, L(f"What net force gives a {n_(m)} kg object an acceleration of {n_(a)} m/s²?", f"Какая равнодействующая сила сообщает телу массой {n_(m)} кг ускорение {n_(a)} м/с²?", f"Қандай тең әрекетті күш массасы {n_(m)} кг денеге {n_(a)} м/с² үдеу береді?"), f, [F(m) / a, F(a) / m, m + a, 10 * m], X("n2", rf"$F = ma = {n_(m)} \cdot {n_(a)} = {n_(f)}$"), N)
    if w == 1: return an(R, L(f"A net force of {n_(f)} N acts on a {n_(m)} kg object. What is its acceleration?", f"На тело массой {n_(m)} кг действует равнодействующая сила {n_(f)} Н. Чему равно ускорение?", f"Массасы {n_(m)} кг денеге {n_(f)} Н тең әрекетті күш әрекет етеді. Үдеуі неге тең?"), a, [f * m, F(m) / f, F(f) / (10 * m), 10], X("n2", rf"$a = \frac{{F}}{{m}} = \frac{{{n_(f)}}}{{{n_(m)}}} = {n_(a)}$"), MS2)
    return an(R, L(f"A net force of {n_(f)} N gives an object an acceleration of {n_(a)} m/s². What is the mass of the object?", f"Равнодействующая сила {n_(f)} Н сообщает телу ускорение {n_(a)} м/с². Какова масса тела?", f"{n_(f)} Н тең әрекетті күш денеге {n_(a)} м/с² үдеу береді. Дененің массасы қандай?"), m, [f * a, F(a) / f, F(f) / 10], X("n2", rf"$m = \frac{{F}}{{a}} = \frac{{{n_(f)}}}{{{n_(a)}}} = {n_(m)}$"), KG)
@tpl("p_net2", 1)
def _(R):
    m, a, q = R.choice([2, 3, 4, 5, 8, 10, 12, 20]), R.choice([1, 2, 3, 4, F(1, 2), F(3, 2)]), R.randint(2, 40); p = q + m * a; b = R.choice(BOD[:2] + BOD[3:4])
    return an(R, L(f"A {m} kg {b[0]} is pulled to the right with {n_(p)} N and to the left with {q} N. What is the magnitude of its acceleration?", f"На {b[1]} массой {m} кг действуют сила {n_(p)} Н вправо и сила {q} Н влево. Чему равен модуль ускорения?", f"Массасы {m} кг {b[2]} оңға {n_(p)} Н, солға {q} Н күшпен тартылады. Үдеуінің модулі неге тең?"), a, [F(p + q) / m, F(p) / m, F(q, m)], X("n2", rf"$a = \frac{{{n_(p)} - {q}}}{{{m}}} = {n_(a)}$"), MS2)
@tpl("p_f_kin", 2)
def _(R):
    m, v, t = R.choice([500, 800, 1000, 1200, 1500, 2000, 50, 60, 80, 4, 5, 8]), R.choice([4, 5, 6, 8, 10, 12, 15, 20, 24, 30]), R.choice([2, 4, 5, 6, 8, 10]); a = F(v, t); w = R.choice([0, 1])
    if not ok(a, 2): return None
    if w == 0: return an(R, L(f"A {m} kg object speeds up from rest to {v} m/s in {t} s. What constant net force acts on it?", f"Тело массой {m} кг за {t} с разгоняется из состояния покоя до {v} м/с. Какая постоянная равнодействующая сила на него действует?", f"Массасы {m} кг дене {t} с ішінде тыныштықтан {v} м/с-ке дейін үдейді. Оған қандай тұрақты тең әрекетті күш әсер етеді?"), m * a, [m * v, m * v * t, m * a / 2, F(m, t)], X("n2", rf"$a = \frac{{{v}}}{{{t}}} = {n_(a)}$", rf"$F = {m} \cdot {n_(a)} = {n_(m * a)}$"), N)
    s = R.choice([2, 4, 5, 8, 10, 20, 25, 40, 50, 100]); a = F(v * v, 2 * s)
    if not ok(a, 3): return None
    return an(R, L(f"A {m} kg object moving at {v} m/s is stopped over {s} m by a constant force. What is the magnitude of the force?", f"Тело массой {m} кг, движущееся со скоростью {v} м/с, остановила постоянная сила на пути {s} м. Чему равен модуль этой силы?", f"{v} м/с жылдамдықпен қозғалған массасы {m} кг денені тұрақты күш {s} м жолда тоқтатты. Осы күштің модулі неге тең?"), m * a, [2 * m * a, F(m * v, s), m * a / 2], X("v2", rf"$a = \frac{{v^2}}{{2s}} = {n_(a)}$", rf"$F = ma = {n_(m * a)}$"), N)
@tpl("p_third", 1)
def _(R):
    a, b, f = R.choice([40, 50, 60, 70, 80]), R.choice([30, 45, 55, 90, 100]), R.randint(5, 30) * 10; w = R.choice([0, 1])
    if w == 0: return an(R, L(f"On smooth ice, a {a} kg skater pushes a {b} kg skater with a force of {f} N. What force does the second skater exert on the first?", f"На гладком льду конькобежец массой {a} кг толкает другого, массой {b} кг, с силой {f} Н. С какой силой второй действует на первого?", f"Тегіс мұзда массасы {a} кг конькиші массасы {b} кг екінші конькишіні {f} Н күшпен итереді. Екіншісі біріншісіне қандай күшпен әрекет етеді?"), f, [F(f * b, a), F(f * a, b), 2 * f, F(f, 2)], X("n3", L("the two forces are always equal in magnitude", "эти силы всегда равны по модулю", "бұл екі күштің модульдері әрқашан тең").v[0]) if False else LAW["n3"] + L("the two forces are equal in magnitude and opposite in direction. The masses do not matter.", "силы равны по модулю и противоположны по направлению. Массы тут не важны.", "күштердің модульдері тең, бағыттары қарама-қарсы. Массаның маңызы жоқ."), N)
    m, n = R.choice([(40, 60), (50, 75), (60, 80), (40, 80), (50, 100), (30, 60), (45, 90), (60, 90)]); v = R.choice([F(3, 2), 2, 3, F(12, 5), F(6, 5)]); r = v * m / n
    return an(R, L(f"On smooth ice, two skaters with masses {m} kg and {n} kg push off from each other. The lighter one accelerates at {n_(v)} m/s². What is the acceleration of the heavier one at that moment?", f"На гладком льду два конькобежца массами {m} кг и {n} кг отталкиваются друг от друга. Ускорение более лёгкого {n_(v)} м/с². Каково в этот момент ускорение более тяжёлого?", f"Тегіс мұзда массалары {m} кг және {n} кг екі конькиші бір-бірін итереді. Жеңілінің үдеуі {n_(v)} м/с². Осы сәтте ауырының үдеуі қандай?"), r, [v, v * n / m, v / 2, v * 2], LAW["n3"] + L(f"equal forces, so $a = \\frac{{{m} \\cdot {n_(v)}}}{{{n}}} = {n_(r)}$.", f"силы равны, поэтому $a = \\frac{{{m} \\cdot {n_(v)}}}{{{n}}} = {n_(r)}$.", f"күштер тең, сондықтан $a = \\frac{{{m} \\cdot {n_(v)}}}{{{n}}} = {n_(r)}$."), MS2)
@tpl("p_lift", 2)
def _(R):
    m, a, up = R.choice([40, 50, 60, 70, 80, 5, 10, 20]), R.choice([1, 2, 3, F(3, 2), F(5, 2), 4]), R.choice([0, 1]); f = m * (10 + a) if up else m * (10 - a)
    return an(R, L(f"A {m} kg load stands on the floor of an elevator that accelerates {['downward', 'upward'][up]} at {n_(a)} m/s². With what force does the floor push on the load?", f"Груз массой {m} кг стоит на полу лифта, который движется с ускорением {n_(a)} м/с², направленным {['вниз', 'вверх'][up]}. С какой силой пол действует на груз?", f"Массасы {m} кг жүк {['төмен', 'жоғары'][up]} бағытталған {n_(a)} м/с² үдеумен қозғалған лифт еденінде тұр. Еден жүкке қандай күшпен әрекет етеді?") + G, f, [m * 10, m * (10 - a) if up else m * (10 + a), m * a], X("n2", rf"$N = m(g {'+' if up else '-'} a) = {m} \cdot {n_(10 + a if up else 10 - a)} = {n_(f)}$"), N)
@tpl("p_two_blocks", 2)
def _(R):
    a, b, acc = R.randint(1, 9), R.randint(1, 9), R.choice([1, 2, 3, 4, 5]); f = (a + b) * acc; w = R.choice([0, 1])
    st = L(f"Two blocks of {a} kg and {b} kg are tied with a light string and lie on a smooth table. A horizontal force of {f} N pulls the {a} kg block. ", f"Два бруска массами {a} кг и {b} кг связаны лёгкой нитью и лежат на гладком столе. Брусок массой {a} кг тянут горизонтальной силой {f} Н. ", f"Массалары {a} кг және {b} кг екі білеуше жеңіл жіппен байланып, тегіс үстелде жатыр. Массасы {a} кг білеушені көлденең {f} Н күшпен тартады. ")
    if a == b: return None
    if w == 0: return an(R, st + L("What is the acceleration of the blocks?", "С каким ускорением движутся бруски?", "Білеушелер қандай үдеумен қозғалады?"), acc, [F(f, a), F(f, b), F(f, abs(a - b))], X("n2", rf"$a = \frac{{{f}}}{{{a} + {b}}} = {acc}$"), MS2)
    return an(R, st + L("What is the tension in the string?", "Чему равна сила натяжения нити?", "Жіптің керілу күші неге тең?"), b * acc, [f, a * acc, F(f, 2)], X("n2", rf"$a = \frac{{{f}}}{{{a + b}}} = {acc}$", rf"$T = {b} \cdot {acc} = {b * acc}$"), N)
@tpl("p_atwood", 3)
def _(R):
    a, b = R.choice([(1, 4), (2, 3), (1, 3), (3, 7), (4, 6), (3, 5), (6, 14), (2, 8), (3, 2), (6, 4), (9, 11), (1, 9), (7, 13), (2, 6), (12, 8), (4, 16), (5, 3), (7, 3), (14, 6), (11, 9)]); hi, lo = max(a, b), min(a, b); acc = F(10 * (hi - lo), a + b); w = R.choice([0, 1])
    if not ok(acc, 2): return None
    st = L(f"Two loads of {a} kg and {b} kg hang from a light string over a light pulley without friction. ", f"Два груза массами {a} кг и {b} кг подвешены на лёгкой нити, перекинутой через лёгкий блок без трения. ", f"Массалары {a} кг және {b} кг екі жүк үйкеліссіз жеңіл блок арқылы асылған жеңіл жіпке ілінген. ")
    if w == 0: return an(R, st + L("What is the acceleration of the loads?", "С каким ускорением движутся грузы?", "Жүктер қандай үдеумен қозғалады?") + G, acc, [10, F(10 * lo, hi), F(10 * (hi - lo), hi), 5], X("n2", rf"$a = \frac{{({hi} - {lo}) \cdot 10}}{{{hi} + {lo}}} = {n_(acc)}$"), MS2)
    return an(R, st + L("What is the tension in the string?", "Чему равна сила натяжения нити?", "Жіптің керілу күші неге тең?") + G, lo * (10 + acc), [10 * lo, 10 * hi, 10 * (hi - lo), 10 * (a + b)], X("n2", rf"$a = {n_(acc)}$", rf"$T = {lo} \cdot (10 + {n_(acc)}) = {n_(lo * (10 + acc))}$"), N)
@tpl("p_normal", 2)
def _(R):
    a = R.choice([30, 37, 53]); s = ANG[a][0]; m, f = R.choice([2, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([10, 20, 30, 40, 50]); up = R.choice([0, 1]); N0 = 10 * m; r = N0 - f * s if up else N0 + f * s
    if r <= 0: return None
    return an(R, L(f"A {m} kg box on a horizontal floor is {['pushed', 'pulled'][up]} with a force of {f} N directed ${a}^\\circ$ {['below', 'above'][up]} the horizontal. What is the normal force of the floor? ", f"Ящик массой {m} кг стоит на горизонтальном полу. Его {['толкают', 'тянут'][up]} с силой {f} Н, направленной под углом ${a}^\\circ$ {['вниз от горизонтали', 'вверх от горизонтали'][up]}. Чему равна сила реакции опоры? ", f"Массасы {m} кг жәшік көлденең еденде тұр. Оны көкжиектен ${a}^\\circ$ {['төмен', 'жоғары'][up]} бағытталған {f} Н күшпен {['итереді', 'тартады'][up]}. Тіректің реакция күші неге тең? ") + f"$\\sin {a}^\\circ = {n_(s)}$." + G, r, [N0, N0 + f * s if up else N0 - f * s, N0 - f if up else N0 + f], X("bal", rf"$N = mg {'-' if up else '+'} F\sin {a}^\circ = {N0} {'-' if up else '+'} {n_(f * s)} = {n_(r)}$"), N)
@tpl("p_incline", 2)
def _(R):
    a = R.choice([30, 37, 53]); s, c = ANG[a]; m = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20]); w = R.randint(0, 2); st = L(f"A {m} kg block is on a smooth incline at ${a}^\\circ$. ", f"Брусок массой {m} кг находится на гладкой наклонной плоскости с углом ${a}^\\circ$. ", f"Массасы {m} кг білеуше көлбеулігі ${a}^\\circ$ тегіс көлбеу жазықтықта тұр. ")
    if w == 0: return an(R, st + L("With what acceleration does it slide down? ", "С каким ускорением он соскальзывает? ", "Ол қандай үдеумен сырғанап түседі? ") + trig(a) + "." + G, 10 * s, [10, 10 * (c or F(87, 100)), 10 * s * m, 5 * s], X("n2", rf"$a = g\sin {a}^\circ = 10 \cdot {n_(s)} = {n_(10 * s)}$"), MS2)
    if w == 1: return an(R, st + L("What force along the slope keeps it at rest? ", "Какая сила вдоль плоскости удержит его в покое? ", "Жазықтық бойымен қандай күш оны тыныштықта ұстайды? ") + trig(a) + "." + G, 10 * m * s, [10 * m, 10 * m * (c or F(87, 100)), m * s], X("bal", rf"$F = mg\sin {a}^\circ = {10 * m} \cdot {n_(s)} = {n_(10 * m * s)}$"), N)
    if not c: return None
    return an(R, st + L("What is the normal force? ", "Чему равна сила реакции опоры? ", "Тіректің реакция күші неге тең? ") + trig(a) + "." + G, 10 * m * c, [10 * m, 10 * m * s, m * c], X("bal", rf"$N = mg\cos {a}^\circ = {10 * m} \cdot {n_(c)} = {n_(10 * m * c)}$"), N)
FB = [(("A book lies at rest on a table", "Книга лежит на столе", "Кітап үстел үстінде жатыр"), ("gravity and the normal force", "сила тяжести и сила реакции опоры", "ауырлық күші мен тіректің реакция күші")), (("A lamp hangs at rest on a cord", "Лампа неподвижно висит на шнуре", "Шам бауға қозғалмай ілулі тұр"), ("gravity and tension", "сила тяжести и сила натяжения", "ауырлық күші мен керілу күші")), (("A ball flies through the air after a throw, without air resistance", "Мяч летит после броска, сопротивления воздуха нет", "Лақтырылған доп ұшып барады, ауа кедергісі жоқ"), ("gravity only", "только сила тяжести", "тек ауырлық күші")), (("A puck slides freely on smooth horizontal ice", "Шайба скользит по гладкому горизонтальному льду", "Шайба тегіс көлденең мұзда еркін сырғанайды"), ("gravity and the normal force", "сила тяжести и сила реакции опоры", "ауырлық күші мен тіректің реакция күші")), (("A block slides down a rough incline", "Брусок соскальзывает по шероховатой наклонной плоскости", "Білеуше кедір-бұдыр көлбеу жазықтықпен сырғанап түседі"), ("gravity, the normal force and friction", "сила тяжести, сила реакции опоры и сила трения", "ауырлық күші, тіректің реакция күші және үйкеліс күші")), (("A sled is pulled by a rope over rough snow", "Сани тянут за верёвку по шероховатому снегу", "Шананы кедір-бұдыр қармен арқаннан тартып келеді"), ("gravity, the normal force, tension and friction", "сила тяжести, сила реакции опоры, сила натяжения и сила трения", "ауырлық күші, тіректің реакция күші, керілу күші және үйкеліс күші")), (("A ball moves up after it has left the hand, without air resistance", "Мяч поднимается после того, как его бросили вверх, сопротивления воздуха нет", "Жоғары лақтырылған доп қолдан шыққаннан кейін көтеріліп барады, ауа кедергісі жоқ"), ("gravity only", "только сила тяжести", "тек ауырлық күші")), (("A parachutist falls at a constant speed", "Парашютист опускается с постоянной скоростью", "Парашютші тұрақты жылдамдықпен түсіп келеді"), ("gravity and air resistance of equal size", "равные по модулю сила тяжести и сила сопротивления воздуха", "модульдері тең ауырлық күші мен ауа кедергісі күші")), (("A crate stands at rest on a slope", "Контейнер неподвижно стоит на склоне", "Контейнер беткейде қозғалмай тұр"), ("gravity, the normal force and static friction", "сила тяжести, сила реакции опоры и сила трения покоя", "ауырлық күші, тіректің реакция күші және тыныштық үйкеліс күші"))]
@tpl("p_fbd", 1)
def _(R):
    (s, r) = R.choice(FB); ws = []
    for _s, x in R.sample(FB, len(FB)):
        if x != r and x not in ws: ws.append(x)
    if "gravity and the normal" in r[0]: ws = [x for x in ws if x[0] != "gravity, the normal force and static friction"] + [("gravity, the normal force and a force of motion", "сила тяжести, сила реакции опоры и сила движения", "ауырлық күші, тіректің реакция күші және қозғалыс күші")]
    R.shuffle(ws); cap = lambda x: L(*[y[0].upper() + y[1:] for y in x])
    return mc(L(f"{s[0]}. Which forces act on it?", f"{s[1]}. Какие силы на это тело действуют?", f"{s[2]}. Осы денеге қандай күштер әрекет етеді?"), cap(r), [cap(x) for x in ws[:3]], L("Count only forces from real objects: the Earth, a support, a rope, the air. Motion itself is not a force.", "Учитывайте только силы со стороны реальных тел: Земли, опоры, нити, воздуха. Само движение не сила.", "Тек нақты денелер тудыратын күштерді ескеріңіз: Жер, тірек, жіп, ауа. Қозғалыстың өзі күш емес."), once=True)
@tpl("p_ropes", 3)
def _(R):
    a = R.choice([30, 37, 53]); s = ANG[a][0]; m = R.choice([3, 6, 12, 9, 15, 2, 4, 8, 16, 24, 18, 5, 10, 20, 30, 36, 48, 60]); t = 10 * m / (2 * s)
    if not ok(t): return None
    return an(R, L(f"A {m} kg sign hangs from two identical ropes. Each rope makes an angle of ${a}^\\circ$ with the horizontal. What is the tension in each rope? ($\\sin {a}^\\circ = {n_(s)}$)", f"Вывеска массой {m} кг висит на двух одинаковых тросах. Каждый трос образует с горизонтом угол ${a}^\\circ$. Чему равна сила натяжения каждого троса? ($\\sin {a}^\\circ = {n_(s)}$)", f"Массасы {m} кг маңдайша бірдей екі арқанға ілінген. Әр арқан көкжиекпен ${a}^\\circ$ бұрыш жасайды. Әр арқанның керілу күші неге тең? ($\\sin {a}^\\circ = {n_(s)}$)") + G, t, [5 * m, 10 * m, 10 * m * s, 2 * t], X("bal", rf"$2T\sin {a}^\circ = mg$", rf"$T = \frac{{{10 * m}}}{{2 \cdot {n_(s)}}} = {n_(t)}$"), N)
MU = [F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(3, 5), F(1, 4), F(3, 20)]
@tpl("p_fric", 1)
def _(R):
    m, u = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50]), R.choice(MU); f = u * m * 10; w = R.randint(0, 1); b = R.choice(BOD[:2] + BOD[3:4])
    if w == 0: return an(R, L(f"A {m} kg {b[0]} slides on a horizontal floor. The coefficient of friction is {n_(u)}. What is the force of friction?", f"По горизонтальному полу скользит {b[1]} массой {m} кг. Коэффициент трения {n_(u)}. Чему равна сила трения?", f"Көлденең еденмен массасы {m} кг {b[2]} сырғанайды. Үйкеліс коэффициенті {n_(u)}. Үйкеліс күші неге тең?") + G, f, [u * m, 10 * m, m * 10 / u if m * 10 / u < 10 ** 4 else None, f / 2], X("fric", rf"$F = \mu mg = {n_(u)} \cdot {m} \cdot 10 = {n_(f)}$"), N)
    return an(R, L(f"A horizontal force of {n_(f)} N moves a {m} kg {b[0]} at constant speed over a horizontal floor. What is the coefficient of friction?", f"Чтобы {b[1]} массой {m} кг двигался по горизонтальному полу с постоянной скоростью, нужна горизонтальная сила {n_(f)} Н. Чему равен коэффициент трения?", f"Массасы {m} кг {b[2]} көлденең еденмен тұрақты жылдамдықпен қозғалуы үшін {n_(f)} Н көлденең күш керек. Үйкеліс коэффициенті неге тең?") + G, u, [f / m, 1 - u, u * 2, u / 2], X("bal", rf"$\mu = \frac{{F}}{{mg}} = \frac{{{n_(f)}}}{{{m * 10}}} = {n_(u)}$"))
@tpl("p_fric_a", 2)
def _(R):
    m, u, a = R.choice([2, 4, 5, 8, 10, 20]), R.choice(MU[:6]), R.choice([1, 2, 3, 4, F(1, 2), F(3, 2)]); f = u * m * 10 + m * a; w = R.choice([0, 1])
    if not ok(f): return None
    if w == 0: return an(R, L(f"A horizontal force of {n_(f)} N pulls a {m} kg box over a horizontal floor. The coefficient of kinetic friction is {n_(u)}. What is the acceleration?", f"Ящик массой {m} кг тянут по горизонтальному полу с горизонтальной силой {n_(f)} Н. Коэффициент трения скольжения {n_(u)}. Чему равно ускорение?", f"Массасы {m} кг жәшікті көлденең еденмен {n_(f)} Н көлденең күшпен тартады. Сырғанау үйкеліс коэффициенті {n_(u)}. Үдеуі неге тең?") + G, a, [F(f) / m, (f + u * m * 10) / m, 10 * u], X("n2", rf"$F_f = \mu mg = {n_(u * m * 10)}$", rf"$a = \frac{{{n_(f)} - {n_(u * m * 10)}}}{{{m}}} = {n_(a)}$"), MS2)
    return an(R, L(f"What horizontal force gives a {m} kg box on a horizontal floor an acceleration of {n_(a)} m/s² if the coefficient of kinetic friction is {n_(u)}?", f"Какая горизонтальная сила сообщит ящику массой {m} кг на горизонтальном полу ускорение {n_(a)} м/с², если коэффициент трения скольжения {n_(u)}?", f"Сырғанау үйкеліс коэффициенті {n_(u)} болса, көлденең едендегі массасы {m} кг жәшікке қандай көлденең күш {n_(a)} м/с² үдеу береді?") + G, f, [m * a, u * m * 10, abs(u * m * 10 - m * a)], X("n2", rf"$F = ma + \mu mg = {n_(m * a)} + {n_(u * m * 10)} = {n_(f)}$"), N)
@tpl("p_fric_stop", 2)
def _(R):
    v, u = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30]), R.choice(MU); s = F(v * v) / (20 * u); w = R.choice([0, 1, 2])
    if not ok(s): return None
    if w == 0: return an(R, L(f"A puck is pushed at {v} m/s on a horizontal surface. The coefficient of friction is {n_(u)}. What distance does it slide before it stops?", f"Шайбу толкнули со скоростью {v} м/с по горизонтальной поверхности. Коэффициент трения {n_(u)}. Какое расстояние она проедет до остановки?", f"Шайбаны көлденең бетпен {v} м/с жылдамдықпен итерді. Үйкеліс коэффициенті {n_(u)}. Ол тоқтағанша қандай қашықтық жүреді?") + G, s, [2 * s, F(v) / (10 * u), F(v * v) / 20], X("v2", rf"$a = \mu g = {n_(10 * u)}$", rf"$s = \frac{{v^2}}{{2a}} = {n_(s)}$"), M)
    if w == 1: return an(R, L(f"A puck pushed at {v} m/s on a horizontal surface stops after {n_(s)} m. What is the coefficient of friction?", f"Шайба, которую толкнули по горизонтальной поверхности со скоростью {v} м/с, остановилась через {n_(s)} м. Чему равен коэффициент трения?", f"Көлденең бетпен {v} м/с жылдамдықпен итерілген шайба {n_(s)} м жүріп тоқтады. Үйкеліс коэффициенті неге тең?") + G, u, [2 * u, u / 2, 10 * u], X("v2", rf"$a = \frac{{v^2}}{{2s}} = {n_(10 * u)}$", rf"$\mu = \frac{{a}}{{g}} = {n_(u)}$"))
    return an(R, L(f"A puck is pushed at {v} m/s on a horizontal surface. The coefficient of friction is {n_(u)}. How long does it slide?", f"Шайбу толкнули со скоростью {v} м/с по горизонтальной поверхности. Коэффициент трения {n_(u)}. Сколько времени она скользит?", f"Шайбаны көлденең бетпен {v} м/с жылдамдықпен итерді. Үйкеліс коэффициенті {n_(u)}. Ол қанша уақыт сырғанайды?") + G, F(v) / (10 * u), [F(v) / u if F(v) / u < 1000 else None, s, F(v) / (20 * u)], X("n2", rf"$a = \mu g = {n_(10 * u)}$", rf"$t = \frac{{v}}{{a}} = {n_(F(v) / (10 * u))}$"), S)
@tpl("p_fric_static", 2)
def _(R):
    m, u = R.choice([4, 5, 8, 10, 20, 30, 40]), R.choice([F(3, 10), F(2, 5), F(1, 2), F(3, 5)]); mx = u * m * 10; f = R.randint(1, int(mx) - 1)
    if f > mx * F(9, 10): return None
    return an(R, L(f"A {m} kg box stands on a horizontal floor. The coefficient of static friction is {n_(u)}. A horizontal force of {f} N pushes the box, and it does not move. What is the force of friction?", f"Ящик массой {m} кг стоит на горизонтальном полу. Коэффициент трения покоя {n_(u)}. Его толкают с горизонтальной силой {f} Н, но он не движется. Чему равна сила трения?", f"Массасы {m} кг жәшік көлденең еденде тұр. Тыныштық үйкеліс коэффициенті {n_(u)}. Оны {f} Н көлденең күшпен итереді, бірақ ол қозғалмайды. Үйкеліс күші неге тең?") + G, f, [mx, mx - f, mx + f, 10 * m], X("bal", L("", "", "").v[0] + rf"$F_f = {f}$") if False else LAW["bal"] + L(f"static friction equals the push, ${f}$ N. The value $\\mu mg = {n_(mx)}$ N is only its maximum.", f"трение покоя равно приложенной силе, ${f}$ Н. Число $\\mu mg = {n_(mx)}$ Н это только его максимум.", f"тыныштық үйкеліс күші итеруші күшке тең, ${f}$ Н. $\\mu mg = {n_(mx)}$ Н — оның тек ең үлкен мәні."), N)
@tpl("p_fric_inc", 3)
def _(R):
    a = R.choice([37, 53]); s, c = ANG[a]; u = R.choice([F(1, 4), F(1, 2), F(1, 5), F(1, 10), F(3, 10), F(2, 5), F(3, 5)]); m = R.choice([1, 2, 3, 4, 5, 8, 10]); r = 10 * (s - u * c); w = R.choice([0, 1])
    if r <= 0: return None
    st = L(f"A {m} kg block slides down an incline at ${a}^\\circ$. The coefficient of friction is {n_(u)}. ", f"Брусок массой {m} кг соскальзывает по наклонной плоскости с углом ${a}^\\circ$. Коэффициент трения {n_(u)}. ", f"Массасы {m} кг білеуше көлбеулігі ${a}^\\circ$ жазықтықпен сырғанап түседі. Үйкеліс коэффициенті {n_(u)}. ")
    if w == 0: return an(R, st + L("What is its acceleration? ", "Чему равно его ускорение? ", "Үдеуі неге тең? ") + trig(a) + "." + G, r, [10 * s, 10 * (s + u * c), 10 * (s - u), 10 * u * c], X("n2", rf"$a = g(\sin {a}^\circ - \mu\cos {a}^\circ) = 10({n_(s)} - {n_(u * c)}) = {n_(r)}$"), MS2)
    return an(R, st + L("What is the force of friction? ", "Чему равна сила трения? ", "Үйкеліс күші неге тең? ") + trig(a) + "." + G, 10 * m * u * c, [10 * m * u, 10 * m * u * s, 10 * m * c], X("fric", rf"$F = \mu mg\cos {a}^\circ = {n_(u)} \cdot {10 * m} \cdot {n_(c)} = {n_(10 * m * u * c)}$"), N)
@tpl("p_spring", 1)
def _(R):
    k, x = R.choice([20, 40, 50, 80, 100, 120, 150, 200, 250, 400, 500]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20]); f = F(k * x, 100); w = R.randint(0, 2)
    if not ok(f): return None
    if w == 0: return an(R, L(f"A spring with a constant of {k} N/m is stretched by {x} cm. What force does it exert?", f"Пружину жёсткостью {k} Н/м растянули на {x} см. Чему равна сила упругости?", f"Қатаңдығы {k} Н/м серіппені {x} см созды. Серпімділік күші неге тең?"), f, [k * x, F(k, x), f / 2, f * 10], X("hooke", rf"$F = kx = {k} \cdot {n_(F(x, 100))} = {n_(f)}$"), N)
    if w == 1: return an(R, L(f"A force of {n_(f)} N stretches a spring by {x} cm. What is the spring constant?", f"Сила {n_(f)} Н растягивает пружину на {x} см. Чему равна жёсткость пружины?", f"{n_(f)} Н күш серіппені {x} см созады. Серіппенің қатаңдығы неге тең?"), k, [F(f) / x, f * x, F(k, 10), k * 2], X("hooke", rf"$k = \frac{{F}}{{x}} = \frac{{{n_(f)}}}{{{n_(F(x, 100))}}} = {k}$"), NM)
    return an(R, L(f"By how many centimeters does a force of {n_(f)} N stretch a spring with a constant of {k} N/m?", f"На сколько сантиметров сила {n_(f)} Н растянет пружину жёсткостью {k} Н/м?", f"{n_(f)} Н күш қатаңдығы {k} Н/м серіппені неше сантиметр созады?"), x, [F(x, 10), 10 * x, F(x, 2)], X("hooke", rf"$x = \frac{{F}}{{k}} = \frac{{{n_(f)}}}{{{k}}} = {n_(F(x, 100))}$") + L(" m.", " м."), CM)
@tpl("p_spring_hang", 1)
def _(R):
    m, x = R.choice([F(1, 2), 1, 2, 3, 4, 5, F(3, 2), F(2, 5), F(1, 5)]), R.choice([2, 4, 5, 8, 10, 20, 25]); k = 10 * m / F(x, 100)
    return an(R, L(f"A {n_(m)} kg load hangs at rest on a spring and stretches it by {x} cm. What is the spring constant?", f"Груз массой {n_(m)} кг неподвижно висит на пружине и растягивает её на {x} см. Чему равна жёсткость пружины?", f"Массасы {n_(m)} кг жүк серіппеде қозғалмай ілініп, оны {x} см созады. Серіппенің қатаңдығы неге тең?") + G, k, [k / 10, 10 * m * x, k / 100, k * 2], X("bal", rf"$kx = mg$", rf"$k = \frac{{{n_(10 * m)}}}{{{n_(F(x, 100))}}} = {n_(k)}$"), NM) if ok(k) else None
@tpl("p_spring_graph", 2)
def _(R):
    x, f = R.choice([2, 4, 5, 6, 8, 10]), R.choice([2, 3, 4, 5, 6, 8, 10, 12]); k = F(f * 100, x)
    if not ok(k): return None
    return an(R, L("The graph shows the force of a spring against its stretch. What is the spring constant?", "На графике показана зависимость силы упругости от удлинения пружины. Чему равна жёсткость пружины?", "Графикте серпімділік күшінің серіппе ұзаруына тәуелділігі көрсетілген. Серіппенің қатаңдығы неге тең?"), k, [F(f, x), F(x * 100, f), f * x, k / 10], X("slope", rf"$k = \frac{{{f}}}{{{n_(F(x, 100))}}} = {n_(k)}$"), NM, g=plot((0, x + 1), (0, f + 1), lines=[[(0, 0), (x, f)]], dots=[(x, f)], xl=L("x, cm", "x, см"), yl=L("F, N", "F, Н")))
@tpl("p_spring_two", 3)
def _(R):
    a, b = R.choice([(100, 100), (200, 200), (300, 150), (60, 30), (120, 60), (600, 300), (40, 40), (90, 180), (300, 600), (100, 300), (50, 50), (200, 50), (400, 100), (120, 40), (150, 75), (240, 120), (80, 80), (400, 400)]); w = R.choice([0, 1]); p, s = a + b, F(a * b, a + b)
    if not ok(s): return None
    return an(R, L(f"Two springs with constants {a} N/m and {b} N/m are joined {['end to end', 'side by side'][w]}. What is the constant of this system?", f"Две пружины жёсткостью {a} Н/м и {b} Н/м соединили {['последовательно', 'параллельно'][w]}. Чему равна жёсткость системы?", f"Қатаңдығы {a} Н/м және {b} Н/м екі серіппе {['тізбектей', 'параллель'][w]} жалғанды. Жүйенің қатаңдығы неге тең?"), [s, p][w], [[p, F(p, 2), abs(a - b) or 2 * p], [s, F(p, 2), a * 3]][w], [L(f"The same force stretches both: $k = \\frac{{k_1k_2}}{{k_1 + k_2}} = {n_(s)}$.", f"Обе пружины растягивает одна и та же сила: $k = \\frac{{k_1k_2}}{{k_1 + k_2}} = {n_(s)}$.", f"Екі серіппені де бір күш созады: $k = \\frac{{k_1k_2}}{{k_1 + k_2}} = {n_(s)}$."), L(f"The forces add: $k = k_1 + k_2 = {p}$.", f"Силы складываются: $k = k_1 + k_2 = {p}$.", f"Күштер қосылады: $k = k_1 + k_2 = {p}$.")][w], NM)
@tpl("p_spring_a", 2)
def _(R):
    k, x, m = R.choice([50, 100, 200, 400, 80, 150]), R.choice([2, 4, 5, 10, 20]), R.choice([F(1, 2), 1, 2, 4, 5, F(1, 5), F(1, 4)]); a = F(k * x, 100) / m
    if not ok(a): return None
    return an(R, L(f"A {n_(m)} kg cart on a smooth table is attached to a spring with a constant of {k} N/m. The spring is stretched by {x} cm and released. What is the acceleration of the cart at that moment?", f"Тележка массой {n_(m)} кг на гладком столе прикреплена к пружине жёсткостью {k} Н/м. Пружину растянули на {x} см и отпустили. Каково ускорение тележки в этот момент?", f"Тегіс үстелдегі массасы {n_(m)} кг арба қатаңдығы {k} Н/м серіппеге бекітілген. Серіппені {x} см созып, қоя берді. Осы сәтте арбаның үдеуі қандай?"), a, [F(k * x, 100), F(k) / m, a / 2, a * m * m], X("n2", rf"$a = \frac{{kx}}{{m}} = \frac{{{k} \cdot {n_(F(x, 100))}}}{{{n_(m)}}} = {n_(a)}$"), MS2)
@tpl("p_ac", 1)
def _(R):
    v, r = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30]), R.choice([2, 4, 5, 8, 9, 10, 16, 20, 25, 40, 50, 100, 200]); a = F(v * v, r); w = R.choice([0, 1])
    if not ok(a, 2): return None
    if w == 0: return an(R, L(f"An object moves in a circle of radius {r} m at a constant {v} m/s. What is its centripetal acceleration?", f"Тело движется по окружности радиусом {r} м с постоянной скоростью {v} м/с. Чему равно центростремительное ускорение?", f"Дене радиусы {r} м шеңбер бойымен тұрақты {v} м/с жылдамдықпен қозғалады. Центрге тартқыш үдеуі неге тең?"), a, [F(v, r), v * r, 2 * a, F(r * r, v)], X("cent", rf"$a = \frac{{v^2}}{{r}} = \frac{{{v}^2}}{{{r}}} = {n_(a)}$"), MS2)
    return an(R, L(f"An object moves at {v} m/s in a circle. Its centripetal acceleration is {n_(a)} m/s². What is the radius of the circle?", f"Тело движется по окружности со скоростью {v} м/с. Центростремительное ускорение {n_(a)} м/с². Чему равен радиус окружности?", f"Дене шеңбер бойымен {v} м/с жылдамдықпен қозғалады. Центрге тартқыш үдеуі {n_(a)} м/с². Шеңбердің радиусы неге тең?"), r, [F(v) / a, a * v, v * v, F(r, 2)], X("cent", rf"$r = \frac{{v^2}}{{a}} = \frac{{{v * v}}}{{{n_(a)}}} = {r}$"), M)
@tpl("p_fc", 2)
def _(R):
    m, v, r = R.choice([F(1, 5), F(1, 2), 1, 2, 3, 4, 5, 50, 60, 800, 1000, 1200]), R.choice([2, 3, 4, 5, 6, 10, 15, 20]), R.choice([1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100])
    f = m * F(v * v, r)
    if not ok(f): return None
    return an(R, L(f"A {n_(m)} kg object moves in a horizontal circle of radius {r} m at a constant {v} m/s. What net force keeps it on the circle?", f"Тело массой {n_(m)} кг движется по горизонтальной окружности радиусом {r} м с постоянной скоростью {v} м/с. Какая равнодействующая сила удерживает его на окружности?", f"Массасы {n_(m)} кг дене радиусы {r} м көлденең шеңбер бойымен тұрақты {v} м/с жылдамдықпен қозғалады. Оны шеңберде қандай тең әрекетті күш ұстап тұрады?"), f, [m * F(v, r), m * v * v, f / 2, 10 * m], X("centf", rf"$F = \frac{{mv^2}}{{r}} = \frac{{{n_(m)} \cdot {v}^2}}{{{r}}} = {n_(f)}$"), N)
@tpl("p_circ_ratio", 2)
def _(R):
    k, j, w = R.choice([2, 3, 4]), R.choice([2, 3, 4]), R.randint(0, 3); q = L("How does its centripetal acceleration change?", "Как изменится центростремительное ускорение?", "Центрге тартқыш үдеуі қалай өзгереді?"); b = L("An object moves in a circle at constant speed. ", "Тело движется по окружности с постоянной скоростью. ", "Дене шеңбер бойымен тұрақты жылдамдықпен қозғалады. ")
    sp, rd = L(f"Its speed becomes {k} times greater", f"Скорость увеличили в {k} раза", f"Жылдамдығын {k} есе арттырды"), L(f"the radius becomes {j} times greater", f"радиус увеличили в {j} раза", f"радиусын {j} есе арттырды"); wh = L("$a = \\frac{v^2}{r}$: the speed is squared, the radius is in the denominator.", "$a = \\frac{v^2}{r}$: скорость стоит в квадрате, радиус в знаменателе.", "$a = \\frac{v^2}{r}$: жылдамдық квадратта, радиус бөлімде.")
    if w == 0: return ratio(R, b + sp + L(", and the radius stays the same. ", ", а радиус не изменили. ", ", ал радиусы өзгермеді. ") + q, k * k, [k, F(1, k), 2 * k], wh)
    if w == 1: return ratio(R, b + sp + L(", and ", ", и ", ", әрі ") + rd + ". " + q, F(k * k, j), [F(k, j), k * k * j, k * j], wh)
    if w == 2: return ratio(R, b + L(f"Its speed stays the same, and the radius becomes {j} times smaller. ", f"Скорость не изменили, а радиус уменьшили в {j} раза. ", f"Жылдамдығы өзгермей, радиусын {j} есе кішірейтті. ") + q, j, [F(1, j), j * j, 1], wh)
    return ratio(R, b + L(f"Its speed becomes {k} times smaller, and the radius stays the same. ", f"Скорость уменьшили в {k} раза, а радиус не изменили. ", f"Жылдамдығын {k} есе азайтты, ал радиусы өзгермеді. ") + q, F(1, k * k), [F(1, k), k, k * k], wh)
@tpl("p_period", 2)
def _(R):
    r, T_ = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([1, 2, 4, 5, 8, 10, 20]); v = F(2 * r, T_)
    if not ok(v, 2): return None
    z = lambda q: ("" if q == 1 else n_(q)) + r"\pi"; ws = [x for x in (v / 2, v * 2, F(r, T_) * r, F(2 * T_, r), v * 4) if x != v and ok(x, 2)]; ws = list(dict.fromkeys(ws))[:3]
    if len(ws) < 3: return None
    return mc(L(f"A point on a wheel moves in a circle of radius {r} m and makes one turn in {T_} s. What is its speed?", f"Точка колеса движется по окружности радиусом {r} м и делает один оборот за {T_} с. Чему равна её скорость?", f"Дөңгелектің нүктесі радиусы {r} м шеңбер бойымен қозғалып, {T_} с ішінде бір айналым жасайды. Оның жылдамдығы неге тең?"), f"${z(v)}$" + MS, [f"${z(x)}$" + MS for x in ws], X("def_v", rf"$v = \frac{{2\pi r}}{{T}} = \frac{{2\pi \cdot {r}}}{{{T_}}} = {z(v)}$"))
@tpl("p_turn_mu", 3)
def _(R):
    v, u = R.choice([5, 6, 8, 10, 12, 15, 20, 25, 30]), R.choice(MU[:6] + [F(4, 5)]); r = F(v * v) / (10 * u); w = R.choice([0, 1])
    if not ok(r): return None
    if w == 0: return an(R, L(f"A car takes a flat turn of radius {n_(r)} m. The coefficient of static friction is {n_(u)}. What is the greatest speed without skidding?", f"Автомобиль проходит горизонтальный поворот радиусом {n_(r)} м. Коэффициент трения покоя {n_(u)}. С какой наибольшей скоростью он пройдёт поворот без заноса?", f"Автомобиль радиусы {n_(r)} м көлденең бұрылыстан өтеді. Тыныштық үйкеліс коэффициенті {n_(u)}. Сырғанамай өтетін ең үлкен жылдамдығы қандай?") + G, v, [v * v, 2 * v, 10 * u * 2, F(v, 2)], X("centf", rf"$\mu mg = \frac{{mv^2}}{{r}}$", rf"$v = \sqrt{{\mu gr}} = {v}$"), MS)
    return an(R, L(f"A car takes a flat turn of radius {n_(r)} m at {v} m/s. What is the smallest coefficient of static friction that prevents skidding?", f"Автомобиль проходит горизонтальный поворот радиусом {n_(r)} м со скоростью {v} м/с. Какой наименьший коэффициент трения покоя нужен, чтобы его не занесло?", f"Автомобиль радиусы {n_(r)} м көлденең бұрылыстан {v} м/с жылдамдықпен өтеді. Сырғанап кетпеуі үшін ең кіші тыныштық үйкеліс коэффициенті қандай болуы керек?") + G, u, [u / 2, 2 * u, 1 - u, u / 10], X("centf", rf"$\mu = \frac{{v^2}}{{gr}} = \frac{{{v * v}}}{{{n_(10 * r)}}} = {n_(u)}$"))
@tpl("p_bridge", 3)
def _(R):
    m, v, r, top = R.choice([500, 800, 1000, 1500, 2000, 50, 60]), R.choice([4, 5, 6, 8, 10, 12, 15, 20]), R.choice([10, 20, 25, 40, 50, 80, 100]), R.choice([0, 1]); c = F(v * v, r); f = m * (10 - c) if top else m * (10 + c)
    if f <= 0 or not ok(f): return None
    return an(R, L(f"A {m} kg car drives at {v} m/s over the {['lowest', 'highest'][top]} point of a {['dip', 'hill'][top]} with a radius of curvature of {r} m. What is the normal force of the road at that point?", f"Автомобиль массой {m} кг проезжает со скоростью {v} м/с {['нижнюю точку вогнутого', 'верхнюю точку выпуклого'][top]} моста с радиусом кривизны {r} м. С какой силой мост действует на автомобиль в этой точке?", f"Массасы {m} кг автомобиль қисықтық радиусы {r} м {['ойыс көпірдің ең төменгі', 'дөңес көпірдің ең жоғарғы'][top]} нүктесінен {v} м/с жылдамдықпен өтеді. Осы нүктеде көпір автомобильге қандай күшпен әрекет етеді?") + G, f, [10 * m, m * (10 + c) if top else m * (10 - c), m * c], X("centf", rf"$N = m\left(g {'-' if top else '+'} \frac{{v^2}}{{r}}\right) = {m}(10 {'-' if top else '+'} {n_(c)}) = {n_(f)}$"), N)
@tpl("p_grav_ratio", 2)
def _(R):
    a, b, c = R.choice([1, 2, 3, 4]), R.choice([1, 1, 2, 3]), R.choice([F(1, 2), F(1, 3), 1, 2, 3, 4]); k = a * b / F(c) ** 2; parts = []
    if (a, b) == (1, 1) and c == 1: return None
    g = lambda q: L("" if q == 1 else f"{n_(q)} times greater", "", "")
    ms = L("" if a == b == 1 else f"One mass becomes {a} times greater" if b == 1 else f"Both masses become {a} times greater" if a == b else f"One mass becomes {a} times greater and the other {b} times greater" if a > 1 else f"One mass becomes {b} times greater", "" if a == b == 1 else f"Одну массу увеличили в {a} раза" if b == 1 else f"Обе массы увеличили в {a} раза" if a == b else f"Одну массу увеличили в {a} раза, другую в {b} раза" if a > 1 else f"Одну массу увеличили в {b} раза", "" if a == b == 1 else f"Бір массаны {a} есе арттырды" if b == 1 else f"Екі массаны да {a} есе арттырды" if a == b else f"Бір массаны {a} есе, екіншісін {b} есе арттырды" if a > 1 else f"Бір массаны {b} есе арттырды")
    far = c > 1; q = n_(c if far else 1 / F(c)); ds = L("" if c == 1 else f"The distance between them becomes {q} times {'greater' if far else 'smaller'}", "" if c == 1 else f"Расстояние между ними {'увеличили' if far else 'уменьшили'} в {q} раза", "" if c == 1 else f"Арақашықтығын {q} есе {'арттырды' if far else 'кемітті'}")
    j = (ms + ". " if (a, b) != (1, 1) else L("")) + (ds + ". " if c != 1 else L(""))
    return ratio(R, L("Two small bodies attract each other by gravity. ", "Два небольших тела притягиваются друг к другу. ", "Екі кішкентай дене бір-біріне тартылады. ") + j + L("How does the force of attraction change?", "Как изменится сила притяжения?", "Тартылыс күші қалай өзгереді?"), k, [a * b / F(c), a * b * F(c) ** 2, F(a * b)], L("$F = G\\frac{m_1m_2}{r^2}$: proportional to each mass and inverse to the square of the distance.", "$F = G\\frac{m_1m_2}{r^2}$: сила пропорциональна каждой массе и обратно пропорциональна квадрату расстояния.", "$F = G\\frac{m_1m_2}{r^2}$: күш әр массаға тура, ал қашықтықтың квадратына кері пропорционал."))
@tpl("p_grav_g", 2)
def _(R):
    a, b = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 16, F(1, 2), F(1, 10)]), R.choice([1, 2, 3, 4, F(1, 2)]); g = 10 * a / F(b) ** 2
    if a == b == 1 or not ok(g) or g > 100: return None
    say = lambda q, en, ru, kk: L(f"the same {en} as the Earth" if q == 1 else f"{n_(q)} times the {en} of the Earth", f"{ru} такой же, как у Земли" if q == 1 else f"{ru} в {n_(q)} раза больше земного".replace("в 5 раза", "в 5 раз").replace("в 6 раза", "в 6 раз").replace("в 8 раза", "в 8 раз").replace("в 9 раза", "в 9 раз").replace("в 10 раза", "в 10 раз").replace("в 16 раза", "в 16 раз") if q > 1 else f"{ru} в {n_(1 / F(q))} раз{'а' if 1 / F(q) < 5 else ''} меньше земного", f"{kk} Жердікіндей" if q == 1 else f"{kk} Жердікінен {n_(q)} есе үлкен" if q > 1 else f"{kk} Жердікінен {n_(1 / F(q))} есе кіші")
    st = L("A planet has ", "У планеты ", "Планетаның ") + say(a, "mass", "масса", "массасы") + L(" and ", ", а ", ", ал ") + say(b, "radius", "радиус", "радиусы") + L(". What is the acceleration of free fall on its surface?", ". Чему равно ускорение свободного падения на её поверхности?", ". Оның бетіндегі еркін түсу үдеуі неге тең?")
    return an(R, st + L(" On the Earth $g = 10$ m/s².", " На Земле $g = 10$ м/с².", " Жерде $g = 10$ м/с²."), g, [10 * a / F(b), 10 * a, 10 * F(b) ** 2 / a, 10], X("grav", rf"$g = \frac{{GM}}{{R^2}}$", rf"$10 \cdot {n_(a)} : {n_(b)}^2 = {n_(g)}$"), MS2)
@tpl("p_weight", 1)
def _(R):
    m = R.choice([5, 8, 12, 20, 30, 45, 50, 60, 75, 80, 120]); p = R.choice([("the Moon", "на Луне", "Айда", F(8, 5)), ("Mars", "на Марсе", "Марста", F(37, 10)), ("Jupiter", "на Юпитере", "Юпитерде", 25), ("the Earth", "на Земле", "Жерде", 10), ("Venus", "на Венере", "Шолпанда", F(89, 10))]); f = m * p[3]
    return an(R, L(f"What is the weight of a {m} kg object at rest on {p[0]}, where $g = {n_(p[3])}$ m/s²?", f"Сколько весит тело массой {m} кг в покое {p[1]}, где $g = {n_(p[3])}$ м/с²?", f"$g = {n_(p[3])}$ м/с² болатын {p[2]} тыныштықта тұрған массасы {m} кг дененің салмағы қандай?"), f, [m, m * 10, F(m) / p[3], m * 5], X("n2", rf"$P = mg = {m} \cdot {n_(p[3])} = {n_(f)}$"), N) if ok(f, 4) else None
@tpl("p_grav_h", 3)
def _(R):
    k = R.choice([1, 2, 3, 4]); w = R.choice([0, 1, 2]); m = R.choice([1, 2, 4, 5, 8, 9, 10, 16, 18, 20, 32, 36, 45, 50, 72, 80, 90, 180, 360]); g = F(10, (k + 1) ** 2)
    hs = L(f"{k} Earth radii" if k > 1 else "one Earth radius", f"{k} радиусам Земли" if k > 1 else "одному радиусу Земли", f"Жердің {k} радиусына")
    if w == 0: return an(R, L(f"A {m} kg object is at a height equal to ", f"Тело массой {m} кг поднято на высоту, равную ", f"Массасы {m} кг дене ") + hs + L(" above the surface. What gravitational force acts on it? On the surface $g = 10$ m/s².", ". Какая сила тяготения на него действует? У поверхности $g = 10$ м/с².", " тең биіктікке көтерілген. Оған қандай тартылыс күші әсер етеді? Жер бетінде $g = 10$ м/с²."), m * g, [F(10 * m, k * k) if k > 1 else 5 * m, F(10 * m, k + 1), 10 * m], X("grav", rf"$r = {k + 1}R$", rf"$F = \frac{{{10 * m}}}{{{k + 1}^2}} = {n_(m * g)}$"), N)
    if w == 1: return ratio(R, L("An object is raised from the surface of the Earth to a height equal to ", "Тело подняли с поверхности Земли на высоту, равную ", "Дене Жер бетінен ") + hs + L(". How does the gravitational force on it change?", ". Как изменится сила тяготения?", " тең биіктікке көтерілді. Тартылыс күші қалай өзгереді?"), F(1, (k + 1) ** 2), [F(1, k + 1), F(1, k * k) if k > 1 else F(1, 3), F(1, 2 * (k + 1))], L(f"The distance to the center grows from $R$ to ${k + 1}R$, and the force falls as the square.", f"Расстояние до центра выросло с $R$ до ${k + 1}R$, а сила убывает как квадрат расстояния.", f"Центрге дейінгі қашықтық $R$-ден ${k + 1}R$-ге өсті, ал күш қашықтықтың квадратына кері кемиді."))
    q = (k + 1) ** 2; return mc(L(f"At what height above the surface is the gravitational force ${q}$ times smaller than on the surface? $R$ is the radius of the Earth.", f"На какой высоте над поверхностью сила тяготения в ${q}$ раз меньше, чем на поверхности? $R$ это радиус Земли.".replace("в $4$ раз ", "в $4$ раза "), f"Жер бетінен қандай биіктікте тартылыс күші Жер бетіндегіден ${q}$ есе кіші болады? $R$ — Жер радиусы."), f"${co(k, 'R')}$", [f"${co(k + 1, 'R')}$", f"${co(q, 'R')}$", f"${co(q - 1, 'R')}$" if q - 1 not in (k, k + 1, q) else "$5R$"], L(f"The distance to the center must be $\\sqrt{{{q}}}R = {k + 1}R$, so the height is ${co(k, 'R')}$.", f"Расстояние до центра должно быть $\\sqrt{{{q}}}R = {k + 1}R$, значит высота ${co(k, 'R')}$.", f"Центрге дейінгі қашықтық $\\sqrt{{{q}}}R = {k + 1}R$ болуы керек, демек биіктік ${co(k, 'R')}$."))
