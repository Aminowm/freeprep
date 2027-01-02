"""Chemistry, part 2: the atom, the periodic table, chemical bonds."""
from .chem import *
WH = lambda en, ru, kk: T3(en, ru, kk)
# ---- the atom ----
ISO = [("H", 1), ("H", 2), ("H", 3), ("He", 3), ("He", 4), ("Li", 6), ("Li", 7), ("Be", 9), ("B", 10), ("B", 11), ("C", 12), ("C", 13), ("C", 14), ("N", 14), ("N", 15), ("O", 16), ("O", 17), ("O", 18), ("F", 19), ("Ne", 20), ("Ne", 22), ("Na", 23), ("Na", 24), ("Mg", 24), ("Mg", 25), ("Mg", 26), ("Al", 27), ("Si", 28), ("Si", 29), ("Si", 30), ("P", 31), ("P", 32), ("S", 32), ("S", 34), ("Cl", 35), ("Cl", 37), ("Ar", 36), ("Ar", 40), ("K", 39), ("K", 40), ("K", 41), ("Ca", 40), ("Ca", 44), ("Ti", 48), ("V", 51), ("Cr", 52), ("Mn", 55), ("Fe", 54), ("Fe", 56), ("Co", 59), ("Co", 60), ("Ni", 58), ("Cu", 63), ("Cu", 65), ("Zn", 64), ("Zn", 66), ("Br", 79), ("Br", 81), ("Kr", 84), ("Ag", 107), ("Ag", 109), ("I", 127), ("I", 131), ("Ba", 137), ("Au", 197), ("Pb", 207)]
IONS = [("Li", 1), ("Na", 1), ("K", 1), ("Be", 2), ("Mg", 2), ("Ca", 2), ("Al", 3), ("F", -1), ("Cl", -1), ("Br", -1), ("O", -2), ("S", -2), ("N", -3), ("P", -3), ("Fe", 2), ("Fe", 3), ("Cu", 2), ("Zn", 2), ("Ag", 1), ("Mn", 2), ("Cr", 3), ("Ni", 2), ("Ba", 2), ("I", -1)]
nu = lambda s, a, q="": rf"$\mathrm{{^{{{a}}}_{{{EL[s].z}}}{s}{'^{' + q + '}' if q else ''}}}$"
@tpl("qa_parts", 1)
def _(R):
    s, a = R.choice(ISO); z = EL[s].z; w = R.choice("npe"); v = a - z if w == "n" else z
    t = {"n": ("neutrons", "нейтронов", "нейтрон"), "p": ("protons", "протонов", "протон"), "e": ("electrons", "электронов", "электрон")}[w]
    return an(R, L(f"How many {t[0]} does a neutral atom {nu(s, a)} have?", f"Сколько {t[1]} в нейтральном атоме {nu(s, a)}?", f"{nu(s, a)} бейтарап атомында неше {t[2]} бар?"), v, [a, z if w == "n" else a - z, a + z, v + 1], L(f"The lower number is the number of protons, {z}. A neutral atom has as many electrons. The upper number counts protons and neutrons: ", f"Нижнее число показывает число протонов, {z}. Электронов в нейтральном атоме столько же. Верхнее число равно сумме протонов и нейтронов: ", f"Төменгі сан протондар санын көрсетеді: {z}. Бейтарап атомда электрон саны да сондай. Жоғарғы сан протондар мен нейтрондардың қосындысына тең: ") + f"$N = {a} - {z} = {a - z}$.") if v else None
@tpl("qa_ion", 1)
def _(R):
    s, q = R.choice(IONS); z = EL[s].z; f = ion(s, q)
    return an(R, WH(f"How many electrons does the ion `{f}` have?", f"Сколько электронов в ионе `{f}`?", f"`{f}` ионында неше электрон бар?"), z - q, [z, z + q, z - q + 1 if z - q + 1 != z else z + 2, z - q - 1], L(f"The atom of {EL[s].en} has {z} electrons. ", f"В атоме {EL[s].rug} {z} электронов. ".replace("1 электронов", "1 электрон") if z % 10 != 1 or z == 11 else f"Число электронов в атоме {EL[s].rug} равно {z}. ", f"{cap(EL[s].kk)} атомында {z} электрон бар. ") + (L(f"A positive ion has lost {q}: ", f"Положительный ион потерял {q}: ", f"Оң ион {q} электрон жоғалтқан: ") if q > 0 else L(f"A negative ion has gained {-q}: ", f"Отрицательный ион принял {-q}: ", f"Теріс ион {-q} электрон қосып алған: ")) + f"${z} {'-' if q > 0 else '+'} {abs(q)} = {z - q}$.")
cap = lambda s: s[:1].upper() + s[1:]
@tpl("qa_conf", 2)
def _(R):
    z = R.choice([x for x in range(5, 37)]); e = BYZ[z]; c = config(z)
    def alt(k): return cf(config(k))
    ws = [alt(k) for k in R.sample([k for k in range(max(3, z - 3), min(36, z + 3) + 1) if k != z], 3)]
    if z in (24, 29): ws[0] = cf([(n, l, k + 1 if (n, l) == (4, "s") else k - 1 if (n, l) == (3, "d") else k) for n, l, k in c])
    if R.random() < .5: return mc(L(f"Which is the ground-state electron configuration of {e.en} (Z = {z})?", f"Какая электронная формула у атома {e.rug} (Z = {z}) в основном состоянии?", f"{cap(e.kk)} атомының (Z = {z}) негізгі күйдегі электрондық формуласы қандай?"), cf(c), ws, L(f"The atom has {z} electrons. They fill the sublevels in the order 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p.", f"В атоме {z} электронов, они заполняют подуровни в порядке 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p.".replace("21 электронов", "21 электрон").replace("31 электронов", "31 электрон"), f"Атомда {z} электрон бар, олар деңгейшелерді 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p ретімен толтырады.") + (L(" In chromium and copper one electron moves from 4s to 3d, because a half-filled or a full 3d sublevel is more stable.", " У хрома и меди один электрон переходит с 4s на 3d: наполовину или полностью заполненный 3d-подуровень устойчивее.", " Хром мен мыста бір электрон 4s-тен 3d-ге ауысады: жартылай немесе толық толған 3d деңгейшесі тұрақтырақ.") if z in (24, 29) else ""))
    near_ = [BYZ[k] for k in range(max(1, z - 4), min(36, z + 4) + 1) if k != z]
    return mc(L(f"The electron configuration of an atom is {cf(c)}. Which element is it?", f"Электронная формула атома {cf(c)}. Какой это элемент?", f"Атомның электрондық формуласы {cf(c)}. Бұл қай элемент?"), e.name, [x.name for x in R.sample(near_, 3)], L("Add the upper numbers: ", "Сложите верхние числа: ", "Жоғарғы сандарды қосыңыз: ") + f"${' + '.join(str(k) for *_, k in c)} = {z}$." + L(f" The element number {z} is {e.en}.", f" Элемент с номером {z}: {e.ru}.", f" Реттік нөмірі {z} элемент: {e.kk}."))
@tpl("qa_outer", 1)
def _(R):
    z = R.choice([x for x in range(3, 37) if maingroup(x)]); e = BYZ[z]; v = maingroup(z)
    return mc(L(f"How many electrons are in the outer shell of an atom of {e.en} (Z = {z})?", f"Сколько электронов на внешнем уровне атома {e.rug} (Z = {z})?", f"{cap(e.kk)} атомының (Z = {z}) сыртқы деңгейінде неше электрон бар?"), v, [x for x in R.sample(range(1, 9), 8) if x != v][:3], L("The electrons lie in the shells like this: ", "Электроны распределены по уровням так: ", "Электрондар деңгейлерге былай бөлінеді: ") + f"${' + '.join(map(str, shells(z)))} = {z}$." + L(" The last number is the outer shell.", " Последнее число относится к внешнему уровню.", " Соңғы сан сыртқы деңгейге жатады."))
@tpl("qa_unpair", 3)
def _(R):
    z = R.choice(range(3, 37)); e = BYZ[z]; c = config(z); v = unpaired(c)
    return mc(L(f"How many unpaired electrons does an atom of {e.en} (Z = {z}) have in its ground state?", f"Сколько неспаренных электронов в атоме {e.rug} (Z = {z}) в основном состоянии?", f"{cap(e.kk)} атомында (Z = {z}) негізгі күйде неше жұптаспаған электрон бар?"), v, [x for x in (R.sample([0, 1, 2, 3, 4, 5], 6) + [6]) if x != v][:3], L("Configuration: ", "Электронная формула: ", "Электрондық формуласы: ") + cf(c) + L(". Electrons first take separate orbitals of a sublevel (s has 1, p has 3, d has 5), and only then form pairs.", ". Электроны сначала занимают отдельные орбитали подуровня (у s одна, у p три, у d пять) и только потом образуют пары.", ". Электрондар алдымен деңгейшенің бөлек орбитальдарын алады (s-те біреу, p-де үшеу, d-де бесеу), содан кейін ғана жұптасады."), keep=0)
@tpl("qa_iso_e", 2)
def _(R):
    g = R.choice([10, 18, 2, 36]); pool = [(s, q) for s, q in IONS if EL[s].z - q == g]; s, q = R.choice(pool); rest = [(x, y) for x, y in IONS if EL[x].z - y != g]
    return mc(WH(f"Which particle has the same electron configuration as an atom of {BYZ[g].en}?", f"Какая частица имеет такую же электронную конфигурацию, как атом {BYZ[g].rug}?", f"Қай бөлшектің электрондық конфигурациясы {BYZ[g].kk} атомымен бірдей?"), ce(ion(s, q)), [ce(ion(*x)) for x in R.sample(rest, 3)], L(f"{cap(BYZ[g].en)} has {g} electrons. ", f"В атоме {BYZ[g].rug} {g} электронов. ".replace("2 электронов", "2 электрона"), f"{cap(BYZ[g].kk)} атомында {g} электрон бар. ") + f"{ce(ion(s, q))}: ${EL[s].z} {'-' if q > 0 else '+'} {abs(q)} = {g}$.")
@tpl("qa_mean", 2)
def _(R):
    s, a, b = R.choice([("Cl", 35, 37), ("Cu", 63, 65), ("B", 10, 11), ("Br", 79, 81), ("Ga", 69, 71), ("Ag", 107, 109), ("Li", 6, 7), ("X", 20, 22), ("X", 50, 52), ("X", 24, 26), ("X", 85, 87)]); p = R.choice([20, 25, 30, 40, 50, 60, 70, 75, 80]); v = F(a * p + b * (100 - p), 100)
    return mc(L(f"A sample contains {p}% of atoms with the mass number {a} and {100 - p}% of atoms of the same element with the mass number {b}. What is the average relative atomic mass in this sample?", f"В образце элемента у {p} % атомов массовое число {a}, у остальных {b}. Чему равна средняя относительная атомная масса в этом образце?", f"Элемент үлгісіндегі атомдардың {p} %-ының массалық саны {a}, қалған атомдарынікі {b}. Осы үлгідегі орташа салыстырмалы атомдық масса неге тең?"), m_(v), [m_(x) for x in (F(a * (100 - p) + b * p, 100), F(a + b, 2), a, b, v + F(1, 2)) if x != v][:3], rf"$\frac{{{a} \cdot {p} + {b} \cdot {100 - p}}}{{100}} = {n_(v)}$.")
@tpl("qa_isotope", 2)
def _(R):
    s, a = R.choice([x for x in ISO if x[0] != "H"]); z = EL[s].z; n = a - z; w = R.choice([0, 1, 2]); q = lambda z_, a_: L(f"{z_} protons and {a_ - z_} neutrons", f"{z_} {prot(z_)} и {a_ - z_} {neut(a_ - z_)}", f"{z_} протон және {a_ - z_} нейтрон")
    b = a + R.choice([1, 2, -1]); r = (z, b)
    return mc(L(f"The nucleus of an atom has {z} protons and {n} neutrons. Which nucleus belongs to another isotope of the same element?", f"В ядре атома {z} {prot(z)} и {n} {neut(n)}. Какое ядро принадлежит другому изотопу того же элемента?", f"Атом ядросында {z} протон және {n} нейтрон бар. Қай ядро осы элементтің басқа изотопына жатады?"), q(*r), [q(z + 1, a), q(z - 1, a), q(z + 1, a + 1), q(n, a) if n != z else q(z + 2, a)], L("Isotopes have the same number of protons and different numbers of neutrons.", "У изотопов одинаковое число протонов и разное число нейтронов.", "Изотоптарда протон саны бірдей, нейтрон саны әртүрлі."))
def plu(n, a, b, c): return a if n % 10 == 1 and n % 100 != 11 else b if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else c
prot, neut, elec = [lambda n, w=w: plu(n, w, w + "а", w + "ов") for w in ("протон", "нейтрон", "электрон")]
@tpl("qa_find", 2)
def _(R):
    s, q = R.choice(IONS); z = EL[s].z; A = next(a for x, a in ISO if x == s); e_ = z - q; n = A - z
    near_ = [x for x in EL.values() if x.sym != s and abs(x.z - z) <= 4]
    if len(near_) < 3: return None
    return mc(L(f"A particle has {n} neutrons, {e_} electrons, and the mass number {A}. What is it?", f"Частица содержит {n} {neut(n)} и {e_} {elec(e_)}, её массовое число {A}. Что это за частица?", f"Бөлшекте {n} нейтрон және {e_} электрон бар, массалық саны {A}. Бұл қандай бөлшек?"), ce(ion(s, q)), [ce(ion(s, -q)), ce(ion(BYZ[e_].sym, q)) if e_ in BYZ else None, ce(ion(R.choice(near_).sym, q)), ce(s)], L("Number of protons: ", "Число протонов: ", "Протондар саны: ") + f"${A} - {n} = {z}$, " + L(f"so the element is {EL[s].en}. ", f"это {EL[s].ru}. ", f"яғни бұл {EL[s].kk}. ") + L("The charge is the number of protons minus the number of electrons: ", "Заряд равен числу протонов минус число электронов: ", "Заряд протондар саны мен электрондар санының айырмасына тең: ") + f"${z} - {e_} = {q}$.")
deck("qa_deck", 1, """
How many electrons can the third shell hold at most? | 18 | 8 ;; 10 ;; 32 | The n-th shell holds up to $2n^2$ electrons: $2 \\cdot 3^2 = 18$.
Какое наибольшее число электронов может быть на третьем уровне? | 18 | 8 ;; 10 ;; 32 | На уровне с номером n помещается до $2n^2$ электронов: $2 \\cdot 3^2 = 18$.
Үшінші деңгейде ең көбі неше электрон бола алады? | 18 | 8 ;; 10 ;; 32 | n-деңгейге $2n^2$ электронға дейін сыяды: $2 \\cdot 3^2 = 18$.
How many electrons can the second shell hold at most? | 8 | 2 ;; 6 ;; 18 | $2 \\cdot 2^2 = 8$: two on 2s and six on 2p.
Какое наибольшее число электронов может быть на втором уровне? | 8 | 2 ;; 6 ;; 18 | $2 \\cdot 2^2 = 8$: два на 2s и шесть на 2p.
Екінші деңгейде ең көбі неше электрон бола алады? | 8 | 2 ;; 6 ;; 18 | $2 \\cdot 2^2 = 8$: екеуі 2s-те, алтауы 2p-де.
How many orbitals are there in a d sublevel? | 5 | 1 ;; 3 ;; 7 | An s sublevel has 1 orbital, p has 3, d has 5, f has 7.
Сколько орбиталей на d-подуровне? | 5 | 1 ;; 3 ;; 7 | На s-подуровне 1 орбиталь, на p 3, на d 5, на f 7.
d деңгейшесінде неше орбиталь бар? | 5 | 1 ;; 3 ;; 7 | s деңгейшесінде 1 орбиталь, p-де 3, d-де 5, f-те 7.
What shape does a p orbital have? | A dumbbell | A sphere ;; A cube ;; A ring | An s orbital is a sphere, a p orbital looks like a dumbbell.
Какую форму имеет p-орбиталь? | Гантели | Шара ;; Куба ;; Кольца | s-орбиталь имеет форму шара, p-орбиталь форму гантели.
p орбиталінің пішіні қандай? | Гантель тәрізді | Шар тәрізді ;; Куб тәрізді ;; Сақина тәрізді | s орбиталі шар тәрізді, p орбиталі гантель тәрізді.
What do the isotopes of one element have in common? | The number of protons | The number of neutrons ;; The mass number ;; The mass of the nucleus | The number of protons decides which element it is. Isotopes differ in the number of neutrons.
Что одинаково у изотопов одного элемента? | Число протонов | Число нейтронов ;; Массовое число ;; Масса ядра | Число протонов определяет элемент. Изотопы отличаются числом нейтронов.
Бір элементтің изотоптарында не бірдей болады? | Протондар саны | Нейтрондар саны ;; Массалық саны ;; Ядросының массасы | Элементті протондар саны анықтайды. Изотоптар нейтрон санымен ерекшеленеді.
Where is almost all the mass of an atom? | In the nucleus | In the electrons ;; In the outer shell ;; Evenly in the whole atom | A proton is about 1836 times heavier than an electron, so the nucleus holds almost all the mass.
Где сосредоточена почти вся масса атома? | В ядре | В электронах ;; На внешнем уровне ;; Равномерно по всему атому | Протон примерно в 1836 раз тяжелее электрона, поэтому почти вся масса находится в ядре.
Атомның массасы түгелге жуық қай жерінде жинақталған? | Ядросында | Электрондарында ;; Сыртқы деңгейінде ;; Бүкіл атомға біркелкі тараған | Протон электроннан шамамен 1836 есе ауыр, сондықтан массаның түгелге жуығы ядрода.
Why do chlorine-35 and chlorine-37 react in the same way? | They have the same electron configuration | They have the same mass ;; They have the same number of neutrons ;; Their nuclei have the same size | Chemical properties depend on the electrons, and isotopes have the same number of them.
Почему хлор-35 и хлор-37 вступают в одни и те же реакции? | У них одинаковое строение электронной оболочки | У них одинаковая масса ;; У них одинаковое число нейтронов ;; У их ядер одинаковый размер | Химические свойства зависят от электронов, а их у изотопов поровну.
Неліктен хлор-35 пен хлор-37 бірдей реакцияларға түседі? | Электрон қабатының құрылысы бірдей | Массалары бірдей ;; Нейтрон саны бірдей ;; Ядроларының өлшемі бірдей | Химиялық қасиет электрондарға байланысты, ал изотоптарда электрон саны тең.
What is the charge of a nucleus equal to? | The number of protons | The mass number ;; The number of neutrons ;; The number of outer electrons | Neutrons have no charge, so only protons count.
Чему равен заряд ядра? | Числу протонов | Массовому числу ;; Числу нейтронов ;; Числу внешних электронов | У нейтронов нет заряда, поэтому считаются только протоны.
Ядро заряды неге тең? | Протондар санына | Массалық санға ;; Нейтрондар санына ;; Сыртқы электрондар санына | Нейтронның заряды жоқ, сондықтан тек протондар есептеледі.
Which sublevel is filled right after 4s? | 3d | 4p ;; 4d ;; 3p | The energy of 3d is a little higher than that of 4s, so the order is 3p, 4s, 3d, 4p.
Какой подуровень заполняется сразу после 4s? | 3d | 4p ;; 4d ;; 3p | Энергия 3d немного выше, чем 4s, поэтому порядок такой: 3p, 4s, 3d, 4p.
4s-тен кейін бірден қай деңгейше толады? | 3d | 4p ;; 4d ;; 3p | 3d энергиясы 4s-тен сәл жоғары, сондықтан реті: 3p, 4s, 3d, 4p.
How many electrons fit into one orbital at most? | 2 | 1 ;; 6 ;; 8 | Two electrons with opposite spins share an orbital (Pauli principle).
Сколько электронов помещается на одной орбитали? | 2 | 1 ;; 6 ;; 8 | На орбитали могут быть два электрона с противоположными спинами (принцип Паули).
Бір орбитальға ең көбі неше электрон сыяды? | 2 | 1 ;; 6 ;; 8 | Бір орбитальда спиндері қарама-қарсы екі электрон бола алады (Паули принципі).
""".replace("\\\\", "\\"))
truth("qa_true", 2, """
+ An atom is electrically neutral because it has as many electrons as protons.
+ Атом электронейтрален, потому что электронов в нём столько же, сколько протонов.
+ Атомда электрон саны протон санына тең болғандықтан, ол электрлік бейтарап.
+ The atomic number is equal to the number of protons.
+ Порядковый номер элемента равен числу протонов.
+ Элементтің реттік нөмірі протондар санына тең.
+ The number of the period is equal to the number of shells that contain electrons.
+ Номер периода равен числу энергетических уровней, на которых есть электроны.
+ Период нөмірі электрондары бар энергетикалық деңгейлер санына тең.
+ A negative ion has more electrons than protons.
+ В отрицательном ионе электронов больше, чем протонов.
+ Теріс ионда электрон саны протон санынан көп.
+ Isotopes of an element have different masses.
+ У изотопов одного элемента разные массы.
+ Бір элемент изотоптарының массалары әртүрлі.
- The mass number is the sum of protons and electrons.
- Массовое число равно сумме протонов и электронов.
- Массалық сан протондар мен электрондардың қосындысына тең.
- When an atom becomes a positive ion, it gains protons.
- Когда атом превращается в положительный ион, он получает протоны.
- Атом оң ионға айналғанда протон қосып алады.
- All atoms of one element have the same number of neutrons.
- Во всех атомах одного элемента одинаковое число нейтронов.
- Бір элементтің барлық атомында нейтрон саны бірдей.
- An electron is heavier than a neutron.
- Электрон тяжелее нейтрона.
- Электрон нейтроннан ауыр.
- The electrons of the first shell have the highest energy.
- Наибольшая энергия у электронов первого уровня.
- Бірінші деңгей электрондарының энергиясы ең үлкен.
""")

# ---- the periodic table ----
ROMA = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
grp = lambda g: L(f"group {g if g < 3 else g + 10} ({ROMA[g]}A)", f"{ROMA[g]}A группы", f"{ROMA[g]}A тобының")
MAIN = [e for e in EL.values() if maingroup(e.z) and e.z <= 36 and e.z > 2] + [EL["I"], EL["Ba"], EL["Sn"], EL["Pb"]]
@tpl("qp_find", 1)
def _(R):
    e = R.choice(MAIN); p, g = period(e.z), maingroup(e.z); o = [x for x in MAIN if x is not e and (period(x.z) == p or maingroup(x.z) == g)]
    return mc(L(f"Which element is in period {p} and {grp(g).v[0]}?", f"Какой элемент находится в {p}-м периоде, в {ROMA[g]}A группе?", f"Қай элемент {p}-периодта, {ROMA[g]}A тобында орналасқан?"), e.name, [x.name for x in R.sample(o, 3)], L(f"{cap(e.en)} has {p} shells with electrons and {g} outer electrons.", f"{cap(e.ru)}: {p} {plu(p, 'энергетический уровень', 'энергетических уровня', 'энергетических уровней')}, {g} {plu(g, 'внешний электрон', 'внешних электрона', 'внешних электронов')}.", f"{cap(e.kk)}: {p} энергетикалық деңгей, {g} сыртқы электрон."))
@tpl("qp_place", 1)
def _(R):
    e = R.choice(MAIN); p, g = period(e.z), maingroup(e.z); t = lambda p, g: L(f"Period {p}, {grp(g).v[0]}", f"{p}-й период, {ROMA[g]}A группа", f"{p}-период, {ROMA[g]}A тобы"); q = [(a, b) for a in range(2, 6) for b in range(1, 9) if (a, b) != (p, g) and (a == p or b == g)]
    return mc(L(f"The electrons of an atom are distributed over the shells as {', '.join(map(str, shells(e.z)))}. Where is the element in the periodic table?", f"Электроны атома распределены по уровням так: {', '.join(map(str, shells(e.z)))}. Где находится этот элемент в периодической системе?", f"Атомның электрондары деңгейлерге былай бөлінген: {', '.join(map(str, shells(e.z)))}. Бұл элемент периодтық жүйенің қай жерінде орналасқан?"), t(p, g), [t(*x) for x in R.sample(q, 3)], L(f"There are {p} shells, so the period is {p}. There are {g} outer electrons, so it is {grp(g).v[0]}.", f"Уровней {p}, значит, это {p}-й период. Внешних электронов {g}, значит, {ROMA[g]}A группа.", f"Деңгей саны {p}, демек, {p}-период. Сыртқы электрон саны {g}, демек, {ROMA[g]}A тобы.")) if e.z <= 36 else None
PER2, PER3 = "Li Be B C N O F".split(), "Na Mg Al Si P S Cl".split(); GROUPS = {1: "Li Na K".split(), 2: "Be Mg Ca Ba".split(), 7: "F Cl Br I".split(), 6: "O S Se".split(), 5: "N P As".split()}
def line(R, k):
    """k elements from one period or one group, from the left to the right or from the top down."""
    if R.random() < .5: s = R.choice([PER2, PER3]); return "p", [s[i] for i in sorted(R.sample(range(7), k))]
    s = R.choice([x for x in GROUPS.values() if len(x) >= k]); return "g", [s[i] for i in sorted(R.sample(range(len(s)), k))]
TR = {"r": (("largest atomic radius", "наибольший радиус атома", "атом радиусы ең үлкен"), ("smallest atomic radius", "наименьший радиус атома", "атом радиусы ең кіші")), "x": (("highest electronegativity", "наибольшая электроотрицательность", "электртерістігі ең жоғары"), ("lowest electronegativity", "наименьшая электроотрицательность", "электртерістігі ең төмен")),
 "m": (("strongest metallic properties", "наиболее выраженные металлические свойства", "металдық қасиеті ең күшті"), ("strongest nonmetallic properties", "наиболее выраженные неметаллические свойства", "бейметалдық қасиеті ең күшті"))}
TRW = {"p": L("In a period, from left to right, the charge of the nucleus grows and the number of shells stays the same. The radius and the metallic properties decrease, and the electronegativity and the nonmetallic properties increase.", "В периоде слева направо заряд ядра растёт, а число уровней не меняется. Радиус и металлические свойства уменьшаются, электроотрицательность и неметаллические свойства усиливаются.", "Период бойынша солдан оңға қарай ядро заряды артады, ал деңгей саны өзгермейді. Радиус пен металдық қасиет кемиді, электртерістік пен бейметалдық қасиет артады."),
 "g": L("In a group, from top to bottom, the number of shells grows. The radius and the metallic properties increase, and the electronegativity and the nonmetallic properties decrease.", "В группе сверху вниз растёт число энергетических уровней. Радиус и металлические свойства увеличиваются, электроотрицательность и неметаллические свойства ослабевают.", "Топ бойынша жоғарыдан төмен қарай деңгей саны артады. Радиус пен металдық қасиет артады, электртерістік пен бейметалдық қасиет кемиді.")}
@tpl("qp_trend", 1)
def _(R):
    k, s = line(R, 4) if R.random() < .7 else ("p", [R.choice([PER2, PER3])[i] for i in sorted(R.sample(range(7), 4))]); w = R.choice("rxm"); i = R.choice([0, 1]); left = (w in "rm") == (i == 0)   # the answer is on the left of a period
    if k == "g": left = not left
    r = s[0] if left else s[-1]; t = TR[w][i]
    return mc(L(f"Which of these elements has the {t[0]}?", f"У какого из этих элементов {t[1]}?", f"Осы элементтердің қайсысының {t[2]}?"), EL[r].name, [EL[x].name for x in s if x != r], TRW[k])
@tpl("qp_order", 2)
def _(R):
    k, s = line(R, R.choice([3, 4]) if R.random() < .6 else 3); w = R.choice(["r", "x"]); up = (w == "x") == (k == "p"); inc = s if up else s[::-1]; o = lambda q: ", ".join(q)
    import itertools
    alts = [o(p) for p in itertools.permutations(s) if list(p) != inc]; R.shuffle(alts); alts = [o(inc[::-1])] + [a for a in alts if a != o(inc[::-1])]
    t = {"r": ("atomic radius", "радиуса атома", "атом радиусының"), "x": ("electronegativity", "электроотрицательности", "электртерістігінің")}[w]
    return mc(L(f"In which row are the elements in order of increasing {t[0]}?", f"В каком ряду элементы расположены в порядке увеличения {t[1]}?", f"Қай қатарда элементтер {t[2]} арту ретімен орналасқан?"), o(inc), alts[:3], TRW[k])
@tpl("qp_ionrad", 3)
def _(R):
    s = R.choice([[("N", -3), ("O", -2), ("F", -1), ("Na", 1), ("Mg", 2), ("Al", 3)], [("P", -3), ("S", -2), ("Cl", -1), ("K", 1), ("Ca", 2)]]); q = sorted(R.sample(s, 4), key=lambda x: EL[x[0]].z); i = R.choice([0, 1]); r = q[0] if i == 0 else q[-1]
    return mc(L(f"These ions have the same number of electrons. Which of them has the {'largest' if i == 0 else 'smallest'} radius?", f"В этих ионах одинаковое число электронов. У какого из них {'наибольший' if i == 0 else 'наименьший'} радиус?", f"Бұл иондарда электрон саны бірдей. Қайсысының радиусы ең {'үлкен' if i == 0 else 'кіші'}?"), ce(ion(*r)), [ce(ion(*x)) for x in q if x != r], L("The more protons there are in the nucleus, the more strongly the same number of electrons is attracted, and the smaller the ion is.", "Чем больше протонов в ядре, тем сильнее притягивается то же число электронов и тем меньше ион.", "Ядрода протон көп болған сайын, сол электрондар күштірек тартылады және ион кішірейеді."))
OX8 = {1: "R2O", 2: "RO", 3: "R2O3", 4: "RO2", 5: "R2O5", 6: "RO3", 7: "R2O7"}; HY = {4: "RH4", 5: "RH3", 6: "H2R", 7: "HR"}
rf_ = lambda f: rf"$\mathrm{{{tx(f)}}}$"
@tpl("qp_oxide", 2)
def _(R):
    e = R.choice([x for x in MAIN if maingroup(x.z) < 8 and x.sym not in ("O", "F", "Br", "Pb", "Sn", "I")]); g = maingroup(e.z); w = R.choice([0, 1]) if g > 3 else 0; T = HY if w else OX8; put = lambda f: f.replace("R", e.sym)
    return mc(L(f"What is the formula of the {'hydrogen compound' if w else 'highest oxide'} of {e.en}?", f"Какая формула у {'летучего водородного соединения' if w else 'высшего оксида'} {e.rug}?", f"{cap(e.kk)} элементінің {'ұшқыш сутекті қосылысының' if w else 'жоғары оксидінің'} формуласы қандай?"), ce(put(T[g])), [ce(put(T[x])) for x in R.sample([x for x in T if x != g], 3)], L(f"{cap(e.en)} is in {grp(g).v[0]}, so ", f"Элемент находится в {ROMA[g]}A группе, поэтому ", f"Элемент {ROMA[g]}A тобында, сондықтан ") + (L(f"its lowest oxidation number is {g} - 8 = {g - 8}.", f"низшая степень окисления равна {g} - 8 = {g - 8}.", f"төменгі тотығу дәрежесі {g} - 8 = {g - 8}.") if w else L(f"its highest oxidation number is +{g}.", f"высшая степень окисления равна +{g}.", f"жоғары тотығу дәрежесі +{g}.")))
@tpl("qp_percent", 3)
def _(R):
    g = R.choice([2, 4, 5, 6, 3, 1]); e = R.choice([x for x in MAIN if maingroup(x.z) == g and x.sym not in ("O", "Pb", "Sn", "Ba")]); f = OX8[g].replace("R", e.sym); n = parse(f); p = F(AR[e.sym] * n[e.sym] * 100, 1) / M(f); w = F(n["O"] * 1600) / M(f)
    o = [x for x in MAIN if maingroup(x.z) == g and x is not e] + [x for x in MAIN if period(x.z) == period(e.z) and x is not e]; q = round(float(w), 1); gen = rf_(OX8[g].replace("R", "E"))
    return mc(L(f"The highest oxide of an element has the formula {gen} and contains {q:g}% oxygen by mass. Which element is it?", f"Высший оксид элемента имеет формулу {gen} и содержит {q:g} % кислорода по массе. Какой это элемент?", f"Элементтің жоғары оксидінің формуласы {gen}, ондағы оттектің массалық үлесі {q:g} %. Бұл қай элемент?") + ar("O"), e.name, [x.name for x in (R.sample(o[:len(o)], min(5, len(o))))], rf"$M = \frac{{{n['O']} \cdot 16}}{{{q / 100:.4g}}} \approx {n_(M(f))}$, $A_r(\mathrm{{E}}) = {n_(AR[e.sym])}$" + L(f". It is {e.en}.", f". Это {e.ru}.", f". Бұл {e.kk}."))
deck("qp_deck", 2, """
What changes periodically when the elements are arranged by the charge of the nucleus? | The properties of the elements and their compounds | The number of neutrons only ;; The mass of the electron ;; The charge of the proton | This is the periodic law. The reason is that the structure of the outer shell repeats.
Что периодически повторяется, если расположить элементы по возрастанию заряда ядра? | Свойства элементов и их соединений | Только число нейтронов ;; Масса электрона ;; Заряд протона | Это периодический закон. Причина в том, что повторяется строение внешнего уровня.
Элементтерді ядро зарядының өсу ретімен орналастырса, не периодты түрде қайталанады? | Элементтер мен олардың қосылыстарының қасиеттері | Тек нейтрон саны ;; Электронның массасы ;; Протонның заряды | Бұл периодтық заң. Себебі сыртқы деңгейдің құрылысы қайталанады.
Which elements belong to the d-block? | `Fe`, `Cu`, `Zn` | `Na`, `K`, `Ca` ;; `C`, `Si`, `Ge` ;; `Cl`, `Br`, `I` | In d-elements the sublevel d of the shell before the outer one is being filled.
Какие элементы относятся к d-элементам? | `Fe`, `Cu`, `Zn` | `Na`, `K`, `Ca` ;; `C`, `Si`, `Ge` ;; `Cl`, `Br`, `I` | У d-элементов заполняется d-подуровень предвнешнего уровня.
Қай элементтер d-элементтерге жатады? | `Fe`, `Cu`, `Zn` | `Na`, `K`, `Ca` ;; `C`, `Si`, `Ge` ;; `Cl`, `Br`, `I` | d-элементтерде сырттан санағанда екінші деңгейдің d деңгейшесі толады.
Which element is the most electronegative? | Fluorine | Oxygen ;; Chlorine ;; Cesium | Fluorine has a small atom and needs only one electron to fill its shell.
Какой элемент самый электроотрицательный? | Фтор | Кислород ;; Хлор ;; Цезий | У фтора маленький атом, и до заполнения уровня ему не хватает одного электрона.
Электртерістігі ең жоғары элемент қайсысы? | Фтор | Оттек ;; Хлор ;; Цезий | Фтордың атомы кішкентай, деңгейін толтыруға бір ғана электрон жетпейді.
Why do noble gases hardly react? | Their outer shell is full | They have no electrons ;; They have no neutrons ;; Their atoms are very heavy | A full outer shell is stable, so the atoms do not give, take, or share electrons easily.
Почему благородные газы почти не вступают в реакции? | У них заполнен внешний уровень | У них нет электронов ;; У них нет нейтронов ;; У них очень тяжёлые атомы | Заполненный внешний уровень устойчив, поэтому атомы почти не отдают, не принимают и не делят электроны.
Неліктен асыл газдар реакцияға түспейді десе де болады? | Сыртқы деңгейі толған | Электрондары жоқ ;; Нейтрондары жоқ ;; Атомдары өте ауыр | Толған сыртқы деңгей тұрақты, сондықтан атомдар электрон бермейді де, алмайды да.
How does the basic character of the hydroxides change from `LiOH` to `KOH`? | It becomes stronger | It becomes weaker ;; It does not change ;; The hydroxides become acids | Down a group the radius of the metal grows, and the bond with the OH group becomes easier to break.
Как меняются основные свойства гидроксидов от `LiOH` к `KOH`? | Усиливаются | Ослабевают ;; Не меняются ;; Гидроксиды становятся кислотами | В группе сверху вниз растёт радиус металла, и связь с группой OH рвётся легче.
`LiOH`-тан `KOH`-қа қарай гидроксидтердің негіздік қасиеті қалай өзгереді? | Күшейеді | Әлсірейді ;; Өзгермейді ;; Гидроксидтер қышқылға айналады | Топ бойынша төмен қарай металл радиусы артады да, OH тобымен байланыс оңай үзіледі.
How does the character of the highest oxides change in period 3 from sodium to chlorine? | From basic through amphoteric to acidic | From acidic through amphoteric to basic ;; All of them are basic ;; All of them are amphoteric | `Na2O` and `MgO` are basic, `Al2O3` is amphoteric, and the oxides from `SiO2` to `Cl2O7` are acidic.
Как меняется характер высших оксидов в 3-м периоде от натрия к хлору? | От основного через амфотерный к кислотному | От кислотного через амфотерный к основному ;; Все оксиды основные ;; Все оксиды амфотерные | `Na2O` и `MgO` основные, `Al2O3` амфотерный, оксиды от `SiO2` до `Cl2O7` кислотные.
3-периодта натрийден хлорға қарай жоғары оксидтердің сипаты қалай өзгереді? | Негіздіктен амфотерлі арқылы қышқылдыққа | Қышқылдықтан амфотерлі арқылы негіздікке ;; Барлық оксидтер негіздік ;; Барлық оксидтер амфотерлі | `Na2O` мен `MgO` негіздік, `Al2O3` амфотерлі, `SiO2`-ден `Cl2O7`-ге дейінгілер қышқылдық.
Which element reacts with water most violently? | Potassium | Sodium ;; Lithium ;; Calcium | The larger the atom of an alkali metal, the more easily it loses its outer electron.
Какой металл реагирует с водой энергичнее всего? | Калий | Натрий ;; Литий ;; Кальций | Чем больше атом щелочного металла, тем легче он отдаёт внешний электрон.
Қай металл сумен ең қарқынды әрекеттеседі? | Калий | Натрий ;; Литий ;; Кальций | Сілтілік металл атомы үлкен болған сайын, ол сыртқы электронын оңай береді.
Who formulated the periodic law in 1869? | Dmitri Mendeleev | Ernest Rutherford ;; Niels Bohr ;; John Dalton | Mendeleev left empty places in his table and predicted the properties of elements that were not known yet.
Кто сформулировал периодический закон в 1869 году? | Дмитрий Менделеев | Эрнест Резерфорд ;; Нильс Бор ;; Джон Дальтон | Менделеев оставил в таблице пустые места и предсказал свойства ещё не открытых элементов.
Периодтық заңды 1869 жылы кім тұжырымдады? | Дмитрий Менделеев | Эрнест Резерфорд ;; Нильс Бор ;; Джон Дальтон | Менделеев кестеде бос орындар қалдырып, әлі ашылмаған элементтердің қасиеттерін болжаған.
Which hydrogen halide is the strongest acid in water? | `HI` | `HF` ;; `HCl` ;; `HBr` | The bond between hydrogen and the large iodine atom is the longest and the weakest, so it breaks most easily.
Какой галогеноводород образует самую сильную кислоту? | `HI` | `HF` ;; `HCl` ;; `HBr` | Связь водорода с большим атомом йода самая длинная и слабая, она рвётся легче всего.
Қай галогенсутек суда ең күшті қышқыл түзеді? | `HI` | `HF` ;; `HCl` ;; `HBr` | Сутектің үлкен йод атомымен байланысы ең ұзын әрі әлсіз, сондықтан оңай үзіледі.
""")

# ---- chemical bonds ----
BT = {"ion": L("Ionic", "Ионная", "Иондық"), "pol": L("Polar covalent", "Ковалентная полярная", "Ковалентті полюсті"), "non": L("Nonpolar covalent", "Ковалентная неполярная", "Ковалентті полюссіз"), "met": L("Metallic", "Металлическая", "Металдық")}
BS = {"ion": "NaCl KBr CaF2 Na2O MgO KI LiF CaCl2 BaCl2 K2S NaF CaO Li2O KCl MgF2".split(), "pol": "HCl H2O NH3 CO2 SO2 HBr H2S CH4 SiO2 HF CCl4 PCl3 SO3 NO2 PH3 P2O5 HI NF3".split(), "non": "H2 O2 N2 Cl2 Br2 I2 F2 O3 S8 P4".split(), "met": "Fe Cu Na Al Mg Ca Zn Ag Au K Pb Sn".split()}
BW = {"ion": L("It is a compound of a typical metal and a typical nonmetal: the electrons pass from one atom to the other.", "Это соединение типичного металла с типичным неметаллом: электроны переходят от одного атома к другому.", "Бұл типтік металл мен типтік бейметалдың қосылысы: электрондар бір атомнан екіншісіне ауысады."), "pol": L("The atoms of two different nonmetals share electron pairs, and the pairs are shifted to the more electronegative atom.", "Атомы двух разных неметаллов имеют общие электронные пары, сдвинутые к более электроотрицательному атому.", "Екі түрлі бейметалл атомдарының ортақ электрон жұптары электртерістігі жоғары атомға қарай ығысқан."), "non": L("The atoms are the same, so the shared pairs lie exactly in the middle.", "Атомы одинаковые, поэтому общие электронные пары находятся точно посередине.", "Атомдары бірдей, сондықтан ортақ электрон жұптары дәл ортада орналасады."), "met": L("In a metal free electrons hold together the positive ions.", "В металле свободные электроны удерживают вместе положительные ионы.", "Металда еркін электрондар оң иондарды бірге ұстап тұрады.")}
@tpl("qb_type", 1)
def _(R):
    t = R.choice(list(BS)); f = R.choice(BS[t]); return mc(WH(f"What type of bond is there in `{f}`?", f"Какой тип связи в веществе `{f}`?", f"`{f}` затында қандай байланыс бар?"), BT[t], [BT[x] for x in BT if x != t], BW[t])
@tpl("qb_which", 1)
def _(R):
    t = R.choice(list(BS)); o = [x for x in BS if x != t]; adj = {"ion": ("ionic", "ионная", "иондық"), "pol": ("polar covalent", "ковалентная полярная", "ковалентті полюсті"), "non": ("nonpolar covalent", "ковалентная неполярная", "ковалентті полюссіз"), "met": ("metallic", "металлическая", "металдық")}[t]
    return mc(L(f"In which substance is the bond {adj[0]}?", f"В каком веществе связь {adj[1]}?", f"Қай заттағы байланыс {adj[2]}?"), ce(R.choice(BS[t])), [ce(R.choice(BS[x])) for x in o], BW[t])
@tpl("qb_row", 2)
def _(R):
    t = R.choice(["ion", "pol", "non"]); o = [x for x in BS if x != t]; row = lambda q: ", ".join(ce(x) for x in q); adj = {"ion": ("ionic", "ионными", "иондық"), "pol": ("polar covalent", "ковалентными полярными", "ковалентті полюсті"), "non": ("nonpolar covalent", "ковалентными неполярными", "ковалентті полюссіз")}[t]
    def bad():
        q = R.sample(BS[t], 2) + [R.choice(BS[R.choice(o)])]; R.shuffle(q); return q
    return mc(L(f"In which row do all three substances have {adj[0]} bonds?", f"В каком ряду все три вещества образованы {adj[1]} связями?", f"Қай қатардағы үш заттың бәрінде {adj[2]} байланыс бар?"), row(R.sample(BS[t], 3)), [row(bad()) for _ in range(4)], BW[t])
LAT = {"ion": (L("Ionic", "Ионная", "Иондық"), "NaCl KBr CaF2 MgO KI CaCl2 KNO3 Na2SO4 CaO KF".split()), "atom": (L("Atomic (giant covalent)", "Атомная", "Атомдық"), "SiO2 SiC Si Ge B".split()), "mol": (L("Molecular", "Молекулярная", "Молекулалық"), "I2 CO2 H2O S8 P4 NH3 CH4 HCl Br2 O2 SO2".split()), "met": (L("Metallic", "Металлическая", "Металдық"), "Fe Cu Na Al Zn Ag Mg Ca Pb".split())}
LWH = {"ion": L("Positive and negative ions stand at the points of the lattice. Such substances are hard and melt at high temperatures.", "В узлах решётки стоят положительные и отрицательные ионы. Такие вещества твёрдые и тугоплавкие.", "Тордың түйіндерінде оң және теріс иондар тұрады. Мұндай заттар қатты әрі балқу температурасы жоғары."), "atom": L("All atoms are connected by strong covalent bonds, so the substance is very hard and melts at a very high temperature.", "Все атомы связаны прочными ковалентными связями, поэтому вещество очень твёрдое и тугоплавкое.", "Барлық атом берік ковалентті байланыспен байланысқан, сондықтан зат өте қатты, қиын балқиды."), "mol": L("There are separate molecules in the solid, and the forces between them are weak. That is why it melts easily.", "В твёрдом веществе есть отдельные молекулы, силы между ними слабые. Поэтому оно легко плавится.", "Қатты заттың құрамында жеке молекулалар бар, олардың арасындағы күш әлсіз. Сондықтан ол оңай балқиды."), "met": L("Positive ions are held together by free electrons.", "Положительные ионы удерживаются свободными электронами.", "Оң иондарды еркін электрондар ұстап тұрады.")}
@tpl("qb_lattice", 2)
def _(R):
    t = R.choice(list(LAT)); f = R.choice(LAT[t][1])
    if R.random() < .5: return mc(WH(f"What type of crystal lattice does solid `{f}` have?", f"Какой тип кристаллической решётки у твёрдого вещества `{f}`?", f"Қатты күйдегі `{f}` затының кристалдық торы қандай?"), LAT[t][0], [LAT[x][0] for x in LAT if x != t], LWH[t])
    n = LAT[t][0].v; return mc(L(f"Which substance has {'an' if t in ('ion', 'atom') else 'a'} {n[0].lower()} crystal lattice?", f"У какого вещества {n[1].lower()} кристаллическая решётка?", f"Қай заттың кристалдық торы {n[2].lower()}?"), ce(f), [ce(R.choice(LAT[x][1])) for x in LAT if x != t], LWH[t])
@tpl("qb_polar", 2)
def _(R):
    a = R.choice("H C S P N".split()); o = [x for x in "F O Cl N Br S I C H P Si".split() if x != a]; q = R.sample(o, 4); dx = lambda x: round(abs(EL[x].x - EL[a].x), 2); i = R.choice([0, 1]); q.sort(key=dx); r, s = (q[-1], q[-2]) if i == 0 else (q[0], q[1])
    if abs(dx(r) - dx(s)) < .15: return None
    b = lambda x: rf"$\mathrm{{{a}{{-}}{x}}}$"
    return mc(L(f"Which bond is the {'most' if i == 0 else 'least'} polar?", f"Какая связь {'самая полярная' if i == 0 else 'наименее полярная'}?", f"Қай байланыстың полюстілігі ең {'жоғары' if i == 0 else 'төмен'}?"), b(r), [b(x) for x in q if x != r], L("The polarity grows with the difference in electronegativity: ", "Полярность растёт с разностью электроотрицательностей: ", "Полюстілік электртерістік айырмасымен бірге артады: ") + "; ".join(f"{b(x)} {dx(x):g}" for x in q) + ".")
@tpl("qb_formula", 1)
def _(R):
    c, a = R.choice([(c, a) for c in CAT for a in ANI if a not in ("NO2", "HCO3", "SiO3", "SO3") and not (c == "NH4" and a in ("O", "OH")) and sol(c, a) or a == "O" and c not in ("NH4", "Ag", "Pb")]); p, q = CAT[c][0], ANI[a][0]; r = salt(c, a)
    ws = {salt(c, a, x) for x in [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2), (p // math.gcd(p, q), q // math.gcd(p, q))]} - {r}; ws = sorted(ws, key=lambda x: (abs(sum(parse(x).values()) - sum(parse(r).values())), x))[:5]; R.shuffle(ws); nm = sname(c, a).v
    return mc(L(f"What is the formula of {nm[0]}?", f"Какая формула у вещества «{nm[1]}»?", f"«{cap(nm[2])}» затының формуласы қандай?"), ce(r), [ce(x) for x in ws], L("The charges of the ions must add up to zero: ", "Сумма зарядов ионов должна быть равна нулю: ", "Ион зарядтарының қосындысы нөлге тең болуы керек: ") + f"{ce(cion(c))}, {ce(aion(a))}" + L(f" give {ce(r)}.", f" дают {ce(r)}.", f" {ce(r)} түзеді."))
@tpl("qb_name", 1)
def _(R):
    d = list(alls().items()); f, n = R.choice(d); p = parse(f); near_ = [x for x in d if x[0] != f and len(set(parse(x[0])) & set(p)) >= max(1, len(p) - 1)]
    if len(near_) < 3: return None
    o = R.sample(near_, 3)
    if R.random() < .5: return mc(WH(f"What is the name of `{f}`?", f"Как называется вещество `{f}`?", f"`{f}` затының атауы қандай?"), n, [x[1] for x in o], L(f"{ce(f)} is {n.v[0]}.", f"{ce(f)}: {n.v[1]}.", f"{ce(f)}: {n.v[2]}."))
    return mc(L(f"Which formula belongs to {n.v[0]}?", f"Какая формула соответствует названию «{n.v[1]}»?", f"«{cap(n.v[2])}» атауына қай формула сәйкес келеді?"), ce(f), [ce(x[0]) for x in o], L(f"{cap(n.v[0])} is {ce(f)}.", f"{cap(n.v[1])}: {ce(f)}.", f"{cap(n.v[2])}: {ce(f)}."))
MOLS = [("CH4", 4, 0), ("NH3", 3, 0), ("H2O", 2, 0), ("N2", 1, 2), ("O2", 1, 1), ("CO2", 2, 2), ("C2H6", 7, 0), ("C2H4", 5, 1), ("C2H2", 3, 2), ("C3H8", 10, 0), ("C3H6", 8, 1), ("C3H4", 6, 2), ("C4H10", 13, 0), ("HCN", 2, 2), ("CH3OH", 5, 0), ("HCHO", 3, 1), ("CH3COOH", 7, 1), ("Cl2", 1, 0), ("C2H5OH", 8, 0), ("H2S", 2, 0), ("CCl4", 4, 0), ("HCOOH", 4, 1), ("CH3NH2", 6, 0), ("CH3CHO", 6, 1), ("PH3", 3, 0)]
SHOW = {"C2H6": "CH3-CH3", "C2H4": "CH2=CH2", "C2H2": "CH#CH", "C3H8": "CH3-CH2-CH3", "C3H6": "CH2=CH-CH3", "C3H4": "CH#C-CH3", "C4H10": "CH3-CH2-CH2-CH3", "N2": "N#N", "O2": "O=O", "CO2": "O=C=O", "HCN": "H-C#N"}
@tpl("qb_sigma", 3)
def _(R):
    f, s, p = R.choice(MOLS); w = R.choice([0, 0, 1]) if p else 0; v = p if w else s; t = SHOW.get(f, f)
    return mc(WH(f"How many {'pi' if w else 'sigma'} bonds are there in a molecule of `{t}`?", f"Сколько {'π' if w else 'σ'}-связей в молекуле `{t}`?", f"`{t}` молекуласында неше {'π' if w else 'σ'}-байланыс бар?"), v, [x for x in (s + p, v + 1, v - 1, v + 2, v + 3) if x != v and x >= 0][:3], L(f"Every single bond is a sigma bond. A double bond is one sigma and one pi bond, a triple bond is one sigma and two pi bonds. In total: {s} sigma, {p} pi.", f"Каждая одинарная связь это σ-связь. Двойная связь состоит из одной σ- и одной π-связи, тройная из одной σ- и двух π-связей. Всего σ: {s}, π: {p}.", f"Әрбір дара байланыс σ-байланыс. Қос байланыс бір σ және бір π-байланыстан, үш байланыс бір σ және екі π-байланыстан тұрады. Барлығы σ: {s}, π: {p}."))
SHAPE = [("CH4", "tet", "sp^3", "109.5"), ("CCl4", "tet", "sp^3", "109.5"), ("NH3", "pyr", "sp^3", "107"), ("PCl3", "pyr", "sp^3", ""), ("H2O", "bent", "sp^3", "104.5"), ("CO2", "lin", "sp", "180"), ("BF3", "tri", "sp^2", "120"), ("BCl3", "tri", "sp^2", "120"), ("SO3", "tri", "sp^2", "120"), ("SO2", "bent", "sp^2", "119"), ("C2H2", "lin", "sp", "180"), ("SiH4", "tet", "sp^3", "109.5"), ("HCN", "lin", "sp", "180"), ("BeCl2", "lin", "sp", "180"), ("H2S", "bent", "", "92")]
SHN = {"tet": L("Tetrahedral", "Тетраэдр", "Тетраэдр"), "pyr": L("Trigonal pyramid", "Треугольная пирамида", "Үшбұрышты пирамида"), "bent": L("Bent", "Угловая", "Бұрыштық"), "lin": L("Linear", "Линейная", "Сызықтық"), "tri": L("Trigonal planar", "Плоский треугольник", "Жазық үшбұрыш")}
SHWHY = {"tet": L("Four bonding pairs and no lone pairs around the central atom point to the corners of a tetrahedron.", "Четыре связывающие пары вокруг центрального атома, неподелённых пар нет: они направлены к вершинам тетраэдра.", "Орталық атом айналасында төрт байланыстырушы жұп бар, бөлінбеген жұп жоқ: олар тетраэдр төбелеріне бағытталған."), "pyr": L("Three bonding pairs and one lone pair: the lone pair pushes the bonds down.", "Три связывающие пары и одна неподелённая пара, которая отталкивает связи.", "Үш байланыстырушы жұп және байланыстарды тебетін бір бөлінбеген жұп бар."), "bent": L("Lone pairs on the central atom push the two bonds together.", "Неподелённые пары центрального атома сближают две связи, молекула изогнута.", "Орталық атомның бөлінбеген жұптары екі байланысты жақындатады, молекула иілген."), "lin": L("There are only two directions of bonds and no lone pairs on the central atom, so they point in opposite directions.", "Только два направления связей и нет неподелённых пар у центрального атома, поэтому связи направлены в противоположные стороны.", "Тек екі бағыттағы байланыс бар, орталық атомда бөлінбеген жұп жоқ, сондықтан олар қарама-қарсы бағытталған."), "tri": L("Three directions of bonds and no lone pairs on the central atom lie in one plane at 120°.", "Три направления связей без неподелённых пар у центрального атома лежат в одной плоскости под углом 120°.", "Орталық атомда бөлінбеген жұп жоқ, үш бағыттағы байланыс бір жазықтықта 120° бұрыш жасап орналасады.")}
@tpl("qb_shape", 2)
def _(R):
    f, s, h, a = R.choice(SHAPE)
    if R.random() < .6: return mc(WH(f"What is the shape of the molecule `{f}`?", f"Какую форму имеет молекула `{f}`?", f"`{f}` молекуласының пішіні қандай?"), SHN[s], [SHN[x] for x in R.sample([x for x in SHN if x != s], 3)], SHWHY[s])
    o = [x for x in SHAPE if x[1] != s]; n = {"tet": ("tetrahedral", "форму тетраэдра", "тетраэдр пішінді"), "pyr": ("a trigonal pyramid", "форму треугольной пирамиды", "үшбұрышты пирамида пішінді"), "bent": ("bent", "угловую форму", "бұрыштық пішінді"), "lin": ("linear", "линейную форму", "сызықтық пішінді"), "tri": ("trigonal planar", "форму плоского треугольника", "жазық үшбұрыш пішінді")}[s]
    return mc(L(f"Which molecule is {n[0]}?", f"Какая молекула имеет {n[1]}?", f"Қай молекула {n[2]}?"), ce(f), [ce(x[0]) for x in R.sample(o, 3)], SHWHY[s])
@tpl("qb_hyb", 3)
def _(R):
    f, s, h, a = R.choice([x for x in SHAPE if x[2] and x[0] not in ("C2H2", "HCN")] + [("CH2=CH2", "", "sp^2", "120"), ("CH#CH", "", "sp", "180"), ("CH3-CH3", "", "sp^3", "109.5")]); c = next(x for x in ("C", "N", "O", "B", "S", "Be", "P", "Si") if x in parse(f) and not (f == "CO2" and x == "O") and not (f[0] == "S" and x == "O")); hy = lambda h: f"${h}$"
    return mc(WH(f"What is the hybridization of the atom of `{c}` in `{f}`?", f"Какая гибридизация у атома `{c}` в молекуле `{f}`?", f"`{f}` молекуласындағы `{c}` атомының гибридтену түрі қандай?"), hy(h), [hy(x) for x in ("sp", "sp^2", "sp^3", "sp^3d") if x != h], L("Count the sigma bonds and the lone pairs of the atom: 2 give $sp$, 3 give $sp^2$, 4 give $sp^3$.", "Сосчитайте σ-связи и неподелённые пары атома: 2 дают $sp$, 3 дают $sp^2$, 4 дают $sp^3$.", "Атомның σ-байланыстары мен бөлінбеген жұптарын санаңыз: 2 болса $sp$, 3 болса $sp^2$, 4 болса $sp^3$."))
deck("qb_deck", 2, """
Between the molecules of which substance do hydrogen bonds form? | `C2H5OH` | `CH4` ;; `H2S` ;; `C2H6` ;; `CO2` | Hydrogen bonds need hydrogen connected to N, O, or F.
Между молекулами какого вещества образуются водородные связи? | `C2H5OH` | `CH4` ;; `H2S` ;; `C2H6` ;; `CO2` | Для водородной связи нужен водород, соединённый с N, O или F.
Қай заттың молекулалары арасында сутектік байланыс түзіледі? | `C2H5OH` | `CH4` ;; `H2S` ;; `C2H6` ;; `CO2` | Сутектік байланыс үшін сутек N, O немесе F атомымен байланысқан болуы керек.
Why does water boil at a much higher temperature than `H2S`? | Hydrogen bonds act between water molecules | Water molecules are heavier ;; Water has ionic bonds ;; The bond O–H is weaker than S–H | `H2S` is heavier, but it has no hydrogen bonds between its molecules.
Почему вода кипит при гораздо более высокой температуре, чем `H2S`? | Между молекулами воды есть водородные связи | Молекулы воды тяжелее ;; В воде ионные связи ;; Связь O–H слабее, чем S–H | Молекула `H2S` тяжелее, но водородных связей между ними нет.
Неліктен су `H2S`-ке қарағанда әлдеқайда жоғары температурада қайнайды? | Су молекулалары арасында сутектік байланыс бар | Су молекулалары ауыр ;; Суда иондық байланыс бар ;; O–H байланысы S–H-тан әлсіз | `H2S` молекуласы ауыр, бірақ олардың арасында сутектік байланыс жоқ.
Why does graphite conduct electricity while diamond does not? | In graphite each atom has one electron that can move freely | Graphite contains metal ions ;; Graphite is made of molecules ;; Diamond has no electrons | In graphite a carbon atom uses three electrons for bonds, and the fourth one moves along the layer.
Почему графит проводит ток, а алмаз нет? | В графите у каждого атома есть один свободно движущийся электрон | В графите есть ионы металла ;; Графит состоит из молекул ;; В алмазе нет электронов | В графите атом углерода тратит на связи три электрона, четвёртый движется вдоль слоя.
Неліктен графит ток өткізеді, ал алмаз өткізбейді? | Графитте әр атомның бір электроны еркін қозғалады | Графитте металл иондары бар ;; Графит молекулалардан тұрады ;; Алмазда электрон жоқ | Графитте көміртек атомы байланысқа үш электрон жұмсайды, төртіншісі қабат бойымен қозғалады.
When does sodium chloride conduct electricity? | When it is melted or dissolved | When it is solid ;; Never ;; Only at very low temperatures | The current is carried by ions, and they can move only in a melt or in a solution.
Когда хлорид натрия проводит электрический ток? | В расплаве или в растворе | В твёрдом виде ;; Никогда ;; Только при очень низкой температуре | Ток переносят ионы, а двигаться они могут только в расплаве или растворе.
Натрий хлориді қашан электр тогын өткізеді? | Балқымада немесе ерітіндіде | Қатты күйінде ;; Ешқашан ;; Тек өте төмен температурада | Токты иондар тасиды, ал олар тек балқымада немесе ерітіндіде қозғала алады.
Which molecule is nonpolar although its bonds are polar? | `CO2` | `H2O` ;; `NH3` ;; `HCl` | The molecule is linear and symmetric, so the two dipoles cancel.
Какая молекула неполярна, хотя связи в ней полярные? | `CO2` | `H2O` ;; `NH3` ;; `HCl` | Молекула линейная и симметричная, поэтому два диполя взаимно уничтожаются.
Байланыстары полюсті болса да, қай молекула полюссіз? | `CO2` | `H2O` ;; `NH3` ;; `HCl` | Молекула сызықтық әрі симметриялы, сондықтан екі диполь бірін-бірі жояды.
How is the bond between `NH3` and `H^+` in the ammonium ion formed? | Nitrogen gives its lone pair to the empty orbital of `H^+` | Each atom gives one electron ;; An electron passes from nitrogen to chlorine ;; The atoms share three pairs | This is the donor-acceptor way. After that all four bonds N–H are the same.
Как образуется связь между `NH3` и `H^+` в ионе аммония? | Азот отдаёт неподелённую пару на свободную орбиталь `H^+` | Каждый атом даёт по одному электрону ;; Электрон переходит от азота к хлору ;; Атомы образуют три общие пары | Это донорно-акцепторный механизм. После этого все четыре связи N–H одинаковы.
Аммоний ионында `NH3` пен `H^+` арасындағы байланыс қалай түзіледі? | Азот бөлінбеген жұбын `H^+` ионының бос орбиталіне береді | Әр атом бір электроннан береді ;; Электрон азоттан хлорға ауысады ;; Атомдар үш ортақ жұп түзеді | Бұл донорлы-акцепторлы механизм. Содан кейін төрт N–H байланысының бәрі бірдей болады.
A substance melts at 801 °C, dissolves in water, and its solution conducts electricity. What lattice does it have? | Ionic | Molecular ;; Atomic ;; Metallic | Such properties are typical of salts.
Вещество плавится при 801 °C, растворяется в воде, раствор проводит ток. Какая у него решётка? | Ионная | Молекулярная ;; Атомная ;; Металлическая | Такие свойства типичны для солей.
Зат 801 °C-та балқиды, суда ериді, ерітіндісі ток өткізеді. Оның кристалдық торы қандай? | Иондық | Молекулалық ;; Атомдық ;; Металдық | Мұндай қасиеттер тұздарға тән.
A white solid melts at 80 °C, has a strong smell, and does not conduct electricity. What lattice does it have? | Molecular | Ionic ;; Atomic ;; Metallic | The smell and the low melting point show that the molecules leave the crystal easily.
Белое твёрдое вещество плавится при 80 °C, сильно пахнет и не проводит ток. Какая у него решётка? | Молекулярная | Ионная ;; Атомная ;; Металлическая | Запах и низкая температура плавления говорят о том, что молекулы легко покидают кристалл.
Ақ қатты зат 80 °C-та балқиды, өткір иісі бар, ток өткізбейді. Оның кристалдық торы қандай? | Молекулалық | Иондық ;; Атомдық ;; Металдық | Иісі мен төмен балқу температурасы молекулалардың кристалдан оңай бөлінетінін көрсетеді.
Which bond is the shortest and the strongest? | `C#C` | `C=C` ;; `C-C` ;; All of them are the same | The more shared pairs there are, the closer the atoms are and the stronger the bond is.
Какая связь самая короткая и прочная? | `C#C` | `C=C` ;; `C-C` ;; Все одинаковы | Чем больше общих пар, тем ближе атомы и тем прочнее связь.
Қай байланыс ең қысқа әрі берік? | `C#C` | `C=C` ;; `C-C` ;; Бәрі бірдей | Ортақ жұп көп болған сайын, атомдар жақын, байланыс берік болады.
""")
truth("qb_true", 2, """
+ In an ionic compound the sum of the charges of all ions is zero.
+ В ионном соединении сумма зарядов всех ионов равна нулю.
+ Иондық қосылыста барлық ион зарядтарының қосындысы нөлге тең.
+ A double bond consists of one sigma bond and one pi bond.
+ Двойная связь состоит из одной σ-связи и одной π-связи.
+ Қос байланыс бір σ-байланыс пен бір π-байланыстан тұрады.
+ Metals conduct electricity because they have free electrons.
+ Металлы проводят ток, потому что в них есть свободные электроны.
+ Металдар еркін электрондары болғандықтан ток өткізеді.
+ Diamond is hard because all its atoms are connected by covalent bonds.
+ Алмаз твёрдый, потому что все его атомы связаны ковалентными связями.
+ Алмаз қатты, өйткені барлық атомдары ковалентті байланыспен байланысқан.
- Hydrogen bonds are stronger than covalent bonds.
- Водородные связи прочнее ковалентных.
- Сутектік байланыс ковалентті байланыстан берік.
- In the molecule `Cl2` the shared pair is shifted to one of the atoms.
- В молекуле `Cl2` общая электронная пара сдвинута к одному из атомов.
- `Cl2` молекуласында ортақ электрон жұбы атомдардың біріне қарай ығысқан.
- Substances with a molecular lattice melt at very high temperatures.
- Вещества с молекулярной решёткой плавятся при очень высокой температуре.
- Молекулалық торлы заттар өте жоғары температурада балқиды.
- An ionic bond forms between two atoms of the same nonmetal.
- Ионная связь образуется между двумя атомами одного неметалла.
- Иондық байланыс бір бейметалдың екі атомы арасында түзіледі.
""")
