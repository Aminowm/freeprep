"""Chemistry, part 3: moles, mass fractions, yield, solutions, rates, equilibrium, heat of reactions."""
from .chem import *
from .chem1 import plu, cap
def sub(R, d=None):
    """A substance with its name in the three languages."""
    f = R.choice(list(d or SUBS)); return f, (d or SUBS)[f]
SUBS = {k: v for k, v in alls().items() if k in "CaO MgO CuO Fe2O3 Al2O3 ZnO CO2 SO2 SO3 P2O5 SiO2 H2SO4 HNO3 H3PO4 NaCl KCl CaCl2 MgCl2 AlCl3 FeCl3 CuCl2 BaCl2 NaNO3 KNO3 Na2SO4 K2SO4 CuSO4 MgSO4 Na2CO3 K2CO3 KBr NaBr KI NH4Cl NH4NO3 AgNO3 ZnSO4 Na2S".split()}
SUBS.update(table("""
NaOH | sodium hydroxide | гидроксид натрия | натрий гидроксиді
KOH | potassium hydroxide | гидроксид калия | калий гидроксиді
CaCO3 | calcium carbonate | карбонат кальция | кальций карбонаты
BaSO4 | barium sulfate | сульфат бария | барий сульфаты
Ca(OH)2 | calcium hydroxide | гидроксид кальция | кальций гидроксиді
H2O | water | вода | су
"""))
RUG = {"вода": "воды"}
def rug(n):
    """Russian genitive of a substance: оксид натрия -> оксида натрия, серная кислота -> серной кислоты."""
    t = n.v[1]
    if t in RUG: return RUG[t]
    w = t.split(" ")
    if "кислота" in w: i = w.index("кислота"); return " ".join([x[:-2] + ("ей" if x.endswith("яя") else "ой") if k < i else "кислоты" if k == i else x for k, x in enumerate(w)])
    return w[0] + "а" + t[len(w[0]):]
Q2 = [F(1, 10), F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(1, 2), F(3, 5), F(3, 4), F(4, 5), 1, F(3, 2), 2, F(5, 2), 3, 4, 5]
NA = r"6.02 \times 10^{23}"
# ---- the mole ----
@tpl("qc_M", 1)
def _(R):
    f, n = sub(R); m = M(f); p = parse(f); e, k = max(p.items(), key=lambda x: x[1])
    return an(R, L(f"What is the molar mass of {n.v[0]}, {ce(f)}?", f"Чему равна молярная масса вещества {ce(f)} ({n.v[1]})?", f"{ce(f)} ({n.v[2]}) затының молярлық массасы неге тең?") + ar(f), m, [sum(AR[x] for x in p), m - AR[e], m + AR[e], m + 16], Mw(f) + ".", gmol)
@tpl("qc_nm", 1)
def _(R):
    f, n = sub(R); m, q = M(f), R.choice(Q2); x = m * q; w = R.choice([0, 1])
    if not ok(x, 4): return None
    if w: return an(R, L(f"How many moles are there in {n_(x)} g of {n.v[0]}, {ce(f)}?", f"Сколько моль содержится в {n_(x)} г вещества {ce(f)}?", f"{n_(x)} г {ce(f)} затында неше моль бар?") + ar(f), q, [m / x if ok(m / x) else None, 2 * q, q / 2, q * 10], Mw(f) + rf", $n = \frac{{m}}{{M}} = \frac{{{n_(x)}}}{{{n_(m)}}} = {n_(q)}$.", mol_)
    return an(R, L(f"What is the mass of {n_(q)} mol of {n.v[0]}, {ce(f)}?", f"Какова масса {n_(q)} моль вещества {ce(f)}?", f"{n_(q)} моль {ce(f)} затының массасы неге тең?") + ar(f), x, [m / q if ok(m / q) else None, m, 2 * x, x / 2], Mw(f) + rf", $m = nM = {n_(q)} \cdot {n_(m)} = {n_(x)}$.", g_)
@tpl("qc_V", 1)
def _(R):
    f = R.choice(list(GASN)); n = GASN[f]; q = R.choice(Q2); v = F(224, 10) * q; w = R.choice([0, 1, 2]); m = M(f) * q
    if w == 0: return an(R, L(f"What volume do {n_(q)} mol of {n.v[0]} take up at standard conditions?", f"Какой объём занимают {n_(q)} моль газа {ce(f)} при нормальных условиях?", f"Қалыпты жағдайда {n_(q)} моль {ce(f)} газының көлемі қандай?") + STP0, v, [22.4, 2 * v, v / 2, F(224, 10) / q if ok(F(224, 10) / q) else None], rf"$V = nV_m = {n_(q)} \cdot 22.4 = {n_(v)}$.", l_)
    if w == 1: return an(R, L(f"How many moles are there in {n_(v)} L of {n.v[0]} at standard conditions?", f"Сколько моль содержится в {n_(v)} л газа {ce(f)} (н. у.)?", f"{n_(v)} л {ce(f)} газында (қ. ж.) неше моль бар?") + STP0, q, [2 * q, q / 2, q * 10, q + 1], rf"$n = \frac{{V}}{{V_m}} = \frac{{{n_(v)}}}{{22.4}} = {n_(q)}$.", mol_)
    return an(R, L(f"What is the mass of {n_(v)} L of {n.v[0]} at standard conditions?", f"Какова масса {n_(v)} л газа {ce(f)} (н. у.)?", f"{n_(v)} л {ce(f)} газының (қ. ж.) массасы қандай?") + STP0 + ar(f), m, [M(f), 2 * m, m / 2, v], rf"$n = \frac{{{n_(v)}}}{{22.4}} = {n_(q)}$, " + Mw(f) + rf", $m = {n_(q)} \cdot {n_(M(f))} = {n_(m)}$.", g_)
STP0 = L(" Take 22.4 L/mol as the molar volume.", " Молярный объём газа 22,4 л/моль.", " Газдың молярлық көлемі 22,4 л/моль.")
@tpl("qc_N", 1)
def _(R):
    f, n = sub(R, {**GASN, "H2O": SUBS["H2O"]}); q = R.choice(Q2); N = q * F(602, 100); t = lambda k: rf"${n_(k * 10 ** 23)}$"; w = R.choice([0, 1])
    if not ok(N, 4): return None
    if w == 0: return mc(L(f"How many molecules are there in {n_(q)} mol of {n.v[0]}?", f"Сколько молекул содержится в {n_(q)} моль вещества {ce(f)}?", f"{n_(q)} моль {ce(f)} затында неше молекула бар?") + L(rf" ($N_A = {NA}$ mol⁻¹)", rf" ($N_A = {NA}$ моль⁻¹)", rf" ($N_A = {NA}$ моль⁻¹)"), t(N), [t(x) for x in (N * 2, N / 2, N * 10, F(602, 100) if q != 1 else N * 3, N / 10) if x != N], rf"$N = nN_A = {n_(q)} \cdot {NA} = {n_(N * 10 ** 23)}$.")
    k = sum(parse(f).values()); T_ = N * k
    if k == 1 or not ok(T_, 4): return None
    return mc(L(f"How many atoms in all are there in {n_(q)} mol of {n.v[0]}, {ce(f)}?", f"Сколько всего атомов содержится в {n_(q)} моль вещества {ce(f)}?", f"{n_(q)} моль {ce(f)} затында барлығы неше атом бар?") + L(rf" ($N_A = {NA}$ mol⁻¹)", rf" ($N_A = {NA}$ моль⁻¹)", rf" ($N_A = {NA}$ моль⁻¹)"), t(T_), [t(x) for x in (N, T_ * 2, T_ / 2, T_ * 10)], L(f"One molecule has {k} atoms: ", f"В одной молекуле {k} {plu(k, 'атом', 'атома', 'атомов')}: ", f"Бір молекулада {k} атом бар: ") + rf"${n_(q)} \cdot {k} \cdot {NA} = {n_(T_ * 10 ** 23)}$.")
@tpl("qc_atoms", 2)
def _(R):
    f, n = sub(R); p = parse(f); e = R.choice([x for x in p if p[x] > 1] or [None]); q = R.choice(Q2)
    if not e or not ok(M(f) * q, 4): return None
    v = q * p[e]; x = M(f) * q
    return an(R, L(f"How many moles of atoms of {EL[e].en} are there in {n_(x)} g of {n.v[0]}, {ce(f)}?", f"Сколько моль атомов {EL[e].rug} содержится в {n_(x)} г вещества {ce(f)}?", f"{n_(x)} г {ce(f)} затында неше моль {EL[e].kk} атомы бар?") + ar(f), v, [q, q / p[e], v * 2, v + q], rf"$n(\mathrm{{{tx(f)}}}) = \frac{{{n_(x)}}}{{{n_(M(f))}}} = {n_(q)}$, $n(\mathrm{{{e}}}) = {p[e]} \cdot {n_(q)} = {n_(v)}$.", mol_)
@tpl("qc_dens", 2)
def _(R):
    f = R.choice([x for x in GASN if x not in ("H2",)]); n = GASN[f]; m = M(f); w = R.choice([0, 1, 2])
    if w == 0: return an(R, L(f"How many times heavier than hydrogen is {n.v[0]} at the same conditions?", f"Чему равна относительная плотность газа {ce(f)} по водороду?", f"{ce(f)} газының сутек бойынша салыстырмалы тығыздығы неге тең?") + ar(f, "H"), m / 2, [m, m / 29 if ok(m / 29) else 2 * m, m / 4, m / 2 + 1], rf"$D = \frac{{M}}{{M(\mathrm{{H_2}})}} = \frac{{{n_(m)}}}{{2}} = {n_(m / 2)}$.")
    o = [x for x in GASN if M(x) != m]
    if w == 1: return mc(L(f"The relative density of a gas with respect to hydrogen is {n_(m / 2)}. Which gas can it be?", f"Относительная плотность газа по водороду равна {n_(m / 2)}. Какой это может быть газ?", f"Газдың сутек бойынша салыстырмалы тығыздығы {n_(m / 2)}. Бұл қай газ болуы мүмкін?"), ce(f), [ce(x) for x in R.sample(o, 3)], rf"$M = 2D = 2 \cdot {n_(m / 2)} = {n_(m)}$. " + Mw(f) + ".")
    big = R.choice([0, 1]); q = R.sample([x for x in GASN if (M(x) < 29) == (big == 1) and x not in ("NO", "C2H6")], 3)
    r = R.choice([x for x in GASN if (M(x) > 29) == (big == 1) and x not in ("NO", "C2H6", "N2", "CO", "C2H4")])
    return mc(L(f"Which gas is {'heavier' if big else 'lighter'} than air?", f"Какой газ {'тяжелее' if big else 'легче'} воздуха?", f"Қай газ ауадан {'ауыр' if big else 'жеңіл'}?") + L(" (The average molar mass of air is 29 g/mol.)", " (Средняя молярная масса воздуха 29 г/моль.)", " (Ауаның орташа молярлық массасы 29 г/моль.)"), ce(r), [ce(x) for x in q], Mw(r) + (f", ${n_(M(r))} {'>' if big else '<'} 29$."))
@tpl("qc_which", 3)
def _(R):
    """Which amount contains the most molecules?"""
    g = R.sample([x for x in GASN if x not in ("Cl2",)], 4); qs = R.sample([F(1, 2), F(3, 4), 1, F(5, 4), F(3, 2), 2, F(1, 4)], 4); big = R.choice([0, 1]); o = sorted(zip(qs, g), reverse=bool(big)); kinds = R.sample([0, 0, 1, 2], 4)
    def t(q, f, k):
        if k == 0: return L(f"{n_(M(f) * q)} g of ", f"{n_(M(f) * q)} г ", f"{n_(M(f) * q)} г ") + ce(f)
        if k == 1: return L(f"{n_(F(224, 10) * q)} L of ", f"{n_(F(224, 10) * q)} л ", f"{n_(F(224, 10) * q)} л ") + ce(f)
        return L(f"{n_(q)} mol of ", f"{n_(q)} моль ", f"{n_(q)} моль ") + ce(f)
    ts = [t(q, f, k) for (q, f), k in zip(o, kinds)]
    return mc(L(f"Which sample of gas contains the {'most' if big else 'fewest'} molecules? The volumes are given at standard conditions (22.4 L/mol).", f"В какой порции газа {'больше' if big else 'меньше'} всего молекул? Объёмы даны при нормальных условиях (22,4 л/моль).", f"Газдың қай мөлшерінде молекула саны ең {'көп' if big else 'аз'}? Көлемдер қалыпты жағдайда берілген (22,4 л/моль).") + ar(*g), ts[0], ts[1:], L("The number of molecules depends only on the number of moles: ", "Число молекул зависит только от количества вещества: ", "Молекула саны тек зат мөлшеріне байланысты: ") + "; ".join(rf"$n(\mathrm{{{tx(f)}}}) = {n_(q)}$" for q, f in o) + L(" mol.", " моль.", " моль."))
@tpl("qc_mixgas", 3)
def _(R):
    a, b = R.sample(["H2", "O2", "N2", "CO2", "CH4", "He", "CO", "SO2"], 2); x, y = R.choice([1, 2, 3, 4]), R.choice([1, 2, 3, 4]); v = F(x * M(a) + y * M(b), x + y)
    if x == y == 1 or v.denominator > 10: return None
    return an(R, L(f"A mixture contains {x} mol of {ce(a)} and {y} mol of {ce(b)}. What is the average molar mass of the mixture?", f"В смеси {x} моль {ce(a)} и {y} моль {ce(b)}. Чему равна средняя молярная масса смеси?", f"Қоспада {x} моль {ce(a)} және {y} моль {ce(b)} бар. Қоспаның орташа молярлық массасы неге тең?") + ar(a, b), v, [F(M(a) + M(b), 2), M(a) + M(b), x * M(a) + y * M(b), F(y * M(a) + x * M(b), x + y)], rf"$\frac{{{x} \cdot {n_(M(a))} + {y} \cdot {n_(M(b))}}}{{{x} + {y}}} = {n_(v)}$.", gmol)
deck("qc_deck", 1, """
What is one mole? | An amount that contains $6.02 \\times 10^{23}$ particles | 1 gram of any substance ;; 22.4 grams of any gas ;; The mass of one molecule | The number of particles in one mole is called the Avogadro constant.
Что такое один моль? | Количество вещества, в котором $6.02 \\times 10^{23}$ частиц | 1 грамм любого вещества ;; 22,4 грамма любого газа ;; Масса одной молекулы | Число частиц в одном моле называют постоянной Авогадро.
Бір моль деген не? | $6.02 \\times 10^{23}$ бөлшегі бар зат мөлшері | Кез келген заттың 1 грамы ;; Кез келген газдың 22,4 грамы ;; Бір молекуланың массасы | Бір мольдегі бөлшек саны Авогадро тұрақтысы деп аталады.
Equal volumes of two gases are taken at the same temperature and pressure. What is equal in them? | The number of molecules | The mass ;; The density ;; The number of atoms | This is Avogadro's law. The masses differ because the molecules have different masses.
Взяли равные объёмы двух газов при одинаковых температуре и давлении. Что в них одинаково? | Число молекул | Масса ;; Плотность ;; Число атомов | Это закон Авогадро. Массы разные, потому что массы молекул разные.
Бірдей температура мен қысымда екі газдың тең көлемін алды. Оларда не бірдей? | Молекула саны | Массасы ;; Тығыздығы ;; Атом саны | Бұл Авогадро заңы. Молекулаларының массасы әртүрлі болғандықтан, газдардың массасы да әртүрлі.
What is the unit of molar mass? | g/mol | mol/g ;; g/L ;; mol/L | It is the mass of one mole: grams divided by moles.
В каких единицах измеряется молярная масса? | г/моль | моль/г ;; г/л ;; моль/л | Это масса одного моля: граммы делят на моли.
Молярлық массаның өлшем бірлігі қандай? | г/моль | моль/г ;; г/л ;; моль/л | Бұл бір мольдің массасы: грамды мольге бөледі.
What does the coefficient 3 mean in `N2 + 3H2 <-> 2NH3`? | Three moles of hydrogen react with one mole of nitrogen | Three grams of hydrogen react with one gram of nitrogen ;; Hydrogen is three times heavier ;; The reaction takes three hours | Coefficients show the ratio of moles, not of grams.
Что означает коэффициент 3 в уравнении `N2 + 3H2 <-> 2NH3`? | С одним молем азота реагируют три моля водорода | С одним граммом азота реагируют три грамма водорода ;; Водород в три раза тяжелее ;; Реакция длится три часа | Коэффициенты показывают отношение количеств в молях, а не в граммах.
`N2 + 3H2 <-> 2NH3` теңдеуіндегі 3 коэффициенті нені білдіреді? | Бір моль азотпен үш моль сутек әрекеттеседі | Бір грамм азотпен үш грамм сутек әрекеттеседі ;; Сутек үш есе ауыр ;; Реакция үш сағатқа созылады | Коэффициенттер грамм емес, моль қатынасын көрсетеді.
Why does the total mass not change in a chemical reaction? | The atoms only change partners, and none of them disappears | The molecules stay the same ;; The volume stays the same ;; Gases have no mass | This is the law of conservation of mass.
Почему в химической реакции не меняется общая масса? | Атомы только перегруппировываются, ни один не исчезает | Молекулы остаются прежними ;; Не меняется объём ;; У газов нет массы | Это закон сохранения массы.
Химиялық реакцияда жалпы масса неге өзгермейді? | Атомдар тек қайта топтасады, ешқайсысы жоғалмайды | Молекулалар сол күйінде қалады ;; Көлем өзгермейді ;; Газдардың массасы жоқ | Бұл масса сақталу заңы.
""".replace("\\\\", "\\"))

# ---- mass fractions and formulas ----
@tpl("qw_el", 1)
def _(R):
    f, n = sub(R); p = parse(f); e = R.choice(list(p)); v = F(AR[e] * p[e] * 100) / M(f); r = lambda x: round(float(x), 1); o = [F(AR[e] * 100) / M(f) if p[e] > 1 else None, 100 - v, F(p[e] * 100, sum(p.values())), v * F(3, 2) if v < 60 else v / 2, v * F(4, 5)]; ws = []
    if v == 50: return None
    for x in o:
        if x is not None and abs(x - v) > v / 15 and all(abs(x - y) > y / 20 for y in ws): ws.append(x)
    return mc(L(f"What is the mass fraction of {EL[e].en} in {n.v[0]}, {ce(f)}?", f"Чему равна массовая доля {EL[e].rug} в веществе {ce(f)}?", f"{ce(f)} затындағы {EL[e].kk} элементінің массалық үлесі неге тең?") + ar(f), f"${r(v):g}$", [f"${r(x):g}$" for x in ws], Mw(f) + rf", $w = \frac{{{str(p[e]) + ' ' + chr(92) + 'cdot ' if p[e] > 1 else ''}{n_(AR[e])}}}{{{n_(M(f))}}} \cdot 100 \approx {r(v):g}$.", pc_) if len(ws) >= 3 else None
@tpl("qw_mass", 2)
def _(R):
    f, n = sub(R); p = parse(f); e = R.choice(list(p)); q = R.choice([F(1, 2), 1, 2, 3, 5, F(1, 10), F(1, 5), 10]); x, v = M(f) * q, AR[e] * p[e] * q
    if not ok(x, 4): return None
    return an(R, L(f"What mass of {EL[e].en} is there in {n_(x)} g of {n.v[0]}, {ce(f)}?", f"Какая масса {EL[e].rug} содержится в {n_(x)} г вещества {ce(f)}?", f"{n_(x)} г {ce(f)} затында {EL[e].kk} элементінің массасы қандай?") + ar(f), v, [AR[e] * q if p[e] > 1 else 2 * v, x - v, v * 2, v / 2], rf"$n = \frac{{{n_(x)}}}{{{n_(M(f))}}} = {n_(q)}$, $m(\mathrm{{{e}}}) = {n_(q)} \cdot {p[e]} \cdot {n_(AR[e])} = {n_(v)}$.", g_)
@tpl("qw_most", 2)
def _(R):
    e, s = R.choice([("N", "NH4NO3 KNO3 NaNO3 NH4Cl (NH4)2SO4 CO(NH2)2 NH3 Ca(NO3)2"), ("Fe", "FeO Fe2O3 Fe3O4 FeS FeS2 FeCO3 FeCl3 FeSO4"), ("O", "H2O CO2 SO2 SO3 CaO P2O5 SiO2 Fe2O3 MgO"), ("Cu", "CuO Cu2O CuS Cu2S CuSO4 CuCl2 CuCO3"), ("S", "H2S SO2 SO3 FeS2 Na2S H2SO4 K2SO4"), ("K", "KCl K2O KNO3 K2CO3 K2SO4 KBr K3PO4")]); q = R.sample(s.split(), 4); w = lambda f: F(AR[e] * parse(f)[e] * 100) / M(f); big = R.choice([0, 1]); q.sort(key=w, reverse=bool(big))
    if abs(w(q[0]) - w(q[1])) < 2: return None
    return mc(L(f"In which substance is the mass fraction of {EL[e].en} the {'largest' if big else 'smallest'}?", f"В каком веществе массовая доля {EL[e].rug} {'наибольшая' if big else 'наименьшая'}?", f"Қай затта {EL[e].kk} элементінің массалық үлесі ең {'үлкен' if big else 'аз'}?") + ar(*q), ce(q[0]), [ce(x) for x in q[1:]], "; ".join(f"{ce(x)}: ${float(w(x)):.1f}\\,\\%$" for x in q) + ".")
EMP = "SO2 SO3 P2O5 N2O5 NO2 Fe2O3 FeO Fe3O4 Cr2O3 CH4 C2H6 C3H8 CuO Cu2O Al2O3 MnO2 CO2 Na2SO4 K2CO3 KNO3 NaNO3 CaCO3 MgSO4 K2SO4 Na2CO3 CuSO4 Na2SO3 KClO3 K2CrO4 K2Cr2O7 KMnO4".split()
@tpl("qw_emp", 3)
def _(R):
    f = R.choice(EMP); p = parse(f); w = {e: round(float(AR[e] * n * 100 / M(f)), 1) for e, n in p.items()}; es = list(p); k = [p[e] for e in es]
    w[es[-1]] = round(100 - sum(w[e] for e in es[:-1]), 1)
    def mk(c): return "".join(e + (str(n) if n > 1 else "") for e, n in zip(es, c))
    alts = [c for i in range(len(k)) for s in (-1, 1, 2) for c in [k[:i] + [k[i] + s] + k[i + 1:]] if c[i] > 0 and math.gcd(*c) == 1]; alts = [mk(c) for c in alts if c != k]; R.shuffle(alts); g = math.gcd(*k)
    if g > 1: return None
    sh = lambda i: ", ".join(f"{EL[e].name.v[i]} {w[e]:g}%" if i == 0 else f"{EL[e].name.v[i]} {w[e]:g} %" for e in es); n = [round(w[e] / float(AR[e]), 2) for e in es]
    return mc(L(f"A compound contains by mass: {sh(0)}. What is its simplest formula?", f"Массовые доли элементов в веществе: {sh(1)}. Какова его простейшая формула?", f"Заттағы элементтердің массалық үлестері: {sh(2)}. Оның қарапайым формуласы қандай?") + ar(f), ce(mk(k)), [ce(x) for x in dict.fromkeys(alts)][:4], L("Divide each percentage by the atomic mass: ", "Разделите каждую долю на атомную массу: ", "Әр үлесті атомдық массаға бөліңіз: ") + " : ".join(f"${x:g}$" for x in n) + f" $\\approx$ " + " : ".join(map(str, k)) + ".")
HYD = [("CuSO4", 5), ("FeSO4", 7), ("Na2CO3", 10), ("Na2SO4", 10), ("MgSO4", 7), ("CaSO4", 2), ("BaCl2", 2), ("CaCl2", 6), ("ZnSO4", 7)]
@tpl("qw_hyd", 2)
def _(R):
    s, k = R.choice(HYD); f = f"{s}*{k}H2O"; m = M(f); q = R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2]); w = R.choice([0, 1])
    if w: v = F(k * 1800) / m; return mc(WHh(f"What is the mass fraction of water in the crystal hydrate `{f}`?", f"Чему равна массовая доля воды в кристаллогидрате `{f}`?", f"`{f}` кристаллогидратындағы судың массалық үлесі неге тең?") + ar(f), f"${float(v):.1f}$", [f"${float(x):.1f}$" for x in (F(1800) / m, 100 - v, F(k * 1800) / M(s) if k * 18 < M(s) else v / 2, v * F(4, 5))], Mw2(f, m) + rf", $w = \frac{{{k} \cdot 18}}{{{n_(m)}}} \cdot 100 \approx {float(v):.1f}$.", pc_)
    x, v = m * q, M(s) * q
    if not ok(x, 4) or not ok(v, 4): return None
    return an(R, WHh(f"What mass of anhydrous `{s}` is left when {n_(x)} g of `{f}` loses all its water?", f"Какая масса безводной соли `{s}` останется, если {n_(x)} г `{f}` потеряют всю воду?", f"{n_(x)} г `{f}` барлық суын жоғалтса, сусыз `{s}` тұзының қандай массасы қалады?") + ar(f), v, [x - v, 18 * q, x - 18 * q, v / 2], rf"$n = \frac{{{n_(x)}}}{{{n_(m)}}} = {n_(q)}$, $m = {n_(q)} \cdot {n_(M(s))} = {n_(v)}$.", g_)
WHh = T3
def Mw2(f, m): return rf"$M(\mathrm{{{tx(f)}}}) = {n_(m)}$"
@tpl("qw_dens", 3)
def _(R):
    n, h = R.choice([(1, 4), (2, 6), (3, 8), (4, 10), (2, 4), (3, 6), (4, 8), (2, 2), (6, 6), (5, 12), (5, 10), (4, 6), (3, 4)]); f = lambda a, b: f"C{a if a > 1 else ''}H{b}"; m = 12 * n + h; w = round(1200 * n / m, 1); D = F(m, 2)
    alts = [f(a, b) for a, b in [(n + 1, h + 2), (n, h + 2), (n - 1, h - 2), (n, h - 2), (n + 1, h)] if a > 0 and 0 < b <= 2 * a + 2]
    return mc(L(f"A hydrocarbon contains {w:g}% carbon, and its density relative to hydrogen is {n_(D)}. What is its molecular formula?", f"Углеводород содержит {w:g} % углерода, его относительная плотность по водороду {n_(D)}. Какова его молекулярная формула?", f"Көмірсутектің құрамында {w:g} % көміртек бар, сутек бойынша салыстырмалы тығыздығы {n_(D)}. Оның молекулалық формуласы қандай?") + ar("CH4"), ce(f(n, h)), [ce(x) for x in alts], rf"$M = 2 \cdot {n_(D)} = {m}$, $n(\mathrm{{C}}) = \frac{{{m} \cdot {w / 100:g}}}{{12}} \approx {n}$, $n(\mathrm{{H}}) = {m} - 12 \cdot {n} = {h}$.")
@tpl("qw_ore", 2)
def _(R):
    f, e, nm = R.choice([("Fe2O3", "Fe", ("hematite ore", "красного железняка", "қызыл теміртас")), ("Fe3O4", "Fe", ("magnetite ore", "магнитного железняка", "магнитті теміртас")), ("CaCO3", "Ca", ("limestone", "известняка", "әктас")), ("Al2O3", "Al", ("bauxite", "боксита", "боксит")), ("CuS", "Cu", ("copper ore", "медной руды", "мыс кені")), ("PbS", "Pb", ("galena ore", "свинцового блеска", "қорғасын кені"))]); a = R.choice([60, 70, 75, 80, 85, 90, 95, 50, 40]); m = R.choice([100, 200, 250, 400, 500, 1000, 50]); v = F(m * a, 100)
    w = R.choice([0, 1]); z = v * AR[e] * parse(f)[e] / M(f)
    if w == 0 or not ok(z): return an(R, WHh(f"{m} g of {nm[0]} contains {100 - a}% impurities. What mass of pure `{f}` is in it?", f"{m} г {nm[1]} содержат {100 - a} % примесей. Какая масса чистого `{f}` в них содержится?", f"{m} г {nm[2]} құрамында {100 - a} % қоспа бар. Онда таза `{f}` массасы қанша?"), v, [m - v, m, F(m * (a - 10), 100), v / 2], rf"${m} \cdot {n_(F(a, 100))} = {n_(v)}$.", g_)
    return an(R, WHh(f"{m} g of {nm[0]} contains {a}% of `{f}`. What mass of {EL[e].en} is in it?", f"{m} г {nm[1]} содержат {a} % `{f}`. Какая масса {EL[e].rug} в них содержится?", f"{m} г {nm[2]} құрамында {a} % `{f}` бар. Онда {EL[e].kk} массасы қанша?") + ar(f), z, [v, v / 2, m * AR[e] * parse(f)[e] / M(f) if ok(m * AR[e] * parse(f)[e] / M(f)) else 2 * z, z / 2], rf"$m(\mathrm{{{tx(f)}}}) = {n_(v)}$, $m(\mathrm{{{e}}}) = {n_(v)} \cdot \frac{{{n_(AR[e] * parse(f)[e])}}}{{{n_(M(f))}}} = {n_(z)}$.", g_)

# ---- equations, yield ----
EQ = [Rx(x) for x in """2H2 + O2 -> 2H2O|2Mg + O2 -> 2MgO|4Al + 3O2 -> 2Al2O3|CaCO3 -> CaO + CO2|Zn + 2HCl -> ZnCl2 + H2|Fe + CuSO4 -> FeSO4 + Cu|2Na + 2H2O -> 2NaOH + H2|CH4 + 2O2 -> CO2 + 2H2O|N2 + 3H2 -> 2NH3|CuO + H2 -> Cu + H2O|Fe2O3 + 3CO -> 2Fe + 3CO2|2KClO3 -> 2KCl + 3O2|CaO + H2O -> Ca(OH)2|2Al + 6HCl -> 2AlCl3 + 3H2|C + O2 -> CO2|S + O2 -> SO2|2SO2 + O2 -> 2SO3|Mg + 2HCl -> MgCl2 + H2|CaCO3 + 2HCl -> CaCl2 + CO2 + H2O|NaOH + HCl -> NaCl + H2O|2NaOH + H2SO4 -> Na2SO4 + 2H2O|2Fe + 3Cl2 -> 2FeCl3|2H2O2 -> 2H2O + O2|4P + 5O2 -> 2P2O5|Ca + 2H2O -> Ca(OH)2 + H2|C2H4 + 3O2 -> 2CO2 + 2H2O|C3H8 + 5O2 -> 3CO2 + 4H2O|BaCl2 + Na2SO4 -> BaSO4 + 2NaCl|Cu(OH)2 -> CuO + H2O|2Al + Fe2O3 -> Al2O3 + 2Fe|4NH3 + 5O2 -> 4NO + 6H2O|2NaHCO3 -> Na2CO3 + CO2 + H2O|SiO2 + 2C -> Si + 2CO|WO3 + 3H2 -> W + 3H2O""".split("|") if "W" not in x]
GASF = {"H2", "O2", "N2", "CO2", "CO", "CH4", "NH3", "SO2", "Cl2", "C2H4", "C3H8", "NO", "HCl"}
@tpl("qy_coef", 1)
def _(R):
    r = R.choice(EQ + XEQ); w = R.choice([0, 1]); side = r.l + r.r; k, f = R.choice(side); v = r.sum() if w else k
    return mc(L(f"Balance the equation {r.tex(hide=True)}. What is {'the sum of all coefficients' if w else 'the coefficient before ' + ce(f)}?", f"Расставьте коэффициенты в схеме {r.tex(hide=True)}. Чему равна {'сумма всех коэффициентов' if w else 'величина коэффициента перед ' + ce(f)}?", f"{r.tex(hide=True)} сызбасын теңестіріңіз. {'Барлық коэффициенттердің қосындысы' if w else ce(f) + ' алдындағы коэффициент'} неге тең?"), v, [x for x in ([v - 1, v + 1, v + 2, v - 2, v + 3] if w else [1, 2, 3, 4, 5, 6]) if x > 0 and x != v][:3] if w else R.sample([x for x in (1, 2, 3, 4, 5, 6) if x != v], 3), r.tex() + ".")
XEQ = [Rx(x) for x in "Fe2O3 + 2Al -> 2Fe + Al2O3|4FeS2 + 11O2 -> 2Fe2O3 + 8SO2|2C2H6 + 7O2 -> 4CO2 + 6H2O|Al2(SO4)3 + 6NaOH -> 2Al(OH)3 + 3Na2SO4|Ca(OH)2 + 2HNO3 -> Ca(NO3)2 + 2H2O|FeCl3 + 3NaOH -> Fe(OH)3 + 3NaCl|3Ca(OH)2 + 2H3PO4 -> Ca3(PO4)2 + 6H2O|2C2H2 + 5O2 -> 4CO2 + 2H2O|Al2O3 + 3H2SO4 -> Al2(SO4)3 + 3H2O|2KMnO4 -> K2MnO4 + MnO2 + O2|P2O5 + 3H2O -> 2H3PO4|Na2CO3 + 2HCl -> 2NaCl + CO2 + H2O|2Cu(NO3)2 -> 2CuO + 4NO2 + O2|4Fe(OH)2 + O2 + 2H2O -> 4Fe(OH)3".split("|")]
QS = [F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), 1, F(3, 2), 2, 3, 4, 5]
def task(R, gas=None):
    """An equation, a given substance and a wanted one with convenient amounts."""
    r = R.choice(EQ); a = R.choice(r.l); b = R.choice(r.r if R.random() < .8 or len(r.l) < 2 else [x for x in r.l if x != a]); t = R.choice(QS); na, nb = a[0] * t, b[0] * t
    return r, a[1], b[1], F(na), F(nb)
def given(f, n, R, w=None):
    """The amount n of a substance as a mass, a volume of gas, or moles."""
    k = w or ("V" if f in GASF and R.random() < .5 else "m")
    return (k, F(224, 10) * n, l_) if k == "V" else (k, M(f) * n, g_)
def tx0(f): return rf"\mathrm{{{tx(f)}}}"
@tpl("qy_mass", 2)
def _(R):
    r, a, b, na, nb = task(R); k, x, u = given(a, na, R); k2, y, u2 = given(b, nb, R)
    if not ok(x) or not ok(y) or x > 2000 or y > 2000: return None
    U_ = u.v; W_ = ("volume", "объём", "көлемі") if k2 == "V" else ("mass", "масса", "массасы"); rat = F(nb, na); stp = STP if "V" in (k, k2) else ""; left = b in [f for _, f in r.l]
    st = L(f"What {W_[0]} of {ce(b)} is {'needed for the reaction with' if left else 'formed from'} {n_(x)}{U_[0]} of {ce(a)}? {r.tex()}.", f"Какой{'' if k2 == 'V' else 'ова'[0:0] + 'ова'[3:]} {W_[1]} {ce(b)} {'нужен' if k2 == 'V' else 'нужна'} для реакции с {n_(x)}{U_[1]} {ce(a)}? {r.tex()}" if left else f"{'Какой объём' if k2 == 'V' else 'Какая масса'} {ce(b)} образуется из {n_(x)}{U_[1]} {ce(a)}? {r.tex()}.", f"{n_(x)}{U_[2]} {ce(a)} {'толық әрекеттесуі үшін' if left else 'затынан'} {ce(b)} қандай {W_[2][:-2] + ('і' if k2 == 'V' else 'сы')} {'керек' if left else 'түзіледі'}? {r.tex()}.")
    if left: st = L(st.v[0], f"{'Какой объём' if k2 == 'V' else 'Какая масса'} {ce(b)} {'нужен' if k2 == 'V' else 'нужна'} для полной реакции с {n_(x)}{U_[1]} {ce(a)}? {r.tex()}.", f"{n_(x)}{U_[2]} {ce(a)} толық әрекеттесуі үшін {ce(b)} затының қандай {W_[2]} керек? {r.tex()}.")
    else: st = L(st.v[0], st.v[1], f"{n_(x)}{U_[2]} {ce(a)} жұмсалғанда {ce(b)} затының қандай {W_[2]} түзіледі? {r.tex()}.")
    un = lambda f, k_: F(224, 10) if k_ == "V" else M(f); w = [un(b, k2) * na if rat != 1 else 2 * y, un(b, k2) * na / rat if rat != 1 else y / 2, 2 * y, y / 2, x]
    return an(R, st + stp + ar(a, b), y, w, rf"$n({tx0(a)}) = \frac{{{n_(x)}}}{{{n_(un(a, k))}}} = {n_(na)}$" + L(" mol, ", " моль, ", " моль, ") + rf"$n({tx0(b)}) = {n_(nb)}$" + L(" mol, ", " моль, ", " моль, ") + rf"${n_(nb)} \cdot {n_(un(b, k2))} = {n_(y)}$.", u2)
PROD = [r for r in EQ if len(r.r) >= 1]
@tpl("qy_yield", 2)
def _(R):
    r = R.choice(EQ); a = R.choice(r.l); b = R.choice([x for x in r.r if x[1] != "H2O"] or r.r); t = R.choice(QS); p = R.choice([50, 60, 70, 75, 80, 85, 90, 95]); na, nb = F(a[0]) * t, F(b[0]) * t; x, th = M(a[1]) * na, M(b[1]) * nb; y = th * p / 100; w = R.choice([0, 1])
    if not ok(x) or not ok(y) or not ok(th) or x > 2000: return None
    if w == 0: return an(R, L(f"{n_(x)} g of {ce(a[1])} gave {n_(y)} g of {ce(b[1])}. What is the yield of the product? {r.tex()}.", f"Из {n_(x)} г {ce(a[1])} получили {n_(y)} г {ce(b[1])}. Чему равен выход продукта? {r.tex()}.", f"{n_(x)} г {ce(a[1])} затынан {n_(y)} г {ce(b[1])} алынды. Өнімнің шығымы неге тең? {r.tex()}.") + ar(a[1], b[1]), p, [100 - p if p != 50 else 25, F(y * 100) / x if y < x and ok(F(y * 100) / x) else None, p - 10, p + 5 if p < 95 else 65, p - 20], L("By the equation: ", "По уравнению: ", "Теңдеу бойынша: ") + rf"$n({tx0(a[1])}) = {n_(na)}$, $n({tx0(b[1])}) = {n_(nb)}$, $m = {n_(th)}$; $\frac{{{n_(y)}}}{{{n_(th)}}} \cdot 100 = {p}$.", pc_)
    return an(R, L(f"What mass of {ce(b[1])} can be obtained from {n_(x)} g of {ce(a[1])} if the yield is {p}%? {r.tex()}.", f"Какую массу {ce(b[1])} можно получить из {n_(x)} г {ce(a[1])}, если выход продукта {p} %? {r.tex()}.", f"Өнім шығымы {p} % болса, {n_(x)} г {ce(a[1])} затынан {ce(b[1])} затының қандай массасын алуға болады? {r.tex()}.") + ar(a[1], b[1]), y, [th, th * 100 / p if ok(th * 100 / p) else None, y / 2, x * p / 100 if ok(x * p / 100) else None], L("By the equation: ", "По уравнению: ", "Теңдеу бойынша: ") + rf"$n({tx0(a[1])}) = {n_(na)}$, $n({tx0(b[1])}) = {n_(nb)}$, $m = {n_(th)}$; ${n_(th)} \cdot {n_(F(p, 100))} = {n_(y)}$.", g_)
@tpl("qy_imp", 3)
def _(R):
    r, a, b = R.choice([("CaCO3 -> CaO + CO2", "CaCO3", "CO2"), ("CaCO3 -> CaO + CO2", "CaCO3", "CaO"), ("Fe2O3 + 3CO -> 2Fe + 3CO2", "Fe2O3", "Fe"), ("Zn + 2HCl -> ZnCl2 + H2", "Zn", "H2"), ("CaCO3 + 2HCl -> CaCl2 + CO2 + H2O", "CaCO3", "CO2"), ("2Al + 6HCl -> 2AlCl3 + 3H2", "Al", "H2"), ("2NaHCO3 -> Na2CO3 + CO2 + H2O", "NaHCO3", "CO2"), ("Fe + 2HCl -> FeCl2 + H2", "Fe", "H2")]); r = Rx(r); q = R.choice([10, 20, 25, 5, 15, 40, 30]); n = R.choice([F(1, 5), F(2, 5), F(1, 2), 1, 2, 3, 4, 5, 10]) * r.k(a); nb = F(n) * r.k(b) / r.k(a); m = M(a) * n * 100 / (100 - q); V = b in GASF; y = nb * (F(224, 10) if V else M(b)); u = l_ if V else g_
    if not ok(m) or not ok(y) or m > 5000: return None
    return an(R, L(f"What {'volume' if V else 'mass'} of {ce(b)} is obtained from {n_(m)} g of {ce(a)} with {q}% impurities? {r.tex()}.", f"{'Какой объём' if V else 'Какая масса'} {ce(b)} получится из {n_(m)} г {ce(a)}, содержащего {q} % примесей? {r.tex()}.", f"Құрамында {q} % қоспасы бар {n_(m)} г {ce(a)} үлгісінен {ce(b)} затының қандай {'көлемі' if V else 'массасы'} алынады? {r.tex()}.") + (STP if V else "") + ar(a, *([] if V else [b])), y, [y * 100 / (100 - q) if ok(y * 100 / (100 - q)) else None, y * q / (100 - q) if ok(y * q / (100 - q)) else None, 2 * y, y / 2], L("Pure substance: ", "Чистого вещества: ", "Таза зат: ") + rf"${n_(m)} \cdot {n_(F(100 - q, 100))} = {n_(M(a) * n)}$" + L(" g, ", " г, ", " г, ") + rf"$n({tx0(a)}) = {n_(n)}$, $n({tx0(b)}) = {n_(nb)}$, ${n_(nb)} \cdot {n_(F(224, 10) if V else M(b))} = {n_(y)}$.", u)
@tpl("qy_lim", 3)
def _(R):
    r = R.choice([x for x in EQ if len(x.l) == 2 and "H2O" not in [f for _, f in x.l]]); (ka, a), (kb, b) = r.l; kc, c = R.choice([x for x in r.r]); t, ex = R.choice(QS), R.choice([F(1, 2), 1, 2, F(1, 5), F(1, 10)]); na, nb = F(ka * t), F(kb * t) + ex
    if R.random() < .5: na, nb = F(ka * t) + ex, F(kb * t)
    x, y = M(a) * na, M(b) * nb; z = M(c) * kc * t; lim = a if na / ka < nb / kb else b
    if not all(ok(q) for q in (x, y, z)) or max(x, y) > 1500: return None
    bad = M(c) * kc * max(na / ka, nb / kb)
    return an(R, L(f"{n_(x)} g of {ce(a)} was mixed with {n_(y)} g of {ce(b)}. What mass of {ce(c)} is formed? {r.tex()}.", f"Смешали {n_(x)} г {ce(a)} и {n_(y)} г {ce(b)}. Какая масса {ce(c)} образуется? {r.tex()}.", f"{n_(x)} г {ce(a)} мен {n_(y)} г {ce(b)} араластырылды. {ce(c)} затының қандай массасы түзіледі? {r.tex()}.") + ar(a, b, c), z, [bad if ok(bad) else None, (z + bad) / 2 if ok((z + bad) / 2) else None, 2 * z, z / 2], rf"$n({tx0(a)}) = {n_(na)}$, $n({tx0(b)}) = {n_(nb)}$. " + L(f"{ce(lim)} runs out first, so it decides the amount: ", f"Сначала закончится {ce(lim)}, по нему и считаем: ", f"Алдымен {ce(lim)} таусылады, есеп сол бойынша жүргізіледі: ") + rf"$n({tx0(c)}) = {n_(F(kc * t))}$, $m = {n_(z)}$.", g_)
@tpl("qy_gasvol", 1)
def _(R):
    r = R.choice([Rx(x) for x in ("2H2 + O2 -> 2H2O", "N2 + 3H2 -> 2NH3", "CH4 + 2O2 -> CO2 + 2H2O", "2CO + O2 -> 2CO2", "2SO2 + O2 -> 2SO3", "C3H8 + 5O2 -> 3CO2 + 4H2O", "C2H4 + 3O2 -> 2CO2 + 2H2O", "H2 + Cl2 -> 2HCl", "2C2H2 + 5O2 -> 4CO2 + 2H2O", "2C4H10 + 13O2 -> 8CO2 + 10H2O", "4NH3 + 3O2 -> 2N2 + 6H2O", "2NO + O2 -> 2NO2")]); (k, a), (j, b) = r.l if R.random() < .5 else r.l[::-1]; v = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]) * k; z = F(v * j, k); air = b == "O2" and R.random() < .3; z2 = z * 5 if air else z
    return an(R, L(f"What volume of {'air (one fifth of it is oxygen)' if air else ce(b)} is needed for the complete reaction with {v} L of {ce(a)}? All volumes are measured at the same conditions. {r.tex()}.", f"Какой объём {'воздуха (пятая часть его объёма кислород)' if air else ce(b)} нужен для полной реакции с {v} л {ce(a)}? Объёмы измерены при одинаковых условиях. {r.tex()}.", f"{v} л {ce(a)} толық әрекеттесуі үшін {'қанша көлем ауа (көлемінің бестен бірі оттек)' if air else ce(b) + ' газының қандай көлемі'} керек? Көлемдер бірдей жағдайда өлшенген. {r.tex()}."), z2, [v, F(v * k, j), 2 * z2, z if air else z + v], L("Volumes of gases are in the same ratio as the coefficients: ", "Объёмы газов относятся как коэффициенты: ", "Газ көлемдерінің қатынасы коэффициенттер қатынасына тең: ") + rf"${v} \cdot \frac{{{j}}}{{{k}}} = {n_(z)}$" + (rf", ${n_(z)} \cdot 5 = {n_(z2)}$." if air else "."), l_)

# ---- solutions ----
SOLS = [x for x in "NaCl KCl NaOH KOH KNO3 Na2SO4 CuSO4 Na2CO3 CaCl2 AgNO3 KBr NH4Cl H2SO4 HCl HNO3".split()]
SALT0 = L("salt", "соли", "тұз"); 
@tpl("qs_w", 1)
def _(R):
    a, b = R.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80]), R.choice([20, 35, 40, 45, 60, 80, 85, 90, 95, 100, 120, 150, 160, 170, 180, 185, 190, 200, 240, 360, 380, 450, 475, 480]); s = a + b; w = F(a * 100, s); k = R.choice([0, 1, 2])
    if w.denominator > 2 or w > 60: return None
    if k == 0: return an(R, L(f"{a} g of salt was dissolved in {b} g of water. What is the mass fraction of the salt in the solution?", f"{a} г соли растворили в {b} г воды. Чему равна массовая доля соли в растворе?", f"{a} г тұзды {b} г суда ерітті. Ерітіндідегі тұздың массалық үлесі неге тең?"), w, [F(a * 100, b) if ok(F(a * 100, b)) else None, 100 - w, 2 * w, w / 2], rf"$\frac{{{a}}}{{{a} + {b}}} \cdot 100 = {n_(w)}$.", pc_)
    if k == 1: return an(R, L(f"What mass of salt is there in {s} g of a {n_(w)}% solution?", f"Какая масса соли содержится в {s} г {n_(w)} %-го раствора?", f"{s} г {n_(w)} %-дық ерітіндіде қанша тұз бар?"), a, [b, F(s, a) if ok(F(s, a)) else None, 2 * a, F(a, 2)], rf"${s} \cdot {n_(w / 100)} = {a}$.", g_)
    return an(R, L(f"What mass of water is needed to prepare {s} g of a {n_(w)}% solution of salt?", f"Сколько граммов воды нужно, чтобы приготовить {s} г {n_(w)} %-го раствора соли?", f"{s} г {n_(w)} %-дық тұз ерітіндісін дайындау үшін неше грамм су керек?"), b, [a, s, b / F(2), s - a / F(2)], L("Salt: ", "Соли: ", "Тұз: ") + rf"${s} \cdot {n_(w / 100)} = {a}$" + L(" g; water: ", " г; воды: ", " г; су: ") + rf"${s} - {a} = {b}$.", g_)
@tpl("qs_dil", 2)
def _(R):
    m, p, q, k = R.choice([50, 100, 150, 200, 250, 300, 400, 500]), R.choice([10, 20, 25, 30, 40, 50, 15]), R.choice([5, 10, 15, 20, 30]), R.choice([0, 1, 2]); s = F(m * p, 100)
    if k == 0:
        x = R.choice([50, 100, 150, 200, 300, 400, 500]); w = s * 100 / (m + x)
        if w.denominator > 2: return None
        return an(R, L(f"{x} g of water was added to {m} g of a {p}% solution. What is the new mass fraction of the dissolved substance?", f"К {m} г {p} %-го раствора добавили {x} г воды. Какой стала массовая доля растворённого вещества?", f"{m} г {p} %-дық ерітіндіге {x} г су қосылды. Еріген заттың жаңа массалық үлесі қандай?"), w, [p, F(p, 2), s * 100 / x if ok(s * 100 / x) else None, 2 * w], rf"$\frac{{{n_(s)}}}{{{m} + {x}}} \cdot 100 = {n_(w)}$.", pc_)
    if k == 1:
        x = s * 100 / q - m
        if q >= p or x.denominator > 1: return None
        return an(R, L(f"What mass of water must be added to {m} g of a {p}% solution to get a {q}% solution?", f"Сколько граммов воды надо добавить к {m} г {p} %-го раствора, чтобы получить {q} %-й раствор?", f"{q} %-дық ерітінді алу үшін {m} г {p} %-дық ерітіндіге неше грамм су қосу керек?"), x, [x + m, s, F(m * (p - q), 100), x / 2], rf"${m} \cdot {n_(F(p, 100))} = {n_(s)}$, $\frac{{{n_(s)}}}{{{n_(F(q, 100))}}} = {n_(x + m)}$, ${n_(x + m)} - {m} = {n_(x)}$.", g_)
    x = R.choice([5, 10, 20, 25, 40, 50, 60, 100]); w = (s + x) * 100 / (m + x)
    if w.denominator > 2 or w > 70: return None
    return an(R, L(f"{x} g of the same salt was dissolved in {m} g of its {p}% solution. What is the new mass fraction of the salt?", f"В {m} г {p} %-го раствора соли растворили ещё {x} г этой соли. Какой стала её массовая доля?", f"{m} г {p} %-дық тұз ерітіндісінде тағы {x} г осы тұз ерітілді. Оның жаңа массалық үлесі қандай?"), w, [(s + x) * 100 / m if ok((s + x) * 100 / m) else None, s * 100 / (m + x) if ok(s * 100 / (m + x)) else None, 2 * p, p + x if p + x < 100 else None], rf"$\frac{{{n_(s)} + {x}}}{{{m} + {x}}} \cdot 100 = {n_(w)}$.", pc_)
@tpl("qs_mix", 3)
def _(R):
    a, b = R.sample([50, 100, 150, 200, 250, 300, 400], 2); p, q = R.sample([5, 10, 15, 20, 30, 40, 50, 60], 2); w = F(a * p + b * q, a + b)
    if w.denominator > 2: return None
    return an(R, L(f"{a} g of a {p}% solution of an acid was mixed with {b} g of its {q}% solution. What is the mass fraction of the acid now?", f"Смешали {a} г {p} %-го и {b} г {q} %-го растворов кислоты. Какова массовая доля кислоты в полученном растворе?", f"Қышқылдың {a} г {p} %-дық және {b} г {q} %-дық ерітінділері араластырылды. Алынған ерітіндідегі қышқылдың массалық үлесі қандай?"), w, [F(p + q, 2), F(a * q + b * p, a + b) if ok(F(a * q + b * p, a + b)) else None, p + q, w + 3], rf"$\frac{{{a} \cdot {p} + {b} \cdot {q}}}{{{a} + {b}}} = {n_(w)}$.", pc_)
@tpl("qs_c", 1)
def _(R):
    f = R.choice(SOLS); c, V = R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), 1, F(3, 2), 2, F(5, 2), 3, 4]), R.choice([100, 200, 250, 400, 500, 750, 1000, 2000]); n = F(c) * V / 1000; m = n * M(f); k = R.choice([0, 1])
    if not ok(m, 4): return None
    if k == 0: return an(R, L(f"{n_(m)} g of {ce(f)} was dissolved in water, and the volume was brought to {V} mL. What is the molar concentration?", f"{n_(m)} г {ce(f)} растворили в воде и довели объём до {V} мл. Чему равна молярная концентрация раствора?", f"{n_(m)} г {ce(f)} суда ерітіліп, көлемі {V} мл-ге жеткізілді. Ерітіндінің молярлық концентрациясы неге тең?") + ar(f), c, [n if n != c else 2 * c, c * 2, c / 2, c * 10], rf"$n = \frac{{{n_(m)}}}{{{n_(M(f))}}} = {n_(n)}$, $c = \frac{{{n_(n)}}}{{{n_(F(V, 1000))}}} = {n_(c)}$.", cM)
    return an(R, L(f"What mass of {ce(f)} is needed for {V} mL of a solution with the concentration {n_(c)} mol/L?", f"Какая масса {ce(f)} нужна для приготовления {V} мл раствора с концентрацией {n_(c)} моль/л?", f"Концентрациясы {n_(c)} моль/л болатын {V} мл ерітінді дайындау үшін {ce(f)} затының қандай массасы керек?") + ar(f), m, [M(f) * c if V != 1000 else 2 * m, m * 2, m / 2, m * 10], rf"$n = cV = {n_(c)} \cdot {n_(F(V, 1000))} = {n_(n)}$, $m = {n_(n)} \cdot {n_(M(f))} = {n_(m)}$.", g_)
@tpl("qs_dilc", 2)
def _(R):
    c1, V1, k = R.choice([F(1, 2), 1, 2, 3, 4, 5, 6]), R.choice([10, 20, 25, 50, 100, 200]), R.choice([2, 4, 5, 10, 20]); c2, V2 = F(c1) / k, V1 * k; w = R.choice([0, 1])
    if w: return an(R, L(f"{V1} mL of a {n_(c1)} mol/L solution was diluted with water to {V2} mL. What is the new concentration?", f"{V1} мл раствора с концентрацией {n_(c1)} моль/л разбавили водой до {V2} мл. Какой стала концентрация?", f"Концентрациясы {n_(c1)} моль/л {V1} мл ерітіндіні сумен {V2} мл-ге дейін сұйылтты. Концентрация қандай болды?"), c2, [c1 * k, F(c1) * V1 / (V2 - V1) if ok(F(c1) * V1 / (V2 - V1)) else None, c2 * 2, c2 / 2], rf"$c_1V_1 = c_2V_2$, $c_2 = \frac{{{n_(c1)} \cdot {V1}}}{{{V2}}} = {n_(c2)}$.", cM)
    return an(R, L(f"What volume of a {n_(c1)} mol/L solution is needed to make {V2} mL of a {n_(c2)} mol/L solution?", f"Какой объём раствора с концентрацией {n_(c1)} моль/л нужен, чтобы приготовить {V2} мл раствора с концентрацией {n_(c2)} моль/л?", f"Концентрациясы {n_(c2)} моль/л {V2} мл ерітінді дайындау үшін {n_(c1)} моль/л ерітіндінің қандай көлемі керек?"), V1, [V2 - V1, 2 * V1, F(V1, 2), F(V2, 2)], rf"$V_1 = \frac{{c_2V_2}}{{c_1}} = \frac{{{n_(c2)} \cdot {V2}}}{{{n_(c1)}}} = {V1}$.", ml_)
@tpl("qs_neut", 2)
def _(R):
    a, na, b, nb = R.choice([("HCl", 1, "NaOH", 1), ("HNO3", 1, "KOH", 1), ("H2SO4", 2, "NaOH", 1), ("H2SO4", 2, "KOH", 1), ("HCl", 1, "Ba(OH)2", 2), ("HCl", 1, "Ca(OH)2", 2), ("HNO3", 1, "NaOH", 1)]); ca, Va, Vb = R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), 1, 2]), R.choice([10, 15, 20, 25, 30, 40, 50]), R.choice([10, 20, 25, 40, 50, 100]); cb = F(ca) * Va * na / (nb * Vb)
    if not ok(cb, 2) or cb > 5: return None
    ra = F(ca * Va, 1000); return an(R, L(f"{Va} mL of a {n_(ca)} mol/L solution of {ce(a)} neutralizes exactly {Vb} mL of a solution of {ce(b)}. What is the concentration of {ce(b)}?", f"{Va} мл раствора {ce(a)} с концентрацией {n_(ca)} моль/л полностью нейтрализуют {Vb} мл раствора {ce(b)}. Чему равна концентрация {ce(b)}?", f"Концентрациясы {n_(ca)} моль/л {Va} мл {ce(a)} ерітіндісі {Vb} мл {ce(b)} ерітіндісін толық бейтараптайды. {ce(b)} концентрациясы неге тең?"), cb, [F(ca) * Va / Vb if na != nb else 2 * cb, F(ca) * Vb / Va if ok(F(ca) * Vb / Va) else None, cb / 2, ca], rf"$n({tx0(a)}) = {n_(ra)}$" + L(" mol, ", " моль, ", " моль, ") + rf"$n({tx0(b)}) = {n_(ra * na / nb)}$" + L(" mol, ", " моль, ", " моль, ") + rf"$c = \frac{{{n_(ra * na / nb)}}}{{{n_(F(Vb, 1000))}}} = {n_(cb)}$.", cM)
@tpl("qs_ph", 2)
def _(R):
    k = R.randint(1, 4); w = R.choice([0, 1, 2, 3]); c = n_(F(1, 10 ** k)); a, b = R.choice(["HCl", "HNO3", "HBr"]), R.choice(["NaOH", "KOH"])
    if w == 0: return mc(L(f"What is the pH of a solution of {ce(a)} with the concentration {c} mol/L?", f"Чему равен pH раствора {ce(a)} с концентрацией {c} моль/л?", f"Концентрациясы {c} моль/л {ce(a)} ерітіндісінің pH мәні неге тең?"), k, [14 - k, k + 1, k - 1 if k > 1 else 7, 7], rf"$[\mathrm{{H^+}}] = 10^{{-{k}}}$, $\mathrm{{pH}} = {k}$.")
    if w == 1: return mc(L(f"What is the pH of a solution of {ce(b)} with the concentration {c} mol/L at 25 °C?", f"Чему равен pH раствора {ce(b)} с концентрацией {c} моль/л при 25 °C?", f"25 °C-та концентрациясы {c} моль/л {ce(b)} ерітіндісінің pH мәні неге тең?"), 14 - k, [k, 13 - k, 15 - k if k > 1 else 10, 7], rf"$[\mathrm{{OH^-}}] = 10^{{-{k}}}$, $\mathrm{{pOH}} = {k}$, $\mathrm{{pH}} = 14 - {k} = {14 - k}$.")
    j = R.randint(1, 2); t = 10 ** j
    if w == 2 and k + j <= 5: return mc(L(f"A solution of {ce(a)} has the pH {k}. It is diluted {t} times with water. What is the pH now?", f"pH раствора {ce(a)} равен {k}. Его разбавили водой в {t} раз. Каким стал pH?", f"{ce(a)} ерітіндісінің pH мәні {k}. Оны сумен {t} есе сұйылтты. pH қандай болды?"), k + j, [k - j if k > j else k + j + 2, k, k * t, k + j + 1], L(f"The concentration of hydrogen ions falls {t} times, so the pH rises by {j}.", f"Концентрация ионов водорода уменьшится в {t} раз, поэтому pH вырастет на {j}.", f"Сутек иондарының концентрациясы {t} есе кемиді, сондықтан pH {j}-ге артады."))
    p = R.choice([1, 2, 3, 4, 5]); d = R.choice([1, 2, 3]); return mc(L(f"Solution A has the pH {p}, and solution B has the pH {p + d}. How many times greater is the concentration of hydrogen ions in A?", f"pH раствора A равен {p}, pH раствора B равен {p + d}. Во сколько раз концентрация ионов водорода в растворе A больше?", f"A ерітіндісінің pH мәні {p}, B ерітіндісінікі {p + d}. A ерітіндісінде сутек иондарының концентрациясы неше есе көп?"), 10 ** d, [d if d > 1 else 2, 10 * d if d > 1 else 20, 10 ** (d + 1), 2 ** d if d > 1 else 5], rf"$\frac{{10^{{-{p}}}}}{{10^{{-{p + d}}}}} = 10^{d}$.")
@tpl("qs_solub", 2)
def _(R):
    t1, t2 = sorted(R.sample([10, 20, 30, 40, 50, 60, 70, 80], 2)); s1, s2 = sorted(R.sample([15, 20, 25, 30, 32, 40, 46, 50, 60, 64, 80, 85, 110], 2)); m = R.choice([50, 100, 200, 250, 300, 500]); v = F((s2 - s1) * m, 100); w = R.choice([0, 1])
    if s2 - s1 < 8 or not ok(v): return None
    if w == 0: return an(R, L(f"In 100 g of water {s2} g of a salt dissolves at {t2} °C and {s1} g at {t1} °C. A saturated solution with {m} g of water is cooled from {t2} °C to {t1} °C. What mass of salt falls out?", f"В 100 г воды при {t2} °C растворяется {s2} г соли, а при {t1} °C только {s1} г. Насыщенный раствор, содержащий {m} г воды, охладили от {t2} °C до {t1} °C. Какая масса соли выпадет в осадок?", f"100 г суда {t2} °C-та {s2} г, ал {t1} °C-та {s1} г тұз ериді. Құрамында {m} г су бар қаныққан ерітіндіні {t2} °C-тан {t1} °C-қа дейін салқындатты. Қандай масса тұз тұнбаға түседі?"), v, [s2 - s1 if m != 100 else s1, F(s2 * m, 100), F(s1 * m, 100), 2 * v], rf"$({s2} - {s1}) \cdot \frac{{{m}}}{{100}} = {n_(v)}$.", g_)
    c = F(s2 * 100, 100 + s2)
    if not ok(c): return None
    return an(R, L(f"The solubility of a salt at {t2} °C is {s2} g in 100 g of water. What is its mass fraction in a saturated solution?", f"Растворимость соли при {t2} °C равна {s2} г на 100 г воды. Чему равна её массовая доля в насыщенном растворе?", f"{t2} °C-та тұздың ерігіштігі 100 г суда {s2} г. Қаныққан ерітіндідегі оның массалық үлесі неге тең?"), c, [s2, 100 - c, c / 2], rf"$\frac{{{s2}}}{{100 + {s2}}} \cdot 100 = {n_(c)}$.", pc_)
@tpl("qs_rho", 3)
def _(R):
    f, w, rho = R.choice([("H2SO4", 98, F(184, 100)), ("H2SO4", 49, F(14, 10)), ("HCl", F(365, 10), F(118, 100)), ("HNO3", 63, F(14, 10)), ("NaOH", 20, F(122, 100)), ("NaOH", 40, F(143, 100)), ("NaOH", 10, F(111, 100)), ("KOH", 28, F(127, 100)), ("KOH", 56, F(16, 10)), ("H3PO4", 49, F(133, 100)), ("NH3", 17, F(93, 100)), ("NaCl", F(117, 10), F(109, 100)), ("H2SO4", F(98, 10), F(107, 100)), ("HCl", F(73, 10), F(104, 100)), ("HNO3", F(126, 10), F(107, 100)), ("KOH", F(112, 10), F(11, 10))]); c = F(w) * rho * 10 / M(f)
    if not ok(c, 4): return None
    return an(R, L(f"The density of a {n_(w)}% solution of {ce(f)} is {n_(rho)} g/mL. What is its molar concentration?", f"Плотность {n_(w)} %-го раствора {ce(f)} равна {n_(rho)} г/мл. Чему равна его молярная концентрация?", f"{n_(w)} %-дық {ce(f)} ерітіндісінің тығыздығы {n_(rho)} г/мл. Оның молярлық концентрациясы неге тең?") + ar(f), c, [F(w) * 10 / M(f) if ok(F(w) * 10 / M(f)) else None, c / 2, 2 * c, c / 10], L("One liter weighs ", "Литр раствора весит ", "Бір литр ерітіндінің массасы ") + rf"${n_(rho * 1000)}$" + L(" g: ", " г: ", " г: ") + rf"$c = \frac{{{n_(rho * 1000)} \cdot {n_(F(w) / 100)}}}{{{n_(M(f))}}} = {n_(c)}$.", cM)
STR = "HCl HNO3 H2SO4 NaOH KOH NaCl K2SO4 CuSO4 AlCl3 Ba(OH)2 KNO3 HBr Na2CO3 FeCl3".split(); WEAK = "H2S CH3COOH H2CO3 NH3*H2O HNO2 H2SiO3 HF".split(); NONE_ = "C2H5OH C6H12O6 O2 C12H22O11 CH4".split()
@tpl("qs_strong", 1)
def _(R):
    w = R.choice([0, 1, 2]); A, B = [(STR, WEAK + NONE_), (WEAK, STR), (NONE_, STR + ["CH3COOH", "H2S"])][w]; n = [("a strong electrolyte", "сильным электролитом", "күшті электролит"), ("a weak electrolyte", "слабым электролитом", "әлсіз электролит"), ("not an electrolyte", "неэлектролитом", "бейэлектролит")][w]
    return mc(L(f"Which substance is {n[0]}?", f"Какое вещество является {n[1]}?", f"Қай зат {n[2]} болып табылады?"), ce(R.choice(A)), [ce(x) for x in R.sample(B, 3)], L("Strong acids, alkalis, and soluble salts break up into ions completely. Weak acids and ammonia water do so only in part. Sugar, alcohol, and gases such as oxygen do not form ions.", "Сильные кислоты, щёлочи и растворимые соли распадаются на ионы полностью. Слабые кислоты и раствор аммиака только частично. Сахар, спирт и, например, кислород ионов не образуют.", "Күшті қышқылдар, сілтілер және еритін тұздар иондарға толық ыдырайды. Әлсіз қышқылдар мен аммиак ерітіндісі жартылай ғана ыдырайды. Қант, спирт, оттек сияқты заттар ион түзбейді."))
@tpl("qs_ions", 1)
def _(R):
    c, a = R.choice([x for x in SALTS if x[1] != "HCO3" and x[0] != "NH4"]); f = salt(c, a); p, q = CAT[c][0], ANI[a][0]; d = math.gcd(p, q); i, j = q // d, p // d; n = R.choice([1, 2, 3, F(1, 2), F(1, 5), F(1, 10), F(3, 10)]); v = (i + j) * n
    return an(R, L(f"How many moles of ions in all are formed when {n_(n)} mol of {ce(f)} breaks up completely in water?", f"Сколько всего моль ионов образуется при полной диссоциации {n_(n)} моль {ce(f)}?", f"{n_(n)} моль {ce(f)} толық диссоциацияланғанда барлығы неше моль ион түзіледі?"), v, [n, sum(parse(f).values()) * n, 2 * n if i + j != 2 else 3 * n, (i + j + 1) * n], ce(f) + rf" $\rightarrow$ " + " + ".join((str(k) if k > 1 else "") + ce(x) for k, x in ((i, cion(c)), (j, aion(a)))) + rf": ${n_(n)} \cdot {i + j} = {n_(v)}$.", mol_)
SA, SB = {"Cl", "Br", "I", "NO3", "SO4"}, {"Na", "K", "Ba", "Ca", "Li"}
MED = {"a": L("Acidic", "Кислая", "Қышқылдық"), "b": L("Alkaline", "Щелочная", "Сілтілік"), "n": L("Neutral", "Нейтральная", "Бейтарап")}
med = lambda c, a: "n" if (c in SB) and (a in SA) else "b" if c in SB else "a" if a in SA else None
HY_ = [(c, a) for c, a in SALTS if a in SA | {"CO3", "S", "SO3", "SiO3", "PO4", "CH3COO", "NO2"} and c not in ("Ag", "Mn", "Ni") and med(c, a)]
@tpl("qs_hyd", 2)
def _(R):
    t = R.choice("abn"); pool = [x for x in HY_ if med(*x) == t]; c, a = R.choice(pool); f = salt(c, a); why = {"n": L("The salt comes from a strong base and a strong acid, so it does not react with water.", "Соль образована сильным основанием и сильной кислотой, гидролиза нет.", "Тұз күшті негіз бен күшті қышқылдан түзілген, гидролиз жүрмейді."), "b": L("The salt comes from a strong base and a weak acid. The anion takes H⁺ from water, and OH⁻ ions are left.", "Соль образована сильным основанием и слабой кислотой. Анион забирает у воды H⁺, остаются ионы OH⁻.", "Тұз күшті негіз бен әлсіз қышқылдан түзілген. Анион судан H⁺ алады да, OH⁻ иондары қалады."), "a": L("The salt comes from a weak base and a strong acid. The cation binds OH⁻ from water, and H⁺ ions are left.", "Соль образована слабым основанием и сильной кислотой. Катион связывает OH⁻ воды, остаются ионы H⁺.", "Тұз әлсіз негіз бен күшті қышқылдан түзілген. Катион судың OH⁻ ионын байланыстырады да, H⁺ иондары қалады.")}[t]
    if R.random() < .5: return mc(L(f"What is the medium of a solution of {ce(f)}?", f"Какая среда в водном растворе {ce(f)}?", f"{ce(f)} тұзының судағы ерітіндісінің ортасы қандай?"), MED[t], [MED[x] for x in "abn" if x != t] + [L("It depends on the volume", "Зависит от объёма раствора", "Ерітінді көлеміне байланысты")], why)
    n = {"a": ("acidic", "кислая", "қышқылдық"), "b": ("alkaline", "щелочная", "сілтілік"), "n": ("neutral", "нейтральная", "бейтарап")}[t]
    return mc(L(f"The solution of which salt is {n[0]}?", f"В растворе какой соли среда {n[1]}?", f"Қай тұз ерітіндісінің ортасы {n[2]}?"), ce(f), [ce(salt(*x)) for x in R.sample([x for x in HY_ if med(*x) != t], 3)], why)
@tpl("qs_ppt", 2)
def _(R):
    """Which pair gives a precipitate?"""
    def pair(bad):
        for _ in range(60):
            (c1, a1), (c2, a2) = R.choice(SOLP), R.choice(SOLP)
            if c1 == c2 or a1 == a2: continue
            s = [sol(c1, a2), sol(c2, a1)]
            if None in s or "m" in s: continue
            if ("i" in s) == bad: return (c1, a1), (c2, a2), s
    yes, no = pair(True), [pair(False) for _ in range(3)]
    if not yes or None in no: return None
    t = lambda p: f"{ce(salt(*p[0]))} + {ce(salt(*p[1]))}"; (c1, a1), (c2, a2), s = yes; p = salt(c1, a2) if s[0] == "i" else salt(c2, a1); i = R.choice([0, 1])
    if i == 0: return mc(L("Two solutions are mixed. In which pair does a precipitate form?", "Слили два раствора. В какой паре выпадает осадок?", "Екі ерітінді араластырылды. Қай жұпта тұнба түзіледі?"), t(yes), [t(x) for x in no], L(f"{ce(p)} does not dissolve in water.", f"{ce(p)} не растворяется в воде.", f"{ce(p)} суда ерімейді."))
    z = pair(False); y3 = [pair(True) for _ in range(3)]
    return mc(L("Two solutions are mixed. In which pair does **no** precipitate form?", "Слили два раствора. В какой паре осадок **не** образуется?", "Екі ерітінді араластырылды. Қай жұпта тұнба **түзілмейді**?"), t(z), [t(x) for x in y3], L("All possible products of this pair dissolve in water, so the ions just stay in the solution.", "Все возможные продукты этой пары растворимы, ионы просто остаются в растворе.", "Бұл жұптың барлық ықтимал өнімдері суда ериді, иондар ерітіндіде қала береді.")) if z and None not in y3 else None
SOLP = [(c, a) for c, a in SALTS if a not in ("HCO3", "NO2", "F", "S", "SO3", "SiO3", "CH3COO") and c not in ("Li", "Mn", "Ni", "Cr")] + [("Na", "OH"), ("K", "OH")]
ION = [(["Ba^2+ + SO4^2- -> BaSO4"], "BaCl2 + Na2SO4|Ba(NO3)2 + K2SO4|BaCl2 + H2SO4|Ba(NO3)2 + Na2SO4"), (["Ag^+ + Cl^- -> AgCl"], "AgNO3 + NaCl|AgNO3 + HCl|AgNO3 + KCl|AgNO3 + CaCl2"), (["H^+ + OH^- -> H2O"], "HCl + NaOH|HNO3 + KOH|H2SO4 + NaOH|HCl + Ca(OH)2|HNO3 + NaOH"), (["CO3^2- + 2H^+ -> CO2 + H2O"], "Na2CO3 + HCl|K2CO3 + HNO3|Na2CO3 + H2SO4|K2CO3 + HCl"), (["Cu^2+ + 2OH^- -> Cu(OH)2"], "CuSO4 + NaOH|CuCl2 + KOH|Cu(NO3)2 + NaOH"), (["Fe^3+ + 3OH^- -> Fe(OH)3"], "FeCl3 + NaOH|Fe(NO3)3 + KOH|Fe2(SO4)3 + NaOH"), (["Ca^2+ + CO3^2- -> CaCO3"], "CaCl2 + Na2CO3|Ca(NO3)2 + K2CO3|CaCl2 + K2CO3"), (["NH4^+ + OH^- -> NH3 + H2O"], "NH4Cl + NaOH|NH4NO3 + KOH"), (["Zn + 2H^+ -> Zn^2+ + H2"], "Zn + HCl|Zn + H2SO4"), (["S^2- + 2H^+ -> H2S"], "Na2S + HCl|K2S + H2SO4"), (["CaCO3 + 2H^+ -> Ca^2+ + CO2 + H2O"], "CaCO3 + HCl|CaCO3 + HNO3"), (["Mg^2+ + 2OH^- -> Mg(OH)2"], "MgCl2 + NaOH|MgSO4 + KOH"), (["Pb^2+ + 2I^- -> PbI2"], "Pb(NO3)2 + KI|Pb(NO3)2 + NaI")]
ION = [(Rx(a[0]), b.split("|")) for a, b in ION]
@tpl("qs_ionic", 2)
def _(R):
    r, ps = R.choice(ION); p = R.choice(ps); o = R.sample([x for x in ION if x[0] is not r], 3); f = lambda p: " + ".join(ce(x) for x in p.split(" + "))
    if R.random() < .5: return mc(L(f"Which short ionic equation describes the reaction {f(p)}?", f"Какое сокращённое ионное уравнение соответствует реакции {f(p)}?", f"{f(p)} реакциясына қай қысқартылған иондық теңдеу сәйкес келеді?"), r.tex(), [x[0].tex() for x in o], L("Ions that do not change are left out. Insoluble substances, gases, and water are written as molecules.", "Ионы, которые не изменились, не пишут. Осадки, газы и воду записывают молекулами.", "Өзгермеген иондар жазылмайды. Тұнба, газ және су молекула түрінде жазылады."))
    return mc(L(f"Which pair of substances reacts according to the short ionic equation {r.tex()}?", f"Какая пара веществ реагирует по сокращённому ионному уравнению {r.tex()}?", f"Қай заттар жұбы {r.tex()} қысқартылған иондық теңдеуі бойынша әрекеттеседі?"), f(p), [f(R.choice(x[1])) for x in o], L("Write all strong electrolytes as ions and cross out the same ions on both sides.", "Запишите сильные электролиты в виде ионов и сократите одинаковые ионы слева и справа.", "Күшті электролиттерді ион түрінде жазып, екі жақтағы бірдей иондарды қысқартыңыз."))
deck("qs_deck", 1, """
What color does litmus have in an acid? | Red | Blue ;; Purple ;; Colorless | Litmus is red in acids, purple in water, and blue in alkalis.
Какого цвета лакмус в кислой среде? | Красный | Синий ;; Фиолетовый ;; Бесцветный | В кислоте лакмус красный, в воде фиолетовый, в щёлочи синий.
Қышқыл ортада лакмустың түсі қандай? | Қызыл | Көк ;; Күлгін ;; Түссіз | Лакмус қышқылда қызыл, суда күлгін, сілтіде көк болады.
What color does phenolphthalein have in an alkali? | Crimson pink | Colorless ;; Yellow ;; Blue | It is colorless in acids and in water and turns pink only in alkalis.
Какого цвета фенолфталеин в щелочной среде? | Малиновый | Бесцветный ;; Жёлтый ;; Синий | В кислотах и в воде он бесцветный и становится малиновым только в щёлочи.
Сілтілік ортада фенолфталеиннің түсі қандай? | Таңқурай түсті | Түссіз ;; Сары ;; Көк | Ол қышқылда және суда түссіз, тек сілтіде таңқурай түске боялады.
How does the solubility of gases in water change when the water is heated? | It decreases | It increases ;; It does not change ;; It first decreases and then increases | Warm water holds less gas. That is why bubbles appear in heated water before it boils.
Как меняется растворимость газов в воде при нагревании? | Уменьшается | Увеличивается ;; Не меняется ;; Сначала уменьшается, потом растёт | В тёплой воде газов растворяется меньше. Поэтому пузырьки появляются ещё до кипения.
Суды қыздырғанда газдардың ерігіштігі қалай өзгереді? | Кемиді | Артады ;; Өзгермейді ;; Алдымен кеміп, кейін артады | Жылы суда газ аз ериді. Сондықтан көпіршіктер су қайнағанға дейін-ақ пайда болады.
What is a saturated solution? | A solution in which no more of the substance dissolves at this temperature | Any very concentrated solution ;; A solution that contains gas ;; A solution of two salts | A saturated solution can also be dilute if the substance dissolves badly.
Какой раствор называют насыщенным? | В котором при данной температуре вещество больше не растворяется | Любой очень концентрированный ;; Содержащий газ ;; Раствор двух солей | Насыщенный раствор может быть и разбавленным, если вещество плохо растворимо.
Қандай ерітінді қаныққан деп аталады? | Осы температурада зат бұдан әрі ерімейтін ерітінді | Кез келген өте концентрлі ерітінді ;; Құрамында газ бар ерітінді ;; Екі тұздың ерітіндісі | Зат нашар ерісе, қаныққан ерітінді сұйық та болуы мүмкін.
How should sulfuric acid be diluted? | Pour the acid slowly into water | Pour water quickly into the acid ;; Mix equal volumes at once ;; Heat the acid first and then add water | A lot of heat is released. If water is poured into the acid, it boils and splashes.
Как правильно разбавлять серную кислоту? | Медленно вливать кислоту в воду | Быстро вливать воду в кислоту ;; Сразу смешать равные объёмы ;; Сначала нагреть кислоту, потом добавить воду | Выделяется много тепла. Если лить воду в кислоту, она закипит и брызнет.
Күкірт қышқылын қалай дұрыс сұйылту керек? | Қышқылды суға ақырын құю | Суды қышқылға тез құю ;; Тең көлемдерін бірден араластыру ;; Алдымен қышқылды қыздырып, кейін су қосу | Көп жылу бөлінеді. Суды қышқылға құйса, ол қайнап, шашырайды.
A solution has the pH 9. What is its medium? | Alkaline | Acidic ;; Neutral ;; It cannot be known | At 25 °C a pH above 7 means an alkaline solution.
pH раствора равен 9. Какая в нём среда? | Щелочная | Кислая ;; Нейтральная ;; Определить нельзя | При 25 °C pH больше 7 означает щелочную среду.
Ерітіндінің pH мәні 9. Оның ортасы қандай? | Сілтілік | Қышқылдық ;; Бейтарап ;; Анықтау мүмкін емес | 25 °C-та pH 7-ден үлкен болса, орта сілтілік.
Which ions cannot be together in one solution in large amounts? | `Ba^2+` and `SO4^2-` | `Na^+` and `Cl^-` ;; `K^+` and `NO3^-` ;; `Cu^2+` and `SO4^2-` | They form the insoluble salt `BaSO4`.
Какие ионы не могут находиться вместе в растворе в больших количествах? | `Ba^2+` и `SO4^2-` | `Na^+` и `Cl^-` ;; `K^+` и `NO3^-` ;; `Cu^2+` и `SO4^2-` | Они образуют нерастворимую соль `BaSO4`.
Қай иондар бір ерітіндіде көп мөлшерде бірге бола алмайды? | `Ba^2+` және `SO4^2-` | `Na^+` және `Cl^-` ;; `K^+` және `NO3^-` ;; `Cu^2+` және `SO4^2-` | Олар ерімейтін `BaSO4` тұзын түзеді.
""")
# ---- rates ----
@tpl("qr_rate", 1)
def _(R):
    c1, dc, t = R.choice([F(4, 5), 1, F(6, 5), 2, F(12, 5), 3, F(1, 2)]), R.choice([F(1, 5), F(2, 5), F(3, 10), F(1, 2), F(3, 5), F(4, 5), F(1, 10), 1]), R.choice([2, 4, 5, 10, 20, 25, 30, 40, 50, 60]); c2 = F(c1) - dc; v = F(dc) / t
    if c2 <= 0 or not ok(v, 2) or v < F(1, 2000): return None
    return an(R, L(f"In {t} s the concentration of a substance fell from {n_(c1)} mol/L to {n_(c2)} mol/L. What was the average rate of the reaction?", f"За {t} с концентрация вещества уменьшилась с {n_(c1)} до {n_(c2)} моль/л. Чему равна средняя скорость реакции?", f"{t} с ішінде заттың концентрациясы {n_(c1)} моль/л-ден {n_(c2)} моль/л-ге дейін кеміді. Реакцияның орташа жылдамдығы неге тең?"), v, [F(c1) / t if ok(F(c1) / t, 2) else None, F(c2) / t if ok(F(c2) / t, 2) else None, dc * t, 2 * v, v / 2], rf"$v = \frac{{\Delta c}}{{\Delta t}} = \frac{{{n_(c1)} - {n_(c2)}}}{{{t}}} = {n_(v)}$.", L(" mol/(L·s)", " моль/(л·с)", " моль/(л·с)"))
@tpl("qr_vh", 2)
def _(R):
    g, k = R.choice([2, 3, 4]), R.choice([1, 2, 3, 4]); t = R.choice([10, 20, 30, 40, 50]); w = R.choice([0, 1, 2]); v = g ** k
    if v > 100: return None
    if w == 0: return mc(L(f"The temperature coefficient of a reaction is {g}. How many times faster does it go when the temperature rises from {t} °C to {t + 10 * k} °C?", f"Температурный коэффициент реакции равен {g}. Во сколько раз вырастет скорость при повышении температуры от {t} °C до {t + 10 * k} °C?", f"Реакцияның температуралық коэффициенті {g}. Температура {t} °C-тан {t + 10 * k} °C-қа дейін көтерілсе, жылдамдық неше есе артады?"), v, [g * k if g * k != v else v + g, g ** (k + 1), 10 * k, g + k, g ** (k - 1) if k > 1 else 5], rf"$\gamma^{{\frac{{\Delta t}}{{10}}}} = {g}^{k} = {v}$.")
    if w == 1: return mc(L(f"The temperature coefficient of a reaction is {g}. By how many degrees must the temperature rise for the rate to become {v} times greater?", f"Температурный коэффициент реакции равен {g}. На сколько градусов надо повысить температуру, чтобы скорость выросла в {v} {raz(v)}?", f"Реакцияның температуралық коэффициенті {g}. Жылдамдық {v} есе артуы үшін температураны неше градусқа көтеру керек?"), 10 * k, [v if v != 10 * k else v + 5, 10 * (k + 1), 10 * k + 5, 5 * k, 10 * (k + 2)], rf"${v} = {g}^{k}$, $\Delta t = {k} \cdot 10 = {10 * k}$.")
    if k < 2: return None
    return mc(L(f"When the temperature rose by {10 * k} °C, the rate became {v} times greater. What is the temperature coefficient?", f"При повышении температуры на {10 * k} °C скорость реакции выросла в {v} {raz(v)}. Чему равен температурный коэффициент?", f"Температура {10 * k} °C-қа көтерілгенде реакция жылдамдығы {v} есе артты. Температуралық коэффициент неге тең?"), g, [F(v, k) if F(v, k) != g else g + 2, g + 1, F(v, 10 * k) if ok(F(v, 10 * k)) else g * 2, g - 1 if g > 2 else 5], rf"$\gamma^{k} = {v}$, $\gamma = {g}$.")
GR_ = [Rx(x) for x in ("2NO + O2 -> 2NO2", "2SO2 + O2 -> 2SO3", "N2 + 3H2 -> 2NH3", "H2 + Cl2 -> 2HCl", "2CO + O2 -> 2CO2", "2H2 + O2 -> 2H2O", "H2 + I2 -> 2HI")]
@tpl("qr_law", 3)
def _(R):
    r = R.choice(GR_); (a, A), (b, B) = r.l; k = R.choice([2, 3, 4, 5]); w = R.choice([0, 1, 2]); note = L(" The reaction goes in one step.", " Реакция идёт в одну стадию.", " Реакция бір сатыда жүреді.")
    law = rf"$v = k[\mathrm{{{tx(A)}}}]{'^' + str(a) if a > 1 else ''}[\mathrm{{{tx(B)}}}]{'^' + str(b) if b > 1 else ''}$"
    if w < 2:
        x, e = ((A, a), (B, b))[w]; v = k ** e; return mc(L(f"How does the rate of the reaction {r.tex()} change if the concentration of {ce(x)} becomes {k} times greater?", f"Как изменится скорость реакции {r.tex()}, если концентрацию {ce(x)} увеличить в {k} {raz(k)}?", f"{ce(x)} концентрациясын {k} есе арттырса, {r.tex()} реакциясының жылдамдығы қалай өзгереді?") + note, times_(v), [times_(z) for z in dict.fromkeys((k ** (a + b), k, k ** 2, 2 * k, k + 1, 1)) if z != v][:3], law + rf", ${k}^{e} = {v}$." if e > 1 else law + ".")
    v = k ** (a + b); return mc(L(f"The pressure in the system {r.tex()} was made {k} times greater. How did the rate of the reaction change?", f"Давление в системе {r.tex()} увеличили в {k} {raz(k)}. Как изменилась скорость прямой реакции?", f"{r.tex()} жүйесіндегі қысымды {k} есе арттырды. Тура реакцияның жылдамдығы қалай өзгерді?") + note, times_(v), [times_(z) for z in dict.fromkeys((k, k ** 2, k ** (a + b + 1), (a + b) * k, k ** 4)) if z != v][:3], L("All concentrations grow as many times as the pressure: ", "Все концентрации вырастут во столько же раз, что и давление: ", "Барлық концентрация қысым артқанша есе артады: ") + law + rf", ${k}^{a} \cdot {k}^{b} = {v}$.".replace("^1", ""))
def times_(k): return L("It does not change", "Не изменится", "Өзгермейді") if k == 1 else L(f"It becomes ${k}$ times greater", f"Увеличится в ${k}$ {raz(k)}", f"${k}$ есе артады")
LEC = [(Rx(t), h) for t, h in (("N2 + 3H2 <-> 2NH3", -92), ("2SO2 + O2 <-> 2SO3", -198), ("N2 + O2 <-> 2NO", 180), ("2NO + O2 <-> 2NO2", -114), ("CO + 2H2 <-> CH3OH", -91), ("PCl5 <-> PCl3 + Cl2", 88), ("N2O4 <-> 2NO2", 57), ("2CO + O2 <-> 2CO2", -566), ("H2 + I2 <-> 2HI", -10), ("CO + H2O <-> CO2 + H2", -41), ("CH4 + H2O <-> CO + 3H2", 206), ("2H2S <-> 2H2 + S2", 169), ("C2H4 + H2 <-> C2H6", -137), ("4HCl + O2 <-> 2Cl2 + 2H2O", -114))]
dH = lambda h: rf"$\Delta H = {h}$" + L(" kJ", " кДж", " кДж"); ALLG = L(" All substances are gases.", " Все вещества газы.", " Барлық заттар газ күйінде.")
@tpl("qr_lech", 2)
def _(R):
    r, h = R.choice(LEC); a, b = sum(k for k, _ in r.l), sum(k for k, _ in r.r); right = R.random() < .6; lt, rt = [f for _, f in r.l], [f for _, f in r.r]
    T_ = [L("Raising the temperature", "Повышение температуры", "Температураны көтеру"), L("Lowering the temperature", "Понижение температуры", "Температураны төмендету")]; P_ = [L("Raising the pressure", "Повышение давления", "Қысымды арттыру"), L("Lowering the pressure", "Понижение давления", "Қысымды азайту")]
    add = lambda f: L(f"Adding {ce(f)}", f"Добавление {ce(f)}", f"{ce(f)} қосу"); rem = lambda f: L(f"Removing {ce(f)}", f"Удаление {ce(f)}", f"{ce(f)} шығарып алу"); cat = L("Adding a catalyst", "Добавление катализатора", "Катализатор қосу")
    good = [T_[0] if h > 0 else T_[1]] + [add(f) for f in lt] + [rem(f) for f in rt] + ([P_[0]] if a > b else [P_[1]] if a < b else []); bad = [T_[1] if h > 0 else T_[0]] + [rem(f) for f in lt] + [add(f) for f in rt] + ([P_[1]] if a > b else [P_[0]] if a < b else P_) + [cat]
    if not right: good, bad = bad[:-1] if a != b else [x for x in bad[:-1] if x not in P_], good + [cat] + (P_ if a == b else [])
    return mc(L(f"What shifts the equilibrium {r.tex()} ({dH(h).v[0]}) to the {'right' if right else 'left'}?", f"Что сместит равновесие {r.tex()} ({dH(h).v[1]}) {'вправо' if right else 'влево'}?", f"{r.tex()} ({dH(h).v[2]}) тепе-теңдігін не {'оңға' if right else 'солға'} ығыстырады?") + ALLG, R.choice(good), R.sample(bad, 3), L(f"The system works against the change. The forward reaction {'takes in' if h > 0 else 'gives off'} heat, with {a} mol of gas on the left and {b} mol on the right. A catalyst does not shift the equilibrium.", f"Система противодействует изменению. Прямая реакция {'эндотермическая' if h > 0 else 'экзотермическая'}, слева {a} моль газов, справа {b}. Катализатор равновесие не смещает.", f"Жүйе өзгеріске қарсы әрекет етеді. Тура реакция {'эндотермиялық' if h > 0 else 'экзотермиялық'}, сол жақта {a} моль, оң жақта {b} моль газ бар. Катализатор тепе-теңдікті ығыстырмайды."))
@tpl("qr_press", 1)
def _(R):
    up = R.choice([0, 1]); A = [r for r, _ in LEC if sum(k for k, _ in r.l) > sum(k for k, _ in r.r)]; B = [r for r, _ in LEC if sum(k for k, _ in r.l) < sum(k for k, _ in r.r)]; C = [r for r, _ in LEC if sum(k for k, _ in r.l) == sum(k for k, _ in r.r)]; w = R.choice([0, 1, 2]); G_ = [A, B, C][w]; o = [x for z in (A, B, C) if z is not G_ for x in z]
    t = [("to the right", "вправо", "оңға қарай"), ("to the left", "влево", "солға қарай"), None][w]
    st = L(f"In which system does the equilibrium shift {t[0]} when the pressure rises?", f"В какой системе при повышении давления равновесие сместится {t[1]}?", f"Қысымды арттырғанда қай жүйеде тепе-теңдік {t[2]} ығысады?") if t else L("In which system does a change of pressure **not** shift the equilibrium?", "В какой системе изменение давления **не** смещает равновесие?", "Қай жүйеде қысымның өзгеруі тепе-теңдікті **ығыстырмайды**?")
    return mc(st + ALLG, R.choice(G_).tex(), [x.tex() for x in R.sample(o, 3)], L("A higher pressure favors the side with fewer moles of gas. Count the coefficients on both sides.", "Повышение давления смещает равновесие туда, где меньше моль газов. Сравните суммы коэффициентов слева и справа.", "Қысым артқанда тепе-теңдік газ мольдері аз жаққа ығысады. Екі жақтағы коэффициенттер қосындысын салыстырыңыз."))
@tpl("qr_K", 2)
def _(R):
    r, _h = R.choice(LEC); br = lambda f, k: rf"[\mathrm{{{tx(f)}}}]" + (f"^{k}" if k > 1 else ""); pr_ = lambda s, e=True: "".join(br(f, k if e else 1) for k, f in s); fra = lambda a, b: rf"$K = \frac{{{a}}}{{{b}}}$"; ad = lambda s: " + ".join(br(f, k) for k, f in s)
    return mc(L(f"Which expression is the equilibrium constant of the reaction {r.tex()}?", f"Какое выражение соответствует константе равновесия реакции {r.tex()}?", f"Қай өрнек {r.tex()} реакциясының тепе-теңдік константасына сәйкес келеді?") + ALLG, fra(pr_(r.r), pr_(r.l)), [fra(pr_(r.l), pr_(r.r)), fra(pr_(r.r, False), pr_(r.l, False)), fra(ad(r.r), ad(r.l))], L("The products stand above the line and the starting substances below, each to the power of its coefficient.", "В числителе произведение концентраций продуктов, в знаменателе исходных веществ, степени равны коэффициентам.", "Алымында өнімдердің, бөлімінде бастапқы заттардың концентрациялары, дәрежелері коэффициенттерге тең."))
@tpl("qr_Kval", 3)
def _(R):
    r = R.choice([x for x, _ in LEC if x.sum() <= 5]); c = {f: R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), 1, 2, 4, F(3, 10), F(4, 5)]) for _, f in r.l + r.r}; num = den = F(1)
    for k, f in r.r: num *= F(c[f]) ** k
    for k, f in r.l: den *= F(c[f]) ** k
    K = num / den
    if not ok(K, 2) or not F(1, 50) <= K <= 500: return None
    s0 = ", ".join(rf"$[\mathrm{{{tx(f)}}}] = {n_(x)}$" for f, x in c.items()); p1 = F(1)
    for k, f in r.r: p1 *= F(c[f])
    q1 = F(1)
    for k, f in r.l: q1 *= F(c[f])
    return an(R, L(f"At equilibrium in the system {r.tex()} the concentrations are {s0} mol/L. What is the equilibrium constant?", f"В равновесной системе {r.tex()} концентрации равны {s0} моль/л. Чему равна константа равновесия?", f"{r.tex()} тепе-теңдік жүйесінде концентрациялар {s0} моль/л. Тепе-теңдік константасы неге тең?"), K, [1 / K if ok(1 / K) else None, p1 / q1 if ok(p1 / q1) else None, 2 * K, K / 2], rf"$K = \frac{{{' '.join((chr(92) + 'cdot ') * (i > 0) + n_(c[f]) + ('^' + str(k) if k > 1 else '') for i, (k, f) in enumerate(r.r))}}}{{{' '.join((chr(92) + 'cdot ') * (i > 0) + n_(c[f]) + ('^' + str(k) if k > 1 else '') for i, (k, f) in enumerate(r.l))}}} = {n_(K)}$.")
@tpl("qr_eqm", 3)
def _(R):
    r = R.choice([x for x, _ in LEC if len(x.l) == 2 and x.sum() <= 6]); (a, A), (b, B) = r.l; c_, C = r.r[0]; t = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(3, 5), 1]); eA, eB = [R.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), F(4, 5), 1, 2]) for _ in range(2)]; w = R.choice([0, 1]); ask, e, k = ((A, eA, a), (B, eB, b))[w]; v = e + k * t
    return an(R, L(f"In the system {r.tex()} the equilibrium concentrations are $[{tx0(A)}] = {n_(eA)}$, $[{tx0(B)}] = {n_(eB)}$, $[{tx0(C)}] = {n_(c_ * t)}$ mol/L. At the beginning there were no products. What was the starting concentration of {ce(ask)}?", f"В системе {r.tex()} равновесные концентрации равны $[{tx0(A)}] = {n_(eA)}$, $[{tx0(B)}] = {n_(eB)}$, $[{tx0(C)}] = {n_(c_ * t)}$ моль/л. Вначале продуктов не было. Какой была исходная концентрация {ce(ask)}?", f"{r.tex()} жүйесінде тепе-теңдік концентрациялары $[{tx0(A)}] = {n_(eA)}$, $[{tx0(B)}] = {n_(eB)}$, $[{tx0(C)}] = {n_(c_ * t)}$ моль/л. Басында өнімдер болмаған. {ce(ask)} бастапқы концентрациясы қандай болды?"), v, [e + c_ * t if c_ != k else e + 2 * k * t, k * t, e, e + k * c_ * t if c_ > 1 else 2 * v], L(f"To form {n_(c_ * t)} mol/L of {ce(C)}, ", f"На образование {n_(c_ * t)} моль/л {ce(C)} ушло ", f"{n_(c_ * t)} моль/л {ce(C)} түзілуіне ") + L(f"{n_(k * t)} mol/L of {ce(ask)} was used: ", f"{n_(k * t)} моль/л {ce(ask)}: ", f"{n_(k * t)} моль/л {ce(ask)} жұмсалды: ") + rf"${n_(e)} + {n_(k * t)} = {n_(v)}$.", cM)
# ---- energy ----
TH = [(Rx(t), h, a) for t, h, a in (("2H2 + O2 -> 2H2O", 572, "H2"), ("C + O2 -> CO2", 394, "C"), ("CH4 + 2O2 -> CO2 + 2H2O", 890, "CH4"), ("2Mg + O2 -> 2MgO", 1204, "Mg"), ("S + O2 -> SO2", 297, "S"), ("4Al + 3O2 -> 2Al2O3", 3352, "Al"), ("2CO + O2 -> 2CO2", 566, "CO"), ("CaCO3 -> CaO + CO2", -178, "CaCO3"), ("N2 + 3H2 -> 2NH3", 92, "N2"), ("2C2H2 + 5O2 -> 4CO2 + 2H2O", 2600, "C2H2"), ("C3H8 + 5O2 -> 3CO2 + 4H2O", 2220, "C3H8"), ("4P + 5O2 -> 2P2O5", 3010, "P"))]
@tpl("qr_heat", 2)
def _(R):
    r, q, a = R.choice(TH); k = r.k(a); n = R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 2), 2, 3, 4, 5, 10, F(1, 20)]) * k; x = M(a) * n; v = F(abs(q)) * n / k; w = R.choice([0, 1])
    if not ok(x) or not ok(v): return None
    eq_ = L(rf"{r.tex()}, $\Delta H = {-q}$ kJ.", rf"{r.tex()}, $\Delta H = {-q}$ кДж.", rf"{r.tex()}, $\Delta H = {-q}$ кДж."); z = ("taken in", "поглощается", "сіңіріледі") if q < 0 else ("given off", "выделяется", "бөлінеді")
    if w == 0: return an(R, eq_ + L(f" How much heat is {z[0]} when {n_(x)} g of {ce(a)} reacts?", f" Сколько теплоты {z[1]}, если в реакцию вступило {n_(x)} г {ce(a)}?", f" {n_(x)} г {ce(a)} реакцияға түскенде қанша жылу {z[2]}?") + ar(a), v, [F(abs(q)) * n if k > 1 else 2 * v, abs(q), 2 * v, v / 2], rf"$n({tx0(a)}) = {n_(n)}$" + L(" mol, ", " моль, ", " моль, ") + rf"$Q = \frac{{{n_(n)}}}{{{k}}} \cdot {abs(q)} = {n_(v)}$.", kj_)
    return an(R, eq_ + L(f" What mass of {ce(a)} reacted if {n_(v)} kJ of heat was {z[0]}?", f" Какая масса {ce(a)} вступила в реакцию, если {'выделилось' if q > 0 else 'поглотилось'} {n_(v)} кДж теплоты?", f" {n_(v)} кДж жылу {'бөлінсе' if q > 0 else 'сіңірілсе'}, {ce(a)} затының қандай массасы реакцияға түсті?") + ar(a), x, [M(a), x / k if k > 1 else 2 * x, 2 * x, x / 2], rf"$n = {k} \cdot \frac{{{n_(v)}}}{{{abs(q)}}} = {n_(n)}$" + L(" mol, ", " моль, ", " моль, ") + rf"$m = {n_(n)} \cdot {n_(M(a))} = {n_(x)}$.", g_)
BE = {"H-H": 436, "Cl-Cl": 242, "H-Cl": 431, "Br-Br": 193, "H-Br": 366, "O=O": 498, "O-H": 463, "C-H": 413, "C=O": 805, "N#N": 945, "N-H": 391, "F-F": 158, "H-F": 568, "I-I": 151, "H-I": 298, "C-C": 347, "C=C": 612}
BR = [("H2 + Cl2 -> 2HCl", {"H-H": 1, "Cl-Cl": 1}, {"H-Cl": 2}), ("H2 + Br2 -> 2HBr", {"H-H": 1, "Br-Br": 1}, {"H-Br": 2}), ("H2 + F2 -> 2HF", {"H-H": 1, "F-F": 1}, {"H-F": 2}), ("H2 + I2 -> 2HI", {"H-H": 1, "I-I": 1}, {"H-I": 2}), ("2H2 + O2 -> 2H2O", {"H-H": 2, "O=O": 1}, {"O-H": 4}), ("N2 + 3H2 -> 2NH3", {"N#N": 1, "H-H": 3}, {"N-H": 6}), ("CH4 + 2O2 -> CO2 + 2H2O", {"C-H": 4, "O=O": 2}, {"C=O": 2, "O-H": 4}), ("C2H4 + H2 -> C2H6", {"C=C": 1, "H-H": 1}, {"C-C": 1, "C-H": 2})]
@tpl("qr_bond", 3)
def _(R):
    t, a, b = R.choice(BR); r = Rx(t); j = R.choice([0, 0, 5, -5, 10, -10, 4, -4, 6]); be = {k: BE[k] + (R.choice([0, 2, -2, 4, -4, 5, 1]) if 1 else 0) for k in list(a) + list(b)}; A = sum(be[k] * n for k, n in a.items()); B = sum(be[k] * n for k, n in b.items()); v = A - B
    bt = lambda k: rf"$\mathrm{{{tx(k)}}}$"; s = ", ".join(f"{bt(k)} {be[k]}" for k in be); e = lambda q: " + ".join((f"{n} \\cdot " if n > 1 else "") + str(be[k]) for k, n in q.items())
    return mc(L(f"Use the bond energies (kJ/mol) to find the enthalpy change of the reaction {r.tex()}: {s}.", f"По энергиям связей (кДж/моль) найдите изменение энтальпии реакции {r.tex()}: {s}.", f"Байланыс энергиялары (кДж/моль) бойынша {r.tex()} реакциясының энтальпия өзгерісін табыңыз: {s}."), f"${v}$", [f"${x}$" for x in (-v, v // 2 if v % 2 == 0 else v + 50, A - B // 2, A + B, v - 100) if x != v], L("Energy is needed to break bonds and is released when new ones form: ", "На разрыв связей энергия тратится, при образовании новых выделяется: ", "Байланыс үзуге энергия жұмсалады, жаңа байланыс түзілгенде энергия бөлінеді: ") + rf"$({e(a)}) - ({e(b)}) = {v}$.", kj_)
deck("qr_deck", 1, """
What does a catalyst do? | It lowers the activation energy | It raises the temperature of the mixture ;; It increases the amount of the product at equilibrium ;; It takes part in the reaction and is used up | A catalyst opens an easier path for the reaction. It is not used up and does not shift the equilibrium.
Что делает катализатор? | Понижает энергию активации | Повышает температуру смеси ;; Увеличивает количество продукта при равновесии ;; Полностью расходуется в реакции | Катализатор открывает более лёгкий путь реакции. Он не расходуется и не смещает равновесие.
Катализатор не істейді? | Активтену энергиясын төмендетеді | Қоспаның температурасын көтереді ;; Тепе-теңдіктегі өнім мөлшерін арттырады ;; Реакцияда толық жұмсалады | Катализатор реакцияның жеңіл жолын ашады. Ол жұмсалмайды және тепе-теңдікті ығыстырмайды.
Why does powdered zinc react with an acid faster than a piece of zinc of the same mass? | The surface of contact is larger | The mass is larger ;; The powder is hotter ;; The powder contains more electrons in each atom | Only the atoms on the surface meet the acid.
Почему порошок цинка реагирует с кислотой быстрее, чем кусочек той же массы? | Больше поверхность соприкосновения | Больше масса ;; Порошок горячее ;; В атомах порошка больше электронов | С кислотой встречаются только атомы на поверхности.
Неліктен мырыш ұнтағы қышқылмен массасы сондай кесектен тезірек әрекеттеседі? | Жанасу беті үлкен | Массасы үлкен ;; Ұнтақ ыстығырақ ;; Ұнтақ атомдарында электрон көп | Қышқылмен тек бетіндегі атомдар кездеседі.
Why do reactions go faster at a higher temperature? | More molecules have enough energy for the reaction | The molecules become larger ;; The number of molecules grows ;; The molecules move more slowly | The share of molecules with an energy above the activation energy grows quickly with the temperature.
Почему при нагревании реакции идут быстрее? | У большего числа молекул хватает энергии для реакции | Молекулы становятся крупнее ;; Растёт число молекул ;; Молекулы движутся медленнее | Доля молекул с энергией выше энергии активации быстро растёт с температурой.
Қыздырғанда реакциялар неге тез жүреді? | Энергиясы реакцияға жететін молекулалар көбейеді | Молекулалар ірілейді ;; Молекула саны артады ;; Молекулалар баяу қозғалады | Энергиясы активтену энергиясынан жоғары молекулалардың үлесі температурамен бірге тез артады.
What is true at chemical equilibrium? | The forward and the backward reactions go at the same rate | Both reactions have stopped ;; The concentrations of all substances are equal ;; There are no starting substances left | Both reactions go on, but the concentrations do not change any more.
Что верно для химического равновесия? | Скорости прямой и обратной реакций равны | Обе реакции прекратились ;; Концентрации всех веществ равны ;; Исходных веществ не осталось | Обе реакции продолжаются, но концентрации больше не меняются.
Химиялық тепе-теңдік кезінде не дұрыс? | Тура және кері реакциялардың жылдамдықтары тең | Екі реакция да тоқтады ;; Барлық заттың концентрациясы тең ;; Бастапқы заттар қалмады | Екі реакция да жүріп жатады, бірақ концентрациялар енді өзгермейді.
Which reaction takes in heat? | `CaCO3 -> CaO + CO2` | `CH4 + 2O2 -> CO2 + 2H2O` ;; `2Mg + O2 -> 2MgO` ;; `HCl + NaOH -> NaCl + H2O` | Limestone must be heated all the time to break down. Burning and neutralization give off heat.
Какая реакция идёт с поглощением теплоты? | `CaCO3 -> CaO + CO2` | `CH4 + 2O2 -> CO2 + 2H2O` ;; `2Mg + O2 -> 2MgO` ;; `HCl + NaOH -> NaCl + H2O` | Для разложения известняка его нужно постоянно нагревать. При горении и нейтрализации теплота выделяется.
Қай реакция жылу сіңіре жүреді? | `CaCO3 -> CaO + CO2` | `CH4 + 2O2 -> CO2 + 2H2O` ;; `2Mg + O2 -> 2MgO` ;; `HCl + NaOH -> NaCl + H2O` | Әктасты ыдырату үшін оны үздіксіз қыздыру керек. Жану мен бейтараптану кезінде жылу бөлінеді.
Which change does **not** affect the rate of a reaction between two gases? | Replacing the glass vessel with one of another color | Raising the temperature ;; Raising the pressure ;; Adding a catalyst | Temperature, pressure (concentration), and a catalyst all change the rate.
Что **не** влияет на скорость реакции между двумя газами? | Замена сосуда на сосуд другого цвета | Повышение температуры ;; Повышение давления ;; Добавление катализатора | Температура, давление (концентрация) и катализатор меняют скорость.
Екі газ арасындағы реакцияның жылдамдығына не әсер **етпейді**? | Ыдысты басқа түсті ыдысқа ауыстыру | Температураны көтеру ;; Қысымды арттыру ;; Катализатор қосу | Температура, қысым (концентрация) және катализатор жылдамдықты өзгертеді.
The reaction gives off heat. How do the energies compare? | The products have less energy than the starting substances | The products have more energy ;; The energies are equal ;; The activation energy is zero | The difference goes to the surroundings as heat, and the enthalpy change is negative.
Реакция экзотермическая. Как соотносятся энергии? | Энергия продуктов меньше энергии исходных веществ | Энергия продуктов больше ;; Энергии равны ;; Энергия активации равна нулю | Разность уходит в окружающую среду в виде теплоты, изменение энтальпии отрицательно.
Реакция экзотермиялық. Энергиялардың арақатынасы қандай? | Өнімдердің энергиясы бастапқы заттардікінен аз | Өнімдердің энергиясы көп ;; Энергиялар тең ;; Активтену энергиясы нөлге тең | Айырмасы қоршаған ортаға жылу түрінде беріледі, энтальпия өзгерісі теріс.
""")
truth("qr_true", 2, """
+ When the concentration of a reactant grows, its molecules collide more often.
+ При увеличении концентрации реагента его молекулы сталкиваются чаще.
+ Реагенттің концентрациясы артса, оның молекулалары жиірек соқтығысады.
+ A catalyst speeds up the forward and the backward reactions equally.
+ Катализатор одинаково ускоряет прямую и обратную реакции.
+ Катализатор тура және кері реакцияны бірдей жылдамдатады.
+ Heating shifts an equilibrium in the direction of the reaction that takes in heat.
+ Нагревание смещает равновесие в сторону эндотермической реакции.
+ Қыздыру тепе-теңдікті эндотермиялық реакция жағына ығыстырады.
+ Enzymes are catalysts made by living cells.
+ Ферменты это катализаторы, которые вырабатывают живые клетки.
+ Ферменттер тірі жасушалар түзетін катализаторлар.
- The rate of a reaction is the same from its beginning to its end.
- Скорость реакции одинакова от начала до конца.
- Реакцияның жылдамдығы басынан аяғына дейін бірдей.
- At equilibrium the concentrations of all substances become equal.
- При равновесии концентрации всех веществ становятся равными.
- Тепе-теңдік кезінде барлық заттың концентрациясы теңеседі.
- A catalyst makes an impossible reaction possible.
- Катализатор делает возможной реакцию, которая в принципе не может идти.
- Катализатор мүлде жүре алмайтын реакцияны мүмкін етеді.
- Raising the pressure always shifts an equilibrium to the right.
- Повышение давления всегда смещает равновесие вправо.
- Қысымды арттыру тепе-теңдікті әрдайым оңға ығыстырады.
""")
