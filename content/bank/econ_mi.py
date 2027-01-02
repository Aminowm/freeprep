"""AP Microeconomics, part 1: marginal analysis, elasticity, surplus, price controls and taxes, trade, production, costs, perfect competition."""
from .econ import *

# ======== Marginal analysis and consumer choice ========
THING = [("a bakery", "ovens", "oven"), ("a taxi company", "cars", "car"), ("a farm", "greenhouses", "greenhouse"), ("a hotel", "gardeners", "gardener"), ("a cafe", "tables on the terrace", "table"), ("a city", "playgrounds", "playground"), ("a gym", "trainers", "trainer"), ("a school", "buses", "bus")]
@tpl("m13_net", 1)
def _(R):
    c = R.choice([5, 10, 15, 20, 25]); mb = sorted(R.sample([x for x in range(3, 60) if x != c], 5), reverse=True); q = sum(x > c for x in mb)
    if q in (0, 5): return None
    w, pl, one = R.choice(THING); tb = [sum(mb[:i + 1]) for i in range(5)]
    return num(R, f"{up(w)} decides how many {pl} to add. Each one costs {usd(c)} a day. The table shows the total daily benefit.\n\n{table([f'number of {pl}', 'total benefit'], [(i + 1, usd(tb[i])) for i in range(5)])}\n\nHow many {pl} should it add to get the largest net benefit?", q, [5, q + 1, q - 1 if q > 1 else None, max(range(1, 6), key=lambda i: F(tb[i - 1], i)), q + 2, 4, 3, 2, 1], f"The marginal benefits are {', '.join(usd(x) for x in mb)}. Each new one is worth it as long as its marginal benefit is at least {usd(c)}. The last one that passes is number {q}.", whole=True)
@tpl("m13_mbmc", 2)
def _(R):
    n = 6; mb = sorted(R.sample(range(4, 50), n), reverse=True); mc_ = sorted(R.sample(range(2, 50), n)); q = sum(a >= b for a, b in zip(mb, mc_))
    if q in (0, n) or any(a == b for a, b in zip(mb, mc_)): return None
    w, pl, one = R.choice(THING); ask = R.random() < .5; net = sum(mb[:q]) - sum(mc_[:q]); t = table([f"number of {pl}", "marginal benefit", "marginal cost"], [(i + 1, usd(mb[i]), usd(mc_[i])) for i in range(n)])
    if ask: return num(R, f"The table is for {w} that plans to buy {pl}.\n\n{t}\n\nWhat is the largest total net benefit it can get?", net, [sum(mb[:q]), sum(mb) - sum(mc_) if sum(mb) > sum(mc_) else None, mb[q - 1] - mc_[q - 1], mb[0] - mc_[0], sum(mb[:q + 1]) - sum(mc_[:q + 1])], f"The marginal benefit is above the marginal cost for the first {q}. The net benefit is ({' + '.join(map(str, mb[:q]))}) − ({' + '.join(map(str, mc_[:q]))}) = {usd(net)}.", usd)
    return num(R, f"The table is for {w} that plans to buy {pl}.\n\n{t}\n\nHow many {pl} should it buy?", q, [q + 1, q - 1 if q > 1 else None, n, 1, q + 2, q + 3, 2, 3], f"Buy while the marginal benefit is not smaller than the marginal cost. For number {q} it is {usd(mb[q - 1])} against {usd(mc_[q - 1])}, and for number {q + 1} it is {usd(mb[q])} against {usd(mc_[q])}.", whole=True)
FOOD = [("apples", "apple", "pears", "pear"), ("pizzas", "pizza", "movies", "movie"), ("books", "book", "concerts", "concert"), ("sandwiches", "sandwich", "juices", "juice"), ("cakes", "cake", "teas", "tea"), ("rides", "ride", "games", "game")]
@tpl("m13_mu", 1)
def _(R):
    d = sorted(R.sample(range(2, 30), 5), reverse=True); tu = [sum(d[:i + 1]) for i in range(5)]; a, a1, _b, _c = R.choice(FOOD); i = R.randrange(1, 5); n = R.choice(NAMES); od = ["first", "second", "third", "fourth", "fifth"]
    return num(R, f"The table shows the total utility that {n} gets from {a}.\n\n{table([a, 'total utility'], [(k + 1, tu[k]) for k in range(5)])}\n\nWhat is the marginal utility of the {od[i]} {a1}?", d[i], [tu[i], F(tu[i], i + 1), d[i - 1], tu[i - 1], d[min(4, i + 1)] if i < 4 else d[i] - 1], f"{tu[i]} − {tu[i - 1]} = {d[i]}. Marginal utility is the change in total utility from one more unit.")
@tpl("m13_rule", 2)
def _(R):
    a, a1, b, b1 = R.choice(FOOD); px, py = R.sample([1, 2, 3, 4, 5, 6, 8, 10], 2); kx, ky = R.choice([(x, y) for x in range(2, 13) for y in range(2, 13) if x != y]); n = R.choice(NAMES); more, less = (a, b) if kx > ky else (b, a)
    eq = R.random() < .2
    if eq: ky = kx
    A = [f"Buy more {a} and fewer {b}", f"Buy more {b} and fewer {a}", "Change nothing", "Buy more of both with the same income", "Buy fewer of both and save the rest"]; i = 2 if eq else 0 if kx > ky else 1
    return mc(f"{n} spends all the income on {a} and {b}. One {a1} costs {usd(px)}, and one {b1} costs {usd(py)}. The marginal utility of the last {a1} is {px * kx}, and that of the last {b1} is {py * ky}. What should {n} do to get the largest total utility?", A[i], [x for j, x in enumerate(A) if j != i], f"Compare the marginal utility per dollar: {px * kx} : {px} = {kx} for {a} and {py * ky} : {py} = {ky} for {b}. " + ("They are equal, so no change can help." if eq else f"A dollar spent on {more} brings more than a dollar spent on {less}."))
@tpl("m13_need", 2)
def _(R):
    a, a1, b, b1 = R.choice(FOOD); px, py = R.sample([2, 3, 4, 5, 6, 8, 10], 2); k = R.randint(2, 15); n = R.choice(NAMES)
    return num(R, f"{n} spends the whole income on {a} at {usd(px)} each and {b} at {usd(py)} each, and the total utility is at its maximum. The marginal utility of the last {a1} is {px * k}. What is the marginal utility of the last {b1}?", py * k, [px * k, F(px * px * k, py), k, px * k + py, px * k * py, k + py], f"At the maximum the marginal utilities per dollar are equal: {px * k} : {px} = {k}. So the last {b1} gives {k} × {py} = {py * k}.")
@tpl("m13_bundle", 3)
def _(R):
    a, a1, b, b1 = R.choice(FOOD); px, py = R.choice([(1, 2), (2, 1), (2, 3), (2, 4), (3, 2), (1, 3), (2, 2), (4, 2), (3, 1)]); ka = sorted(R.sample(range(2, 24), 5), reverse=True); kb = sorted(R.sample([x for x in range(2, 24) if x not in ka], 5), reverse=True)
    al = sorted([(k, "a") for k in ka] + [(k, "b") for k in kb], reverse=True); m = R.randint(3, 7); take = al[:m]; x = sum(t == "a" for _k, t in take); y = m - x; inc = x * px + y * py
    if not (0 < x < 5 and 0 < y < 5): return None
    f = lambda u, v: f"{u} {a if u != 1 else a1} and {v} {b if v != 1 else b1}"; alt = [(u, v) for u in range(0, 7) for v in range(0, 7) if u * px + v * py == inc and (u, v) != (x, y)]; oth = [(u, v) for u in range(1, 6) for v in range(1, 6) if (u, v) != (x, y) and (u, v) not in alt]; R.shuffle(alt); R.shuffle(oth)
    return mc(f"{R.choice(NAMES)} has {usd(inc)} to spend. One {a1} costs {usd(px)}, and one {b1} costs {usd(py)}. The table shows marginal utilities.\n\n{table(['unit', f'{a}, marginal utility', f'{b}, marginal utility'], [(i + 1, ka[i] * px, kb[i] * py) for i in range(5)])}\n\nWhich combination gives the largest total utility?", f(x, y), [f(*z) for z in (alt + oth)[:4]], f"Divide by the prices. Per dollar, {a} give {', '.join(map(str, ka))}, and {b} give {', '.join(map(str, kb))}. Spend each dollar where it brings the most: {f(x, y)} cost exactly {usd(inc)}.")
deck5("m13_deck", 2, """
A student has already paid \\$60 for a course that turned out to be useless. What should the student consider when deciding whether to continue? | Only the future benefits and costs of continuing | The \\$60, because it must not be wasted ;; The average cost of an hour of the course ;; The \\$60 and the future costs together ;; What other students have paid | The \\$60 is a sunk cost. It cannot be returned in either case, so it should not influence the decision.
What does the law of diminishing marginal utility say? | Each additional unit adds less to total utility than the one before | Total utility falls with each additional unit ;; The price falls with each additional unit ;; People always want less of a good than they have ;; Utility cannot be compared with prices | Total utility can still grow, but its growth becomes smaller.
Marginal utility of the next cup of tea is zero. What is true about total utility? | It is at its maximum | It is zero ;; It is negative ;; It grows at a constant rate ;; It is equal to the price of the tea | Before this point each cup added something, and after it each cup would take something away.
A firm should go on with an activity as long as | the marginal benefit is not less than the marginal cost | the total benefit is greater than zero ;; the average benefit is greater than the average cost ;; the total cost does not grow ;; the marginal benefit is growing | The next unit is worth it if it brings at least as much as it costs.
At the present level of an activity the marginal cost is greater than the marginal benefit. What should be done? | Do less of it | Do more of it ;; Change nothing ;; Stop it completely in every case ;; Raise the total cost | The last units take away more than they bring. Fewer units raise the net benefit.
A cinema has empty seats, and one more viewer costs it nothing. At which price should it agree to sell a ticket just before the film? | At any price above zero | Only at the full price ;; Only at the average cost of a seat ;; At no price, because it would lose money ;; Only at a price that covers the rent | The marginal cost is zero, so any payment adds to profit. The rent has to be paid in any case.
A consumer spends all the income, and the marginal utility per dollar of good X is greater than that of good Y. What happens as the consumer buys more X and less Y? | The marginal utility of X falls, and that of Y rises, until the ratios are equal | The marginal utility of X rises, and that of Y falls ;; Both marginal utilities rise ;; The price of X falls until the ratios are equal ;; Total utility falls | With diminishing marginal utility the two ratios move toward each other.
The price of good X falls while all else stays the same. How does a consumer who was at the best combination react? | Buys more X, because its marginal utility per dollar has grown | Buys less X, because its marginal utility has fallen ;; Changes nothing, because tastes are the same ;; Buys less X and more Y in all cases ;; Buys only X | A lower price makes the ratio of marginal utility to price larger, and this explains the slope of demand.
Which of these is a marginal decision? | Whether to study for one more hour | Whether to have an education at all ;; Whether life in a city is good ;; What the total budget of a family was last year ;; How much a house cost when it was built | Marginal means a small additional step, compared with the present situation.
""")
facts5("m13_facts", 1, "marginal analysis", """
+ A sunk cost should not influence a decision about the future
+ Net benefit is the largest where marginal benefit is equal to marginal cost
+ Marginal utility can be negative
+ Total utility can grow while marginal utility falls
+ A rational consumer compares marginal utility per dollar and not marginal utility alone
+ If marginal benefit is greater than marginal cost, doing a little more raises net benefit
+ Marginal benefit usually falls as the quantity grows
- Net benefit is the largest where total benefit is the largest
- Money that was already spent is a marginal cost of the next step
- Total utility falls as soon as marginal utility begins to fall
- At the best combination the marginal utilities of all goods must be equal, whatever their prices are
- If marginal cost is greater than marginal benefit, more of the activity should be done
- Marginal cost is the total cost divided by the quantity
- A consumer should spend all money on the good with the highest total utility
""")

# ======== Elasticity ========
GD = ["bus tickets", "cinema tickets", "chocolate bars", "T-shirts", "notebooks", "haircuts", "phone cases", "restaurant meals", "roses", "caps"]
E_ = lambda v: dec(v)
@tpl("m21_ped", 1)
def _(R):
    p = R.choice([2, 4, 5, 8, 10, 20, 25]); e = R.choice([F(1, 4), F(1, 2), F(3, 4), F(3, 2), 2, F(5, 2), 3, F(2, 5), F(6, 5), F(4, 5)]); q = p * e; g = R.choice(GD); rise = R.random() < .5
    return num(R, f"The price of {g} {'rises' if rise else 'falls'} by {p}%, and the quantity demanded {'falls' if rise else 'rises'} by {dec(q)}%. What is the price elasticity of demand, in absolute value?", e, [1 / F(e), q, abs(p - q), p * q / 100, p + q, e + 1], f"The elasticity is the percent change in quantity divided by the percent change in price: {dec(q)} : {p} = {dec(e)}. Demand is {'elastic' if e > 1 else 'inelastic'}.")
@tpl("m21_dq", 2)
def _(R):
    p = R.choice([2, 4, 5, 6, 8, 10, 12, 15, 20]); e = R.choice([F(1, 4), F(1, 2), F(3, 4), F(3, 2), 2, F(5, 2), F(2, 5), F(4, 5)]); q = p * e; g = R.choice(GD); rise = R.random() < .5; f = lambda v: f"It {'falls' if v < 0 else 'rises'} by {dec(abs(v))}%"; s = -1 if rise else 1; w = [-s * q, s * p / e if nice(p / e) and p / e != q else s * (q + 3), s * (p + e), -s * p / e if nice(p / e) and p / e != q else -s * (q + 3)]
    if not nice(q) or len({f(x) for x in [s * q, *w]}) < 5: return None
    return mc(f"The price elasticity of demand for {g} is {dec(e)} in absolute value. The price {'rises' if rise else 'falls'} by {p}%. What happens to the quantity demanded?", f(s * q), [f(x) for x in w], f"The change is {dec(e)} × {p}% = {dec(q)}%, in the opposite direction to the price.")
@tpl("m21_mid", 3)
def _(R):
    a, b = R.choice([(4, 6), (9, 11), (8, 12), (3, 5), (18, 22), (6, 10), (7, 9), (19, 21), (2, 3), (5, 7), (11, 13), (15, 25), (30, 50)]); c, d = R.choice([(40, 60), (90, 110), (80, 120), (30, 50), (180, 220), (60, 100), (70, 90), (190, 210), (20, 30), (150, 250), (45, 55), (35, 65), (100, 300)]); g = R.choice(GD)
    e = F(d - c, d + c) / F(b - a, b + a)
    if not nice(e): return None
    up_ = R.random() < .5; p1, p2, q1, q2 = (a, b, d, c) if up_ else (b, a, c, d)
    return num(R, f"When the price of {g} changes from {usd(p1)} to {usd(p2)}, the quantity demanded changes from {q1} to {q2}. What is the price elasticity of demand by the midpoint formula, in absolute value?", e, [1 / e if nice(1 / e) else None, F(abs(q2 - q1), q1) / F(abs(p2 - p1), p1) if nice(F(abs(q2 - q1), q1) / F(abs(p2 - p1), p1)) else None, F(d - c, b - a), F(b - a, d - c) if nice(F(b - a, d - c)) else None, e + 1, e * 2], f"The quantity changes by {d - c} around the middle {dec(F(c + d, 2))}, and the price by {b - a} around the middle {dec(F(a + b, 2))}. The ratio of the two relative changes is {dec(e)}.")
@tpl("m21_rev", 2)
def _(R):
    g = R.choice(GD); e = R.choice([F(1, 5), F(2, 5), F(1, 2), F(3, 5), F(4, 5), F(6, 5), F(3, 2), 2, F(5, 2), 3, 1]); rise = R.random() < .5; d = 0 if e == 1 else (1 if rise else -1) * (1 if e < 1 else -1); qd = -1 if rise else 1
    A = {1: "It rises", -1: "It falls", 0: "It does not change"}; W = {1: "because demand is elastic", 0: "because demand is inelastic"}
    o = [f"{A[x]}, {y}" for x in (1, -1, 0) for y in ("because demand is elastic", "because demand is inelastic", "because demand is unit elastic")]; k = f"because demand is {'unit elastic' if e == 1 else 'elastic' if e > 1 else 'inelastic'}"; r = f"{A[d]}, {k}"
    return mc(f"The price elasticity of demand for {g} is {dec(e)} in absolute value. A shop {'raises' if rise else 'lowers'} the price a little. What happens to its total revenue from {g}?", r, [f"{A[-d] if d else A[1]}, {k}", f"{A[d]}, because demand is {'inelastic' if e >= 1 else 'elastic'}", f"{A[-d] if d else A[-1]}, because demand is {'inelastic' if e >= 1 else 'elastic'}", f"{A[0]}, because demand is unit elastic" if d else f"{A[1]}, because demand is elastic"], f"With elasticity {dec(e)} the quantity changes {'by the same percent as' if e == 1 else 'by a larger percent than' if e > 1 else 'by a smaller percent than'} the price, so revenue {'stays the same' if e == 1 else 'moves in the same direction as the quantity' if e > 1 else 'moves in the same direction as the price'}.")
@tpl("m21_data", 2)
def _(R):
    g = R.choice(GD); p1, p2 = sorted(R.sample(range(2, 21), 2)); q1 = R.randrange(20, 200, 10); q2 = R.randrange(10, q1, 5); r1, r2 = p1 * q1, p2 * q2
    if r1 == r2 or abs(r1 - r2) < r1 * .08: return None
    el = r2 < r1; o = ["Elastic, because total revenue falls when the price rises", "Inelastic, because total revenue rises when the price rises", "Elastic, because total revenue rises when the price rises", "Inelastic, because total revenue falls when the price rises", "Perfectly inelastic, because the quantity demanded falls"]; i = 0 if el else 1
    return mc(f"At a price of {usd(p1)} a shop sells {q1} {g} a week, and at {usd(p2)} it sells {q2}. Is demand elastic or inelastic between these prices?", o[i], [x for j, x in enumerate(o) if j != i], f"Revenue at the lower price is {p1} × {q1} = {usd(r1)}, and at the higher price {p2} × {q2} = {usd(r2)}.")
@tpl("m21_cross", 2)
def _(R):
    a, b, _c, _d = R.choice(MK) if R.random() < .5 else (lambda m: (m[0], m[2], 0, 0))(R.choice(MK)); p = R.choice([4, 5, 8, 10, 20]); e = R.choice([F(1, 2), F(3, 4), F(3, 2), 2, F(2, 5), F(6, 5), F(1, 4)]); sub = any(m[0] == a and m[1] == b for m in MK); s = 1 if sub else -1; q = p * e; z = "rises" if sub else "falls"
    if not nice(q): return None
    f = lambda v, t: f"{dec(v)}; the goods are {t}"; S, C = "substitutes", "complements"
    return mc(f"The price of {b} rises by {p}%, and the quantity demanded of {a} {z} by {dec(q)}%. What is the cross-price elasticity, and how are the goods related?", f(s * e, S if sub else C), [f(-s * e, C if sub else S), f(s * e, C if sub else S), f(s / F(e) if nice(1 / F(e)) else s * (e + 1), S if sub else C), f(-s * e, S if sub else C)], f"{'' if sub else '−'}{dec(q)} : {p} = {dec(s * e)}. {'A positive sign means substitutes' if sub else 'A negative sign means complements'}.")
@tpl("m21_inc", 2)
def _(R):
    p = R.choice([2, 4, 5, 8, 10, 20]); e = R.choice([F(-1, 2), F(-3, 2), F(-1, 4), F(1, 4), F(1, 2), F(4, 5), F(3, 2), 2, 3, F(-4, 5)]); q = p * abs(e); g = "a good"; f = lambda v, t: f"{dec(v)}; the good is {t}"; inf = e < 0; N, I = "normal", "inferior"
    if not nice(q): return None
    return mc(f"Incomes rise by {p}%, and the quantity demanded of a good {'falls' if inf else 'rises'} by {dec(q)}%, while all prices stay the same. What is the income elasticity of demand, and what kind of good is it?", f(e, I if inf else N), [f(-e, N if inf else I), f(e, N if inf else I), f(-e, I if inf else N), f(1 / F(e) if nice(1 / F(e)) else e * 2, I if inf else N)], f"{'−' if inf else ''}{dec(q)} : {p} = {dec(e)}. For a normal good the income elasticity is positive, and for an inferior good it is negative.")
@tpl("m21_sup", 1)
def _(R):
    p = R.choice([4, 5, 8, 10, 20]); e = R.choice([0, F(1, 4), F(1, 2), F(4, 5), 1, F(3, 2), 2, 3]); q = p * e; g = R.choice(["strawberries", "apartments", "paintings of a famous artist", "T-shirts", "plastic toys", "wine", "desks"])
    k = "perfectly inelastic" if e == 0 else "inelastic" if e < 1 else "unit elastic" if e == 1 else "elastic"; al = ["perfectly inelastic", "inelastic", "unit elastic", "elastic", "perfectly elastic"]
    return mc(f"When the price of {g} rises by {p}%, the quantity supplied {'rises by ' + dec(q) + '%' if e else 'does not change'}. Supply is", k, [x for x in al if x != k], f"The elasticity of supply is {dec(q)} : {p} = {dec(e)}.", keep=True)
@tpl("m21_line", 3)
def _(R):
    b = R.choice([1, 2, 5, 10]); m = R.choice([8, 10, 12, 16, 20]); a = b * m; ps = R.sample([p for p in range(1, m) if p != m / 2], 2); p = ps[0]; g = R.choice(GD); q = a - b * p; e = F(b * p, q)
    o = ["Demand is elastic, and a small cut in price raises total revenue", "Demand is inelastic, and a small cut in price lowers total revenue", "Demand is elastic, and a small cut in price lowers total revenue", "Demand is inelastic, and a small cut in price raises total revenue", "Demand is unit elastic, and total revenue is at its maximum"]; i = 0 if p > m / 2 else 1
    return mc(f"The demand for {g} is $Q = {a} - {b if b > 1 else ''}P$. What is true at a price of {usd(p)}?", o[i], [x for j, x in enumerate(o) if j != i], f"On a straight demand line demand is unit elastic at the middle, here at {usd(F(m, 2))}. Above it demand is elastic, and below it demand is inelastic.")
deck5("m21_deck", 2, """
For which good is demand likely to be the **least** elastic? | Insulin for people with diabetes | Orange juice ;; Concert tickets ;; One brand of jeans ;; Trips to an amusement park | There is no substitute for insulin, and people need it at any price.
For which of these is demand likely to be the **most** elastic? | One brand of bottled water | Water in general ;; Salt ;; Electricity for homes ;; Medicine for the heart | One brand has many close substitutes, so a small rise in price drives buyers away.
Demand for gasoline is more elastic over several years than over a week. Why? | With more time people can change their cars and habits | Gasoline becomes an inferior good ;; Prices always fall with time ;; Incomes fall with time ;; The supply of gasoline becomes vertical | The longer the time, the more substitutes people find.
Which change would make demand for a good more elastic? | New close substitutes appear | The good becomes a necessity ;; People get less time to react ;; The good begins to take a smaller part of the budget ;; People get used to the good and cannot give it up | When it is easy to replace a good, buyers react strongly to its price.
Demand is perfectly inelastic. What does its curve look like? | A vertical line | A horizontal line ;; A line with a slope of 1 ;; A curve that slopes upward ;; A line from the origin | The quantity stays the same at any price.
Demand is perfectly elastic. What happens when a seller raises the price a little above the market price? | The quantity demanded falls to zero | The quantity demanded does not change ;; Total revenue grows ;; The quantity demanded falls by half ;; Buyers pay the new price | A horizontal demand curve means that buyers pay only one price.
A bus company raises fares and earns less than before. What does it show? | Demand for its rides is elastic | Demand for its rides is inelastic ;; Its rides are an inferior good ;; The supply of rides is perfectly inelastic ;; Its rides and cars are complements | If revenue moves against the price, the percent fall in quantity is the larger one.
A very good harvest of wheat lowered the total income of all wheat farmers. What explains it? | Demand for wheat is inelastic, so the price fell by a larger percent than the quantity grew | Demand for wheat is elastic, so the price fell a little ;; The supply of wheat is perfectly elastic ;; Wheat is an inferior good ;; Bread and wheat are substitutes | With inelastic demand revenue moves together with the price.
The income elasticity of demand for travel abroad is 2.5. What does it mean? | When incomes grow by 1%, demand for travel grows by 2.5% | When prices grow by 1%, demand for travel falls by 2.5% ;; Travel is an inferior good ;; People spend 2.5% of their income on travel ;; When incomes grow by 2.5%, demand for travel grows by 1% | An elasticity above 1 means that demand grows faster than income.
Two goods have a cross-price elasticity of zero. What are they? | Goods that are not related | Close substitutes ;; Strong complements ;; Inferior goods ;; Goods with elastic supply | The price of one of them does not influence demand for the other.
Why is the supply of beachfront land very inelastic? | More of it cannot be made when the price rises | Nobody wants to buy it ;; It has many substitutes ;; Its owners do not want money ;; The government sets its price | The quantity is nearly fixed by nature.
""")
facts5("m21_facts", 1, "elasticity", """
+ If demand is inelastic, a higher price raises total revenue
+ If demand is elastic, a lower price raises total revenue
+ Total revenue is the largest where demand is unit elastic
+ Demand for a good with many substitutes tends to be elastic
+ Supply is more elastic in the long run than in the short run
+ A negative cross-price elasticity means that the goods are complements
+ A negative income elasticity means that the good is inferior
+ Along a straight demand line elasticity is not the same at all points
- The elasticity of demand is the same as the slope of the demand curve
- If demand is elastic, a higher price raises total revenue
- A vertical demand curve is perfectly elastic
- Demand for a narrow good, such as one brand, is less elastic than demand for the whole group of goods
- A positive cross-price elasticity means that the goods are complements
- A normal good has an income elasticity below zero
- Demand becomes less elastic as people get more time to react
- Demand for necessities is usually more elastic than demand for luxuries
""")

# ======== Surplus ========
def market(R):
    """Inverse demand a − bQ and supply c + dQ with a whole equilibrium."""
    b, d = R.choice([(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1), (2, 3), (F(1, 2), F(1, 2)), (F(1, 2), 1), (1, F(1, 2))]); q = R.choice([4, 6, 8, 10, 12, 16, 20]); c = R.randint(0, 8); a = c + (b + d) * q; return F(a), F(b), F(c), F(d), F(q), F(a) - F(b) * q
def inv(a, b, s): return f"{dec(a)} {'-' if s < 0 else '+'} {dec(b) if b != 1 else ''}Q"
@tpl("m22_cs", 2)
def _(R):
    a, b, c, d, q, p = market(R); w = R.choice(["consumer", "producer", "total economic"]); cs, ps = (a - p) * q / 2, (p - c) * q / 2; v = {"consumer": cs, "producer": ps, "total economic": cs + ps}[w]
    return num(R, f"Demand in a market is $P = {inv(a, b, -1)}$, and supply is $P = {inv(c, d, 1) if c else (dec(d) if d != 1 else '') + 'Q'}$. What is the {w} surplus at equilibrium?", v, [2 * v, ps if w == "consumer" else cs, p * q, cs + ps if w != "total economic" else cs, a * q / 2], f"At equilibrium $Q = {dec(q)}$ and $P = {dec(p)}$. " + {"consumer": f"Consumer surplus is the triangle between demand and the price: ({dec(a)} − {dec(p)}) × {dec(q)} : 2 = {usd(cs)}.", "producer": f"Producer surplus is the triangle between the price and supply: ({dec(p)} − {dec(c)}) × {dec(q)} : 2 = {usd(ps)}.", "total economic": f"It is the triangle between demand and supply: ({dec(a)} − {dec(c)}) × {dec(q)} : 2 = {usd(cs + ps)}."}[w], usd)
@tpl("m22_list", 1)
def _(R):
    ns = R.sample(NAMES, 5); v = R.sample(range(5, 60), 5); p = R.randint(8, 50); g = R.choice(["a ticket", "a book", "a T-shirt", "a cake", "a lesson"])
    if p in v or not 2 <= sum(x > p for x in v) <= 4: return None
    s = sum(x - p for x in v if x > p)
    return num(R, f"The table shows the most that each person would pay for {g}. The price is {usd(p)}.\n\n{table(['person', 'would pay'], [(n, usd(x)) for n, x in zip(ns, v)])}\n\nWhat is the total consumer surplus?", s, [sum(x for x in v if x > p), p * sum(x > p for x in v), sum(x - p for x in v) if sum(x - p for x in v) > 0 else None, max(v) - p, sum(abs(x - p) for x in v)], f"Only those who value it above {usd(p)} buy. Their gains are {' + '.join(str(x - p) for x in v if x > p)} = {usd(s)}.", usd)
@tpl("m22_sell", 1)
def _(R):
    ns = R.sample(NAMES, 5); v = R.sample(range(5, 60), 5); p = R.randint(15, 55)
    if p in v or not 2 <= sum(x < p for x in v) <= 4: return None
    s = sum(p - x for x in v if x < p); g = R.choice(["haircut", "hour of lessons", "garden job", "portrait", "car wash"])
    return num(R, f"Each of five people can do one {g}. The table shows the lowest payment that each would accept. The price is {usd(p)}.\n\n{table(['person', 'would accept'], [(n, usd(x)) for n, x in zip(ns, v)])}\n\nWhat is the total producer surplus?", s, [p * sum(x < p for x in v), sum(x for x in v if x < p), p - min(v), sum(abs(p - x) for x in v), s + p], f"Only those with costs below {usd(p)} sell. Their gains are {' + '.join(str(p - x) for x in v if x < p)} = {usd(s)}.", usd)
@tpl("m22_graph", 2)
def _(R):
    a, c, q = R.choice([(10, 2, 4), (12, 2, 5), (14, 2, 6), (12, 4, 4), (11, 1, 5), (13, 3, 5), (15, 3, 6), (10, 0, 5), (16, 2, 7), (9, 1, 4)]); p = F(a + c, 2); w = R.choice(["consumer", "producer"]); cs = (a - p) * q / 2; X = q + 4; b = F(a - c, 2 * q); k = R.choice([1, 10, 100]); un = {1: "units", 10: "tens of units", 100: "hundreds of units"}[k]
    if not nice(b * X): return None
    return num(R, f"The graph shows a market in equilibrium. The quantity is measured in {un}. What is the {w} surplus?", cs * k, [2 * cs * k, p * q * k, 2 * p * q * k, a * q * F(1, 2) * k, (a - p) * k], f"At equilibrium the price is {usd(p)}, and the quantity is {q * k}. The {w} surplus is the triangle {'below demand and above the price' if w == 'consumer' else 'above supply and below the price'}: {dec(a - p)} × {q * k} : 2 = {usd(cs * k)}.", usd, g=graph((0, X + 1), (0, a + 2), [[(0, a), (X, max(F(0), a - b * X))], [(0, c), (X, c + b * X)]] if a - b * X >= 0 and c + b * X <= a + 2 else [[(0, a), (min(F(X), a / b), a - b * min(F(X), a / b))], [(0, c), (min(F(X), (a + 2 - c) / b), c + b * min(F(X), (a + 2 - c) / b))]], [(min(F(X), a / b) - F(1, 2), a - b * (min(F(X), a / b) - F(1, 2)), "D"), (min(F(X), (a + 2 - c) / b) - F(1, 2), c + b * (min(F(X), (a + 2 - c) / b) - F(1, 2)), "S")]))
@tpl("m22_dir", 2)
def _(R):
    g = R.choice(MK); t, c, d, why = ev(R, g, R.choice("SD")); w = R.random() < .5
    if c == "D": code = (1, 1) if d > 0 else (-1, -1); ps = ["the equilibrium price", "producer surplus"]; e = f"{CU[c, d]}: {why}. Sellers now sell {'more at a higher' if d > 0 else 'less at a lower'} price, so their surplus {'grows' if d > 0 else 'shrinks'}."
    else: code = (-d, d); ps = ["the equilibrium price", "consumer surplus"]; e = f"{CU[c, d]}: {why}. Buyers now buy {'more at a lower' if d > 0 else 'less at a higher'} price, so their surplus {'grows' if d > 0 else 'shrinks'}."
    return move(R, f"In the market for {g[0]} {t}. What happens to {ps[0]} and to {ps[1]}?", ps, code, e)
@tpl("m22_off", 3)
def _(R):
    a, b, c, d, q, p = market(R); q1 = q - R.choice([1, 2, 3, 4]) * (1 if R.random() < .6 else -1)
    if q1 <= 0: return None
    lo = a - b * q1; hi = c + d * q1; v = abs(lo - hi) * abs(q - q1) / 2
    if lo < 0: return None
    return num(R, f"Demand in a market is $P = {inv(a, b, -1)}$, and supply is $P = {inv(c, d, 1) if c else (dec(d) if d != 1 else '') + 'Q'}$. The output is {dec(q1)}, which is not the efficient quantity. What is the deadweight loss?", v, [2 * v, abs(lo - hi), abs(q - q1) * p, (a - c) * q / 2, v / 2], f"The efficient quantity is {dec(q)}. At {dec(q1)} units the value for buyers is {usd(lo)}, and the cost is {usd(hi)}. The loss is the triangle {dec(abs(lo - hi))} × {dec(abs(q - q1))} : 2 = {usd(v)}.", usd)
deck5("m22_deck", 2, """
What is consumer surplus? | The difference between what buyers are ready to pay and what they pay | The goods that buyers do not use ;; The difference between the price and the cost of production ;; The money that buyers save in a bank ;; The quantity that is left in shops at a high price | It measures the gain of buyers from a market.
Why is the equilibrium of a competitive market called efficient? | The sum of consumer and producer surplus is as large as possible | All people can afford the good ;; Consumer surplus is equal to producer surplus ;; Firms have no costs ;; The price is as low as possible | Every unit that is worth at least its cost is produced, and no other.
What is deadweight loss? | The surplus that nobody gets, because the quantity is not the efficient one | The profit that goes to the government ;; The surplus that passes from buyers to sellers ;; The cost of transport of a good ;; The loss of a firm that leaves the market | A transfer from one group to another is not a loss for society. Trades that do not happen are.
The price rises because supply has decreased. Which part of the market loses for sure? | Buyers, because they pay more and buy less | Sellers, because they sell less ;; Nobody, because the price is at equilibrium again ;; Only the government ;; Buyers gain, and sellers lose | Consumer surplus is the area under demand and above the price. It becomes smaller.
On a graph, where is producer surplus? | Above the supply curve and below the price | Below the demand curve and above the price ;; Below the supply curve ;; Above the demand curve ;; Between the demand curve and the horizontal axis | The supply curve shows the lowest price that a seller would accept for each unit.
At the present quantity the value of the last unit for buyers is greater than its cost. What does it mean? | Too little is produced, and a larger quantity would raise total surplus | Too much is produced ;; The quantity is efficient ;; Total surplus is zero ;; There is a surplus of goods | Units between this quantity and equilibrium are worth more than they cost.
Demand for a good is perfectly elastic. What is the consumer surplus? | Zero | As large as the whole revenue ;; Equal to the producer surplus ;; Negative ;; Half of the revenue | Everybody pays exactly the most that they are ready to pay.
""")
facts5("m22_facts", 2, "surplus and efficiency", """
+ Total surplus is the largest at the equilibrium of a competitive market without external effects
+ A lower price raises consumer surplus
+ Deadweight loss appears both when too little and when too much is produced
+ The supply curve shows the lowest payment that sellers accept for each unit
+ The demand curve shows the most that buyers would pay for each unit
+ A buyer who pays exactly the most that he or she is ready to pay gets no consumer surplus
+ An efficient market can leave some people without the good
- Consumer surplus is the area above the demand curve
- Producer surplus is the same as the profit of the government
- A transfer of surplus from buyers to sellers is a deadweight loss
- Efficiency means that buyers and sellers share the surplus equally
- At equilibrium the consumer surplus is always zero
- If more than the efficient quantity is produced, total surplus grows
- Total surplus is the revenue of all firms in the market
""")
