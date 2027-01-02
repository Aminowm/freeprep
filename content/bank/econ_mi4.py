"""AP Microeconomics, part 4: factor markets, market failure, and the role of government."""
from .econ import *
from .econ_mi import inv
from .econ_mi2 import FIRM, prod

# ======== Labor demand ========
@tpl("m51_mrp", 1)
def _(R):
    mp, tp, _k = prod(R); p = R.choice([2, 3, 4, 5, 6, 8, 10]); w, g = R.choice(FIRM); i = R.randrange(1, 6)
    return num(R, f"{up(w)} sells its product at {usd(p)} in a perfectly competitive market.\n\n{table(['workers', 'daily output'], [(j, tp[j - 1] if j else 0) for j in range(7)])}\n\nWhat is the marginal revenue product of worker number {i + 1}?", mp[i] * p, [mp[i], tp[i] * p, mp[i - 1] * p, F(tp[i] * p, i + 1) if nice(F(tp[i] * p, i + 1)) else None, mp[i] + p], f"The worker adds {tp[i]} − {tp[i - 1]} = {mp[i]} units. At {usd(p)} each they bring {usd(mp[i] * p)}.", usd)
@tpl("m51_hire", 2)
def _(R):
    mp, tp, k = prod(R, 6, 1); p = R.choice([2, 3, 4, 5, 6, 8, 10]); q = R.randint(1, 5); hi, lo = mp[q - 1] * p, mp[q] * p; c = (hi + lo) // 2
    if c in (hi, lo): return None
    w, g = R.choice(FIRM); ask = R.random() < .65; t = table(['workers', 'daily output'], [(j, tp[j - 1] if j else 0) for j in range(7)]); s = f"{up(w)} sells its product at {usd(p)} and hires workers at {usd(c)} a day. Both markets are perfectly competitive.\n\n{t}\n\n"
    if ask: return num(R, s + "How many workers should it hire to get the largest profit?", q, [q + 1, q - 1 if q > 1 else None, 6, q + 2, 1, 2, 3, 4, 5], f"The marginal revenue products are {', '.join(usd(m * p) for m in mp)}. Worker number {q} brings {usd(hi)}, which is more than the wage, and number {q + 1} would bring only {usd(lo)}.", whole=True)
    p2 = p + R.choice([1, 2, 3]); q2 = sum(m * p2 > c for m in mp)
    if q2 == q or any(m * p2 == c for m in mp): return None
    return num(R, s + f"The price of the product rises to {usd(p2)}. How many **more** workers will it hire?", q2 - q, [q2, q, q2 - q + 1, 0, q2 - q + 2], f"At {usd(p)} it hires {q}. At {usd(p2)} the marginal revenue products are {', '.join(usd(m * p2) for m in mp)}, so it hires {q2}.", whole=True)
JOB = [("bakers", "bread", "ovens that bakers work with"), ("carpenters", "wooden furniture", "tools that carpenters work with"), ("pickers", "apples", "ladders and baskets that pickers use"), ("tailors", "suits", "sewing machines that tailors work with"), ("programmers", "mobile games", "computers that programmers use"), ("drivers", "taxi rides", "cars that drivers use"), ("potters", "vases", "kilns that potters use")]
@tpl("m51_shift", 2)
def _(R):
    a, g, t = R.choice(JOB); E = [(f"The price of {g} rises", "D", 1, "The marginal revenue product of each worker grows"), (f"The demand for {g} falls", "D", -1, "The price of the product falls, and so does the marginal revenue product"), (f"Training makes {a} more productive", "D", 1, "The marginal product grows"), (f"The {t} become better", "D", 1, "Better capital raises the marginal product of labor"), (f"Many people move to the country and look for work as {a}", "S", 1, "There are more workers at each wage"), (f"Many {a} leave for jobs in other industries", "S", -1, "There are fewer workers at each wage"), (f"A new license makes it harder to begin to work as one of the {a}", "S", -1, "Fewer people can offer this work")]
    e, c, d, y = R.choice(E); return move(R, f"{e}. What happens in the perfectly competitive labor market for {a}?", ["the wage", "employment"], (d, d) if c == "D" else (-d, d), f"{y}. {'Demand for labor' if c == 'D' else 'Supply of labor'} {'increases' if d > 0 else 'decreases'}.")
@tpl("m51_mix", 2)
def _(R):
    w, r = R.sample([5, 8, 10, 12, 15, 20, 25, 30, 40, 50], 2); x, y = R.choice([(i, j) for i in range(1, 9) for j in range(1, 9) if i != j]); eq = R.random() < .2
    if eq: y = x
    A = ["Use more labor and less capital", "Use more capital and less labor", "Keep the present combination", "Use more of both, because both are productive", "Use less of both, because both cost money"]; i = 2 if eq else 0 if x > y else 1
    return mc(f"A firm wants to keep its output and lower its cost. The marginal product of labor is {w * x} units, and the wage is {usd(w)} an hour. The marginal product of capital is {r * y} units, and its rental price is {usd(r)} an hour. What should the firm do?", A[i], [z for j, z in enumerate(A) if j != i], f"A dollar spent on labor gives {w * x} : {w} = {x} units, and a dollar spent on capital gives {r * y} : {r} = {y}. " + ("They are equal, so the cost is already the lowest possible." if eq else f"Move money to {'labor' if x > y else 'capital'} until the two numbers are equal."))
@tpl("m51_need", 2)
def _(R):
    w, r = R.sample([5, 8, 10, 12, 15, 20, 25, 30, 40, 50], 2); k = R.randint(2, 9); ask = R.random() < .5
    if ask: return num(R, f"A firm makes its output at the lowest cost. The wage is {usd(w)} an hour, and the marginal product of labor is {w * k} units. Capital costs {usd(r)} an hour. What is the marginal product of capital?", r * k, [w * k, k, r + k, F(w * k * w, r) if nice(F(w * k * w, r)) else None, r * k + w], f"At the lowest cost the marginal product per dollar is the same: {w * k} : {w} = {k}. So for capital it is {k} × {r} = {r * k}.")
    return num(R, f"A firm makes its output at the lowest cost. The marginal product of labor is {w * k} units, and the marginal product of capital is {r * k} units. Capital costs {usd(r)} an hour. What is the wage?", w, [r, k, w + r, F(r * r, w) if nice(F(r * r, w)) else None, w * 2], f"Capital gives {r * k} : {r} = {k} units per dollar. Labor must give the same, so the wage is {w * k} : {k} = {usd(w)}.", usd)
@tpl("m51_graph", 2)
def _(R):
    a = R.choice([10, 12, 14, 16]); k = R.choice([1, 10, 100]); w1, w2 = R.sample(range(2, a - 2), 2); n1, n2 = (a - w1) * k, (a - w2) * k; un = {1: "workers", 10: "tens of workers", 100: "hundreds of workers"}[k]
    return num(R, f"The line MRP shows the marginal revenue product of labor of a firm, in dollars per hour. The quantity of labor is in {un}. The labor market is perfectly competitive. The wage changes from {usd(w1)} to {usd(w2)} an hour. By how many workers does employment in this firm change?", abs(n1 - n2), [n1, n2, abs(w1 - w2) if k > 1 else n1 + n2, n1 + n2, abs(n1 - n2) + k], f"The firm hires up to the point where MRP is equal to the wage: {n1} workers at {usd(w1)} and {n2} at {usd(w2)}. Employment {'falls' if n2 < n1 else 'rises'} by {abs(n1 - n2)}.", whole=True, g=graph((0, a + 1), (0, a + 1), [[(0, a), (a, 0)]], [(a - 2, 2, "MRP")], xl="L", yl="$"))
deck5("m51_deck", 2, """
Why is the demand for labor called a derived demand? | It comes from the demand for the product that workers make | It is calculated with a derivative ;; It comes from the supply of labor ;; It is set by the government ;; It comes from the wishes of workers | If nobody wants shoes, nobody needs shoemakers.
Which rule tells a firm in competitive markets how many workers to hire? | Hire until the marginal revenue product is equal to the wage | Hire until the marginal product is equal to zero ;; Hire until the average product is equal to the wage ;; Hire until total output is at its maximum ;; Hire as many workers as want to come | The next worker is worth hiring if he or she brings at least as much as the wage.
Why does the marginal revenue product curve of labor slope downward in a competitive product market? | The marginal product of labor falls as more workers are hired | The wage falls as more workers are hired ;; The price of the product rises with output ;; Workers become lazy ;; The supply of labor slopes upward | The price is the same for all units, so the fall comes only from diminishing returns.
A firm is a monopoly in its product market. Why does its marginal revenue product fall faster than that of a competitive firm? | Its marginal revenue falls as output grows | Its workers are less productive ;; It pays higher wages ;; It uses no capital ;; Its marginal product grows | MRP = MP × MR, and for a monopoly both parts fall.
A firm in a perfectly competitive labor market faces which supply curve of labor? | A horizontal line at the market wage | A vertical line ;; A line that slopes downward ;; A curve that slopes upward above the market wage ;; The marginal product curve | The firm is small, so it can hire any number of workers at the market wage.
Robots that replace cashiers become cheaper. What is likely to happen in the market for cashiers? | The demand for cashiers decreases | The demand for cashiers increases ;; The supply of cashiers decreases, and the wage rises ;; The marginal product of cashiers grows ;; Nothing changes | The robots are a substitute for this kind of labor.
Why do surgeons earn more than waiters, according to the theory of factor markets? | Few people have the skill, and their marginal revenue product is high | Surgeons work longer hours in all countries ;; The government sets all wages ;; Waiters have no marginal product ;; The supply of surgeons is perfectly elastic | High demand and small supply lead to a high wage.
A union convinces people to buy more goods made by its members. What happens? | The demand for the labor of its members increases, and wages rise | The supply of labor increases, and wages fall ;; Employment falls, because wages rise along the demand curve ;; The marginal product falls ;; The price of the goods falls | A stronger demand for the product raises the demand for labor.
""")
facts5("m51_facts", 1, "the demand for labor", """
+ Marginal revenue product is marginal product times marginal revenue
+ A higher price of the product raises the demand for labor that makes it
+ In a competitive labor market the marginal factor cost is equal to the wage
+ The demand for labor of a firm is its marginal revenue product curve
+ Better machines can raise the demand for labor that works with them
+ A higher wage lowers the quantity of labor demanded
+ The demand for labor is derived from the demand for goods
- A higher wage shifts the demand curve for labor to the left
- A firm should hire workers until their marginal product is zero
- Marginal revenue product is the total revenue divided by the number of workers
- A fall in the price of the product raises the demand for labor
- In a competitive labor market one firm can change the market wage
- The demand for labor does not depend on technology
- A more productive worker has a lower marginal revenue product
""")

# ======== Monopsony ========
@tpl("m52_mfc", 2)
def _(R):
    a, d = R.randint(5, 20), R.randint(1, 4); W = [a + d * j for j in range(6)]; i = R.randint(2, 6); v = W[i - 1] * i - W[i - 2] * (i - 1)
    return num(R, f"A mine is the only employer in a town and pays all its workers the same wage.\n\n{table(['hourly wage', 'number of workers who want the job'], [(usd(W[j]), j + 1) for j in range(6)])}\n\nWhat is the marginal factor cost of worker number {i}?", v, [W[i - 1], W[i - 1] * i, d, W[i - 2], W[i - 1] + 1, v + d], f"The total wage cost is {W[i - 2]} × {i - 1} = {usd(W[i - 2] * (i - 1))} for {i - 1} and {W[i - 1]} × {i} = {usd(W[i - 1] * i)} for {i}. The difference is {usd(v)}. It is more than the wage, because all the others have to be paid more as well.", usd)
@tpl("m52_hire", 3)
def _(R):
    a, d = R.randint(4, 12), R.randint(1, 3); W = [a + d * j for j in range(6)]; M = [W[j] * (j + 1) - (W[j - 1] * j if j else 0) for j in range(6)]; top = R.randint(M[3], M[5] + 8); s = R.randint(1, 4); P = [top - s * j for j in range(6)]; q = sum(x >= y for x, y in zip(P, M)); comp = sum(x >= y for x, y in zip(P, W))
    if q in (0, 6) or any(x == y for x, y in zip(P, M)) or comp == q or min(P) <= 0: return None
    t = table(["workers", "wage needed to attract them", "marginal revenue product"], [(j + 1, usd(W[j]), usd(P[j])) for j in range(6)]); w = R.random() < .5; S = f"A factory is the only employer on an island and pays all its workers the same hourly wage.\n\n{t}\n\n"
    if w: return num(R, S + "How many workers does it hire?", q, [comp, q + 1, q - 1 if q > 1 else None, 6, 1, 2, 3, 4, 5], f"The marginal factor costs are {', '.join(usd(m) for m in M)}. The marginal revenue product is at least as high only up to worker number {q}.", whole=True)
    return num(R, S + "What hourly wage does it pay?", W[q - 1], [P[q - 1], M[q - 1], W[comp - 1], W[q] if q < 6 else None, W[0], P[q]], f"The marginal factor costs are {', '.join(usd(m) for m in M)}, so it hires {q}. The wage is read from the supply of labor: {usd(W[q - 1])} is enough to attract {q}.", usd)
def mono(R):
    b, d = R.choice([(1, 1), (2, 1), (1, 2), (1, F(1, 2)), (2, 2), (F(1, 2), F(1, 2)), (F(1, 2), F(1, 4))]); n = R.choice([4, 6, 8, 10, 12, 20]); c = R.randint(2, 10); a = c + (b + 2 * d) * n; lc = (a - c) / (b + d); return F(a), F(b), F(c), F(d), F(n), F(lc)
def lin(a, b, s, v="L"): return f"{dec(a)} {'-' if s < 0 else '+'} {dec(b) if b != 1 else ''}{v}"
@tpl("m52_lin", 3)
def _(R):
    a, b, c, d, n, lc = mono(R); w = R.choice(["n", "w", "gap", "comp"]); S = f"A monopsony has the marginal revenue product of labor $MRP = {lin(a, b, -1)}$. The supply of labor is $W = {lin(c, d, 1)}$, where $W$ is the hourly wage in dollars. "; m = f"The marginal factor cost rises twice as fast as the wage: $MFC = {lin(c, 2 * d, 1)}$. It is equal to MRP at $L = {dec(n)}$. "
    if w == "n": return num(R, S + "How many workers does it hire?", n, [lc if nice(lc) else None, n + 2, n * 2, a / b if nice(a / b) else None, n - 1], m)
    if w == "w": return num(R, S + "What wage does it pay?", c + d * n, [a - b * n, c + d * lc if nice(lc) and nice(c + d * lc) else None, c + 2 * d * n + 1, c, c + d * n + 2], m + f"The wage comes from the supply curve: {dec(c)} + {dec(d * n)} = {usd(c + d * n)}.", usd)
    if w == "gap": return num(R, S + "By how much is the marginal revenue product of its last worker greater than the wage?", (a - b * n) - (c + d * n), [a - b * n, c + d * n, b * n if b * n != d * n else None, d * n + c * 2, d], m + f"There MRP is {usd(a - b * n)}, and the wage is {usd(c + d * n)}.", usd)
    if not nice(lc) or lc.denominator > 1: return None
    return num(R, S + "How many **more** workers would be hired in a perfectly competitive market with the same curves?", lc - n, [lc, n, lc + n, lc - n + 1, 0], m + f"In a competitive market the wage is equal to MRP: ${lin(a, b, -1)} = {lin(c, d, 1)}$, so $L = {dec(lc)}$. The difference is {dec(lc - n)}.")
@tpl("m52_graph", 2)
def _(R):
    c, n = R.choice([(1, 3), (2, 3), (1, 4), (2, 4), (3, 3), (4, 3), (0, 4), (3, 4)]); a = c + 3 * n; w = R.choice(["wage", "workers", "mrp", "cw"]); k = R.choice([1, 10, 100]); un = {1: "workers", 10: "tens of workers", 100: "hundreds of workers"}[k]; lc = F(a - c, 2)
    if lc.denominator > 1 and w == "cw": w = "wage"
    X = a; top = a + 1; g = graph((0, X + 1), (0, a + 2), [[(0, a), (a, 0)], [(0, c), (top - c, top)], [(0, c), (F(top - c, 2), top)]], [(a - 2, 2, "MRP"), (top - c - 1, top - 1, "S"), (F(top - c, 2) - F(1, 2), top - 1, "MFC")], xl="L", yl="$")
    S = f"The graph shows a firm that is the only employer in its region. MFC is its marginal factor cost of labor, and S is the supply of labor. Wages are in dollars per hour, and labor is in {un}. "; m = f"MFC crosses MRP at {n * k} workers. "
    if w == "workers": return num(R, S + "How many workers does it hire?", n * k, [lc * k, a * k, (n + 1) * k, (n - 1) * k, 2 * n * k], m, whole=True, g=g)
    if w == "wage": return num(R, S + "What wage does it pay?", c + n, [a - n, c + lc if lc.denominator == 1 else c + n + 1, c, a, c + n - 1], m + f"The supply curve shows that a wage of {usd(c + n)} is enough to attract them.", usd, g=g)
    if w == "mrp": return num(R, S + "What is the marginal revenue product of the last worker whom it hires?", a - n, [c + n, c + lc if lc.denominator == 1 else a - n - 1, a, a - n + 1, c], m + f"There MRP is {usd(a - n)}, while the wage is only {usd(c + n)}.", usd, g=g)
    return num(R, S + "What wage would there be in a perfectly competitive market with the same demand and supply?", c + lc, [c + n, a - n, a, c, c + lc + 1], f"In a competitive market S crosses MRP at a wage of {usd(c + lc)}.", usd, g=g)
@tpl("m52_min", 3)
def _(R):
    a, b, c, d, n, lc = mono(R); wm, wc = c + d * n, c + d * lc
    if not nice(wc) or lc.denominator > 1: return None
    x = R.choice([v for v in range(int(wm) + 1, int(a - b * n) + 1)] or [0]); 
    if x in (0, wm) or not nice((x - c) / d): return None
    sl, dl = (x - c) / d, (a - x) / b; m = min(sl, dl)
    if m.denominator > 1 or dl.denominator > 1 or sl.denominator > 1: return None
    return num(R, f"A monopsony has the marginal revenue product of labor $MRP = {lin(a, b, -1)}$. The supply of labor is $W = {lin(c, d, 1)}$. Without regulation it hires {dec(n)} workers at {usd(wm)} an hour. The government sets a minimum wage of {usd(x)} an hour. How many workers will it hire now?", m, [n, max(sl, dl) if sl != dl else n + 1, n - 1, a / b if nice(a / b) else None, n + lc], f"Now each worker costs {usd(x)}, so the marginal factor cost is {usd(x)} as long as people come at this wage. At this wage {dec(sl)} people want to work, and it pays to hire up to {dec(dl)}. The smaller number is {dec(m)}. Employment has {'grown' if m > n else 'not grown'}.")
deck5("m52_deck", 2, """
What is a monopsony? | The only buyer in a market, such as the only employer in a town | The only seller in a market ;; A market with two sellers ;; A union of all workers ;; A firm with no fixed costs | “Mono” means one, and here there is one buyer.
Why is the marginal factor cost of a monopsony greater than the wage? | To hire one more worker, it has to raise the wage of all its workers | It pays a tax on each worker ;; New workers are more productive ;; Its product becomes cheaper ;; It has to train each new worker | The supply curve of labor slopes upward for the firm itself.
Compared with a competitive labor market, what does a monopsony do? | It hires fewer workers at a lower wage | It hires more workers at a lower wage ;; It hires fewer workers at a higher wage ;; It hires more workers at a higher wage ;; It hires the same number at a lower wage | It stops where MFC = MRP and pays the wage from the supply curve.
Where does a monopsony find the wage that it pays? | On the labor supply curve, at the number of workers it has chosen | On the marginal factor cost curve ;; On the marginal revenue product curve ;; Where supply crosses marginal revenue product ;; On the demand curve for its product | It pays only what is needed to attract this number of workers.
How can a minimum wage raise employment in a monopsony? | It makes the marginal factor cost equal to the minimum wage over some range | It raises the marginal product of workers ;; It lowers the number of people who want to work ;; It shifts the marginal revenue product to the right ;; It makes the product more expensive | The firm no longer has to raise everybody's pay to attract one more worker.
How do nurses in a town with a single hospital gain when a second hospital opens? | The employers compete for them, so wages rise | The supply of nurses becomes vertical ;; Their marginal product falls ;; The marginal factor cost of each hospital becomes infinite ;; The demand for nurses falls | Competition between buyers of labor weakens monopsony power.
A monopsony can pay each worker exactly the lowest wage that this worker accepts. How many workers does it hire? | As many as a competitive market would | Fewer than a monopsony with one wage ;; None ;; As many as want to work at any wage ;; Half of the competitive number | The cost of one more worker is then just his or her own wage, so hiring goes on until the supply curve meets MRP.
Why does a monopsony in the labor market cause a deadweight loss? | Some workers who would bring more than the wage they ask for are not hired | It earns a profit ;; It pays all its workers the same ;; Its product is too cheap ;; It has no fixed costs | Employment is below the level where supply meets the marginal revenue product.
""")
facts5("m52_facts", 2, "monopsony in the labor market", """
+ A monopsony hires workers until marginal factor cost is equal to marginal revenue product
+ The wage in a monopsony is below the marginal revenue product of the last worker
+ A monopsony hires fewer workers than a competitive market would
+ The marginal factor cost curve of a monopsony lies above the supply curve of labor
+ A minimum wage can raise employment in a monopsony
+ A monopsony faces the market supply curve of labor
- A monopsony pays a wage equal to marginal factor cost
- A monopsony is the only seller of a product
- A minimum wage always lowers employment in a monopsony
- A monopsony can hire any number of workers at the market wage
- The wage in a monopsony is higher than in a competitive market
- A monopsony hires workers until their average product is equal to the wage
- For a monopsony the marginal factor cost is the same as the wage
""")

# ======== Externalities ========
@tpl("m61_neg", 3)
def _(R):
    b, d = R.choice([(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (F(1, 2), F(1, 2)), (3, 1)]); k = R.randint(2, 5); e = (b + d) * k; q = k + R.randint(3, 12); c = R.randint(1, 8); a = c + (b + d) * q; w = R.choice(["q", "opt", "tax", "dwl", "price"]); o = q - k; g = R.choice(["paper", "cement", "leather", "paint", "plastic", "steel"])
    S = f"Production of {g} pollutes a river. Demand is $P = {inv(a, b, -1)}$, and private marginal cost is $P = {inv(c, d, 1)}$. Each unit causes damage of {usd(e)} to other people. "; m = f"The market makes {dec(q)} units, where demand meets private cost. With the damage, marginal social cost is {usd(e)} higher, and the efficient output is {dec(o)}. "
    if w == "q": return num(R, S + "By how many units is the market output greater than the efficient one?", k, [q, o, q + o, k + 1, e], m)
    if w == "opt": return num(R, S + "What is the efficient output for society?", o, [q, q + k, k, o + 1, o - 1], m)
    if w == "tax": return num(R, S + "Which tax on each unit leads to the efficient output?", e, [e / 2, e * k, (a - b * o), e + 1, a - b * q], m + "The tax has to be equal to the marginal external cost.", usd)
    if w == "price": return num(R, S + "What price will buyers pay if a tax equal to the damage is put on each unit?", a - b * o, [a - b * q, a - b * q + e, e, c + d * o if c + d * o != e else None, a - b * o + 1], m + f"At {dec(o)} units demand gives a price of {usd(a - b * o)}.", usd)
    return num(R, S + "What is the deadweight loss without regulation?", e * k / 2, [e * k, e * q, e * o, e * k / 4, e], m + f"The loss is the triangle {usd(e)} × {k} : 2 = {usd(e * k / 2)}.", usd)
@tpl("m61_pos", 3)
def _(R):
    b, d = R.choice([(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (F(1, 2), F(1, 2)), (3, 1)]); k = R.randint(2, 5); e = (b + d) * k; q = R.randint(3, 12); c = R.randint(1, 8); a = c + (b + d) * q; w = R.choice(["opt", "sub", "dwl", "pay"]); o = q + k; g = R.choice(["vaccinations", "flower gardens in front of houses", "courses of first aid", "bee hives near orchards"])
    S = f"Each of the {g} brings a benefit of {usd(e)} to other people. Private demand is $P = {inv(a, b, -1)}$, and marginal cost is $P = {inv(c, d, 1)}$. "; m = f"The market quantity is {dec(q)}. Marginal social benefit is {usd(e)} above demand, and it meets marginal cost at {dec(o)}. "
    if w == "opt": return num(R, S + "What quantity is efficient for society?", o, [q, q - k if q > k else None, k, o + 1, o + k], m)
    if w == "sub": return num(R, S + "Which subsidy for each unit leads to the efficient quantity?", e, [e / 2, e * k, c + d * o, e + 1, e * 2], m + "The subsidy has to be equal to the marginal external benefit.", usd)
    if w == "pay": return num(R, S + "What price do buyers pay when a subsidy equal to the external benefit leads to the efficient quantity?", a - b * o, [c + d * o, c + d * q, e, a - b * o + 1, a - b * q + e], m + f"At {dec(o)} units private demand gives {usd(a - b * o)}, and sellers receive {usd(c + d * o)} with the subsidy.", usd) if a - b * o > 0 else None
    return num(R, S + "What is the deadweight loss without any policy?", e * k / 2, [e * k, e * q, e * o, e * k / 4, e], m + f"The loss is the triangle {usd(e)} × {k} : 2 = {usd(e * k / 2)}.", usd)
@tpl("m61_table", 2)
def _(R):
    n = 6; b = sorted(R.sample(range(20, 80), n), reverse=True); c = sorted(R.sample(range(3, 50), n)); e = R.randint(4, 20); q = sum(x >= y for x, y in zip(b, c)); o = sum(x >= y + e for x, y in zip(b, c))
    if q == o or o == 0 or any(x == y or x == y + e for x, y in zip(b, c)): return None
    ask = R.random() < .6; t = table(["units", "marginal benefit", "private marginal cost", "external cost"], [(j + 1, usd(b[j]), usd(c[j]), usd(e)) for j in range(n)]); S = f"The table is for a small market. The external cost is the damage from each unit to people who neither buy nor sell it.\n\n{t}\n\n"
    return num(R, S + ("Which quantity is efficient for society?" if ask else "Which quantity will the market reach without regulation?"), o if ask else q, [q if ask else o, n, 1, (o if ask else q) + 1, 2, 3, 4, 5], f"Without regulation people compare the benefit with the private cost, which gives {q}. With the external cost the marginal social costs are {', '.join(usd(x + e) for x in c)}, and the benefit covers them up to unit {o}.", whole=True)
sets5("m61_sets", 1, """
a negative externality : smoke from a factory gets into the homes of neighbors ; loud music at night keeps the street awake ; a driver adds to a traffic jam and slows down others ; waste from a farm kills fish in a river ; cigarette smoke bothers people at a bus stop
a positive externality : a vaccinated child does not infect classmates ; a restored old house makes the whole street more pleasant ; bees of a beekeeper pollinate the trees of a neighbor ; a company publishes research that other firms use for free ; a neighbor's bright lamp makes the yard safer for everyone
a private cost or benefit without an externality : a bakery pays for its flour ; a student enjoys a cake that he or she bought ; a firm pays its workers ; a reader pays for a book and likes it ; a cafe pays rent for its room
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "")
@tpl("m61_fix", 2)
def _(R):
    N = [("A factory makes paint and lets out smoke that harms people nearby", -1), ("Drivers use a crowded road for free and slow each other down", -1), ("A tannery pollutes a lake where people fish", -1), ("Planes over a city make noise that bothers the residents", -1), ("Vaccination protects those who are not vaccinated as well", 1), ("Education makes a person a better neighbor and voter, and others gain from it", 1), ("Planting trees along a street cleans the air for everybody", 1), ("Basic research of one firm helps many other firms", 1)]
    t, z = R.choice(N); A = ["The market quantity is too large, and a tax on each unit can correct it", "The market quantity is too small, and a subsidy for each unit can correct it", "The market quantity is too large, and a subsidy for each unit can correct it", "The market quantity is too small, and a tax on each unit can correct it", "The market quantity is efficient, and no policy can improve it"]; i = 0 if z < 0 else 1
    return mc(f"{t}. What is true about the free market here?", A[i], [x for j, x in enumerate(A) if j != i], "Marginal social cost is higher than private cost, and the market does not see the difference." if z < 0 else "Marginal social benefit is higher than private benefit, and buyers do not take the difference into account.")
@tpl("m61_coase", 3)
def _(R):
    d, c = R.sample(range(20, 200, 10), 2); own = R.random() < .5; w1, w2 = R.choice([("A workshop", "a music teacher who lives next door"), ("A cafe with loud music", "a doctor's office next door"), ("A paint factory", "a fish farm down the river"), ("A farm with a strong smell", "a small hotel nearby")]); quiet = c < d; r = f"The {'owner of the business' } "
    a, b = ("the business", "the neighbor"); S = f"{w1} harms {w2}. The harm costs the neighbor {usd(d)} a day. The business can remove it at a cost of {usd(c)} a day. The law gives the right to {'decide to the business: it may go on as before' if own else 'the neighbor: the harm is allowed only with the consent of the neighbor'}. They can bargain without any costs. "
    if quiet: right = f"The harm is removed, and the neighbor pays the business between {usd(c)} and {usd(d)} a day" if own else "The harm is removed, and the business pays for it itself"; wr = ["The harm stays, because the law allows it" if own else f"The harm stays, and the business pays the neighbor more than {usd(d)} a day", f"The harm stays, and the business pays the neighbor between {usd(c)} and {usd(d)} a day", "The business has to close", "The harm is removed, and the business pays for it itself" if own else f"The harm is removed, and the neighbor pays the business {usd(c + d)} a day"]
    else: right = "The harm stays, and nobody pays anything" if own else f"The harm stays, and the business pays the neighbor between {usd(d)} and {usd(c)} a day"; wr = [f"The harm is removed, and the neighbor pays the business between {usd(d)} and {usd(c)} a day", "The harm is removed, and the business pays for it itself", "The business has to close", f"The harm stays, and the business pays the neighbor between {usd(d)} and {usd(c)} a day" if own else "The harm stays, and nobody pays anything"]
    return mc(S + "What result is likely?", right, wr, f"The efficient result is to {'remove the harm' if quiet else 'leave the harm'}, because {usd(min(c, d))} is less than {usd(max(c, d))}. By the Coase theorem bargaining leads to it whoever has the right. The right decides only who pays whom.")
@tpl("m61_graph", 2)
def _(R):
    c, q, e = R.choice([(1, 4, 2), (1, 5, 2), (2, 4, 2), (1, 5, 4), (2, 5, 4), (1, 6, 4), (2, 6, 2), (3, 4, 2), (2, 4, 4)]); a = c + 2 * q; o = q - F(e, 2); p = c + q; neg = R.random() < .55; k = R.choice([1, 10, 100]); un = {1: "units", 10: "tens of units", 100: "hundreds of units"}[k]; w = R.choice(["opt", "mar", "per", "dwl"]); X = a; Y = a + 2
    if neg: g = graph((0, X + 1), (0, Y + 1), [[(0, a), (a, 0)], [(0, c), (Y - c, Y)], [(0, c + e), (Y - c - e, Y)]], [(a - 2.6, 2.6, "MSB"), (Y - c - .4, Y - .4, "MPC"), (Y - c - e - .9, Y - .9, "MSC")]); S = f"The graph shows a market with a negative externality of production, with quantities in {un}. "; e1, e2 = "MPC", "MSC"
    else: o = q + F(e, 2); Y = a + e; g = graph((0, a + 1), (0, Y + 1), [[(0, a), (a, 0)], [(0, a + e), (min(a + 1, a + e), max(0, e - 1))], [(0, c), (a, c + a)] if c + a <= Y + 1 else [(0, c), (Y - c, Y)]], [(a - 2, 2, "MPB"), (a - 1.5, e + 1.5, "MSB"), (min(a, Y - c) - 1, min(c + a, Y) - 1, "MSC")]); S = f"The graph shows a market with a positive externality of consumption, with quantities in {un}. "; e1, e2 = "MPB", "MSB"
    m = f"The market quantity is {q * k}, where {'MSB crosses MPC' if neg else 'MPB crosses MSC'}. The efficient quantity is {dec(o * k)}, where MSB crosses MSC. "
    if w == "opt": return num(R, S + "Which quantity is efficient for society?", o * k, [q * k, (o + (1 if neg else -1) * e) * k, a * k, (o - 1) * k, (o + 3) * k], m, whole=True, g=g)
    if w == "mar": return num(R, S + "Which quantity will the market reach without any policy?", q * k, [o * k, (q + 1) * k, a * k, (q - 2) * k, (q + 3) * k], m, whole=True, g=g)
    if w == "per": return num(R, S + f"Which {'tax on' if neg else 'subsidy for'} each unit would lead to the efficient quantity?", e, [e + 1, F(e, 2), p, e * 2, p + e], f"It has to be equal to the vertical distance between {e1} and {e2}, which is {usd(e)}.", usd, g=g)
    return num(R, S + "What is the deadweight loss without any policy?", F(e * e, 4) * k, [F(e * e, 2) * k, e * k, e * q * k, F(e * e, 8) * k, p * k], m + f"The loss is the triangle {usd(e)} × {dec(abs(q - o) * k)} : 2 = {usd(F(e * e, 4) * k)}.", usd, g=g)
deck5("m61_deck", 2, """
What is an externality? | A cost or a benefit that falls on people outside the deal | A cost that a firm pays to its workers ;; A tax on goods from abroad ;; A benefit that only the buyer gets ;; A fall in the price because of competition | The buyer and the seller do not take it into account, so the market quantity is not efficient.
At the market quantity of a good marginal social cost is greater than marginal social benefit. What should be done for efficiency? | The quantity should be reduced | The quantity should be increased ;; The price should be lowered ;; Nothing ;; Production should stop completely | The last units cost society more than they are worth.
How do tradable permits for pollution lower the cost of cleaning? | Firms that can clean cheaply do more of it and sell their permits | Every firm has to clean the same amount ;; The government does all the cleaning ;; Firms can pollute without a limit ;; The permits make the damage smaller for each unit | The total pollution is fixed by the number of permits, and trade moves the work to those with low costs.
When does bargaining between the two sides of an externality work well? | When property rights are clear and bargaining costs little | When millions of people are affected ;; When nobody knows who has the right ;; When the government forbids payments ;; When the harm cannot be measured at all | This is the Coase theorem.
A tax equal to the marginal external cost is put on a polluting good. What happens? | The quantity falls to the efficient level | The quantity falls to zero ;; Pollution disappears completely ;; The deadweight loss grows ;; The quantity does not change, because buyers pay the tax | Producers now take the damage into account. The efficient pollution is usually not zero.
How much pollution is efficient? | The amount at which the marginal benefit of cleaning is equal to its marginal cost | Zero in all cases ;; The amount that the market chooses without rules ;; The amount at which firms have the largest profit ;; The largest amount that people can bear | Removing the last bit of pollution can cost more than it is worth.
With a positive externality in consumption, how do the two benefit curves lie? | Marginal social benefit lies above marginal private benefit | Marginal social benefit lies below marginal private benefit ;; The two curves are the same ;; Marginal private benefit is zero ;; Marginal social benefit is vertical | Others gain too, and their gain is added to the gain of the buyer.
A monopoly pollutes the air. Why can its output be closer to the efficient one than the output of a competitive industry would be? | The monopoly makes less, and pollution calls for a smaller output as well | The monopoly pays for the damage by itself ;; The monopoly always makes the efficient output ;; A competitive industry does not pollute ;; Pollution lowers the marginal cost of a monopoly | The two distortions push the output in opposite directions.
""")
facts5("m61_facts", 1, "externalities", """
+ With a negative externality the market makes more than the efficient quantity
+ With a positive externality the market makes less than the efficient quantity
+ Marginal social cost is the sum of marginal private cost and marginal external cost
+ A tax for each unit can correct a negative externality
+ A subsidy for each unit can correct a positive externality
+ The efficient quantity is found where marginal social benefit is equal to marginal social cost
+ An externality affects people who are not part of the deal
- The efficient amount of pollution is always zero
- An externality is a cost that the producer pays
- With a positive externality a tax leads to the efficient quantity
- A negative externality makes marginal social cost lower than private cost
- Externalities appear only in markets with one seller
- Without regulation the market always reaches the efficient quantity
- A subsidy for polluting goods lowers pollution
""")

# ======== Public goods ========
KINDS = ["A public good: nonrival and nonexcludable", "A private good: rival and excludable", "A common resource: rival and nonexcludable", "A club good: nonrival and excludable", "An inferior good: rival in winter and nonrival in summer"]
GOOD4 = [(0, "national defense"), (0, "a lighthouse on a rocky coast"), (0, "street lights"), (0, "a siren that warns a town of floods"), (0, "fireworks over a city"), (0, "clean air in a region"), (1, "a slice of pizza"), (1, "a pair of boots"), (1, "a seat on a full plane"), (1, "a tank of gasoline"), (1, "a haircut"), (2, "fish in the open ocean"), (2, "a pasture that all villagers may use"), (2, "a crowded road without a toll"), (2, "mushrooms in a forest open to everybody"), (2, "water in a lake that anyone may pump out"), (3, "a movie on a streaming service"), (3, "a toll road with few cars"), (3, "a satellite TV channel with a code"), (3, "a private park with a fence and few visitors"), (3, "a paid online course")]
@tpl("m62_type", 1)
def _(R):
    i = R.randrange(len(GOOD4)); k, g = GOOD4[i]; y = ["One more user does not take anything from others, and nobody can be kept out.", "If one person uses it, another cannot, and those who do not pay can be kept out.", "Nobody can be kept out, but what one person takes is no longer there for others.", "One more user does not disturb others, but those who do not pay can be kept out."][k]
    return mc(f"Which kind of good is this: {g}?", KINDS[k], [x for j, x in enumerate(KINDS) if j != k], y, key=f"m62t{i}")
terms1("m62_terms", 1, """
nonrival good = a good that one more person can use without leaving less for others
nonexcludable good = a good from which those who do not pay cannot be kept away
free rider = a person who enjoys a good without paying for it
common resource = a good that is rival, while nobody can be kept away from it
club good = a good that is nonrival, while those who do not pay can be kept away
tragedy of the commons = the overuse of a resource that belongs to nobody
market failure = a situation in which a free market does not reach the efficient quantity
""")
@tpl("m62_sum", 2)
def _(R):
    n = 3; ns = R.sample(NAMES, n); u = [sorted(R.sample(range(2, 30), 5), reverse=True) for _i in range(n)]; tot = [sum(x[j] for x in u) for j in range(5)]; c = R.randint(tot[4] + 1, tot[0] - 1); q = sum(t > c for t in tot); g = R.choice(["lamps in their common yard", "benches in their common garden", "fireworks over their street", "flower beds in their yard", "trees along their street"])
    if c in tot or q == 0: return None
    ask = R.random() < .55; i = R.randint(1, 5); S = f"{ns[0]}, {ns[1]}, and {ns[2]} are the only people who use {g}. This is a public good for them. The table shows the marginal benefit of each unit for each of them.\n\n{table(['unit', *ns], [(j + 1, *(usd(x[j]) for x in u)) for j in range(5)])}\n\n"
    if ask: return num(R, S + f"One unit costs {usd(c)}. What number of units is efficient?", q, [q + 1, q - 1 if q > 1 else 5, sum(u[0][j] > c for j in range(5)) or None, 5, 4, 3, 2, 1, 6], f"Everybody uses each unit, so the benefits are added: {', '.join(usd(t) for t in tot)}. The sum is greater than {usd(c)} up to unit number {q}.", whole=True)
    return num(R, S + f"What is the marginal social benefit of unit number {i}?", tot[i - 1], [max(x[i - 1] for x in u), F(tot[i - 1], 3) if nice(F(tot[i - 1], 3)) else None, sum(sum(x[:i]) for x in u) if i > 1 else tot[1], min(x[i - 1] for x in u), sum(u[0])], f"All three use the same unit, so the benefits are added: {' + '.join(str(x[i - 1]) for x in u)} = {usd(tot[i - 1])}.", usd)
@tpl("m62_free", 2)
def _(R):
    n = R.choice([10, 20, 40, 50, 80, 100, 200]); v = R.randint(3, 20); c = R.randrange(20, n * v * 2, 10); g = R.choice(["a lamp in the yard", "a flood siren", "a playground without a fence", "a fountain on the square", "a lighthouse on the bay"])
    if c <= v or c == n * v: return None
    eff = n * v > c; A = [f"It should be built for efficiency, but nobody will pay for it alone", f"It should be built for efficiency, and each person will gladly pay {usd(c)}", "It should not be built, because its total benefit is smaller than its cost", "It should not be built, because nobody would pay the whole cost alone", "It should be built, whatever it costs, because it is a public good"]; i = 0 if eff else 2
    return mc(f"{up(g)} would be used by {n} people, and nobody can be kept away from it. It is worth {usd(v)} to each of them and costs {usd(c)}. What is true?", A[i], [x for j, x in enumerate(A) if j != i], f"The total benefit is {n} × {usd(v)} = {usd(n * v)}, which is {'more' if eff else 'less'} than {usd(c)}. " + (f"But one person gains only {usd(v)} and hopes that others will pay. This is the free-rider problem." if eff else "For efficiency the sum of the benefits has to cover the cost."))
@tpl("m62_lake", 3)
def _(R):
    a = R.choice([40, 50, 60, 70, 80, 90]); d = R.choice([4, 5, 6, 8, 10]); N = 6; av = [a - d * j for j in range(N)]; tot = [av[j] * (j + 1) for j in range(N)]; mg = [tot[0]] + [tot[j] - tot[j - 1] for j in range(1, N)]; c = R.randint(min(av) - d // 2, a - d); free = sum(x >= c for x in av); eff = sum(x >= c for x in mg)
    if c <= 0 or c in av or c in mg or free == eff or eff == 0: return None
    ask = R.random() < .5; t = table(["boats", "fish per boat", "total catch"], [(j + 1, av[j], tot[j]) for j in range(N)])
    return num(R, f"Anyone may fish in a lake. A fish sells for \\$1, and a day with a boat costs {usd(c)}.\n\n{t}\n\n" + ("How many boats will there be if everybody decides alone?" if not ask else "How many boats would bring the largest total profit from the lake?"), eff if ask else free, [free if ask else eff, N, 1, 2, 3, 4, 5, 7], f"A new boat comes as long as the catch per boat is worth at least {usd(c)}, which gives {free}. But each boat takes fish from others: the boats add {', '.join(dec(v) for v in mg)} fish to the total catch. The addition covers the cost only up to boat number {eff}. This is the tragedy of the commons.", whole=True)
deck5("m62_deck", 2, """
Why do private firms usually not offer public goods? | They cannot make users pay, because nobody can be kept away | Public goods cost nothing to make ;; The law forbids it ;; Nobody wants public goods ;; Public goods are always of low quality | Free riders would enjoy the good without paying.
How is the marginal social benefit of a public good found? | By adding the marginal benefits of all people for the same unit | By adding the quantities that people want at the same price ;; By taking the benefit of the richest person ;; By dividing the cost by the number of people ;; By taking the average benefit | Everybody uses the same unit, so the demand curves are added vertically.
What is the marginal cost of one more viewer of fireworks? | Zero | The price of the fireworks ;; The cost of the fireworks divided by the number of viewers ;; The value of the show for the viewer ;; It cannot be known | The good is nonrival: the same show serves one viewer more.
Fishers catch too many fish in the open sea. Why? | Each of them ignores the loss for other fishers | Fish is a public good ;; Fish is an inferior good ;; The demand for fish is perfectly inelastic ;; The price of fish is always too low | Nobody owns the fish, so each takes as much as is profitable for him or her alone.
Which policy can protect a common resource from overuse? | Permits that limit how much each user may take | A subsidy for each user ;; Free access for all ;; A price ceiling for the equipment ;; Advertising of the resource | Limits, permits, or fees make users take the cost for others into account.
A town pays for its street lights with taxes. Which problem does it solve this way? | The free-rider problem | The problem of diminishing returns ;; The problem of excess capacity ;; The problem of monopsony ;; The problem of inflation | With taxes those who would wait for others to pay have to take part.
Is every good that the government provides a public good in the economic sense? | No, for example a seat in a school can be rival and excludable | Yes, because taxes pay for it ;; Yes, because it is free for users ;; No, because the government sells only private goods ;; Yes, if most people like it | The word “public” in economics is about rivalry and exclusion and not about who provides the good.
""")
facts5("m62_facts", 1, "public goods and common resources", """
+ A public good is nonrival and nonexcludable
+ A common resource is rival but nonexcludable
+ Free riders make it hard to sell public goods in a market
+ The marginal benefits of all users are added to find the value of a public good
+ A good can be provided by the government without being a public good
+ Common resources tend to be overused
+ A streaming service can keep out those who do not pay
- A public good is any good that is sold in a public place
- A private good is nonrival
- The free market provides too many public goods
- One more user of a nonrival good makes it less useful for others
- A common resource belongs to one owner who sets a price
- Free riders pay more than other users
- National defense is a rival good
""")

# ======== Inequality ========
@tpl("m63_tax", 1)
def _(R):
    I = sorted(R.sample([20, 30, 40, 50, 60, 80, 100, 120, 150, 200], 3)); k = R.choice(["progressive", "regressive", "proportional"]); r0 = R.choice([10, 15, 20, 25]); st = {"progressive": R.choice([5, 10]), "regressive": R.choice([-2, -3, -4]), "proportional": 0}[k]; rate = [r0 + st * j for j in range(3)]; T_ = [F(i * 1000 * r, 100) for i, r in zip(I, rate)]
    if any(t.denominator > 1 for t in T_) or k == "regressive" and not T_[0] < T_[1] < T_[2]: return None
    A = ["Progressive, because the share of income that is paid grows with income", "Regressive, because the share of income that is paid falls as income grows", "Proportional, because everybody pays the same share of income", "Progressive, because people with a higher income pay more dollars", "Regressive, because everybody pays the same number of dollars"]; i = ["progressive", "regressive", "proportional"].index(k)
    return mc(f"The table shows how much tax three people pay.\n\n{table(['income', 'tax'], [(usd(x * 1000), usd(t)) for x, t in zip(I, T_)])}\n\nWhat kind of tax is this?", A[i], [A[j] for j in range(5) if j != i], f"The shares are {', '.join(pct(r) for r in rate)}. What matters is the share of income and not the number of dollars.")
@tpl("m63_bracket", 2)
def _(R):
    b1, b2 = R.choice([(10, 30), (20, 50), (15, 45), (20, 60), (10, 40), (25, 75)]); r = R.choice([(0, 10, 20), (5, 15, 25), (10, 20, 30), (0, 15, 30), (10, 15, 25), (5, 10, 20), (0, 20, 40)]); x = R.choice([v for v in range(b1 + 5, b2 + 60, 5) if v != b2]); K = lambda v: usd(v * 10); t = F(min(x, b1) * 1000 * r[0], 100) + F(max(0, min(x, b2) - b1) * 1000 * r[1], 100) + F(max(0, x - b2) * 1000 * r[2], 100); top = r[1] if x <= b2 else r[2]; av = t / (x * 10); w = R.random() < .5; n = R.choice(NAMES); full = F(x * 1000 * top, 100)
    S = f"A country taxes income in steps: {r[0]}% on the part up to {usd(b1 * 1000)}, {r[1]}% on the part from {usd(b1 * 1000)} to {usd(b2 * 1000)}, and {r[2]}% on the part above {usd(b2 * 1000)}. {n} earns {usd(x * 1000)}. "; parts = " + ".join(usd(z) for z in [F(min(x, b1) * 10 * r[0]), F(max(0, min(x, b2) - b1) * 10 * r[1]), F(max(0, x - b2) * 10 * r[2])] if z)
    if w: return num(R, S + f"How much tax does {n} pay?", t, [full, F(x * 1000 * r[1], 100) if r[1] != top else full + 1000, t + 1000, F(x * 1000 * sum(r), 300) if F(x * 1000 * sum(r), 300).denominator == 1 else None, t - 500 if t > 500 else None], f"Each rate is used only for its own part of the income: {parts} = {usd(t)}.", usd)
    if not nice(av) or av == top: return None
    return num(R, S + f"What is the average tax rate of {n}?", av, [top, F(sum(r), 3) if nice(F(sum(r), 3)) else None, r[1] if r[1] != top else r[0], F(r[0] + top, 2), av + 2], f"The tax is {parts} = {usd(t)}. Divided by the income it is {pct(av)}. The marginal rate, for the last dollar, is {top}%.", pct)
def fifths(R):
    while True:
        a = sorted(R.choice(range(2, 50)) for _i in range(4)); v = 100 - sum(a)
        if v > a[3] and a[0] >= 2 and v <= 62 and a[0] < a[1] <= a[2] < a[3]: return a + [v]
@tpl("m63_lorenz", 2)
def _(R):
    f = fifths(R); nm = ["lowest fifth", "second fifth", "middle fifth", "fourth fifth", "highest fifth"]; w = R.choice(["cum", "top", "gap"]); i = R.randint(2, 4); t = table(["households by income", "share of total income"], [(a, pct(b)) for a, b in zip(nm, f)]); S = f"The table shows how the income of a country is shared.\n\n{t}\n\n"
    if w == "cum": return num(R, S + f"The Lorenz curve shows the share of income that goes to the poorest part of households. What is its height at {20 * i}% of households?", sum(f[:i]), [f[i - 1], 20 * i, sum(f[:i - 1]), 100 - sum(f[:i]), sum(f[:i + 1])], f"Add the shares from the bottom: {' + '.join(map(str, f[:i]))} = {sum(f[:i])}%. With full equality it would be {20 * i}%.", pct)
    if w == "top": return num(R, S + "What share of income goes to the richest 40% of households?", f[3] + f[4], [f[4], f[3], 40, 100 - f[3] - f[4], f[2] + f[3]], f"They are the two highest fifths: {f[3]}% + {f[4]}% = {f[3] + f[4]}%.", pct)
    return num(R, S + "With full equality, how much larger would the share of the lowest fifth be?", 20 - f[0], [20, f[0], f[4] - 20, f[4] - f[0], 25 - f[0]], f"With full equality each fifth would get 20%. 20% − {f[0]}% = {20 - f[0]} percentage point{'' if f[0] == 19 else 's'}.", lambda v: f"{dec(v)} percentage points")
@tpl("m63_gini", 1)
def _(R):
    g = R.sample(range(22, 65), 4); c = R.sample(LANDS, 4); hi = R.random() < .5; i = (max if hi else min)(range(4), key=lambda j: g[j])
    return mc(f"{table(['country', 'Gini coefficient'], [(a, f'0.{b}') for a, b in zip(c, g)])}\n\nIn which country is income shared the **{'least' if hi else 'most'} equally**?", c[i], [x for j, x in enumerate(c) if j != i] + ["It cannot be said without the average income"], "The Gini coefficient is 0 with full equality and 1 when one household gets everything. It does not depend on how rich the country is.")
@tpl("m63_graph", 2)
def _(R):
    e = R.choice([(1.3, 1.9, 3), (1.5, 2.4, 4), (1.4, 2, 3.6), (1.6, 2.6, 4.5), (1.3, 2.2, 4)]); nm = R.sample("ABC", 3); f = lambda k: [(x, round(100 * (x / 100) ** k, 1)) for x in range(0, 101, 5)]; w = R.choice(["most equal", "least equal", "highest"]); i = 0 if w == "most equal" else 2; at = [45, 60, 75]
    q = {"most equal": "Which of the curves shows the most equal distribution of income?", "least equal": "Which of the curves shows the least equal distribution of income?", "highest": "Which of the curves has the highest Gini coefficient?"}[w]; pos = [(x - 3.3, 100 * (x / 100) ** k - 5.3) for x, k in zip([50, 60, 72], e)]
    return mc(f"The graph shows the line of full equality and the Lorenz curves A, B, and C of three countries. The horizontal axis is the share of households in percent, from the poorest, and the vertical axis is their share of income. {q}", f"Curve {nm[i]}", [f"Curve {nm[j]}" for j in range(3) if j != i] + ["The straight line", "All three show the same inequality"] if w != "most equal" else [f"Curve {nm[j]}" for j in range(3) if j != i] + ["All three show the same inequality", "It cannot be said, because the curves do not cross"], f"The farther a Lorenz curve is from the line of equality, the more unequal the distribution and the higher the Gini coefficient. Curve {nm[i]} is the {'closest' if i == 0 else 'farthest'}.", g=graph((0, 104), (0, 104), [[(0, 0), (100, 100)], *[f(k) for k in e]], [(a, b, n) for (a, b), n in zip(pos, nm)], xl="% of households", yl="% of income"))
@tpl("m63_policy", 2)
def _(R):
    E = [("The government raises taxes on high incomes and gives the money to poor families", -1, "Income moves from the top to the bottom"), ("Free courses give new skills to low-paid workers, and their wages grow", -1, "Incomes at the bottom grow faster"), ("Scholarships let many children of poor families finish a university", -1, "Human capital becomes more equal, and so do incomes later"), ("A tax on inheritance pays for schools in poor districts", -1, "Wealth and education are shared more equally"), ("A law against discrimination opens well-paid jobs to groups that were kept out of them", -1, "More people can use their skills"), ("The government ends its payments to poor families and cuts taxes on high incomes", 1, "Income moves from the bottom to the top"), ("New technology raises only the wages of the best-paid specialists", 1, "Incomes at the top grow faster"), ("The income tax is replaced by a tax of the same number of dollars for each person", 1, "Poor people now pay a larger share of their income"), ("Owners of large fortunes get high returns, while wages do not grow", 1, "Wealth is shared less equally than wages, so income from it widens the gap")]
    t, z, y = R.choice(E); return move(R, f"{t}. All else stays the same. What happens to income inequality and to the distance between the Lorenz curve and the line of equality?", ["income inequality", "the distance"], (z, z), f"{y}. The Lorenz curve moves {'toward' if z < 0 else 'away from'} the line of equality, and the Gini coefficient {'falls' if z < 0 else 'rises'}.")
deck5("m63_deck", 2, """
What does a Gini coefficient of 0 mean? | Every household has the same income | Nobody has any income ;; One household has all the income ;; The country has no taxes ;; The income of the country does not grow | With full equality the Lorenz curve is the straight line, and the area between them is zero.
What is the difference between income and wealth? | Income is received over a period, and wealth is what has been collected by a moment | Income belongs to the rich, and wealth belongs to the poor ;; They are two words for the same thing ;; Wealth is income before taxes ;; Income is money in a bank, and wealth is money in cash | A wage is income, and a house or savings are wealth.
Why is a sales tax on food often called regressive? | Poor families spend a larger share of their income on food | Rich families do not eat more than poor ones in kilograms ;; Its rate falls when people buy more ;; It is paid only by shops ;; It is higher for expensive food | The same rate takes a larger share of a small income.
Which of these is a source of differences in wages? | Differences in human capital | The same access of all to education ;; Perfect competition among employers for equal workers ;; Equal marginal revenue products ;; The same talents of all people | Education, experience, ability, and discrimination all lead to differences in pay.
Everybody's income doubles, and prices stay the same. What happens to the Lorenz curve? | It does not change | It moves toward the line of equality ;; It moves away from the line of equality ;; It becomes steeper everywhere ;; It crosses the line of equality | The curve shows shares, and the shares are the same as before.
What is the trade-off that many economists see in strong redistribution of income? | More equality, but weaker reasons to work and invest | More equality, but lower prices ;; Less equality, but more leisure for the rich ;; Higher exports, but lower imports ;; Lower taxes, but larger payments | High taxes and payments change incentives, so total output can become smaller.
Employers pay one group of workers less for the same work, because they dislike this group. What does this cause? | Inequality that does not come from productivity | A higher marginal product of this group ;; A Gini coefficient of zero ;; A higher demand for the labor of this group ;; A progressive tax | Discrimination makes wages differ from the marginal revenue product.
""")
facts5("m63_facts", 1, "inequality and taxes", """
+ The Gini coefficient lies between 0 and 1
+ A Lorenz curve far from the line of equality means a large inequality
+ With a progressive tax people with higher incomes pay a larger share of their income
+ Wealth is usually shared less equally than income
+ Differences in human capital lead to differences in income
+ Payments to poor families make the distribution of income more equal
+ With a proportional tax everybody pays the same share of income
- A Gini coefficient close to 1 means nearly full equality
- A tax is progressive if rich people pay more dollars, whatever their share is
- The Lorenz curve of a very unequal country lies above the line of equality
- A rich country always has a low Gini coefficient
- A tax of the same number of dollars for each person is proportional
- Inheritance makes wealth more equal in all cases
- The Gini coefficient measures the average income of a country
""")
