"""Economics, part 1: helpers and the topics that AP Microeconomics and AP Macroeconomics share. Five choices, English only."""
import math
from .core import *
from .bio_ap import lines, semi, up, terms1
def dec(v):
    v = F(v); s = f"{float(abs(v)):.{4 if 10000 % v.denominator == 0 else 2}f}".rstrip("0").rstrip(".") if v.denominator > 1 else str(abs(int(v))); return ("−" if v < 0 else "") + s
def usd(v):
    v = F(v); return ("−" if v < 0 else "") + r"\$" + (f"{float(abs(v)):.2f}" if v.denominator > 1 else str(abs(int(v))))
def bn(v): v = F(v); return ("−" if v < 0 else "") + r"\$" + dec(abs(v)) + " billion"
def mn(v): return bn(v).replace("billion", "million")
def pct(v): return dec(v) + "%"
def nice(v, d=100): return (F(v) * d).denominator == 1
def num(R, stem, v, wrong, why, f=dec, neg=False, whole=False, **kw):
    """A numerical question with five choices. `whole`: only whole numbers; `neg`: negative choices are allowed."""
    v = F(v); out = []; d = 1 if whole or v.denominator == 1 and all(F(x).denominator == 1 for x in wrong if x is not None) else 100
    if not nice(v): return None
    if d == 1 and f is not pct and v.denominator > 1: d = 100
    more = [v * k for k in (2, F(1, 2), F(3, 2), F(3, 4), F(5, 4), 3, F(1, 4))]; head = more[:5]; R.shuffle(head)
    for x in [*wrong, *head, *more[5:], *(v + k for k in (1, 2, 3, 4, 5))]:
        if x is None: continue
        x = F(x)
        if x == v or x in out or not nice(x, d) or x < 0 and not neg and v >= 0: continue
        if x == 0 and v == 0: continue
        out.append(x)
        if len(out) == 4: break
    return mc(stem, f(v), [f(x) for x in out], why, **kw) if len({f(x) for x in [v, *out]}) == 5 else None
def deck5(name, level, text):
    """question | right | wrong ;; wrong ;; wrong ;; wrong | explanation"""
    items = [(q, r, semi(w), e) for q, r, w, e in lines(text, 4)]
    for q, r, w, e in items: assert len(w) == 4 and len({r, *w}) == 5, q
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(items)); q, r, w, e = items[i]; return mc(q, r, w, e, key=f"{name}{i}")
def facts5(name, level, about, text):
    """+ true statement, - false statement"""
    ts = [x.strip() for x in text.strip().splitlines() if x.strip()]; tr, fa = [[x[1:].strip() for x in ts if x[0] == c] for c in "+-"]; assert len(tr) + len(fa) == len(ts) and len(tr) > 5 and len(fa) > 5, name
    @tpl(name, level)
    def _(R):
        if R.random() < .35: return mc(f"Which statement about {about} is **false**?", R.choice(fa), R.sample(tr, 4), "The other four statements are true.")
        return mc(f"Which statement about {about} is **true**?", R.choice(tr), R.sample(fa, 4), "Each of the other four statements contains a mistake.")
WD = {1: "increases", -1: "decreases", 0: "does not change"}
def many(p): h = re.split(r" (?:of|to|for|in|with|on|from|by) ", p)[0]; return h[-1] == "s" and h[-2:] != "ss"
WP = {1: "increase", -1: "decrease", 0: "do not change"}
def say(parts, code):
    """Two or three changes in one sentence; 2 means that the direction is unknown."""
    a = [f"{p} {(WP if many(p) else WD)[c]}" if c != 2 else f"the change in {p} cannot be determined" for p, c in zip(parts, code)]; return up(a[0] + ", and " + a[1] if len(a) == 2 else ", ".join(a[:-1]) + ", and " + a[-1] if len(a) > 2 else a[0])
def move(R, stem, parts, code, why, zero=True, **kw):
    """What happens to two or three things: the choices are other combinations of directions."""
    code = tuple(code); n = len(code); pool = [()]
    for _i in range(n): pool = [x + (y,) for x in pool for y in (1, -1)]
    pool = [x for x in pool if x != code]; R.shuffle(pool); odd = 2 if 2 in code else 0
    if n == 2:
        more = [(odd, c) for c in (1, -1)] + [(c, odd) for c in (1, -1)]; more = [x for x in more if x != code]; R.shuffle(more)
        pool = (pool + more)[:4] if odd == 0 else (R.sample(pool, 2) + more[:2])
    return mc(stem, say(parts, code), [say(parts, x) for x in pool[:4]], why, **{"key": stem, **kw})
def graph(x, y, ls, tags, dots=(), xl="Q", yl="P"):
    """A graph with named lines: ls is a list of polylines, tags of (x, y, name)."""
    return dict(x=list(x), y=list(y), l=[[[float(a), float(b)] for a, b in p] for p in ls], t=[[float(a), float(b), s] for a, b, s in tags], xl=xl, yl=yl, **({"d": [[float(a), float(b)] for a, b in dots]} if dots else {}))
def down(t, top=10.5, bot=1.7):
    """A line with x + y = t that stays clear of the axis names, and the place for its name."""
    x = min(9.4, t - bot); return [(max(0, t - top), min(top, t)), (x, t - x)], (x, t - x)
def table(head, rows): return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(str(x) for x in r) + " |" for r in rows)
ONE = {"tons": "ton", "rolls": "roll", "loads": "load", "bags": "bag", "pairs": "pair", "tanks": "tank", "boxes": "box", "barrels": "barrel", "cars": "car", "computers": "computer", "bicycles": "bicycle", "phones": "phone", "toys": "toy"}
def qty(v, u):
    """12 tons of rice, 1 ton of rice"""
    a, _s, b = u.partition(" "); return f"{dec(v)} {ONE.get(a, a) if F(v) == 1 else a}{' ' + b if b else ''}"
def sets5(name, level, text, s_in, s_out, s_of):
    """group : four members or more"""
    gs = [(a, [y.strip() for y in b.split(";")]) for a, b in lines(text, 2, " : ")]; al = [m for _, ms in gs for m in ms]; assert len(set(al)) == len(al) and all(len(ms) > 3 for _, ms in gs), name
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(gs)); g, ms = gs[i]; rest = [(x, h) for j, (h, xs) in enumerate(gs) if j != i for x in xs]; w = R.choice([0, 1, 2] if len(gs) > 4 else [0, 1] if s_out else [0])
        if w == 0: r = R.choice(ms); return mc(s_in.replace("{}", g), up(r), [up(x) for x, _h in R.sample(rest, 4)], f"{up(r)}: {g}.")
        if w == 1: r, h = R.choice(rest); return mc(s_out.replace("{}", g), up(r), [up(x) for x in R.sample(ms, 4)], f"{up(r)}: {h}. All the others: {g}.")
        r = R.choice(ms); return mc(s_of.replace("{}", r), up(g), [up(h) for h, _m in R.sample([x for j, x in enumerate(gs) if j != i], 4)], f"{up(r)}: {g}.", key=f"{name}{r}")
NAMES = ["Aidana", "Marco", "Lin", "Nora", "Samir", "Elena", "Kofi", "Yuna", "Diego", "Priya", "Tomas", "Amina"]
LANDS = ["Arland", "Belmont", "Corvia", "Delmar", "Estova", "Farland", "Gravia", "Helmia", "Istra", "Kelvia"]
PAIRS = [("wheat", "cloth", "tons of wheat", "rolls of cloth"), ("fish", "timber", "tons of fish", "loads of timber"), ("cars", "computers", "cars", "computers"), ("rice", "steel", "tons of rice", "tons of steel"), ("coffee", "shoes", "bags of coffee", "pairs of shoes"), ("corn", "bicycles", "tons of corn", "bicycles"), ("milk", "toys", "tanks of milk", "boxes of toys"), ("olive oil", "phones", "barrels of olive oil", "phones")]

# ======== Scarcity ========
terms1("e11_terms", 1, """
scarcity = the condition in which people want more than the available resources can give
land = natural resources such as soil, forests, and minerals
labor = the physical and mental effort of people in production
physical capital = machines, tools, and buildings that are used to make other goods
human capital = knowledge and skills that make a worker more productive
entrepreneurship = the ability to organize other resources and take the risk of a new business
market economy = a system in which prices and private decisions guide the use of resources
command economy = a system in which the government decides what is made, how, and for whom
productive efficiency = a situation in which more of one good can be made only by giving up some of another
allocative efficiency = a situation in which the mix of goods is the one that society values most
property rights = rules that say who owns a resource and who may use or sell it
incentive = a reward or a cost that changes the decisions of people
""")
sets5("e11_sets", 1, """
land : a deposit of copper ; the water of a river used by a power plant ; a forest that is cut for timber ; the soil of a farm
labor : the work of a nurse ; the hours that a taxi driver spends at the wheel ; the effort of a bricklayer ; the work of a programmer
physical capital : an oven in a bakery ; a delivery truck of a shop ; a factory building ; a sewing machine in a workshop
entrepreneurship : a founder who takes the risk of opening a new bakery ; a person who organizes workers and machines into a new company ; an inventor who starts a firm to sell a new product ; a cook who borrows money and builds up a chain of cafes
a financial asset, which is not a factor of production : a share of stock ; money in a bank account ; a government bond ; a banknote in a wallet
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "How do economists classify this: {}?")
deck5("e11_deck", 1, """
Why does every society have to make economic choices? | Its resources are limited, and its wants are not | Money is printed in limited amounts ;; Prices change too often ;; The government owns most resources ;; Some goods are produced abroad | Scarcity is the gap between limited resources and unlimited wants, and it forces choice.
Which good is scarce in the economic sense? | Any good for which people have to give up something else | Only a good that is sold out in shops ;; Only a good that is expensive ;; Only a good that comes from abroad ;; Only a good that cannot be produced again | A good is scarce if getting more of it has an opportunity cost, even when shops are full of it.
Which of these is **not** one of the three basic questions of every economic system? | How much money should be printed? | What goods should be produced? ;; How should goods be produced? ;; Who will get the goods? ;; For whom should goods be produced? | The three basic questions are what, how, and for whom to produce.
In a market economy, what mainly decides which goods are produced? | The choices of buyers and sellers, which act through prices | The plans of a central office ;; The traditions of past generations ;; The number of banks ;; The size of the army | Prices carry information and give people a reason to produce what others want.
What is the main task of prices in a market economy? | To show how scarce goods are and to guide resources to their use | To make all incomes equal ;; To keep the profits of firms at zero ;; To let the government collect taxes ;; To keep imports low | A higher price tells producers to make more and buyers to use less.
Which of these is an investment in physical capital? | A bakery buys a new oven | A family buys shares of a bakery ;; A baker takes a course in pastry ;; A bakery puts money in a bank ;; A bakery hires another seller | Economists call a purchase of new equipment investment. Shares and deposits are financial assets.
Which of these is an investment in human capital? | A mechanic takes a course on electric motors | A garage buys a new lift ;; A garage borrows money from a bank ;; A mechanic buys a government bond ;; A garage opens another building | Human capital is knowledge and skill.
Why do strong property rights help an economy to grow? | People invest more when they can keep the results | They make all resources free ;; They remove scarcity ;; They let the government set all prices ;; They keep wages the same for everybody | A farmer plants trees only if the harvest will belong to the farmer.
A country has become rich. What can be said about scarcity there? | It still exists, because wants are still greater than resources | It has disappeared ;; It exists only for poor families ;; It exists only for imported goods ;; It will disappear when incomes double again | Scarcity does not depend on how rich a country is: time and resources still have other uses.
Which of these statements is positive and not normative? | A higher tax on sugar lowers the quantity of soda that is sold | The tax on sugar should be higher ;; The government ought to forbid soda ;; It is unfair that soda is so cheap ;; Healthy food must be free for children | A positive statement says what is, and it can be tested with data. A normative one says what should be.
""")
facts5("e11_facts", 1, "scarcity and resources", """
+ Scarcity exists in rich countries as well as in poor ones
+ Time is a scarce resource for every person
+ A choice to produce more of one good means less of some other good, if all resources are in use
+ Physical capital is itself produced by people
+ A mixed economy uses both markets and decisions of the government
+ In a command economy the government decides how resources are used
+ Training of workers is an investment in human capital
+ A price that rises gives producers a reason to make more
- Scarcity exists only when shops have run out of goods
- Shares of stock are physical capital
- Better technology can remove scarcity completely
- In a market economy a central office decides what will be produced
- Money is one of the four factors of production
- A country with full employment does not have to make choices
- Entrepreneurship means the work of any person who gets a wage
- Natural resources are called physical capital
""")
def line2(R):
    k = R.choice([4, 5, 6, 8]); a, b = R.sample([2, 3, 4, 5, 6, 8, 10, 12, 15, 20], 2); return k, a, b, R.choice(PAIRS)
@tpl("e11_point", 2)
def _(R):
    k, a, b, (x, y, ux, uy) = line2(R); on = [(a * i, b * (k - i)) for i in range(1, k)]; i, j = R.sample(range(1, k), 2)
    ins = [(a * p, b * q) for p in range(1, k) for q in range(1, k) if p + q < k]; out = [(a * p, b * q) for p in range(1, k) for q in range(1, k) if p + q > k]
    w = R.choice(["efficient", "attainable but inefficient", "unattainable"]); A, B, C = {"efficient": (on, ins, out), "attainable but inefficient": (ins, on, out), "unattainable": (out, on, ins)}[w]
    if len(B) < 2 or len(C) < 2: return None
    f = lambda p: f"{qty(p[0], ux)} and {qty(p[1], uy)}"; r = R.choice(A); land = R.choice(LANDS)
    use = F(r[0], a * k) + F(r[1], b * k)
    return mc(f"If {land} uses all its resources for one good, it can make {a * k} {ux} or {b * k} {uy} a year. Its production possibilities curve is a straight line. Which combination is {w}?", f(r), [f(p) for p in R.sample(B, 2) + R.sample(C, 2)], f"{r[0]} {ux} take {dec(F(r[0], a * k) * 100) if nice(F(r[0], a * k) * 100) else 'about ' + str(round(r[0] / (a * k) * 100))}% of the resources, and {r[1]} {uy} take {dec(F(r[1], b * k) * 100) if nice(F(r[1], b * k) * 100) else 'about ' + str(round(r[1] / (b * k) * 100))}%. Together this is {'exactly' if use == 1 else 'less than' if use < 1 else 'more than'} 100%.")
@tpl("e11_curve", 1)
def _(R):
    m = R.choice([8, 10, 12]); n = R.choice([6, 8, 10]); c = lambda x: n * (1 - (x / m) ** 2) ** .5; arc = [(round(m * math.sin(math.pi * i / 60), 2), round(n * math.cos(math.pi * i / 60), 2)) for i in range(31)]
    on = R.sample([.2, .45, .65, .85], 3); ps = [("on", m * t, c(m * t)) for t in on]; t = R.choice([.25, .35, .45]); ps.append(("in", m * t, c(m * t) * .5)); ps.append(("out", m * R.choice([.72, .78]), c(m * .5) * R.choice([1.02, 1.08])))
    if ps[-1][2] < c(ps[-1][1]) + .8: return None
    R.shuffle(ps); ab = "ABCDE"; x, y, _u, _v = R.choice(PAIRS); land = R.choice(LANDS); w = R.choice(["in", "out"]); i = [p[0] for p in ps].index(w)
    q = {"in": ["At which point are some resources of {} not used, or used badly?", "Which point shows that many workers of {} have no job?"], "out": ["Which point can {} not reach with its present resources and technology?", "Which point will become possible for {} only after economic growth?"]}[w]
    return fixed(f"The graph shows the production possibilities curve of {land} for {x} and {y}. " + R.choice(q).format(land), [f"Point {z}" for z in ab], i, f"Point {ab[i]} lies {'inside the curve: more of both goods could be made' if w == 'in' else 'outside the curve, so the present resources are not enough for it'}.",
        g=graph((0, m + 2), (0, n + 2), [arc], [(p[1], round(p[2], 2), ab[k]) for k, p in enumerate(ps)], [(p[1], round(p[2], 2)) for p in ps], xl=x, yl=y))
PP = ["The whole curve shifts outward", "The whole curve shifts inward", "The economy moves from a point inside the curve toward the curve", "The economy moves along the curve", "The curve rotates outward: only the largest possible output of one good grows"]
PPE = [(0, "many skilled workers move to {} from abroad"), (0, "workers in all industries of {} get better training"), (0, "a new source of energy makes all industries of {} more productive"), (0, "firms in all industries of {} install more machines"), (0, "{} discovers large deposits of minerals that all its industries use"),
       (1, "an earthquake destroys many factories and farms in {}"), (1, "a war destroys roads and power plants in {}"), (1, "many skilled workers leave {} for other countries"), (1, "a long drought and a loss of machines hurt all industries of {}"),
       (2, "a recession in {} ends, and unemployed workers find jobs"), (2, "factories in {} that stood idle start to work again"), (2, "firms in {} stop wasting materials that were already available to them"),
       (3, "{} has full employment and moves workers from farms to factories"), (3, "{} uses all its resources efficiently and decides to make more machines and fewer consumer goods"), (3, "during a war {}, which has full employment, makes more tanks and less butter"),
       (4, "a new kind of seed raises the harvests of wheat in {}, while nothing changes in the making of cloth, the other good on its curve"), (4, "a new robot helps to build cars in {}, while nothing changes in the making of bread, the other good on its curve")]
@tpl("e11_shift", 2)
def _(R):
    i = R.randrange(len(PPE)); c, s = PPE[i]; land = R.choice(LANDS); e = ["More or better resources, or better technology, move the curve itself outward.", "The economy has lost resources, so less of both goods can be made.", "The resources existed before but were not used, so the curve itself stays where it is.", "All resources were already in use. Only the mix of goods changes, and there is an opportunity cost.", "The change helps only one industry, so the end of the curve on the axis of the other good stays in place."][c]
    return mc(f"Which change on the production possibilities graph shows this event: {s.format(land)}?", PP[c], [x for j, x in enumerate(PP) if j != c], e, key=f"e11s{i}{land}")
facts5("e11_sys", 2, "economic systems and efficiency", """
+ In a market economy most resources belong to private owners
+ A point on the production possibilities curve is productively efficient
+ In a market economy profit shows firms which goods people want more of
+ Most real economies are mixed
+ An efficient mix of goods can still be seen by many people as unfair
+ In a command economy prices often do not show how scarce goods are
+ A country can be productively efficient and still make the wrong mix of goods for its people
- Any point inside the production possibilities curve is efficient
- In a command economy firms choose freely what to make
- A market economy has no role at all for private property
- Efficiency means that all people have equal incomes
- A mixed economy is an economy that makes at least two goods
- A point outside the production possibilities curve shows unemployment
- Shortages of goods are impossible in a command economy
""")

# ======== Opportunity cost and comparative advantage ========
ACT3 = [("work an extra shift", "go to a concert", "study for a test"), ("repair the roof", "paint the fence", "help a neighbor for pay"), ("teach a lesson", "write an article", "rest at home"), ("drive a taxi", "play football", "clean the house"), ("sell lemonade", "swim in the lake", "read a novel"), ("bake a cake", "visit a museum", "walk a dog for pay")]
@tpl("e12_next", 1)
def _(R):
    a = R.choice(ACT3); v = R.sample(range(10, 95, 5), 3); n = R.choice(NAMES); i = max(range(3), key=lambda j: v[j]); rest = sorted(v[j] for j in range(3) if j != i)
    return num(R, f"{n} has one free evening and can do only one thing. The value of each, after all expenses, is: {a[0]}, {usd(v[0])}; {a[1]}, {usd(v[1])}; {a[2]}, {usd(v[2])}. {n} makes the best choice. What is the opportunity cost of it?", rest[1], [rest[0], sum(rest), v[i], v[i] - rest[1], sum(v)], f"The best choice is to {a[i]}. The opportunity cost is the value of the next best option only, which is {usd(rest[1])}, and not the sum of all the others.", usd)
@tpl("e12_cash", 2)
def _(R):
    h, w, t = R.randint(2, 6), R.randint(8, 25), R.randint(6, 40); n = R.choice(NAMES); what = R.choice(["go to a football match", "go to a concert", "visit an amusement park", "go on a boat trip", "see a play"])
    return num(R, f"To {what}, {n} pays {usd(t)} for a ticket and takes {h} hours off from a job that pays {usd(w)} an hour. What is the full opportunity cost of this choice?", t + h * w, [t, h * w, h * w - t, t + w, h * (t + w)], f"The ticket costs {usd(t)}, and the lost wages are {h} × {usd(w)} = {usd(h * w)}. Together: {usd(t + h * w)}.", usd)
@tpl("e12_college", 2)
def _(R):
    t, b, w, f = R.randrange(8, 30) * 1000, R.randrange(6, 15) * 100, R.randrange(18, 40) * 1000, R.randrange(4, 9) * 1000; n = R.choice(NAMES)
    return num(R, f"{n} leaves a job that pays {usd(w)} a year to study at a university. A year of study costs {usd(t)} for tuition and {usd(b)} for books. Food costs {usd(f)} a year, and it would cost the same without the university. What is the opportunity cost of a year of study?", t + b + w, [t + b, t + b + w + f, t + b + f, w, w + f], f"Count what is given up only because of the study: tuition, books, and the lost pay: {usd(t)} + {usd(b)} + {usd(w)} = {usd(t + b + w)}. Food is paid for in both cases.", usd)
@tpl("e12_line", 1)
def _(R):
    a, b = R.choice([(60, 30), (80, 20), (100, 50), (90, 30), (120, 40), (40, 20), (200, 50), (150, 30), (120, 30), (96, 24), (75, 25), (60, 12), (140, 20), (160, 80)]); x, y, ux, uy = R.choice(PAIRS); land = R.choice(LANDS)
    if R.random() < .5: a, b = b, a
    ask = R.random() < .5; v = F(a, b) if ask else F(b, a)
    o = lambda z: qty(z, ux if ask else uy) if nice(z) else None
    if not nice(v): return None
    return num(R, f"With all its resources {land} can make {a} {ux} or {b} {uy}, and the cost of each good in terms of the other is constant. What is the opportunity cost of one unit of {y if ask else x}?", v, [1 / v if nice(1 / v) else None, a if ask else b, v + 1, v * 2, v / 2, F(a - b if a > b else b - a)], f"Giving up all {a if ask else b} {ux if ask else uy} brings {b if ask else a} {uy if ask else ux}, so one unit costs {a if ask else b} : {b if ask else a} = {o(v)}.", lambda z: qty(z, ux if ask else uy))
def bowed(R):
    """A table of a production possibilities curve with increasing opportunity cost."""
    st = R.choice([5, 10, 20]); d = sorted(R.sample(range(2, 30), 5)); ys = [sum(d[i:]) for i in range(6)]; return [st * i for i in range(6)], ys, st
@tpl("e12_table", 2)
def _(R):
    xs, ys, st = bowed(R); x, y, ux, uy = R.choice(PAIRS); i = R.randrange(5); ab = "ABCDEF"; per = R.random() < .5; land = R.choice(LANDS); t = table(["point", x, y], [(ab[j], xs[j], ys[j]) for j in range(6)]); d = ys[i] - ys[i + 1]
    if per:
        v = F(d, st)
        return num(R, f"The table shows points on the production possibilities curve of {land}.\n\n{t}\n\n{land} moves from point {ab[i]} to point {ab[i + 1]}. What is the opportunity cost of **each** additional unit of {x}?", v, [d, F(ys[i + 1], xs[i + 1]), st, F(st, d) if nice(F(st, d)) else None, v * 2], f"{d} {uy} are given up for {st} more {ux}: {d} : {st} = {qty(v, uy)} for each unit.", lambda z: qty(z, uy))
    return num(R, f"The table shows points on the production possibilities curve of {land}.\n\n{t}\n\nWhat is the opportunity cost of moving from point {ab[i]} to point {ab[i + 1]}?", d, [st, ys[i], ys[i + 1], xs[i + 1], ys[0] - ys[i + 1]], f"The output of {y} falls from {ys[i]} to {ys[i + 1]}, so {d} {uy} are given up.", lambda z: qty(z, uy), whole=True)
@tpl("e12_shape", 2)
def _(R):
    k = R.choice([0, 1, 2]); x, y, ux, uy = R.choice(PAIRS); st = R.choice([5, 10, 20]); d = sorted(R.sample(range(2, 30), 4))
    if k == 1: d = [R.randint(3, 20)] * 4
    if k == 2: d = d[::-1]
    ys = [sum(d[i:]) for i in range(5)]; A = ["It is bowed outward, because the opportunity cost of {} increases", "It is a straight line, because the opportunity cost of {} is constant", "It is bowed inward, because the opportunity cost of {} decreases", "It is a straight line, because the opportunity cost of {} increases", "It is bowed outward, because the opportunity cost of {} is constant"]
    return mc(f"A country can make these combinations of goods when it uses all its resources.\n\n{table([x, y], [(st * i, ys[i]) for i in range(5)])}\n\nWhat is the shape of its production possibilities curve?", A[k].format(x), [a.format(x) for j, a in enumerate(A) if j != k], f"Each {st} more {ux} cost {', '.join(map(str, d))} {uy}. {['The cost grows: resources are not equally good for both goods.', 'The cost is the same each time: resources are equally good for both goods.', 'The cost falls.'][k]}")
def two(R):
    """Outputs of two producers with a clear comparative advantage: P in x, Q in y."""
    for _i in range(200):
        a, b, c, d = [R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 36, 40]) for _j in range(4)]
        if F(b, a) < F(d, c) and nice(F(b, a)) and nice(F(d, c)) and nice(F(a, b)) and nice(F(c, d)) and (a, b) != (c, d): return a, b, c, d   # cost of x in y: b/a for P, d/c for Q
WHO2 = lambda R: R.sample(LANDS, 2) if R.random() < .6 else R.sample(NAMES, 2)
@tpl("e12_ca_out", 2)
def _(R):
    a, b, c, d = two(R); x, y, ux, uy = R.choice(PAIRS); p, q = WHO2(R); sw = R.random() < .5; rows = [(p, a, b), (q, c, d)]
    if sw: rows = rows[::-1]
    S = lambda m, n: f"{m} has a comparative advantage in {x}, and {n} has one in {y}"
    return mc(f"The table shows how much each producer can make in one day.\n\n{table(['', x, y], rows)}\n\nWhich statement is correct?", S(p, q), [S(q, p), f"{p} has a comparative advantage in both goods", f"{q} has a comparative advantage in both goods", "Nobody has a comparative advantage, so trade brings no gain"], f"One unit of {x} costs {p} {qty(F(b, a), uy)} and costs {q} {dec(F(d, c))}. {p} gives up less for {x}, so {q} gives up less for {y}. Nobody can have a comparative advantage in both goods.")
@tpl("e12_ca_in", 3)
def _(R):
    a, b, c, d = two(R); x, y, ux, uy = R.choice(PAIRS); p, q = WHO2(R)   # hours: x takes b, y takes a for P, so x costs b/a of y
    rows = [(p, b, a), (q, d, c)]
    if R.random() < .5: rows = rows[::-1]
    if b == d or a == c: return None
    ax, ay = (p if b < d else q), (p if a < c else q)
    good = f"{p} has a comparative advantage in {x}"; w = [f"{q} has a comparative advantage in {x}", f"{p} has a comparative advantage in {y}", f"{p if ax == q else q} has an absolute advantage in {x}", f"{p if ay == q else q} has an absolute advantage in {y}"]
    return mc(f"The table shows how many hours each producer needs for **one unit** of each good.\n\n{table(['', x, y], rows)}\n\nWhich statement is correct?", good, w, f"The table gives hours, so fewer is better. In {b} hours {p} could make {qty(F(b, a), uy)} in place of one unit of {x}. For {q} this cost is {d} : {c} = {dec(F(d, c))}. {p} has the lower cost of {x}.")
@tpl("e12_oc", 2)
def _(R):
    a, b, c, d = two(R); x, y, ux, uy = R.choice(PAIRS); p, q = WHO2(R); who, m, n = R.choice([(p, a, b), (q, c, d)]); ask = R.random() < .5; v = F(n, m) if ask else F(m, n)
    return num(R, f"The table shows how much each producer can make in one day.\n\n{table(['', x, y], [(p, a, b), (q, c, d)])}\n\nWhat is the opportunity cost of one unit of {x if ask else y} for {who}?", v, [1 / v, (F(d, c) if who == p else F(b, a)) if ask else (F(c, d) if who == p else F(a, b)), n if ask else m, F(a, c) if nice(F(a, c)) else None, v + 1], f"In a day {who} makes {m} {ux} or {n} {uy}. One unit of {x if ask else y} costs {n if ask else m} : {m if ask else n} = {qty(v, uy if ask else ux)}.", lambda z: qty(z, uy if ask else ux))
@tpl("e12_terms", 3)
def _(R):
    a, b, c, d = two(R); x, y, ux, uy = R.choice(PAIRS); p, q = WHO2(R); lo, hi = F(b, a), F(d, c)
    mid = [z for z in (F(k, 4) for k in range(1, 60)) if lo < z < hi]; out = [z for z in (F(k, 4) for k in range(1, 80)) if z < lo or hi < z < hi * 3 + 2]
    if not mid or len(out) < 4: return None
    r = R.choice(mid); low = [z for z in out if z < lo]; high = [z for z in out if z > hi]; w = (R.sample(low, min(2, len(low))) + R.sample(high, min(4, len(high))))[:4]
    if len(w) < 4: return None
    return mc(f"The table shows how much each producer can make in one day.\n\n{table(['', x, y], [(p, a, b), (q, c, d)])}\n\nEach specializes in the good of its comparative advantage. At which price of one unit of {x} do **both** of them gain from trade?", qty(r, uy), [qty(z, uy) for z in w], f"One unit of {x} costs {p} {qty(lo, uy)} and costs {q} {dec(hi)}. Both gain only if the price lies between these two numbers.")
@tpl("e12_gain", 3)
def _(R):
    a, b, c, d = [2 * z for z in two(R)]; x, y, ux, uy = R.choice(PAIRS); p, q = WHO2(R); gx, gy = a - (a + c) // 2, d - (b + d) // 2
    if gx <= 0 or gy <= 0: return None
    ask = R.random() < .5; g, tot, old, good, u = (gx, a, (a + c) // 2, x, ux) if ask else (gy, d, (b + d) // 2, y, uy)
    return num(R, f"The table shows the largest yearly output of each producer if it makes only one of the goods. The costs are constant.\n\n{table(['', x, y], [(p, a, b), (q, c, d)])}\n\nAt first each of them uses half of its resources for each good. Then {p} makes only {x}, and {q} makes only {y}. By how much does the total output of {good} grow?", g, [tot, old, abs(a - c) if ask else abs(d - b), gy if ask else gx, tot + old], f"Before: {(a if ask else b)} : 2 + {(c if ask else d)} : 2 = {old} {u}. After: {tot}. The gain is {g}.", lambda z: qty(z, u), whole=True)
deck5("e12_deck", 2, """
What is the opportunity cost of a choice? | The value of the next best option that is given up | The sum of the values of all other options ;; The money that is paid and nothing else ;; The price of the chosen option a year ago ;; The time that the decision takes | Only one of the other options could have been chosen, so only the best of them counts.
A city owns an empty lot and builds a park on it. Is the land free for the city? | No, its cost is the best other use of the lot | Yes, because the city already owns it ;; Yes, because the city pays no rent ;; No, its cost is the price that was paid for it long ago ;; Yes, because parks are free for visitors | The lot could have been sold or used for a school. That is the opportunity cost.
Why is the production possibilities curve usually bowed outward? | Resources are not equally good for making all goods | Prices of all goods rise over time ;; The population grows ;; People want more of both goods ;; Money loses its value | The first workers that leave farms are poor farmers, and the last are the best ones, so the cost grows.
Producer A can make more of every good per hour than producer B. Can both gain from trade? | Yes, if their opportunity costs differ | No, because A is better at everything ;; Only if B gets help from the government ;; Only if both make the same good ;; No, because B has nothing to sell | Gains come from comparative advantage and not from absolute advantage.
What gives a producer a comparative advantage in a good? | A lower opportunity cost of this good | A larger number of workers ;; A higher price of this good ;; A larger output of this good per day in all cases ;; A longer history of making it | Comparative advantage compares what each producer gives up.
When does trade between two countries bring **no** gain? | When their opportunity costs are the same | When one of them is larger ;; When one of them has an absolute advantage in both goods ;; When their wages differ ;; When they speak different languages | With equal opportunity costs each can make the other good itself on the same terms.
How can trade change what a country consumes? | It can consume a combination outside its production possibilities curve | It always consumes less of both goods ;; It can consume only what it produces ;; It has to consume on its curve ;; It stops consuming the good that it exports | Specialization and trade give a country more than it could make alone.
What does it mean to have an absolute advantage in a good? | To make more of it with the same resources | To have the lower opportunity cost of it ;; To be the only producer of it ;; To sell it at the highest price ;; To export it | Absolute advantage is about productivity, and comparative advantage is about opportunity cost.
You have a voucher for one free meal, and it can be used in only one of three cafes. What is the opportunity cost of a meal in the first cafe? | The value of the meal in the better of the other two cafes | Zero, because the meal is free ;; The values of both other meals together ;; The price on the menu of the first cafe ;; The cost of the meal for the first cafe | The voucher can be used once, so the next best meal is given up.
""")
facts5("e12_facts", 2, "opportunity cost and trade", """
+ Opportunity cost includes things that have no price in money, such as time
+ A country can import a good even if it can make this good with fewer resources than others do
+ Each of two producers with different opportunity costs has a comparative advantage in something
+ On a straight production possibilities curve the opportunity cost is constant
+ Specialization by comparative advantage raises total output
+ A lower opportunity cost of one good means a higher opportunity cost of the other
+ The terms of trade must lie between the opportunity costs of the two sides
- A producer can have a comparative advantage in both of two goods
- Trade always makes one side richer and the other side poorer
- The opportunity cost of a good is always equal to its price in a shop
- An absolute advantage in a good means a comparative advantage in it
- A choice that costs no money has no opportunity cost
- A country should never import what it is able to produce
- The slope of the production possibilities curve shows prices of stocks
""")

# ======== Supply and demand ========
# good, buyers, substitute, complement, input
MK = [("coffee", "tea", "coffee machines", "the wage of coffee pickers"), ("electric bicycles", "electric scooters", "bicycle helmets", "the price of batteries"), ("home printers", "the services of print shops", "ink cartridges", "the price of plastic"), ("strawberries", "raspberries", "whipped cream", "the wage of farm workers"), ("gasoline-powered cars", "electric cars", "gasoline", "the price of steel"), ("tennis rackets", "badminton rackets", "tennis balls", "the price of carbon fiber"), ("game consoles", "gaming computers", "console games", "the price of computer chips"), ("peanut butter", "almond butter", "jelly", "the price of peanuts"), ("movie tickets", "streaming services", "popcorn at the theater", "the rent for movie theaters"), ("hot dogs", "hamburgers", "hot dog buns", "the price of sausage meat")]
def ev(R, g, kinds="SD"):
    """An event in the market: text, which curve, direction, reason."""
    good, sub, com, inp = g; E = []
    if "D" in kinds: E += [(f"the price of {sub} rises", "D", 1, f"{sub} and {good} are substitutes, so some buyers switch to {good}"), (f"the price of {sub} falls", "D", -1, f"{sub} and {good} are substitutes, so some buyers leave {good}"), (f"the price of {com} rises", "D", -1, f"{com} and {good} are used together, so fewer people want {good}"), (f"the price of {com} falls", "D", 1, f"{com} and {good} are used together, so more people want {good}"),
        (f"the incomes of buyers rise, and {good} are a normal good" if good[-1] == "s" else f"the incomes of buyers rise, and {good} is a normal good", "D", 1, "people buy more of a normal good when they are richer"), (f"the incomes of buyers fall, and {good} are a normal good" if good[-1] == "s" else f"the incomes of buyers fall, and {good} is a normal good", "D", -1, "people buy less of a normal good when they are poorer"),
        (f"a fashion makes {good} much more popular", "D", 1, "tastes change in favor of the good"), (f"the number of people who buy {good} grows", "D", 1, "there are more buyers"), (f"buyers begin to expect a much higher price of {good} next month", "D", 1, "people want to buy now, before the price goes up"), (f"buyers lose interest in {good}", "D", -1, "tastes turn against the good")]
    if "S" in kinds: E += [(f"{inp} rises", "S", -1, "production costs more"), (f"{inp} falls", "S", 1, "production costs less"), (f"a new technology makes it cheaper to supply {good}", "S", 1, "costs fall"), (f"the government begins to pay sellers a subsidy for each unit of {good}", "S", 1, "a subsidy works like lower costs"), (f"the government puts a tax on sellers for each unit of {good}", "S", -1, "a tax works like higher costs"), (f"many new firms begin to sell {good}", "S", 1, "there are more sellers"), (f"many sellers of {good} go out of business", "S", -1, "there are fewer sellers")]
    return R.choice(E)
def res(c, d): return (d, d) if c == "D" else (-d, d)
CU = {("D", 1): "Demand increases", ("D", -1): "Demand decreases", ("S", 1): "Supply increases", ("S", -1): "Supply decreases"}
@tpl("ed_one", 1)
def _(R):
    g = R.choice(MK); t, c, d, why = ev(R, g); r = res(c, d)
    return move(R, f"In the market for {g[0]} {t}. What happens to the equilibrium price and quantity of {g[0]}?", ["price", "quantity"], r, f"{CU[c, d]}: {why}. So the price {'rises' if r[0] > 0 else 'falls'}, and the quantity {'rises' if r[1] > 0 else 'falls'}.")
@tpl("ed_curve", 1)
def _(R):
    g = R.choice(MK); t, c, d, why = ev(R, g); S = ["The demand curve shifts to the right", "The demand curve shifts to the left", "The supply curve shifts to the right", "The supply curve shifts to the left"]; i = {("D", 1): 0, ("D", -1): 1, ("S", 1): 2, ("S", -1): 3}[c, d]
    return mc(f"How does this event first affect the market for {g[0]}: {t}?", S[i], [x for j, x in enumerate(S) if j != i] + ["Both curves shift to the right"], f"{up(why)}. This changes {'the decisions of buyers' if c == 'D' else 'the decisions of sellers'}, so the {'demand' if c == 'D' else 'supply'} curve shifts.")
@tpl("ed_two", 3)
def _(R):
    g = R.choice(MK); a, b = ev(R, g, "D"), ev(R, g, "S"); d, s = a[2], b[2]; x, y = (a, b) if R.random() < .5 else (b, a)
    r = (d, 2) if d != s else (2, d)
    return move(R, f"Two things happen in the market for {g[0]} at the same time: {x[0]}, and {y[0]}. What happens to the equilibrium price and quantity?", ["price", "quantity"], r, f"{CU['D', d]}, and {CU['S', s].lower()}. {'Both changes push the price ' + ('up' if d > 0 else 'down') + ', but they push the quantity in opposite directions' if d != s else 'Both changes push the quantity ' + ('up' if d > 0 else 'down') + ', but they push the price in opposite directions'}, so its change depends on which shift is larger.")
@tpl("ed_cause", 2)
def _(R):
    g = R.choice(MK); pool, seen = [], set()
    for _i in range(80):
        e = ev(R, g)
        if e[0] not in seen: seen.add(e[0]); pool.append(e)
    r = R.choice([(1, 1), (-1, -1), (1, -1), (-1, 1)]); good = [e for e in pool if res(e[1], e[2]) == r]; bad = [e for e in pool if res(e[1], e[2]) != r]
    if not good or len(bad) < 4: return None
    a = R.choice(good); w = lambda v, x, y: x if v > 0 else y
    return mc(f"The price of {g[0]} {w(r[0], 'rose', 'fell')}, and the quantity sold {w(r[1], 'rose', 'fell')}. Which event alone can explain both changes?", up(a[0]), [up(e[0]) for e in R.sample(bad, 4)], f"The price and the quantity moved in {'the same direction, so demand' if r[0] == r[1] else 'opposite directions, so supply'} changed. {CU[a[1], a[2]]}: {a[3]}.")
@tpl("ed_eq", 2)
def _(R):
    b, d = R.randint(1, 5), R.randint(1, 5); p = R.randint(3, 20); c = R.randint(-10, 30); q = c + d * p; a = q + b * p
    if q < 5: return None
    sg = f"{d if d > 1 else ''}P" + (f" + {c}" if c > 0 else f" − {-c}" if c < 0 else ""); ask = R.random() < .5
    return num(R, f"In a market the quantity demanded is $Q_D = {a} - {b if b > 1 else ''}P$, and the quantity supplied is $Q_S = {sg.replace('−', '-')}$. What is the equilibrium {'price' if ask else 'quantity'}?", p if ask else q, [q if ask else p, F(a, b + d) if c and nice(F(a, b + d)) else None, a - b if not ask else F(a, b), (p + d, q + b)[not ask], (p - 1, q - d)[not ask]], f"At equilibrium ${a} - {b if b > 1 else ''}P = {sg.replace('−', '-')}$, so $P = {p}$ and $Q = {a} - {b} \\cdot {p} = {q}$.", (lambda z: usd(z)) if ask else dec)
@tpl("ed_gap", 1)
def _(R):
    st = R.choice([5, 10, 20]); b, d = R.randint(1, 4) * st, R.randint(1, 4) * st; k = R.choice([1, 2]); q = R.randrange(6, 15) * 20; i0 = R.randint(1, 3); ps = [k * (j + 2) for j in range(5)]; D = [q - b * (j - i0) for j in range(5)]; S = [q + d * (j - i0) for j in range(5)]
    if min(D + S) <= 0: return None
    j = R.choice([j for j in range(5) if j != i0]); gap = abs(D[j] - S[j]); short = D[j] > S[j]; f = lambda v, s: f"A {'shortage' if s else 'surplus'} of {v} units"
    return mc(f"{table(['price', 'quantity demanded', 'quantity supplied'], [(usd(p), x, y) for p, x, y in zip(ps, D, S)])}\n\nWhat is there in this market at a price of {usd(ps[j])}?", f(gap, short), [f(gap, not short), f(max(D[j], S[j]), short), f(min(D[j], S[j]), not short), "Equilibrium: no shortage and no surplus"], f"At {usd(ps[j])} buyers want {D[j]} units, and sellers offer {S[j]}. The difference is {gap}, and the price will {'rise' if short else 'fall'} toward {usd(ps[i0])}.")
deck5("ed_deck", 2, """
The price of apples falls, and people buy more apples. How is this shown on the graph? | As a movement along the demand curve for apples | As a shift of the demand curve to the right ;; As a shift of the demand curve to the left ;; As a shift of the supply curve to the left ;; As a movement of both curves to the left | A change in the good's own price changes the quantity demanded and not demand.
What does the law of demand say? | When the price of a good rises, the quantity demanded falls, other things equal | When demand rises, the price falls ;; When the price of a good rises, demand for it rises ;; People buy only what they need ;; When incomes rise, people buy less | The law connects the price and the quantity demanded while all else stays the same.
Instant noodles are an inferior good. What happens to demand for them when incomes rise? | It decreases | It increases ;; It does not change, and only the quantity demanded does ;; It becomes vertical ;; It first increases and then stays the same | For an inferior good income and demand move in opposite directions.
The price in a market is above equilibrium. What happens next? | A surplus appears, and the price tends to fall | A shortage appears, and the price tends to rise ;; A surplus appears, and the price tends to rise ;; A shortage appears, and the price tends to fall ;; Demand shifts to the right until the price is right | At a high price sellers offer more than buyers want, so they have to cut the price.
Which event changes the **quantity supplied** of bread but not the supply of it? | A change in the price of bread | A change in the price of flour ;; A new tax on bakers ;; A change in the number of bakeries ;; A new kind of oven | Only the good's own price moves the market along the supply curve.
Farmers can grow either corn or soybeans on their land. The price of soybeans rises. What happens in the market for corn? | The supply of corn decreases, and its price rises | The supply of corn increases, and its price falls ;; The demand for corn decreases, and its price falls ;; The quantity of corn supplied rises along the curve ;; Nothing changes | Some farmers switch their land to soybeans, so less corn is offered at each price.
Why does the substitution effect make the demand curve slope downward? | When the price rises, people turn to other goods that are now relatively cheaper | When the price rises, people become richer ;; When the price rises, sellers offer less ;; When the price falls, costs of firms fall ;; When the price falls, fewer people want the good | The good becomes more expensive compared with others.
What is the income effect of a lower price? | The same income can buy more, so people can afford a larger quantity | Firms earn a higher income from each unit ;; Wages in the industry rise ;; People save all the money that they do not spend ;; The government collects more taxes on income | A lower price raises the purchasing power of a given income.
Both the price and the quantity of a good have risen. What is certain? | Demand has increased | Supply has increased ;; Supply has decreased ;; Demand has decreased ;; The law of demand does not hold | A shift of supply alone moves the price and the quantity in opposite directions, so demand must have grown.
Sellers expect a much higher price of oil next month. What happens today? | The supply of oil decreases, and the price rises | The supply of oil increases, and the price falls ;; The demand for oil decreases ;; The quantity of oil does not change, because the future does not matter ;; The demand curve becomes flat | Sellers hold oil back in order to sell it later at a better price.
""")
@tpl("ed_graph", 2)
def _(R):
    a, b, c, d = R.choice([(10, 1, 2, 1), (12, 1, 2, 1), (12, 1, 4, 1), (14, 1, 2, 1), (11, 1, 1, 1), (13, 1, 3, 1), (14, 1, 4, 1)]); q = F(a - c, b + d); p = a - b * q; X = int(q * 2) + 1
    if q.denominator > 1: return None
    Y = a + 2; kind = R.choice(["D", "S"]); s = R.choice([2, -2]); q2 = F(a - c + s, b + d)
    if q2.denominator > 1 or q2 <= 0: return None
    D = lambda x, k=0: a + k - b * x; S = lambda x, k=0: c - k + d * x; x1 = [x / 4 for x in range(0, X * 4 + 1)]
    cut = lambda f: [(x, float(f(F(x).limit_denominator(4)))) for x in x1 if 0 <= f(F(x).limit_denominator(4)) <= Y]
    L1, L2 = cut(D), cut(S); L3 = cut(lambda x: (D if kind == "D" else S)(x, s)); ends = lambda l: [l[0], l[-1]]
    nm = ("D", "S", "D₂" if kind == "D" else "S₂"); ls = [ends(L1), ends(L2), ends(L3)]; t = [(l[-1][0], l[-1][1], n) for l, n in zip(ls, nm)]
    if kind == "D": p2 = D(q2, s)
    else: p2 = D(q2)
    g0 = R.choice(MK); ok_ = [e for e in (ev(R, g0) for _i in range(60)) if (e[1], e[2]) == (kind, 1 if s > 0 else -1)]; bad = {}
    for _i in range(80):
        e = ev(R, g0)
        if (e[1], e[2]) != (kind, 1 if s > 0 else -1): bad[e[0]] = e
    if not ok_ or len(bad) < 4: return None
    e = ok_[0]; return mc(f"The graph shows the market for {g0[0]} before and after an event. The curve {nm[2]} is the new one. Which event could have caused this?", up(e[0]), [up(z) for z in R.sample(sorted(bad), 4)], f"{'Demand' if kind == 'D' else 'Supply'} has moved to the {'right' if s > 0 else 'left'}: {e[3]}. The equilibrium price changes from {usd(p)} to {usd(p2)}, and the quantity from {dec(q)} to {dec(q2)}.", g=graph((0, X + 1), (0, Y), ls, t))
facts5("ed_facts", 1, "demand, supply, and equilibrium", """
+ A change in the price of a good itself does not shift its demand curve
+ A surplus pushes the price down
+ At equilibrium the quantity demanded is equal to the quantity supplied
+ A higher price of an input shifts supply to the left
+ A higher price of a substitute shifts demand for the good to the right
+ When demand and supply both increase, the quantity is sure to rise
+ When demand falls and supply grows, the price is sure to fall
+ A subsidy to producers shifts supply to the right
- A shortage pushes the price down
- A higher price of a good shifts its demand curve to the left
- A tax on sellers shifts the demand curve to the right
- When demand and supply both increase, the price is sure to rise
- A higher price of a complement raises demand for the good
- At a price below equilibrium there is a surplus
- Better technology shifts supply to the left
- A rise in supply raises both the price and the quantity
""")
