"""Chemistry, part 5: organic chemistry."""
import itertools
from .chem import *
from .chem1 import plu, cap
from .chem2 import tx0, STP0
ROOT = [None, ("meth", "мет", "мет"), ("eth", "эт", "эт"), ("prop", "проп", "проп"), ("but", "бут", "бут"), ("pent", "пент", "пент"), ("hex", "гекс", "гекс"), ("hept", "гепт", "гепт"), ("oct", "окт", "окт"), ("non", "нон", "нон"), ("dec", "дек", "дек")]
SUB_ = {"Me": ("methyl", "метил", "метил", "CH3"), "Et": ("ethyl", "этил", "этил", "C2H5"), "Cl": ("chloro", "хлор", "хлор", "Cl"), "Br": ("bromo", "бром", "бром", "Br"), "OH": ("", "", "", "OH")}
MUL = [None, "", "ди", "три", "тетра"]; MULE = [None, "", "di", "tri", "tetra"]
def CH(n, h): return f"C{n if n > 1 else ''}H{h}"
def draw(n, subs, bond=None, rev=False):
    """Condensed structure; subs = [(position, kind)], bond = (position, 2 or 3)."""
    q = []
    for i in range(1, n + 1):
        s = [k for p, k in subs if p == i]; used = (i > 1) + (i < n) + len(s) + (bond[1] - 1 if bond and i in (bond[0], bond[0] + 1) else 0); h = 4 - used
        if h < 0: raise ValueError((n, subs, bond))
        end = i in (1, n); t = "C" + ("" if h == 0 else "H" if h == 1 else f"H{h}"); par = ""
        for k in sorted(set(s)): c = s.count(k); g = SUB_[k][3]; par += (g if (end and len(set(s)) == 1 and c == 1 and k != "Me" and k != "Et") else f"({g}){c if c > 1 else ''}")
        q.append((t, par))
    b = ["-"] * (n - 1)
    if bond: b[bond[0] - 1] = "=" if bond[1] == 2 else "#"
    if rev: q, b = q[::-1], b[::-1]
    cell = lambda i: ({"OH": "HO"}.get(q[i][1], q[i][1]) + q[i][0] if i == 0 and n > 1 and q[i][1] and not q[i][1].startswith("(") else q[i][0] + q[i][1])
    return "".join(cell(i) + (b[i] if i < n - 1 else "") for i in range(n))
def oname(n, subs, bond=None):
    """Systematic name in three languages (English with locants before the ending, Russian and Kazakh after it)."""
    oh = sorted(p for p, k in subs if k == "OH"); g = {}
    for p, k in subs:
        if k != "OH": g.setdefault(k, []).append(p)
    def pre(i): return "-".join(("" if n < 3 and len(subs) == 1 else f"{','.join(map(str, sorted(ps)))}-") + f"{(MULE if i == 0 else MUL)[len(ps)]}{SUB_[k][i]}" for k, ps in sorted(g.items(), key=lambda x: SUB_[x[0]][0]))
    e = {None: ("ane", "ан", "ан"), 2: ("ene", "ен", "ен"), 3: ("yne", "ин", "ин")}[bond[1] if bond else None]; r = ROOT[n]
    if oh: en = r[0] + (f"an-{oh[0]}-ol" if n > 2 else "anol"); ru, kk = [r[i] + "анол" + (f"-{oh[0]}" if n > 2 else "") for i in (1, 2)]
    elif bond: en = r[0] + (f"-{bond[0]}-{e[0]}" if n > 3 else e[0]); ru, kk = [r[i] + e[i] + (f"-{bond[0]}" if n > 3 else "") for i in (1, 2)]
    else: en, ru, kk = [r[i] + e[i] for i in range(3)]
    return L(pre(0) + en, pre(1) + ru, pre(2) + kk)
ALK = [(n, s) for n, s in [(4, [(2, "Me")]), (5, [(2, "Me")]), (5, [(3, "Me")]), (6, [(2, "Me")]), (6, [(3, "Me")]), (4, [(2, "Me"), (3, "Me")]), (4, [(2, "Me"), (2, "Me")]), (5, [(2, "Me"), (3, "Me")]), (5, [(2, "Me"), (4, "Me")]), (5, [(2, "Me"), (2, "Me")]), (5, [(3, "Me"), (3, "Me")]), (5, [(3, "Et")]), (6, [(3, "Et")]), (6, [(2, "Me"), (4, "Me")]), (6, [(2, "Me"), (5, "Me")]), (6, [(3, "Me"), (4, "Me")]), (3, [(2, "Me"), (2, "Me")]), (3, [(2, "Me")]), (6, [(2, "Me"), (3, "Me")]), (5, [(2, "Me"), (3, "Et")]), (5, [(2, "Me"), (3, "Me"), (4, "Me")]), (5, [(2, "Me"), (2, "Me"), (4, "Me")]), (7, [(3, "Me")]), (7, [(2, "Me")]), (7, [(4, "Me")]), (4, [(2, "Cl")]), (5, [(3, "Cl")]), (3, [(2, "Br")]), (4, [(2, "Br"), (3, "Me")]), (5, [(2, "Cl")])]]
ENE = [(4, [], (1, 2)), (4, [], (2, 2)), (5, [], (1, 2)), (5, [], (2, 2)), (6, [], (1, 2)), (6, [], (2, 2)), (6, [], (3, 2)), (3, [(2, "Me")], (1, 2)), (4, [(2, "Me")], (2, 2)), (4, [(3, "Me")], (1, 2)), (4, [(2, "Me")], (1, 2)), (5, [(4, "Me")], (1, 2)), (5, [(2, "Me")], (2, 2)), (5, [(4, "Me")], (2, 2)), (5, [(3, "Me")], (1, 2)), (4, [], (1, 3)), (4, [], (2, 3)), (5, [], (1, 3)), (5, [], (2, 3)), (4, [(3, "Me")], (1, 3)), (5, [(4, "Me")], (1, 3)), (5, [(4, "Me")], (2, 3)), (4, [(2, "Me"), (3, "Me")], (1, 2)), (5, [(3, "Et")], (1, 2)), (6, [(2, "Me")], (1, 2))]
def formula(n, subs, bond=None):
    p = parse(draw(n, subs, bond)); return "".join(e + (str(p[e]) if p[e] > 1 else "") for e in ("C", "H", "O", "Cl", "Br") if e in p)
NMW = L("Find the longest chain (with the multiple bond, if there is one) and number it from the end that gives the smaller numbers: first to the multiple bond, then to the branches.", "Найдите самую длинную цепь (с кратной связью, если она есть) и пронумеруйте её с того конца, где номера меньше: сначала для кратной связи, потом для заместителей.", "Ең ұзын тізбекті (еселі байланыс болса, сол кіретін тізбекті) тауып, нөмірлері кіші болатын ұшынан нөмірлеңіз: алдымен еселі байланыс үшін, содан кейін орынбасарлар үшін.")
def wrong(R, n, subs, bond):
    """Other numbering, other chain length, other places of the branches."""
    me = oname(n, subs, bond).v[0]; out = []; f = lambda p: n + 1 - p
    alt = [(n, [(f(p), k) for p, k in subs], (n - bond[0], bond[1]) if bond else None), (n + 1, subs[1:] if len(subs) > 1 else [(p, k) for p, k in subs], bond), (n, [(p + 1 if p + 1 < n else p - 1 or 1, k) for p, k in subs[:1]] + subs[1:], bond), (n - 1 if n > 3 else n + 2, subs, bond), (n, subs, (bond[0] % (n - 1) + 1, bond[1]) if bond else None), (n, subs, (bond[0], 5 - bond[1]) if bond else None), (n + len(subs), [], bond), (n + 2, subs, bond)]
    for a in alt:
        if a[0] > 9 or a[0] < 2 or any(p < 1 or p > a[0] for p, _ in a[1]) or a[2] and not 1 <= a[2][0] < a[0]: continue
        nm = oname(*a); 
        if nm.v[0] != me and nm.v[0] not in [x.v[0] for x in out]: out.append(nm)
    R.shuffle(out); rv = oname(*alt[0]) if (not alt[0][2] or 1 <= alt[0][2][0] < n) else None
    if rv and rv.v[0] != me: out = [rv] + [x for x in out if x.v[0] != rv.v[0]]
    return out
@tpl("qh_name", 2)
def _(R):
    n, s, b = R.choice([(a, c, None) for a, c in ALK] + ENE); rev = R.random() < .5; f = draw(n, s, b, rev)
    return mc(WHq(f), oname(n, s, b), wrong(R, n, s, b)[:3], NMW)
def WHq(f): return L(f"What is the systematic name of {ce(f)}?", f"Как называется вещество {ce(f)} по систематической номенклатуре?", f"{ce(f)} заты жүйелі номенклатура бойынша қалай аталады?")
@tpl("qh_draw", 2)
def _(R):
    pool = [(a, c, None) for a, c in ALK] + ENE; n, s, b = R.choice(pool); N = oname(n, s, b); me = formula(n, s, b); o = [x for x in pool if oname(*x).v[0] != N.v[0]]; same = [x for x in o if formula(*x) == me]; near_ = [x for x in o if x not in same and bool(x[2]) == bool(b)]; R.shuffle(same); ch = (same + R.sample(near_, min(4, len(near_))))[:3]
    return mc(L(f"Which formula belongs to {N.v[0]}?", f"Какая формула соответствует веществу «{N.v[1]}»?", f"«{N.v[2]}» затына қай формула сәйкес келеді?"), ce(draw(n, s, b, R.random() < .4)), [ce(draw(*x)) for x in ch], NMW)
SER = {"alkane": (L("Alkanes", "Алканы", "Алкандар"), 2, 1), "alkene": (L("Alkenes", "Алкены", "Алкендер"), 0, 2), "alkyne": (L("Alkynes", "Алкины", "Алкиндер"), -2, 2), "arene": (L("Arenes (benzene and its homologues)", "Арены", "Арендер"), -6, 6)}
SEW = L("Alkanes are $C_nH_{2n+2}$, alkenes $C_nH_{2n}$, alkynes $C_nH_{2n-2}$, and the homologues of benzene $C_nH_{2n-6}$.", "Алканы: $C_nH_{2n+2}$, алкены: $C_nH_{2n}$, алкины: $C_nH_{2n-2}$, гомологи бензола: $C_nH_{2n-6}$.", "Алкандар: $C_nH_{2n+2}$, алкендер: $C_nH_{2n}$, алкиндер: $C_nH_{2n-2}$, бензол гомологтары: $C_nH_{2n-6}$.")
@tpl("qh_class", 1)
def _(R):
    k = R.choice(list(SER)); w = R.choice([0, 1, 2]); n = R.randint(max(3, SER[k][2]), 9) if k != "arene" else R.randint(6, 10); f = CH(n, 2 * n + SER[k][1])
    if w == 0: return mc(L(f"To which class can a substance with the formula {ce(f)} belong?", f"К какому классу может относиться вещество состава {ce(f)}?", f"Құрамы {ce(f)} зат қай класқа жатуы мүмкін?"), SER[k][0], [SER[x][0] for x in SER if x != k], SEW)
    nm = SER[k][0].v
    if w == 1: return mc(L(f"Which formula belongs to the class of {nm[0].lower()}?", f"Какая формула относится к классу «{nm[1].lower()}»?", f"Қай формула «{nm[2].lower()}» класына жатады?"), ce(f), [ce(CH(m, 2 * m + SER[x][1])) for x in SER if x != k for m in [max(n + R.choice([-1, 0, 1]), 7 if x == "arene" else 3)]], SEW)
    if k == "arene": return None
    t = {"alkane": ("an alkane", "алкана", "алкан"), "alkene": ("an alkene with one double bond", "алкена с одной двойной связью", "бір қос байланысы бар алкен"), "alkyne": ("an alkyne with one triple bond", "алкина с одной тройной связью", "бір үш байланысы бар алкин")}[k]
    return mc(L(f"How many hydrogen atoms are there in a molecule of {t[0]} with {n} carbon atoms?", f"Сколько атомов водорода в молекуле {t[1]}, в которой {n} {plu(n, 'атом', 'атома', 'атомов')} углерода?", f"{n} көміртек атомы бар {t[2]} молекуласында неше сутек атомы бар?"), 2 * n + SER[k][1], [x for x in (2 * n + 2, 2 * n, 2 * n - 2, 2 * n - 6 if n > 4 else 2 * n + 4, 2 * n + 1) if x != 2 * n + SER[k][1]][:3], SEW)
@tpl("qh_iso", 2)
def _(R):
    pool = [(a, c, None) for a, c in ALK if all(k in ("Me", "Et") for _, k in c)] + [(n, [], None) for n in (4, 5, 6, 7)] + ENE; w = R.choice([0, 1]); x = R.choice(pool); f = formula(*x); iso = [y for y in pool if formula(*y) == f and oname(*y).v[0] != oname(*x).v[0]]; homo = [y for y in pool if formula(*y) != f]; kind = lambda y: y[2][1] if y[2] else 1
    hg = [y for y in homo if kind(y) == kind(x)]
    if not iso or not hg: return None
    if w: a, b = R.choice(iso), R.sample(hg, min(2, len(hg))) + R.sample([y for y in homo if kind(y) != kind(x)], 2)
    else: a, b = R.choice(hg), R.sample(iso, min(2, len(iso))) + R.sample([y for y in homo if kind(y) != kind(x) and formula(*y) != f], 2)
    N = oname(*x).v; return mc(L(f"Which substance is {'an isomer' if w else 'a homologue'} of {N[0]}?", f"Какое вещество является {'изомером' if w else 'гомологом'} вещества «{N[1]}»?", f"«{N[2]}» затының {'изомері' if w else 'гомологы'} қайсысы?"), oname(*a), [oname(*y) for y in b][:3], L("Isomers have the same molecular formula and a different structure. Homologues have a similar structure and differ by one or more groups CH₂. ", "У изомеров одинаковая молекулярная формула и разное строение. Гомологи похожи по строению и отличаются на одну или несколько групп CH₂. ", "Изомерлердің молекулалық формуласы бірдей, құрылысы әртүрлі. Гомологтардың құрылысы ұқсас, олар бір немесе бірнеше CH₂ тобына ерекшеленеді. ") + L(f"The formulas here: {ce(f)} and {ce(formula(*a))}.", f"Формулы здесь: {ce(f)} и {ce(formula(*a))}.", f"Мұндағы формулалар: {ce(f)} және {ce(formula(*a))}."))
@tpl("qh_carb", 3)
def _(R):
    n, s, b = R.choice([(a, c, None) for a, c in ALK if all(k in ("Me", "Et") for _, k in c)]); cnt = {1: 0, 2: 0, 3: 0, 4: 0}
    for i in range(1, n + 1): cnt[(i > 1) + (i < n) + sum(p == i for p, _ in s)] += 1
    for _, k in s: cnt[1] += 1; cnt[2] += k == "Et"
    w = R.choice([1, 2, 3]); v = cnt[w]; t = {1: ("primary", "первичных", "біріншілік"), 2: ("secondary", "вторичных", "екіншілік"), 3: ("tertiary", "третичных", "үшіншілік")}[w]
    return mc(L(f"How many {t[0]} carbon atoms are there in the molecule {ce(draw(n, s, b))}?", f"Сколько {t[1]} атомов углерода в молекуле {ce(draw(n, s, b))}?", f"{ce(draw(n, s, b))} молекуласында неше {t[2]} көміртек атомы бар?"), v, [x for x in (v + 1, v - 1, v + 2, v + 3) if x >= 0][:3], L("A primary carbon atom is connected to one other carbon atom, a secondary one to two, a tertiary one to three. ", "Первичный атом углерода соединён с одним другим атомом углерода, вторичный с двумя, третичный с тремя. ", "Біріншілік көміртек атомы бір, екіншілігі екі, үшіншілігі үш көміртек атомымен байланысқан. ") + L(f"Here: primary {cnt[1]}, secondary {cnt[2]}, tertiary {cnt[3]}, quaternary {cnt[4]}.", f"Здесь: первичных {cnt[1]}, вторичных {cnt[2]}, третичных {cnt[3]}, четвертичных {cnt[4]}.", f"Мұнда: біріншілік {cnt[1]}, екіншілік {cnt[2]}, үшіншілік {cnt[3]}, төртіншілік {cnt[4]}."))
ADD = [((3, [], (1, 2)), (3, 2)), ((4, [], (1, 2)), (4, 2)), ((5, [], (1, 2)), (5, 2)), ((6, [], (1, 2)), (6, 2))]
@tpl("qh_mark", 2)
def _(R):
    w = R.choice([0, 1, 2, 3]); k = R.choice(["Br", "Cl", "OH"]); rg = {"Br": "HBr", "Cl": "HCl", "OH": "H2O"}[k]; mw = L("By Markovnikov's rule hydrogen goes to the carbon atom of the double bond that already has more hydrogen atoms.", "По правилу Марковникова водород присоединяется к тому атому углерода двойной связи, у которого больше атомов водорода.", "Марковников ережесі бойынша сутек қос байланыстағы сутек атомы көбірек көміртек атомына қосылады.")
    if w == 3: n = 3; sub_ = (3, [(2, "Me")], (1, 2)); r = (3, [(2, "Me"), (2, k)], None); bad = [(3, [(2, "Me"), (1, k)], None), (4, [(1, k)], None), (4, [(2, k)], None)]
    else:
        sub_ = ADD[R.randint(0, 3)][0]; n = sub_[0]; r = (n, [(2, k)], None); bad = [(n, [(1, k)], None), (n, [(1, k), (2, k)], None) if k != "OH" else (n + 1, [(2, "OH")], None), (n - 1, [(2 if n > 3 else 1, k)], None)]
    nm = lambda x: oname(*x)
    if k == "OH" and w == 3: nm = lambda x: L(f"2-methylpropan-{x[1][-1][0]}-ol", f"2-метилпропанол-{x[1][-1][0]}", f"2-метилпропанол-{x[1][-1][0]}") if (2, "Me") in x[1] else oname(*x)
    al = oname(*sub_).v; return mc(L(f"What mainly forms when {al[0]} reacts with {ce(rg)}{' (with an acid as a catalyst)' if k == 'OH' else ''}?", f"Что преимущественно образуется при взаимодействии вещества «{al[1]}» с {ce(rg)}{' (в присутствии кислоты)' if k == 'OH' else ''}?", f"«{al[2]}» мен {ce(rg)} әрекеттескенде{' (қышқыл қатысында)' if k == 'OH' else ''} негізінен не түзіледі?"), nm(r), [nm(x) for x in bad], mw)
@tpl("qh_burn", 2)
def _(R):
    n, h = R.choice([(1, 4), (2, 6), (3, 8), (4, 10), (5, 12), (2, 4), (3, 6), (4, 8), (2, 2), (3, 4), (6, 6), (4, 6)]); f = CH(n, h); o = F(4 * n + h, 4); q = R.choice([F(1, 10), F(1, 5), F(1, 2), 1, 2, 3, F(2, 5)]); w = R.choice([0, 1, 2]); eq_ = L(f"For one mole: {ce(f)} + ${n_(o)}", f"На один моль: {ce(f)} + ${n_(o)}", f"Бір мольге: {ce(f)} + ${n_(o)}") + rf"\,\mathrm{{O_2}} \rightarrow {n if n > 1 else ''}\,\mathrm{{CO_2}} + {n_(F(h, 2)) if h > 2 else ''}\,\mathrm{{H_2O}}$. "
    if w == 0: v = o * q; return an(R, L(f"How many moles of oxygen are needed to burn {n_(q)} mol of {ce(f)} completely?", f"Сколько моль кислорода нужно для полного сгорания {n_(q)} моль {ce(f)}?", f"{n_(q)} моль {ce(f)} толық жануы үшін неше моль оттек керек?"), v, [n * q, (o + n) * q, v * 2, (o - F(1, 2)) * q], eq_ + rf"${n_(q)} \cdot {n_(o)} = {n_(v)}$.", mol_)
    if w == 1: v = F(44 * n) * q; return an(R, L(f"What mass of carbon dioxide forms when {n_(q)} mol of {ce(f)} burns completely?", f"Какая масса углекислого газа образуется при полном сгорании {n_(q)} моль {ce(f)}?", f"{n_(q)} моль {ce(f)} толық жанғанда көмірқышқыл газының қандай массасы түзіледі?") + ar("CO2"), v, [44 * q if n > 1 else 2 * v, F(18 * h, 2) * q, v * 2, v / 2], eq_ + rf"${n_(q)} \cdot {n} \cdot 44 = {n_(v)}$.", g_)
    a, b = n * q, F(h, 2) * q; cand = [(x, y) for x, y in [(n + 1, h + 2), (n, h + 2), (n, h - 2), (n - 1, h), (n + 1, h)] if x > 0 and 0 < y <= 2 * x + 2]
    return mc(L(f"When {n_(q)} mol of a hydrocarbon burned completely, {n_(a)} mol of {ce('CO2')} and {n_(b)} mol of {ce('H2O')} formed. What is its formula?", f"При полном сгорании {n_(q)} моль углеводорода образовалось {n_(a)} моль {ce('CO2')} и {n_(b)} моль {ce('H2O')}. Какова его формула?", f"{n_(q)} моль көмірсутек толық жанғанда {n_(a)} моль {ce('CO2')} және {n_(b)} моль {ce('H2O')} түзілді. Оның формуласы қандай?"), ce(f), [ce(CH(*x)) for x in cand][:4], rf"$n(\mathrm{{C}}) = \frac{{{n_(a)}}}{{{n_(q)}}} = {n}$, $n(\mathrm{{H}}) = \frac{{2 \cdot {n_(b)}}}{{{n_(q)}}} = {h}$.")
@tpl("qh_M", 2)
def _(R):
    k = R.choice(["alkane", "alkene", "alkyne"]); n = R.randint(3, 8); d = SER[k][1]; m = 14 * n + d; t = {"alkane": ("An alkane", "Алкан имеет", "Алканның"), "alkene": ("An alkene with one double bond", "Алкен с одной двойной связью имеет", "Бір қос байланысы бар алкеннің"), "alkyne": ("An alkyne with one triple bond", "Алкин с одной тройной связью имеет", "Бір үш байланысы бар алкиннің")}[k]; rl = R.random() < .4
    st = L(f"{t[0]} has the density {n_(F(m, 2))} relative to hydrogen.", f"{t[1]} относительную плотность по водороду {n_(F(m, 2))}.", f"{t[2]} сутек бойынша салыстырмалы тығыздығы {n_(F(m, 2))}.") if rl else L(f"{t[0]} has the molar mass {m} g/mol.", f"{t[1]} молярную массу {m} г/моль.", f"{t[2]} молярлық массасы {m} г/моль.")
    return mc(st + L(" What is its formula?", " Какова его формула?", " Оның формуласы қандай?") + ar("CH4"), ce(CH(n, 2 * n + d)), [ce(CH(x, y)) for x, y in [(n + 1, 2 * n + 2 + d), (n - 1, 2 * n - 2 + d), (n, 2 * n + {2: 0, 0: 2, -2: 0}[d]), (n + 2, 2 * n + 4 + d)]][:3], rf"$12n + 2n {'+' if d > 0 else '-' if d < 0 else ''} {abs(d) if d else ''} = {m}$, $n = {n}$." if d else rf"$12n + 2n = {m}$, $n = {n}$.")
OR = [("CH2=CH2 + Br2", "CH2Br-CH2Br", ("CH3-CH2Br", "CH2=CHBr", "CHBr2-CHBr2"), "a"), ("CH2=CH2 + H2O", "CH3-CH2OH", ("CH3-CHO", "CH3-COOH", "CH3-CH3"), "a"), ("CH2=CH2 + H2", "CH3-CH3", ("CH#CH", "CH3-CH2-CH3", "CH4"), "a"), ("CH4 + Cl2", "CH3Cl + HCl", ("CH4Cl2", "CH2=CH2 + HCl", "CH3OH + HCl"), "s"), ("CH#CH + H2O", "CH3-CHO", ("CH3-CH2OH", "CH3-COOH", "CH2=CH2"), "a"), ("C6H6 + HNO3", "C6H5NO2 + H2O", ("C6H5NH2 + H2O", "C6H5OH + NO2", "C6H12 + NO2"), "s"), ("C6H6 + 3H2", "C6H12", ("C6H14", "C6H5-CH3", "C6H10"), "a"), ("C2H5Cl + NaOH", "C2H5OH + NaCl", ("C2H5ONa + HCl", "C2H6 + NaClO", "CH3-CHO + NaCl"), "s"), ("3CH#CH", "C6H6", ("C6H12", "C6H14", "C6H5-CH3"), "p"), ("C6H6 + Br2", "C6H5Br + HBr", ("C6H6Br2", "C6H12Br2", "C6H5OH + HBr"), "s"), ("CH3-CH=CH2 + Br2", "CH3-CHBr-CH2Br", ("CH3-CH2-CH2Br", "CH2Br-CH2-CH2Br", "CH3-CHBr-CH3"), "a"), ("2CH3Cl + 2Na", "C2H6 + 2NaCl", ("2CH4 + 2NaCl", "C2H4 + 2NaCl", "CH3Na + Cl2"), "w")]
@tpl("qh_react", 2)
def _(R):
    l, r, bad, t = R.choice(OR); f = lambda s: " + ".join("$" + m2.group(1) + ce(m2.group(2))[1:] for m2 in [re.match(r"(\d*)(.*)", x) for x in s.split(" + ")]); cd = {"C6H6 + HNO3": (" (with concentrated sulfuric acid)", " (в присутствии концентрированной серной кислоты)", " (концентрлі күкірт қышқылы қатысында)"), "CH4 + Cl2": (" (in light)", " (на свету)", " (жарықта)"), "C6H6 + Br2": (" (with iron(III) bromide)", " (в присутствии бромида железа (III))", " (темір (III) бромиді қатысында)"), "3CH#CH": (" (over hot carbon)", " (над раскалённым углём)", " (қыздырылған көмір үстінде)"), "CH#CH + H2O": (" (with a mercury(II) salt)", " (в присутствии соли ртути (II))", " (сынап (II) тұзы қатысында)")}.get(l, ("", "", ""))
    w = {"a": L("Addition: the multiple bonds open, and nothing else forms.", "Присоединение: кратные связи раскрываются, других продуктов нет.", "Қосылу: еселі байланыстар ашылады, басқа өнім түзілмейді."), "s": L("Substitution: one atom or group takes the place of another.", "Замещение: один атом или группа занимает место другого.", "Орынбасу: бір атом немесе топ екіншісінің орнын басады."), "p": L("Three molecules of ethyne join into benzene.", "Три молекулы ацетилена соединяются в бензол.", "Үш ацетилен молекуласы бензолға бірігеді."), "w": L("This is the Wurtz reaction: two hydrocarbon groups join.", "Это реакция Вюрца: соединяются два углеводородных радикала.", "Бұл Вюрц реакциясы: екі көмірсутек радикалы бірігеді.")}[t]
    return mc(L(f"What forms in the reaction {f(l)}{cd[0]}?", f"Что образуется в реакции {f(l)}{cd[1]}?", f"{f(l)} реакциясында{cd[2]} не түзіледі?"), f(r), [f(x) for x in bad], w)
@tpl("qh_br", 1)
def _(R):
    un = ["CH2=CH2", "CH#CH", "CH2=CH-CH3", "CH3-CH=CH-CH3", "CH2=CH-CH=CH2", "CH#C-CH3", "CH2=C(CH3)-CH3", "CH3-CH2-CH=CH2"]; sat = ["CH4", "CH3-CH3", "CH3-CH2-CH3", "CH3-CH2-CH2-CH3", "CH3-CH(CH3)-CH3", "C6H6", "C6H12", "CH3-CH2-CH2-CH2-CH3"]; w = R.choice([0, 1]); a, b = (un, sat) if w else (sat, un); note = L(" ($\\mathrm{C_6H_{12}}$ here is cyclohexane.)", " ($\\mathrm{C_6H_{12}}$ здесь циклогексан.)", " (Мұнда $\\mathrm{C_6H_{12}}$ циклогексан.)"); r, o = R.choice(a), R.sample(b, 3)
    st = L(f"Which substance {'decolorizes' if w else 'does **not** decolorize'} bromine water?", f"Какое вещество {'обесцвечивает' if w else '**не** обесцвечивает'} бромную воду?", f"Қай зат бром суын {'түссіздендіреді' if w else '**түссіздендірмейді**'}?")
    return mc(st + note if "C6H12" in [r] + o else st, ce(r), [ce(x) for x in o], L("Double and triple bonds add bromine, and the color disappears. Alkanes, cyclohexane, and benzene do not do this.", "Двойные и тройные связи присоединяют бром, и окраска исчезает. Алканы, циклогексан и бензол этого не делают.", "Қос және үш байланыстар бромды қосып алады да, түсі жоғалады. Алкандар, циклогексан және бензол бұлай әрекеттеспейді."))
deck("qh_deck", 1, """
How many isomers does the formula `C5H12` have? | 3 | 2 ;; 4 ;; 5 | Pentane, 2-methylbutane, and 2,2-dimethylpropane.
Сколько изомеров у вещества состава `C5H12`? | 3 | 2 ;; 4 ;; 5 | Пентан, 2-метилбутан и 2,2-диметилпропан.
Құрамы `C5H12` заттың неше изомері бар? | 3 | 2 ;; 4 ;; 5 | Пентан, 2-метилбутан және 2,2-диметилпропан.
How many isomers does the formula `C6H14` have? | 5 | 3 ;; 4 ;; 6 | Hexane, 2- and 3-methylpentane, 2,2- and 2,3-dimethylbutane.
Сколько изомеров у вещества состава `C6H14`? | 5 | 3 ;; 4 ;; 6 | Гексан, 2- и 3-метилпентан, 2,2- и 2,3-диметилбутан.
Құрамы `C6H14` заттың неше изомері бар? | 5 | 3 ;; 4 ;; 6 | Гексан, 2- және 3-метилпентан, 2,2- және 2,3-диметилбутан.
What is the main component of natural gas? | Methane | Propane ;; Ethene ;; Benzene | Natural gas is mostly `CH4`, usually more than 80%.
Какое вещество составляет основу природного газа? | Метан | Пропан ;; Этилен ;; Бензол | Природный газ состоит в основном из `CH4`, обычно его больше 80 %.
Табиғи газдың негізгі құрамы қандай зат? | Метан | Пропан ;; Этилен ;; Бензол | Табиғи газ негізінен `CH4`-тен тұрады, әдетте ол 80 %-дан көп.
What is the structure of benzene like? | All six bonds between carbon atoms are the same | It has three ordinary double bonds ;; It has one triple bond ;; Its atoms do not lie in one plane | Six electrons are shared by the whole ring, so the bonds are between single and double.
Какое строение у молекулы бензола? | Все шесть связей между атомами углерода одинаковы | Три обычные двойные связи ;; Одна тройная связь ;; Атомы не лежат в одной плоскости | Шесть π-электронов общие для всего кольца, связи средние между одинарными и двойными.
Бензол молекуласының құрылысы қандай? | Көміртек атомдары арасындағы алты байланыстың бәрі бірдей | Үш кәдімгі қос байланысы бар ;; Бір үш байланысы бар ;; Атомдары бір жазықтықта жатпайды | Алты π-электрон бүкіл сақинаға ортақ, байланыстар дара мен қос байланыстың ортасында.
What type of reaction is typical of alkanes? | Substitution | Addition ;; Polymerization ;; Hydration | Alkanes have only single bonds, so an atom can only be replaced.
Какие реакции характерны для алканов? | Замещения | Присоединения ;; Полимеризации ;; Гидратации | В алканах только одинарные связи, поэтому атом можно лишь заменить.
Алкандарға қандай реакциялар тән? | Орынбасу | Қосылу ;; Полимерлену ;; Гидратация | Алкандарда тек дара байланыстар бар, сондықтан атомды тек алмастыруға болады.
What is polyethylene made from? | Ethene | Ethane ;; Ethanol ;; Ethyne | The double bonds of many ethene molecules open and form a long chain.
Из чего получают полиэтилен? | Из этилена | Из этана ;; Из этанола ;; Из ацетилена | Двойные связи многих молекул этилена раскрываются, получается длинная цепь.
Полиэтиленді неден алады? | Этиленнен | Этаннан ;; Этанолдан ;; Ацетиленнен | Көптеген этилен молекуласының қос байланыстары ашылып, ұзын тізбек түзіледі.
What is the monomer of natural rubber? | Isoprene, 2-methylbuta-1,3-diene | Ethene ;; Benzene ;; Propene | Natural rubber is a chain of isoprene units. Heating with sulfur makes it strong and elastic.
Какое вещество является мономером натурального каучука? | Изопрен, 2-метилбутадиен-1,3 | Этилен ;; Бензол ;; Пропилен | Каучук состоит из звеньев изопрена. Нагревание с серой делает его прочным и упругим.
Табиғи каучуктың мономері қай зат? | Изопрен, 2-метилбутадиен-1,3 | Этилен ;; Бензол ;; Пропилен | Каучук изопрен буындарынан тұрады. Күкіртпен қыздыру оны берік әрі серпімді етеді.
Which process breaks long alkane molecules into shorter ones? | Cracking | Hydration ;; Nitration ;; Vulcanization | Cracking gives gasoline and alkenes: `C16H34 -> C8H18 + C8H16`.
Как называется расщепление длинных молекул алканов на более короткие? | Крекинг | Гидратация ;; Нитрование ;; Вулканизация | Крекинг даёт бензин и алкены: `C16H34 -> C8H18 + C8H16`.
Алкандардың ұзын молекулаларын қысқа молекулаларға ыдырату қалай аталады? | Крекинг | Гидратация ;; Нитрлеу ;; Вулкандау | Крекинг бензин мен алкендер береді: `C16H34 -> C8H18 + C8H16`.
Which substance has cis-trans isomers? | But-2-ene | But-1-ene ;; Propene ;; Ethene | Both carbon atoms of the double bond must have two different groups.
У какого вещества есть цис-транс-изомеры? | Бутен-2 | Бутен-1 ;; Пропен ;; Этен | У обоих атомов углерода двойной связи должны быть разные заместители.
Қай заттың цис-транс изомерлері бар? | Бутен-2 | Бутен-1 ;; Пропен ;; Этен | Қос байланыстағы екі көміртек атомының әрқайсысында әртүрлі орынбасар болуы керек.
How is ethene made in a school laboratory? | By heating ethanol with concentrated sulfuric acid | By heating sodium acetate with alkali ;; From calcium carbide and water ;; By burning methane | Above 140 °C water leaves the molecule of ethanol: `C2H5OH -> C2H4 + H2O`.
Как получают этилен в школьной лаборатории? | Нагреванием этанола с концентрированной серной кислотой | Нагреванием ацетата натрия со щёлочью ;; Из карбида кальция и воды ;; Сжиганием метана | Выше 140 °C от молекулы этанола отщепляется вода: `C2H5OH -> C2H4 + H2O`.
Мектеп зертханасында этиленді қалай алады? | Этанолды концентрлі күкірт қышқылымен қыздырып | Натрий ацетатын сілтімен қыздырып ;; Кальций карбиді мен судан ;; Метанды жағып | 140 °C-тан жоғарыда этанол молекуласынан су бөлінеді: `C2H5OH -> C2H4 + H2O`.
What is the hybridization of the carbon atoms in ethene? | $sp^2$ | $sp$ ;; $sp^3$ ;; $sp^3d$ | In ethane it is $sp^3$, in ethene $sp^2$, in ethyne $sp$.
Какая гибридизация у атомов углерода в этилене? | $sp^2$ | $sp$ ;; $sp^3$ ;; $sp^3d$ | В этане $sp^3$, в этилене $sp^2$, в ацетилене $sp$.
Этилендегі көміртек атомдарының гибридтенуі қандай? | $sp^2$ | $sp$ ;; $sp^3$ ;; $sp^3d$ | Этанда $sp^3$, этиленде $sp^2$, ацетиленде $sp$.
""")
# ---- functional groups, alcohols, aldehydes ----
CLS = {"alc": L("Alcohols", "Спирты", "Спирттер"), "ald": L("Aldehydes", "Альдегиды", "Альдегидтер"), "ket": L("Ketones", "Кетоны", "Кетондар"), "acid": L("Carboxylic acids", "Карбоновые кислоты", "Карбон қышқылдары"), "est": L("Esters", "Сложные эфиры", "Күрделі эфирлер"), "eth": L("Ethers", "Простые эфиры", "Жай эфирлер"), "ami": L("Amines", "Амины", "Аминдер"), "aa": L("Amino acids", "Аминокислоты", "Аминқышқылдары"), "phe": L("Phenols", "Фенолы", "Фенолдар")}
GRP = {"alc": "-OH", "ald": "-CHO", "ket": "-CO-", "acid": "-COOH", "est": "-COO-", "eth": "-O-", "ami": "-NH2"}
FGS = {"alc": "CH3OH|CH3-CH2OH|CH3-CHOH-CH3|CH3-CH2-CH2OH|CH2OH-CH2OH|CH3-CH2-CHOH-CH3|CH2OH-CHOH-CH2OH".split("|"), "ald": "HCHO|CH3-CHO|CH3-CH2-CHO|CH3-CH(CH3)-CHO|CH3-CH2-CH2-CHO".split("|"), "ket": "CH3-CO-CH3|CH3-CO-C2H5|C2H5-CO-C2H5|CH3-CO-C3H7".split("|"), "acid": "HCOOH|CH3-COOH|CH3-CH2-COOH|C17H35-COOH|CH2=CH-COOH|HOOC-COOH|C15H31-COOH".split("|"), "est": "HCOO-CH3|CH3-COO-CH3|CH3-COO-C2H5|C2H5-COO-CH3|HCOO-C2H5|C3H7-COO-C2H5".split("|"), "eth": "CH3-O-CH3|C2H5-O-C2H5|CH3-O-C2H5|CH3-O-C3H7".split("|"), "ami": "CH3-NH2|C2H5-NH2|CH3-NH-CH3|C6H5-NH2|(CH3)3N|C2H5-NH-CH3".split("|"), "aa": "NH2-CH2-COOH|CH3-CH(NH2)-COOH|NH2-CH2-CH2-COOH|C6H5-CH2-CH(NH2)-COOH".split("|"), "phe": ["C6H5-OH"]}
CLW = {"alc": L("The group OH at a saturated carbon atom makes an alcohol.", "Группа OH при насыщенном атоме углерода: это спирт.", "Қаныққан көміртек атомындағы OH тобы: бұл спирт."), "ald": L("The group CHO at the end of the chain makes an aldehyde.", "Группа CHO на конце цепи: это альдегид.", "Тізбек ұшындағы CHO тобы: бұл альдегид."), "ket": L("The group CO between two carbon atoms makes a ketone.", "Группа CO между двумя атомами углерода: это кетон.", "Екі көміртек атомы арасындағы CO тобы: бұл кетон."), "acid": L("The group COOH makes a carboxylic acid.", "Группа COOH: это карбоновая кислота.", "COOH тобы: бұл карбон қышқылы."), "est": L("The group COO between two hydrocarbon parts makes an ester.", "Группа COO между двумя углеводородными частями: это сложный эфир.", "Екі көмірсутек бөлігі арасындағы COO тобы: бұл күрделі эфир."), "eth": L("An oxygen atom between two hydrocarbon parts makes an ether.", "Атом кислорода между двумя углеводородными частями: это простой эфир.", "Екі көмірсутек бөлігі арасындағы оттек атомы: бұл жай эфир."), "ami": L("Nitrogen with hydrocarbon groups instead of the hydrogen of ammonia makes an amine.", "Азот с углеводородными группами вместо водорода аммиака: это амин.", "Аммиак сутегінің орнында көмірсутек топтары бар азот: бұл амин."), "aa": L("There are both groups, NH₂ and COOH, so it is an amino acid.", "Есть обе группы, NH₂ и COOH: это аминокислота.", "NH₂ және COOH топтарының екеуі де бар: бұл аминқышқылы."), "phe": L("The group OH sits directly on the benzene ring, so it is a phenol.", "Группа OH соединена прямо с бензольным кольцом: это фенол.", "OH тобы тікелей бензол сақинасымен байланысқан: бұл фенол.")}
@tpl("qo_class", 1)
def _(R):
    k = R.choice(list(FGS)); f = R.choice(FGS[k]); w = R.choice([0, 1, 1]); bad = [x for x in FGS if x != k and not (k == "aa" and x in ("ami", "acid")) and not (k == "phe" and x == "alc") and not (k == "alc" and x == "phe") and not (k in ("ami", "acid") and x == "aa")]
    if w: return mc(L(f"To which class of substances does {ce(f)} belong?", f"К какому классу веществ относится {ce(f)}?", f"{ce(f)} қай класқа жатады?"), CLS[k], [CLS[x] for x in R.sample(bad, 3)], CLW[k])
    n = CLS[k].v; return mc(L(f"Which formula belongs to the class of {n[0].lower()}?", f"Какая формула относится к классу «{n[1].lower()}»?", f"Қай формула «{n[2].lower()}» класына жатады?"), ce(f), [ce(R.choice(FGS[x])) for x in R.sample(bad, 3)], CLW[k])
@tpl("qo_group", 1)
def _(R):
    k = R.choice(list(GRP)); w = R.choice([0, 1]); g = lambda s: rf"$\mathrm{{{s.replace('-', '{-}').replace('NH2', 'NH_2')}}}$"; n = CLS[k].v; bad = [x for x in GRP if x != k and GRP[x] != GRP[k]]
    if w: return mc(L(f"Which functional group do {n[0].lower()} have?", f"Какая функциональная группа есть в молекулах класса «{n[1].lower()}»?", f"«{n[2].lower()}» класының молекулаларында қай функционалдық топ бар?"), g(GRP[k]), [g(GRP[x]) for x in R.sample(bad, 3)], L(f"{n[0]}: {g(GRP[k])}.", f"{n[1]}: {g(GRP[k])}.", f"{n[2]}: {g(GRP[k])}."))
    return mc(L(f"Which class of substances has the functional group {g(GRP[k])}?", f"Для какого класса веществ характерна группа {g(GRP[k])}?", f"{g(GRP[k])} функционалдық тобы қай класқа тән?"), CLS[k], [CLS[x] for x in R.sample(bad, 3)], L(f"{n[0]}: {g(GRP[k])}.", f"{n[1]}: {g(GRP[k])}.", f"{n[2]}: {g(GRP[k])}."))
ALC = [(1, [(1, "OH")]), (2, [(1, "OH")]), (3, [(1, "OH")]), (3, [(2, "OH")]), (4, [(1, "OH")]), (4, [(2, "OH")]), (5, [(1, "OH")]), (5, [(2, "OH")]), (5, [(3, "OH")]), (6, [(3, "OH")]), (6, [(2, "OH")])]
def ald(n, k="al"):
    """Aldehyde, ketone (carbonyl in position 2) or acid with n carbon atoms: structure and name."""
    r = ROOT[n]; ch = lambda m: "-".join(["CH3"] + ["CH2"] * (m - 1)) if m else ""
    if k == "al": return ("HCHO" if n == 1 else ch(n - 1) + "-CHO"), L(r[0] + "anal", r[1] + "аналь", r[2] + "аналь")
    if k == "on": return "CH3-CO-" + ("CH3" if n == 3 else "-".join(["CH2"] * (n - 3) + ["CH3"])), L("propanone" if n == 3 else f"{r[0]}an-2-one", "пропанон" if n == 3 else f"{r[1]}анон-2", "пропанон" if n == 3 else f"{r[2]}анон-2")
    return ("HCOOH" if n == 1 else ch(n - 1) + "-COOH"), L(r[0] + "anoic acid", r[1] + "ановая кислота", r[2] + "ан қышқылы")
@tpl("qo_name", 1)
def _(R):
    pool = [(draw(*x), oname(*x)) for x in ALC] + [ald(n) for n in range(1, 7)] + [ald(n, "on") for n in range(3, 7)] + [ald(n, "ac") for n in range(1, 7)]; pool = [(f if f != "CH4OH" else "CH3OH", n) for f, n in pool]; f, N = R.choice(pool); c = parse(f)["C"]; near_ = [x for x in pool if x[0] != f and abs(parse(x[0])["C"] - c) <= 1]; o = R.sample(near_, 3)
    if R.random() < .5: return mc(WHq(f), N, [x[1] for x in o], L(f"Count all carbon atoms, including the one in the functional group: {c}. The ending shows the class: -ol for alcohols, -al for aldehydes, -one for ketones, -oic acid for acids.", f"Сосчитайте все атомы углерода, вместе с функциональной группой: {c}. Окончание показывает класс: -ол у спиртов, -аль у альдегидов, -он у кетонов, -овая кислота у кислот.", f"Функционалдық топтағысын қоса, барлық көміртек атомын санаңыз: {c}. Жалғауы класты көрсетеді: спирттерде -ол, альдегидтерде -аль, кетондарда -он, қышқылдарда «ан қышқылы»."))
    return mc(L(f"Which formula belongs to {N.v[0]}?", f"Какая формула соответствует веществу «{N.v[1]}»?", f"«{N.v[2]}» затына қай формула сәйкес келеді?"), ce(f), [ce(x[0]) for x in o], L(f"The name shows {c} carbon atom{'s' * (c > 1)} and the functional group.", f"Название показывает число атомов углерода ({c}) и функциональную группу.", f"Атауы көміртек атомының санын ({c}) және функционалдық топты көрсетеді."))
DEG = {1: ("CH3-CH2OH|CH3-CH2-CH2OH|CH3-CH(CH3)-CH2OH|CH3-CH2-CH2-CH2OH|CH3OH".split("|"), L("Primary", "Первичный", "Біріншілік")), 2: ("CH3-CHOH-CH3|CH3-CH2-CHOH-CH3|CH3-CH(CH3)-CHOH-CH3|CH3-CH2-CHOH-CH2-CH3".split("|"), L("Secondary", "Вторичный", "Екіншілік")), 3: ("(CH3)3C-OH|CH3-C(CH3)(OH)-CH2-CH3|CH3-C(OH)(C2H5)-C2H5".split("|"), L("Tertiary", "Третичный", "Үшіншілік"))}
@tpl("qo_deg", 2)
def _(R):
    k = R.choice([1, 2, 3]); f = R.choice(DEG[k][0]); wy = L("Look at the carbon atom with the OH group: one carbon neighbor (or none) makes the alcohol primary, two make it secondary, three tertiary.", "Посмотрите на атом углерода с группой OH: один соседний атом углерода (или ни одного) значит первичный спирт, два вторичный, три третичный.", "OH тобы бар көміртек атомына қараңыз: бір көрші көміртек болса (немесе болмаса) біріншілік, екеу болса екіншілік, үшеу болса үшіншілік спирт.")
    if R.random() < .5: n = DEG[k][1].v; o = [x for j in DEG if j != k for x in DEG[j][0]]; return mc(L(f"Which alcohol is {n[0].lower()}?", f"Какой из спиртов {n[1].lower()}?", f"Қай спирт {n[2].lower()}?"), ce(f), [ce(x) for x in R.sample(o, 3)], wy)
    P_ = {1: L("An aldehyde", "Альдегид", "Альдегид"), 2: L("A ketone", "Кетон", "Кетон")}
    if k == 3 or R.random() < .3: return mc(L(f"What type of alcohol is {ce(f)}?", f"Какой это спирт: {ce(f)}?", f"{ce(f)} қандай спирт?"), DEG[k][1], [DEG[j][1] for j in DEG if j != k] + [L("It is not an alcohol", "Это не спирт", "Бұл спирт емес")], wy)
    return mc(L(f"What forms when {ce(f)} is oxidized with hot copper(II) oxide?", f"Что образуется при окислении {ce(f)} горячим оксидом меди (II)?", f"{ce(f)} затын ыстық мыс (II) оксидімен тотықтырғанда не түзіледі?"), P_[k], [P_[3 - k], L("An ether", "Простой эфир", "Жай эфир"), L("An alkane", "Алкан", "Алкан")], L("A primary alcohol gives an aldehyde, a secondary one a ketone. Tertiary alcohols are not oxidized in this way.", "Первичный спирт даёт альдегид, вторичный кетон. Третичные спирты так не окисляются.", "Біріншілік спирт альдегид, екіншілік спирт кетон береді. Үшіншілік спирттер бұлай тотықпайды."))
OQ = [Rx(x) for x in ("2C2H5OH + 2Na -> 2C2H5ONa + H2", "2CH3OH + 2Na -> 2CH3ONa + H2", "2C3H7OH + 2Na -> 2C3H7ONa + H2", "C2H5OH -> C2H4 + H2O", "C6H12O6 -> 2C2H5OH + 2CO2", "C2H4 + H2O -> C2H5OH", "C2H5OH + CuO -> CH3CHO + Cu + H2O", "C2H5OH + HBr -> C2H5Br + H2O", "2C2H5OH -> C4H10O + H2O", "CO + 2H2 -> CH3OH", "C6H6O + NaOH -> C6H5ONa + H2O", "C6H6O + 3Br2 -> C6H3OBr3 + 3HBr")]
SILV = [("CH3-CHO", 44), ("CH3-CH2-CHO", 58), ("CH3-CH2-CH2-CHO", 72)]
def stoich(R, r, pick=None):
    """A calculation by an organic equation: mass to mass or to gas volume."""
    a = R.choice([x for x in r.l if x[1] not in ("H2O",)]); b = R.choice([x for x in r.r if x[1] not in ("H2O", "Cu", "HBr", "HCl")]); t = R.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 2), 1, F(2, 5), 2]); na, nb = F(a[0] * t), F(b[0] * t); gas = {"H2", "CO2", "C2H4", "CO", "N2"}; A, B = a[1] in gas, b[1] in gas; u = lambda f, g: F(224, 10) if g else M(f); x, y = u(a[1], A) * na, u(b[1], B) * nb
    if not ok(x) or not ok(y) or x > 1000 or y > 1000: return None
    W = ("volume", "Какой объём", "көлемі") if B else ("mass", "Какая масса", "массасы"); ux, uy = (l_ if A else g_), (l_ if B else g_)
    return an(R, L(f"What {W[0]} of {ce(b[1])} forms from {n_(x)}{ux.v[0]} of {ce(a[1])}? {r.tex()}.", f"{W[1]} {ce(b[1])} образуется из {n_(x)}{ux.v[1]} {ce(a[1])}? {r.tex()}.", f"{n_(x)}{ux.v[2]} {ce(a[1])} жұмсалғанда {ce(b[1])} затының қандай {W[2]} түзіледі? {r.tex()}.") + (STP if A or B else "") + ar(a[1], b[1]), y, [u(b[1], B) * na if na != nb else 2 * y, 2 * y, y / 2, x], rf"$n({tx0(a[1])}) = {n_(na)}$" + L(" mol, ", " моль, ", " моль, ") + rf"$n({tx0(b[1])}) = {n_(nb)}$" + L(" mol, ", " моль, ", " моль, ") + rf"${n_(nb)} \cdot {n_(u(b[1], B))} = {n_(y)}$.", uy)
@tpl("qo_calc", 2)
def _(R):
    if R.random() < .3:
        f, m = R.choice(SILV); q = R.choice([F(1, 10), F(1, 20), F(1, 5), F(1, 4), F(1, 2), F(3, 10), F(1, 50)]); x, y = m * q, 216 * q
        return an(R, L(f"What mass of silver forms in the silver mirror reaction of {n_(x)} g of {ce(f)}? One mole of the aldehyde gives two moles of silver.", f"Какая масса серебра выделится в реакции «серебряного зеркала» с {n_(x)} г {ce(f)}? Один моль альдегида даёт два моля серебра.", f"{n_(x)} г {ce(f)} «күміс айна» реакциясына түскенде күмістің қандай массасы бөлінеді? Бір моль альдегид екі моль күміс береді.") + ar(f, "Ag"), y, [y / 2, 2 * y, x, 108], rf"$n = \frac{{{n_(x)}}}{{{m}}} = {n_(q)}$, $m = 2 \cdot {n_(q)} \cdot 108 = {n_(y)}$.", g_)
    return stoich(R, R.choice(OQ))
ORC = [(("glycerol", "глицерин", "глицеринді"), ("Fresh `Cu(OH)2`", "Свежеосаждённым `Cu(OH)2`", "Жаңа тұндырылған `Cu(OH)2`"), ("a bright blue solution forms", "ярко-синий раствор", "ашық көк ерітінді түзіледі")), (("phenol", "фенол", "фенолды"), ("`FeCl3` solution", "Раствором `FeCl3`", "`FeCl3` ерітіндісі"), ("a violet color appears", "фиолетовое окрашивание", "күлгін түс пайда болады")), (("an aldehyde", "альдегид", "альдегидті"), ("Ammonia solution of `Ag2O`", "Аммиачным раствором `Ag2O`", "`Ag2O`-ның аммиактағы ерітіндісі"), ("silver settles on the glass", "на стекле оседает серебро", "шыныға күміс қонады")), (("an alkene", "алкен", "алкенді"), ("Bromine water", "Бромной водой", "Бром суы"), ("the color of bromine disappears", "окраска брома исчезает", "бромның түсі жоғалады")), (("starch", "крахмал", "крахмалды"), ("Iodine solution", "Раствором йода", "Йод ерітіндісі"), ("a dark blue color appears", "тёмно-синее окрашивание", "қара көк түс пайда болады")), (("a protein", "белок", "ақуызды"), ("`CuSO4` with alkali", "`CuSO4` со щёлочью", "`CuSO4` мен сілті"), ("a violet color appears", "фиолетовое окрашивание", "күлгін түс пайда болады")), (("a carboxylic acid", "карбоновую кислоту", "карбон қышқылын"), ("`NaHCO3` solution", "Раствором `NaHCO3`", "`NaHCO3` ерітіндісі"), ("bubbles of `CO2` come out", "выделяются пузырьки `CO2`", "`CO2` көпіршіктері бөлінеді"))]
@tpl("qo_test", 2)
def _(R):
    a, b, c = R.choice(ORC); o = [x for x in ORC if x[0] != a and not (a[0] == "a protein" and x[0][0] in ("glycerol",)) and not (a[0] == "glycerol" and x[0][0] == "a protein") and not (a[0] == "phenol" and x[0][0] == "an alkene") and not (a[0] == "an aldehyde" and x[0][0] in ("glycerol", "an alkene")) and not (a[0] == "a carboxylic acid" and x[0][0] == "glycerol")]; o = R.sample(o, 3); C = lambda t: L(*[chem(x) for x in t]); c_ = C(c).v
    return mc(L(f"How can {a[0]} be recognized?", f"Каким реактивом можно обнаружить {a[1]}?", f"{cap(a[2])} қай реактивпен анықтауға болады?"), C(b), [C(x[1]) for x in o], L(f"The sign: {c_[0]}.", f"Признак: {c_[1]}.", f"Белгісі: {c_[2]}."))
OCH = [("C2H4", "H2O", "C2H5OH", "CuO", "CH3CHO", "Ag2O", "CH3COOH"), ("C2H2", "H2O", "CH3CHO", "H2", "C2H5OH", "HBr", "C2H5Br"), ("CH4", "Cl2", "CH3Cl", "NaOH", "CH3OH", "CuO", "HCHO"), ("C6H6", "HNO3", "C6H5NO2", "H2", "C6H5NH2", "HCl", "C6H5NH3Cl"), ("C2H6", "Br2", "C2H5Br", "NaOH", "C2H5OH", "CuO", "CH3CHO"), ("CH3CHO", "Ag2O", "CH3COOH", "CH3OH", "CH3COOCH3", "NaOH", "CH3OH"), ("C6H12O6", "", "C2H5OH", "O2", "CH3COOH", "C2H5OH", "CH3COOC2H5"), ("CaC2", "H2O", "C2H2", "H2O", "CH3CHO", "Ag2O", "CH3COOH"), ("C2H4", "HCl", "C2H5Cl", "NaOH", "C2H5OH", "HBr", "C2H5Br"), ("CH3COOH", "Cl2", "CH2ClCOOH", "NH3", "NH2CH2COOH", "HCl", "NH3ClCH2COOH"), ("C3H8", "Cl2", "C3H7Cl", "NaOH", "C3H7OH", "Na", "C3H7ONa"), ("C2H2", "C", "C6H6", "HNO3", "C6H5NO2", "H2", "C6H5NH2")]
@tpl("qo_chain", 3)
def _(R):
    a, r1, b, r2, c, r3, d = R.choice(OCH); arw = lambda r: r"\rightarrow" if not r else rf"\xrightarrow{{\mathrm{{{tx(r)}}}}}"; X = R.choice([0, 1]); v = c if X else b; seq = rf"$\mathrm{{{tx(a)}}} {arw(r1)} " + (rf"\mathrm{{{tx(b)}}} {arw(r2)} X {arw(r3)} \mathrm{{{tx(d)}}}$" if X else rf"X {arw(r2)} \mathrm{{{tx(c)}}}$"); al = list(dict.fromkeys(x for z in OCH for x in (z[2], z[4], z[6]) if x not in (a, b, c, d))); cn = parse(v)["C"]; near_ = [x for x in al if parse(x)["C"] == cn]; far = [x for x in al if x not in near_]; R.shuffle(near_); R.shuffle(far)
    return mc(L(f"What is the substance $X$ in the chain {seq}?", f"Какое вещество обозначено $X$ в цепочке {seq}?", f"{seq} тізбегінде $X$ қай зат?"), ce(v), [ce(x) for x in near_[:3] + far][:3], L("The whole chain: ", "Вся цепочка: ", "Толық тізбек: ") + rf"$\mathrm{{{tx(a)}}} {arw(r1)} \mathrm{{{tx(b)}}} {arw(r2)} \mathrm{{{tx(c)}}} {arw(r3)} \mathrm{{{tx(d)}}}$.")
deck("qo_deck", 1, """
Why does ethanol boil at a higher temperature than propane, although their masses are close? | There are hydrogen bonds between its molecules | Its molecules are ions ;; It has a double bond ;; It contains more carbon | The OH groups of neighboring molecules attract each other.
Почему этанол кипит при более высокой температуре, чем пропан, хотя массы молекул близки? | Между его молекулами есть водородные связи | Он состоит из ионов ;; В нём есть двойная связь ;; В нём больше углерода | Группы OH соседних молекул притягиваются друг к другу.
Молекулалық массалары жақын болса да, этанол пропаннан неге жоғары температурада қайнайды? | Молекулалары арасында сутектік байланыс бар | Ол иондардан тұрады ;; Онда қос байланыс бар ;; Онда көміртек көп | Көрші молекулалардың OH топтары бір-біріне тартылады.
Which alcohol is a strong poison that causes blindness? | Methanol | Ethanol ;; Glycerol ;; Propan-1-ol | Even about 10 mL of methanol can take away the sight.
Какой спирт сильный яд, вызывающий слепоту? | Метанол | Этанол ;; Глицерин ;; Пропанол-1 | Даже около 10 мл метанола могут лишить зрения.
Қай спирт соқырлыққа әкелетін күшті у? | Метанол | Этанол ;; Глицерин ;; Пропанол-1 | Тіпті 10 мл шамасындағы метанол көруден айыруы мүмкін.
How many OH groups are there in a molecule of glycerol? | 3 | 1 ;; 2 ;; 4 | Glycerol is propane-1,2,3-triol.
Сколько групп OH в молекуле глицерина? | 3 | 1 ;; 2 ;; 4 | Глицерин это пропантриол-1,2,3.
Глицерин молекуласында неше OH тобы бар? | 3 | 1 ;; 2 ;; 4 | Глицерин дегеніміз пропантриол-1,2,3.
What is formalin? | A solution of methanal in water | A solution of ethanol in water ;; Pure acetic acid ;; A mixture of alcohols | It is used to preserve biological samples.
Что такое формалин? | Водный раствор метаналя | Водный раствор этанола ;; Чистая уксусная кислота ;; Смесь спиртов | Его используют для хранения биологических препаратов.
Формалин деген не? | Метанальдің судағы ерітіндісі | Этанолдың судағы ерітіндісі ;; Таза сірке қышқылы ;; Спирттер қоспасы | Оны биологиялық препараттарды сақтау үшін қолданады.
Why is phenol a stronger acid than ethanol? | The benzene ring pulls electrons away from the O–H bond | Phenol has more hydrogen atoms ;; Phenol is heavier ;; Ethanol has no OH group | The hydrogen ion leaves phenol more easily. Phenol even reacts with `NaOH`, and ethanol practically does not.
Почему фенол проявляет более сильные кислотные свойства, чем этанол? | Бензольное кольцо оттягивает электроны от связи O–H | В феноле больше атомов водорода ;; Фенол тяжелее ;; В этаноле нет группы OH | Ион водорода легче отрывается от фенола. Фенол реагирует даже с `NaOH`, а этанол практически нет.
Фенолдың қышқылдық қасиеті этанолдан неге күшті? | Бензол сақинасы O–H байланысының электрондарын өзіне тартады | Фенолда сутек атомдары көп ;; Фенол ауыр ;; Этанолда OH тобы жоқ | Сутек ионы фенолдан оңай бөлінеді. Фенол тіпті `NaOH`-пен әрекеттеседі, ал этанол іс жүзінде әрекеттеспейді.
What forms when ethanol is heated with concentrated sulfuric acid to about 140 °C? | Diethyl ether | Ethene ;; Ethanal ;; Ethane | At about 140 °C two molecules lose one molecule of water. At 170 °C ethene forms.
Что образуется при нагревании этанола с концентрированной серной кислотой примерно до 140 °C? | Диэтиловый эфир | Этилен ;; Этаналь ;; Этан | Около 140 °C две молекулы теряют одну молекулу воды. При 170 °C получается этилен.
Этанолды концентрлі күкірт қышқылымен шамамен 140 °C-қа дейін қыздырғанда не түзіледі? | Диэтил эфирі | Этилен ;; Этаналь ;; Этан | Шамамен 140 °C-та екі молекула бір молекула су жоғалтады. 170 °C-та этилен түзіледі.
Which substance is an isomer of ethanol? | `CH3-O-CH3` | `CH3-CHO` ;; `CH3OH` ;; `CH3-COOH` | Both have the formula `C2H6O`.
Какое вещество изомер этанола? | `CH3-O-CH3` | `CH3-CHO` ;; `CH3OH` ;; `CH3-COOH` | У обоих состав `C2H6O`.
Қай зат этанолдың изомері? | `CH3-O-CH3` | `CH3-CHO` ;; `CH3OH` ;; `CH3-COOH` | Екеуінің де құрамы `C2H6O`.
Which substance is an isomer of propanal? | Propanone | Propan-1-ol ;; Ethanal ;; Propanoic acid | Both have the formula `C3H6O`.
Какое вещество изомер пропаналя? | Пропанон | Пропанол-1 ;; Этаналь ;; Пропановая кислота | У обоих состав `C3H6O`.
Қай зат пропанальдің изомері? | Пропанон | Пропанол-1 ;; Этаналь ;; Пропан қышқылы | Екеуінің де құрамы `C3H6O`.
What does an aldehyde turn into when it is oxidized? | A carboxylic acid | An alcohol ;; A ketone ;; An alkane | Oxidation gives an acid, and reduction with hydrogen gives an alcohol.
Во что превращается альдегид при окислении? | В карбоновую кислоту | В спирт ;; В кетон ;; В алкан | Окисление даёт кислоту, а восстановление водородом спирт.
Альдегид тотыққанда неге айналады? | Карбон қышқылына | Спиртке ;; Кетонға ;; Алканға | Тотығу қышқыл береді, ал сутекпен тотықсыздану спирт береді.
What is seen when bromine water is added to phenol? | A white solid forms and the color disappears | A violet color appears ;; Silver settles on the glass ;; Nothing changes | The solid is 2,4,6-tribromophenol.
Что наблюдают, если к фенолу добавить бромную воду? | Белый осадок и исчезновение окраски | Фиолетовое окрашивание ;; Серебряный налёт ;; Ничего | Осадок это 2,4,6-трибромфенол.
Фенолға бром суын қосқанда не байқалады? | Ақ тұнба түсіп, түсі жоғалады | Күлгін түс пайда болады ;; Күміс қабат түзіледі ;; Ештеңе байқалмайды | Тұнба дегеніміз 2,4,6-трибромфенол.
Which sugar gives the silver mirror reaction? | Glucose | Sucrose ;; Starch ;; Cellulose | In solution part of the glucose molecules have an aldehyde group.
Какой углевод даёт реакцию «серебряного зеркала»? | Глюкоза | Сахароза ;; Крахмал ;; Целлюлоза | В растворе у части молекул глюкозы есть альдегидная группа.
Қай көмірсу «күміс айна» реакциясын береді? | Глюкоза | Сахароза ;; Крахмал ;; Целлюлоза | Ерітіндіде глюкоза молекулаларының бір бөлігінде альдегид тобы болады.
""")
# ---- acids, esters, fats ----
ACT_ = [("HCOOH", "formic", "муравьиная", "құмырсқа"), ("CH3-COOH", "acetic", "уксусная", "сірке"), ("C2H5-COOH", "propionic", "пропионовая", "пропион"), ("C3H7-COOH", "butyric", "масляная", "май"), ("C15H31-COOH", "palmitic", "пальмитиновая", "пальмитин"), ("C17H35-COOH", "stearic", "стеариновая", "стеарин"), ("C17H33-COOH", "oleic", "олеиновая", "олеин"), ("HOOC-COOH", "oxalic", "щавелевая", "қымыздық"), ("C6H5-COOH", "benzoic", "бензойная", "бензой"), ("CH2=CH-COOH", "acrylic", "акриловая", "акрил"), ("CH3-CHOH-COOH", "lactic", "молочная", "сүт")]
@tpl("qz_triv", 1)
def _(R):
    f, *n = R.choice(ACT_); o = R.sample([x for x in ACT_ if x[0] != f], 3); N = lambda x: L(x[0] + " acid", x[1] + " кислота", x[2] + " қышқылы")
    if R.random() < .5: return mc(L(f"What is the formula of {n[0]} acid?", f"Какую формулу имеет {n[1]} кислота?", f"{cap(n[2])} қышқылының формуласы қандай?"), ce(f), [ce(x[0]) for x in o], L(f"{cap(n[0])} acid: {ce(f)}.", f"{cap(n[1])} кислота: {ce(f)}.", f"{cap(n[2])} қышқылы: {ce(f)}."))
    return mc(L(f"What is the common name of {ce(f)}?", f"Как называют кислоту {ce(f)}?", f"{ce(f)} қышқылы қалай аталады?"), N(n), [N(x[1:]) for x in o], L(f"{cap(n[0])} acid: {ce(f)}.", f"{cap(n[1])} кислота: {ce(f)}.", f"{cap(n[2])} қышқылы: {ce(f)}."))
EA = [("H", "formic", "form", "муравьиной", "форми", "құмырсқа", 1), ("CH3-", "acetic", "acet", "уксусной", "ацет", "сірке", 2), ("C2H5-", "propionic", "propion", "пропионовой", "пропион", "пропион", 3), ("C3H7-", "butyric", "butyr", "масляной", "бутир", "май", 4)]; EB = [("CH3", "methyl", "метил", "methanol", "метанола", "метанол", 1), ("C2H5", "ethyl", "этил", "ethanol", "этанола", "этанол", 2), ("C3H7", "propyl", "пропил", "propan-1-ol", "пропанола-1", "пропанол-1", 3), ("C4H9", "butyl", "бутил", "butan-1-ol", "бутанола-1", "бутанол-1", 4)]
def est(a, b): return f"{a[0]}COO-{b[0]}", L(f"{b[1]} {a[2]}ate", f"{b[2]}{'форми' if a[0] == 'H' else a[4]}ат", f"{b[2]}{'форми' if a[0] == 'H' else a[4]}ат")
@tpl("qz_ester", 1)
def _(R):
    a, b = R.choice(EA), R.choice(EB); f, N = est(a, b); w = R.choice([0, 1, 2]); pairs = [(x, y) for x in EA for y in EB if (x, y) != (a, b)]; near_ = [(EA[b[6] - 1], EB[a[6] - 1])] if b[6] != a[6] else []; o = near_ + R.sample([p for p in pairs if p not in near_], 4); why = L("The first part comes from the acid (with COO), the second one from the alcohol.", "Первая часть (с группой COO) от кислоты, вторая от спирта.", "Бірінші бөлігі (COO тобымен) қышқылдан, екіншісі спирттен келеді.")
    if w == 0: return mc(L(f"What is the name of the ester {ce(f)}?", f"Как называется сложный эфир {ce(f)}?", f"{ce(f)} күрделі эфирі қалай аталады?"), N, [est(*x)[1] for x in o][:3], why)
    if w == 1: return mc(L(f"Which ester forms from {a[1]} acid and {b[3]}?", f"Какой сложный эфир образуется из {a[3]} кислоты и {b[4]}?", f"{cap(a[5])} қышқылы мен {b[5]} қандай күрделі эфир түзеді?"), ce(f), [ce(est(*x)[0]) for x in o][:3], why)
    return mc(L(f"What forms when {ce(f)} is heated with a solution of {ce('NaOH')}?", f"Что образуется при нагревании {ce(f)} с раствором {ce('NaOH')}?", f"{ce(f)} затын {ce('NaOH')} ерітіндісімен қыздырғанда не түзіледі?"), " + ".join([ce(a[0] + "COONa"), ce(b[0] + "OH")]), [" + ".join([ce(a[0] + "COOH"), ce(b[0] + "ONa")]), " + ".join([ce(a[0] + "COONa"), ce("H2O")]), " + ".join([ce(a[0] + "CHO"), ce(b[0] + "OH")])], L("Alkaline hydrolysis gives the salt of the acid and the alcohol.", "Щелочной гидролиз даёт соль кислоты и спирт.", "Сілтілік гидролиз қышқыл тұзын және спиртті береді."))
AQ = [Rx(x) for x in ("2CH3COOH + Mg -> (CH3COO)2Mg + H2", "2CH3COOH + Zn -> (CH3COO)2Zn + H2", "CH3COOH + NaOH -> CH3COONa + H2O", "2CH3COOH + CaCO3 -> (CH3COO)2Ca + CO2 + H2O", "CH3COOH + NaHCO3 -> CH3COONa + CO2 + H2O", "CH3COOH + C2H5OH -> CH3COOC2H5 + H2O", "HCOOH + CH3OH -> HCOOCH3 + H2O", "CH3COOH + CH3OH -> CH3COOCH3 + H2O", "HCOOH + NaOH -> HCOONa + H2O", "CH3COOH + Cl2 -> CH2ClCOOH + HCl", "2HCOOH + Na2CO3 -> 2HCOONa + CO2 + H2O", "HCOOH -> CO + H2O")]
@tpl("qz_calc", 2)
def _(R): return stoich(R, R.choice(AQ))
@tpl("qz_react", 1)
def _(R):
    y, n = "Zn Mg NaOH CaCO3 CuO C2H5OH NaHCO3 KOH Na Ca(OH)2 Cl2".split(), "Cu Ag NaCl Na2SO4 CO2 Hg CH4 KNO3".split(); w = R.choice([0, 1]); a, b = (y, n) if w else (n, y)
    return mc(L(f"Which substance {'reacts' if w else 'does **not** react'} with acetic acid?", f"Какое вещество {'реагирует' if w else '**не** реагирует'} с уксусной кислотой?", f"Қай зат сірке қышқылымен {'әрекеттеседі' if w else '**әрекеттеспейді**'}?"), ce(R.choice(a)), [ce(x) for x in R.sample(b, 3)], L("Acetic acid has the usual properties of acids: it reacts with active metals, oxides, bases, and carbonates. With alcohols it forms esters, and chlorine replaces hydrogen in the group CH₃.", "У уксусной кислоты обычные свойства кислот: она реагирует с активными металлами, оксидами, основаниями и карбонатами. Со спиртами даёт эфиры, хлор замещает водород в группе CH₃.", "Сірке қышқылының қасиеттері қышқылдарға тән: белсенді металдармен, оксидтермен, негіздермен және карбонаттармен әрекеттеседі. Спирттермен эфир түзеді, хлор CH₃ тобындағы сутектің орнын басады."))
@tpl("qz_find", 3)
def _(R):
    n = R.randint(1, 6); k = R.choice([0, 1]); m = 14 * n + 32; nm = ald(n, "ac"); q = R.choice([F(1, 10), F(1, 5), F(1, 2), F(1, 4), F(1, 20)]); V = 1000 * q / R.choice([1, 2]); c = q * 1000 / V; x = m * q
    if not ok(x): return None
    if k: return mc(L(f"To neutralize {n_(x)} g of a carboxylic acid with one COOH group {n_(V)} mL of a {n_(c)} mol/L solution of {ce('NaOH')} was needed. Which acid is it?", f"На нейтрализацию {n_(x)} г одноосновной карбоновой кислоты ушло {n_(V)} мл раствора {ce('NaOH')} с концентрацией {n_(c)} моль/л. Какая это кислота?", f"{n_(x)} г бір негізді қаныққан карбон қышқылын бейтараптауға концентрациясы {n_(c)} моль/л {n_(V)} мл {ce('NaOH')} ерітіндісі жұмсалды. Бұл қай қышқыл?") + ar("CH2O2"), nm[1], [ald(j, "ac")[1] for j in R.sample([j for j in range(1, 8) if j != n and abs(j - n) < 4], 3)], rf"$n = {n_(c)} \cdot {n_(V / 1000)} = {n_(q)}$, $M = \frac{{{n_(x)}}}{{{n_(q)}}} = {m}$, $14n + 32 = {m}$, $n = {n}$.")
    w = round(3200 / m, 1); return mc(L(f"A saturated carboxylic acid with one COOH group contains {w:g}% oxygen by mass. Which acid is it?", f"Предельная одноосновная карбоновая кислота содержит {w:g} % кислорода по массе. Какая это кислота?", f"Бір негізді қаныққан карбон қышқылының құрамында массасы бойынша {w:g} % оттек бар. Бұл қай қышқыл?") + ar("CH2O2"), nm[1], [ald(j, "ac")[1] for j in R.sample([j for j in range(1, 8) if j != n and abs(j - n) < 4], 3)], rf"$M = \frac{{32}}{{{w / 100:.3g}}} \approx {m}$, $14n + 32 = {m}$, $n = {n}$.")
deck("qz_deck", 1, """
What is the reaction between an acid and an alcohol called? | Esterification | Hydrolysis ;; Polymerization ;; Hydration | It gives an ester and water and is reversible. Concentrated sulfuric acid is the catalyst.
Как называется реакция кислоты со спиртом? | Этерификация | Гидролиз ;; Полимеризация ;; Гидратация | Получаются сложный эфир и вода, реакция обратима. Катализатор: концентрированная серная кислота.
Қышқыл мен спирттің реакциясы қалай аталады? | Этерификация | Гидролиз ;; Полимерлену ;; Гидратация | Күрделі эфир мен су түзіледі, реакция қайтымды. Катализаторы концентрлі күкірт қышқылы.
What are fats? | Esters of glycerol and higher carboxylic acids | Salts of carboxylic acids ;; Chains of amino acids ;; Ethers of ethanol | One molecule of glycerol is connected with three acid residues.
Что такое жиры? | Сложные эфиры глицерина и высших карбоновых кислот | Соли карбоновых кислот ;; Цепи аминокислот ;; Простые эфиры этанола | Одна молекула глицерина связана с тремя кислотными остатками.
Майлар деген не? | Глицерин мен жоғары карбон қышқылдарының күрделі эфирлері | Карбон қышқылдарының тұздары ;; Аминқышқылдар тізбегі ;; Этанолдың жай эфирлері | Бір глицерин молекуласы үш қышқыл қалдығымен байланысқан.
What is ordinary soap? | Sodium salts of higher carboxylic acids | Esters of glycerol ;; Pure stearic acid ;; A mixture of alcohols | Soap forms when a fat is boiled with sodium hydroxide.
Что такое обычное твёрдое мыло? | Натриевые соли высших карбоновых кислот | Эфиры глицерина ;; Чистая стеариновая кислота ;; Смесь спиртов | Мыло получается при кипячении жира с гидроксидом натрия.
Кәдімгі қатты сабын деген не? | Жоғары карбон қышқылдарының натрий тұздары | Глицерин эфирлері ;; Таза стеарин қышқылы ;; Спирттер қоспасы | Сабын майды натрий гидроксидімен қайнатқанда түзіледі.
How is a liquid vegetable oil turned into a solid fat? | By adding hydrogen to the double bonds | By cooling with water ;; By oxidation with air ;; By adding salt | The process is called hydrogenation, it goes on a nickel catalyst.
Как жидкое растительное масло превращают в твёрдый жир? | Присоединением водорода к двойным связям | Охлаждением водой ;; Окислением воздухом ;; Добавлением соли | Процесс называется гидрированием, катализатор никель.
Сұйық өсімдік майын қатты майға қалай айналдырады? | Қос байланыстарға сутек қосу арқылы | Сумен салқындату арқылы ;; Ауамен тотықтыру арқылы ;; Тұз қосу арқылы | Бұл процесс гидрлеу деп аталады, катализаторы никель.
Which of these acids is the strongest? | `CCl3-COOH` | `CH3-COOH` ;; `CH2Cl-COOH` ;; `C2H5-COOH` | Chlorine atoms pull electrons toward themselves, and the hydrogen ion leaves more easily.
Какая из этих кислот самая сильная? | `CCl3-COOH` | `CH3-COOH` ;; `CH2Cl-COOH` ;; `C2H5-COOH` | Атомы хлора оттягивают электроны, и ион водорода отрывается легче.
Осы қышқылдардың қайсысы ең күшті? | `CCl3-COOH` | `CH3-COOH` ;; `CH2Cl-COOH` ;; `C2H5-COOH` | Хлор атомдары электрондарды өзіне тартады, сутек ионы оңай бөлінеді.
Which carboxylic acid gives the silver mirror reaction? | Formic acid | Acetic acid ;; Stearic acid ;; Oxalic acid | Its molecule has a hydrogen atom at the group CO, as in aldehydes.
Какая карбоновая кислота даёт реакцию «серебряного зеркала»? | Муравьиная | Уксусная ;; Стеариновая ;; Щавелевая | В её молекуле при группе CO есть атом водорода, как у альдегидов.
Қай карбон қышқылы «күміс айна» реакциясын береді? | Құмырсқа қышқылы | Сірке қышқылы ;; Стеарин қышқылы ;; Қымыздық қышқылы | Оның молекуласында альдегидтердегідей CO тобында сутек атомы бар.
Which substance is an isomer of acetic acid? | Methyl formate | Ethyl acetate ;; Ethanol ;; Ethanal | Both have the formula `C2H4O2`.
Какое вещество изомер уксусной кислоты? | Метилформиат | Этилацетат ;; Этанол ;; Этаналь | У обоих состав `C2H4O2`.
Қай зат сірке қышқылының изомері? | Метилформиат | Этилацетат ;; Этанол ;; Этаналь | Екеуінің де құрамы `C2H4O2`.
How can the yield of an ester be raised? | By removing water from the mixture | By adding water ;; By removing the acid ;; By adding more of the ready ester | The equilibrium shifts to the products when one of them is taken away.
Как повысить выход сложного эфира? | Удалять из смеси воду | Добавлять воду ;; Удалять кислоту ;; Добавлять готовый эфир | Если убирать один из продуктов, равновесие смещается в сторону продуктов.
Күрделі эфирдің шығымын қалай арттыруға болады? | Қоспадан суды шығарып алу арқылы | Су қосу арқылы ;; Қышқылды шығарып алу арқылы ;; Дайын эфир қосу арқылы | Өнімнің бірін шығарып алса, тепе-теңдік өнімдер жағына ығысады.
Why are vegetable oils liquid? | They contain residues of unsaturated acids | They contain water ;; They have no glycerol ;; They consist of ions | Double bonds bend the chains, so the molecules do not pack tightly.
Почему растительные масла обычно жидкие? | В них есть остатки непредельных кислот | В них есть вода ;; В них нет глицерина ;; Они состоят из ионов | Двойные связи изгибают цепи, молекулы не укладываются плотно.
Өсімдік майлары неге әдетте сұйық болады? | Құрамында қанықпаған қышқыл қалдықтары бар | Құрамында су бар ;; Құрамында глицерин жоқ ;; Иондардан тұрады | Қос байланыстар тізбекті иеді, молекулалар тығыз орналаспайды.
Which products form when a fat is heated with water and an acid? | Glycerol and higher carboxylic acids | Soap and glycerol ;; Amino acids ;; Glucose | This is the hydrolysis of fat. With an alkali soap forms instead of the acids.
Что образуется при нагревании жира с водой в присутствии кислоты? | Глицерин и высшие карбоновые кислоты | Мыло и глицерин ;; Аминокислоты ;; Глюкоза | Это гидролиз жира. Со щёлочью вместо кислот получается мыло.
Майды қышқыл қатысында сумен қыздырғанда не түзіледі? | Глицерин мен жоғары карбон қышқылдары | Сабын мен глицерин ;; Аминқышқылдар ;; Глюкоза | Бұл майдың гидролизі. Сілтімен қыздырса, қышқылдардың орнына сабын түзіледі.
""")
# ---- amines, amino acids, proteins ----
AMI = [("CH3-NH2", 1, "methylamine", "метиламин", "метиламин"), ("C2H5-NH2", 1, "ethylamine", "этиламин", "этиламин"), ("C3H7-NH2", 1, "propylamine", "пропиламин", "пропиламин"), ("CH3-NH-CH3", 2, "dimethylamine", "диметиламин", "диметиламин"), ("C2H5-NH-C2H5", 2, "diethylamine", "диэтиламин", "диэтиламин"), ("CH3-NH-C2H5", 2, "methylethylamine", "метилэтиламин", "метилэтиламин"), ("(CH3)3N", 3, "trimethylamine", "триметиламин", "триметиламин"), ("(C2H5)3N", 3, "triethylamine", "триэтиламин", "триэтиламин"), ("C6H5-NH2", 1, "aniline (phenylamine)", "анилин (фениламин)", "анилин (фениламин)"), ("(C6H5)2NH", 2, "diphenylamine", "дифениламин", "дифениламин")]
@tpl("qv_name", 1)
def _(R):
    f, d, *n = R.choice(AMI); w = R.choice([0, 1, 2]); o = R.sample([x for x in AMI if x[0] != f], 3); D = {1: L("Primary", "Первичный", "Біріншілік"), 2: L("Secondary", "Вторичный", "Екіншілік"), 3: L("Tertiary", "Третичный", "Үшіншілік")}; why = L("One hydrocarbon group at nitrogen makes the amine primary, two make it secondary, three tertiary.", "Если у азота одна углеводородная группа, амин первичный, если две, вторичный, если три, третичный.", "Азотта бір көмірсутек тобы болса біріншілік, екеу болса екіншілік, үшеу болса үшіншілік амин.")
    if w == 0: return mc(L(f"What is the name of {ce(f)}?", f"Как называется вещество {ce(f)}?", f"{ce(f)} заты қалай аталады?"), L(*n), [L(*x[2:]) for x in o], L(f"{ce(f)}: {n[0]}.", f"{ce(f)}: {n[1]}.", f"{ce(f)}: {n[2]}."))
    if w == 1: return mc(L(f"What type of amine is {ce(f)}?", f"Какой это амин: {ce(f)}?", f"{ce(f)} қандай амин?"), D[d], [D[x] for x in D if x != d] + [L("It is not an amine", "Это не амин", "Бұл амин емес")], why)
    q = [x for x in AMI if x[1] != d]; m = D[d].v; return mc(L(f"Which amine is {m[0].lower()}?", f"Какой из аминов {m[1].lower()}?", f"Қай амин {m[2].lower()}?"), ce(f), [ce(x[0]) for x in R.sample(q, 3)], why)
BAS = ["C6H5-NH2", "NH3", "CH3-NH2", "CH3-NH-CH3"]; BA2 = ["(C6H5)2NH", "C6H5-NH2", "NH3", "C2H5-NH2", "C2H5-NH-C2H5"]
@tpl("qv_base", 2)
def _(R):
    s = R.choice([BAS, BA2]); q = sorted(R.sample(range(len(s)), 4)); w = R.choice([0, 1, 2]); why = L("Alkyl groups push electrons to nitrogen and make it a stronger base than ammonia. The benzene ring pulls them away, so aniline is weaker.", "Алкильные группы подают электроны на азот, и он становится более сильным основанием, чем аммиак. Бензольное кольцо их оттягивает, поэтому анилин слабее.", "Алкил топтары азотқа электрон береді, сондықтан ол аммиактан күшті негіз болады. Бензол сақинасы электрондарды тартып алады, сондықтан анилин әлсіз.")
    if w < 2: r = q[-1] if w else q[0]; return mc(L(f"Which substance is the {'strongest' if w else 'weakest'} base?", f"Какое вещество {'самое сильное' if w else 'самое слабое'} основание?", f"Қай зат ең {'күшті' if w else 'әлсіз'} негіз?"), ce(s[r]), [ce(s[x]) for x in q if x != r], why)
    k = sorted(R.sample(range(len(s)), 3)); o = lambda p: ", ".join(ce(s[x]) for x in p); alts = [p for p in itertools.permutations(k) if list(p) != k]
    return mc(L("In which row are the substances in order of increasing basic properties?", "В каком ряду основные свойства веществ усиливаются?", "Қай қатарда заттардың негіздік қасиеті күшейеді?"), o(k), [o(p) for p in R.sample(alts, 3)], why)
AAS = [("glycine", "глицин", "глицин", "C2H5NO2", "Gly"), ("alanine", "аланин", "аланин", "C3H7NO2", "Ala"), ("valine", "валин", "валин", "C5H11NO2", "Val"), ("serine", "серин", "серин", "C3H7NO3", "Ser"), ("phenylalanine", "фенилаланин", "фенилаланин", "C9H11NO2", "Phe"), ("leucine", "лейцин", "лейцин", "C6H13NO2", "Leu"), ("cysteine", "цистеин", "цистеин", "C3H7NO2S", "Cys"), ("threonine", "треонин", "треонин", "C4H9NO3", "Thr")]
@tpl("qv_pep", 2)
def _(R):
    w = R.choice([0, 1, 2, 3])
    if w == 0:
        q = R.sample(AAS, 2) if R.random() < .8 else [R.choice(AAS)] * 2; ms = [M(x[3]) for x in q]; v = sum(ms) - 18
        return an(R, L(f"The molar mass of {q[0][0]} is {n_(ms[0])} g/mol, of {q[1][0]} {n_(ms[1])} g/mol. What is the molar mass of the dipeptide made of them?", f"Молярные массы аминокислот: {q[0][1]} {n_(ms[0])} г/моль, {q[1][1]} {n_(ms[1])} г/моль. Чему равна молярная масса дипептида из них?", f"Аминқышқылдардың молярлық массалары: {q[0][2]} {n_(ms[0])} г/моль, {q[1][2]} {n_(ms[1])} г/моль. Олардан түзілген дипептидтің молярлық массасы неге тең?"), v, [sum(ms), sum(ms) + 18, sum(ms) - 36, ms[0]], L("One molecule of water leaves when a peptide bond forms: ", "При образовании пептидной связи отщепляется одна молекула воды: ", "Пептидтік байланыс түзілгенде бір молекула су бөлінеді: ") + f"${n_(ms[0])} + {n_(ms[1])} - 18 = {n_(v)}$.", gmol)
    k = R.choice([3, 4, 5, 6, 8, 9, 10, 12, 20, 51, 100, 153])
    if w == 1: return mc(L(f"How many peptide bonds are there in a chain of {k} amino acid residues?", f"Сколько пептидных связей в цепи, где {k} {plu(k, 'остаток', 'остатка', 'остатков')} аминокислот?", f"{k} аминқышқыл қалдығынан тұратын тізбекте неше пептидтік байланыс бар?"), k - 1, [k, k + 1, 2 * k, k - 2], L("Each bond connects two neighbors, so there is one bond fewer than residues.", "Каждая связь соединяет двух соседей, поэтому связей на одну меньше, чем остатков.", "Әр байланыс екі көршіні қосады, сондықтан байланыс саны қалдық санынан біреуге аз."))
    if w == 2: q = [R.choice(AAS) for _ in range(R.choice([3, 4, 5]))]; t = "-".join(x[4] for x in q); return mc(L(f"How many molecules of water are needed for the complete hydrolysis of one molecule of the peptide {t}?", f"Сколько молекул воды нужно для полного гидролиза одной молекулы пептида {t}?", f"{t} пептидінің бір молекуласын толық гидролиздеу үшін неше су молекуласы керек?"), len(q) - 1, [len(q), len(q) + 1, 2 * len(q), 1], L(f"There are {len(q)} residues and {len(q) - 1} peptide bonds. One molecule of water breaks one bond.", f"Остатков {len(q)}, пептидных связей {len(q) - 1}. Одна молекула воды разрывает одну связь.", f"{len(q)} қалдық, {len(q) - 1} пептидтік байланыс бар. Бір су молекуласы бір байланысты үзеді."))
    q = R.randint(2, 4); z = R.choice([2, 3]); u = R.choice([0, 1]); v = q ** z if u else {2: 2, 3: 6}[z]
    if u: return mc(L(f"How many different {'di' if z == 2 else 'tri'}peptides can be made from {q} different amino acids if each of them may be used several times?", f"Сколько разных {'ди' if z == 2 else 'три'}пептидов можно составить из {q} разных аминокислот, если каждую можно брать несколько раз?", f"Әрқайсысын бірнеше рет алуға болса, {q} түрлі аминқышқылдан неше түрлі {'ди' if z == 2 else 'три'}пептид құрастыруға болады?"), v, [q * z if q * z != v else v + 2, v + q, v - 1, z ** q if z ** q != v else v + 1], L("The order matters, and each place has the same number of choices: ", "Порядок важен, на каждое место есть одинаковое число вариантов: ", "Реті маңызды, әр орынға таңдау саны бірдей: ") + f"${q}^{z} = {v}$.")
    return mc(L(f"How many different {'di' if z == 2 else 'tri'}peptides contain one residue each of {z} different amino acids?", f"Сколько разных {'ди' if z == 2 else 'три'}пептидов содержат по одному остатку каждой из {z} разных аминокислот?", f"{z} түрлі аминқышқылдың әрқайсысынан бір қалдықтан тұратын неше түрлі {'ди' if z == 2 else 'три'}пептид бар?"), v, [v + 1, v - 1, v + 2, v + 3], L("The order of the residues matters: ", "Порядок остатков важен: ", "Қалдықтардың реті маңызды: ") + f"${z}! = {v}$.")
NQ = [Rx(x) for x in ("C6H5NO2 + 3H2 -> C6H5NH2 + 2H2O", "C6H5NH2 + 3Br2 -> C6H2NH2Br3 + 3HBr", "C6H5NH2 + HCl -> C6H5NH3Cl", "CH3NH2 + HCl -> CH3NH3Cl", "NH2CH2COOH + NaOH -> NH2CH2COONa + H2O", "NH2CH2COOH + HCl -> NH3ClCH2COOH", "4CH3NH2 + 9O2 -> 4CO2 + 10H2O + 2N2", "C2H5NH2 + HCl -> C2H5NH3Cl", "CH2ClCOOH + 2NH3 -> NH2CH2COOH + NH4Cl", "2NH2CH2COOH + CaO -> (NH2CH2COO)2Ca + H2O")]
@tpl("qv_calc", 3)
def _(R):
    if R.random() < .25:
        p, m = R.choice([10, 12, 15, 20, 25, 30, 40, 50]), R.choice([50, 100, 200, 250, 300, 400, 500]); pr_ = F(m * p, 100); v = pr_ * 16 / 100
        if R.random() < .5: return an(R, L(f"Protein contains on average 16% nitrogen. How much nitrogen is there in {m} g of a food with {p}% protein?", f"В белке в среднем 16 % азота. Сколько граммов азота содержится в {m} г продукта, в котором {p} % белка?", f"Ақуызда орта есеппен 16 % азот бар. Құрамында {p} % ақуыз бар {m} г өнімде неше грамм азот бар?"), v, [pr_, F(m * 16, 100), v * 2, v / 2], rf"${m} \cdot {n_(F(p, 100))} \cdot 0.16 = {n_(v)}$.", g_)
        return an(R, L(f"A sample of food weighs {m} g and contains {n_(v)} g of nitrogen, all of it in protein. Protein has 16% nitrogen on average. What is the mass fraction of protein?", f"В {m} г продукта содержится {n_(v)} г азота, весь он входит в белок. В белке в среднем 16 % азота. Какова массовая доля белка в продукте?", f"{m} г өнімде {n_(v)} г азот бар, оның бәрі ақуыз құрамында. Ақуызда орта есеппен 16 % азот бар. Өнімдегі ақуыздың массалық үлесі қандай?"), p, [F(p, 2), 2 * p, 16, p + 5], rf"$m = \frac{{{n_(v)}}}{{0.16}} = {n_(pr_)}$, $\frac{{{n_(pr_)}}}{{{m}}} \cdot 100 = {p}$.", pc_)
    return stoich(R, R.choice(NQ))
@tpl("qv_react", 2)
def _(R):
    w = R.choice([0, 1]); y, n = "HCl NaOH C2H5OH H2SO4 KOH CaO".split(), "NaCl Cu CH4 K2SO4 C6H6 Ag".split(); a, b = (y, n) if w else (n, y)
    return mc(L(f"Which substance {'reacts' if w else 'does **not** react'} with aminoacetic acid (glycine)?", f"Какое вещество {'реагирует' if w else '**не** реагирует'} с аминоуксусной кислотой (глицином)?", f"Қай зат аминсірке қышқылымен (глицинмен) {'әрекеттеседі' if w else '**әрекеттеспейді**'}?"), ce(R.choice(a)), [ce(x) for x in R.sample(b, 3)], L("Amino acids are amphoteric: the group NH₂ reacts with acids, and the group COOH reacts with bases and alcohols.", "Аминокислоты амфотерны: группа NH₂ реагирует с кислотами, а группа COOH с основаниями и спиртами.", "Аминқышқылдар амфотерлі: NH₂ тобы қышқылдармен, COOH тобы негіздермен және спирттермен әрекеттеседі."))
deck("qv_deck", 1, """
Which bond connects amino acids in a protein? | The peptide bond –CO–NH– | The ester bond –COO– ;; The glycosidic bond –O– ;; The ionic bond | It forms from the group COOH of one acid and the group NH₂ of the next one.
Какая связь соединяет аминокислоты в белке? | Пептидная –CO–NH– | Сложноэфирная –COO– ;; Гликозидная –O– ;; Ионная | Она образуется из группы COOH одной кислоты и группы NH₂ другой.
Ақуыздағы аминқышқылдарды қандай байланыс қосады? | Пептидтік –CO–NH– | Күрделі эфирлік –COO– ;; Гликозидтік –O– ;; Иондық | Ол бір қышқылдың COOH тобы мен келесісінің NH₂ тобынан түзіледі.
What is the primary structure of a protein? | The order of amino acids in the chain | The spiral shape of the chain ;; The ball shape of the molecule ;; The union of several chains | The order decides how the chain folds later.
Что такое первичная структура белка? | Последовательность аминокислот в цепи | Закручивание цепи в спираль ;; Свёртывание в глобулу ;; Объединение нескольких цепей | От последовательности зависит, как цепь свернётся дальше.
Ақуыздың бірінші реттік құрылымы деген не? | Тізбектегі аминқышқылдардың реті | Тізбектің спиральға оралуы ;; Шар тәрізді түйілуі ;; Бірнеше тізбектің бірігуі | Тізбектің кейін қалай оралатыны осы ретке байланысты.
Which bonds hold the alpha helix of a protein? | Hydrogen bonds | Ionic bonds only ;; Metallic bonds ;; Peptide bonds between neighbors only | They form between the groups CO and NH of different turns.
Какие связи удерживают альфа-спираль белка? | Водородные | Только ионные ;; Металлические ;; Только пептидные | Они возникают между группами CO и NH разных витков.
Ақуыздың альфа-спиралін қандай байланыстар ұстап тұрады? | Сутектік | Тек иондық ;; Металдық ;; Тек пептидтік | Олар әртүрлі орамдардың CO және NH топтары арасында түзіледі.
What is the denaturation of a protein? | The loss of its natural shape, the chain itself stays | The breaking of all peptide bonds ;; The formation of a new amino acid ;; The dissolving of a protein in water | A boiled egg is an example: heat destroys the folding.
Что такое денатурация белка? | Утрата природной формы, сама цепь сохраняется | Разрыв всех пептидных связей ;; Образование новой аминокислоты ;; Растворение белка в воде | Пример: варёное яйцо. Нагревание разрушает укладку цепи.
Ақуыздың денатурациясы деген не? | Табиғи пішінін жоғалтуы, тізбектің өзі сақталады | Барлық пептидтік байланыстардың үзілуі ;; Жаңа аминқышқылдың түзілуі ;; Ақуыздың суда еруі | Мысалы, пісірілген жұмыртқа. Қыздыру тізбектің оралуын бұзады.
What color does the biuret test give with a protein? | Violet | Yellow ;; Red ;; Green | The reagent is `CuSO4` in an alkaline solution. It reacts with peptide bonds.
Какой цвет даёт белок в биуретовой реакции? | Фиолетовый | Жёлтый ;; Красный ;; Зелёный | Реактив: `CuSO4` в щелочной среде. Он взаимодействует с пептидными связями.
Биурет реакциясында ақуыз қандай түс береді? | Күлгін | Сары ;; Қызыл ;; Жасыл | Реактиві сілтілік ортадағы `CuSO4`. Ол пептидтік байланыстармен әрекеттеседі.
What happens when concentrated nitric acid falls on a protein? | A yellow color appears | A violet color appears ;; Silver is given off ;; A blue solid forms | This is the xanthoprotein reaction. It shows benzene rings in some amino acids.
Что происходит, если на белок подействовать концентрированной азотной кислотой? | Появляется жёлтая окраска | Появляется фиолетовая окраска ;; Выделяется серебро ;; Выпадает голубой осадок | Это ксантопротеиновая реакция. Она показывает бензольные кольца в некоторых аминокислотах.
Ақуызға концентрлі азот қышқылымен әсер етсе, не болады? | Сары түс пайда болады | Күлгін түс пайда болады ;; Күміс бөлінеді ;; Көгілдір тұнба түседі | Бұл ксантопротеин реакциясы. Ол кейбір аминқышқылдардағы бензол сақинасын көрсетеді.
Why can amino acids react with both acids and bases? | They have the groups NH₂ and COOH | They have a benzene ring ;; They dissolve in water ;; They contain carbon | The amino group is basic, and the carboxyl group is acidic.
Почему аминокислоты реагируют и с кислотами, и с основаниями? | В них есть группы NH₂ и COOH | В них есть бензольное кольцо ;; Они растворимы в воде ;; Они содержат углерод | Аминогруппа основная, а карбоксильная группа кислотная.
Аминқышқылдар неге қышқылдармен де, негіздермен де әрекеттеседі? | Оларда NH₂ және COOH топтары бар | Оларда бензол сақинасы бар ;; Олар суда ериді ;; Олардың құрамында көміртек бар | Амин тобы негіздік, ал карбоксил тобы қышқылдық қасиет көрсетеді.
How is aniline made from nitrobenzene? | By reduction with hydrogen | By oxidation with oxygen ;; By hydrolysis ;; By heating with an acid | `C6H5NO2 + 3H2 -> C6H5NH2 + 2H2O`. The reaction was discovered by Nikolai Zinin.
Как из нитробензола получают анилин? | Восстановлением водородом | Окислением кислородом ;; Гидролизом ;; Нагреванием с кислотой | `C6H5NO2 + 3H2 -> C6H5NH2 + 2H2O`. Реакцию открыл Николай Зинин.
Нитробензолдан анилинді қалай алады? | Сутекпен тотықсыздандыру арқылы | Оттекпен тотықтыру арқылы ;; Гидролиз арқылы ;; Қышқылмен қыздыру арқылы | `C6H5NO2 + 3H2 -> C6H5NH2 + 2H2O`. Реакцияны Николай Зинин ашқан.
What is seen when methylamine dissolves in water with phenolphthalein? | The solution turns pink | The solution stays colorless ;; The solution turns yellow ;; A white solid forms | Methylamine takes a hydrogen ion from water, and OH⁻ ions are left.
Что наблюдают, если метиламин растворить в воде с фенолфталеином? | Раствор становится малиновым | Раствор остаётся бесцветным ;; Раствор желтеет ;; Выпадает белый осадок | Метиламин забирает у воды ион водорода, остаются ионы OH⁻.
Метиламинді фенолфталеині бар суда ерітсе, не байқалады? | Ерітінді таңқурай түске боялады | Ерітінді түссіз қалады ;; Ерітінді сарғаяды ;; Ақ тұнба түседі | Метиламин судан сутек ионын алады да, OH⁻ иондары қалады.
Which amino acid is the simplest? | Glycine | Alanine ;; Valine ;; Serine | Its formula is `NH2-CH2-COOH`.
Какая аминокислота самая простая? | Глицин | Аланин ;; Валин ;; Серин | Её формула `NH2-CH2-COOH`.
Ең қарапайым аминқышқыл қайсысы? | Глицин | Аланин ;; Валин ;; Серин | Оның формуласы `NH2-CH2-COOH`.
""")
truth("qv_true", 2, """
+ Proteins are made of amino acid residues.
+ Белки построены из остатков аминокислот.
+ Ақуыздар аминқышқыл қалдықтарынан құралған.
+ The sulfur bridges –S–S– support the third structure of a protein.
+ Дисульфидные мостики –S–S– поддерживают третичную структуру белка.
+ –S–S– дисульфидті көпіршелері ақуыздың үшінші реттік құрылымын ұстап тұрады.
+ Hemoglobin has a quaternary structure of four chains.
+ У гемоглобина четвертичная структура из четырёх цепей.
+ Гемоглобиннің төрт тізбектен тұратын төртінші реттік құрылымы бар.
+ Essential amino acids must come with food.
+ Незаменимые аминокислоты человек получает с пищей.
+ Алмастырылмайтын аминқышқылдарды адам тамақпен алады.
- In the hydrolysis of a protein glucose forms.
- При гидролизе белка образуется глюкоза.
- Ақуыз гидролизденгенде глюкоза түзіледі.
- Denaturation destroys the primary structure of a protein.
- Денатурация разрушает первичную структуру белка.
- Денатурация ақуыздың бірінші реттік құрылымын бұзады.
- Aniline is a stronger base than ammonia.
- Анилин более сильное основание, чем аммиак.
- Анилин аммиактан күшті негіз.
- All amines are acids.
- Все амины являются кислотами.
- Барлық аминдер қышқыл болып табылады.
""")
