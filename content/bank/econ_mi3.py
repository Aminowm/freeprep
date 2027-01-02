"""AP Microeconomics, part 3: imperfect competition, factor markets, market failure, and the role of government."""
from .econ import *
from .econ_mi import inv
from .econ_mi2 import FIRM

# ======== Monopoly ========
MONO = ["the only railroad between two cities", "the only producer of a patented medicine", "the only cable network of an island", "the only ferry to an island", "the only supplier of gas in a region", "the only owner of a mineral spring", "the only airport of a region"]
@tpl("m41_lin", 3)
def _(R):
    b = R.choice([1, 2, F(1, 2)]); q = R.randint(3, 15) * (2 if b == F(1, 2) else 1); c = R.randint(2, 20); a = c + 2 * b * q; p = a - b * q; fc = R.choice([0, 0, 5, 10, 15, 20]); w = R.choice(["q", "p", "pr", "dwl", "eff"]); pr = (p - c) * q - fc; e = (a - c) / b
    if w == "pr" and pr <= 0: return None
    s = f"The demand for the product of a monopoly is $P = {inv(a, b, -1)}$. Its marginal cost is always {usd(c)}" + (f", and its fixed cost is {usd(fc)}. " if fc else ", and it has no fixed cost. "); m = f"Marginal revenue is $MR = {inv(a, 2 * b, -1)}$. It is equal to {c} at $Q = {dec(q)}$. "
    if w == "q": return num(R, s + "What output gives the largest profit?", q, [e, a / b if nice(a / b) else None, a / (2 * b) if nice(a / (2 * b)) else None, q + 1, p], m)
    if w == "p": return num(R, s + "What price does the monopoly charge?", p, [c, a, a - 2 * b * q + 1, p - b, a / 2, p + c], m + f"The price is read from the demand curve: {dec(a)} − {dec(b * q)} = {usd(p)}.", usd)
    if w == "pr": return num(R, s + "What is the largest profit?", pr, [(p - c) * q + (fc or 2 * c), p * q - fc, (a - c) * q - fc, (p - c) * e - fc, p * q], m + f"The price is {usd(p)}. Profit is ({dec(p)} − {c}) × {dec(q)}{f' − {fc}' if fc else ''} = {usd(pr)}.", usd)
    if w == "dwl": return num(R, s + "How large is the deadweight loss if the monopoly charges one price?", (p - c) * (e - q) / 2, [(p - c) * q, (p - c) * (e - q), (a - c) * e / 2, (a - p) * q, (p - c) * (e - q) / 4], m + f"The price is {usd(p)}, and the efficient output, where the price is equal to marginal cost, is {dec(e)}. The loss is {dec(p - c)} × {dec(e - q)} : 2 = {usd((p - c) * (e - q) / 2)}.", usd)
    return num(R, s + "Which output is efficient for society?", e, [q, a / b if nice(a / b) else None, e + q, e - 1, a], f"At the efficient output the price is equal to marginal cost: ${inv(a, b, -1)} = {c}$, so $Q = {dec(e)}$. The monopoly itself would choose {dec(q)}.")
@tpl("m41_mr", 1)
def _(R):
    d = R.choice([1, 2, 3, 4, 5]); p0 = R.randint(6 * d + 2, 50); i = R.randint(2, 6); P = [p0 - d * j for j in range(6)]; v = P[i - 1] * i - P[i - 2] * (i - 1); od = {2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth"}[i]
    return num(R, f"The table shows the demand for the product of a monopoly that charges one price.\n\n{table(['price', 'quantity'], [(usd(P[j]), j + 1) for j in range(6)])}\n\nWhat is the marginal revenue of the {od} unit?", v, [P[i - 1], P[i - 1] * i, P[i - 2], d, P[i - 1] * i - P[i - 2]], f"Total revenue is {P[i - 2]} × {i - 1} = {usd(P[i - 2] * (i - 1))} for {i - 1} {'unit' if i == 2 else 'units'} and {P[i - 1]} × {i} = {usd(P[i - 1] * i)} for {i}. The difference is {usd(v)}. It is less than the price, because the price of the other units has to be cut as well.", usd, neg=True)
@tpl("m41_max", 2)
def _(R):
    d = R.choice([1, 2, 3, 4]); p0 = R.randint(7 * d + 4, 45); P = [p0 - d * j for j in range(7)]; mr = [P[j] * (j + 1) - (P[j - 1] * j if j else 0) for j in range(7)]; c = R.randint(2, p0 - 2 * d); q = sum(m >= c for m in mr)
    if c in mr or q in (0, 7): return None
    t = table(["price", "quantity"], [(usd(P[j]), j + 1) for j in range(7)]); ask = R.random() < .6; ec = sum(p >= c for p in P)
    s = f"{up(R.choice(MONO))} charges one price. Its marginal cost is always {usd(c)}.\n\n{t}\n\n"
    if ask: return num(R, s + "Which price gives the largest profit?", P[q - 1], [c, P[q] if q < 7 else None, P[q - 2] if q > 1 else None, mr[q - 1], P[min(6, ec - 1)], P[0], P[6]], f"The marginal revenues are {', '.join(dec(m) for m in mr)}. They are at least {usd(c)} up to unit number {q}, and {q} units can be sold at {usd(P[q - 1])}.", usd)
    return num(R, s + "What is the profit per day at the best price if the fixed cost is zero and the table is for one day?", (P[q - 1] - c) * q, [P[q - 1] * q, (P[q - 1] - c), (P[0] - c) * q, (P[q] - c) * (q + 1) if q < 7 else None, (P[q - 1] - c) * 7], f"The best output is {q} at {usd(P[q - 1])}. Profit is ({P[q - 1]} − {c}) × {q} = {usd((P[q - 1] - c) * q)}.", usd)
@tpl("m41_graph", 2)
def _(R):
    c, q = R.choice([(2, 3), (2, 4), (3, 3), (4, 3), (2, 5), (4, 4), (6, 3), (3, 4), (2, 6), (3, 6), (5, 4), (4, 5), (6, 4), (5, 3)]); a = c + 2 * q; p = a - q; e = a - c; w = R.choice(["price", "output", "eff", "profit", "cs"]); k = R.choice([1, 10, 100]); un = {1: "units", 10: "tens of units", 100: "hundreds of units"}[k]
    g = graph((0, a + 1), (0, a + 1), [[(0, a), (a, 0)], [(0, a), (F(a, 2), 0)], [(0, c), (a + 1, c)]], [(a - c - 1.9, c + 1.9, "D"), (F(a - c, 2) - .9, c + 1.8, "MR"), (a + .4, c, "MC = ATC")]); s = f"The graph shows a monopoly that charges one price, with the quantity in {un}. "; m = f"MR crosses MC at {q * k} units. "
    if w == "price": return num(R, s + "What price does it charge?", p, [c, a, F(a, 2), p + 1, p - 1], m + f"At this quantity the demand curve shows a price of {usd(p)}.", usd, g=g)
    if w == "output": return num(R, s + "How many units does it sell?", q * k, [e * k, F(a, 2) * k, a * k, (q + 1) * k, (q - 1) * k], m + "This is the output with the largest profit.", whole=True, g=g)
    if w == "eff": return num(R, s + "How many units would be efficient for society?", e * k, [q * k, F(a, 2) * k, a * k, (e - 1) * k, (q + 1) * k], f"Demand crosses MC at {e * k} units. There the value of the last unit is equal to its cost.", whole=True, g=g)
    if w == "profit": return num(R, s + "What is its economic profit?", (p - c) * q * k, [p * q * k, (a - c) * q * k, (p - c) * k, (p - c) * q * k / F(2), (p - c) * e * k], m + f"The price is {usd(p)}, and ATC is {usd(c)}. Profit is {p - c} × {q * k} = {usd((p - c) * q * k)}.", usd, g=g)
    return num(R, s + "What is the consumer surplus?", F((a - p) * q * k, 2), [(a - p) * q * k, F((a - c) * e * k, 2), p * q * k, (p - c) * q * k * 2, F((a - p) * k, 2)], m + f"The price is {usd(p)}. Consumer surplus is ({a} − {p}) × {q * k} : 2 = {usd(F((a - p) * q * k, 2))}.", usd, g=g)
@tpl("m41_event", 2)
def _(R):
    w = R.choice(MONO); ps = ["its output", "its price", "its profit"]; E = [("The government takes a fixed yearly fee from it", (0, 0, -1), "A fixed cost does not change marginal cost, so the best output and price stay the same."), ("The rent for its office falls", (0, 0, 1), "A fixed cost does not change marginal cost, so the best output and price stay the same."), ("The government puts a tax on each unit that it sells", (-1, 1, -1), "Marginal cost is higher, so it meets marginal revenue at a smaller output, and the price is read from demand."), ("The wages of its workers rise", (-1, 1, -1), "Marginal cost is higher, so it meets marginal revenue at a smaller output, and the price is read from demand."), ("A new technology lowers its marginal cost", (1, -1, 1), "Marginal cost is lower, so it meets marginal revenue at a larger output, which can be sold only at a lower price.")]
    t, c, y = R.choice(E); pool = [x for x in [(0, 0, -1), (0, 0, 1), (-1, 1, -1), (1, -1, 1), (-1, -1, -1), (1, 1, -1)] if x != c]
    return mc(f"{t}: this happens to {w}, a monopoly that earns a large profit. What changes?", say(ps, c), [say(ps, x) for x in R.sample(pool, 4)], y, key=t + w)
deck5("m41_deck", 2, """
Why is the marginal revenue of a monopoly with one price less than its price? | To sell one more unit, it has to lower the price of all units | Its marginal cost grows ;; The government takes a part of the price ;; Its demand curve is horizontal ;; Buyers bargain for each unit | The new unit brings its price, but the revenue from the other units becomes smaller.
Which of these is a barrier to entry? | A patent for a medicine | A horizontal demand curve ;; A low cost of starting a business ;; A product that is the same in all firms ;; A large number of buyers | A patent forbids other firms to make the same product for some years.
What is a natural monopoly? | A market where one firm can supply everybody at a lower average cost than several firms could | A firm that sells natural products ;; A market where the government owns all firms ;; A firm with a patent ;; A market with many small firms | Large economies of scale, as with water pipes, make a second network wasteful.
A regulator wants a natural monopoly to produce the efficient output. Which price should it set? | A price equal to marginal cost | A price equal to average total cost ;; A price equal to average fixed cost ;; The price where marginal revenue is equal to marginal cost ;; A price of zero | The output is efficient where P = MC. A natural monopoly then has a loss, so it may need a subsidy.
A regulator sets the price of a natural monopoly equal to average total cost. What is the result? | Zero economic profit, and more output than without regulation | A loss for the firm at any output ;; The efficient output ;; A larger deadweight loss than without regulation ;; The same output as without regulation | This is the fair-return price. The deadweight loss becomes smaller but does not disappear.
In which part of a straight demand line does a monopoly with a positive marginal cost operate? | In the elastic part | In the inelastic part ;; At the point of unit elasticity ;; At the end where the price is zero ;; In any part | Marginal revenue is positive only where demand is elastic, and it has to be equal to a positive marginal cost.
Why does a monopoly cause a deadweight loss? | It makes less than the quantity where price is equal to marginal cost | It earns a profit ;; It pays too much for its inputs ;; It makes more than people want ;; It does not pay taxes | The profit itself is a transfer. The loss comes from units that are worth more than they cost but are not made.
Compared with a competitive market with the same costs, what does a monopoly with one price do? | It sells less at a higher price | It sells more at a higher price ;; It sells less at a lower price ;; It sells the same quantity at a higher price ;; It sells more at a lower price | The output is set where MR = MC and not where P = MC.
Can a monopoly have an economic loss? | Yes, if demand is so low that the price is below average total cost at every output | No, because it can set any price ;; No, because it has no competitors ;; Yes, but only if it does not maximize profit ;; No, because marginal revenue is below the price | A monopoly still depends on demand. Nobody has to buy at any price.
A monopoly sees that its marginal revenue is greater than its marginal cost. What should it do? | Lower its price and sell more | Raise its price and sell less ;; Raise its price and sell more ;; Change nothing ;; Close | One more unit adds to profit, but it can be sold only at a lower price.
""")
facts5("m41_facts", 1, "monopoly", """
+ The marginal revenue curve of a monopoly lies below its demand curve
+ A monopoly with one price makes less than the efficient output
+ A monopoly chooses the output where marginal revenue is equal to marginal cost
+ High barriers to entry allow a monopoly to keep its profit in the long run
+ A monopoly has no supply curve
+ A natural monopoly has an average total cost that falls over a large range of output
+ A fixed yearly fee does not change the output of a monopoly
- A monopoly can sell any quantity at any price it likes
- A monopoly charges the price where marginal revenue crosses marginal cost
- A monopoly with one price is allocatively efficient
- New firms quickly bring the profit of a monopoly to zero
- Marginal revenue of a monopoly is equal to its price
- A monopoly always earns an economic profit
- A monopoly maximizes its total revenue and not its profit
""")

# ======== Price discrimination ========
@tpl("m42_perf", 3)
def _(R):
    b = R.choice([1, 2, F(1, 2)]); n = R.randint(3, 12) * (2 if b == F(1, 2) else 1); c = R.randint(2, 15); a = c + 2 * b * n; e = 2 * n; pr = (a - c) * e / 2; one = (a - b * n - c) * n; w = R.choice(["q", "cs", "pr", "gain"])
    s = f"The demand for the product of a monopoly is $P = {inv(a, b, -1)}$. Its marginal cost is always {usd(c)}, and it has no fixed cost. It begins to practice perfect price discrimination. "
    if w == "q": return num(R, s + "How many units will it sell?", e, [n, a / b if nice(a / b) else None, e + n, F(e + n, 2), a], f"It sells each unit for the most that a buyer would pay, as long as this is at least {usd(c)}: ${inv(a, b, -1)} = {c}$ at $Q = {e}$. This is the efficient output.")
    if w == "cs": return num(R, s + "What will the consumer surplus be?", 0, [b * n * n / 2, pr, one, a - c], "Every buyer pays exactly the most that he or she would pay, so nothing is left as consumer surplus.", usd)
    if w == "pr": return num(R, s + "What will its profit be?", pr, [one, 2 * pr, a * e / 2, (a - c) * n / 2, one + b * n * n / 2], f"It sells {e} units and takes the whole area between demand and marginal cost: ({dec(a)} − {c}) × {e} : 2 = {usd(pr)}.", usd)
    return num(R, s + "By how much does its profit grow compared with one price for all?", pr - one, [pr, one, b * n * n / 2, (pr - one) * 3 / 4, pr + one], f"With one price it sells {n} units at {usd(a - b * n)} and earns {usd(one)}. With perfect discrimination it earns ({dec(a)} − {c}) × {e} : 2 = {usd(pr)}.", usd)
@tpl("m42_group", 2)
def _(R):
    x, y = sorted(R.sample(range(4, 31), 2)); n, m = R.randrange(10, 90, 10), R.randrange(10, 90, 10); c = R.choice([0, 0, 1, 2, 3]); low, high = (x - c) * (n + m), (y - c) * m; best = max(low, high); two_ = (x - c) * n + (y - c) * m; what, g1, g2 = R.choice([("A cinema", "students", "adults"), ("A museum", "children", "adults"), ("A swimming pool", "pensioners", "other visitors"), ("A zoo", "children", "adults"), ("A theater", "students", "other viewers")])
    if low == high or x <= c: return None
    s = f"{what} knows that {n} {g1} would pay at most {usd(x)} each, and {m} {g2} would pay at most {usd(y)} each. " + (f"One more visitor costs it {usd(c)}. " if c else "One more visitor costs it nothing. ")
    if R.random() < .5: return num(R, s + f"By how much does its profit grow if it charges the two groups different prices and not one price for all?", two_ - best, [two_, best, abs(low - high), two_ - min(low, high), (y - x) * n], f"The best single price is {usd(x) if low > high else usd(y)}, and it brings {usd(best)}. Two prices bring {n} × {x - c} + {m} × {y - c} = {usd(two_)}. The gain is {usd(two_ - best)}.", usd)
    return num(R, s + "It has to charge everybody the same price. Which price gives the largest profit?", x if low > high else y, [y if low > high else x, F(x + y, 2), c if c else y + 1, y - 1, x + 1], f"At {usd(x)} all {n + m} come, which brings {usd(low)}. At {usd(y)} only the {m} {g2} come, which brings {usd(high)}.", usd)
@tpl("m42_list", 1)
def _(R):
    ns = R.sample(NAMES, 5); v = sorted(R.sample(range(5, 60), 5), reverse=True); c = R.randint(3, 40)
    if c in v or sum(x > c for x in v) < 3: return None
    k = sum(x > c for x in v); pr = sum(x - c for x in v if x > c); one = max((v[i] - c) * (i + 1) for i in range(5)); z = list(zip(ns, v)); R.shuffle(z)
    return num(R, f"A photographer knows the most that each client would pay for a portrait. One portrait costs the photographer {usd(c)}.\n\n{table(['client', 'would pay'], [(n, usd(x)) for n, x in z])}\n\nWhat is the largest profit if each client can be charged a different price?", pr, [one, sum(x for x in v if x > c), sum(v) - 5 * c if sum(v) > 5 * c else None, max(v) - c, pr + c], f"Serve everybody who would pay more than {usd(c)}, and charge each the full amount: {' + '.join(str(x - c) for x in v if x > c)} = {usd(pr)}.", usd)
@tpl("m42_elast", 2)
def _(R):
    a, b = R.choice([("tourists", "local people"), ("business travelers", "families on vacation"), ("adults", "students"), ("weekday guests", "weekend guests"), ("buyers at home", "buyers abroad"), ("companies", "private persons")]); e1, e2 = R.sample([F(6, 5), F(3, 2), 2, F(5, 2), 3, 4, 5], 2); hi = a if e1 < e2 else b; lo = b if hi == a else a; w = R.choice(["A hotel", "An airline", "A software firm", "A car rental firm", "A theme park"])
    return mc(f"{w} with market power can charge two groups different prices. The price elasticity of demand, in absolute value, is {dec(e1)} for {a} and {dec(e2)} for {b}. The cost of serving each customer is the same. Who should pay the higher price?", f"{up(hi)}, because their demand is less elastic", [f"{up(lo)}, because their demand is more elastic", f"{up(hi)}, because their demand is more elastic", "Both groups should pay the same price, because the cost is the same", f"{up(lo)}, because their demand is less elastic"], f"The group that reacts less to the price, {hi}, can be charged more.")
sets5("m42_sets", 1, """
price discrimination : a cinema sells cheaper tickets to students ; an airline charges less for the same seat if the ticket is bought months ahead ; a museum lets pensioners in at half price ; a shop gives a discount to those who bring a coupon ; a software firm sells the same program cheaper to schools
a difference in price that is **not** price discrimination : large eggs cost more than small ones ; delivery to a distant village costs more because of the longer road ; a room with a view of the sea costs more than a room without it ; a cake with expensive nuts costs more than a plain one ; strawberries cost more in winter, when it is expensive to grow them
""", "Which of these is {}?", "", "")
deck5("m42_deck", 2, """
What does a firm need in order to practice price discrimination? | Market power, groups with different elasticities, and no resale | Many competitors with the same product ;; A horizontal demand curve ;; Different costs for each group ;; Permission of its buyers | Without market power it cannot set prices, and with resale the cheap group would sell to the expensive one.
Why does a cinema ask for a student card at the entrance? | To keep adults from using tickets with a lower price | To lower its marginal cost ;; To raise demand of adults ;; To make demand of students inelastic ;; To follow the law of demand | Groups have to be kept apart, or everyone would buy the cheap ticket.
What happens to deadweight loss under perfect price discrimination? | It disappears | It doubles ;; It is the same as with one price ;; It becomes equal to consumer surplus ;; It becomes equal to profit | The firm sells every unit whose value is at least its marginal cost.
For a monopoly with perfect price discrimination, what is equal to the demand curve? | Its marginal revenue curve | Its marginal cost curve ;; Its average total cost curve ;; Its supply of labor ;; Its average fixed cost curve | Each unit is sold at its own price, and the prices of other units do not fall.
Who gains and who loses when a monopoly moves from one price to perfect price discrimination? | The firm gains, and consumer surplus falls to zero | Buyers gain, and the firm loses ;; Both gain the same amount ;; Both lose ;; The firm gains, and consumer surplus doubles | Total surplus grows, but the firm takes all of it.
An airline lets passengers resell their tickets freely. What happens to its price discrimination? | It becomes impossible, because cheap tickets are resold | It brings more profit ;; It does not change ;; Demand becomes perfectly inelastic ;; Its marginal cost falls | Those who got a low price would sell to those who have to pay a high one.
Why can price discrimination help some buyers? | Some who would not pay the single price can now buy at a lower one | It makes the price equal for all ;; It lowers the cost of production ;; It removes market power ;; It raises the price only for the poorest buyers | The group with elastic demand gets a lower price than before.
""")
facts5("m42_facts", 2, "price discrimination", """
+ With perfect price discrimination the output is efficient
+ With perfect price discrimination consumer surplus is zero
+ A group with less elastic demand pays a higher price
+ A firm in perfect competition cannot practice price discrimination
+ Price discrimination raises the profit of the firm
+ To practice it, a firm has to prevent resale
+ With perfect price discrimination marginal revenue is equal to the price of each unit
- Price discrimination is any difference in prices that comes from a difference in costs
- A group with more elastic demand pays a higher price
- Price discrimination is possible only if all buyers are the same
- Perfect price discrimination makes the deadweight loss larger
- A firm that discriminates sells less than a monopoly with one price
- Perfect price discrimination leaves the whole surplus to buyers
- Price discrimination works best when buyers can resell the good
""")

# ======== Monopolistic competition ========
ST5 = ["Perfect competition", "Monopolistic competition", "Oligopoly", "Monopoly", "Monopsony"]
STR = [(0, "Thousands of farmers sell the same kind of wheat, and nobody can influence its price"), (0, "Hundreds of fishers bring the same kind of fish to a large market, and buyers see all prices"), (0, "Very many sellers offer the same kind of copper, and entry is free"), (0, "Each of many growers sells identical carrots at the market price"),
       (1, "A city has hundreds of restaurants, each with its own menu, and it is easy to open a new one"), (1, "Many small hairdressers work in a city, and each has a style of its own"), (1, "Dozens of shops sell clothes of different designs, and new shops appear often"), (1, "Many small bakeries sell cakes of their own recipes, and entry is easy"), (1, "Many yoga studios compete by location, teachers, and style, and a new one is easy to open"),
       (2, "Three large firms sell nearly all mobile services in a country, and each watches the prices of the others"), (2, "Four producers make almost all passenger planes of a certain size and react to each other"), (2, "Two companies sell most of the cola in a country and plan their advertising with an eye on each other"), (2, "Five firms own all cement plants in a region, and it is very expensive to build a new plant"),
       (3, "One company owns the only water network of a city"), (3, "One firm has a patent for a medicine that has no substitutes"), (3, "A single railroad connects two towns, and no buses or planes go there"), (3, "One firm owns the only known deposit of a rare mineral"),
       (4, "A mine is the only employer in a remote town"), (4, "One sugar factory is the only buyer of sugar beets in a valley"), (4, "A single hospital hires all nurses on an island")]
@tpl("m43_type", 1)
def _(R):
    i = R.randrange(len(STR)); k, t = STR[i]; y = ["Many sellers, the same product, and free entry.", "Many sellers, different products, and easy entry.", "A few large firms that depend on each other's decisions.", "One seller and no close substitutes.", "One buyer, here in the market for a resource."][k]
    return mc(f"{t}. Which market structure is this?", ST5[k], [x for j, x in enumerate(ST5) if j != k], y, key=f"m43t{i}")
@tpl("m43_profit", 1)
def _(R):
    q = R.choice([10, 20, 25, 30, 40, 50, 60, 80, 100]); p = R.randint(6, 40); d = R.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6]); atc = p - d; 
    if atc < 2: return None
    mcost = R.randint(1, max(1, min(p, atc) - 1)); v = d * q; w = R.choice(["A hairdresser", "A small restaurant", "A yoga studio", "A bakery", "A clothes shop", "A flower shop"]); f = lambda x, t: f"{'A profit' if x > 0 else 'A loss'} of {usd(abs(x))}; {t}"; e, l = "new firms will enter", "some firms will leave"
    return mc(f"{w} in a market with monopolistic competition sells {q} units a day at {usd(p)}, where its marginal revenue is equal to its marginal cost of {usd(mcost)}. Its average total cost is {usd(atc)}. What is its daily economic result, and what will happen in the market?", f(v, e if d > 0 else l), [f(-v, l if d > 0 else e), f(v, l if d > 0 else e), f((p - mcost) * q if (p - mcost) * q != v else (p - mcost) * q + q, e), f(-v if abs(v) != p * q else v * 2, e if d > 0 else l)], f"({p} − {atc}) × {q} = {usd(v)}. {'Economic profit attracts new firms' if d > 0 else 'Economic losses push some firms out'} until economic profit is zero.")
@tpl("m43_cap", 2)
def _(R):
    q = R.randrange(20, 120, 5); e = q + R.randrange(5, 60, 5); p = R.randint(8, 30); m = p - R.randint(2, 6); lo = p - R.randint(1, 3); ask = R.random() < .6; w = R.choice(["A cafe", "A barber shop", "A small hotel", "A fitness club", "A bookshop"])
    s = f"{w} in long-run equilibrium under monopolistic competition sells {q} units a day at {usd(p)}. Its marginal cost at this output is {usd(m)}. Its average total cost would be the lowest, {usd(lo)}, at {e} units a day. "
    if ask: return num(R, s + "How large is its excess capacity?", e - q, [e, q, (e - q) * p, e + q, p - m], f"Excess capacity is the distance from the output to the one with the lowest average total cost: {e} − {q} = {e - q} units.", whole=True)
    return num(R, s + "What is its average total cost at its present output?", p, [lo, m, F(p + lo, 2), p + 1, p - m], "In long-run equilibrium economic profit is zero, so the price is equal to average total cost. This is above its minimum and above marginal cost.", usd)
@tpl("m43_lr", 2)
def _(R):
    z = R.choice([1, -1]); w = R.choice(["cafes", "hairdressers", "flower shops", "bakeries", "yoga studios", "pet shops", "clothes shops", "bookshops"])
    if R.random() < .5: return move(R, f"The {w} of a city are in monopolistic competition and earn economic {'profits' if z > 0 else 'losses'}. What happens to the demand of each firm that stays in the market, and to its economic profit?", ["its demand", "its economic profit"], (-z, -z if z > 0 else 1), f"{'New firms take a part of the buyers, so the demand curve of each old firm shifts to the left' if z > 0 else 'Some firms leave, and their buyers go to the others, so the demand curve of each of them shifts to the right'} until economic profit is zero.")
    return move(R, f"The {w} of a city are in monopolistic competition and earn economic {'profits' if z > 0 else 'losses'}. What happens in the long run to the number of firms and to the number of substitutes for the product of each of them?", ["the number of firms", "the number of substitutes"], (z, z), f"{'Profits attract new firms with similar products' if z > 0 else 'Losses make some firms leave'}. This goes on until economic profit is zero.")
def mcurves(R, s_):
    """Demand, MR, MC and ATC of a firm with market power. s_: average total cost minus the price at the chosen output."""
    q, p = R.choice([(5, 10), (4, 9), (5, 11), (6, 11), (4, 10), (6, 12), (3, 8), (3, 9), (5, 12), (4, 11)]); a = p + q; m = p - q; k = R.choice([.35, .4, .45]) * m / q; c0 = m - 2 * k * q; fc = (k + 1) * q * q + s_ * q; top = a + 2; xs = [i / 4 for i in range(1, a * 4 + 3)]
    atc = [(x, round(fc / x + k * x + c0, 2)) for x in xs]; atc = [z for z in atc if z[1] <= top]; mcl = [(0, c0), (min(a + .5, (top - c0) / (2 * k)), 0)]; mcl[1] = (mcl[1][0], c0 + 2 * k * mcl[1][0])
    assert fc > 0 and abs(fc / q + k * q + c0 - p - s_) < 1e-6
    return graph((0, a + 1), (0, top + 1), [[(0, a), (a, 0)], [(0, a), (a / 2, 0)], mcl, atc], [(a - 1.8, 2, "D"), (a / 2 - 1.0, 2, "MR"), (mcl[1][0] - .2, mcl[1][1], "MC"), (atc[-1][0], atc[-1][1] + .5, "ATC")], dots=[(q, p)]), q, p
@tpl("m43_graph", 3)
def _(R):
    i = R.randrange(3); g, q, p = mcurves(R, [0, -R.choice([1.5, 2, 2.5]), R.choice([1, 1.5, 2])][i]); A = [f"Zero economic profit at a price of {usd(p)}: the long-run equilibrium", f"An economic profit at a price of {usd(p)}: new firms will enter", f"An economic loss at a price of {usd(p)}: some firms will leave"]; lowp = p - q
    extra = [f"An economic profit at a price of {usd(lowp)}: new firms will enter", f"Zero economic profit at a price of {usd(lowp)}: the long-run equilibrium"]
    return mc("The graph shows a firm in monopolistic competition. The point marks its choice of output and price. What is its situation?", A[i], [x for j, x in enumerate(A) if j != i] + extra, f"MR crosses MC at {q} units, and demand gives the price of {usd(p)}. There ATC {['touches the demand curve, so the price is equal to ATC.', 'lies below the price, so each unit brings a profit.', 'lies above the price, so there is a loss.'][i]}", g=g)
deck5("m43_deck", 2, """
What makes monopolistic competition similar to perfect competition? | Entry is easy, so economic profit is zero in the long run | The price is equal to marginal cost ;; All firms sell the same product ;; Each firm is a price taker ;; Each firm produces at its lowest average cost | Free entry removes profit in both structures.
What makes monopolistic competition similar to monopoly? | Each firm has a demand curve that slopes downward | There is only one seller ;; Entry is blocked ;; Economic profit stays in the long run ;; There are no substitutes | Each firm sells something a little different, so it can raise its price without losing all buyers.
Why do firms in monopolistic competition advertise? | To raise demand for their product and make it less elastic | To make their product the same as the products of others ;; To lower their marginal cost ;; To become price takers ;; To let new firms enter | Advertising stresses differences between products.
Why is the long-run equilibrium of monopolistic competition not allocatively efficient? | The price is above marginal cost | Firms earn an economic profit ;; Average total cost is at its minimum ;; There are too few buyers ;; The price is below average total cost | The last unit is worth more to buyers than it costs, so a little more should be made.
In long-run equilibrium of monopolistic competition, how do demand and average total cost look on the graph? | The demand curve touches the average total cost curve at the chosen output | The demand curve crosses average total cost at its lowest point ;; The demand curve lies above average total cost everywhere ;; The demand curve lies below marginal cost ;; The demand curve is horizontal | At the chosen output P = ATC, and at any other output there would be a loss.
What is excess capacity? | The gap between the output of a firm and the output with the lowest average total cost | The goods that a firm cannot sell ;; The number of firms that leave the market ;; The gap between price and marginal revenue ;; The machines that a firm rents to others | Each firm could lower its average cost by making more, but it could not sell more at this price.
What is a benefit of monopolistic competition for buyers? | Variety of products | The lowest possible average cost ;; Prices equal to marginal cost ;; Identical goods in all shops ;; Economic profits for all firms | Buyers pay a little more than the lowest cost, but they can choose among different products.
One firm in monopolistic competition has found a way to lower its costs, and the others cannot copy it. What can happen to its profit? | It can keep an economic profit as long as the others cannot copy it | It must be zero at once ;; It becomes negative ;; The price becomes equal to its marginal cost ;; The firm becomes a monopsony | Entry and copying remove profit only when others can do the same.
""")
facts5("m43_facts", 1, "monopolistic competition", """
+ Firms sell products that are similar but not identical
+ In the long run economic profit is zero
+ In the long run the price is above marginal cost
+ Firms have excess capacity in the long run
+ Entry to the market is easy
+ Each firm has some power over its price
+ Each firm produces where marginal revenue is equal to marginal cost
- There is only one firm in the market
- In the long run firms produce at the lowest point of average total cost
- All firms sell identical products
- Firms are price takers
- High barriers keep new firms out
- In the long run the price is equal to marginal cost
- Firms never advertise, because it cannot change demand
""")

# ======== Oligopoly and game theory ========
DUO = [("Alfa", "Beta", "a high price", "a low price"), ("Nord", "Sud", "advertising", "no advertising"), ("Orbit", "Comet", "a large factory", "a small factory"), ("Luna", "Sol", "a new model", "the old model"), ("Delta", "Gamma", "free delivery", "paid delivery"), ("Kite", "Swan", "opening on Sunday", "staying closed on Sunday")]
def game(R):
    while True:
        m = [[(R.randrange(5, 100, 5), R.randrange(5, 100, 5)) for _c in range(2)] for _r in range(2)]
        if all(m[0][c][0] != m[1][c][0] for c in (0, 1)) and all(m[r][0][1] != m[r][1][1] for r in (0, 1)): return m
def gt(d, m): return table(["", f"{d[1]}: {d[2]}", f"{d[1]}: {d[3]}"], [(f"**{d[0]}: {d[2 + r]}**", f"{m[r][0][0]}, {m[r][0][1]}", f"{m[r][1][0]}, {m[r][1][1]}") for r in (0, 1)])
def dom(m):
    """Index of the dominant strategy of the first and of the second firm, or None."""
    a = [0 if m[0][c][0] > m[1][c][0] else 1 for c in (0, 1)]; b = [0 if m[r][0][1] > m[r][1][1] else 1 for r in (0, 1)]; return a, b, a[0] if a[0] == a[1] else None, b[0] if b[0] == b[1] else None
def intro(d): return f"Two firms, {d[0]} and {d[1]}, decide at the same time and do not cooperate. The first number in each cell is the profit of {d[0]}, and the second is the profit of {d[1]}, in thousands of dollars.\n\n"
def nash(m): a, b, _x, _y = dom(m); return [(r, c) for r in (0, 1) for c in (0, 1) if a[c] == r and b[r] == c]
@tpl("m44_dom", 2)
def _(R):
    d, m = R.choice(DUO), game(R); a, b, x, y = dom(m); A = [f"Only {d[0]} has one", f"Only {d[1]} has one", "Both firms have one", "Neither firm has one", "It depends on which firm is larger"]; i = 2 if None not in (x, y) else 0 if x is not None else 1 if y is not None else 3
    if i == 3 and R.random() < .3: return None
    f = lambda me, o, s, z: f"The best choice of {me} is {d[2 + s[0]]} when {o} chooses {d[2]}, and {d[2 + s[1]]} when {o} chooses {d[3]}" + (", so it is dominant." if z is not None else ", so there is no dominant strategy.")
    return mc(intro(d) + gt(d, m) + "\n\nWhich firm has a dominant strategy?", A[i], [z for j, z in enumerate(A) if j != i], f(d[0], d[1], a, x) + " " + f(d[1], d[0], b, y))
@tpl("m44_nash", 3)
def _(R):
    d, m = R.choice(DUO), game(R); n = nash(m)
    if len(n) > 1: return None
    f = lambda r, c: f"{d[0]}: {d[2 + r]}; {d[1]}: {d[2 + c]}"; N = "There is no Nash equilibrium here"; al = [(r, c) for r in (0, 1) for c in (0, 1)]
    if not n and R.random() < .6: return None
    return mc(intro(d) + gt(d, m) + "\n\nWhat is the Nash equilibrium of this game?", f(*n[0]) if n else N, [f(*z) for z in al if z not in n] + ([N] if n else []), (f"In this cell {d[0]} gets {m[n[0][0]][n[0][1]][0]} and would get {m[1 - n[0][0]][n[0][1]][0]} with the other choice. {d[1]} gets {m[n[0][0]][n[0][1]][1]} and would get {m[n[0][0]][1 - n[0][1]][1]}. Neither wants to change its choice alone." if n else "In each cell one of the firms would gain by changing its choice alone."))
@tpl("m44_best", 1)
def _(R):
    d, m = R.choice(DUO), game(R); k = R.randrange(2); a, b, _x, _y = dom(m); me = R.randrange(2); r = (a if me == 0 else b)[k]; val_ = lambda s: m[s][k][0] if me == 0 else m[k][s][1]; oth = lambda s: m[s][k][1] if me == 0 else m[k][s][0]; f = lambda s, v: f"{up(d[2 + s])}, with a profit of {v}"; o = [f(r, val_(r)), f(1 - r, val_(1 - r)), f(r, oth(r)), f(1 - r, oth(1 - r)), f(r, val_(1 - r)), f(1 - r, val_(r)), f(r, val_(r) + 5)]; o = list(dict.fromkeys(o))[:5]
    return mc(intro(d) + gt(d, m) + f"\n\n{d[me]} is sure that {d[1 - me]} will choose {d[2 + k]}. What should {d[me]} choose?", o[0], o[1:], f"If {d[1 - me]} chooses {d[2 + k]}, {d[me]} gets {val_(r)} with {d[2 + r]} and {val_(1 - r)} with {d[3 - r]}.")
def prisoners(R):
    """A game where both firms have a dominant strategy and both would gain from cooperation."""
    while True:
        c, e = R.randrange(30, 80, 5), R.randrange(10, 50, 5); t, s = R.randrange(40, 120, 5), R.randrange(0, 40, 5)
        if t > c > e > s: return [[(c, c), (s, t)], [(t, s), (e, e)]], c, e, t, s
@tpl("m44_pris", 2)
def _(R):
    m, c, e, t, s = prisoners(R); d = R.choice([("Alfa", "Beta", "a high price", "a low price"), ("Nord", "Sud", "low output", "high output"), ("Orbit", "Comet", "no advertising", "advertising")]); w = R.choice(["out", "gain", "joint", "cheat"]); S = intro(d) + gt(d, m) + "\n\n"; f = lambda v: usd(v) + " thousand"; z = f"Whatever the other firm does, {d[3]} brings more, so both choose it and get {e} each. "
    if w == "out": return num(R, S + f"What profit does {d[0]} get in the Nash equilibrium?", e, [c, t, s, 2 * e, F(c + e, 2)], z + "This is the only cell that nobody wants to leave alone.", f)
    if w == "gain": return num(R, S + f"By how much would the profit of {d[0]} grow if both firms kept an agreement to choose {d[2]}?", c - e, [c, t - c, t - e, 2 * (c - e), e - s], z + f"With {d[2]} on both sides each gets {c}.", f)
    if w == "joint": return num(R, S + "What is the largest total profit of the two firms together?", max(2 * c, t + s), [2 * e, c, min(2 * c, t + s) if 2 * c != t + s else t, t, 2 * t], f"The totals of the cells are {2 * c}, {t + s}, {t + s}, and {2 * e}.", f)
    return num(R, S + f"The firms have agreed to choose {d[2]}. How much more would {d[0]} earn by breaking the agreement while {d[1]} keeps it?", t - c, [t, c - e, t - s, t - e, c - s], f"{d[0]} would get {t} in place of {c}. This is why such agreements are hard to keep.", f)
@tpl("m44_sub", 3)
def _(R):
    m, c, e, t, s = prisoners(R); need = max(t - c, e - s); d = R.choice([("Alfa", "Beta", "clean technology", "old technology"), ("Nord", "Sud", "recycling", "no recycling"), ("Orbit", "Comet", "quiet engines", "loud engines")]); x = (t - c, e - s)
    if x[0] == x[1]: return None
    v = need + 5
    return num(R, intro(d) + gt(d, m) + f"\n\nThe government wants {d[2]} to become the dominant strategy of both firms and will pay a subsidy to each firm that chooses it. Which of these subsidies is the smallest one that is enough?", v, [need - 5 if need > 5 else None, min(x), v + 10, v + 20, v + 30], f"If the other firm chooses {d[2]}, the other choice brings {t} − {c} = {t - c} more. If the other firm chooses {d[3]}, it brings {e} − {s} = {e - s} more. The subsidy has to be greater than {need}.", lambda z: usd(z) + " thousand")
deck5("m44_deck", 2, """
What is the main feature of an oligopoly? | A few firms whose decisions depend on each other | Many firms with identical products ;; One firm without close substitutes ;; Free entry of new firms ;; A horizontal demand curve of each firm | Each firm has to think about how the others will react.
What is a dominant strategy? | A choice that is the best for a player whatever the other player does | A choice that gives the largest total profit of both ;; A choice that the larger firm makes ;; A choice that both players agree on ;; A choice that hurts the other player most | With a dominant strategy a player does not need to guess the choice of the other.
What is a Nash equilibrium? | A result where no player can gain by changing only its own choice | A result with the largest total profit ;; A result where both players get the same ;; A result that is the best for society ;; A result where both players have a dominant strategy in every case | Each choice is the best answer to the choice of the other.
Why are cartels hard to keep? | Each member can gain by secretly selling more | Members earn less together than in competition ;; Demand becomes perfectly elastic ;; Costs of members rise ;; The price becomes equal to marginal cost at once | The price of the cartel is above marginal cost, so one more unit looks profitable to each member.
Two firms collude successfully. Which market structure does their behavior resemble? | Monopoly | Perfect competition ;; Monopolistic competition ;; Monopsony ;; Natural monopoly with a loss | Together they set the output with MR = MC for the whole market.
What does the prisoner's dilemma show? | Two players can end up with a result that is worse for both than cooperation | Cooperation is always the dominant strategy ;; One player always gains what the other loses ;; Games never have an equilibrium ;; The first player has an advantage | Each follows its own interest, and both lose compared with cooperation.
Firm A has no dominant strategy, but firm B has one. How should A decide? | Choose the best answer to the dominant strategy of B | Choose at random ;; Choose the row with the highest number in it ;; Copy the choice of B in every case ;; Refuse to play | B will choose its dominant strategy, so A can expect it.
Two firms meet in the same market year after year. Why can cooperation be easier for them? | Breaking an agreement today can be punished tomorrow | They have no dominant strategies in any year ;; Their costs become equal ;; The law requires cooperation ;; New firms always enter | The future loss can be greater than the gain of one year.
How do price and output of an oligopoly usually compare with those of perfect competition? | The price is higher, and the output is smaller | The price is lower, and the output is larger ;; Both are the same ;; The price is higher, and the output is larger ;; The price is lower, and the output is smaller | Firms have market power, though usually less than a monopoly has.
""")
facts5("m44_facts", 2, "oligopoly and game theory", """
+ A Nash equilibrium can exist even if nobody has a dominant strategy
+ If both players have dominant strategies, these strategies form a Nash equilibrium
+ A Nash equilibrium is not always the best result for both players together
+ Members of a cartel have a reason to break their agreement
+ Firms in an oligopoly depend on each other's decisions
+ A game can have more than one Nash equilibrium
+ Barriers to entry are usually high in an oligopoly
- Every player always has a dominant strategy
- In a Nash equilibrium each player gets the largest number in the table
- A cartel produces more than the same firms would in competition
- In an oligopoly each firm ignores what the others do
- An oligopoly has so many firms that none of them can influence the price
- In the prisoner's dilemma the equilibrium gives the largest total payoff
- A dominant strategy is the one that the other player prefers
""")
