"""AP Microeconomics, part 2: price controls and taxes, trade, production, costs, perfect competition."""
from .econ import *
from .econ_mi import market, inv

# ======== Price controls and taxes ========
def eqs(R):
    """Demand and supply as quantities: a − bP and c + dP with a whole equilibrium."""
    b, d = R.randint(1, 5), R.randint(1, 5); p = R.randint(5, 20); c = R.randint(-4, 20); q = c + d * p; return (q + b * p, b, c, d, p, q) if q > 10 else eqs(R)
def qd(a, b): return f"Q_D = {a} - {b if b > 1 else ''}P"
def qs(c, d): return f"Q_S = {d if d > 1 else ''}P" + (f" + {c}" if c > 0 else f" - {-c}" if c < 0 else "")
@tpl("m23_ctrl", 2)
def _(R):
    a, b, c, d, p, q = eqs(R); k = R.choice([-4, -3, -2, 2, 3, 4]); x = p + k; ceil = R.random() < .5; D, S = a - b * x, c + d * x
    if min(D, S) <= 0 or x <= 0: return None
    f = lambda v, w: f"A {w} of {v} units"; t = "ceiling" if ceil else "floor"; bind = (k < 0) == ceil; gap = abs(D - S); N = "No change: the price stays at equilibrium"
    w = "shortage" if ceil else "surplus"; o = "surplus" if ceil else "shortage"
    r, ws = (f(gap, w), [f(gap, o), N, f(abs(q - min(D, S)), w), f(max(D, S), w)]) if bind else (N, [f(gap, w), f(gap, o), f(abs(q - min(D, S)), w), f(max(D, S), w)])
    return mc(f"Demand is ${qd(a, b)}$, and supply is ${qs(c, d)}$. The government sets a price {t} of {usd(x)}. What is the result?", r, ws, f"The equilibrium price is {usd(p)}. " + (f"A {t} {'below' if ceil else 'above'} it works: buyers want {D} units, and sellers offer {S}, so there is a {w} of {gap}." if bind else f"A price {t} {'above' if ceil else 'below'} equilibrium does not stop the market from reaching {usd(p)}."))
@tpl("m23_bind", 1)
def _(R):
    p = R.randint(8, 40); x = p + R.choice([-1, 1]) * R.randint(2, 6); ceil = R.random() < .5; g, t = R.choice([("bread", 1), ("milk", 1), ("sugar", 1), ("wheat", 0), ("rooms in dormitories", 1), ("an hour of simple work", 0), ("bus rides", 1), ("cotton", 0)]); bind = (x < p) == ceil
    A = ["There will be a shortage", "There will be a surplus", "Nothing will change", "Demand will shift to the right", "Supply will shift to the left"]; i = (0 if ceil else 1) if bind else 2
    return mc(f"The equilibrium price of {g} is {usd(p)}. The government sets a {'maximum' if ceil else 'minimum'} price of {usd(x)}. What will happen in this market?", A[i], [z for j, z in enumerate(A) if j != i], f"A {'price ceiling' if ceil else 'price floor'} has an effect only when it is {'below' if ceil else 'above'} equilibrium. Here {usd(x)} is {'below' if x < p else 'above'} {usd(p)}" + (f", so {'buyers want more than sellers offer' if ceil else 'sellers offer more than buyers want'}." if bind else ", so the market stays at equilibrium."))
@tpl("m23_dwl", 3)
def _(R):
    a, b, c, d, q, p = market(R); k = R.choice([2, 3, 4, 5]); q1 = q - k
    if q1 <= 0: return None
    lo, hi = c + d * q1, a - b * q1; ceil = R.random() < .5; x = lo if ceil else hi; v = (hi - lo) * k / 2
    if x <= 0: return None
    return num(R, f"Demand is $P = {inv(a, b, -1)}$, and supply is $P = {inv(c, d, 1) if c else (dec(d) if d != 1 else '') + 'Q'}$. The government sets a price {'ceiling' if ceil else 'floor'} of {usd(x)}. What is the deadweight loss?", v, [2 * v, (hi - lo) * q1, abs(x - p) * k / 2, abs(x - p) * k, (a - c) * q / 2], f"The equilibrium quantity is {dec(q)}. At {usd(x)} only {dec(q1)} units are {'offered' if ceil else 'bought'}. For this quantity buyers would pay {usd(hi)}, and the cost is {usd(lo)}. The loss is {dec(hi - lo)} × {k} : 2 = {usd(v)}.", usd)
@tpl("m23_tax", 3)
def _(R):
    a, b, c, d, q, p = market(R); k = R.choice([1, 2, 3, 4]); t = (b + d) * k; q1 = q - k
    if q1 <= 0: return None
    pb, ps = a - b * q1, c + d * q1; w = R.choice(["price", "sell", "rev", "dwl"]); dw = t * k / 2
    ask, v, wr, e = {"price": ("What price do buyers pay after the tax?", pb, [p + t, p, ps, p + t / 2, a - b * q], f"Buyers pay {usd(pb)}."), "sell": ("How much do sellers keep for each unit after they pay the tax?", ps, [pb, p, p - t if p > t else None, pb - 1], f"Buyers pay {usd(pb)}, and sellers keep {usd(pb)} − {usd(t)} = {usd(ps)}."), "rev": ("How much money does the government collect?", t * q1, [t * q, pb * q1, dw, t * k, ps * q1], f"The tax brings {usd(t)} × {dec(q1)} = {usd(t * q1)}."), "dwl": ("What is the deadweight loss of the tax?", dw, [2 * dw, t * q1, t * q, t, (pb - p) * k / 2], f"The loss is the triangle {usd(t)} × {k} : 2 = {usd(dw)}.")}[w]
    return num(R, f"Demand is $P = {inv(a, b, -1)}$, and supply is $P = {inv(c, d, 1) if c else (dec(d) if d != 1 else '') + 'Q'}$. Sellers have to pay a tax of {usd(t)} on each unit. {ask}", v, wr, f"The tax raises supply by {usd(t)}. The quantity falls from {dec(q)} to {dec(q1)}. {e}", usd)
@tpl("m23_who", 2)
def _(R):
    g = R.choice(["cigarettes", "gasoline", "salt", "perfume", "lemonade", "matches", "sweets", "tea", "batteries", "soap"]); k = R.randrange(4); D = ["inelastic", "elastic", "perfectly inelastic", "perfectly elastic"][k]; S = ["elastic", "inelastic", "elastic", "elastic"][k]
    A = ["Buyers bear the larger part of the tax", "Sellers bear the larger part of the tax", "Buyers bear the whole tax", "Sellers bear the whole tax", "Buyers and sellers always bear half of the tax each"]; i = k; side = R.choice(["sellers", "buyers"])
    return mc(f"Demand for {g} is {D}, and supply is {S if k < 2 else 'neither vertical nor horizontal'}. The government puts a tax on each unit, and {side} have to send it in. Who bears the burden?", A[i], [x for j, x in enumerate(A) if j != i], f"The side that reacts less to the price bears more of the tax. It does not matter who sends the money to the government. {['Buyers react less here.', 'Sellers react less here.', 'Buyers do not react to the price at all.', 'Buyers leave as soon as the price rises, so sellers cannot raise it.'][k]}")
@tpl("m23_share", 2)
def _(R):
    p = R.randint(5, 30); t = R.choice([2, 4, 5, 8, 10]); s = R.randint(1, t - 1) if t > 2 else 1; q = R.randrange(20, 90, 5); q1 = q - R.randrange(5, 20, 5); w = R.choice(["buyers", "sellers", "total"]); v = {"buyers": s * q1, "sellers": (t - s) * q1, "total": t * q1}[w]; g = R.choice(["candles", "umbrellas", "cups", "ties", "pens", "toys"])
    stem = f"Before a tax {q} {g} a day were sold at {usd(p)}. After a tax of {usd(t)} on each unit buyers pay {usd(p + s)}, and {q1} {g} a day are sold. "
    return num(R, stem + {"buyers": "How much of the daily tax revenue do buyers bear?", "sellers": "How much of the daily tax revenue do sellers bear?", "total": "What is the daily tax revenue?"}[w], v, [t * q, s * q1, (t - s) * q1, t * q1, s * q, (p + s) * q1], f"The price for buyers has risen by {usd(s)}, so they bear {usd(s)} of each {usd(t)}, and sellers bear {usd(t - s)}. The number of units is {q1}. The answer is {usd(v)}.", usd)
deck5("m23_deck", 2, """
A city sets a low limit on rents, below equilibrium. What is likely to happen in the long run? | The shortage of apartments grows, and their quality falls | The number of apartments grows ;; A surplus of apartments appears ;; Rents rise above equilibrium ;; The demand for apartments shifts to the left | At a low rent owners build and repair less, while more people look for an apartment.
Why is the shortage from a price ceiling larger in the long run? | Supply and demand become more elastic with time | The ceiling is raised each year ;; People get used to shortages ;; Demand becomes vertical ;; Incomes fall | Over a longer time both sides react more strongly to the low price.
A minimum wage above equilibrium is set in a competitive labor market. What happens? | The quantity of labor supplied is greater than the quantity demanded | Firms want to hire more workers ;; A shortage of workers appears ;; Fewer people look for work ;; The demand for labor shifts to the right | A wage floor above equilibrium creates a surplus of labor, which is unemployment.
The government wants to collect much tax revenue with a small deadweight loss. Which goods should it tax? | Goods with inelastic demand or supply | Goods with very elastic demand ;; Goods with many substitutes ;; Goods that hardly anybody buys ;; Goods with a horizontal supply curve and elastic demand | If the quantity hardly reacts, few trades are lost.
The government pays producers a subsidy for each unit. What happens in a competitive market without external effects? | The quantity becomes greater than the efficient one | The quantity becomes smaller than the efficient one ;; The price for buyers rises ;; Producers sell the same quantity as before ;; Consumer surplus falls | Units are made that cost more than they are worth for buyers, so there is a deadweight loss.
What is a likely result of a price ceiling below equilibrium? | Long lines and illegal sales at higher prices | Unsold goods in shops ;; A fall in the quantity demanded ;; A shift of supply to the right ;; Equal incomes of all buyers | The price cannot ration the good, so other ways of rationing appear.
The government supports farmers with a price floor above equilibrium and buys everything that is left. Who pays for it? | Consumers through a higher price, and taxpayers through the purchases | Only farmers ;; Only foreign buyers ;; Nobody, because farmers gain ;; Only owners of shops | Buyers pay more for less, and the purchases of the surplus are paid from taxes.
A tax on a good doubles. What happens to the deadweight loss if demand and supply are straight lines? | It becomes four times as large | It doubles ;; It does not change ;; It falls by half ;; It becomes three times as large | Both sides of the triangle double, so its area becomes four times as large.
Why does a tax on a good cause a deadweight loss? | Some trades that were good for both sides no longer happen | The government wastes all the money it collects ;; Sellers hide their income ;; Buyers pay more for the units they still buy ;; The supply curve becomes vertical | The money of the tax itself is a transfer. The loss comes from units that are no longer sold.
Supply of land is perfectly inelastic. Who bears a tax on land? | Only the owners of land | Only those who rent land ;; Owners and renters half each ;; Nobody ;; Mostly those who rent land | The quantity does not react, so the owners cannot pass the tax on.
""")
facts5("m23_facts", 2, "price controls and taxes", """
+ A price ceiling above equilibrium has no effect
+ A price floor above equilibrium creates a surplus
+ A tax on each unit lowers the quantity sold
+ The burden of a tax depends on elasticities and not on who sends in the money
+ A price ceiling below equilibrium lowers the quantity that is sold
+ A tax with a fixed amount for each unit creates a gap between the price for buyers and the price for sellers
+ A subsidy for each unit lowers the price that buyers pay
- A price ceiling below equilibrium creates a surplus
- A price floor below equilibrium raises the price
- If sellers have to send in a tax, buyers never bear any part of it
- The deadweight loss of a tax is equal to the money that the government collects
- A tax on a good with perfectly inelastic demand lowers the quantity sold
- A price floor makes the quantity demanded grow
- A binding price ceiling makes everybody who wants the good able to buy it
""")

# ======== International trade ========
TG = ["sugar", "steel", "cotton", "rice", "cheese", "shoes", "tires", "copper", "coffee", "paper"]
@tpl("m24_imp", 1)
def _(R):
    a, b, c, d, p, q = eqs(R); k = R.choice([-4, -3, -2, 2, 3, 4]); w = p + k; D, S = a - b * w, c + d * w; g = R.choice(TG); land = R.choice(LANDS)
    if w <= 0 or min(D, S) <= 0: return None
    f = lambda v, t: f"It {t} {v} units"; im = k < 0; v = abs(D - S); i, e = "imports", "exports"
    return mc(f"In {land} the demand for {g} is ${qd(a, b)}$, and the domestic supply is ${qs(c, d)}$. The country opens to trade, and the world price is {usd(w)}. What does {land} do?", f(v, i if im else e), [f(v, e if im else i), f(D, i if im else e), f(abs(q - S), i if im else e), f(S, e if im else i)], f"The price without trade is {usd(p)}, {'above' if im else 'below'} the world price. At {usd(w)} the demand is {D} units, and local firms make {S}. The country {i if im else e} {v}.")
@tpl("m24_tariff", 2)
def _(R):
    a, b, c, d, p, q = eqs(R); w = p - R.randint(3, 7); t = R.randint(1, p - w - 1) if p - w > 1 else 0; x = w + t; g = R.choice(TG)
    if w <= 1 or t == 0 or c + d * w <= 0: return None
    m0, m1 = (a - b * w) - (c + d * w), (a - b * x) - (c + d * x); ask = R.choice(["rev", "imp", "dwl"]); dw = F(t * t * (b + d), 2)
    s = f"The demand for {g} is ${qd(a, b)}$, and the domestic supply is ${qs(c, d)}$. The world price is {usd(w)}, and the government puts a tariff of {usd(t)} on each imported unit. "
    if ask == "imp": return num(R, s + "How many units are imported with the tariff?", m1, [m0, a - b * x, c + d * x, m0 - m1, m1 + t], f"The domestic price becomes {usd(x)}. The demand is {a - b * x} units, and local firms make {c + d * x}. Imports are {m1}.", whole=True)
    if ask == "rev": return num(R, s + "How much does the government collect?", t * m1, [t * m0, x * m1, t * (a - b * x), dw, t * (m0 - m1)], f"The domestic price becomes {usd(x)}. Imports are {a - b * x} − {c + d * x} = {m1} units, and the tariff brings {usd(t)} × {m1} = {usd(t * m1)}.", usd)
    return num(R, s + "What is the deadweight loss of the tariff?", dw, [t * m1, 2 * dw, t * m0, F(t * t * b, 2), t * (m0 - m1) * 2], f"Imports fall from {m0} to {m1}. The loss is two triangles with the height {usd(t)}: {b * t} units are no longer bought, and {d * t} units are made at home at a higher cost. {t} × ({b * t} + {d * t}) : 2 = {usd(dw)}.", usd)
@tpl("m24_who", 1)
def _(R):
    g = R.choice(TG); land = R.choice(LANDS); k = R.choice(["open_i", "open_e", "tariff", "quota"]); ps = ["the surplus of local buyers", "the surplus of local producers"]
    st = {"open_i": f"{land} did not trade in {g}. Now it opens to trade, and the world price is lower than the price at home. What happens in {land}?", "open_e": f"{land} did not trade in {g}. Now it opens to trade, and the world price is higher than the price at home. What happens in {land}?", "tariff": f"{land} imports {g}. The government puts a tariff on these imports. What happens in {land}?", "quota": f"{land} imports {g}. The government limits imports with a quota below their present level. What happens in {land}?"}[k]
    return move(R, st, ps, (1, -1) if k == "open_i" else (-1, 1), {"open_i": "The price at home falls to the world price. Buyers gain, and local producers lose, but the gain is larger than the loss.", "open_e": "The price at home rises to the world price. Producers gain, and buyers lose, but the gain is larger than the loss.", "tariff": "The price at home rises by the tariff. Local producers sell more at a higher price, and buyers pay more.", "quota": "With fewer imports the price at home rises. Local producers gain, and buyers lose."}[k])
@tpl("m24_graph", 2)
def _(R):
    a, c, n = R.choice([(12, 2, 5), (14, 2, 6), (11, 1, 5), (13, 1, 6), (12, 0, 6), (16, 2, 7)]); w = R.randint(c + 1, F(a + c, 2).__floor__() - 1); D, S = a - w, w - c; X = a; g = R.choice(TG); k = R.choice([1, 10, 100]); un = {1: "units", 10: "tens of units", 100: "hundreds of units"}[k]
    ask = R.choice(["imports", "domestic production", "domestic consumption"]); v = {"imports": D - S, "domestic production": S, "domestic consumption": D}[ask] * k
    if D <= S: return None
    return num(R, f"The graph shows the market for {g} in a country, with quantities in {un}. The horizontal line is the world price. The country trades freely. How large {'are' if ask == 'imports' else 'is'} its {ask}?", v, [D * k, S * k, (D - S) * k, F(a - c, 2) * k, (D + S) * k], f"At the world price {usd(w)} the demand is {D * k} units, and local firms make {S * k}. Imports are the difference, {(D - S) * k}.", whole=True, g=graph((0, X + 1), (0, a + 1), [[(0, a), (a, 0)], [(0, c), (a + 1 - c, a + 1)], [(0, w), (X + 1, w)]], [(1, a - 1, "D"), (a - c - .5, a - .5, "S"), (X + .9, w, "world price")]))
deck5("m24_deck", 2, """
How does a tariff differ from a quota that leads to the same price? | A tariff brings money to the government | A tariff causes no deadweight loss ;; A quota raises imports ;; A tariff lowers the price at home ;; A quota helps buyers | With a quota the extra money goes to those who have the right to import.
Who gains from a tariff on imported steel? | Local steel producers and the government | Local car makers that use steel ;; Foreign steel producers ;; Local buyers of steel ;; All people in the country equally | The price at home rises. Users of steel pay more.
Why do countries gain from free trade in total, even if some groups lose? | The gains of some are larger than the losses of others | Losses are always paid back ;; Nobody loses from trade ;; The government collects more money ;; Prices of all goods fall | Total surplus grows, but it is shared unequally.
The world price of a good is above the price at home. What will a country with free trade do? | It will export the good | It will import the good ;; It will stop making the good ;; It will put a tariff on its own good ;; It will keep the old price | Producers will sell where the price is higher, and the price at home rises to the world price.
A small country imports oil and removes its tariff. What happens to the quantity made at home? | It falls, because the price at home is lower | It rises, because the price at home is higher ;; It does not change, because demand is the same ;; It falls to zero in every case ;; It rises, because demand grows | The domestic price falls to the world price, and local firms supply less.
Which is an argument for protection that many people use, although it does not raise total surplus? | It saves jobs in one industry | It lowers prices for buyers ;; It raises exports of all goods ;; It makes resources go to their best use ;; It removes deadweight loss | Jobs in the protected industry are kept at the cost of buyers and of other industries.
What are the two parts of the deadweight loss of a tariff? | Lost purchases, and units made at home at a cost above the world price | Revenue of the government, and profit of importers ;; Lower wages, and lower prices ;; Transport costs, and storage costs ;; Exports, and imports | Both are the trades that would have been better at the world price.
""")
facts5("m24_facts", 2, "international trade and tariffs", """
+ A country imports a good if the world price is below its own price without trade
+ A tariff raises the price of a good at home
+ A tariff lowers the quantity of imports
+ Free trade raises total surplus in both exporting and importing countries
+ When a country begins to export a good, its buyers at home pay more
+ A quota sets a limit on the quantity of imports
+ Producers that compete with imports gain from a tariff
- A tariff raises consumer surplus at home
- A country that opens to trade always gets lower prices for all goods
- A quota brings more money to the government than a tariff does
- Exports of a good lower its price at home
- A tariff makes total surplus larger
- With free trade the price at home stays at the level without trade
- A country can gain from trade only if it exports more than it imports
""")

# ======== Production function ========
FIRM = [("a bakery", "loaves"), ("a furniture shop", "chairs"), ("a car wash", "cars"), ("a tailor shop", "shirts"), ("a pizzeria", "pizzas"), ("a print shop", "posters"), ("a pottery", "vases"), ("a garden", "baskets of berries")]
def prod(R, n=6, rise=None):
    """Marginal products that rise at first and then fall."""
    k = rise or R.choice([1, 2, 2, 3]); top = R.randint(12, 30); v = [top]
    for _i in range(k - 1): v.insert(0, v[0] - R.randint(2, 5))
    while len(v) < n: v.append(v[-1] - R.randint(2, 6))
    return (v, [sum(v[:i + 1]) for i in range(n)], k) if min(v) > 0 else prod(R, n, rise)
@tpl("m31_mp", 1)
def _(R):
    mp, tp, _k = prod(R); w, g = R.choice(FIRM); i = R.randrange(1, 6); ap = R.random() < .4; t = table(["workers", g], [(j, tp[j - 1] if j else 0) for j in range(7)])
    if ap:
        v = F(tp[i], i + 1)
        return num(R, f"The table shows the daily output of {w}.\n\n{t}\n\nWhat is the average product of labor with {i + 1} workers?", v, [mp[i], tp[i], F(tp[i - 1], i) if nice(F(tp[i - 1], i)) else None, mp[i - 1], F(tp[5], 6) if nice(F(tp[5], 6)) else None], f"{tp[i]} : {i + 1} = {dec(v)} {g} for each worker.")
    return num(R, f"The table shows the daily output of {w}.\n\n{t}\n\nWhat is the marginal product of worker number {i + 1}?", mp[i], [tp[i], F(tp[i], i + 1) if nice(F(tp[i], i + 1)) else None, mp[i - 1], tp[i - 1], mp[i + 1] if i < 5 else mp[i] + 1], f"Output grows from {tp[i - 1]} to {tp[i]}, so the marginal product is {mp[i]} {g}.")
@tpl("m31_dim", 2)
def _(R):
    mp, tp, k = prod(R, 6, R.choice([1, 2, 3, 4])); w, g = R.choice(FIRM)
    return num(R, f"The table shows the daily output of {w} whose building and machines stay the same.\n\n{table(['workers', g], [(j, tp[j - 1] if j else 0) for j in range(7)])}\n\nWith which worker do diminishing marginal returns begin?", k + 1, [k, 1 if k > 1 else 6, 6, k + 2, k + 3, 2, 3], f"The marginal products are {', '.join(map(str, mp))}. Worker number {k + 1} is the first who adds less than the one before.", lambda v: f"Worker number {dec(v)}", whole=True)
@tpl("m31_back", 2)
def _(R):
    mp, tp, _k = prod(R, 5); i = R.randrange(2, 5); w, g = R.choice(FIRM); kind = R.random() < .5
    if kind: return num(R, f"{up(w)} with {i} workers makes {tp[i - 1]} {g} a day. The marginal product of the next worker is {mp[i]}. What is the average product with {i + 1} workers?", F(tp[i], i + 1), [F(tp[i - 1], i) if nice(F(tp[i - 1], i)) else None, mp[i], F(tp[i - 1] + mp[i], i) if nice(F(tp[i - 1] + mp[i], i)) else None, tp[i], F(tp[i - 1], i + 1) if nice(F(tp[i - 1], i + 1)) else None], f"Total output becomes {tp[i - 1]} + {mp[i]} = {tp[i]}. {tp[i]} : {i + 1} = {dec(F(tp[i], i + 1)) if nice(F(tp[i], i + 1)) else ''}.")
    return num(R, f"The marginal products of the first {i + 1} workers of {w} are {', '.join(map(str, mp[:i + 1]))} {g} a day. What is the total product with {i + 1} workers?", tp[i], [mp[i], F(tp[i], i + 1) if nice(F(tp[i], i + 1)) else None, tp[i - 1], mp[0] * (i + 1), mp[i] * (i + 1)], f"Total product is the sum of the marginal products: {' + '.join(map(str, mp[:i + 1]))} = {tp[i]}.", whole=True)
@tpl("m31_scale", 2)
def _(R):
    k = R.choice([2, 3]); q = R.randrange(20, 200, 10); z = R.choice([-1, 0, 1]); q2 = k * q + z * R.randrange(5, q // 2 + 5, 5); l, m = R.randint(2, 9), R.randint(2, 9); A = ["Increasing returns to scale", "Constant returns to scale", "Decreasing returns to scale", "Diminishing marginal returns to labor", "Negative marginal returns to labor"]; i = {1: 0, 0: 1, -1: 2}[z]
    return mc(f"With {l} workers and {m} machines a factory makes {q} units a day. With {l * k} workers and {m * k} machines it makes {q2} units. What does this show?", A[i], [x for j, x in enumerate(A) if j != i], f"All inputs became {'twice' if k == 2 else 'three times'} as large. {k} × {q} = {k * q}, and the output is {q2}, which is {'more' if z > 0 else 'less' if z < 0 else 'exactly as much'}. Returns to scale are about a change of **all** inputs.")
@tpl("m31_rel", 2)
def _(R):
    a = R.randint(8, 30); n = R.randint(3, 9); m = a + R.choice([-5, -4, -3, 3, 4, 5]); w, g = R.choice(FIRM); i = 0 if m > a else 1; A = ["The average product rises", "The average product falls", "The average product does not change", "The total product falls", "The marginal product becomes equal to the average product"]
    return mc(f"{n} workers of {w} make {a} {g} each on average. One more worker adds {m} {g}. What happens?", A[i], [x for j, x in enumerate(A) if j != i], f"The new worker adds {'more' if m > a else 'less'} than the average of {a}, so the average moves {'up' if m > a else 'down'}. The total still grows by {m}.")
deck5("m31_deck", 1, """
Why does the marginal product of labor fall in the short run after some point? | More and more workers share the same amount of capital | Later workers are always less skilled ;; Wages rise ;; The price of the product falls ;; The firm buys more machines | The law of diminishing returns is about a fixed input and not about the quality of workers.
What makes the short run different from the long run in the theory of the firm? | In the short run at least one input is fixed | The short run is always less than a month ;; In the long run wages are fixed ;; In the short run all inputs can be changed ;; In the long run output is constant | The length is not measured in days: for some firms the long run is a week, and for others it is years.
The marginal product of labor is zero. What is true about total product? | It is at its maximum | It is zero ;; It is at its minimum ;; It is equal to the average product ;; It grows | The last worker adds nothing, and the next one would lower output.
The marginal product is greater than the average product. What is true? | The average product is rising | The average product is falling ;; The total product is falling ;; The average product is at its maximum ;; The firm has too many workers | A new number above the average pulls the average up.
A farm adds fertilizer to the same field, and each additional bag raises the harvest less than the one before. What is this called? | Diminishing marginal returns | Decreasing returns to scale ;; Economies of scale ;; Increasing opportunity cost of land ;; Negative returns | One input grows, and the land stays the same.
Where does the marginal product curve cross the average product curve? | At the maximum of average product | At the maximum of marginal product ;; At the maximum of total product ;; At the minimum of average product ;; They never cross | While the marginal is above the average, the average rises, and then it begins to fall.
What can a firm do only in the long run? | Build a larger factory | Hire more workers for next week ;; Use more electricity ;; Buy more flour ;; Ask workers to stay longer | The size of the factory is the fixed input in the short run.
Which of these is a variable input of a pizzeria in the short run? | Cheese | The building ;; The lease for five years ;; The large oven ;; The license to work | The amount of cheese changes with the number of pizzas.
A new machine makes each worker more productive. What happens on the graph of the production function? | The total product curve shifts upward | The firm moves along the same total product curve ;; The total product curve becomes horizontal ;; The marginal product becomes negative ;; The total product curve shifts downward | The same number of workers now makes more.
""")
facts5("m31_facts", 1, "production in the short run and in the long run", """
+ In the long run a firm can change all of its inputs
+ Total product grows as long as marginal product is positive
+ Diminishing returns can begin while total product is still growing
+ When marginal product is below average product, average product falls
+ Constant returns to scale mean that twice as much of all inputs gives twice as much output
+ Marginal product is the change in output from one more unit of an input
+ Diminishing returns are connected with a fixed input
- Diminishing returns mean that total product falls
- Returns to scale describe a change of one input only
- In the short run a firm has no fixed inputs
- Marginal product is total product divided by the number of workers
- When marginal product falls, average product must fall at once
- In the long run diminishing marginal returns make it impossible to grow
- Total product is at its maximum where marginal product is at its maximum
""")

# ======== Costs ========
def costs(R, n=6):
    """Fixed cost and variable costs with marginal costs that fall and then rise."""
    v = [R.randint(12, 30)]; v.append(v[0] - R.randint(2, 6)); v.append(v[1] - R.randint(1, 4))
    while len(v) < n: v.append(v[-1] + R.randint(3, 10))
    fc = R.choice([10, 12, 20, 24, 30, 36, 40, 50, 60]); return fc, v, [sum(v[:i + 1]) for i in range(n)]
@tpl("m32_read", 1)
def _(R):
    fc, m, vc = costs(R); tc = [fc] + [fc + x for x in vc]; i = R.randint(1, 6); w = R.choice(["MC", "AFC", "AVC", "ATC", "VC"]); v = {"MC": F(m[i - 1]), "AFC": F(fc, i), "AVC": F(vc[i - 1], i), "ATC": F(tc[i], i), "VC": F(vc[i - 1])}[w]
    nm = {"MC": f"the marginal cost of unit number {i}", "AFC": f"the average fixed cost of {i} units" if i > 1 else "the average fixed cost of 1 unit", "AVC": f"the average variable cost at an output of {i}", "ATC": f"the average total cost at an output of {i}", "VC": f"the variable cost at an output of {i}"}[w]; r = lambda x: x if nice(x) else None
    return num(R, f"The table shows the costs of a firm.\n\n{table(['output', 'total cost'], [(j, usd(tc[j])) for j in range(7)])}\n\nWhat is {nm}?", v, [r(F(vc[i - 1], i)), r(F(tc[i], i)), m[i - 1], tc[i], r(F(fc, i)), vc[i - 1]], (f"The fixed cost is {usd(fc)}, the total cost at zero output. " if w in ("AFC", "AVC", "VC") else "") + {"MC": f"{usd(tc[i])} − {usd(tc[i - 1])} = {usd(v)}.", "AFC": f"{usd(fc)} : {i} = {usd(v)}." if nice(v) else "", "AVC": f"({usd(tc[i])} − {usd(fc)}) : {i} = {usd(v)}." if nice(v) else "", "ATC": f"{usd(tc[i])} : {i} = {usd(v)}." if nice(v) else "", "VC": f"{usd(tc[i])} − {usd(fc)} = {usd(v)}."}[w], usd)
@tpl("m32_link", 2)
def _(R):
    q = R.choice([10, 20, 25, 40, 50, 100, 200]); avc = R.randint(3, 20); afc = R.randint(1, 12); w = R.choice(["fc", "tc", "atc"]); fc = afc * q
    if w == "fc": return num(R, f"At an output of {q} units the average total cost is {usd(avc + afc)}, and the average variable cost is {usd(avc)}. What is the total fixed cost?", fc, [afc, avc * q, (avc + afc) * q, (2 * avc + afc) * q, F(afc, 1) * 10], f"The average fixed cost is {usd(avc + afc)} − {usd(avc)} = {usd(afc)}. For {q} units this is {usd(fc)}.", usd)
    if w == "tc": return num(R, f"The fixed cost of a firm is {usd(fc)}, and its average variable cost at an output of {q} units is {usd(avc)}. What is its total cost at this output?", fc + avc * q, [fc + avc, avc * q, avc + afc, fc * avc if fc * avc < 10000 else None, abs(avc * q - fc)], f"The variable cost is {usd(avc)} × {q} = {usd(avc * q)}. With the fixed cost it is {usd(fc + avc * q)}.", usd)
    return num(R, f"The fixed cost of a firm is {usd(fc)}, and its variable cost at an output of {q} units is {usd(avc * q)}. What is its average total cost?", avc + afc, [avc, afc, F(fc + avc * q, q + 10) if nice(F(fc + avc * q, q + 10)) else None, abs(avc - afc), avc * afc], f"The total cost is {usd(fc + avc * q)}. Divided by {q} units it is {usd(avc + afc)}.", usd)
@tpl("m32_mp", 2)
def _(R):
    w, m = R.choice([(60, 12), (80, 20), (100, 20), (120, 15), (90, 15), (120, 24), (150, 25), (100, 25), (60, 20), (200, 40), (96, 12), (72, 9), (140, 20), (180, 12)]); b, g = R.choice(FIRM); inv_ = R.random() < .35; v = F(w, m)
    if inv_: return num(R, f"A worker of {b} is paid {usd(w)} a day, and the marginal cost of production is {usd(v)}. Labor is the only variable input. What is the marginal product of the last worker?", m, [w * v, w - v, w + v, v, F(m, 2)], f"Marginal cost is the wage divided by the marginal product, so the marginal product is {w} : {dec(v)} = {m} {g}.", whole=True)
    return num(R, f"A worker of {b} is paid {usd(w)} a day. The last worker adds {m} {g} a day. Labor is the only variable input. What is the marginal cost of one unit?", v, [w - m, w + m, F(m, w) if nice(F(m, w)) else None, w, m], f"Marginal cost is the wage divided by the marginal product: {usd(w)} : {m} = {usd(v)}.", usd)
@tpl("m32_change", 2)
def _(R):
    S = [("The rent that a firm pays for its building rises", "fix", 1), ("The yearly license of a firm becomes cheaper", "fix", -1), ("The firm has to pay a new lump-sum tax", "fix", 1), ("The wage of the firm's workers rises", "var", 1), ("The price of the firm's raw materials falls", "var", -1), ("The government puts a tax on each unit that the firm makes", "var", 1), ("The firm gets a subsidy for each unit that it makes", "var", -1), ("The insurance of the building becomes more expensive", "fix", 1)]
    t, k, d = R.choice(S); w = "up" if d > 0 else "down"; o = "down" if d > 0 else "up"; A = f"ATC shifts {w}, while AVC and MC stay the same"; B = f"ATC, AVC, and MC all shift {w}"; r, x = (A, B) if k == "fix" else (B, A); b, _g = R.choice(FIRM)
    return mc(f"{t}. The firm is {b}. Which of its cost curves move?", r, [x, f"Only MC shifts {w}", f"ATC, AVC, and MC all shift {o}", f"AVC and MC shift {w}, while ATC stays the same"], "A fixed cost does not depend on output, so it changes only average fixed and average total cost." if k == "fix" else "A variable cost is paid for each unit, so it changes marginal, average variable, and average total cost.")
@tpl("m32_graph", 2)
def _(R):
    fc = R.choice([18, 20, 24, 30]); k = R.choice([F(1, 4), F(3, 10), F(1, 5)]); c, v0 = R.choice([(2, 9), (F(5, 2), 10), (2, 10), (F(9, 4), 9)]); N = 10; avc = lambda q: float(k) * q * q - float(c) * q + v0; atc = lambda q: avc(q) + fc / q; mcf = lambda q: 3 * float(k) * q * q - 2 * float(c) * q + v0
    qs_ = [i / 4 for i in range(4, N * 4 + 1)]; Y = 24; cut = lambda f: [(round(q, 2), round(f(q), 2)) for q in qs_ if 0 <= f(q) <= Y]; L = [cut(mcf), cut(atc), cut(avc)]
    if any(len(x) < 12 for x in L): return None
    nm = R.sample("XYZ", 3); w = R.randrange(3); T3 = ["marginal cost", "average total cost", "average variable cost"]
    if R.random() < .5: return mc(f"The graph shows the marginal cost, average total cost, and average variable cost curves of a firm. Which curve is the {T3[w]} curve?", f"Curve {nm[w]}", [f"Curve {nm[j]}" for j in range(3) if j != w] + [f"None of them: the {T3[w]} curve must be a straight line", f"Any of them: the three curves are the same in the long run"], ["Marginal cost crosses both average curves at their lowest points.", "Average total cost lies above average variable cost by the average fixed cost.", "Average variable cost is the lower one of the two U-shaped averages."][w], g=graph((0, N + 1), (0, Y + 1), L, [(l[-1][0], l[-1][1], n) for l, n in zip(L, nm)], xl="Q", yl="cost"))
    return mc(f"The graph shows the marginal cost (MC), average total cost (ATC), and average variable cost (AVC) curves of a firm. Why does the distance between ATC and AVC become smaller as output grows?", "It is the average fixed cost, which falls as output grows", ["It is the marginal cost, which falls as output grows", "It is the total fixed cost, which falls as output grows", "It is the profit for each unit, which falls as output grows", "It is the average variable cost of labor, which falls as output grows"], "ATC = AVC + AFC. The same fixed cost is spread over more units.", key="m32g", g=graph((0, N + 1), (0, Y + 1), L, [(l[-1][0], l[-1][1], n) for l, n in zip(L, ["MC", "ATC", "AVC"])], xl="Q", yl="cost"))
@tpl("m32_lr", 2)
def _(R):
    q = R.choice([10, 20, 50, 100]); z = R.choice([-1, 0, 1]); a = R.randint(8, 30); b = a + z * R.randint(1, 5); k = 2; A = ["Economies of scale", "Constant returns to scale", "Diseconomies of scale", "Diminishing marginal returns", "A fall in fixed cost to zero"]; i = {-1: 0, 0: 1, 1: 2}[z]
    return mc(f"In the long run a firm can make {q} units at a total cost of {usd(a * q)} or {q * k} units at a total cost of {usd(b * q * k)}. What does the firm have in this range of output?", A[i], [x for j, x in enumerate(A) if j != i], f"The average cost is {usd(a)} at {q} units and {usd(b)} at {q * k} units, so it {'falls' if z < 0 else 'rises' if z > 0 else 'stays the same'} as the firm grows.")
@tpl("m32_eco", 2)
def _(R):
    rv = R.randrange(60, 200, 5); ex = R.randrange(20, rv - 20, 5); im = R.randrange(10, 70, 5); e = rv - ex - im; w = R.random() < .5; n = R.choice(NAMES); f = lambda v: usd(v * 1000)
    if e == 0: return None
    return num(R, f"{n} runs a shop. In a year the revenue is {f(rv)}, and the payments for goods, rent, and wages are {f(ex)}. {n} could earn {f(im)} in another job. What is the {'economic' if w else 'accounting'} profit?", e if w else rv - ex, [rv - ex if w else e, rv - im, rv, ex + im, -e], f"Accounting profit subtracts only the payments: {f(rv)} − {f(ex)} = {f(rv - ex)}. Economic profit subtracts the income that is given up as well: {f(e)}.", f, neg=True)
deck5("m32_deck", 2, """
Where does marginal cost cross average total cost? | At the lowest point of average total cost | At the highest point of average total cost ;; At the lowest point of marginal cost ;; Where output is zero ;; At the highest point of average fixed cost | When the next unit costs less than the average, the average falls, and when it costs more, the average rises.
Why does marginal cost rise after some output in the short run? | Because of diminishing marginal returns | Because of diseconomies of scale ;; Because fixed cost grows ;; Because the price of the product falls ;; Because demand falls | Each additional worker adds less, so each additional unit needs more labor.
A firm makes nothing this month. What costs does it have in the short run? | Only its fixed cost | No costs at all ;; Only its variable cost ;; Its marginal cost ;; Both its fixed and its variable cost | Rent and other fixed costs are paid even when output is zero.
Average fixed cost | falls all the time as output grows | is the same at every output ;; has the shape of the letter U ;; rises when marginal cost rises ;; is equal to marginal cost at its lowest point | The same amount is divided by a larger and larger number of units.
Which cost is included in economic profit but not in accounting profit? | The wage that the owner could earn elsewhere | The rent of the shop ;; The wages of the workers ;; The price of materials ;; The bill for electricity | Implicit costs are opportunity costs for which nobody sends a bill.
A firm has zero economic profit. What does it mean? | It earns as much as its resources could earn in their next best use | It is going to close ;; Its revenue is zero ;; It cannot pay its workers ;; Its accounting profit is zero as well | Economic costs already include a normal return for the owner.
What is a reason for economies of scale? | Workers can specialize, and large machines are used fully | Managers find it hard to control many departments ;; Each worker gets less space ;; The marginal product of labor falls ;; Wages in the industry rise | Specialization and large equipment lower the average cost as the firm grows.
What is a reason for diseconomies of scale? | It is hard to coordinate a very large firm | A fixed input is shared by more workers ;; Fixed cost is spread over more units ;; Materials are bought in large amounts at a discount ;; The firm is too small | In the long run there are no fixed inputs, so the reason lies in management and communication.
What does the long-run average cost curve show? | The lowest average cost of each output when all inputs can be changed | The cost of each output with one fixed factory ;; The average fixed cost in several years ;; The marginal cost of the last factory ;; The price that a firm will charge in the future | For each output the firm chooses the best size of its factory.
Two inputs are used. When does a firm make its output at the lowest cost? | When the marginal product per dollar is the same for both inputs | When it uses the same amount of both ;; When both inputs have the same marginal product ;; When it spends the same sum on both ;; When it uses only the cheaper input | If a dollar spent on labor gave more output than a dollar spent on capital, the firm could save money by using more labor.
""")
facts5("m32_facts", 2, "costs of a firm", """
+ Average total cost is the sum of average fixed cost and average variable cost
+ Marginal cost crosses average variable cost at its lowest point
+ Fixed cost does not depend on output
+ When marginal product rises, marginal cost falls
+ In the long run all costs are variable
+ Economic profit is never larger than accounting profit
+ When marginal cost is below average total cost, average total cost is falling
+ With economies of scale a larger output has a lower long-run average cost
- Marginal cost depends on fixed cost
- Average fixed cost rises as output grows
- Average total cost is the lowest where average variable cost is the lowest
- Diminishing returns are a phenomenon of the long run
- A higher rent for the building raises marginal cost
- Total cost is zero when output is zero in the short run
- Implicit costs are paid in cash to suppliers
- Marginal cost is total cost divided by output
""")

# ======== Profit maximization in perfect competition ========
@tpl("m33_table", 2)
def _(R):
    fc, m, vc = costs(R); tc = [fc] + [fc + x for x in vc]; lo = F(min(F(vc[i], i + 1) for i in range(6))); p = R.randint(max(m[2], lo.__ceil__()) + 1, m[5] + 4); q = max([i for i in range(1, 7) if m[i - 1] <= p and i >= 3], default=0)
    if p in m or not q: return None
    pr = p * q - tc[q]; ask = R.random() < .5; t = table(["output", "total cost"], [(j, usd(tc[j])) for j in range(7)]); s = f"A firm in perfect competition sells its product at {usd(p)}. The table shows its costs.\n\n{t}\n\n"
    if ask: return num(R, s + "Which output gives the largest profit?", q, [q - 1, q + 1 if q < 6 else 1, 6, 3, 2, 1, 5], f"The marginal costs are {', '.join(map(str, m))}. Unit number {q} costs {usd(m[q - 1])}, which is below the price" + (f", and the next one costs {usd(m[q])}." if q < 6 else "."), whole=True)
    if pr == 0: return None
    return num(R, s + "What is the largest profit, or the smallest loss, that the firm can get? A minus sign means a loss.", pr, [p * q, p * q - vc[q - 1], -pr, p * (q - 1) - tc[q - 1], p * 6 - tc[6] if q != 6 else p * 5 - tc[5]], f"The best output is {q}, the last unit with a marginal cost below the price. Profit is {usd(p)} × {q} − {usd(tc[q])} = {usd(pr)}.", usd, neg=True)
@tpl("m33_profit", 1)
def _(R):
    q = R.choice([10, 20, 30, 40, 50, 80, 100, 200]); p = R.randint(5, 40); atc = p + R.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5]); 
    if atc <= 2: return None
    avc = atc - R.randint(1, max(1, min(6, atc - 2))); v = (p - atc) * q
    return num(R, f"A firm in perfect competition makes {q} units, and its marginal cost is equal to the price of {usd(p)}. Its average total cost is {usd(atc)}, and its average variable cost is {usd(avc)}. What is its economic profit? A minus sign means a loss.", v, [-v, (p - avc) * q, p * q, p - atc, -p * q], f"Profit is (price − average total cost) × quantity: ({p} − {atc}) × {q} = {usd(v)}.", usd, neg=True)
@tpl("m33_shut", 2)
def _(R):
    avc = R.randint(6, 25); atc = avc + R.randint(3, 9); k = R.choice([0, 1, 2]); p = [R.randint(2, avc - 1), R.randint(avc + 1, atc - 1), R.randint(atc + 1, atc + 9)][k]; A = ["It shuts down, because the price does not cover the average variable cost", "It goes on producing at a loss, because the price covers the average variable cost", "It goes on producing and earns an economic profit", "It shuts down, because the price does not cover the average total cost", "It goes on producing with zero economic profit"]; b, _g = R.choice(FIRM)
    return mc(f"At the output where marginal cost is equal to the market price, {b} has an average total cost of {usd(atc)} and an average variable cost of {usd(avc)}. The price is {usd(p)}. Firms in this market are in perfect competition. What does the firm do in the short run?", A[k], [x for j, x in enumerate(A) if j != k], [f"{usd(p)} is less than {usd(avc)}. Each unit adds to the loss, so it is better to lose only the fixed cost.", f"{usd(p)} is less than {usd(atc)}, so there is a loss. But each unit brings more than its variable cost, and the rest helps to pay the fixed cost.", f"{usd(p)} is above the average total cost of {usd(atc)}."][k])
@tpl("m33_lr", 2)
def _(R):
    g = R.choice(["wheat", "tomatoes", "taxi rides", "cotton", "T-shirts", "eggs", "carrots", "simple websites", "roses", "honey"]); z = R.choice([1, -1])
    if R.random() < .5:
        return move(R, f"Firms in the perfectly competitive market for {g} earn economic {'profits' if z > 0 else 'losses'}. What happens in the long run?", ["the number of firms", "the market price"], (z, -z), f"{'Profits attract new firms' if z > 0 else 'Losses make some firms leave'}. Market supply shifts to the {'right' if z > 0 else 'left'}, and the price {'falls' if z > 0 else 'rises'} until economic profit is zero.")
    return move(R, f"The perfectly competitive market for {g} is in long-run equilibrium. Then demand for {g} {'increases' if z > 0 else 'decreases'}. What happens in the **short run** to a typical firm?", ["its output", "its economic profit"], (z, z), f"The market price {'rises' if z > 0 else 'falls'}. The firm moves along its marginal cost curve to a {'larger' if z > 0 else 'smaller'} output, and its economic profit becomes {'positive' if z > 0 else 'negative'}.")
@tpl("m33_graph", 3)
def _(R):
    k, c, v0 = R.choice([(.1, 1, 6), (.1, 1.2, 8), (.08, .8, 6), (.12, 1.2, 7)]); fc = R.choice([20, 30, 40]); N = 14; avc = lambda q: k * q * q - c * q + v0; atc = lambda q: avc(q) + fc / q; mcf = lambda q: 3 * k * q * q - 2 * c * q + v0
    q = R.choice([8, 9, 10, 11]); p = round(mcf(q), 1); Y = 30; sgn = p - atc(q); qq = [i / 4 for i in range(4, N * 4 + 1)]; cut = lambda f: [(x, round(f(x), 2)) for x in qq if 0 <= f(x) <= Y]
    if abs(sgn) < 1 or p > 26 or p < avc(q) + .8: return None
    A = [f"An output of {q}, with an economic profit", f"An output of {q}, with an economic loss", f"An output of {q}, with zero economic profit"]; i = 0 if sgn > 0 else 1; lo = min(range(4, N * 4 + 1), key=lambda i: atc(i / 4)) / 4; lo = round(lo)
    if lo == q: lo = q - 1
    L = [cut(mcf), cut(atc), cut(avc), [(0, p), (N + 1, p)]]
    return mc("The graph shows a firm in perfect competition. The horizontal line is the market price, which is also its marginal revenue. Which output does the firm choose, and what is the result?", A[i], [A[1 - i], A[2], f"An output of {lo}, with {'an economic profit' if i == 0 else 'an economic loss'}", f"An output of zero, because the firm shuts down"], f"The firm produces where MC crosses the price line, at {q} units. There the price is {'above' if i == 0 else 'below'} ATC" + (", so each unit brings a profit." if i == 0 else " but above AVC, so the firm goes on producing at a loss."), g=graph((0, N + 2), (0, Y + 2), L, [(L[0][-1][0], L[0][-1][1], "MC"), (L[1][-1][0], L[1][-1][1], "ATC"), (L[2][-1][0], L[2][-1][1] - 3.2, "AVC"), (1.5, p, "P = MR")], xl="Q", yl="cost"))
deck5("m33_deck", 2, """
Why is the demand curve of a firm in perfect competition horizontal? | The firm is so small that it can sell any amount at the market price | Buyers do not care about the price ;; The firm sets the price itself ;; The government fixes the price ;; The firm sells a product that nobody else has | The firm is a price taker: at a higher price it would sell nothing.
Which rule gives the output with the largest profit for any firm? | Marginal revenue is equal to marginal cost | Average revenue is equal to average cost ;; Total revenue is at its maximum ;; Average total cost is at its minimum ;; Marginal cost is at its minimum | While one more unit adds more to revenue than to cost, it is worth making.
What is the short-run supply curve of a firm in perfect competition? | The part of its marginal cost curve above the minimum of average variable cost | The whole marginal cost curve ;; The average total cost curve ;; The part of its marginal cost curve above average fixed cost ;; The average variable cost curve above marginal cost | The firm offers the quantity where P = MC, as long as the price covers the variable cost.
What is true in the long-run equilibrium of perfect competition? | Price is equal to marginal cost and to the minimum of average total cost | Price is greater than average total cost ;; Price is equal to average variable cost only ;; Firms earn an economic profit ;; Marginal cost is at its minimum | Entry and exit bring economic profit to zero, and firms produce at the lowest average cost.
Why is perfect competition called allocatively efficient? | Price is equal to marginal cost | Price is equal to average fixed cost ;; Firms earn profits ;; All people get the same quantity ;; Output is as large as possible | The value of the last unit for buyers is equal to its cost for society.
The fixed cost of a firm in perfect competition rises, but the firm stays in the market. What happens in the short run? | Its output stays the same, and its profit falls | Its output falls, and its price rises ;; Its output rises, and its profit stays the same ;; Its output and its profit both stay the same ;; It shuts down at once | Fixed cost does not change marginal cost, so the best output is the same.
A firm in perfect competition has a marginal cost below the price at its present output. What should it do? | Produce more | Produce less ;; Raise its price ;; Lower its price ;; Shut down | One more unit brings more than it costs.
Which market is the closest to perfect competition? | The market for wheat | The market for cars ;; The market for mobile networks ;; The supply of tap water in a city ;; The market for restaurant meals | Many farmers sell the same product, and none of them can change its price.
Demand in a competitive industry with constant costs has increased. What happens to the price in the long run? | It returns to its old level | It stays higher than before ;; It falls below its old level ;; It becomes equal to average fixed cost ;; It rises without a limit | New firms enter until the price is again equal to the minimum of average total cost, which has not changed.
When does a firm leave a competitive market in the long run? | When the price is below its average total cost | When the price is below its marginal revenue ;; When its economic profit is zero ;; When its accounting profit is positive ;; When its fixed cost is greater than zero | In the long run all costs can be avoided, so the firm needs to cover all of them.
""")
facts5("m33_facts", 1, "perfect competition", """
+ A firm in perfect competition takes the market price as given
+ For a firm in perfect competition marginal revenue is equal to the price
+ Firms can enter and leave a competitive market freely
+ In the long run economic profit in perfect competition is zero
+ A firm may go on producing at a loss in the short run
+ A firm shuts down if the price is below the minimum of average variable cost
+ All firms in perfect competition sell the same kind of product
- A firm in perfect competition can raise its price without losing buyers
- A firm should close as soon as the price is below average total cost, even in the short run
- In the long run firms in perfect competition earn large economic profits
- A firm in perfect competition produces where total revenue is the largest
- In perfect competition there are only a few sellers
- The market demand curve in perfect competition is horizontal
- New firms enter a competitive market when there are economic losses
""")
