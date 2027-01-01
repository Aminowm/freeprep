"""Ratios, percentages, statistics, probability, samples."""
from .core import *
from .algebra import nz
from math import gcd, comb, factorial, perm, sqrt
NAMES = [("Aruzhan", "Аружан", "Аружан"), ("Timur", "Тимур", "Тимур"), ("Dana", "Дана", "Дана"), ("Alikhan", "Алихан", "Әлихан"), ("Mei", "Мэй", "Мэй"), ("Omar", "Омар", "Омар"), ("Sofia", "София", "София"), ("Jun", "Джун", "Джун")]

@tpl("ratio", 1)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); k = R.randint(3, 15)
    if gcd(a, b) > 1: return None
    return mc(L(f"The ratio of boys to girls in a club is {a} : {b}. There are {(a + b) * k} students in the club. How many girls are there?", f"Мальчики и девочки в кружке относятся как {a} : {b}. Всего в кружке {(a + b) * k} учеников. Сколько девочек?", f"Үйірмедегі ұлдар мен қыздардың қатынасы {a} : {b}. Үйірмеде барлығы {(a + b) * k} оқушы бар. Қыздар нешеу?"), b * k, [a * k, F((a + b) * k, 2), (a + b) * k - b, b * k + k], L("Total parts", "Всего частей", "Барлық бөлік") + f": {a} + {b} = {a + b}. " + L("One part", "Одна часть", "Бір бөлік") + f": ${(a + b) * k} : {a + b} = {k}$. ${k} \\cdot {b} = {b * k}$.", pos=1)
@tpl("ratio3", 2)
def _(R):
    p = R.sample(range(1, 8), 3); k = R.randint(4, 25); s = sum(p); i = p.index(max(p))
    return mc(L(f"Three friends share a prize of {s * k} dollars in the ratio {p[0]} : {p[1]} : {p[2]}. What is the largest share, in dollars?", f"Три друга делят приз {s * k} долларов в отношении {p[0]} : {p[1]} : {p[2]}. Сколько долларов составит наибольшая доля?", f"Үш дос {s * k} доллар жүлдені {p[0]} : {p[1]} : {p[2]} қатынасымен бөледі. Ең үлкен үлес неше доллар?"), max(p) * k, [min(p) * k, F(s * k, 3), sorted(p)[1] * k, s * k - max(p) * k], f"${' + '.join(map(str, p))} = {s}$, ${s * k} : {s} = {k}$, ${max(p)} \\cdot {k} = {max(p) * k}$.", pos=1)
@tpl("rate", 1)
def _(R):
    n = R.randint(2, 9); u = R.randint(3, 14); m = R.randint(10, 24)
    if m == n: return None
    return mc(L(f"A printer makes {n * u} copies in {n} minutes. At the same rate, how many copies does it make in {m} minutes?", f"Принтер печатает {n * u} копий за {n} минут. Сколько копий он напечатает за {m} минут с той же скоростью?", f"Принтер {n} минутта {n * u} көшірме басып шығарады. Сол жылдамдықпен {m} минутта неше көшірме басады?"), u * m, [n * u + m, n * u * m, u * (m - n), F(n * n * u, 1)], L("In one minute", "За одну минуту", "Бір минутта") + f": ${n * u} : {n} = {u}$. ${u} \\cdot {m} = {u * m}$.", pos=1)
@tpl("kmh", 2)
def _(R):
    v = R.randint(1, 12) * 18; ms = v * 5 // 18; back = R.random() < 0.5
    if back: return mc(L(f"A train moves at {ms} meters per second. What is its speed in kilometers per hour?", f"Поезд движется со скоростью {ms} м/с. Какова его скорость в км/ч?", f"Пойыз {ms} м/с жылдамдықпен қозғалады. Оның жылдамдығы км/сағ-пен қандай?"), v, [F(ms * 5, 18), ms * 36, ms * 60, v + 18], f"${ms} \\cdot \\frac{{3600}}{{1000}} = {ms} \\cdot 3.6 = {v}$.", pos=1)
    return mc(L(f"A car moves at {v} kilometers per hour. What is its speed in meters per second?", f"Автомобиль движется со скоростью {v} км/ч. Какова его скорость в м/с?", f"Автомобиль {v} км/сағ жылдамдықпен қозғалады. Оның жылдамдығы м/с-пен қандай?"), ms, [F(v * 18, 5), F(v, 60), ms + 5, F(v, 10)], f"${v} \\cdot \\frac{{1000}}{{3600}} = {v} : 3.6 = {ms}$.", pos=1)
@tpl("density", 2)
def _(R):
    ro = R.choice([2, 3, 4, 5, 8]); V = R.randint(4, 40); m = ro * V; k = R.randint(0, 1)
    if k: return mc(L(f"A metal sample has a mass of {m} grams and a density of {ro} grams per cubic centimeter. What is its volume in cubic centimeters?", f"Масса образца металла {m} г, плотность {ro} г/см³. Найдите его объём в см³.", f"Металл үлгісінің массасы {m} г, тығыздығы {ro} г/см³. Оның көлемін см³-мен табыңыз."), V, [m * ro, m - ro, F(ro, m), V + ro], rf"$V = \frac{{m}}{{\rho}} = \frac{{{m}}}{{{ro}}} = {V}$.", pos=1)
    return mc(L(f"A city has an area of {V} square kilometers and {m * 100} people. How many people live there per square kilometer on average?", f"Площадь города {V} км², в нём живёт {m * 100} человек. Сколько человек в среднем приходится на 1 км²?", f"Қала ауданы {V} км², онда {m * 100} адам тұрады. 1 км²-ге орта есеппен неше адам келеді?"), ro * 100, [m * 100 - V, ro * 10, m, ro * 100 + V], f"${m * 100} : {V} = {ro * 100}$.", pos=1)
@tpl("mapscale", 1)
def _(R):
    s = R.choice([2, 4, 5, 10, 20, 25, 50]); a = R.choice([F(5, 2), 3, 4, F(7, 2), 5, 6, F(9, 2), 8, 7]); r = a * s
    return mc(L(f"On a map, 1 centimeter stands for {s} kilometers. Two towns are {dec(a)} centimeters apart on the map. What is the real distance in kilometers?", f"На карте 1 см соответствует {s} км. Расстояние между городами на карте {dec(a)} см. Каково настоящее расстояние в километрах?", f"Картада 1 см {s} км-ге сәйкес келеді. Картада екі қаланың арасы {dec(a)} см. Нақты қашықтық неше километр?"), r, [F(s) / a, s + a, r * 10, r + s], f"${dec(a)} \\cdot {s} = {dec(r)}$.", pos=1)
@tpl("twostep", 3)
def _(R):
    a = R.choice([4, 5, 6, 8, 10]); h1 = R.randint(3, 8); h2 = R.randint(2, 9); b = R.randint(2, 12); u = R.choice([3, 4, 5, 6])
    tot = a * h1 * u; r = b * h2 * u
    if a == b or h1 == h2: return None
    return mc(L(f"{a} machines working for {h1} hours make {tot} parts. How many parts do {b} such machines make in {h2} hours?", f"{a} станков за {h1} ч делают {tot} деталей. Сколько деталей сделают {b} таких станков за {h2} ч?", f"{a} станок {h1} сағатта {tot} бөлшек жасайды. Осындай {b} станок {h2} сағатта неше бөлшек жасайды?"), r, [F(tot * b, a), F(tot * h2, h1), tot + b * h2, F(tot * a * h1, b * h2)], L("One machine in one hour", "Один станок за час", "Бір станок бір сағатта") + rf": ${tot} : ({a} \cdot {h1}) = {u}$. ${u} \cdot {b} \cdot {h2} = {r}$.", pos=1)
@tpl("invprop", 2)
def _(R):
    a = R.randint(3, 12); d_ = R.randint(4, 20); b = R.randint(2, 15); r = F(a * d_, b)
    if r.denominator > 1 or a == b: return None
    return mc(L(f"{a} workers can finish a job in {d_} days. How many days do {b} workers need for the same job at the same pace?", f"{a} рабочих выполнят работу за {d_} дней. За сколько дней её выполнят {b} рабочих с той же скоростью?", f"{a} жұмысшы жұмысты {d_} күнде бітіреді. Сол қарқынмен {b} жұмысшы оны неше күнде бітіреді?"), r, [F(d_ * b, a), d_ + a - b, d_ - b if d_ > b else d_ + b, r + 2], L("The amount of work stays the same", "Объём работы не меняется", "Жұмыс көлемі өзгермейді") + f": ${a} \\cdot {d_} = {a * d_}$, ${a * d_} : {b} = {fr(r)}$.", pos=1)

# ---- percent ----
@tpl("pct_of", 1)
def _(R):
    p = R.choice([5, 10, 12, 15, 20, 24, 25, 30, 35, 40, 45, 60, 75, 80]); N = R.randint(2, 60) * 20; r = F(p * N, 100)
    if r.denominator > 1: return None
    return mc(L(f"What is {p}% of {N}?", f"Найдите {p}% от числа {N}.", f"{N} санының {p}%-ын табыңыз."), r, [F(N, p), N - r, r * 10, r + 10], rf"${dec(F(p, 100))} \cdot {N} = {r}$.", pos=1)
@tpl("pct_what", 1)
def _(R):
    N = R.choice([20, 25, 40, 50, 80, 120, 150, 200, 250, 300, 400]); p = R.choice([5, 8, 12, 15, 20, 24, 30, 35, 36, 45, 60, 65, 72]); a = F(p * N, 100)
    if a.denominator > 1: return None
    return mc(L(f"{a} of the {N} students in a school take the bus. What percent of the students take the bus?", f"Из {N} учеников школы на автобусе ездят {a}. Сколько это процентов?", f"Мектепте {N} оқушы бар, автобуспен келетіндер саны {a}. Бұл неше пайыз?"), p, [100 - p, a if a != p else p + 4, F(p, 10), p + 5], rf"$\frac{{{a}}}{{{N}}} \cdot 100 = {p}$.", unit="%")
@tpl("pct_inc", 1)
def _(R):
    N = R.randint(2, 40) * 20; p = R.choice([5, 10, 15, 20, 25, 30, 40, 50]); up = R.random() < 0.5; r = F(N * (100 + (p if up else -p)), 100)
    if r.denominator > 1: return None
    return mc(L(rf"A phone cost \${N}. The price {'went up' if up else 'was reduced'} by {p}%. What is the new price?", f"Телефон стоил {N} долларов. Цену {'подняли' if up else 'снизили'} на {p}%. Какова новая цена?", f"Телефон {N} доллар тұрған. Бағасы {p}%-ға {'өсті' if up else 'төмендеді'}. Жаңа баға қандай?"), r, [N + p if up else N - p, F(N * p, 100), F(N * (100 - (p if up else -p)), 100), r + 10], rf"${N} \cdot {dec(F(100 + (p if up else -p), 100))} = {r}$.", pos=1)
@tpl("pct_change", 2)
def _(R):
    N = R.choice([40, 50, 80, 120, 160, 200, 250, 400, 500]); p = R.choice([5, 10, 15, 20, 25, 30, 35, 40, 60]); up = R.random() < 0.5; M = F(N * (100 + (p if up else -p)), 100)
    if M.denominator > 1: return None
    return mc(L(f"The number of visitors to a site changed from {N} to {M} a day. By what percent did it {'increase' if up else 'decrease'}?", f"Число посетителей сайта изменилось с {N} до {M} в день. На сколько процентов оно {'выросло' if up else 'уменьшилось'}?", f"Сайтқа күніне {N} адам кіретін, енді {M} адам кіреді. Келушілер саны неше пайызға {'өсті' if up else 'кеміді'}?"),
        p, [abs(M - N) if abs(M - N) != p else p + 3, round(float(100 * abs(M - N) / M), 1) if (1000 * abs(M - N)) % M else F(100 * abs(M - N), M), 100 - p, p + 5], rf"$\frac{{|{M} - {N}|}}{{{N}}} \cdot 100 = {p}$. " + L("The change is compared with the old value.", "Изменение сравнивают со старым значением.", "Өзгерісті бастапқы мәнмен салыстырады."), unit="%")
@tpl("pct_rev", 2)
def _(R):
    N = R.randint(2, 40) * 20; p = R.choice([5, 10, 15, 20, 25, 30, 40, 60]); up = R.random() < 0.4; M = F(N * (100 + (p if up else -p)), 100)
    if M.denominator > 1: return None
    w = F(M * (100 - (p if up else -p)), 100)
    return mc(L(rf"After a price {'increase' if up else 'discount'} of {p}%, a jacket costs \${M}. What was the price before?", f"После {'повышения' if up else 'скидки'} на {p}% куртка стоит {M} долларов. Сколько она стоила раньше?", f"Баға {p}%-ға {'өскеннен' if up else 'арзандағаннан'} кейін күрте {M} доллар тұрады. Бұрын ол қанша тұрған?"), N, [w if w.denominator == 1 else round(float(w), 2), M + p if not up else M - p, F(M * 100, p), N + 10], rf"${dec(F(100 + (p if up else -p), 100))}x = {M}$, $x = {N}$.", pos=1)
@tpl("pct_two", 3)
def _(R):
    a, b = R.choice([10, 20, 25, 30, 40, 50]), R.choice([10, 20, 25, 30, 40, 50]); sa, sb = R.choice([1, -1]), R.choice([1, -1]); m = F((100 + sa * a) * (100 + sb * b), 10000); c = (m - 1) * 100
    if c == 0: return None
    w = lambda s: ("increase", "повысили", "өсті") if s > 0 else ("decrease", "снизили", "төмендеді"); up = L("higher by ", "стала выше на ", "жоғарылады: ") ; dn = L("lower by ", "стала ниже на ", "төмендеді: ")
    t = lambda v: (up if v > 0 else dn) + f"{dec(abs(v))}%" if v else L("unchanged", "не изменилась", "өзгерген жоқ")
    return mc(L(f"A price {'rose' if sa > 0 else 'fell'} by {a}% and then {'rose' if sb > 0 else 'fell'} by {b}%. How does the final price compare with the original price?", f"Цену сначала {w(sa)[1]} на {a}%, а потом {w(sb)[1]} на {b}%. Как изменилась цена по сравнению с первоначальной?", f"Баға алдымен {a}%-ға {w(sa)[2]}, содан кейін {b}%-ға {w(sb)[2]}. Баға бастапқымен салыстырғанда қалай өзгерді?"),
        t(c), [t(F(sa * a + sb * b)), t(-c), t(c + 5 if c > 0 else c - 5), t(F(a * b, 100) * (1 if c < 0 else -1)), t(F(a + b))], rf"${dec(F(100 + sa * a, 100))} \cdot {dec(F(100 + sb * b, 100))} = {dec(m)}$, " + L("that is", "то есть", "яғни") + f" {dec(m * 100)}% " + L("of the original price. The percentages are taken of different amounts, so they cannot simply be added.", "первоначальной цены. Проценты берутся от разных сумм, поэтому просто сложить их нельзя.", "бастапқы бағадан. Пайыздар әртүрлі сомадан алынады, сондықтан оларды жай қоса салуға болмайды."), keep=0)
@tpl("pct_tax", 3)
def _(R):
    N = R.choice([40, 50, 60, 80, 100, 120, 150, 200, 250]); p = R.choice([10, 20, 25, 30, 40]); q = R.choice([5, 8, 10, 12, 20]); r = F(N * (100 - p) * (100 + q), 10000)
    if (r * 100).denominator > 1: return None
    return mc(L(rf"A coat with a list price of \${N} is sold at a {p}% discount. Then {q}% tax is added to the sale price. What is the final cost in dollars?", f"Пальто с ценой {N} долларов продают со скидкой {p}%, затем к цене со скидкой прибавляют налог {q}%. Сколько долларов нужно заплатить?", f"Бағасы {N} доллар пальто {p}% жеңілдікпен сатылады, содан кейін жеңілдетілген бағаға {q}% салық қосылады. Неше доллар төлеу керек?"), float(r) if r.denominator > 1 else r, [float(F(N * (100 - p + q), 100)), float(F(N * (100 - p), 100)), float(F(N * (100 - p), 100) + q), float(F(N * (100 + q), 100))], rf"${N} \cdot {dec(F(100 - p, 100))} = {dec(F(N * (100 - p), 100))}$, ${dec(F(N * (100 - p), 100))} \cdot {dec(F(100 + q, 100))} = {dec(r)}$.", pos=1)
@tpl("pct_ofpct", 2)
def _(R):
    a, b = R.choice([20, 25, 30, 40, 50, 60, 75, 80]), R.choice([10, 15, 20, 25, 30, 40, 50, 60]); N = R.choice([200, 400, 500, 800, 1000, 1200]); r = F(N * a * b, 10000)
    if r.denominator > 1: return None
    return mc(L(f"Of the {N} students in a school, {a}% study a foreign language, and {b}% of those study Korean. How many students study Korean?", f"В школе {N} учеников. Иностранный язык учат {a}% из них, и {b}% изучающих язык учат корейский. Сколько учеников учит корейский?", f"Мектепте {N} оқушы бар. Олардың {a}%-ы шет тілін оқиды, ал тіл оқитындардың {b}%-ы корей тілін оқиды. Корей тілін неше оқушы оқиды?"), r, [F(N * a, 100), F(N * b, 100), F(N * abs(a - b), 100) or N, F(N * (a + b), 100)], rf"${N} \cdot {dec(F(a, 100))} = {F(N * a, 100)}$, ${F(N * a, 100)} \cdot {dec(F(b, 100))} = {r}$.", pos=1)
@tpl("pct_deposit", 2)
def _(R):
    S = R.choice([100, 200, 300, 400, 500, 800]) * 1000; p = R.choice([5, 8, 10, 12, 15, 20]); y = 2; r = F(S * (100 + p) ** 2, 10000)
    return mc(L(f"A bank adds {p}% to a deposit at the end of each year. {S} tenge is put in the bank. How much will there be after 2 years?", f"Банк в конце каждого года прибавляет к вкладу {p}%. На счёт положили {S} тенге. Сколько будет на счёте через 2 года?", f"Банк әр жылдың соңында салымға {p}% қосады. Шотқа {S} теңге салынды. 2 жылдан кейін шотта қанша болады?"), r, [S + F(2 * S * p, 100), S + F(S * p, 100), F(S * (100 + p * p), 100), r + 1000], rf"${S} \cdot {dec(F(100 + p, 100))}^2 = {dec(r)}$.", pos=1, unit=L(" tenge", " тенге", " теңге"))

# ---- statistics ----
def lst(xs): return ", ".join(map(str, xs))
def dd(v): return float(v) if F(v).denominator in (2, 4, 5, 10, 20, 25, 50, 100) else v
def md(xs): xs = sorted(xs); n = len(xs); return F(xs[n // 2]) if n % 2 else F(xs[n // 2 - 1] + xs[n // 2], 2)
@tpl("mean", 1)
def _(R):
    n = R.randint(4, 7); xs = [R.randint(3, 30) for _ in range(n)]
    if sum(xs) % n: return None
    return mc(L(f"What is the mean of the numbers {lst(xs)}?", f"Найдите среднее арифметическое чисел {lst(xs)}.", f"{lst(xs)} сандарының арифметикалық ортасын табыңыз."), F(sum(xs), n), [dd(md(xs)), max(xs) - min(xs), round(sum(xs) / (n - 1), 1), float(F(max(xs) + min(xs), 2))], rf"$\frac{{{' + '.join(map(str, xs))}}}{{{n}}} = \frac{{{sum(xs)}}}{{{n}}} = {sum(xs) // n}$.", pos=1)
@tpl("median", 1)
def _(R):
    n = R.randint(5, 8); xs = [R.randint(2, 40) for _ in range(n)]
    if xs == sorted(xs): return None
    return mc(L(f"What is the median of the data set {lst(xs)}?", f"Найдите медиану набора {lst(xs)}.", f"{lst(xs)} қатарының медианасын табыңыз."), dd(md(xs)), [xs[n // 2], F(sum(xs), n).limit_denominator(1) if sum(xs) % n == 0 else round(sum(xs) / n, 1), max(xs) - min(xs), sorted(xs)[n // 2 - 1]], L("Put the numbers in order", "Упорядочим числа", "Сандарды ретімен жазамыз") + f": {lst(sorted(xs))}. " + (L("The middle one is", "В середине стоит", "Ортасында тұрған сан") + f" ${dec(md(xs))}$." if n % 2 else L("The mean of the two middle ones", "Среднее двух чисел в середине", "Ортадағы екі санның арифметикалық ортасы") + f": ${dec(md(xs))}$."), pos=1)
@tpl("moderange", 1)
def _(R):
    a = R.randint(3, 20); xs = [a, a] + R.sample([i for i in range(2, 30) if i != a], 4); R.shuffle(xs); m = R.random() < 0.5
    r = a if m else max(xs) - min(xs)
    return mc(L(f"What is the {'mode' if m else 'range'} of the data set {lst(xs)}?", f"Найдите {'моду' if m else 'размах'} набора {lst(xs)}.", f"{lst(xs)} қатарының {'модасын' if m else 'өзгеру ауқымын'} табыңыз."), r, [max(xs), dd(md(xs)), max(xs) - min(xs) if m else a, min(xs)], (L("The mode is the value that occurs most often", "Мода это самое частое значение", "Мода дегеніміз ең жиі кездесетін мән") + f": {a}." if m else L("The range is the greatest value minus the least", "Размах это разность наибольшего и наименьшего значений", "Өзгеру ауқымы ең үлкен мән мен ең кіші мәннің айырмасы") + f": ${max(xs)} - {min(xs)} = {r}$."), pos=1)
@tpl("meanmiss", 2)
def _(R):
    n = R.randint(4, 6); m = R.randint(8, 25); xs = [m + R.randint(-7, 7) for _ in range(n - 1)]; x = n * m - sum(xs)
    if x <= 0: return None
    return mc(L(f"The mean of {n} numbers is {m}. {n - 1} of them are {lst(xs)}. What is the other number?", f"Среднее {n} чисел равно {m}. Известны {n - 1} из них: {lst(xs)}. Найдите оставшееся число.", f"{n} санның арифметикалық ортасы {m}. Олардың {n - 1}-і белгілі: {lst(xs)}. Қалған санды табыңыз."), x, [m, abs(sum(xs) - (n - 1) * m) or m + 2, F(sum(xs), n - 1).limit_denominator(1), x + n], f"${n} \\cdot {m} = {n * m}$, ${n * m} - {sum(xs)} = {x}$.", pos=1)
@tpl("freqmean", 2)
def _(R):
    vs = sorted(R.sample(range(1, 11), 4)); fs = [R.randint(1, 9) for _ in vs]; n = sum(fs); s = sum(v * f for v, f in zip(vs, fs))
    if s * 10 % n or len(set(fs)) == 1: return None
    r = F(s, n); tab = "\n\n| | " + " | ".join(map(str, vs)) + " |\n|" + "---|" * 5 + "\n| |".replace("| |", "| n | ") + " | ".join(map(str, fs)) + " |\n\n"
    tt = lambda a, b: "\n\n| " + a + " | " + " | ".join(map(str, vs)) + " |\n|" + "---|" * 5 + "\n| " + b + " | " + " | ".join(map(str, fs)) + " |\n\n"
    return mc(L("The table shows how many students got each mark." + tt("Mark", "Students") + "What is the mean mark?", "В таблице показано, сколько учеников получили каждую оценку." + tt("Балл", "Ученики") + "Найдите средний балл.", "Кестеде әр баллды неше оқушы алғаны көрсетілген." + tt("Балл", "Оқушылар") + "Орташа баллды табыңыз."), float(r), [float(F(sum(vs), 4)), float(F(s, 4)), float(F(n, 4)), float(md([v for v, f in zip(vs, fs) for _ in range(f)]))], rf"$\frac{{{' + '.join(f'{v} \cdot {f}' for v, f in zip(vs, fs))}}}{{{n}}} = \frac{{{s}}}{{{n}}} = {dec(r)}$.", pos=1)
@tpl("combmean", 3)
def _(R):
    a, b = R.randint(10, 30), R.randint(10, 30); x, y = R.randint(60, 85), R.randint(60, 90); s = a * x + b * y
    if s % (a + b) or a == b or x == y: return None
    return mc(L(f"The mean score of {a} students in group A is {x}. The mean score of {b} students in group B is {y}. What is the mean score of all {a + b} students?", f"Средний балл {a} учеников группы А равен {x}, средний балл {b} учеников группы Б равен {y}. Найдите средний балл всех {a + b} учеников.", f"А тобындағы {a} оқушының орташа балы {x}, Б тобындағы {b} оқушының орташа балы {y}. Барлық {a + b} оқушының орташа балын табыңыз."), s // (a + b), [float(F(x + y, 2)), s // (a + b) + 1, s // (a + b) - 1], rf"$\frac{{{a} \cdot {x} + {b} \cdot {y}}}{{{a + b}}} = \frac{{{s}}}{{{a + b}}} = {s // (a + b)}$. " + L("The groups have different sizes, so the two means cannot simply be averaged.", "Группы разного размера, поэтому нельзя просто взять среднее двух средних.", "Топтардың көлемі әртүрлі, сондықтан екі ортаның ортасын ала салуға болмайды."), pos=1)
@tpl("meanrem", 3)
def _(R):
    n = R.randint(5, 9); m = R.randint(12, 30); k = R.randint(1, 4) * R.choice([1, -1]); x = m - k * (n - 1)
    if x <= 0: return None
    return mc(L(f"The mean of {n} numbers is {m}. When one number is removed, the mean of the rest is {m + k}. Which number was removed?", f"Среднее {n} чисел равно {m}. Одно число убрали, и среднее остальных стало {m + k}. Какое число убрали?", f"{n} санның арифметикалық ортасы {m}. Бір санды алып тастағанда, қалғандарының ортасы {m + k} болды. Қай сан алынды?"), x, [m + k, m - k, n * m - n * (m + k) + m if n * m - n * (m + k) + m > 0 else m, x + n], f"${n} \\cdot {m} - {n - 1} \\cdot {m + k} = {n * m} - {(n - 1) * (m + k)} = {x}$.", pos=1)
@tpl("outlier", 2)
def _(R):
    b = R.randint(10, 30); xs = sorted(b + R.randint(0, 5) for _ in range(6)); o = b + R.randint(40, 90); up = L("The mean increases more than the median.", "Среднее вырастет сильнее, чем медиана.", "Орта мән медианадан көбірек өседі.")
    ys = xs + [o]
    if not (F(sum(ys), 7) - F(sum(xs), 6) > md(ys) - md(xs)): return None
    return mc(L(f"The value {o} is added to the data set {lst(xs)}. Which statement is true?", f"К набору {lst(xs)} добавили число {o}. Что верно?", f"{lst(xs)} қатарына {o} саны қосылды. Қай тұжырым дұрыс?"), up, [L("The median increases more than the mean.", "Медиана вырастет сильнее, чем среднее.", "Медиана орта мәннен көбірек өседі."), L("The mean and the median increase by the same amount.", "Среднее и медиана вырастут одинаково.", "Орта мән мен медиана бірдей өседі."), L("The mean decreases.", "Среднее уменьшится.", "Орта мән кемиді.")],
        L(f"The new value is far from the rest. The mean goes from about {dec(F(sum(xs), 6), 1)} to {dec(F(sum(ys), 7), 1)}, and the median from {dec(md(xs))} to {dec(md(ys))}.", f"Новое число далеко от остальных. Среднее изменится примерно с {dec(F(sum(xs), 6), 1)} до {dec(F(sum(ys), 7), 1)}, а медиана с {dec(md(xs))} до {dec(md(ys))}.", f"Жаңа сан қалғандарынан алыс. Орта мән шамамен {dec(F(sum(xs), 6), 1)} болған, енді {dec(F(sum(ys), 7), 1)}, ал медиана {dec(md(xs))} болған, енді {dec(md(ys))}."))
@tpl("sdcomp", 2)
def _(R):
    m = R.randint(20, 60); a, b = R.randint(1, 3), R.randint(7, 15); A = [m - 2 * a, m - a, m, m + a, m + 2 * a]; B = [m - 2 * b, m - b, m, m + b, m + 2 * b]; sw = R.random() < 0.5
    if m - 2 * b <= 0: return None
    if sw: A, B = B, A
    g = "A" if sw else "B"; o = "B" if sw else "A"
    t = lambda w: L(f"The means are equal; set {w} has the greater standard deviation.", f"Средние равны; стандартное отклонение больше у набора {w}.", f"Орта мәндері тең; {w} жиынының стандартты ауытқуы үлкен.")
    return mc(L(f"Set A: {lst(A)}. Set B: {lst(B)}. Which statement is true?", f"Набор A: {lst(A)}. Набор B: {lst(B)}. Что верно?", f"A жиыны: {lst(A)}. B жиыны: {lst(B)}. Қай тұжырым дұрыс?"), t(g), [t(o), L("The means are different; the standard deviations are equal.", "Средние разные; стандартные отклонения равны.", "Орта мәндері әртүрлі; стандартты ауытқулары тең."), L("Both the means and the standard deviations are equal.", "Равны и средние, и стандартные отклонения.", "Орта мәндері де, стандартты ауытқулары да тең.")],
        L(f"Both means are {m}. The values of set {g} lie farther from the mean.", f"Оба средних равны {m}. Значения набора {g} дальше от среднего.", f"Екі жиынның да ортасы {m}. {g} жиынының мәндері ортадан алысырақ."))
@tpl("variance", 2)
def _(R):
    n = R.choice([4, 5]); m = R.randint(4, 15); ds = [R.randint(-5, 5) for _ in range(n - 1)]; ds.append(-sum(ds)); xs = [m + x for x in ds]; v = F(sum(x * x for x in ds), n)
    if max(map(abs, ds)) > 7 or v.denominator > 1 or v == 0: return None
    return mc(L(f"What is the variance of the data set {lst(xs)}? (Divide by the number of values.)", f"Найдите дисперсию набора {lst(xs)}.", f"{lst(xs)} қатарының дисперсиясын табыңыз."), v, [F(sum(x * x for x in ds)), F(sum(map(abs, ds)), n), m, max(xs) - min(xs)], L("Mean", "Среднее", "Ортасы") + f": ${m}$. " + rf"$\frac{{{' + '.join(pr(x) + '^2' for x in ds)}}}{{{n}}} = \frac{{{sum(x * x for x in ds)}}}{{{n}}} = {v}$.", pos=1)
@tpl("lintrans", 3)
def _(R):
    m, v = R.randint(3, 20), R.randint(2, 9); a, b = R.choice([2, 3, 4, 5]), nz(R, -9, 9); w = R.random() < 0.6; r = a * a * v if w else a * m + b
    return mc(L(f"A data set $x_1, x_2, \\dots, x_n$ has mean {m} and variance {v}. What is the {'variance' if w else 'mean'} of the data set ${a}x_i {sg(b)}$?", f"Среднее набора $x_1, x_2, \\dots, x_n$ равно {m}, дисперсия равна {v}. Найдите {'дисперсию' if w else 'среднее'} набора ${a}x_i {sg(b)}$.", f"$x_1, x_2, \\dots, x_n$ қатарының ортасы {m}, дисперсиясы {v}. ${a}x_i {sg(b)}$ қатарының {'дисперсиясын' if w else 'ортасын'} табыңыз."), r, [a * v + b, a * v, a * a * v + b, a * m] if w else [a * m, m + b, a * a * m + b, a * v + b], (L("Adding a number does not change the variance; multiplying by $a$ multiplies it by $a^2$", "Сдвиг не меняет дисперсию, умножение на $a$ умножает её на $a^2$", "Сан қосу дисперсияны өзгертпейді, $a$-ға көбейту оны $a^2$ есе арттырады") + f": ${a}^2 \\cdot {v} = {r}$." if w else L("The mean changes in the same way as the values", "Среднее меняется так же, как сами значения", "Орта мән мәндердің өзі сияқты өзгереді") + f": ${a} \\cdot {m} {sg(b)} = {r}$."))

# ---- two variables ----
LBF = [("the height of a plant in centimeters after $x$ weeks", "высоту растения в сантиметрах через $x$ недель", "$x$ аптадан кейінгі өсімдік биіктігін сантиметрмен"), ("a test score after $x$ hours of study", "балл за тест после $x$ часов занятий", "$x$ сағат дайындықтан кейінгі тест балын"), ("the price of a used car, in hundreds of dollars, after $x$ years", "цену подержанной машины в сотнях долларов через $x$ лет", "$x$ жылдан кейінгі көлік бағасын жүз доллармен"), ("sales of hot drinks when it is $x$ degrees outside", "продажи горячих напитков при температуре $x$ градусов", "сыртта $x$ градус болғандағы ыстық сусын сатылымын")]
def lbf(R):
    i = R.randint(0, 3); m = F(R.randint(5, 45), 10) * (1 if i < 2 else -1); b = R.randint(5, 55) if i < 2 else R.randint(120, 260); return i, m, b
@tpl("predict", 1)
def _(R):
    i, m, b = lbf(R); x = R.randint(3, 15); y = m * x + b
    return mc(L(f"A line of best fit $y = {dec(m)}x + {b}$ models {LBF[i][0]}. What value does it predict for $x = {x}$?", f"Линия наилучшего приближения $y = {dec(m)}x + {b}$ описывает {LBF[i][1]}. Какое значение она даёт при $x = {x}$?", f"$y = {dec(m)}x + {b}$ түзуі {LBF[i][2]} сипаттайды. $x = {x}$ болғанда ол қандай мән береді?"), float(y), [float(m * x), float(y - 2 * m * x) if y - 2 * m * x > 0 else float(y + 5), float(m + x + b), float(b)], rf"${dec(m)} \cdot {x} + {b} = {dec(y)}$.", pos=1)
@tpl("residual", 2)
def _(R):
    i, m, b = lbf(R); x = R.randint(3, 15); y = m * x + b; e = F(R.randint(-60, 60), 10)
    if e == 0: return None
    a = y + e; t = lambda v: L(f"{dec(abs(v))} {'above' if v > 0 else 'below'} the predicted value", f"на {dec(abs(v))} {'выше' if v > 0 else 'ниже'} прогноза", f"болжамнан {dec(abs(v))} {'жоғары' if v > 0 else 'төмен'}")
    return mc(L(f"A line of best fit is $y = {dec(m)}x + {b}$. For $x = {x}$ the observed value is {dec(a)}. How does it compare with the prediction?", f"Линия наилучшего приближения: $y = {dec(m)}x + {b}$. При $x = {x}$ наблюдали значение {dec(a)}. Как оно соотносится с прогнозом?", f"Ең жақсы жуықтау түзуі: $y = {dec(m)}x + {b}$. $x = {x}$ болғанда бақыланған мән {dec(a)}. Ол болжаммен қалай салыстырылады?"), t(e), [t(-e), t(e + (1 if e > 0 else -1)), t(a - b) if a != b and abs(a - b) != abs(e) else t(e * 2)], rf"${dec(m)} \cdot {x} + {b} = {dec(y)}$, ${dec(a)} - {dec(y)} = {dec(e)}$.")
@tpl("lbf_line", 2)
def _(R):
    x1 = R.randint(1, 5); dx = R.randint(2, 8); m = nz(R, -5, 6); b = R.randint(25, 60); x2 = x1 + dx; x3 = x2 + R.randint(2, 6)
    return mc(L(f"A line of best fit passes through ${pt(x1, m * x1 + b)}$ and ${pt(x2, m * x2 + b)}$. What value of $y$ does it predict for $x = {x3}$?", f"Линия наилучшего приближения проходит через ${pt(x1, m * x1 + b)}$ и ${pt(x2, m * x2 + b)}$. Какое значение $y$ она даёт при $x = {x3}$?", f"Ең жақсы жуықтау түзуі ${pt(x1, m * x1 + b)}$ және ${pt(x2, m * x2 + b)}$ нүктелері арқылы өтеді. $x = {x3}$ болғанда $y$-тің болжамды мәні қандай?"), m * x3 + b, [m * x3, m * x3 + b + m, m * x2 + b + x3 - x2, -m * x3 + b], rf"$k = \frac{{{m * dx}}}{{{dx}}} = {m}$, $y = {m * x2 + b} + {pr(m)} \cdot {x3 - x2} = {m * x3 + b}$.")
@tpl("lbf_slope", 1)
def _(R):
    i, m, b = lbf(R); up = m > 0; a = dec(abs(m))
    t = [("It grows by about {a} for each increase of 1 in $x$.", "Растёт примерно на {a} при увеличении $x$ на 1.", "$x$ 1-ге артқанда шамамен {a} бірлікке өседі."), ("It falls by about {a} for each increase of 1 in $x$.", "Уменьшается примерно на {a} при увеличении $x$ на 1.", "$x$ 1-ге артқанда шамамен {a} бірлікке кемиді."), ("It equals {a} when $x = 0$.", "Равна {a} при $x = 0$.", "$x = 0$ болғанда {a} санына тең."), ("It falls to 0 when $x = {a}$.", "Становится равной 0 при $x = {a}$.", "$x = {a}$ болғанда 0-ге тең болады.")]
    g = lambda k: L(*[z.format(a=a) for z in t[k]]); k = 0 if up else 1
    return mc(L(f"The line $y = {dec(m)}x + {b}$ models {LBF[i][0]}. What does the number ${dec(m)}$ tell us about $y$?", f"Прямая $y = {dec(m)}x + {b}$ описывает {LBF[i][1]}. Что число ${dec(m)}$ говорит о величине $y$?", f"$y = {dec(m)}x + {b}$ түзуі {LBF[i][2]} сипаттайды. ${dec(m)}$ саны $y$ шамасы туралы не айтады?"), g(k), [g(1 - k), g(2), g(3)], L("The coefficient of $x$ is the change in $y$ when $x$ grows by 1. The number", "Коэффициент при $x$ это изменение $y$ при росте $x$ на 1. Число", "$x$-тің коэффициенті $x$ 1-ге артқандағы $y$-тің өзгерісін көрсетеді. Мына сан:") + f" {b} " + L("is the value at $x = 0$.", "это значение при $x = 0$.", "$x = 0$ болғандағы мән."))
@tpl("lin_or_exp", 2)
def _(R):
    exp_ = R.random() < 0.5; a = R.randint(3, 9); b = R.choice([2, 3]) if exp_ else R.randint(4, 15); up = R.random() < 0.6
    ys = [a * b ** i for i in range(4)] if exp_ else [a + 10 + b * i for i in range(4)]
    if not up: ys = ys[::-1]
    o = [L("Increasing linear", "Линейная возрастающая", "Өспелі сызықтық"), L("Decreasing linear", "Линейная убывающая", "Кемімелі сызықтық"), L("Increasing exponential", "Показательная возрастающая", "Өспелі көрсеткіштік"), L("Decreasing exponential", "Показательная убывающая", "Кемімелі көрсеткіштік")]; k = (2 if exp_ else 0) + (0 if up else 1)
    tab = "\n\n| $x$ | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|\n| $y$ | " + " | ".join(map(str, ys)) + " |\n\n"
    return mc(L("Which type of function best fits the data?" + tab, "Какая функция лучше всего описывает данные?" + tab, "Деректерді қай функция жақсы сипаттайды?" + tab), o[k], [x for i, x in enumerate(o) if i != k], (L("The ratio of neighbouring values is constant.", "Отношение соседних значений постоянно.", "Көрші мәндердің қатынасы тұрақты.") if exp_ else L("The difference between neighbouring values is constant.", "Разность соседних значений постоянна.", "Көрші мәндердің айырмасы тұрақты.")))

# ---- probability ----
COL = [("red", "красных", "қызыл", "красным"), ("blue", "синих", "көк", "синим"), ("green", "зелёных", "жасыл", "зелёным"), ("white", "белых", "ақ", "белым")]
@tpl("prob1", 1)
def _(R):
    a, b, c = R.randint(2, 12), R.randint(2, 12), R.randint(2, 12); n = a + b + c; C = R.sample(COL, 3); neg = R.random() < 0.5; r = F(n - a if neg else a, n)
    return mc(L(f"A box holds {a} {C[0][0]}, {b} {C[1][0]} and {c} {C[2][0]} balls. One ball is taken at random. What is the probability that it is {'not ' if neg else ''}{C[0][0]}?", f"В коробке {a} {C[0][1]}, {b} {C[1][1]} и {c} {C[2][1]} шаров. Наугад берут один. Какова вероятность, что он окажется {'не ' if neg else ''}{C[0][3]}?", f"Қорапта {a} {C[0][2]}, {b} {C[1][2]} және {c} {C[2][2]} шар бар. Кездейсоқ бір шар алынды. Оның {C[0][2]} {'емес болу' if neg else 'болу'} ықтималдығы қандай?"), r, [1 - r, F(a, b + c), F(1, 3) if not neg else F(2, 3), F(b, n)], rf"$\frac{{{n - a if neg else a}}}{{{n}}}$" + (f" $= {fr(r)}$." if r.denominator != n else "."))
@tpl("twoway", 2)
def _(R):
    a, b, c, e = [R.randint(8, 45) for _ in range(4)]; n = a + b + c + e; row = R.random() < 0.5
    tab = lambda g, h, x, y, t: f"\n\n| | {x} | {y} | {t} |\n|---|---|---|---|\n| {g} | {a} | {b} | {a + b} |\n| {h} | {c} | {e} | {c + e} |\n| {t} | {a + c} | {b + e} | {n} |\n\n"
    r = F(a, a + b) if row else F(a, n)
    if r.denominator > 90: return None
    q = (("If a student from grade 10 is chosen at random, what is the probability that the student plays sports?", "Наугад выбрали ученика 10 класса. Какова вероятность, что он занимается спортом?", "10-сыныптан кездейсоқ бір оқушы таңдалды. Оның спортпен айналысу ықтималдығы қандай?") if row else ("If one of these students is chosen at random, what is the probability that the student is in grade 10 and plays sports?", "Наугад выбрали одного из этих учеников. Какова вероятность, что он учится в 10 классе и занимается спортом?", "Осы оқушылардың бірі кездейсоқ таңдалды. Оның 10-сыныпта оқып, спортпен айналысу ықтималдығы қандай?"))
    return mc(L("The table shows students in two grades." + tab("Grade 10", "Grade 11", "Sports", "No sports", "Total") + q[0], "В таблице ученики двух классов." + tab("10 класс", "11 класс", "Спорт", "Без спорта", "Всего") + q[1], "Кестеде екі сынып оқушылары берілген." + tab("10-сынып", "11-сынып", "Спорт", "Спортсыз", "Барлығы") + q[2]),
        r, [F(a, n) if row else F(a, a + b), F(a, a + c), F(a + b, n), F(a + c, n)], (L("Look only at the row for grade 10", "Смотрим только на строку 10 класса", "Тек 10-сынып жолына қараймыз") if row else L("Divide by the total number of students", "Делим на общее число учеников", "Барлық оқушылар санына бөлеміз")) + rf": $\frac{{{a}}}{{{a + b if row else n}}}$" + (f" $= {fr(r)}$." if r.denominator != (a + b if row else n) else "."))
@tpl("dice", 2)
def _(R):
    k = R.randint(2, 12); mode = R.choice(["sum", "ge", "prod"])
    if mode == "sum": cnt = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == k); w = (f"the sum is {k}", f"сумма очков равна {k}", f"ұпайлар қосындысы {k} болу")
    elif mode == "ge": cnt = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j >= k); w = (f"the sum is at least {k}", f"сумма очков не меньше {k}", f"ұпайлар қосындысы {k} санынан кем болмау")
    else: k = R.choice([4, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30]); cnt = sum(1 for i in range(1, 7) for j in range(1, 7) if i * j == k); w = (f"the product is {k}", f"произведение очков равно {k}", f"ұпайлар көбейтіндісі {k} болу")
    if cnt in (0, 36): return None
    r = F(cnt, 36)
    return mc(L(f"Two fair dice are rolled. What is the probability that {w[0]}?", f"Бросают две игральные кости. Какова вероятность, что {w[1]}?", f"Екі ойын сүйегі лақтырылды. {w[2][0].upper() + w[2][1:]} ықтималдығы қандай?"), r, [F(cnt, 12), F(cnt + 1, 36), F(1, 6) if r != F(1, 6) else F(1, 12), F(max(1, cnt - 1), 36), F(cnt, 21)], L("There are 36 equally likely outcomes, and", "Всего 36 равновозможных исходов, подходят", "Барлығы 36 тең мүмкіндікті нәтиже бар, қолайлысы:") + f" {cnt}" + L(" of them fit", "", "") + rf": $\frac{{{cnt}}}{{36}}" + (f" = {fr(r)}$." if r.denominator != 36 else "$."))
@tpl("noreplace", 3)
def _(R):
    a, b = R.randint(3, 9), R.randint(3, 9); n = a + b; r = F(a * (a - 1), n * (n - 1))
    return mc(L(f"A bag holds {a} red and {b} blue balls. Two balls are taken at random without putting the first one back. What is the probability that both are red?", f"В мешке {a} красных и {b} синих шаров. Наугад вынимают два шара без возвращения. Какова вероятность, что оба красные?", f"Қапта {a} қызыл және {b} көк шар бар. Қайтармай кездейсоқ екі шар алынды. Екеуінің де қызыл болу ықтималдығы қандай?"), r, [F(a * a, n * n), F(a, n), F(2 * a, n * (n - 1)), F(a - 1, n - 1)], rf"$\frac{{{a}}}{{{n}}} \cdot \frac{{{a - 1}}}{{{n - 1}}} = {fr(r)}$. " + L("After the first ball there is one red ball fewer.", "После первого шара красных стало на один меньше.", "Бірінші шардан кейін қызыл шар біреуге азайды."))
@tpl("indep", 2)
def _(R):
    p, q = F(R.randint(1, 9), 10), F(R.randint(1, 9), 10); m = R.choice(["both", "none", "one"]); r = {"both": p * q, "none": (1 - p) * (1 - q), "one": 1 - (1 - p) * (1 - q)}[m]
    w = {"both": ("both hit the target", "оба попадут", "екеуінің де тигізу"), "none": ("both miss", "оба промахнутся", "екеуінің де тигізе алмау"), "one": ("at least one hits", "попадёт хотя бы один", "кемінде біреуінің тигізу")}[m]
    ex = {"both": rf"${dec(p)} \cdot {dec(q)} = {dec(r)}$.", "none": rf"${dec(1 - p)} \cdot {dec(1 - q)} = {dec(r)}$.", "one": rf"$1 - {dec(1 - p)} \cdot {dec(1 - q)} = {dec(r)}$."}[m]
    return mc(L(f"Two archers shoot once each. They hit the target with probabilities {dec(p)} and {dec(q)}, independently. What is the probability that {w[0]}?", f"Два лучника стреляют по одному разу и попадают с вероятностями {dec(p)} и {dec(q)} независимо друг от друга. Какова вероятность, что {w[1]}?", f"Екі садақшы бір-бірден атады және нысанаға {dec(p)} және {dec(q)} ықтималдықпен бір-біріне тәуелсіз тигізеді. {w[2].capitalize()} ықтималдығы қандай?"), float(r), [float(p * q) if m != "both" else float(F(p + q, 2)), float((1 - p) * (1 - q)) if m != "none" else float(1 - p * q), float(1 - (1 - p) * (1 - q)) if m != "one" else float(min(p + q, F(1))), float(p * (1 - q))], L("For independent events the probabilities multiply", "Вероятности независимых событий перемножаются", "Тәуелсіз оқиғалардың ықтималдықтары көбейтіледі") + ": " + ex, pos=1)
@tpl("orprob", 2)
def _(R):
    n = R.choice([20, 24, 30, 36, 40, 50]); a, b = R.sample([2, 3, 4, 5, 6], 2); c = sum(1 for i in range(1, n + 1) if i % a == 0 or i % b == 0); r = F(c, n); x, y = n // a, n // b; z = x + y - c
    if z == 0: return None
    return mc(L(f"A card is drawn at random from cards numbered 1 to {n}. What is the probability that the number is divisible by {a} or by {b}?", f"Из карточек с числами от 1 до {n} наугад берут одну. Какова вероятность, что число делится на {a} или на {b}?", f"Карточкаларға 1-ден бастап {n} санына дейінгі сандар жазылған. Кездейсоқ бір карточка алынды. Сан {a} немесе {b} санына бөліну ықтималдығы қандай?"), r, [F(x + y, n), F(z, n), F(max(x, y), n), F(c + 1, n)], f"${x} + {y} - {z} = {c}$. " + L("Numbers divisible by both are counted once", "Числа, которые делятся на оба, считаем один раз", "Екеуіне де бөлінетін сандарды бір рет санаймыз") + rf": $\frac{{{c}}}{{{n}}}" + (f" = {fr(r)}$." if r.denominator != n else "$."))
@tpl("relfreq", 1)
def _(R):
    n = R.choice([50, 80, 100, 120, 150, 200]); p = R.randint(2, 18) * 5; k = F(n * p, 100); N = R.choice([400, 500, 600, 1000, 1500, 2000]); r = F(N * p, 100)
    if k.denominator > 1 or r.denominator > 1: return None
    return mc(L(f"In a random sample of {n} lamps, {k} worked for more than a year. About how many of {N} such lamps can be expected to work for more than a year?", f"В случайной выборке из {n} ламп {k} проработали больше года. Сколько примерно из {N} таких ламп проработают больше года?", f"Кездейсоқ алынған {n} шамның ішінде бір жылдан көп жұмыс істегені {k} болды. Осындай {N} шамның шамамен нешеуі бір жылдан көп жұмыс істейді?"), r, [N - r, k * (N // n) + n, N - n, F(N, 2)], rf"$\frac{{{k}}}{{{n}}} \cdot {N} = {r}$.", pos=1)

# ---- combinatorics ----
@tpl("comb", 1)
def _(R):
    n = R.randint(5, 12); k = R.randint(2, 4); r = comb(n, k)
    return mc(L(f"In how many ways can {k} students be chosen from {n} for a team?", f"Сколькими способами можно выбрать {k} учеников из {n} в команду?", f"{n} оқушыдан командаға {k} оқушыны неше тәсілмен таңдауға болады?"), r, [perm(n, k), n * k, n ** k if n ** k < 9000 else r + n, comb(n, k - 1)], L("The order does not matter", "Порядок не важен", "Реті маңызды емес") + rf": $C_{{{n}}}^{{{k}}} = \frac{{{n}!}}{{{k}! \cdot {n - k}!}} = {r}$.", pos=1)
@tpl("perm", 1)
def _(R):
    n = R.randint(5, 24); r = perm(n, 3)
    return mc(L(f"{n} runners take part in a race. In how many ways can first, second and third place be taken?", f"В забеге участвуют {n} спортсменов. Сколькими способами могут распределиться первое, второе и третье места?", f"Жарысқа {n} спортшы қатысады. Бірінші, екінші және үшінші орын неше тәсілмен бөлінуі мүмкін?"), r, [comb(n, 3), n * 3, n ** 3, perm(n, 2)], L("The order matters", "Порядок важен", "Реті маңызды") + rf": ${n} \cdot {n - 1} \cdot {n - 2} = {r}$.", pos=1)
@tpl("arrange", 2)
def _(R):
    n = R.randint(4, 7); m = R.random() < 0.5; r = 2 * factorial(n - 1) if m else factorial(n) - 2 * factorial(n - 1)
    return mc(L(f"{n} friends, including Ali and Bota, stand in a row. In how many ways can they stand so that Ali and Bota are {'next to each other' if m else 'not next to each other'}?", f"{n} друзей, среди них Али и Бота, становятся в ряд. Сколькими способами они могут встать так, чтобы Али и Бота {'стояли рядом' if m else 'не стояли рядом'}?", f"{n} дос, олардың ішінде Әли мен Бота, бір қатарға тұрады. Әли мен Бота {'қатар тұратындай' if m else 'қатар тұрмайтындай'} неше тәсіл бар?"), r, [factorial(n), factorial(n - 1), factorial(n) - 2 * factorial(n - 1) if m else 2 * factorial(n - 1), factorial(n) // 2], L("Count the pair as one person", "Считаем пару одним человеком", "Жұпты бір адам деп санаймыз") + rf": $2 \cdot {n - 1}! = {2 * factorial(n - 1)}$." + ("" if m else f" ${n}! - {2 * factorial(n - 1)} = {r}$."), pos=1)
@tpl("digits", 2)
def _(R):
    ds = sorted(R.sample(range(1, 10), R.randint(4, 6))); k = R.choice([2, 3]); ev = sum(1 for x in ds if x % 2 == 0); par = R.random() < 0.5; n = len(ds)
    if par and ev in (0, n): return None
    r = ev * perm(n - 1, k - 1) if par else perm(n, k)
    w = ["two-digit", "three-digit"][k - 2], ["двузначных", "трёхзначных"][k - 2], ["екі таңбалы", "үш таңбалы"][k - 2]
    return mc(L(f"How many {'even ' if par else ''}{w[0]} numbers can be made from the digits {lst(ds)} if no digit is repeated?", f"Сколько {'чётных ' if par else ''}{w[1]} чисел можно составить из цифр {lst(ds)}, если цифры не повторяются?", f"{lst(ds)} цифрларынан қайталамай неше {w[2]} {'жұп ' if par else ''}сан құрауға болады?"), r, [n ** k, comb(n, k), ev * n ** (k - 1) if par else n * k, perm(n, k) if par else r + n], (L("The last digit is even", "Последняя цифра чётная", "Соңғы цифр жұп") + rf": {ev} " + L("choices", "вариантов", "нұсқа") + rf". ${ev} \cdot {' \cdot '.join(str(n - 1 - i) for i in range(k - 1))} = {r}$." if par else rf"${' \cdot '.join(str(n - i) for i in range(k))} = {r}$."), pos=1)
@tpl("combtwo", 2)
def _(R):
    a, b = R.randint(4, 8), R.randint(4, 8); p, q = R.randint(1, 3), R.randint(1, 3); r = comb(a, p) * comb(b, q)
    return mc(L(f"A team needs {p} of {a} physicists and {q} of {b} biologists. In how many ways can the team be chosen?", f"В команду нужно взять {p} из {a} физиков и {q} из {b} биологов. Сколькими способами можно составить команду?", f"Командаға {a} физиктен {p}, {b} биологтан {q} адам алу керек. Команданы неше тәсілмен құруға болады?"), r, [comb(a, p) + comb(b, q), comb(a + b, p + q), perm(a, p) * perm(b, q), a * p * b * q], rf"$C_{{{a}}}^{{{p}}} \cdot C_{{{b}}}^{{{q}}} = {comb(a, p)} \cdot {comb(b, q)} = {r}$.", pos=1)
@tpl("combprob", 3)
def _(R):
    a, b = R.randint(3, 7), R.randint(3, 7); k = R.choice([2, 3]); i = R.randint(1, k - 1) if k > 1 else 1; n = a + b; r = F(comb(a, i) * comb(b, k - i), comb(n, k))
    return mc(L(f"{k} people are chosen at random from {a} boys and {b} girls. What is the probability that exactly {i} of them {'is a boy' if i == 1 else 'are boys'}?", f"Из {a} мальчиков и {b} девочек наугад выбирают {k} человек. Какова вероятность, что среди них ровно {i} {'мальчик' if i == 1 else 'мальчика'}?", f"{a} ұл мен {b} қыздан кездейсоқ {k} адам таңдалды. Олардың ішінде дәл {i} ұл болу ықтималдығы қандай?"), r, [1 - r, F(comb(a, i), comb(n, k)), F(a, n), F(i, k)], rf"$\frac{{C_{{{a}}}^{{{i}}} \cdot C_{{{b}}}^{{{k - i}}}}}{{C_{{{n}}}^{{{k}}}}} = \frac{{{comb(a, i) * comb(b, k - i)}}}{{{comb(n, k)}}}" + (f" = {fr(r)}$." if r.denominator != comb(n, k) else "$."))
@tpl("binom", 3)
def _(R):
    n = R.choice([3, 4, 5]); k = R.randint(1, n - 1); p = R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4)]); r = comb(n, k) * p ** k * (1 - p) ** (n - k)
    return mc(L(f"A player scores each penalty with probability ${fr(p)}$, independently of the others. What is the probability of exactly {k} goals in {n} attempts?", f"Игрок забивает каждый пенальти с вероятностью ${fr(p)}$ независимо от остальных. Какова вероятность ровно {k} голов в {n} попытках?", f"Ойыншы әр пенальтиді басқаларынан тәуелсіз ${fr(p)}$ ықтималдықпен соғады. {n} әрекетте дәл {k} гол соғу ықтималдығы қандай?"), r, [p ** k * (1 - p) ** (n - k), p ** k, comb(n, k) * (1 - p) ** k * p ** (n - k), F(k, n)], rf"$C_{{{n}}}^{{{k}}} \cdot \left({fr(p)}\right)^{k} \cdot \left({fr(1 - p)}\right)^{n - k} = {fr(r)}$.")

# ---- samples, normal ----
TOPICS = [("support a new park", "поддерживают новый парк", "жаңа саябақты қолдайды"), ("read every day", "читают каждый день", "күн сайын кітап оқиды"), ("go to work by bus", "ездят на работу на автобусе", "жұмысқа автобуспен барады"), ("speak three languages", "говорят на трёх языках", "үш тілде сөйлейді")]
@tpl("moe", 1)
def _(R):
    p = R.randint(25, 75); m = R.randint(2, 6); n = R.choice([300, 400, 500, 600, 800, 1000]); x = R.choice(TOPICS); i = lambda a, b: L(f"between {a}% and {b}%", f"от {a}% до {b}%", f"{a}% мен {b}% аралығында")
    return mc(L(f"In a random sample of {n} adults in a city, {p}% {x[0]}, with a margin of error of {m} percentage points. Which range is a plausible value for all adults in the city?", f"Из {n} случайно выбранных взрослых жителей города {p}% {x[1]}; погрешность {m} процентных пунктов. В каких пределах, скорее всего, лежит доля среди всех взрослых города?", f"Қаланың кездейсоқ таңдалған {n} ересек тұрғынының {p}%-ы {x[2]}, қателік шегі {m} пайыздық пункт. Қаланың барлық ересектері арасындағы үлес қай аралықта болуы ықтимал?"), i(p - m, p + m), [i(p, p + m), i(p - m, p), i(p - 2 * m, p + 2 * m), i(100 - p - m, 100 - p + m)], f"${p} - {m} = {p - m}$, ${p} + {m} = {p + m}$.")
@tpl("moe_count", 3)
def _(R):
    p = R.choice([20, 25, 30, 35, 40, 45, 55, 60, 65]); m = R.choice([2, 3, 4, 5]); N = R.choice([2000, 4000, 5000, 8000, 10000, 20000]); lo, hi = N * (p - m) // 100, N * (p + m) // 100; i = lambda a, b: L(f"between {a} and {b}", f"от {a} до {b}", f"{a} мен {b} аралығында")
    return mc(L(f"A random sample from a town of {N} people suggests that {p}% of them have a library card, with a margin of error of {m} percentage points. Which is a plausible number of people with a library card?", f"По случайной выборке в городе с {N} жителями читательский билет есть у {p}%, погрешность {m} процентных пунктов. Сколько человек, скорее всего, имеют билет?", f"{N} тұрғыны бар қаладағы кездейсоқ іріктеу бойынша тұрғындардың {p}%-ында оқырман билеті бар, қателік шегі {m} пайыздық пункт. Билеті бар адамдар саны қай аралықта болуы ықтимал?"), i(lo, hi), [i(N * p // 100, hi), i(lo - N * m // 100, hi + N * m // 100), i(N * p // 100 - m, N * p // 100 + m), i(N * m // 100, lo)], rf"${dec(F(p - m, 100))} \cdot {N} = {lo}$, ${dec(F(p + m, 100))} \cdot {N} = {hi}$.")
@tpl("moe_size", 1)
def _(R):
    a = R.choice([100, 150, 200, 250, 300]); k = R.choice([3, 4, 5, 6, 8]); x = R.choice(TOPICS)
    return mc(L(f"A poll asks {a} random residents whether they {x[0]}. A second poll is done in the same way with {a * k} residents. What is most likely true?", f"Опросили {a} случайных жителей, чтобы узнать, сколько процентов жителей {x[1]}. Второй такой же опрос охватил {a * k} жителей. Что скорее всего верно?", f"Тұрғындардың қандай бөлігі {x[2]} екенін білу үшін кездейсоқ {a} тұрғыннан сұрады. Дәл осындай екінші сауалнамаға {a * k} тұрғын қатысты. Қайсысы дұрыс болуы ықтимал?"), L("The second poll has a smaller margin of error.", "У второго опроса погрешность меньше.", "Екінші сауалнаманың қателік шегі кішірек."), [L("The second poll has a larger margin of error.", "У второго опроса погрешность больше.", "Екінші сауалнаманың қателік шегі үлкенірек."), L("Both polls have the same margin of error.", "Погрешности одинаковы.", "Екеуінің қателік шегі бірдей."), L("The first poll must give a higher percentage.", "Первый опрос обязательно даст больший процент.", "Бірінші сауалнама міндетті түрде жоғары пайыз береді.")],
        L("With random sampling, a larger sample gives a more exact estimate.", "При случайной выборке большее число людей даёт более точную оценку.", "Кездейсоқ іріктеуде адам саны көп болса, баға дәлірек болады."))
@tpl("generalize", 2)
def _(R):
    n = R.choice([60, 80, 120, 150, 200, 250]); pl = R.choice([("School No. 5", "школы № 5", "№ 5 мектептің", "the city", "всего города", "бүкіл қаланың"), ("one university", "одного университета", "бір университеттің", "the country", "всей страны", "бүкіл елдің"), ("a language center", "языкового центра", "тіл орталығының", "the region", "всей области", "бүкіл облыстың")])
    q = R.choice([("sleep less than 7 hours", "спят меньше 7 часов", "7 сағаттан аз ұйықтайды"), ("prefer printed books", "предпочитают бумажные книги", "қағаз кітапты ұнатады"), ("drink tea every day", "пьют чай каждый день", "күн сайын шай ішеді"), ("do sports at least twice a week", "занимаются спортом хотя бы дважды в неделю", "аптасына кемінде екі рет спортпен айналысады")])
    return mc(L(f"{n} students are chosen at random from all students of {pl[0]}, and they are asked whether they {q[0]}. To which largest group can the result be applied?", f"Из всех учеников {pl[1]} случайно выбрали {n} человек и узнали, сколько процентов из них {q[1]}. На какую самую большую группу можно распространить результат?", f"{pl[2][0].upper() + pl[2][1:]} барлық оқушысынан кездейсоқ {n} адам таңдалып, олардың қандай бөлігі {q[2]} екені анықталды. Нәтижені қай ең үлкен топқа қолдануға болады?"), L(f"All students of {pl[0]}", f"Все ученики {pl[1]}", f"{pl[2][0].upper() + pl[2][1:]} барлық оқушысы"), [L(f"Only the {n} students who were asked", f"Только {n} опрошенных", f"Тек сұралған {n} оқушы"), L(f"All students of {pl[3]}", f"Все ученики {pl[4]}", f"{pl[5][0].upper() + pl[5][1:]} барлық оқушысы"), L(f"All people of {pl[3]}", f"Все жители {pl[4]}", f"{pl[5][0].upper() + pl[5][1:]} барлық тұрғыны")],
        L("A random sample represents the group it was taken from, and no larger group.", "Случайная выборка представляет ту группу, из которой её взяли, и не больше.", "Кездейсоқ іріктеу тек өзі алынған топты ғана сипаттайды."))
@tpl("causal", 2)
def _(R):
    n = R.choice([60, 80, 100, 120, 200]); rnd = R.random() < 0.5; x = R.choice([("drinking green tea", "зелёный чай", "жасыл шай", "sleep", "сон", "ұйқыны"), ("a short walk", "короткая прогулка", "қысқа серуен", "memory", "память", "есте сақтауды"), ("a new app", "новое приложение", "жаңа қосымша", "typing speed", "скорость печати", "теру жылдамдығын"), ("morning exercise", "утренняя зарядка", "таңғы жаттығу", "attention", "внимание", "зейінді")])
    w = L(f"{n} volunteers were {'assigned at random to two groups' if rnd else 'free to choose one of two groups'}: with {x[0]} and without it. The first group showed better {x[3]}. Which conclusion is appropriate?", f"{n} добровольцев {'случайно разделили на две группы' if rnd else 'сами выбрали одну из двух групп'}: где есть {x[1]} и где этого нет. В первой группе показатель «{x[4]}» оказался лучше. Какой вывод уместен?", f"{n} ерікті {'кездейсоқ екі топқа бөлінді' if rnd else 'екі топтың бірін өзі таңдады'}: {x[2]} бар топ және жоқ топ. Бірінші топта {x[5].rstrip('ын').rstrip('ді')} көрсеткіші жақсырақ болды. Қандай қорытынды орынды?")
    w = L(w.v[0], w.v[1], f"{n} ерікті {'кездейсоқ екі топқа бөлінді' if rnd else 'екі топтың бірін өзі таңдады'}: {x[2]} бар топ және ол жоқ топ. Бірінші топтың нәтижесі жақсырақ болды. Қандай қорытынды орынды?")
    a = L("The difference was probably caused by the thing being tested.", "Разницу, вероятно, вызвало то, что проверяли.", "Айырмашылыққа сыналған нәрсе себеп болуы ықтимал."); b = L("There is an association, but the cause is not shown.", "Связь есть, но причина не доказана.", "Байланыс бар, бірақ себебі дәлелденген жоқ.")
    return mc(w, a if rnd else b, [b if rnd else a, L("There is no association at all.", "Связи нет совсем.", "Ешқандай байланыс жоқ."), L("The same result is certain for every person in the world.", "Такой же результат будет у каждого человека на Земле.", "Дәл осындай нәтиже жер бетіндегі әр адамда болады.")],
        L("Random assignment makes the groups alike, so a difference can be explained by the treatment.", "Случайное распределение делает группы похожими, поэтому разницу можно объяснить воздействием.", "Кездейсоқ бөлу топтарды ұқсас етеді, сондықтан айырмашылықты әсермен түсіндіруге болады.") if rnd else L("People who choose a group themselves may differ in other ways, so the cause is unknown.", "Люди, которые сами выбрали группу, могут отличаться и в другом, поэтому причина неизвестна.", "Топты өзі таңдаған адамдар басқа жағынан да ерекшеленуі мүмкін, сондықтан себебі белгісіз."))
@tpl("normal", 1)
def _(R):
    mu, s = R.randint(8, 30) * 5, R.randint(2, 12); k = R.choice([1, 2, 3]); p = {1: F(6827, 100), 2: F(9545, 100), 3: F(9973, 100)}[k]; t = lambda v: f"{dec(v, 2)}%"
    half = R.random() < 0.5; v = p / 2 if half else p
    return mc(L(f"$X$ has a normal distribution with mean {mu} and standard deviation {s}. About what percent of the values lie between {mu if half else mu - k * s} and {mu + k * s}?", f"Величина $X$ распределена нормально, среднее {mu}, стандартное отклонение {s}. Какой примерно процент значений лежит между {mu if half else mu - k * s} и {mu + k * s}?", f"$X$ шамасы қалыпты үлестірілген, ортасы {mu}, стандартты ауытқуы {s}. Мәндердің шамамен неше пайызы {mu if half else mu - k * s} мен {mu + k * s} аралығында жатыр?"), t(v), [t(F(6827, 100) / (2 if half else 1)) if k != 1 else t(F(9545, 100) / (2 if half else 1)), t(F(9973, 100) / (2 if half else 1)) if k != 3 else t(F(9545, 100) / (2 if half else 1)), t(p / 2 if not half else p), t(100 - p)], L(f"The bounds are {k} standard deviation{'s' if k > 1 else ''} from the mean. Within that distance on both sides lie about {dec(p, 2)}%.", f"Границы отстоят от среднего на {k} стандартных отклонения. В пределах этого расстояния с обеих сторон лежит около {dec(p, 2)}% значений.", f"Шекаралар ортадан {k} стандартты ауытқу қашықтықта. Екі жаққа осы қашықтықта мәндердің шамамен {dec(p, 2)}%-ы жатыр."))
@tpl("normsym", 2)
def _(R):
    mu = R.randint(2, 40); a = R.randint(1, 12); p = F(R.randint(5, 45), 100); m = R.choice(["in", "right", "half"]); r = {"in": 1 - 2 * p, "right": 1 - p, "half": F(1, 2) - p}[m]
    q = {"in": rf"P({mu - a} < X < {mu + a})", "right": f"P(X > {mu - a})", "half": f"P({mu - a} < X < {mu})"}[m]
    return mc(L(f"$X$ is normally distributed with mean {mu}, and $P(X < {mu - a}) = {dec(p)}$. What is ${q}$?", f"$X$ распределена нормально со средним {mu}, и $P(X < {mu - a}) = {dec(p)}$. Найдите ${q}$.", f"$X$ қалыпты үлестірілген, ортасы {mu} және $P(X < {mu - a}) = {dec(p)}$. ${q}$ мәнін табыңыз."), float(r), [float(1 - p) if m != "right" else float(p), float(2 * p), float(F(1, 2) - p) if m != "half" else float(1 - 2 * p), float(1 - 2 * p) if m != "in" else float(F(1, 2) + p)], L("The curve is symmetric about the mean", "Кривая симметрична относительно среднего", "Қисық ортаға қатысты симметриялы") + f": $P(X > {mu + a}) = {dec(p)}$, ${q} = {dec(r)}$.")
@tpl("zscore", 2)
def _(R):
    mu, s = R.randint(10, 60) * 2, R.choice([2, 4, 5, 8, 10]); z = F(R.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6]), 2); x = mu + z * s
    return mc(L(f"A test has mean {mu} and standard deviation {s}. What is the z-score of a result of {dec(x)}?", f"Среднее теста {mu}, стандартное отклонение {s}. Найдите z-оценку результата {dec(x)}.", f"Тесттің ортасы {mu}, стандартты ауытқуы {s}. {dec(x)} нәтижесінің z-бағасын табыңыз."), float(z), [float(-z), float(x - mu), float(z + 1), round(float(x) / s, 2)], rf"$z = \frac{{x - \mu}}{{\sigma}} = \frac{{{dec(x)} - {mu}}}{{{s}}} = {dec(z)}$.")
@tpl("normcmp", 3)
def _(R):
    m1, s1, m2, s2 = R.randint(60, 75), R.choice([4, 5, 8]), R.randint(55, 72), R.choice([6, 10, 12]); z1, z2 = R.choice([(F(3, 2), 1), (1, 2), (2, F(3, 2)), (F(1, 2), F(5, 4)), (F(5, 4), F(1, 2)), (F(1, 2), F(3, 2))]); x1, x2 = m1 + z1 * s1, m2 + z2 * s2
    if F(x1).denominator > 1 or F(x2).denominator > 1: return None
    w = 0 if z1 > z2 else 1; n = (("math", "математике", "математикадан"), ("history", "истории", "тарихтан"))
    t = lambda i, c: L(f"The {n[i][0]} result, because its z-score is higher", f"Результат по {n[i][1]}: его z-оценка выше", f"{n[i][2].capitalize()} алған нәтиже: оның z-бағасы жоғары") if c else L(f"The {n[i][0]} result, because the score is further from the mean in points", f"Результат по {n[i][1]}: он дальше от среднего в баллах", f"{n[i][2].capitalize()} алған нәтиже: ол ортадан балл бойынша алысырақ")
    return mc(L(f"Zere scored {x1} in math (class mean {m1}, standard deviation {s1}) and {x2} in history (class mean {m2}, standard deviation {s2}). Which result is better relative to the class?", f"Зере получила {x1} по математике (среднее класса {m1}, стандартное отклонение {s1}) и {x2} по истории (среднее {m2}, отклонение {s2}). Какой результат лучше относительно класса?", f"Зере математикадан {x1} (сынып ортасы {m1}, стандартты ауытқу {s1}), тарихтан {x2} (ортасы {m2}, ауытқуы {s2}) балл алды. Сыныппен салыстырғанда қай нәтиже жақсырақ?"), t(w, 1), [t(1 - w, 1), t(1 - w, 0), L("They are equally good", "Они одинаковы", "Олар бірдей")], rf"$z_1 = \frac{{{x1} - {m1}}}{{{s1}}} = {dec(F(z1))}$, $z_2 = \frac{{{x2} - {m2}}}{{{s2}}} = {dec(F(z2))}$.")
