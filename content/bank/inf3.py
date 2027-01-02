"""ЕНТ Informatics, unit 3: Python. Every output is the real output of the program."""
from .inf import *
import keyword

NMS = ["Aida", "Timur", "Asel", "Nur", "Dana", "Marat"]
WD = "algoritm informatika kompyuter almaty dombyra shanyrak baiterek kitaphana matematika programma python ekran sputnik almas aspan karlygash samruk besbarmak zhurek teniz".split()
ev_ = lambda s, **k: run_py("\n".join([f"{a} = {b!r}" for a, b in k.items()] + [f"print({s})"]))
OPS = E("`//` это целая часть от деления, `%` это остаток, `**` это степень.", "`//` бүтін бөлік, `%` қалдық, `**` дәреже.")

# ---- 3.1 basics and conditions ----
@tpl("ka_div", 1)
def _(R):
    a, b = R.randint(20, 99), R.choice([3, 4, 5, 6, 7, 8, 9, 10]); k = R.choice([0, 1, 2]); c = ["print(a // b, a % b)", "print(a % b)", "print(a // b + a % b)"][k]
    if a % b == 0: return None
    return prog(R, f"a = {a}\nb = {b}\n{c}", E(rf"${a} = {b} \cdot {a // b} + {a % b}$: целая часть {a // b}, остаток {a % b}.", rf"${a} = {b} \cdot {a // b} + {a % b}$: бүтін бөлігі {a // b}, қалдығы {a % b}."), [("a // b", "a % b") if k != 1 else ("a % b", "a // b"), ("a % b", "b % a")] + ([("a // b", "a / b")] if k == 0 else []), wrong=[f"{a % b} {a // b}", f"{a // b + 1} {a % b}", f"{a // b} {b - a % b}"] if k == 0 else [b - a % b, a // b])
@tpl("ka_expr", 1)
def _(R):
    a, b, c, d_ = R.randint(2, 9), R.randint(2, 6), R.randint(2, 4), R.randint(2, 7); s = R.choice([f"{a} + {b} * {c}", f"{a} + {b} ** {c}", f"({a} + {b}) * {c} - {d_}", f"{a * 7} // {b} * {c}", f"{a * 5 + 3} % {b + 2} + {d_}", f"{a} * {b} ** 2 - {d_}", f"{a * 9} // {b + 1} % {c + 1}", f"2 ** {c} + {a * 4} // {b}", f"-{a} + {b} * {d_}", f"{a * 10 + b} // 10 + {a * 10 + b} % 10"])
    v = ev_(s); alt = []
    import re as _r
    t = _r.findall(r"\d+|\*\*|//|[-+*%()]", s); flat = t[0] if t[0].isdigit() else None
    if flat and "(" not in s:
        x = int(t[0])
        for o_, y in zip(t[1::2], t[2::2]): x = eval(f"({x}){o_}{y}")
        alt.append(x)
    alt += [eval(s.replace("//", "%", 1)) if "//" in s else None, eval(s.replace("**", "*", 1)) if "**" in s else None, eval(s.replace("%", "//", 1)) if "%" in s else None]
    w = near_(R, v, alt); return mc(E(f"Чему равно значение выражения `{s}` в Python?", f"Python тілінде `{s}` өрнегінің мәні неге тең?"), o(v), [o(x) for x in w[:3]], E("Сначала выполняется `**`, затем `*`, `//`, `%` слева направо, затем `+` и `-`. ", "Алдымен `**`, содан кейін `*`, `//`, `%` солдан оңға қарай, соңында `+` және `-` орындалады. ") + OPS) if len(w) >= 3 else None
@tpl("ka_str", 2)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); w = R.choice(["ab", "ha", "no", "xy", "la"]); m = R.choice([2, 3, 4])
    s, e, ws = R.choice([(f'"{a}" + "{b}"', E("Знак `+` склеивает строки.", "`+` белгісі жолдарды біріктіреді."), [a + b, f"{a} {b}", a * b]), (f'"{w}" * {m}', E("Умножение строки на число повторяет её.", "Жолды санға көбейту оны қайталайды."), [f"{w}{m}", w * (m - 1), w * (m + 1), " ".join([w] * m)]), (f'int("{a}") + {b}', E("`int` превращает строку в число.", "`int` жолды санға айналдырады."), [f"{a}{b}", a * b, a + b + 1]), (f'str({a}) * {m}', E("`str` превращает число в строку, а строка повторяется.", "`str` санды жолға айналдырады, ал жол қайталанады."), [a * m, f"{a} " * m, a + m]), (f'{a * b} / {b}', E("Знак `/` всегда даёт дробное число типа `float`.", "`/` белгісі әрдайым `float` типті бөлшек сан береді."), [a, f"{a},0", a * b]), (f'str({a}) + str({b}) + "{w}"', E("Все части это строки, они склеиваются.", "Барлық бөлігі жол, олар біріктіріледі."), [f"{a + b}{w}", f"{a} {b} {w}", f"{w}{a}{b}"]), (f'int("{a}{b}") // 10', E(f"Получается число {a}{b}, деление нацело на 10 отбрасывает последнюю цифру.", f"{a}{b} саны шығады, 10-ға бүтін бөлу соңғы цифрды алып тастайды."), [b, f"{a}.{b}", f"{a}{b}"]), (f'len("{w}" * {m}) + {a}', E(f"Длина строки равна {2 * m}.", f"Жолдың ұзындығы {2 * m}."), [m + a, 2 + a, 2 * m])])
    return prog(R, f"print({s})", e, wrong=ws)
@tpl("ka_swap", 1)
def _(R):
    a, b = R.sample(range(2, 20), 2); c = R.randint(2, 5); k = R.randrange(6)
    code = [f"a = {a}\nb = {b}\na = a + b\nb = a - b\nprint(a, b)", f"a = {a}\nb = {b}\na, b = b, a\na += {c}\nprint(a, b)", f"a = {a}\nb = a\na = a * {c}\nb = b + a\nprint(a, b)", f"a = {a}\nb = {b}\nc = a\na = b\nb = c\nprint(a, b)", f"x = {a}\ny = x + {b}\nx = y - x\nprint(x, y)", f"x = {a}\nx += {b}\nx *= {c}\nx -= {a}\nprint(x)"][k]; mut = [[("a = a + b\n", "")], [("a, b = b, a", "a, b = a, b")], [("b = b + a", "b = b + b")], [("b = c", "b = a")], [("x = y - x", "x = y")], [("x *= ", "x += ")]][k]
    fin = run_py(code); xs = fin.split(); return prog(R, code, E("Выполняйте команды по порядку и записывайте новые значения вместо старых: присваивание стирает прежнее значение.", "Командаларды ретімен орындап, ескі мәннің орнына жаңасын жазыңыз: меншіктеу бұрынғы мәнді өшіреді."), mut, wrong=([f"{xs[1]} {xs[0]}", f"{a} {b}", f"{int(xs[0]) + c} {xs[1]}", f"{xs[0]} {int(xs[1]) + c}"] if len(xs) > 1 else [(a + b) * c, a + b * c - a, a + b + c]))
@tpl("ka_input", 2)
def _(R):
    a, b = R.randint(2, 30), R.randint(2, 30); k = R.choice([0, 1, 2, 3]); code = ["a = input()\nb = input()\nprint(a + b)", "a = int(input())\nb = int(input())\nprint(a + b)", "a = input()\nb = int(input())\nprint(a * b)", "a = int(input())\nb = input()\nprint(a * 2, b * 2)"][k]
    if k == 2: b = R.choice([2, 3, 4])
    w = [[a + b, f"{a} {b}", a * b], [f"{a}{b}", a * b, f"{a} {b}"], [a * b, f"{a}{b}", a + b, str(a) * (b + 1)], [f"{2 * a} {2 * b}", f"{a}{a} {b}{b}", f"{a}{a} {2 * b}"]][k]
    return prog(R, code, E("`input()` возвращает строку. Строки складываются и повторяются как текст, а `int(input())` даёт число.", "`input()` жол қайтарады. Жолдар мәтін ретінде біріктіріледі және қайталанады, ал `int(input())` сан береді."), inp=f"{a}\n{b}", wrong=w)
@tpl("ka_if", 1)
def _(R):
    x = R.randint(1, 40); p, q = sorted(R.sample(range(5, 35), 2)); k = R.choice([0, 1, 2]); c1, c2 = R.randint(2, 9), R.randint(2, 9)
    if q - p < 3: return None
    code = [f"x = {x}\nif x > {q}:\n    print(x - {q})\nelif x > {p}:\n    print(x + {c1})\nelse:\n    print(x * 2)", f"x = {x}\nif x % 2 == 0:\n    x = x // 2\nelse:\n    x = x * 3 + 1\nif x > {p}:\n    x = x - {c1}\nprint(x)", f"x = {x}\ny = {p}\nif x > y:\n    x = x - y\nif x < y:\n    x = x + {c2}\nprint(x)"][k]
    w = [[abs(x - q), x + c1, x * 2], [x // 2, x * 3 + 1, x - c1, x], [x, x - p, x + c2, x - p + c2]][k]
    return prog(R, code, [E(f"Проверки идут сверху вниз, выполняется только первая подходящая ветка: `x = {x}`.", f"Тексеру жоғарыдан төмен жүреді, тек бірінші сәйкес тармақ орындалады: `x = {x}`."), E(f"Сначала выполняется первая проверка и меняет `x`, потом вторая проверяет уже новое значение.", f"Алдымен бірінші тексеру орындалып, `x` өзгереді, содан кейін екіншісі жаңа мәнді тексереді."), E("Это две отдельные проверки. Вторая смотрит на значение `x`, которое получилось после первой.", "Бұл екі бөлек тексеру. Екіншісі `x`-тің біріншіден кейінгі мәнін қарайды.")][k], wrong=w)
@tpl("ka_ifrev", 2)
def _(R):
    p, q = sorted(R.sample(range(10, 60), 2)); ds = R.choice([("A", "B", "C"), ("low", "mid", "high"), ("red", "yellow", "green")])
    if q - p < 6: return None
    i = R.choice([0, 1, 2]); z = [list(range(max(0, p - 8), p)), list(range(p, q)), list(range(q, q + 9))]; r = R.choice([z[i][0], z[i][-1], R.choice(z[i])]); oth = [x for j in range(3) if j != i for x in z[j]]; near = [x for x in (p - 1, p, q - 1, q) if x in oth]; w = R.sample(near, min(2, len(near))); w += R.sample([x for x in oth if x not in w], 3 - len(w))
    return mc(E(f"При каком значении `x` программа выведет `{ds[i]}`?", f"`x`-тің қай мәнінде программа `{ds[i]}` шығарады?") + "\n\n" + P(f'if x < {p}:\n    print("{ds[0]}")\nelif x < {q}:\n    print("{ds[1]}")\nelse:\n    print("{ds[2]}")'), o(r), [o(x) for x in w], E(f"`{ds[0]}` при `x < {p}`, `{ds[1]}` от {p} до {q - 1}, `{ds[2]}` от {q} и больше.", f"`{ds[0]}`: `x < {p}`, `{ds[1]}`: {p}-ден {q - 1}-ге дейін, `{ds[2]}`: {q} және одан үлкен.".replace(f"{p}-ден {q - 1}-ге дейін", f"{p} мен {q - 1} аралығында")))
CND = [("x принадлежит отрезку от {a} до {b} включительно", "x саны {a} мен {b} аралығында (шеттерін қоса) жатады", "{a} <= x <= {b}", ["x >= {a} or x <= {b}", "{a} < x < {b}", "x > {a} and x <= {b}", "x <= {a} and x >= {b}"]), ("x чётное и больше {a}", "x жұп және {a} санынан үлкен", "x % 2 == 0 and x > {a}", ["x % 2 == 0 or x > {a}", "x % 2 == 1 and x > {a}", "x // 2 == 0 and x > {a}", "x % 2 == 0 and x >= {a} + 2 and x < {b}"]), ("x не принадлежит отрезку от {a} до {b}", "x саны {a} мен {b} аралығында (шеттерін қоса) жатпайды", "x < {a} or x > {b}", ["x < {a} and x > {b}", "{a} < x < {b}", "x <= {a} or x >= {b}", "not x < {a}"]), ("x заканчивается на цифру {c}", "x саны {c} цифрымен аяқталады", "x % 10 == {c}", ["x // 10 == {c}", "x % {c} == 0", "x == {c}", "x % 10 != {c}"]), ("x делится и на {c}, и на {d}", "x саны {c}-ке де, {d}-ке де бөлінеді", "x % {c} == 0 and x % {d} == 0", ["x % {c} == 0 or x % {d} == 0", "x % {c} == x % {d}", "x // {c} == 0 and x // {d} == 0", "x % {c} != 0 and x % {d} != 0"]), ("x двузначное число", "x екі таңбалы сан", "10 <= x <= 99", ["x > 10 and x < 99", "x // 10 > 0", "x % 100 == x", "x < 10 or x > 99"]), ("x нечётное или меньше {a}", "x тақ немесе {a} санынан кіші", "x % 2 == 1 or x < {a}", ["x % 2 == 1 and x < {a}", "x % 2 == 0 or x < {a}", "x % 2 == 1 or x > {a}", "x // 2 == 1 or x < {a}"])]
@tpl("ka_cond", 2)
def _(R):
    ru, kk, r, w = R.choice(CND); a = R.randint(5, 30); b = a + R.randint(8, 40); c, d_ = R.sample([3, 4, 5, 7], 2); f = lambda s: s.format(a=a, b=b, c=c, d=d_).replace(f"{a} + 2", str(a + 2)); T_ = lambda s: [bool(eval(f(s), {}, {"x": x})) for x in range(0, 300)]; t = T_(r); ws = [f(x) for x in w if T_(x) != t]
    kk = f(kk).replace("3-ке", "3-ке").replace("4-ке", "4-ке").replace("7-ке", "7-ге")
    return which(R, E(f"Какое условие истинно тогда и только тогда, когда {f(ru)}? Число `x` целое и не отрицательное.", f"Қай шарт тек мына жағдайда ғана ақиқат: {kk}? `x` теріс емес бүтін сан."), f(r), ws, E("Проверьте условия на границах и на нескольких числах: у остальных найдётся значение `x`, где ответ неверный.", "Шарттарды шекараларда және бірнеше санда тексеріңіз: қалғандарында жауабы қате шығатын `x` мәні табылады."))
@tpl("ka_digit", 2)
def _(R):
    k = R.randrange(6); n = R.randint(123, 987); q = [("последнюю цифру", "соңғы цифрын", "n % 10"), ("число десятков в записи, то есть среднюю цифру", "ортаңғы цифрын", "n // 10 % 10"), ("первую цифру", "бірінші цифрын", "n // 100"), ("две последние цифры", "соңғы екі цифрынан тұратын санды", "n % 100"), ("число без последней цифры", "соңғы цифрсыз қалған санды", "n // 10"), ("сумму первой и последней цифр", "бірінші және соңғы цифрларының қосындысын", "n // 100 + n % 10")][k]
    pool = ["n % 10", "n // 10 % 10", "n // 100", "n % 100", "n // 10", "n % 100 % 10 + 1", "n / 10", "n // 100 + n % 10", "n % 10 // 10", "n / 100", "n // 10 + n % 10", "n // 1000"]; T_ = lambda s: [eval(s, {}, {"n": x}) for x in range(100, 1000)]; t = T_(q[2]); w = [x for x in pool if T_(x) != t]
    return which(R, E(f"Переменная `n` хранит трёхзначное число, например {n}. Какое выражение даёт {q[0]}?", f"`n` айнымалысында үш таңбалы сан сақталады, мысалы {n}. Қай өрнек оның {q[1]} береді?"), q[2], w, E(f"Для {n}: `{q[2]}` = {eval(q[2], {}, {'n': n})}. Остаток от деления на 10 отделяет последнюю цифру, деление нацело на 10 её отбрасывает.", f"{n} үшін: `{q[2]}` = {eval(q[2], {}, {'n': n})}. 10-ға бөлгендегі қалдық соңғы цифрды бөліп алады, 10-ға бүтін бөлу оны алып тастайды."), key=q[2] + str(n % 7))
@tpl("ka_name", 1)
def _(R):
    good = R.sample(["total", "sum_2", "_x", "Name", "maxValue", "a1b2", "school_12", "price", "x2", "my_list"], 4); bad = R.sample(["2total", "my-sum", "for", "max value", "a+b", "class", "x!", "7x", "while", "first.name", "if", "sum$"], 4)
    assert all(x.isidentifier() and not keyword.iskeyword(x) for x in good) and not any(x.isidentifier() and not keyword.iskeyword(x) for x in bad)
    why = E("Имя состоит из букв, цифр и знака `_`, не начинается с цифры и не совпадает со служебным словом вроде `for`.", "Атау әріптерден, цифрлардан және `_` белгісінен тұрады, цифрдан басталмайды және `for` сияқты қызметші сөзбен сәйкес келмейді.")
    if R.random() < .5: return which(R, E("Какое имя переменной допустимо в Python?", "Python тілінде қай айнымалы атауы дұрыс?"), good[0], bad, why)
    return which(R, E("Какое имя переменной **недопустимо** в Python?", "Python тілінде қай айнымалы атауы **дұрыс емес**?"), bad[0], good, why)
@tpl("ka_print", 1)
def _(R):
    a, b, c = R.randint(1, 31), R.randint(1, 12), R.randint(2020, 2030); s = R.choice(["-", ".", "/", ":", "*", ""]); k = R.choice([0, 1, 2])
    if k == 0: return prog(R, f'print({a}, {b}, {c}, sep="{s}")', E("`sep` задаёт, что стоит между значениями вместо пробела.", "`sep` мәндердің арасында бос орынның орнына не тұратынын көрсетеді."), wrong=[f"{a} {b} {c}", f"{a}{b}{c}", f"{a}{s}{b} {c}", f"{a}, {b}, {c}", f"{a}{s}{b}{s}{c}{s}"])
    if k == 1: s = s or "-"; return prog(R, f'print({a}, end="{s}")\nprint({b})\nprint({c})', E("`end` заменяет переход на новую строку только в первой команде.", "`end` жаңа жолға көшуді тек бірінші командада ауыстырады."), wrong=[f"{a}\n{b}\n{c}", f"{a}{s}{b}{s}{c}", f"{a}\n{b}{s}{c}", f"{a} {b}\n{c}"])
    n = R.choice(NMS); return prog(R, f'name = "{n}"\nage = {a % 9 + 10}\nprint(name, "-", age + 1)', E("`print` ставит пробел между значениями, а слово в кавычках выводит как есть.", "`print` мәндердің арасына бос орын қояды, ал тырнақшадағыны сол күйінде шығарады."), wrong=[f"name - age + 1", f"{n}-{a % 9 + 11}", f"{n} - {a % 9 + 10}", f"{n} - {a % 9 + 10} + 1"])
@tpl("ka_func", 1)
def _(R):
    a, b, c = R.sample(range(2, 30), 3); f = R.choice([1.2, 2.7, 3.9, 4.4, 5.6, 7.8]); s, ws = R.choice([(f"max({a}, {b}) - min({b}, {c})", [max(a, b) - max(b, c), max(a, b, c) - min(a, b, c), min(a, b) - min(b, c)]), (f"abs({min(a, b)} - {max(a, b)})", [min(a, b) - max(a, b), a + b, max(a, b)]), (f"int({f}) + {a}", [round(f) + a, f + a, int(f) + a + 1, round(f + a, 1)]), (f"round({f}) + {a}", [int(f) + a, round(f + a, 1), round(f) + a + 1]), (f"abs(-{a}) + abs({b})", [b - a, a - b, -a - b]), (f"max({a}, {b}, {c}) % 10", [min(a, b, c) % 10, max(a, b, c) // 10, max(a, b, c)]), (f"len(str({a * b * 10}))", [a * b * 10, len(str(a * b * 10)) + 1, len(str(a * b * 10)) - 1])])
    return prog(R, f"print({s})", E("`max` и `min` выбирают наибольшее и наименьшее, `abs` даёт модуль, `int` отбрасывает дробную часть, `round` округляет, `len` считает символы.", "`max` пен `min` ең үлкенін және ең кішісін таңдайды, `abs` модульді береді, `int` бөлшек бөлігін алып тастайды, `round` дөңгелектейді, `len` таңбаларды санайды."), wrong=ws)
@tpl("ka_bool", 2)
def _(R):
    a, b, c = R.randint(1, 20), R.randint(1, 20), R.randint(1, 20); fs = [f"{a} > {b} and {b} < {c}", f"{a} > {b} or {b} > {c}", f"not {a} < {b}", f"{a} % 2 == 0 and {b} % 2 == 0", f"{a} != {b} and not {c} > {b}", f"{a} + {b} > {c} or {a} == {b}", f"{a} <= {b} <= {c}", f"not ({a} > {b} or {c} > {b})", f"{a} // 2 > {c} or {b} >= {c}", f"{a} * 2 == {b} or {c} > {a}"]; T_ = [x for x in fs if eval(x)]; F_ = [x for x in fs if not eval(x)]; k = R.choice([0, 1])
    g, w = (T_, F_) if k == 0 else (F_, T_)
    return which(R, E(f"Какое выражение равно `{'True' if k == 0 else 'False'}`?", f"Қай өрнектің мәні `{'True' if k == 0 else 'False'}`?"), R.choice(g), w, E("`and` требует, чтобы были верны обе части, `or` хотя бы одна, `not` меняет ответ на обратный.", "`and` екі бөліктің де, `or` кемінде бір бөліктің ақиқат болуын талап етеді, `not` жауапты керісінше өзгертеді.")) if g and len(w) >= 3 else None
@tpl("ka_time", 2)
def _(R):
    m = R.randint(70, 600); k = R.choice([0, 1, 2])
    if k == 0: return prog(R, f"m = {m}\nprint(m // 60, m % 60)", E(f"В часе 60 минут: {m} минут это {m // 60} ч {m % 60} мин.", f"Бір сағатта 60 минут бар: {m} минут дегеніміз {m // 60} сағ {m % 60} мин."), [("m // 60", "m % 60"), ("60", "100")], wrong=[f"{m % 60} {m // 60}", f"{m // 60 + 1} {m % 60}", f"{m // 10} {m % 10}"])
    if k == 1: s = m * 7; return prog(R, f"s = {s}\nh = s // 3600\nm = s % 3600 // 60\nprint(h, m)", E("Сначала отделяем полные часы, затем в остатке считаем минуты.", "Алдымен толық сағаттарды бөліп аламыз, содан кейін қалдықтан минуттарды есептейміз."), [("s % 3600 // 60", "s // 60"), ("s % 3600 // 60", "s % 60"), ("s // 3600", "s // 60 // 24")], wrong=[f"{s // 3600 + 1} {s % 3600 // 60}"])
    a, b = R.randint(3, 9), R.randint(50, 200); return prog(R, f"n = {b}\nk = {a}\nboxes = (n + k - 1) // k\nprint(boxes)", E(f"Это деление с округлением вверх: {b} предметов по {a} в коробке.", f"Бұл жоғары қарай дөңгелектеп бөлу: {b} зат, қорапта {a}-тен.".replace(f"{a}-тен", f"{a} данадан")), [("(n + k - 1) // k", "n // k"), ("(n + k - 1) // k", "n % k")], wrong=[-(-b // a) + 1, b * a]) if b % a else None
terms("ka_term", 1, """
`int` = тип целых чисел || `int` = бүтін сандар типі
`float` = тип дробных чисел || `float` = бөлшек сандар типі
`str` = тип текстовых строк || `str` = мәтіндік жолдар типі
`bool` = тип, у которого два значения: `True` и `False` || `bool` = екі ғана мәні бар тип: `True` және `False`
`list` = изменяемая последовательность значений в квадратных скобках || `list` = тік жақшаға алынған, өзгертуге болатын мәндер тізбегі
`input()` = читает строку с клавиатуры || `input()` = пернетақтадан жол оқиды
`print()` = выводит значения на экран || `print()` = мәндерді экранға шығарады
`==` = проверяет, равны ли значения || `==` = мәндердің тең екенін тексереді
`=` = записывает значение в переменную || `=` = айнымалыға мән жазады
`!=` = проверяет, что значения разные || `!=` = мәндердің әртүрлі екенін тексереді
`#` = начинает комментарий, который программа не выполняет || `#` = программа орындамайтын түсініктемені бастайды
`elif` = проверяет следующее условие, если прежние не выполнились || `elif` = алдыңғы шарттар орындалмаса, келесі шартты тексереді
""", s1=L("", "Что в Python подходит к описанию: {}?", "Python тілінде мына сипаттамаға не сәйкес келеді: {}?"), s2=L("", "Что означает {} в Python?", "Python тілінде {} нені білдіреді?"))
facts("ka_true", 1, """
+Python различает большие и маленькие буквы в именах. || Python атаулардағы бас және кіші әріптерді ажыратады.
+Тело условия выделяют отступом. || Шарттың денесі шегініспен бөлінеді.
+Знак `/` даёт результат типа `float`. || `/` белгісі `float` типті нәтиже береді.
+`input()` всегда возвращает строку. || `input()` әрдайым жол қайтарады.
+После условия в `if` ставят двоеточие. || `if` шартынан кейін қос нүкте қойылады.
+Переменная может получить новое значение другого типа. || Айнымалы басқа типті жаңа мән ала алады.
-Знак `=` проверяет равенство двух чисел. || `=` белгісі екі санның теңдігін тексереді.
-Строку и число можно сложить знаком `+` без преобразования. || Жол мен санды түрлендірусіз `+` белгісімен қосуға болады.
-Имя переменной может начинаться с цифры. || Айнымалы атауы цифрдан бастала алады.
-`int("3.7")` даёт число 3. || `int("3.7")` 3 санын береді.
-У `if` всегда должна быть ветка `else`. || `if` операторында әрдайым `else` тармағы болуы керек.
-`print` возвращает введённый текст. || `print` енгізілген мәтінді қайтарады.
""")
@tpl("ka_err", 2)
def _(R):
    n = R.randint(2, 20); cs = {"TypeError": [f'print("{n}" + {n})', f'x = "5"\nprint(x - {n})', f'print(len({n}))'], "ValueError": [f'print(int("{n}a"))', 'print(int("ten"))', f'print(int("{n}.5"))'], "ZeroDivisionError": [f"print({n} / 0)", f"x = {n}\nprint({n * 2} // (x - {n}))", f"print({n} % 0)"], "NameError": [f"total = {n}\nprint(Total)", f"x = {n}\nprint(x + y)", "print(hello)"], "IndexError": [f"a = [1, 2, {n}]\nprint(a[3])", 's = "abc"\nprint(s[5])'], "AttributeError": [f"a = [{n}, 2]\na.push(5)"], "KeyError": [f'd = {{"a": {n}}}\nprint(d["b"])']}
    k = R.choice(list(cs)); c = R.choice(cs[k]); assert run_py(c) == "!" + k, (c, run_py(c)); EX = {"TypeError": ("операция не подходит для этих типов", "амал бұл типтерге жарамайды"), "ValueError": ("текст нельзя превратить в целое число", "мәтінді бүтін санға айналдыруға болмайды"), "ZeroDivisionError": ("деление на ноль", "нөлге бөлу"), "NameError": ("переменной с таким именем нет", "мұндай атаулы айнымалы жоқ"), "IndexError": ("такого номера нет в последовательности", "тізбекте мұндай нөмір жоқ"), "AttributeError": ("у объекта нет такого метода", "нысанда мұндай әдіс жоқ"), "KeyError": ("в словаре нет такого ключа", "сөздікте мұндай кілт жоқ")}
    return which(R, E("Какая ошибка возникнет при выполнении программы?", "Программа орындалғанда қандай қате шығады?") + "\n\n" + P(c), k, [x for x in cs if x != k], E(f"`{k}`: {EX[k][0]}.", f"`{k}`: {EX[k][1]}."), key=c)

# ---- 3.2 loops ----
def rng(R, neg=True):
    c = R.choice([1, 1, 2, 3, 4, 5] + ([-1, -2, -3] if neg else [])); a = R.randint(1, 9); b = a + R.randint(4, 16)
    if c < 0: a, b = b, a
    return a, b, c
def rs(a, b, c): return f"range({a}, {b})" if c == 1 else f"range({a}, {b}, {c})"
@tpl("kb_sum", 1)
def _(R):
    a, b, c = rng(R); n = len(range(a, b, c)); s0 = R.choice([0, 0, 1, 10])
    if not 3 <= n <= 8: return None
    code = f"s = {s0}\nfor i in {rs(a, b, c)}:\n    s = s + i\nprint(s)"; sg_ = 1 if c > 0 else -1; return prog(R, code, table_of(code, "i s", tail=E(f"Число {b} в `range` не входит.", f"{b} саны `range` құрамына кірмейді.")), [(rs(a, b, c), f"range({a}, {b + sg_}, {c})"), (rs(a, b, c), f"range({a + c}, {b}, {c})"), ("s = s + i", "s = s + 1")])
@tpl("kb_count", 1)
def _(R):
    a, b, c = rng(R); k = R.choice([0, 1])
    if R.random() < .2: a, b = b, a
    v = len(range(a, b, c)); xs = list(range(a, b, c)); return num(E("Сколько раз выполнится тело цикла?", "Цикл денесі неше рет орындалады?") + "\n\n" + P(f'for i in {rs(a, b, c)}:\n    print("*")'), v, [v + 1, v - 1 if v > 1 else v + 3, abs(b - a), v + 2], (E("Значения `i`: ", "`i` мәндері: ") + ", ".join(map(str, xs)) + E(f". Их {v}.", f". Барлығы {v}.")) if xs else E("Шаг ведёт не в ту сторону, поэтому цикл не выполняется ни разу.", "Қадам басқа жаққа бағытталған, сондықтан цикл бір рет те орындалмайды."))
@tpl("kb_range", 2)
def _(R):
    a, b, c = rng(R); xs = list(range(a, b, c))
    if not 4 <= len(xs) <= 7 or abs(c) == 1 and R.random() < .5: return None
    e_ = xs[-1] + (1 if c > 0 else -1); r = rs(a, e_, c); cand = [rs(a, xs[-1], c), rs(a, e_, -c), rs(a + c, e_, c), rs(a, e_ + c, c), rs(a, e_, abs(c) + 1), rs(0, e_, c)]; w = [x for x in cand if list(eval(x)) != xs]
    return which(R, E("Какой вызов `range` в цикле `for` даёт числа ", "`for` циклінде қай `range` шақыруы мына сандарды береді: ") + ", ".join(map(str, xs)) + "?", r, w, E(f"Начало {a}, шаг {c}, а конец стоит за последним числом {xs[-1]}, потому что сам он не входит.", f"Басы {a}, қадамы {c}, ал соңы соңғы {xs[-1]} санынан кейін тұрады, себебі оның өзі кірмейді."))
@tpl("kb_while", 2)
def _(R):
    k = R.randrange(6); a, b, c = R.randint(1, 12), R.randint(20, 60), R.randint(2, 7)
    code = [f"x = {a}\nwhile x < {b}:\n    x = x + {c}\nprint(x)", f"n = {b}\nk = 0\nwhile n > {a}:\n    n = n - {c}\n    k = k + 1\nprint(k)", f"n = {b * 3}\nk = 0\nwhile n > 1:\n    n = n // 2\n    k += 1\nprint(k)", f"x = {a}\ns = 0\nwhile x < {a + 4 * c}:\n    s += x\n    x += {c}\nprint(s)", f"a = {c}\nwhile a < {b * 2}:\n    a = a * 2\nprint(a)", f"n = {b}\ns = 0\nwhile n > 0:\n    s = s + n\n    n = n - {R.choice([8, 9, 10, 12, 15])}\nprint(s, n)"][k]
    mut = [[(f"x < {b}", f"x < {b - c}"), (f"x < {b}", f"x < {b + c}")], [("n >", "n + 0 >"), ("k = 0", "k = 1"), ("k = 0", "k = -1")], [("n > 1", "n > 0"), ("k = 0", "k = -1"), ("n // 2", "n // 3")], [(f"x < {a + 4 * c}", f"x <= {a + 4 * c}"), (f"x < {a + 4 * c}", f"x < {a + 3 * c}"), ("s = 0", "s = 1")], [(f"a < {b * 2}", f"a < {b}"), (f"a < {b * 2}", f"a < {b * 4}")], [("n > 0", f"n > 12"), ("print(s, n)", "print(s, n + 1)"), ("n > 0", "n > -10")]][k]
    return prog(R, code, table_of(code, [" x", "n k", "n k", "x s", " a", "n s"][k].strip(), tail=E("Условие проверяется перед каждым проходом.", "Шарт әр қадамның алдында тексеріледі.")), mut)
@tpl("kb_digits", 2)
def _(R):
    n = R.randint(1234, 98765); k = R.randrange(5); init, body, pr_ = [("s = 0", "s = s + n % 10", "s"), ("k = 0", "k = k + 1", "k"), ("m = 0", "if n % 10 > m:\n        m = n % 10", "m"), ("r = 0", "r = r * 10 + n % 10", "r"), ("p = 1", "p = p * (n % 10)", "p")][k]
    if k == 4 and "0" in str(n): return None
    code = f"n = {n}\n{init}\nwhile n > 0:\n    {body}\n    n = n // 10\nprint({pr_})"; d_ = list(map(int, str(n))); w = [[sum(d_) - d_[0], sum(d_) + 1, len(d_), d_[-1]], [len(d_) - 1, len(d_) + 1, d_[-1]], [min(d_), d_[0], d_[-1], sum(d_), sorted(d_)[-2]], [n, int("".join(map(str, sorted(d_)))), str(n)[::-1][:-1], int(str(n)[1:])], [sum(d_), eval("*".join(map(str, d_[1:]))), 0]][k]
    return prog(R, code, [E("Цикл отделяет цифры с конца и складывает их.", "Цикл цифрларды соңынан бөліп алып, қосады."), E("Каждый проход отбрасывает одну цифру, поэтому `k` равно числу цифр.", "Әр қадам бір цифрды алып тастайды, сондықтан `k` цифрлар санына тең."), E("Цикл ищет наибольшую цифру.", "Цикл ең үлкен цифрды іздейді."), E("Цифры записываются в обратном порядке.", "Цифрлар кері ретпен жазылады."), E("Цикл перемножает цифры.", "Цикл цифрларды көбейтеді.")][k] + E(" ", " ") + table_of(code, f"n {pr_}"), wrong=w)
@tpl("kb_nest", 2)
def _(R):
    a, b = R.randint(2, 6), R.randint(2, 6); k = R.choice([0, 1, 2, 3])
    if k == 0: return prog(R, f"k = 0\nfor i in range({a}):\n    for j in range({b}):\n        k += 1\nprint(k)", E(f"Внутренний цикл выполняется {b} раз на каждый из {a} проходов внешнего.", f"Ішкі цикл сыртқы циклдің {a} қадамының әрқайсысында {b} рет орындалады."), wrong=[a + b, (a - 1) * (b - 1), (a + 1) * (b + 1), a * b + a])
    if k == 1: return prog(R, f"k = 0\nfor i in range({a + 1}):\n    for j in range(i):\n        k += 1\nprint(k)", E("При `i`, равном 0, 1, 2 и так далее, внутренний цикл выполняется 0, 1, 2… раз: ", "`i` 0, 1, 2, … болғанда ішкі цикл 0, 1, 2… рет орындалады: ") + f"${' + '.join(map(str, range(a + 1)))} = {a * (a + 1) // 2}$.", wrong=[(a + 1) ** 2, a * a, (a + 1) * (a + 2) // 2, a * (a + 1)])
    if k == 2: return prog(R, f"s = 0\nfor i in range(1, {a + 1}):\n    for j in range(1, {b + 1}):\n        s += i * j\nprint(s)", E("Сумма всех произведений равна произведению сумм: ", "Барлық көбейтінділердің қосындысы қосындылардың көбейтіндісіне тең: ") + rf"${a * (a + 1) // 2} \cdot {b * (b + 1) // 2} = {a * (a + 1) * b * (b + 1) // 4}$.", [(f"range(1, {a + 1})", f"range(1, {a})") if a > 2 else ("s = 0", "s = 1"), (f"range(1, {b + 1})", f"range(1, {b})"), ("i * j", "i + j")])
    n = R.choice([3, 4]); c = R.choice(["*", "#", "+"]); f, g = R.sample([(f"range(1, {n + 1})", "i"), (f"range({n}, 0, -1)", "i"), (f"range({n})", str(n)), (f"range(1, {n + 1})", "2")], 2); m = lambda r, t: f'for i in {r}:\n    print("{c}" * {t})'; al = [run_py(m(*x)) for x in [(f"range(1, {n + 1})", "i"), (f"range({n}, 0, -1)", "i"), (f"range({n})", str(n)), (f"range(1, {n + 1})", "2"), (f"range(1, {n})", "i")]]
    return prog(R, m(*f), E("В каждой строке столько знаков, чему равен множитель на этом проходе.", "Әр жолда сол қадамдағы көбейткіш қанша болса, сонша белгі болады."), wrong=al)
@tpl("kb_break", 2)
def _(R):
    a, n = R.randint(1, 5), R.randint(9, 16); d_ = R.choice([3, 4, 5, 6, 7]); w = R.choice(["break", "continue"]); code = f"s = 0\nfor i in range({a}, {n}):\n    if i % {d_} == 0:\n        {w}\n    s += i\nprint(s)"
    xs = list(range(a, n)); got = []
    for i in xs:
        if i % d_ == 0:
            if w == "break": break
            continue
        got.append(i)
    if len(got) < 2: return None
    return prog(R, code, (E("`break` прекращает цикл целиком. Складываются числа: ", "`break` циклді толық тоқтатады. Қосылатын сандар: ") if w == "break" else E("`continue` пропускает только этот проход. Складываются числа: ", "`continue` тек осы қадамды өткізіп жібереді. Қосылатын сандар: ")) + f"${' + '.join(map(str, got))} = {sum(got)}$.", [(w, "continue" if w == "break" else "break"), (f"        {w}", "        pass"), ("s = 0", "s = 1")], wrong=[sum(x for x in xs if x % d_ == 0), sum(got) + d_])
@tpl("kb_if", 1)
def _(R):
    a, n = R.randint(1, 6), R.randint(12, 30); d_ = R.choice([2, 3, 4, 5, 6, 7]); r = R.choice([0, 0, 1]) ; k = R.choice([0, 1]); cnt = "k += 1" if k == 0 else "k += i"; code = f"k = 0\nfor i in range({a}, {n}):\n    if i % {d_} == {r}:\n        {cnt}\nprint(k)"; got = [i for i in range(a, n) if i % d_ == r]
    if not 2 <= len(got) <= 9: return None
    return prog(R, code, E("Условию подходят: ", "Шартқа сәйкес келетіндері: ") + ", ".join(map(str, got)) + (E(f". Их {len(got)}.", f". Барлығы {len(got)}.") if k == 0 else f". ${' + '.join(map(str, got))} = {sum(got)}$."), [(cnt, "k += i" if k == 0 else "k += 1"), (f"== {r}", f"!= {r}"), (f", {n})", f", {got[-1]})"), (f"range({a},", f"range({got[0] + 1},")])
@tpl("kb_prod", 1)
def _(R):
    n = R.randint(3, 7); a = R.choice([1, 1, 2]); c = R.choice([1, 2]); p0 = R.choice([1, 1, 2]); code = f"p = {p0}\nfor i in {rs(a, n, c)}:\n    p = p * i\nprint(p)"; xs = list(range(a, n, c))
    if len(xs) < 2: return None
    return prog(R, code, table_of(code, "i p"), [(rs(a, n, c), f"range({a}, {n + 1}, {c})"), ("p * i", "p + i"), (rs(a, n, c), f"range({a}, {n - 1}, {c})"), (f"p = {p0}", "p = 0")], wrong=[sum(xs), p0 * len(xs)])
@tpl("kb_gcd", 3)
def _(R):
    g = R.choice([2, 3, 4, 5, 6, 7, 8, 9, 12]); x, y = R.sample([2, 3, 4, 5, 7, 8, 9], 2); a, b = g * x, g * y; k = R.choice([0, 1]); v = math_gcd(a, b); code = [f"a = {a}\nb = {b}\nwhile a != b:\n    if a > b:\n        a = a - b\n    else:\n        b = b - a\nprint(a)", f"a = {a}\nb = {b}\nwhile b > 0:\n    a, b = b, a % b\nprint(a)"][k]
    return prog(R, code, E("Это алгоритм Евклида, он находит наибольший общий делитель. ", "Бұл Евклид алгоритмі, ол ең үлкен ортақ бөлгішті табады. ") + table_of(code, "a b"), wrong=[1 if v > 1 else 2, a * b // v, abs(a - b), v * 2, min(a, b)])
from math import gcd as math_gcd
@tpl("kb_step", 2)
def _(R):
    a, b, n = R.randint(1, 6), R.randint(2, 9), R.randint(3, 5); k = R.choice([0, 1, 2, 3])
    code = [f"a = {a}\nb = {b}\nfor i in range({n}):\n    a, b = b, a + b\nprint(a, b)", f"x = {a}\nfor i in range({n}):\n    x = x * 2 + 1\nprint(x)", f"x = {a * 7 + b}\nfor i in range({n + 1}):\n    if x % 2 == 0:\n        x = x // 2\n    else:\n        x = 3 * x + 1\nprint(x)", f"a = {a}\nb = {b}\nfor i in range({n}):\n    a = a + b\n    b = b + i\nprint(a, b)"][k]; nx = f"range({n + 1 if k == 2 else n})"; m = n + 1 if k == 2 else n
    return prog(R, code, table_of(code, ["a b", "x", "x", "i a b"][k]), [(nx, f"range({m - 1})"), (nx, f"range({m + 1})"), (nx, f"range({m + 2})")] + ([("a, b = b, a + b", "a = b; b = a + b")] if k == 0 else []))
@tpl("kb_inf", 2)
def _(R):
    a, c = R.randint(3, 9) * 2 + 1, R.choice([2, 4]); ends = [f"x = {a}\nwhile x > 0:\n    x = x - {c}", f"x = {a}\nwhile x < 100:\n    x = x * 2", f"x = {a}\nwhile x != 0:\n    x = x // 2", f"x = {a - 1}\nwhile x != 0:\n    x = x - 2", f"x = {a}\nwhile x % 10 != 0:\n    x = x + 1", f"x = 1\nwhile x < {a}:\n    x = x + {c}"]; never = [f"x = {a}\nwhile x != 0:\n    x = x - 2", f"x = {a}\nwhile x > 0:\n    x = x + 1", f"x = 1\nwhile x < {a}:\n    print(x)", f"x = {a}\nwhile x % 2 == 1:\n    x = x + {c}", f"x = {a}\nwhile True:\n    x = x - 1"]
    def stops(c_):
        lim = [0]
        def tr(f, e_, arg):
            if f.f_code.co_filename != "p": return None
            lim[0] += 1
            if lim[0] > 3000: raise OverflowError
            return tr
        old = sys.gettrace(); sys.settrace(tr)
        try: exec(compile(c_, "p", "exec"), space("", Files(), io.StringIO())); return True
        except OverflowError: return False
        finally: sys.settrace(old)
    k = R.choice([0, 1]); r, w = (R.choice(never), R.sample(ends, 3)) if k == 0 else (R.choice(ends), R.sample(never, 3)); assert stops(r) == bool(k) and all(stops(x) != bool(k) for x in w), (r, w)
    return mc(E("Какой цикл никогда не закончится?" if k == 0 else "Какой цикл закончится?", "Қай цикл ешқашан аяқталмайды?" if k == 0 else "Қай цикл аяқталады?"), o(r), [o(x) for x in w], E("Цикл заканчивается, если тело меняет `x` так, что условие однажды станет ложным.", "Цикл денесі `x`-ті өзгертіп, шарт бір кезде жалған болғанда ғана цикл аяқталады."))
@tpl("kb_which", 2)
def _(R):
    n = R.randint(5, 12); k = R.randrange(4); q = [("сумму чисел от 1 до {n}", "1-ден {n}-ге дейінгі сандардың қосындысын", f"s = 0\nfor i in range(1, {n + 1}):\n    s += i\nprint(s)", [f"s = 0\nfor i in range(1, {n}):\n    s += i\nprint(s)", f"s = 1\nfor i in range(1, {n + 1}):\n    s *= i\nprint(s)", f"s = 0\nfor i in range({n}):\n    s += 1\nprint(s)", f"s = 0\nfor i in range(1, {n + 1}):\n    s = i\nprint(s)"]), ("произведение чисел от 1 до {n}", "1-ден {n}-ге дейінгі сандардың көбейтіндісін", f"p = 1\nfor i in range(2, {n + 1}):\n    p *= i\nprint(p)", [f"p = 0\nfor i in range(1, {n + 1}):\n    p *= i\nprint(p)", f"p = 1\nfor i in range({n + 1}):\n    p *= i\nprint(p)", f"p = 1\nfor i in range(1, {n}):\n    p *= i\nprint(p)", f"p = 1\nfor i in range(2, {n + 1}):\n    p += i\nprint(p)"]), ("количество чётных чисел от 1 до {n}", "1-ден {n}-ге дейінгі жұп сандардың санын", f"k = 0\nfor i in range(1, {n + 1}):\n    if i % 2 == 0:\n        k += 1\nprint(k)", [f"k = 0\nfor i in range(1, {n + 1}):\n    if i % 2 == 0:\n        k += i\nprint(k)", f"k = 0\nfor i in range(1, {n + 1}):\n    k += 1\nprint(k)", f"k = 1\nfor i in range(1, {n + 1}):\n    if i % 2 == 0:\n        k += 1\nprint(k)", f"k = 0\nfor i in range(1, {n + 1}):\n    if i // 2 == 0:\n        k += 1\nprint(k)"]), ("сумму квадратов чисел от 1 до {n}", "1-ден {n}-ге дейінгі сандардың квадраттарының қосындысын", f"s = 0\nfor i in range(1, {n + 1}):\n    s += i ** 2\nprint(s)", [f"s = 0\nfor i in range(1, {n + 1}):\n    s += i * 2\nprint(s)", f"s = 0\nfor i in range(1, {n + 1}):\n    s += i\nprint(s ** 2)", f"s = 0\nfor i in range({n}):\n    s += i ** 2\nprint(s)", f"s = 0\nfor i in range(1, {n + 1}):\n    s = i ** 2\nprint(s)"])][k]
    v = run_py(q[2]); w = [x for x in q[3] if run_py(x) != v]; return which(R, E(f"Какая программа выводит {q[0].format(n=n)}?", f"Қай программа {q[1].format(n=n).replace(f'{n}-ге дейінгі', f'бастап {n} санына дейінгі').replace('1-ден бастап', '1-ден бастап')} шығарады?"), q[2], w, E(f"Она выводит {v}. Остальные выводят ", f"Ол {v} шығарады. Қалғандары мыналарды шығарады: ") + ", ".join(run_py(x) for x in w) + ".")
facts("kb_true", 1, """
+`range(5)` даёт числа от 0 до 4. || `range(5)` 0-ден 4-ке дейінгі сандарды береді.
+Тело цикла `while` может не выполниться ни разу. || `while` циклінің денесі бір рет те орындалмауы мүмкін.
+`break` сразу прекращает цикл. || `break` циклді бірден тоқтатады.
+`continue` переходит к следующему проходу. || `continue` келесі қадамға өтеді.
+Один цикл можно поместить внутрь другого. || Бір циклді екіншісінің ішіне орналастыруға болады.
+У `range` может быть отрицательный шаг. || `range` қадамы теріс бола алады.
-`range(1, 5)` включает число 5. || `range(1, 5)` құрамына 5 саны кіреді.
-Цикл `for` нельзя прервать раньше времени. || `for` циклін мерзімінен бұрын тоқтатуға болмайды.
-Условие `while` проверяется только один раз, в самом начале. || `while` шарты тек бір рет, ең басында тексеріледі.
-`break` пропускает один проход и продолжает цикл. || `break` бір қадамды өткізіп жіберіп, циклді жалғастырады.
-В теле цикла может быть только одна команда. || Цикл денесінде тек бір ғана команда бола алады.
-`range(10, 1)` даёт числа от 10 до 1. || `range(10, 1)` 10-нан 1-ге дейінгі сандарды береді.
""")

# ---- 3.3 strings and lists ----
def rl(R, n, lo=1, hi=20, dup=False): return [R.randint(lo, hi) for _ in range(n)] if dup else R.sample(range(lo, hi + 1), n)
IDX = E("Номера начинаются с 0, отрицательные считают с конца.", "Нөмірлеу 0-ден басталады, теріс нөмірлер соңынан саналады.")
@tpl("kc_slice", 1)
def _(R):
    s = R.choice([w for w in WD if len(w) >= 6]); n = len(s); a = R.randint(0, 3); b = R.randint(a + 2, n); k = R.randrange(7); e_ = [f"s[{a}:{b}]", f"s[:{b}]", f"s[{a + 1}:]", f"s[-{a + 2}:]", f"s[{a}:{b}:2]", "s[::-1]", f"s[{a}] + s[-{a + 1}]"][k]
    v = eval(e_, {}, {"s": s}); w = [s[a:b + 1], s[a + 1:b], s[a + 1:b + 1], s[:b + 1], s[a:], s[:-(a + 2)], s[a + 2:], s[:b - 1], s[::2], s[-1:0:-1], s[a + 1] + s[-a - 2], s[1:] + s[0]]; w = [x for x in w if x != v]; w = sorted(dict.fromkeys(w), key=lambda x: abs(len(x) - len(v)))[:5]
    return prog(R, f's = "{s}"\nprint({e_})', IDX + E(" В срезе `s[a:b]` символ с номером `b` не входит.", " `s[a:b]` қиындысына `b` нөмірлі таңба кірмейді."), wrong=w)
@tpl("kc_meth", 2)
def _(R):
    s = R.choice(WD); c = R.choice(sorted(set(s))); k = R.randrange(8); q = [(f's.count("{c}")', E("`count` считает, сколько раз встречается символ.", "`count` таңбаның неше рет кездесетінін санайды."), [s.find(c), s.count(c) + 1, len(s)]), (f's.find("{c}")', E("`find` возвращает номер первого вхождения, счёт от 0.", "`find` бірінші кездескен орнының нөмірін қайтарады, санау 0-ден басталады."), [s.find(c) + 1, s.count(c), s.rfind(c) if s.rfind(c) != s.find(c) else s.find(c) + 2]), (f's.replace("{c}", "*")', E("`replace` заменяет все вхождения.", "`replace` барлық кездескен жерін ауыстырады."), [s.replace(c, "*", 1), s.replace(c, ""), s, "*" * s.count(c)]), ("s.upper()", E("`upper` делает все буквы большими.", "`upper` барлық әріпті бас әріпке айналдырады."), [s, s.capitalize(), s[:-1] + s[-1].upper(), s[:1] + s[1:].upper()]), ("s.capitalize()", E("`capitalize` делает большой только первую букву.", "`capitalize` тек бірінші әріпті бас әріпке айналдырады."), [s.upper(), s, s[:-1] + s[-1].upper(), s[1:].capitalize()]), (f"len(s) - s.count(\"{c}\")", E("`len` даёт длину строки.", "`len` жолдың ұзындығын береді."), [len(s), s.count(c), len(s) - s.count(c) - 1]), (f'"{c}" in s and len(s) > {len(s)}', E("`in` проверяет, есть ли символ в строке, но длина не больше самой себя.", "`in` таңбаның жолда бар-жоғын тексереді, бірақ ұзындық өзінен үлкен емес."), ["True", len(s), c]), (f's[0].upper() + s[1:{R.randint(3, 5)}]', E("Первая буква становится большой, к ней добавляется срез.", "Бірінші әріп бас әріпке айналады, оған қиынды қосылады."), [s[:4].upper(), s.capitalize(), s[:3], s[1:4].capitalize()])][k]
    return prog(R, f's = "{s}"\nprint({q[0]})', q[1], wrong=q[2])
@tpl("kc_sloop", 2)
def _(R):
    s = R.choice(WD); d_ = "".join(R.choice("abcxyz0123456789") for _ in range(7)); k = R.randrange(4)
    if k == 0: code, w = f's = "{s}"\nk = 0\nfor c in s:\n    if c in "aeiou":\n        k += 1\nprint(k)', [len(s) - sum(c in "aeiou" for c in s), len(s), len(set(s) & set("aeiou"))]; e_ = E("Программа считает гласные буквы a, e, i, o, u.", "Программа a, e, i, o, u дауысты әріптерін санайды.")
    elif k == 1: code, w = f's = "{d_}"\nt = ""\nfor c in s:\n    if c.isdigit():\n        t += c\nprint(t)', ["".join(c for c in d_ if not c.isdigit()), d_, str(sum(c.isdigit() for c in d_)), "".join(c for c in d_ if c.isdigit())[::-1]]; e_ = E("В `t` попадают только цифры, порядок сохраняется.", "`t`-ға тек цифрлар түседі, реті сақталады.")
    elif k == 2: code, w = f's = "{d_}"\nk = 0\nfor c in s:\n    if c.isdigit():\n        k += int(c)\nprint(k)', [sum(c.isdigit() for c in d_), sum(int(c) for c in d_ if c.isdigit()) + 1, "".join(c for c in d_ if c.isdigit())]; e_ = E("Складываются цифры строки.", "Жолдағы цифрлар қосылады.")
    else: x = s[:R.choice([4, 5])]; code, w = f's = "{x}"\nt = ""\nfor c in s:\n    t = c + t\nprint(t)', [x, x[1:] + x[0], "".join(sorted(x)), x[-1] + x[:-1]]; e_ = E("Каждый новый символ встаёт в начало, поэтому строка переворачивается.", "Әр жаңа таңба басына қойылады, сондықтан жол кері айналады.")
    return prog(R, code, e_, wrong=w)
@tpl("kc_list", 1)
def _(R):
    a = rl(R, 4, 1, 15); x, i = R.randint(16, 30), R.choice([0, 1, 2]); k = R.randrange(6); op = [f"a.append({x})", f"a.insert({i}, {x})", f"a.pop()", f"a.pop({i})", f"a.remove({a[i]})", f"a[{i}] = {x}"][k]; A = a[:]
    alts = [a + [x], a[:i] + [x] + a[i:], a[:-1], a[:i] + a[i + 1:], a[:i + 1] + [x] + a[i + 1:], a[1:], a[:i] + [x] + a[i + 1:], [x] + a, a]; e_ = [E("`append` добавляет элемент в конец.", "`append` элементті соңына қосады."), E(f"`insert({i}, x)` ставит элемент так, что его номер станет {i}.", f"`insert({i}, x)` элементті нөмірі {i} болатындай орналастырады."), E("`pop()` без номера убирает последний элемент.", "Нөмірсіз `pop()` соңғы элементті алып тастайды."), E(f"`pop({i})` убирает элемент с номером {i}, счёт от 0.", f"`pop({i})` нөмірі {i} элементті алып тастайды, санау 0-ден басталады."), E("`remove` убирает элемент по значению, а не по номеру.", "`remove` элементті нөмірі бойынша емес, мәні бойынша алып тастайды."), E(f"Меняется элемент с номером {i}.", f"Нөмірі {i} элемент өзгереді.")][k]
    return prog(R, f"a = {a}\n{op}\nprint(a)", e_, wrong=[str(z) for z in alts])
@tpl("kc_lget", 1)
def _(R):
    a = rl(R, 6, 1, 30); i, j = R.randint(0, 2), R.randint(3, 5); k = R.randrange(7); e_ = [f"a[{i}] + a[{j}]", f"a[-{i + 1}]", f"a[{i}:{j}]", f"len(a) + a[{i}]", "max(a) - min(a)", f"sum(a[:{i + 2}])", f"a[{i}] + a[-{i + 1}]"][k]; v = eval(e_, {}, {"a": a}); w = [[a[i - 1] + a[j - 1], a[i + 1] + a[(j + 1) % 6], i + j], [a[i], a[-(i + 2)], a[-i] if i else a[0], i + 1], [a[i:j + 1], a[i + 1:j], a[i + 1:j + 1], a[i - 1:j] if i else a[1:j + 1]], [len(a) + i, 5 + a[i], len(a) + a[i + 1], a[i]], [max(a), a[-1] - a[0], max(a) + min(a), len(a)], [sum(a[:i + 1]), sum(a[:i + 3]), sum(a), a[i + 2]], [a[i] + a[i + 1], 2 * a[i], a[i] + a[-(i + 2)]]][k]
    return prog(R, f"a = {a}\nprint({e_})", IDX + (E(" `sum`, `max`, `min` и `len` дают сумму, наибольшее, наименьшее и количество.", " `sum`, `max`, `min` және `len` қосындыны, ең үлкенін, ең кішісін және санын береді.") if k in (3, 4, 5) else E("", "")), wrong=[str(x) for x in w])
@tpl("kc_lloop", 2)
def _(R):
    a = rl(R, R.choice([5, 6]), 1, 20); t = sorted(a)[len(a) // 2]; k = R.randrange(6); code = [f"a = {a}\ns = 0\nfor x in a:\n    if x > {t}:\n        s += x\nprint(s)", f"a = {a}\nk = 0\nfor x in a:\n    if x % 2 == 0:\n        k += 1\nprint(k)", f"a = {a}\nm = a[0]\nfor x in a:\n    if x < m:\n        m = x\nprint(m)", f"a = {a}\ns = 0\nfor i in range(0, len(a), 2):\n    s += a[i]\nprint(s)", f"a = {a}\nk = 0\nfor i in range(1, len(a)):\n    if a[i] > a[i - 1]:\n        k += 1\nprint(k)", f"a = {a}\nm = 0\nfor i in range(len(a)):\n    if a[i] > a[m]:\n        m = i\nprint(m)"][k]
    w = [[sum(x for x in a if x >= t), sum(x > t for x in a), sum(a), sum(x for x in a if x < t)], [sum(x for x in a if x % 2 == 0), sum(x % 2 for x in a), len(a)], [max(a), a[0], a.index(min(a)), a[-1]], [sum(a[1::2]), sum(a), sum(a[2::2]), sum(range(0, len(a), 2))], [sum(a[i] < a[i - 1] for i in range(1, len(a))), len(a) - 1, sum(a[i] > a[i - 1] for i in range(1, len(a))) + 1], [max(a), a.index(max(a)) + 1, a.index(min(a)), len(a) - 1]][k]
    e_ = [E(f"Складываются элементы больше {t}: ", f"{t} санынан үлкен элементтер қосылады: ") + ", ".join(str(x) for x in a if x > t) + ".", E("Считаются чётные элементы.", "Жұп элементтер саналады."), E("Ищется наименьший элемент.", "Ең кіші элемент ізделеді."), E("Складываются элементы с номерами 0, 2, 4.", "Нөмірлері 0, 2, 4 болатын элементтер қосылады."), E("Считаются элементы, которые больше предыдущего.", "Алдыңғысынан үлкен элементтер саналады."), E("Ищется номер наибольшего элемента, а не он сам.", "Ең үлкен элементтің өзі емес, нөмірі ізделеді.")][k]
    return prog(R, code, e_, wrong=w)
@tpl("kc_2d", 3)
def _(R):
    m = [rl(R, 3, 1, 9, True) for _ in range(3)]; k = R.randrange(6); i, j = R.sample([0, 1, 2], 2); src = "a = [" + ",\n     ".join(map(str, m)) + "]\n"; code = [f"print(a[{i}][{j}])", f"print(sum(a[{i}]))", "s = 0\nfor i in range(3):\n    s += a[i][i]\nprint(s)", f"s = 0\nfor i in range(3):\n    s += a[i][{j}]\nprint(s)", "s = 0\nfor i in range(3):\n    s += a[i][2 - i]\nprint(s)", f"print(len(a) + len(a[{i}]) + a[{j}][{i}])"][k]; col = lambda q: sum(r[q] for r in m); dg, ad = sum(m[q][q] for q in range(3)), sum(m[q][2 - q] for q in range(3))
    w = [[m[j][i], m[i][i], m[j][j], m[i - 1][j - 1]], [col(i), sum(m[j]), dg], [ad, sum(m[0]), col(0), sum(map(sum, m))], [sum(m[j]), col(i), dg], [dg, sum(m[2]), col(2)], [6 + m[i][j], 9 + m[j][i], 3 + m[j][i]]][k]
    return prog(R, src + code, [E("Первый индекс это номер строки, второй это номер столбца, счёт от 0.", "Бірінші индекс жолдың, екіншісі бағанның нөмірі, санау 0-ден басталады."), E(f"Это сумма строки с номером {i}.", f"Бұл нөмірі {i} жолдың қосындысы."), E("Складывается главная диагональ.", "Бас диагональ қосылады."), E(f"Складывается столбец с номером {j}.", f"Нөмірі {j} баған қосылады."), E("Складывается побочная диагональ.", "Қосалқы диагональ қосылады."), E("В таблице 3 строки, в каждой 3 элемента.", "Кестеде 3 жол, әр жолда 3 элемент бар.")][k], wrong=w)
@tpl("kc_comp", 2)
def _(R):
    n = R.randint(4, 6); a = rl(R, 5, 1, 12); t = sorted(a)[2]; k = R.randrange(5); c = R.randint(2, 4); e_ = [f"[i * {c} for i in range({n})]", f"[x for x in {a} if x > {t}]", f"[i ** 2 for i in range(1, {n})]", f"[x + {c} for x in {a[:4]}]", f"[x % {c} for x in {a}]"][k]; w = [[[i * c for i in range(1, n + 1)], [i * c for i in range(n + 1)], [i + c for i in range(n)], list(range(n))], [[x for x in a if x >= t], [x for x in a if x < t], sorted(x for x in a if x > t), [x for x in a if x <= t]], [[i * 2 for i in range(1, n)], [i ** 2 for i in range(1, n + 1)], [i ** 2 for i in range(n)], [i ** 2 for i in range(n - 1)]], [a[:4] + [c], [x * c for x in a[:4]], a[:4], [c] + a[:4]], [[x // c for x in a], [x for x in a if x % c == 0], [x % c for x in sorted(a)], [(x % c + 1) % c for x in a]]][k]
    return prog(R, f"a = {e_}\nprint(a)", E("Выражение слева вычисляется для каждого значения справа по порядку.", "Сол жақтағы өрнек оң жақтағы әр мән үшін ретімен есептеледі."), wrong=[str(x) for x in w])
@tpl("kc_sort", 1)
def _(R):
    a = rl(R, 5, 1, 30); k = R.randrange(6); code = ["a.sort()\nprint(a)", "a.sort(reverse=True)\nprint(a)", "a.reverse()\nprint(a)", "b = sorted(a)\nprint(a[0], b[0])", "a.sort()\nprint(a[1])", "a.sort()\nprint(a[-1] - a[0])"][k]; s = sorted(a); w = [[s[::-1], a[::-1], a, s[1:]], [s, a[::-1], a], [s[::-1], s, a], [f"{s[0]} {s[0]}", f"{a[0]} {a[0]}", f"{s[0]} {a[0]}", f"{a[0]} {s[-1]}"], [a[1], s[0], s[2], s[-2]], [a[-1] - a[0], s[-1], s[-1] + s[0]]][k]
    return prog(R, f"a = {a}\n{code}", [E("`sort` упорядочивает список по возрастанию.", "`sort` тізімді өсу ретімен реттейді."), E("`reverse=True` упорядочивает по убыванию.", "`reverse=True` кему ретімен реттейді."), E("`reverse` переворачивает список, но не сортирует.", "`reverse` тізімді кері айналдырады, бірақ сұрыптамайды."), E("`sorted` создаёт новый список, а старый не меняется.", "`sorted` жаңа тізім жасайды, ескісі өзгермейді."), E("После сортировки номер 1 у второго по величине снизу.", "Сұрыптаудан кейін 1 нөмірінде кішісінен санағанда екінші сан тұрады."), E("После сортировки первый элемент наименьший, последний наибольший.", "Сұрыптаудан кейін бірінші элемент ең кіші, соңғысы ең үлкен.")][k], wrong=[str(x) for x in w])
@tpl("kc_alias", 3)
def _(R):
    a = rl(R, 3, 1, 9); x = R.randint(10, 20); k = R.randrange(4); code = [f"a = {a}\nb = a\nb.append({x})\nprint(a)", f"a = {a}\nb = a[:]\nb.append({x})\nprint(a)", f"a = {a}\nb = a\nb[0] = {x}\nprint(a[0])", f"a = {a}\nb = a + [{x}]\na.pop()\nprint(len(a), len(b))"][k]; w = [[a, [x] + a, a[:2] + [x], [x]], [a + [x], [x] + a, a[:2], [x]], [a[0], a[1], a[2]], ["3 3", "2 3", "3 4", "4 4"]][k]
    return prog(R, code, [E("`b = a` не копирует список: оба имени указывают на один и тот же.", "`b = a` тізімді көшірмейді: екі атау да бір тізімді көрсетеді."), E("`a[:]` создаёт копию, поэтому `a` не меняется.", "`a[:]` көшірме жасайды, сондықтан `a` өзгермейді."), E("`b` и `a` это один и тот же список.", "`b` мен `a` бір тізім."), E("`a + [x]` создаёт новый список из четырёх элементов, а `pop` укорачивает только `a`.", "`a + [x]` төрт элементтен тұратын жаңа тізім жасайды, ал `pop` тек `a`-ны қысқартады.")][k], wrong=[str(z) for z in w])
@tpl("kc_dict", 3)
def _(R):
    ks = R.sample(["apple", "milk", "bread", "tea", "rice", "salt"], 3); v = rl(R, 3, 2, 30); x = R.randint(2, 9); k = R.randrange(5); d_ = "d = {" + ", ".join(f'"{a}": {b}' for a, b in zip(ks, v)) + "}\n"; code = [f'd["{ks[1]}"] += {x}\nprint(d["{ks[1]}"])', f'd["nan"] = {x}\nprint(len(d))', "print(sum(d.values()))", f'print("{ks[0]}" in d, {v[0]} in d)', f"s = 0\nfor k in d:\n    if d[k] > {sorted(v)[0]}:\n        s += d[k]\nprint(s)"][k]; w = [[v[1], x, v[0] + x, v[2] + x], [3, 5, x], [3, max(v), sum(v) - v[0]], ["True True", "False False", "False True"], [sum(v), sorted(v)[0], sorted(v)[2], 2]][k]
    return prog(R, d_ + code, [E("Значение по ключу увеличивается.", "Кілт бойынша мән артады."), E("Нового ключа в словаре не было, поэтому он добавляется.", "Сөздікте жаңа кілт болмаған, сондықтан ол қосылады."), E("`values()` даёт все значения.", "`values()` барлық мәндерді береді."), E("`in` ищет среди ключей, а не среди значений.", "`in` мәндердің емес, кілттердің ішінен іздейді."), E("Складываются значения, которые больше заданного числа.", "Берілген саннан үлкен мәндер қосылады.")][k], wrong=w)
@tpl("kc_split", 2)
def _(R):
    a = rl(R, 4, 1, 20); k = R.randrange(5); code = ["a = input().split()\nprint(len(a))", "a = list(map(int, input().split()))\nprint(sum(a))", "a = input().split()\nprint(a[0] + a[1])", "a = list(map(int, input().split()))\nprint(max(a))", 'a = input().split()\nprint("-".join(a))'][k]; j = " ".join(map(str, a)); w = [[len(j), sum(a), 3, 5], ["".join(map(str, a)), 4, max(a)], [a[0] + a[1], f"{a[0]} {a[1]}", f"{a[1]}{a[0]}"], [min(a), a[-1], max(map(str, a)), 4], ["".join(map(str, a)), j, "-".join(map(str, a[::-1])), "-" + j]][k]
    return prog(R, code, [E("`split` делит строку по пробелам на 4 части.", "`split` жолды бос орын бойынша 4 бөлікке бөледі."), E("`map(int, …)` превращает части в числа, затем они складываются.", "`map(int, …)` бөліктерді санға айналдырады, содан кейін олар қосылады."), E("Без `int` это строки, поэтому они склеиваются.", "`int` болмаса, бұл жолдар, сондықтан олар біріктіріледі."), E("Выбирается наибольшее число.", "Ең үлкен сан таңдалады."), E("`join` соединяет части через заданный знак.", "`join` бөліктерді берілген белгімен біріктіреді.")][k], inp=j, wrong=w)
@tpl("kc_pick", 2)
def _(R):
    Q = [("переворачивает строку `s`", "`s` жолын кері айналдырады", "s[::-1]", ["s[:-1]", "s[1:]", "s[-1]", "s[::1]"]), ("даёт последний символ строки `s`", "`s` жолының соңғы таңбасын береді", "s[-1]", ["s[len(s) - 2]", "s[0]", "s[:-1]", "s[1]"]), ("даёт строку `s` без первого символа", "`s` жолын бірінші таңбасынсыз береді", "s[1:]", ["s[:1]", "s[:-1]", "s[0:]", "s[2:]"]), ("даёт первые три символа строки `s`", "`s` жолының алғашқы үш таңбасын береді", "s[:3]", ["s[3]", "s[3:]", "s[1:3]", "s[:4]"]), ("проверяет, что строка `s` читается одинаково в обе стороны", "`s` жолының екі жақтан бірдей оқылатынын тексереді", "s == s[::-1]", ["s[0] == s[-1]", "s == s[:-1]", "s == s[1:]", "len(s) == len(s[::-1])"]), ("даёт символы строки `s` через один, начиная с первого", "`s` жолының таңбаларын біріншісінен бастап бір-бірден аттап береді", "s[::2]", ["s[2:]", "s[1::2]", "s[:2]", "s[::3]"]), ("даёт три последних символа строки `s`", "`s` жолының соңғы үш таңбасын береді", "s[-3:]", ["s[:-3]", "s[-3]", "s[3:]", "s[-4:]"])]
    ru, kk, r, w = R.choice(Q); tests = ["kazakhstan", "level", "anna", "abcdea", "python"]; f = lambda x: [eval(x, {}, {"s": t}) for t in tests]; assert all(f(x) != f(r) for x in w); ex = R.choice(tests[:4]); return which(R, E(f"Какое выражение {ru}?", f"Қай өрнек {kk}?"), r, w, E(f"Например, для `s = \"{ex}\"` получится `{eval(r, {}, {'s': ex})}`.", f"Мысалы, `s = \"{ex}\"` үшін `{eval(r, {}, {'s': ex})}` шығады."), key=r)
facts("kc_true", 1, """
+Первый элемент списка имеет номер 0. || Тізімнің бірінші элементінің нөмірі 0.
+Строку нельзя изменить по одному символу, можно только создать новую. || Жолдың бір таңбасын өзгертуге болмайды, тек жаңа жол жасауға болады.
+Список может хранить значения разных типов. || Тізімде әртүрлі типті мәндер сақтауға болады.
+`a[-1]` это последний элемент списка `a`. || `a[-1]` дегеніміз `a` тізімінің соңғы элементі.
+Кортеж нельзя изменить после создания. || Кортежді жасағаннан кейін өзгертуге болмайды.
+`len(a)` возвращает число элементов. || `len(a)` элементтер санын қайтарады.
-Последний элемент списка из пяти чисел имеет номер 5. || Бес саннан тұратын тізімнің соңғы элементінің нөмірі 5.
-`append` добавляет элемент в начало списка. || `append` элементті тізімнің басына қосады.
-Срез `s[1:3]` содержит три символа. || `s[1:3]` қиындысында үш таңба бар.
-`remove(3)` удаляет элемент с номером 3. || `remove(3)` нөмірі 3 элементті жояды.
-В словаре могут быть два одинаковых ключа. || Сөздікте екі бірдей кілт бола алады.
-`sorted(a)` меняет сам список `a`. || `sorted(a)` `a` тізімінің өзін өзгертеді.
""")
