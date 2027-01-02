"""Agreement after numbers: Russian noun forms and Kazakh case endings.

Templates are written with the genitive plural after a number ("4 минут") and any
ending after a Kazakh number ("7-ге"). These functions put the right form in."""
import re

# genitive plural: nominative singular, accusative singular, genitive singular
RU = {k: (a, b, c) for k, a, b, c in (x.split() for x in """
минут минута минуту минуты
секунд секунда секунду секунды
часов час час часа
дней день день дня
недель неделя неделю недели
месяцев месяц месяц месяца
лет год год года
копий копия копию копии
учеников ученик ученика ученика
студентов студент студента студента
девочек девочка девочку девочки
мальчиков мальчик мальчика мальчика
человек человек человека человека
рабочих рабочий рабочего рабочих
станков станок станок станка
деталей деталь деталь детали
ламп лампа лампу лампы
чисел число число числа
долларов доллар доллар доллара
миль миля милю мили
шаров шар шар шара
билетов билет билет билета
друзей друг друга друга
спортсменов спортсмен спортсмена спортсмена
физиков физик физика физика
биологов биолог биолога биолога
голов гол гол гола
ног нога ногу ноги
попытках попытке попытке попытках
жителей житель жителя жителя
добровольцев доброволец добровольца добровольца
клеток клетка клетку клетки
страниц страница страницу страницы
книг книга книгу книги
тетрадей тетрадь тетрадь тетради
ручек ручка ручку ручки
коробок коробка коробку коробки
метров метр метр метра
километров километр километр километра
сантиметров сантиметр сантиметр сантиметра
граммов грамм грамм грамма
килограммов килограмм килограмм килограмма
литров литр литр литра
градусов градус градус градуса
рублей рубль рубль рубля
автобусов автобус автобус автобуса
машин машина машину машины
сторон сторона сторону стороны
вершин вершина вершину вершины
частей часть часть части
раз раз раз раза
порций порция порцию порции
яблок яблоко яблоко яблока
стульев стул стул стула
рядов ряд ряд ряда
мест место место места
вопросов вопрос вопрос вопроса
сообщений сообщение сообщение сообщения
поездок поездка поездку поездки
занятий занятие занятие занятия
плиток плитка плитку плитки
кубиков кубик кубик кубика
деревьев дерево дерево дерева
этажей этаж этаж этажа
ступенек ступенька ступеньку ступеньки
витков виток виток витка
колебаний колебание колебание колебания
оборотов оборот оборот оборота
электронов электрон электрон электрона
протонов протон протон протона
нейтронов нейтрон нейтрон нейтрона
нуклонов нуклон нуклон нуклона
атомов атом атом атома
вариантов вариант вариант варианта
стаканов стакан стакан стакана
молекул молекула молекулу молекулы
сперматозоидов сперматозоид сперматозоид сперматозоида
хромосом хромосома хромосому хромосомы
делений деление деление деления
""".strip().splitlines())}
GEN = {"из", "около", "до", "от", "больше", "меньше", "среди", "для", "у", "менее", "более", "среднее", "сумма", "масса", "массы", "выборке", "ценой", "длина", "площадь", "после", "вместо", "без", "длиной", "длиною", "высотой", "весом", "массой", "выборка", "с", "объёмом", "группа", "расщепления", "сгорания", "образования"}
NUM = r"(\d+(?:[.,]\d+)?|\$\d+(?:(?:\.|\{,\})\d+)?\$|(?<== )\d+\$)"
_ru = re.compile(r"(?:(\S+)\s+)?" + NUM + r"([ \u00a0])(" + "|".join(sorted(RU, key=len, reverse=True)) + r")\b")
_before = re.compile(r"(\S+)\s+" + NUM + r" [а-яё]+")
def _prep(m):
    """The word that rules the case. After "и" it is the one before the number that came earlier: "из 3 мальчиков и 4 девочек"."""
    prev = m[1]
    if (prev or "").lower() != "и": return prev
    last = None
    for x in _before.finditer(m.string, 0, m.start(1)):
        if x[1].lower() != "и": last = x[1]
    return last or "из"
def _rf(m):
    prev, num, w = m[1], m[2], m[4]; rule = _prep(m); n = num.strip("$").replace("{,}", ".").replace(",", "."); nom, acc, gen = RU[w]; head = (prev + " " if prev else "") + num + m[3]
    if "." in n: return head + (w if w == "попытках" else gen)
    k = int(n); one = k % 10 == 1 and k % 100 != 11; few = k % 10 in (2, 3, 4) and k % 100 not in (12, 13, 14)
    if w == "попытках": return head + (nom if one else w)
    if (rule or "").lower().strip("«(,.:;") in GEN: return head + (gen if one and w != "рабочих" else "рабочего" if one else w)
    if w == "лет": return head + ("год" if one else "года" if few else "лет")
    return head + (("рабочего" if w == "рабочих" else acc) if one and rule and rule.lower() in ("за", "через", "в", "на", "наберут", "выбрать", "выбирают", "выбрали", "взять", "опросили") else nom if one else gen if few else w)
def ru(s): return _ru.sub(_rf, s)

# Kazakh: last spoken word of a number decides vowel harmony and the first consonant.
ONES = {1: "бір", 2: "екі", 3: "үш", 4: "төрт", 5: "бес", 6: "алты", 7: "жеті", 8: "сегіз", 9: "тоғыз"}
TENS = {1: "он", 2: "жиырма", 3: "отыз", 4: "қырық", 5: "елу", 6: "алпыс", 7: "жетпіс", 8: "сексен", 9: "тоқсан"}
def word(n):
    if n == 0: return "нөл"
    if n % 10: return ONES[n % 10]
    if n % 100: return TENS[n // 10 % 10]
    if n % 1000: return "жүз"
    return "мың" if n % 10 ** 6 else "миллион"
VOW, SOFT = set("аәеёиіоөуұүыэюя"), set("әеіөүиэ")
def soft(w):
    for c in reversed(w):
        if c in VOW and c != "у" and c != "и": return c in SOFT
    return True
def ends(w, case):
    e, c = soft(w), w[-1]; v = c in VOW; hard = c in "птксшщчцхқф" ; nas = c in "мнң"
    if case == "dat": return ("ке" if e else "қа") if hard or c in "бвгд" else ("ге" if e else "ға")
    if case == "acc": return ("ні" if e else "ны") if v else (("ті" if e else "ты") if hard else ("ді" if e else "ды"))
    if case == "gen": return ("нің" if e else "ның") if v or nas else (("тің" if e else "тың") if hard else ("дің" if e else "дың"))
    if case == "abl": return ("нен" if e else "нан") if nas else (("тен" if e else "тан") if hard else ("ден" if e else "дан"))
    if case == "loc": return ("те" if e else "та") if hard else ("де" if e else "да")
    if case == "pos": return ("сі" if e else "сы") if v else ("і" if e else "ы")
    if case == "attr": return ("тегі" if e else "тағы") if hard else ("дегі" if e else "дағы")
CASE = {**{x: "dat" for x in ("ге", "ға", "ке", "қа")}, **{x: "acc" for x in ("ні", "ны", "ді", "ды", "ті", "ты")}, **{x: "gen" for x in ("нің", "ның", "дің", "дың", "тің", "тың")}, **{x: "abl" for x in ("ден", "дан", "тен", "тан", "нен", "нан")}, **{x: "loc" for x in ("де", "да", "те", "та")}, **{x: "pos" for x in ("сі", "сы", "і", "ы")}, **{x: "attr" for x in ("дегі", "дағы", "тегі", "тағы")}}
_kk = re.compile(r"(?<![\d.,])(\$?-?)(\d+)(\$?)-(" + "|".join(sorted(CASE, key=len, reverse=True)) + r")(?![а-яәіңғүұқөһ])")
def kk(s): return _kk.sub(lambda m: f"{m[1]}{m[2]}{m[3]}-{ends(word(int(m[2])), CASE[m[4]])}", s)

_en = re.compile(r"(?<![\d.,])1 (minutes|hours|days|weeks|months|years|students|seconds|meters|kilometers|centimeters|grams|kilograms|liters|parts|machines|workers|people|degrees|units|dollars|copies|balls|goals|attempts)\b")
EN = {"people": "person", "copies": "copy"}
def en(s): return _en.sub(lambda m: "1 " + EN.get(m[1], m[1][:-1]), s)
def agree(s, lang): return (en, ru, kk)[lang](s)
