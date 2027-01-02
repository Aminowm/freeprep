"""Free-response questions for AP Microeconomics: long ones with 10 points (nl_) and short ones with 5 points (ns_)."""
from .econ import *
from .econ_mi import inv
from .econ_mi2 import FIRM
from .econ_mi3 import MONO, DUO, gt, dom, nash, game, prisoners
def task(stem, parts, pts):
    """parts: (question, answer) pairs; pts: one line for each point."""
    L_ = "abcdefgh"; return openq(stem + "\n\n" + "\n\n".join(f"**({L_[i]})** {q}" for i, (q, _a) in enumerate(parts)), "\n\n".join(f"**({L_[i]})** {a}" for i, (_q, a) in enumerate(parts)), pts)
S_ = "Include correct labels and show the work for calculations."

@tpl("nl_mono", 3)
def _(R):
    b = R.choice([1, 2]); q = R.randint(4, 12); c = R.randint(4, 20); a = c + 2 * b * q; p = a - b * q; e = 2 * q; fc = R.randrange(5, max(6, (p - c) * q), 5); pr = (p - c) * q - fc; w = R.choice(MONO)
    if pr <= 0: return None
    tx = R.choice([t for t in range(2 * b, b * q + 1, 2 * b)]); q2 = F(a - c - tx, 2 * b)
    return task(f"{up(w)} is a monopoly that charges one price and maximizes its profit. Demand is $P = {inv(a, b, -1)}$, where $P$ is the price in dollars and $Q$ is the quantity per day. Marginal cost is always {usd(c)}, and fixed cost is {usd(fc)} a day. {S_}", [
        (f"Draw a graph with the demand, marginal revenue, and marginal cost curves. Mark the quantity $Q_m$ and the price $P_m$ of the monopoly.", f"Demand starts at {usd(a)} on the price axis and reaches the quantity axis at {dec(F(a, b))}. Marginal revenue starts at the same point and falls twice as fast, to {dec(F(a, 2 * b))} on the quantity axis. Marginal cost is a horizontal line at {usd(c)}. $Q_m$ is below the point where MR crosses MC, and $P_m$ is read from the demand curve above this quantity."),
        ("Calculate the quantity and the price that maximize profit.", f"$MR = {inv(a, 2 * b, -1)} = {c}$, so $Q_m = {q}$. Then $P_m = {a} - {b * q} = {p}$ dollars."),
        ("Calculate the economic profit per day.", f"Revenue is {p} × {q} = {usd(p * q)}. Total cost is {c} × {q} + {fc} = {usd(c * q + fc)}. Profit is {usd(pr)}."),
        ("Calculate the deadweight loss.", f"The efficient quantity is where the price is equal to marginal cost: ${inv(a, b, -1)} = {c}$, so $Q = {e}$. The loss is ({p} − {c}) × ({e} − {q}) : 2 = {usd(F((p - c) * (e - q), 2))}."),
        (f"The government now puts a tax of {usd(tx)} on each unit that the monopoly sells. Calculate the new quantity. Does the deadweight loss increase, decrease, or stay the same? Explain.", f"Marginal cost becomes {usd(c + tx)}. ${inv(a, 2 * b, -1)} = {c + tx}$ gives $Q = {dec(q2)}$. The deadweight loss increases, because the output was already below the efficient one and now it is even smaller."),
        ("In place of the tax the government takes a fixed fee once a day. What happens to the quantity? Explain.", "The quantity does not change. A fixed fee changes neither marginal cost nor marginal revenue. It only lowers the profit, as long as the monopoly does not leave the market.")],
        ["(a) Labeled axes, and a demand curve that slopes downward with MR below it", "(a) The quantity is found where MR = MC", "(a) The price is read from the demand curve", f"(b) The quantity {q} with MR = MC", f"(b) The price {usd(p)}", f"(c) The profit {usd(pr)}, with revenue and total cost shown", f"(d) The efficient quantity {e} and the loss {usd(F((p - c) * (e - q), 2))}", f"(e) The new quantity {dec(q2)}", "(e) The loss increases, because the output moves farther from the efficient one", "(f) No change, because marginal cost and marginal revenue are the same"])
@tpl("nl_comp", 3)
def _(R):
    g, one = R.choice([("wheat", "farm"), ("tomatoes", "farm"), ("eggs", "farm"), ("salt", "firm"), ("cotton", "farm"), ("honey", "beekeeper"), ("fish", "fishing firm")]); q = R.choice([10, 20, 30, 40, 50]); p = R.randint(12, 30); up_ = R.random() < .5; d = R.randint(2, 5); atc = p - d if up_ else p + d; avc = min(p, atc) - R.randint(2, 5); n = R.choice([100, 200, 500, 1000]); pr = (p - atc) * q; m = R.randint(1, 3) * (1 if up_ else -1)
    good = "profit" if up_ else "loss"
    return task(f"The market for {g} is perfectly competitive, and all costs are the same for every {one}. The market price is {usd(p)}. A typical {one} maximizes its profit at {q} units a day, where its average total cost is {usd(atc)} and its average variable cost is {usd(avc)}. {S_}", [
        (f"Draw two graphs side by side: one for the market and one for the typical {one}. In the second graph show the demand curve (marginal revenue), marginal cost, average total cost, and the area of economic {good}.", f"In the market graph demand slopes downward, supply slopes upward, and they cross at {usd(p)}. In the graph of the {one} a horizontal line at {usd(p)} is its demand, marginal revenue, and price. Marginal cost crosses it at {q} units while rising, and it also crosses average total cost at its lowest point. At {q} units average total cost is {'below' if up_ else 'above'} the price. The {good} is a rectangle with the width {q} and the height {d}."),
        (f"Calculate the economic {good} of the typical {one} per day.", f"({p} − {atc}) × {q} = {usd(pr)}" + (". This is a loss." if not up_ else ".")),
        (f"Should the typical {one} operate in the short run? Explain with numbers.", f"Yes. The price of {usd(p)} is above the average variable cost of {usd(avc)}, so each unit covers its variable cost and {p - avc} dollars are left for the fixed cost. " + ("It also earns a profit." if up_ else f"Without production the loss would be the whole fixed cost, ({atc} − {avc}) × {q} = {usd((atc - avc) * q)}, which is more than {usd(-pr)}.")),
        ("What will happen in the long run to the number of firms, to the market supply, and to the market price? Explain.", f"Economic {good}{'s' if up_ else 'es'} make{'' if up_ else ''} {'new firms enter' if up_ else 'some firms leave'}. Market supply shifts to the {'right' if up_ else 'left'}, and the price {'falls' if up_ else 'rises'} until it is equal to the lowest average total cost and economic profit is zero."),
        (f"What happens to the quantity of the typical {one} that stays in the market on the way to the long run? Explain.", f"It {'decreases' if up_ else 'increases'}. The price {'falls' if up_ else 'rises'}, and the {one} moves along its marginal cost curve, because it always chooses the quantity where the price is equal to marginal cost."),
        ("In the long-run equilibrium, is the industry allocatively efficient? Explain.", "Yes. The price is equal to marginal cost, so the last unit is worth to buyers exactly what it costs to make.")],
        ["(a) The market graph with labeled axes, D, S, and the equilibrium price", f"(a) A horizontal demand curve of the {one} at the market price", f"(a) The quantity where MC crosses this line, with ATC {'below' if up_ else 'above'} the price at this quantity", f"(a) The area of {good} is marked correctly", f"(b) {usd(abs(pr))} with the calculation", "(c) Yes, because the price is above average variable cost", f"(d) Firms {'enter' if up_ else 'leave'}, and supply {'increases' if up_ else 'decreases'}", f"(d) The price {'falls' if up_ else 'rises'} until economic profit is zero", f"(e) The quantity {'decreases' if up_ else 'increases'}, because the price is equal to marginal cost", "(f) Yes, because P = MC"])
@tpl("nl_mcomp", 3)
def _(R):
    w = R.choice(["cafes", "hairdressers", "flower shops", "bakeries", "yoga studios", "bookshops"]); o = {"cafes": "cafe", "hairdressers": "hairdresser", "flower shops": "flower shop", "bakeries": "bakery", "yoga studios": "yoga studio", "bookshops": "bookshop"}[w]; q = R.randrange(20, 90, 10); p = R.randint(9, 25); atc = p - R.randint(2, 5); mcost = atc - R.randint(1, 4); n = R.choice(["Mira's", "Leo's", "Dana's", "Omar's", "Ivy's"]); fc = R.randrange(10, 60, 5)
    return task(f"{n} is one of many {w} in a city with monopolistic competition. At present it maximizes its profit by selling {q} units a day at {usd(p)}. At this output its average total cost is {usd(atc)}, and its marginal cost is {usd(mcost)}. {S_}", [
        (f"Draw a graph for {n} with demand, marginal revenue, marginal cost, and average total cost. Mark the quantity, the price, and the area of economic profit.", f"Demand slopes downward, and marginal revenue lies below it. Marginal cost crosses marginal revenue at {q} units and {usd(mcost)}, and it crosses average total cost at the lowest point of that curve. The price of {usd(p)} is read from demand. Average total cost at {q} units is {usd(atc)}, which is below the price. The profit is a rectangle from {usd(atc)} to {usd(p)} with the width {q}."),
        ("Calculate marginal revenue at the chosen output and the economic profit per day.", f"At the best output marginal revenue is equal to marginal cost, so it is {usd(mcost)}. Profit is ({p} − {atc}) × {q} = {usd((p - atc) * q)}."),
        (f"Is demand for the product of {n} elastic, inelastic, or unit elastic at this price? Explain.", "It is elastic. Marginal revenue is positive, so a small cut of the price would raise total revenue."),
        (f"The rent rises by {usd(fc)} a day. What happens to the quantity and the price in the short run? Explain.", f"They do not change. Rent is a fixed cost, so neither marginal cost nor marginal revenue changes. Profit falls by {usd(fc)}."),
        (f"What will happen in the long run to the demand curve of {n}? Explain.", f"Economic profit attracts new {w}. Some buyers go to them, so the demand curve of {n} shifts to the left and becomes more elastic, until it touches the average total cost curve and economic profit is zero."),
        (f"In the long-run equilibrium, does {n} produce at the lowest average total cost? Is its output allocatively efficient? Explain.", "No to both. The demand curve slopes downward, so it touches average total cost to the left of its lowest point: there is excess capacity. The price is above marginal cost, so more output would be efficient.")],
        ["(a) Labeled axes, and demand that slopes downward with MR below it", "(a) The quantity where MR = MC, and the price on the demand curve", "(a) ATC is below the price at this quantity, and MC crosses ATC at its lowest point", "(a) The area of profit is marked", f"(b) Marginal revenue {usd(mcost)}, equal to marginal cost, and the profit {usd((p - atc) * q)}", "(c) Elastic, because marginal revenue is positive", "(d) No change, because a fixed cost does not affect MC or MR", "(e) New firms enter, and the demand curve shifts to the left", "(f) No: the output is below the one with the lowest ATC (excess capacity)", "(f) No: the price is above marginal cost"])
@tpl("nl_labor", 3)
def _(R):
    w, g = R.choice(FIRM); p = R.choice([2, 3, 4, 5]); mp = [R.randint(28, 36)]; 
    for _i in range(5): mp.append(mp[-1] - R.randint(3, 5))
    tp = [sum(mp[:i + 1]) for i in range(6)]; q = R.randint(3, 4); hi, lo = mp[q - 1] * p, mp[q] * p; c = (hi + lo) // 2; fc = R.randrange(10, 60, 10); pr = tp[q - 1] * p - c * q - fc; p2 = p + 1; q2 = sum(m * p2 > c for m in mp)
    if c in (hi, lo) or any(m * p2 == c for m in mp) or pr <= 0: return None
    k = R.randint(2, 4); r = c // 2
    return task(f"{up(w)} sells its product and hires workers in perfectly competitive markets. Labor is its only variable input. The price of the product is {usd(p)}, the wage is {usd(c)} a day, and fixed cost is {usd(fc)} a day.\n\n{table(['workers', 'units per day'], [(i, tp[i - 1] if i else 0) for i in range(7)])}\n\n{S_}", [
        ("With which worker do diminishing marginal returns begin? Explain with numbers.", f"With the second worker. The first one adds {mp[0]} units, and the second one adds only {mp[1]}."),
        ("Calculate the marginal revenue product of the third worker.", f"The third worker adds {tp[2]} − {tp[1]} = {mp[2]} units. {mp[2]} × {usd(p)} = {usd(mp[2] * p)}."),
        ("How many workers should be hired to maximize profit? Explain with marginal analysis.", f"{q} workers. Worker number {q} brings {usd(hi)}, which is at least the wage of {usd(c)}, and worker number {q + 1} would bring only {usd(lo)}."),
        ("Calculate the economic profit with this number of workers.", f"Revenue is {tp[q - 1]} × {p} = {usd(tp[q - 1] * p)}. Costs are {q} × {c} + {fc} = {usd(c * q + fc)}. Profit is {usd(pr)}."),
        ("Draw two graphs side by side: the labor market and the firm. Show the market wage, the demand for labor of the firm, the supply of labor to the firm, and the number of workers that it hires.", f"In the market graph demand for labor slopes downward and supply slopes upward; they cross at {usd(c)}. In the graph of the firm the supply of labor is a horizontal line at {usd(c)}, which is also the marginal factor cost. The demand is the marginal revenue product curve, which slopes downward. They meet at {q} workers."),
        (f"The price of the product rises to {usd(p2)}. How many workers will the firm hire now? Show this change on your graph.", f"{q2}. The marginal revenue products become {', '.join(usd(m * p2) for m in mp)}, and the wage is still {usd(c)}. The demand for labor of the firm shifts to the right."),
        ("Many new workers come to this labor market. What happens to the market wage and to employment in this firm? Explain.", "Supply of labor in the market increases, so the wage falls. The horizontal line of the firm shifts down, and the firm hires more workers, because more of them now bring at least as much as they cost.")],
        ["(a) The second worker, with the two marginal products", f"(b) {usd(mp[2] * p)} with the calculation", f"(c) {q} workers", "(c) Compares the marginal revenue product with the wage", f"(d) {usd(pr)} with revenue and all costs", "(e) The market graph with the equilibrium wage", "(e) A horizontal supply of labor to the firm at the market wage, and MRP as its demand", f"(f) {q2} workers", "(f) The demand for labor of the firm shifts to the right", "(g) The wage falls, and the firm hires more workers"])

@tpl("ns_game", 3)
def _(R):
    d, m = R.choice(DUO), game(R); a, b, x, y = dom(m); n = nash(m)
    if len(n) != 1 or (x is None) == (y is None): return None
    r, c = n[0]; i = 0 if x is not None else 1; me, ot = d[i], d[1 - i]; s = x if i == 0 else y; v = lambda z, k: m[z][k][0] if i == 0 else m[k][z][1]; need = max(v(s, k) - v(1 - s, k) for k in (0, 1)); o2 = 1 - s; sub = need + R.choice([5, 10]); al = [(p, q) for p in (0, 1) for q in (0, 1)]; best = (b if i == 0 else a)[o2]
    return task(f"Two firms, {d[0]} and {d[1]}, decide at the same time and do not cooperate. The table shows their daily profits in dollars. The first number in each cell is the profit of {d[0]}, and the second is the profit of {d[1]}.\n\n{gt(d, m)}", [
        (f"If {d[1]} chooses {d[2]}, what is the best choice of {d[0]}? Explain with numbers.", f"{up(d[2 + a[0]])}: {d[0]} gets {m[a[0]][0][0]}, and with the other choice it would get {m[1 - a[0]][0][0]}."),
        ("Which firm has a dominant strategy? Explain with numbers.", f"{me}. Its dominant strategy is {d[2 + s]}: it gets {v(s, 0)} and not {v(1 - s, 0)} if {ot} chooses {d[2]}, and {v(s, 1)} and not {v(1 - s, 1)} if {ot} chooses {d[3]}. {ot} has none, because its best choice depends on the choice of {me}."),
        ("Identify the Nash equilibrium and the profits of both firms in it.", f"{d[0]} chooses {d[2 + r]}, and {d[1]} chooses {d[2 + c]}. {d[0]} gets {usd(m[r][c][0])}, and {d[1]} gets {usd(m[r][c][1])}."),
        (f"The government pays {usd(sub)} a day to {me} if it chooses {d[2 + o2]}. What is the new Nash equilibrium? Explain.", f"With the subsidy {d[2 + o2]} brings {me} {v(o2, 0) + sub} and not {v(s, 0)}, or {v(o2, 1) + sub} and not {v(s, 1)}. Now it is the dominant strategy of {me}. The best answer of {ot} is {d[2 + best]}. So {me} chooses {d[2 + o2]}, and {ot} chooses {d[2 + best]}.")],
        [f"(a) {up(d[2 + a[0]])}, with the two numbers", f"(b) {me}, and its strategy is “{d[2 + s]}”", "(b) The comparison for both choices of the other firm", "(c) The equilibrium with both profits", "(d) The new equilibrium, with the effect of the subsidy shown in numbers"])
@tpl("ns_util", 2)
def _(R):
    (g1, g2) = R.choice([("books", "tickets"), ("sandwiches", "juices"), ("comics", "stickers"), ("pizzas", "salads"), ("rides", "ice creams")]); p1, p2 = R.sample([1, 2, 3, 4, 5], 2); k = R.randint(4, 7); q1, q2 = R.randint(2, 4), R.randint(2, 4)
    def col(p, q): 
        a = [0] * 5; a[q - 1] = k * p
        for i in range(q - 2, -1, -1): a[i] = a[i + 1] + R.randint(1, 3) * p
        for i in range(q, 5): a[i] = a[i - 1] - R.randint(1, 2) * p
        return a
    m1, m2 = col(p1, q1), col(p2, q2); I = p1 * q1 + p2 * q2; n = R.choice(NAMES)
    if min(m1 + m2) <= 0: return None
    return task(f"{n} spends all of {usd(I)} on {g1} and {g2}. One unit of {g1} costs {usd(p1)}, and one unit of {g2} costs {usd(p2)}. The table shows the marginal utility of each unit.\n\n{table(['unit', g1, g2], [(i + 1, m1[i], m2[i]) for i in range(5)])}".replace(f"One unit of {g1} costs", f"The price of {g1} is").replace(f"and one unit of {g2} costs", f"and the price of {g2} is"), [
        (f"What is the total utility of three units of {g1}?", f"{m1[0]} + {m1[1]} + {m1[2]} = {sum(m1[:3])}."),
        (f"Which combination maximizes the utility of {n}? Explain with marginal analysis.", f"{q1} units of {g1} and {q2} units of {g2}. The last dollar gives the same utility for both goods: {m1[q1 - 1]} : {p1} = {k} and {m2[q2 - 1]} : {p2} = {k}. All the income is spent: {q1} × {p1} + {q2} × {p2} = {I}."),
        (f"Suppose {n} has bought {q1 - 1} units of {g1} and spends the rest on {g2}. Should more or fewer units of {g1} be bought? Explain.", f"More. The next unit of {g1} gives {m1[q1 - 1]} : {p1} = {k} per dollar, while the units of {g2} after number {q2} give less than {k} per dollar."),
        (f"The price of {g1} rises. Everything else stays the same. Use the substitution effect to explain what happens to the quantity of {g1} that {n} buys.", f"It falls. {up(g1)} are now more expensive compared with {g2}, so each dollar spent on them gives less utility, and {n} replaces some of them with {g2}.")],
        [f"(a) {sum(m1[:3])}", f"(b) {q1} units of {g1} and {q2} units of {g2}", "(b) Equal marginal utility per dollar, with numbers", "(c) More, with the comparison of utility per dollar", "(d) The quantity falls, because the good is now relatively more expensive"])
@tpl("ns_tax", 3)
def _(R):
    b, d = R.choice([(1, 1), (1, 2), (2, 1), (1, 3), (3, 1)]); k = R.randint(2, 6); q = k + R.randint(4, 14); c = R.randint(1, 10); a = c + (b + d) * q; t = (b + d) * k; p = a - b * q; q2 = q - k; pb = a - b * q2; ps = pb - t; g = R.choice(["notebooks", "caps", "umbrellas", "lamps", "candles", "mugs"])
    return task(f"In the perfectly competitive market for {g} demand is $P = {inv(a, b, -1)}$ and supply is $P = {inv(c, d, 1)}$, where $P$ is the price in dollars and $Q$ is the quantity in thousands. The government puts a tax of {usd(t)} on each unit, and sellers pay it. {S_}", [
        ("Calculate the equilibrium price and quantity before the tax.", f"${inv(a, b, -1)} = {inv(c, d, 1)}$ gives $Q = {q}$ thousand, and $P = {p}$ dollars."),
        ("Calculate the price that buyers pay after the tax.", f"Supply with the tax is $P = {inv(c + t, d, 1)}$. It crosses demand at $Q = {q2}$ thousand. Buyers pay {a} − {b * q2} = {usd(pb)}."),
        ("Calculate the tax revenue of the government.", f"{usd(t)} × {q2} thousand = {usd(t * q2)} thousand."),
        ("Calculate the deadweight loss of the tax.", f"{usd(t)} × ({q} − {q2}) : 2 = {usd(F(t * k, 2))} thousand."),
        ("Who bears the larger part of the tax, buyers or sellers? Explain with numbers.", f"Buyers pay {pb - p} dollars more than before, and sellers keep {usd(ps)}, which is {p - ps} dollars less than before. " + ("Each side bears one half." if pb - p == p - ps else f"{'Buyers' if pb - p > p - ps else 'Sellers'} bear the larger part, because {'demand' if pb - p > p - ps else 'supply'} is less elastic."))],
        [f"(a) Q = {q} thousand and P = {usd(p)}", f"(b) {usd(pb)}", f"(c) {usd(t * q2)} thousand", f"(d) {usd(F(t * k, 2))} thousand", "(e) The correct comparison of the two parts"])
@tpl("ns_trade", 3)
def _(R):
    g = R.choice(["sugar", "steel", "cotton", "rice", "coal"]); b, d = R.choice([(1, 1), (2, 1), (1, 2), (2, 2)]); w = R.randint(4, 10); t = R.randint(1, 4); e = w + t + R.randint(2, 5); q0 = R.randint(20, 40); D = lambda p: q0 + b * (e - p); S = lambda p: q0 - d * (e - p)
    if S(w) <= 0: return None
    im, im2 = D(w) - S(w), D(w + t) - S(w + t); A, B = R.sample(LANDS, 2)
    return task(f"{A} is a small country that buys {g} at the world price of {usd(w)} a ton. Its domestic demand and supply, in thousands of tons, are\n\n{table(['price', 'quantity demanded', 'quantity supplied'], [(usd(p), D(p), S(p)) for p in range(w, e + 1)])}\n\n{S_}", [
        (f"How many tons does {A} import at the world price?", f"{D(w)} − {S(w)} = {im} thousand tons."),
        (f"The government puts a tariff of {usd(t)} on each ton. What is the new quantity of imports?", f"The domestic price rises to {usd(w + t)}. Imports are {D(w + t)} − {S(w + t)} = {im2} thousand tons."),
        ("Calculate the revenue from the tariff.", f"{usd(t)} × {im2} thousand = {usd(t * im2)} thousand."),
        ("What happens to the surplus of domestic producers and to the surplus of domestic consumers because of the tariff? Explain.", f"Producer surplus increases: local firms sell more ({S(w + t)} in place of {S(w)} thousand tons) at a higher price. Consumer surplus decreases: people buy less and pay more."),
        ("Calculate the deadweight loss of the tariff.", f"There are two triangles: {usd(t)} × ({S(w + t)} − {S(w)}) : 2 + {usd(t)} × ({D(w)} − {D(w + t)}) : 2 = {usd(F(t * (im - im2), 2))} thousand.")],
        [f"(a) {im} thousand tons", f"(b) {im2} thousand tons", f"(c) {usd(t * im2)} thousand", "(d) Producer surplus increases, and consumer surplus decreases, with a reason", f"(e) {usd(F(t * (im - im2), 2))} thousand"])
@tpl("ns_ext", 3)
def _(R):
    neg = R.random() < .5; b, d = R.choice([(1, 1), (1, 2), (2, 1), (1, 3), (3, 1)]); k = R.randint(2, 5); e = (b + d) * k; q = k + R.randint(3, 12); c = R.randint(1, 8); a = c + (b + d) * q; o = q - k if neg else q + k; p = a - b * q
    if a - b * o <= 0: return None
    g, h = R.choice([("leather", "Production pollutes a river"), ("cement", "Production fills the air with dust"), ("paint", "Production harms the lungs of people who live nearby")] if neg else [("flu vaccinations", "Each of them also protects people who are not vaccinated"), ("courses of first aid", "Each of them also helps strangers in an accident"), ("trees in private gardens", "Each of them also cleans the air for the neighbors")]); W = f" and causes damage of {usd(e)} per unit" if neg else f", and the benefit for others is {usd(e)} per unit"
    return task(f"The market for {g} is perfectly competitive. {h}{W}. Private demand is $P = {inv(a, b, -1)}$, and private marginal cost is $P = {inv(c, d, 1)}$, with prices in dollars. {S_}", [
        ("Calculate the market quantity and the market price.", f"${inv(a, b, -1)} = {inv(c, d, 1)}$ gives $Q = {q}$ and $P = {p}$ dollars."),
        ("Calculate the quantity that is efficient for society.", (f"Marginal social cost is $P = {inv(c + e, d, 1)}$. It crosses demand at $Q = {o}$." if neg else f"Marginal social benefit is $P = {inv(a + e, b, -1)}$. It crosses marginal cost at $Q = {o}$.")),
        ("Calculate the deadweight loss in the market without any policy.", f"{usd(e)} × {k} : 2 = {usd(F(e * k, 2))}."),
        ("Which tax or subsidy for each unit would lead to the efficient quantity?", f"A {'tax' if neg else 'subsidy'} of {usd(e)} for each unit, which is equal to the marginal external {'cost' if neg else 'benefit'}."),
        (f"In place of this policy the government {'takes the same total sum from all firms as a fixed yearly fee' if neg else 'gives each firm a fixed sum once a year'}. Will the market reach the efficient quantity in the short run? Explain.", "No. A fixed sum does not change marginal cost or marginal benefit, so the market quantity stays the same.")],
        [f"(a) Q = {q} and P = {usd(p)}", f"(b) {o}, with marginal social {'cost' if neg else 'benefit'}", f"(c) {usd(F(e * k, 2))}", f"(d) A {'tax' if neg else 'subsidy'} of {usd(e)} per unit", "(e) No, because marginal cost does not change"])
@tpl("ns_monops", 3)
def _(R):
    b, d = R.choice([(1, 1), (2, 2)]); m = R.choice([2, 4, 6, 8]); n = m * (b + d) // (b + d) * 2; c = R.randint(2, 9); a = c + (b + 2 * d) * n; lc = F(a - c, b + d); wm = c + d * n
    if lc.denominator > 1: return None
    wc = c + d * lc; w = R.choice(["A mine", "A hospital", "A sugar factory", "A fish factory"]); pl = R.choice(["a remote town", "an island", "a mountain valley"])
    return task(f"{w} is the only employer in {pl}. Its marginal revenue product of labor is $MRP = {inv(a, b, -1).replace('Q', 'L')}$. The supply of labor is $W = {inv(c, d, 1).replace('Q', 'L')}$, and the marginal factor cost is $MFC = {inv(c, 2 * d, 1).replace('Q', 'L')}$. Wages are in dollars per hour. {S_}", [
        ("Draw a graph with the supply of labor, the marginal factor cost, and the marginal revenue product. Mark the number of workers and the wage.", "Supply slopes upward. Marginal factor cost starts at the same point and lies above supply. Marginal revenue product slopes downward. The number of workers is found where MFC crosses MRP, and the wage is read from the supply curve at this number."),
        ("Calculate the number of workers and the wage.", f"${inv(a, b, -1).replace('Q', 'L')} = {inv(c, 2 * d, 1).replace('Q', 'L')}$ gives $L = {n}$. The wage is {c} + {d * n} = {usd(wm)}."),
        ("Why is the marginal factor cost higher than the wage?", "To attract one more worker the firm has to raise the wage, and it pays the higher wage to all the workers that it already has."),
        (f"The government sets a minimum wage of {usd(wc)}. How many workers will be hired? Explain.", f"{dec(lc)}. Up to this number one more worker now costs just {usd(wc)}. Marginal revenue product is equal to {usd(wc)} at $L = {dec(lc)}$, and this many people want to work at this wage. Employment grows from {n} to {dec(lc)}.")],
        ["(a) MFC above supply, and MRP that slopes downward", "(a) The number of workers where MFC = MRP, and the wage on the supply curve", f"(b) {n} workers and {usd(wm)}", "(c) The higher wage has to be paid to all workers", f"(d) {dec(lc)} workers, because the marginal factor cost is now equal to the minimum wage"])
@tpl("ns_ctrl", 2)
def _(R):
    fl = R.random() < .5; k1, k2 = R.choice([(10, 20), (20, 10), (10, 10), (20, 20), (20, 30), (30, 20)]); p = R.randint(8, 16); q = R.randrange(120, 260, 20); x = R.randint(2, 4); g = R.choice(["hotel rooms", "umbrellas", "melons", "bus tickets", "caps", "roses"]); P = list(range(p - 4, p + 5, 1)); D = lambda z: q - k1 * (z - p); S = lambda z: q + k2 * (z - p); pc = p + x if fl else p - x; gap = abs(D(pc) - S(pc)); tr = min(D(pc), S(pc))
    pb = p + F(q - tr, k1); psl = p - F(q - tr, k2); dw = F((q - tr), 2) * (pb - psl)
    if S(P[0]) <= 0 or not (nice(pb) and nice(psl) and nice(dw)): return None
    return task(f"The table shows the perfectly competitive market for {g}.\n\n{table(['price', 'quantity demanded', 'quantity supplied'], [(usd(z), D(z), S(z)) for z in P])}\n\n{S_}", [
        ("Identify the equilibrium price and quantity.", f"At {usd(p)} both quantities are {q}."),
        (f"The government sets a price {'floor' if fl else 'ceiling'} of {usd(pc)}. Is there a shortage or a surplus, and how large is it?", f"A {'surplus' if fl else 'shortage'}: at {usd(pc)} the quantity demanded is {D(pc)}, and the quantity supplied is {S(pc)}. The difference is {gap} units."),
        ("How many units are bought and sold now?", f"{tr}: the smaller of the two quantities."),
        ("Calculate the deadweight loss. Assume that demand and supply are straight lines.", f"For unit number {tr} buyers would pay {usd(pb)}, and sellers would accept {usd(psl)}. The loss is ({dec(pb)} − {dec(psl)}) × ({q} − {tr}) : 2 = {usd(dw)}."),
        (f"The {'floor' if fl else 'ceiling'} is changed to {usd(p - 1 if fl else p + 1)}. What is the market price now? Explain.", f"{usd(p)}. A price {'floor below' if fl else 'ceiling above'} the equilibrium price does not bind, because the market price is allowed.")],
        [f"(a) {usd(p)} and {q} units", f"(b) A {'surplus' if fl else 'shortage'} of {gap} units", f"(c) {tr} units", f"(d) {usd(dw)}", f"(e) {usd(p)}, because the {'floor' if fl else 'ceiling'} does not bind"])
@tpl("ns_gain", 2)
def _(R):
    A, B = R.sample(LANDS, 2); x, y = R.choice([("rice", "cloth"), ("fish", "wool"), ("wheat", "timber"), ("tea", "salt"), ("corn", "leather")]); u, v, r, s = R.choice([10, 20, 30, 40, 60]), R.choice([10, 20, 30, 40, 60, 80, 90, 120]), R.choice([10, 20, 30, 40, 60]), R.choice([10, 20, 30, 40, 60, 80, 90, 120]); oa, ob = F(v, u), F(s, r)
    if oa == ob or not (nice(oa, 2) and nice(ob, 2)) or min(oa, ob) < F(1, 2): return None
    lo, hi = (A, B) if oa < ob else (B, A); l, h = min(oa, ob), max(oa, ob); mid = (l + h) / 2
    if not nice(mid): return None
    ab = A if u > r else B if r > u else None; out = h + R.choice([1, 2])
    return task(f"With all its resources {A} can make {u} tons of {x} or {v} tons of {y} a day, and {B} can make {r} tons of {x} or {s} tons of {y}. Opportunity costs are constant. {S_}", [
        (f"Which country has an absolute advantage in {x}?" , (f"{ab}, because it can make more {x} with all its resources." if ab else f"Neither, because both can make {u} tons.")),
        (f"Calculate the opportunity cost of one ton of {x} in {A}.", f"{v} : {u} = {qty(oa, 'tons of ' + y)}."),
        (f"Which country should specialize in {x}? Explain.", f"{lo}. Its opportunity cost is {qty(l, 'tons of ' + y)}, and in {hi} it is {dec(h)}. So {lo} has the comparative advantage in {x}."),
        (f"Would both countries gain if one ton of {x} were traded for {qty(mid, 'tons of ' + y)}? Explain.", f"Yes. {lo} receives more than its own cost of {dec(l)}, and {hi} pays less than its own cost of {dec(h)}."),
        (f"Would {hi} agree to pay {qty(out, 'tons of ' + y)} for one ton of {x}? Explain.", f"No. It can make a ton of {x} itself at a cost of only {qty(h, 'tons of ' + y)}.")],
        [f"(a) {ab or 'Neither country'}", f"(b) {qty(oa, 'tons of ' + y)}", f"(c) {lo}, with the two opportunity costs", "(d) Yes, because the price lies between the two opportunity costs", "(e) No, because its own opportunity cost is lower"])
@tpl("ns_elast", 2)
def _(R):
    p1 = R.choice([4, 5, 6, 8, 10, 12, 15, 20]); dp = R.choice([10, 20, 25, 50]); e = R.choice([F(1, 2), F(2, 5), F(3, 2), 2, F(5, 2), F(4, 5), 3]); q1 = R.choice([100, 200, 400, 1000]); dq = e * dp; p2 = F(p1 * (100 + dp), 100); q2 = F(q1) * (100 - dq) / 100
    if not nice(p2) or dq >= 90 or q2.denominator > 1 or dq.denominator > 1: return None
    g, h = R.choice([("movie tickets", "popcorn"), ("printers", "ink"), ("tea", "honey"), ("phones", "phone cases"), ("skis", "ski boots")]); cr = R.choice([F(1, 2), F(1, 5), F(2, 5)]); dh = cr * dp; inc = e > 1; r1, r2 = p1 * q1, p2 * q2; y = R.choice([5, 10]); ie = R.choice([2, 3, F(1, 2)]) * R.choice([1, -1]); dy = ie * y
    if dh.denominator > 1 or dy.denominator > 1 or inc != (r2 < r1) or r1 == r2: return None
    return task(f"The price of {g} rises by {dp}%, from {usd(p1)} to {usd(p2)}. The quantity demanded falls by {dec(dq)}%, from {q1} to {dec(q2)} units a day, and the quantity of {h} demanded at every price falls by {dec(dh)}%. {S_}", [
        (f"Calculate the price elasticity of demand for {g} from the given percentages. Is demand elastic or inelastic?", f"−{dec(dq)}% : {dp}% = −{dec(e)}. In absolute value this is {dec(e)}, so demand is {'elastic' if inc else 'inelastic'}."),
        (f"Calculate the change of total revenue from {g}.", f"Before: {p1} × {q1} = {usd(r1)}. After: {dec(p2)} × {dec(q2)} = {usd(r2)}. Revenue {'falls' if r2 < r1 else 'rises' if r2 > r1 else 'does not change'}" + (f" by {usd(abs(r2 - r1))}." if r1 != r2 else ".")),
        (f"Calculate the cross-price elasticity between the price of {g} and the demand for {h}. Are the goods substitutes or complements?", f"−{dec(dh)}% : {dp}% = −{dec(cr)}. It is negative, so they are complements."),
        (f"When incomes grow by {y}%, the demand for {h} {'rises' if dy > 0 else 'falls'} by {dec(abs(dy))}%. Are {h} a normal or an inferior good? Explain with a number.".replace("Are ink a", "Is ink a").replace("Are popcorn a", "Is popcorn a").replace("Are honey a", "Is honey a"), f"The income elasticity is {dec(dy)}% : {y}% = {dec(ie)}. It is {'positive, so the good is normal' if ie > 0 else 'negative, so the good is inferior'}."),
        (f"Would demand for {g} be more elastic or less elastic over a period of several years? Explain.", "More elastic. With more time people find other goods and change their habits.")],
        [f"(a) −{dec(e)} (or {dec(e)} in absolute value): {'elastic' if inc else 'inelastic'}", f"(b) Revenue {'falls' if r2 < r1 else 'rises'} from {usd(r1)} to {usd(r2)}", f"(c) −{dec(cr)}: complements", f"(d) {dec(ie)}: {'normal' if ie > 0 else 'inferior'}", "(e) More elastic, because there is more time to find substitutes"])
@tpl("ns_public", 2)
def _(R):
    ns = R.sample(NAMES, 3); u = [sorted(R.sample(range(4, 30), 4), reverse=True) for _i in range(3)]; tot = [sum(x[j] for x in u) for j in range(4)]; c = R.randint(tot[3] + 1, tot[1] - 1); q = sum(t > c for t in tot); al = sum(u[0][j] > c for j in range(4)); g = R.choice(["lamps in their common yard", "benches in their common garden", "flower beds in front of their house"])
    if c in tot or max(x[0] for x in u) >= c: return None
    b = sum(tot[:q]) - c * q
    return task(f"{ns[0]}, {ns[1]}, and {ns[2]} are the only people who use {g}. Everybody uses each unit, and nobody can be kept away. One unit costs {usd(c)}. The table shows the marginal benefit for each person.\n\n{table(['unit', *ns], [(j + 1, *(usd(x[j]) for x in u)) for j in range(4)])}\n\n{S_}", [
        ("Explain why this is a public good.", "It is nonrival: one person's use does not leave less for the others. It is nonexcludable: those who do not pay cannot be kept away."),
        ("Calculate the marginal social benefit of the second unit.", f"{u[0][1]} + {u[1][1]} + {u[2][1]} = {usd(tot[1])}."),
        ("What number of units is efficient? Explain with marginal analysis.", f"{q}. The sums of the benefits are {', '.join(usd(t) for t in tot)}. They are greater than {usd(c)} up to unit number {q}."),
        ("How many units would be bought if each person decided alone? Explain.", f"None. Even the first unit is worth at most {usd(max(x[0] for x in u))} to one person, which is less than {usd(c)}. Each would wait for the others to pay."),
        ("Calculate the total net benefit for the three people at the efficient number of units.", f"The benefits are {' + '.join(str(t) for t in tot[:q])}{' = ' + usd(sum(tot[:q])) if q > 1 else ' dollars'}. The cost is {q} × {c} = {usd(c * q)}. The net benefit is {usd(b)}.")],
        ["(a) Nonrival and nonexcludable, with an explanation", f"(b) {usd(tot[1])}", f"(c) {q}, with the sum of benefits compared with the cost", "(d) None, because of the free-rider problem", f"(e) {usd(b)}"])
