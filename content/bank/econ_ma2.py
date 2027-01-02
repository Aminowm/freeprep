"""AP Macroeconomics, part 2: the financial sector, long-run results of policy, the open economy."""
from .econ import *

# ======== Money supply ========
@tpl("a41_mult", 1)
def _(R):
    r = R.choice([4, 5, 8, 10, 12.5, 20, 25, 40, 50]); r = F(str(r)); m = 100 / r; w = R.choice(["m", "r", "m"])
    if w == "m": return num(R, f"The required reserve ratio is {pct(r)}. Banks hold no excess reserves, and people keep no extra cash. What is the money multiplier?", m, [r, m - 1 if m > 1 else None, m / 2, m * 2, 100 - r, m + 5], f"1 : {dec(r / 100) if nice(r / 100) else '0.125'} = {dec(m)}.")
    return num(R, f"The money multiplier is {dec(m)}. Banks hold no excess reserves. What is the required reserve ratio?", r, [m, 2 * r, r / 2, 100 - r, r + 5], f"100% : {dec(m)} = {pct(r)}.", pct) if m != r else None
@tpl("a41_dep", 1)
def _(R):
    r = R.choice([5, 10, 20, 25, 40, 50]); d = R.choice([100, 200, 400, 500, 800, 1000, 1500, 2000, 4000, 5000, 6000, 8000, 10000]); n = R.choice(NAMES); rr, ex = F(d * r, 100), F(d * (100 - r), 100); w = R.choice(["rr", "loan", "max", "max"]); k = F(100, r)
    s = f"{n} puts {usd(d)} in cash into a checking account. The required reserve ratio is {r}%. "
    if w == "rr": return num(R, s + "How much of this deposit does the bank have to keep as required reserves?", rr, [ex, d, d * k, rr / 2, rr * 2], f"{r}% of {usd(d)} is {usd(rr)}.", usd)
    if w == "loan": return num(R, s + "How much can **this bank** lend out at most at once because of the deposit?", ex, [rr, d, d * k, ex * k, ex / 2], f"{usd(d)} − {usd(rr)} = {usd(ex)}. One bank can lend only its excess reserves.", usd)
    return num(R, s + "By how much can the **banking system** increase the money supply at most?", ex * k, [d * k, ex, d, rr * k, rr], f"Excess reserves are {usd(ex)}, and the multiplier is {dec(k)}: {dec(ex)} × {dec(k)} = {usd(ex * k)}. The cash itself was a part of the money supply already.", usd)
@tpl("a41_sheet", 2)
def _(R):
    r = R.choice([5, 10, 20, 25]); D = R.randrange(200, 2000, 100); rr = F(D * r, 100); ex = R.choice([0, 10, 20, 30, 40, 50, 60]); res_ = rr + ex; bo = R.randrange(20, 120, 10); cap = R.randrange(20, 120, 10); ln = D + cap - res_ - bo
    if rr.denominator > 1 or ln < 50: return None
    t = f"This is the balance sheet of a bank, in thousands of dollars.\n\n{table(['assets', ' ', 'liabilities and capital', '  '], [('reserves', dec(res_), 'checkable deposits', D), ('loans', dec(ln), 'capital of the owners', cap), ('government bonds', bo, '', '')])}\n\nThe required reserve ratio is {r}%. "; f = lambda v: bn(v).replace("billion", "thousand"); w = R.choice(["ex", "ex", "rr", "sys", "sell"])
    if w == "rr": return num(R, t + "What are the required reserves of the bank?", rr, [res_ if ex else rr + 10, ex, F(ln * r, 100) if nice(F(ln * r, 100)) else None, D - rr, rr + bo], f"{r}% of the deposits of {D} is {f(rr)}.", f)
    if w == "ex": return num(R, t + "What are the excess reserves of the bank?", ex, [res_, rr, D - res_, ex + bo, res_ - F(ln * r, 100) if nice(res_ - F(ln * r, 100)) and res_ > F(ln * r, 100) else None, ex + 15], f"Required reserves are {r}% of {D}, which is {dec(rr)}. {dec(res_)} − {dec(rr)} = {f(ex)}.", f)
    k = F(100, r)
    if w == "sys": return num(R, t + "The bank lends out all its excess reserves. By how much can the banking system increase the money supply at most?", ex * k, [ex, res_ * k, res_, ex * (k - 1), D * k], f"Excess reserves are {dec(res_)} − {dec(rr)} = {dec(ex)}. {dec(ex)} × {dec(k)} = {f(ex * k)}.", f) if ex else None
    x = R.choice([10, 20]); return num(R, t + f"The central bank buys bonds for {f(x)} from this bank. What are its excess reserves after that?", ex + x, [ex, x, res_ + x, ex + x - F(x * r, 100) if nice(F(x * r, 100)) else None, ex + x * k], f"Excess reserves were {dec(res_)} − {dec(rr)} = {dec(ex)}. The bank gets {x} thousand of new reserves, and its deposits do not change, so all of them are excess reserves.", f)
@tpl("a41_omo", 2)
def _(R):
    r = R.choice([5, 10, 20, 25, 50]); x = R.randrange(5, 200, 5); z = R.choice([1, -1]); k = F(100, r); L_ = R.choice(LANDS)
    return num(R, f"Banks in {L_} hold no excess reserves, and the required reserve ratio is {r}%. The central bank {'buys' if z > 0 else 'sells'} government bonds worth {usd(x)} million {'from' if z > 0 else 'to'} commercial banks. By how much can the money supply {'rise' if z > 0 else 'fall'} at most?", k * x, [x, (k - 1) * x, F(x * r, 100), x * r, 2 * k * x], f"Reserves of banks {'rise' if z > 0 else 'fall'} by {x} million. The multiplier is {dec(k)}: {x} × {dec(k)} = {mn(k * x)}.", mn)
@tpl("a41_m", 1)
def _(R):
    c, d, s, t, b = R.randrange(100, 900, 20), R.randrange(200, 1500, 50), R.randrange(200, 1500, 50), R.randrange(50, 400, 10), R.randrange(100, 900, 50); m1 = c + d + s; m2 = m1 + t; rs = R.randrange(20, 200, 10); w = R.choice(["m1", "m2", "mb"])
    rows = [("currency in circulation", c), ("checkable deposits", d), ("savings deposits", s), ("small time deposits", t), ("government bonds of families", b), ("reserves of banks", rs)]; q = f"The table is in billions of dollars. Savings deposits are counted in M1, as in the United States since 2020.\n\n{table(['item', 'amount'], rows)}\n\n"
    if w == "m1": return num(R, q + "What is M1?", m1, [c + d, m2, m1 + b, m1 + rs, c, d + s], f"M1 is currency in circulation plus checkable and savings deposits: {c} + {d} + {s} = {bn(m1)}.", bn)
    if w == "m2": return num(R, q + "What is M2?", m2, [m1, m2 + b, t, m2 + rs, m2 + b + rs, c + d + t], f"M2 is M1 plus small time deposits (and money market funds of families): {m1} + {t} = {bn(m2)}.", bn)
    return num(R, q + "What is the monetary base?", c + rs, [c, rs, m1, c + d, c + rs + b, d + rs], f"The monetary base is currency in circulation plus bank reserves: {c} + {rs} = {bn(c + rs)}.", bn)
sets5("a41_sets", 1, """
a medium of exchange : a student pays for lunch with a banknote ; a family pays rent with a bank transfer ; a traveler buys a train ticket with coins ; a shop takes a debit card for a pair of shoes
a store of value : a worker keeps some cash at home to spend it next year ; a grandmother puts banknotes in a box for her grandchildren ; a student leaves money in an account until the summer ; a farmer saves the income of the autumn in cash for the spring
a unit of account : a shop writes prices in dollars on all its goods ; a firm compares the costs of two machines in dollars ; a student finds out that a bicycle costs as much as ten books ; an accountant writes the value of a building into the books
""", "In which example does money work mainly as {}?", "", "")
@tpl("a41_shiftm", 2)
def _(R):
    a = R.randrange(100, 1000, 100); n = R.choice(NAMES); E = [(f"{n} takes {usd(a)} in cash out of a checking account", (0, 0), "Cash and checkable deposits are both in M1, and M1 is a part of M2."), (f"{n} puts {usd(a)} in cash into a checking account", (0, 0), "Cash and checkable deposits are both in M1. Only its form has changed."), (f"{n} moves {usd(a)} from a checking account into a small time deposit", (-1, 0), "Small time deposits are in M2 but not in M1."), (f"{n} closes a small time deposit and puts the {usd(a)} into a checking account", (1, 0), "The money was in M2 before. Now it is in M1, which is a part of M2."), (f"A bank gives {n} a loan of {usd(a)} and puts it into a checking account", (1, 1), "The loan creates a new deposit, and deposits are money.")]
    t, c, y = R.choice(E); return move(R, t + ". What happens at this moment to M1 and to M2?", ["M1", "M2"], c, y, key="a41q" + str(y))
deck5("a41_deck", 2, """
How do banks create money? | They lend out excess reserves, and the loans become new deposits | They print banknotes ;; They keep all deposits in the vault ;; They buy gold ;; They pay taxes to the government | Each loan ends up as a deposit in some bank, and a part of it can be lent again.
What gives value to fiat money? | Trust that others will accept it, and the law of the state | The gold that is kept for it ;; The cost of its paper ;; The number of banks ;; Its weight | Fiat money has no value as a good, and it cannot be exchanged for gold at the state.
Why is a bank deposit a liability of the bank? | The bank owes this money to its customers | The bank can lend it ;; The bank earns interest on it ;; The bank owns it for ever ;; It is insured | Assets are what the bank owns or what others owe to it, such as reserves and loans.
In reality the money supply grows less than the simple multiplier says. Why? | Banks keep excess reserves, and people hold a part of the money in cash | Banks lend more than they have ;; The multiplier is always 1 ;; Loans are not money ;; The required reserve ratio is negative | Money that is not lent again leaves the chain.
What does liquidity of an asset mean? | How easily it can be used for payments without a loss of value | How much interest it earns ;; How long it lasts ;; How much it weighs ;; How many people own it | Cash is the most liquid asset, and a house is one of the least liquid ones.
A bond that pays a fixed sum of interest becomes more expensive on the market. What happens to its interest rate (yield)? | It falls | It rises ;; It stays the same ;; It becomes equal to inflation ;; It becomes zero | The same payment is now a smaller share of the price. Bond prices and interest rates move in opposite directions.
Why is a credit card not counted as money? | A payment with it is a loan that has to be paid back with money | It is made of plastic ;; It can be lost ;; Shops do not take it ;; It belongs to M2 only | The money is the deposit from which the bill is paid later.
A bank has excess reserves of zero. What can it lend at once? | Nothing more, until it gets new reserves | All its deposits ;; All its required reserves ;; An amount equal to its bonds ;; The excess reserves multiplied by the money multiplier | One bank can lend only what it holds above its required reserves.
""")
facts5("a41_facts", 1, "money and banks", """
+ M2 includes everything that is in M1
+ Loans are assets of a bank
+ A higher required reserve ratio makes the money multiplier smaller
+ Currency in circulation is a part of M1
+ Excess reserves are reserves above the required ones
+ A rise of bond prices means a fall of their interest rates
+ A bank loan that is put into a checking account raises the money supply
- Deposits of customers are assets of a bank
- Shares of stock are a part of M1
- With a reserve ratio of 20% the money multiplier is 20
- Putting cash into a checking account raises M1 at once
- Money works as a store of value only if it is made of gold
- Required reserves can be lent to customers
- Credit cards are a part of the money supply
""")

# ======== Money market ========
@tpl("a42_shift", 1)
def _(R):
    E = [("the central bank buys government bonds", "MS", 1, "The supply of money increases"), ("the central bank sells government bonds", "MS", -1, "The supply of money decreases"), ("the central bank lowers the required reserve ratio", "MS", 1, "Banks can lend more, so the supply of money increases"), ("the central bank raises the required reserve ratio", "MS", -1, "Banks can lend less, so the supply of money decreases"), ("the central bank lowers the discount rate, and banks borrow more reserves", "MS", 1, "The supply of money increases"),
         ("the price level rises", "MD", 1, "People need more money for the same purchases, so the demand for money increases"), ("the price level falls", "MD", -1, "People need less money for the same purchases, so the demand for money decreases"), ("real GDP grows", "MD", 1, "People buy more goods, so the demand for money increases"), ("real GDP falls in a recession", "MD", -1, "People buy fewer goods, so the demand for money decreases"), ("new payment apps let people hold less money", "MD", -1, "The demand for money decreases")]
    t, c, z, y = R.choice(E); L_ = R.choice(LANDS); code = (-z, z) if c == "MS" else (z, 0)
    return move(R, f"Banks in {L_} have limited reserves. In this country {t}. What happens in the money market to the nominal interest rate and to the quantity of money?", ["the nominal interest rate", "the quantity of money"], code, y + (f". The vertical supply curve shifts to the {'right' if z > 0 else 'left'}." if c == "MS" else f". The supply of money is set by the central bank, so the curve of supply stays vertical at the same quantity."), key="a42s" + t)
@tpl("a42_curve", 1)
def _(R):
    E = [("the price level rises", 0), ("real GDP grows", 0), ("incomes of families grow", 0), ("the price level falls", 1), ("a recession lowers real GDP", 1), ("payments by phone let people keep less money in their accounts", 1), ("the central bank buys bonds", 2), ("the central bank lowers the required reserve ratio", 2), ("the central bank sells bonds", 3), ("the central bank raises the required reserve ratio", 3), ("the nominal interest rate rises", 4), ("the nominal interest rate falls", 4)]
    t, i = R.choice(E); A = ["The demand for money shifts to the right", "The demand for money shifts to the left", "The supply of money shifts to the right", "The supply of money shifts to the left", "There is only a movement along the demand curve for money"]
    return mc(f"Banks have limited reserves. How does this change affect the curves of the money market: {t}?", A[i], [x for j, x in enumerate(A) if j != i], ["People need more money for their purchases.", "People need less money for their purchases.", "Banks get more reserves to lend.", "Banks have fewer reserves to lend.", "The interest rate is on the axis of the graph, so its change moves the market along the curve."][i])
def mmgraph(R):
    q = R.choice([4, 5, 6]); r = R.choice([4, 5, 6]); return q, r
@tpl("a42_graph", 2)
def _(R):
    q, r = mmgraph(R); kind = R.choice(["S", "D"]); z = R.choice([1, -1]); d = R.choice([1.5, 2]) if kind == "S" else 2; T_ = q + r; w = {("S", 1): "The central bank bought bonds", ("S", -1): "The central bank sold bonds", ("D", 1): "Real GDP and the price level rose", ("D", -1): "Real GDP and the price level fell"}; n0, t0 = down(T_)
    ls = [[(q, 0), (q, 9.8)], n0]; tg = [(q, 9.8, "MS"), (*t0, "MD")]
    if kind == "S": ls.append([(q + z * d, 0), (q + z * d, 9.8)]); tg.append((q + z * d, 9.8, "MS₂")); dots = [(q, r), (q + z * d, r - z * d)]
    else: n1, t1 = down(T_ + z * d); ls.append(n1); tg.append((*t1, "MD₂")); dots = [(q, r), (q, r + z * d)]
    wr = [v for k, v in w.items() if k != (kind, z)] + ["The nominal interest rate changed, and nothing else did"]
    return mc(f"Banks have limited reserves. The graph shows the money market before and after a change; the number 2 marks the new curve. Which event does it show?", w[kind, z], wr, f"{'The supply of' if kind == 'S' else 'The demand for'} money moved to the {'right' if z > 0 else 'left'}, and the nominal interest rate {'fell' if (kind == 'S') == (z > 0) else 'rose'}.", key=f"a42g{kind}{z}{q}{r}{d}", g=graph((0, 11.5), (0, 11.5), ls, tg, dots, xl="quantity of money", yl="nominal interest rate"))
@tpl("a42_table", 2)
def _(R):
    k = R.choice([20, 30, 40, 50]); b = R.randrange(300, 900, 50); i = R.randint(1, 3); rs = list(range(2, 7)); D = [b + k * (2 - j) for j in range(5)]; M = D[i]; w = R.choice(["r", "need", "gap"]); t = f"The table shows the demand for money, in billions of dollars.\n\n{table(['nominal interest rate', 'quantity of money demanded'], [(f'{a}%', d) for a, d in zip(rs, D)])}\n\n"
    if w == "r": return mc(t + f"The supply of money is {bn(M)}. What is the equilibrium interest rate?", f"{rs[i]}%", [f"{x}%" for x in rs if x != rs[i]], f"At {rs[i]}% people want to hold exactly {bn(M)}.")
    j = R.choice([x for x in range(5) if x != i]); z = 1 if j < i else -1
    if w == "need": return mc(t + f"The supply of money is {bn(M)}. The central bank wants an interest rate of {rs[j]}%. How should it change the supply of money?", f"{'Raise' if z > 0 else 'Lower'} it by {bn(abs(D[j] - M))}", [f"{'Lower' if z > 0 else 'Raise'} it by {bn(abs(D[j] - M))}", f"{'Raise' if z > 0 else 'Lower'} it by {bn(abs(D[j] - M) + k)}", f"{'Lower' if z > 0 else 'Raise'} it by {bn(D[j])}", "Leave it the same"], f"At {rs[j]}% the quantity demanded is {D[j]} billion, and the supply is {M} billion now.")
    f = lambda v, s: f"{'A shortage' if s else 'A surplus'} of money of {bn(v)}"; sh = D[j] > M; return mc(t + f"The supply of money is {bn(M)}. What is there in the money market at an interest rate of {rs[j]}%?", f(abs(D[j] - M), sh), [f(abs(D[j] - M), not sh), f(D[j], sh), f(M, not sh), "Equilibrium"], f"People want to hold {D[j]} billion, and there are {M} billion. The interest rate will {'rise' if sh else 'fall'}.")
@tpl("a42_bond", 2)
def _(R):
    pay = R.choice([20, 30, 40, 50, 60, 80]); p1, p2 = R.sample([400, 500, 600, 750, 800, 1000, 1200, 1250, 1600, 2000], 2); y1, y2 = F(100 * pay, p1), F(100 * pay, p2)
    if not nice(y1, 10) or not nice(y2, 10): return None
    if R.random() < .5: return num(R, f"A bond pays {usd(pay)} of interest each year and never pays back the loan itself. Its market price is {usd(p1)}. What interest rate does a buyer get?", y1, [F(p1, 100), y1 * 2, y1 / 2, y1 + 1, pay / 10], f"{pay} : {p1} = {pct(y1)}.", pct)
    f = lambda a, b: f"It {'rises' if b > a else 'falls'} from {pct(a)} to {pct(b)}"; return mc(f"A bond pays {usd(pay)} of interest each year and never pays back the loan itself. Its market price changes from {usd(p1)} to {usd(p2)}. What happens to its interest rate?", f(y1, y2), [f(y2, y1), "It does not change, because the payment is fixed", *[f"It changes from {pct(y1)} to {pct(x)}" for x in dict.fromkeys((y1 * 2, y1 + y2, y1 * 3, y1 * 4)) if x != y2][:2]], f"{pay} : {p1} = {pct(y1)}, and {pay} : {p2} = {pct(y2)}. The price and the interest rate of a bond move in opposite directions.")
deck5("a42_deck", 2, """
What is the opportunity cost of holding money? | The nominal interest rate that could be earned on other assets | The price level ;; The tax rate ;; The exchange rate ;; The cost of printing money | Money in cash earns nothing, while bonds and deposits pay interest.
Why does the demand curve for money slope downward? | At a lower interest rate it costs less to hold money | At a lower interest rate people earn more on bonds ;; Money loses value when rates fall ;; The central bank prints less money ;; Banks close when rates fall | People give up less interest, so they hold more money.
Why is the supply curve of money vertical in the model with limited reserves? | The central bank sets the quantity, and it does not depend on the interest rate | People always hold the same amount ;; Banks cannot lend ;; The price level is fixed ;; The government forbids loans | The quantity is a decision of the central bank together with the reserve ratio.
The interest rate is above equilibrium in the money market. What do people do? | They buy bonds with the extra money, and the interest rate falls | They sell bonds, and the interest rate rises ;; They ask for more money, and the rate rises ;; They stop all payments ;; They pay back all taxes | People hold more money than they want. Buying bonds raises bond prices and lowers their interest rates.
Which interest rate is on the vertical axis of the money market graph? | The nominal interest rate | The real interest rate ;; The discount rate only ;; The rate of inflation ;; The growth rate of money | The real interest rate belongs to the graph of the loanable funds market.
Why do people hold money at all if it earns little or no interest? | They need it for payments and for unexpected needs | The law forces them ;; Money always gains value ;; Bonds cannot be sold ;; Banks refuse deposits | Economists speak of transactions demand, precautionary demand, and asset demand.
""")
facts5("a42_facts", 1, "the money market", """
+ A rise of the price level raises the demand for money
+ With limited reserves a larger supply of money lowers the nominal interest rate
+ The opportunity cost of holding cash is the nominal interest rate
+ A rise of real GDP raises the demand for money
+ If there is a shortage of money, the interest rate rises
+ A change of the interest rate moves the market along the demand curve for money
+ When interest rates fall, prices of old bonds rise
- A higher interest rate shifts the demand for money to the right
- The money market graph shows the real interest rate
- A fall of real GDP raises the demand for money
- The supply of money slopes downward
- A purchase of bonds by the central bank lowers the supply of money
- At a higher interest rate people want to hold more cash
- A lower price level raises the demand for money
""")

# ======== Monetary policy ========
TL = [("buys government bonds", "sells government bonds", "open market operations"), ("lowers the discount rate", "raises the discount rate", "the discount rate"), ("lowers the required reserve ratio", "raises the required reserve ratio", "the required reserve ratio")]
@tpl("a43_lim", 2)
def _(R):
    t = R.choice(TL); z = R.choice([1, -1]); L_ = R.choice(LANDS); P = R.choice([(["the supply of money", "the nominal interest rate"], (z, -z)), (["the nominal interest rate", "investment"], (-z, z)), (["the nominal interest rate", "aggregate demand"], (-z, z)), (["real GDP", "the price level"], (z, z)), (["the nominal interest rate", "the unemployment rate"], (-z, -z))])
    return move(R, f"Banks in {L_} have limited reserves. The central bank {t[0] if z > 0 else t[1]}. What is the short-run effect on {P[0][0]} and {P[0][1]}?", *P, f"This is {'expansionary' if z > 0 else 'contractionary'} policy: banks can lend {'more' if z > 0 else 'less'}, the nominal interest rate {'falls' if z > 0 else 'rises'}, investment {'grows' if z > 0 else 'falls'}, and aggregate demand shifts to the {'right' if z > 0 else 'left'}.", key=f"a43l{t[0]}{z}{P[0]}")
@tpl("a43_amp", 2)
def _(R):
    z = R.choice([1, -1]); L_ = R.choice(LANDS); P = R.choice([(["the policy rate", "investment"], (-z, z)), (["the policy rate", "aggregate demand"], (-z, z)), (["real GDP", "the unemployment rate"], (z, -z)), (["the price level", "the unemployment rate"], (z, -z)), (["other interest rates in the economy", "consumption on credit"], (-z, z))])
    return move(R, f"Banks in {L_} have ample reserves. The central bank {'lowers' if z > 0 else 'raises'} the interest rate that it pays on reserves. What is the short-run effect on {P[0][0]} and {P[0][1]}?", *P, f"With ample reserves the interest on reserves guides the policy rate. It goes {'down' if z > 0 else 'up'}, and the other rates follow. Spending {'grows' if z > 0 else 'falls'}, and aggregate demand shifts to the {'right' if z > 0 else 'left'}.", key=f"a43a{z}{P[0]}")
@tpl("a43_what", 2)
def _(R):
    z = R.choice([1, -1]); amp = R.random() < .5; L_ = R.choice(LANDS); s = R.choice(["is in a recession", "has a recessionary gap", "has much cyclical unemployment"] if z > 0 else ["has an inflationary gap", "has output above its potential and fast inflation", "suffers from high inflation because of strong demand"])
    if amp: r, *wr = (["Lower the interest rate on reserves", "Raise the interest rate on reserves", "Raise the discount rate and the interest rate on reserves", "Cut government purchases", "Raise taxes on families"] if z > 0 else ["Raise the interest rate on reserves", "Lower the interest rate on reserves", "Lower the discount rate and the interest rate on reserves", "Raise government purchases", "Cut taxes on families"])
    else: t, u = R.sample(TL, 2); r = up((t[0] if z > 0 else t[1]).replace("s ", " ", 1)); g = lambda x: up(x.replace("s ", " ", 1)); wr = [g(t[1] if z > 0 else t[0]), g(u[1] if z > 0 else u[0]), "Cut government purchases" if z > 0 else "Raise government purchases", "Raise taxes on families" if z > 0 else "Cut taxes on families"]
    return mc(f"{L_} {s}, and its banks have {'ample' if amp else 'limited'} reserves. What should its **central bank** do?", r, wr, f"{'Expansionary' if z > 0 else 'Contractionary'} monetary policy {'lowers' if z > 0 else 'raises'} interest rates and {'raises' if z > 0 else 'lowers'} spending. " + ("With ample reserves the main tool is the interest rate on reserves." if amp else "With limited reserves the central bank changes the quantity of reserves.") + " Taxes and purchases are tools of the government.", key=f"a43w{s}{amp}{r}{'' if amp else wr[1]}")
@tpl("a43_chain", 3)
def _(R):
    z = R.choice([1, -1]); t = R.choice(TL); u, d = ("rises", "falls") if z > 0 else ("falls", "rises"); W_ = lambda a, b, c: f"The nominal interest rate {a}, investment {b}, aggregate demand {c}"; f = lambda x: {"rises": "falls", "falls": "rises"}[x]
    return mc(f"Banks have limited reserves, and the central bank {t[0] if z > 0 else t[1]}. Which chain of events follows?", W_(d, u, u), [W_(u, u, u), W_(u, d, d), W_(d, d, d), W_(d, u, d)], f"The supply of money {u}, so the nominal interest rate {d}. Loans become {'cheaper' if z > 0 else 'more expensive'}, firms invest {'more' if z > 0 else 'less'}, and aggregate demand {u}.")
@tpl("a43_size", 3)
def _(R):
    r = R.choice([5, 10, 20, 25]); k = F(100, r); x = R.randrange(5, 100, 5); z = R.choice([1, -1]); w = R.choice(["buy", "buy", "ratio"])
    if w == "buy": return mc(f"The required reserve ratio is {r}%, and banks hold no excess reserves. The central bank wants the supply of money to {'rise' if z > 0 else 'fall'} by at most {bn(k * x)}. What should it do?", f"{'Buy' if z > 0 else 'Sell'} bonds worth {bn(x)}", [f"{'Sell' if z > 0 else 'Buy'} bonds worth {bn(x)}", f"{'Buy' if z > 0 else 'Sell'} bonds worth {bn(k * x)}", f"{'Sell' if z > 0 else 'Buy'} bonds worth {bn(k * x)}", f"{'Buy' if z > 0 else 'Sell'} bonds worth {bn(2 * x)}"], f"The multiplier is {dec(k)}, and {dec(k * x)} : {dec(k)} = {x} billion dollars.")
    r2 = R.choice([q for q in (5, 10, 20, 25, 50) if q != r]); rs = R.choice([10, 20, 30, 40, 50, 100]); m1, m2 = F(rs * 100, r), F(rs * 100, r2)
    return mc(f"Banks hold reserves of {bn(rs)} and no excess reserves. The central bank changes the required reserve ratio from {r}% to {r2}%. How do checkable deposits change in the end, if banks again hold no excess reserves?", f"They {'rise' if m2 > m1 else 'fall'} by {bn(abs(m2 - m1))}", [f"They {'fall' if m2 > m1 else 'rise'} by {bn(abs(m2 - m1))}", f"They {'rise' if m2 > m1 else 'fall'} by {bn(m2)}" if m2 != abs(m2 - m1) else f"They {'rise' if m2 > m1 else 'fall'} by {bn(m1 + m2)}", f"They {'rise' if m2 > m1 else 'fall'} by {bn(F(rs * abs(r - r2), 100))}", "They do not change, because reserves are the same"], f"Deposits are reserves : ratio. They were {rs} : {dec(F(r, 100))} = {dec(m1)}, and they become {rs} : {dec(F(r2, 100))} = {dec(m2)} billion dollars.")
sets5("a43_sets", 1, """
expansionary monetary policy : the central bank lowers the interest rate on reserves ; the central bank buys government bonds when reserves are limited ; the central bank lowers the discount rate ; the central bank lowers the required reserve ratio when reserves are limited
contractionary monetary policy : the central bank raises the interest rate on reserves ; the central bank sells government bonds when reserves are limited ; the central bank raises the discount rate ; the central bank raises its target for the policy rate
expansionary fiscal policy : the government cuts income taxes ; the government raises its purchases ; the government raises transfer payments ; the parliament votes for a new program of public works
contractionary fiscal policy : the government raises income taxes ; the government cuts its purchases ; the government lowers transfer payments ; the parliament votes to end a program of public works
""", "Which of these is {}?", "", "")
deck5("a43_deck", 2, """
What is the main tool of a central bank when banks have ample reserves? | The interest rate that it pays on reserves | The required reserve ratio ;; Small purchases of bonds each day ;; Income taxes ;; The price of gold | With so many reserves a small change of their quantity does not move interest rates, so the central bank sets rates directly.
What is the discount rate? | The interest rate on loans of the central bank to commercial banks | The rate that banks charge each other ;; The rate on loans to families ;; The price cut in shops during sales ;; The rate on government bonds | Together with the interest on reserves it keeps the policy rate in the target range.
What is the policy rate (in the United States, the federal funds rate)? | The rate at which banks lend reserves to each other overnight | The rate on student loans ;; The tax rate for banks ;; The rate of inflation that is planned ;; The rate at which the government borrows for 30 years | The central bank sets a target for it, and other rates follow.
Why can monetary policy be too weak in a deep recession? | Nominal interest rates are close to zero, and firms do not want to borrow | The central bank may not act in a recession ;; The money multiplier is infinite ;; Aggregate demand is vertical ;; Banks are closed | When rates cannot fall much further, cheaper loans cannot be offered, and trust is low.
In the long run the central bank raises the supply of money by 10%, while resources stay the same. What changes? | The price level rises, and real GDP does not change | Real GDP rises by 10%, and the price level does not change ;; Both rise by 10% ;; Unemployment falls by 10% ;; The real interest rate falls by 10% | In the long run money changes only nominal values. This is called the neutrality of money.
Why does a higher interest rate on reserves raise other interest rates? | No bank lends for less than it can get from the central bank without risk | Banks have to pay higher taxes ;; The money multiplier grows ;; Firms ask for more loans ;; The government borrows less | The rate on reserves works as a floor for the rates in the market.
In a country with ample reserves the central bank buys a small amount of bonds. What happens to the policy rate? | It hardly changes | It falls to zero ;; It rises sharply ;; It falls by the money multiplier ;; It becomes equal to inflation | The demand for reserves is flat at such a large quantity, so more reserves do not move the rate.
Who decides on monetary policy? | The central bank | The parliament ;; The ministry of finance ;; The largest commercial bank ;; The stock exchange | Taxes and government spending are fiscal policy and belong to the parliament and the government.
""")
facts5("a43_facts", 1, "monetary policy", """
+ Expansionary monetary policy lowers interest rates
+ With ample reserves the interest rate on reserves is the main tool
+ Higher interest rates lower investment and consumption on credit
+ To fight inflation a central bank raises interest rates
+ The discount rate is the rate of loans from the central bank to banks
+ In the long run a faster growth of money leads to higher inflation
+ With limited reserves a sale of bonds lowers the supply of money
- Monetary policy is made by changes of taxes
- With ample reserves a small purchase of bonds strongly lowers the policy rate
- To fight a recession a central bank raises the interest rate on reserves
- A purchase of bonds takes reserves away from banks
- In the long run more money raises real GDP for ever
- A higher required reserve ratio lets banks lend more
- The central bank sets the income of each family
""")

# ======== Loanable funds ========
LFE = [("Families decide to save a larger part of their incomes", "S", 1, "More savings mean a larger supply of loanable funds"), ("Families save less and spend more on trips", "S", -1, "Smaller savings mean a smaller supply of loanable funds"), ("Much capital flows in from abroad", "S", 1, "Foreign savings are added to the supply of loanable funds"), ("Savers move their money abroad", "S", -1, "Funds leave the country, so the supply of loanable funds decreases"),
       ("Firms expect high profits from new factories", "D", 1, "Firms want to borrow more, so the demand for loanable funds increases"), ("Firms expect weak sales and put off new plants", "D", -1, "Firms want to borrow less, so the demand for loanable funds decreases"), ("The government gives a tax credit to firms that buy machines", "D", 1, "Firms want to borrow more for investment, so the demand for loanable funds increases"), ("A new technology makes investment much more profitable", "D", 1, "Firms want to borrow more, so the demand for loanable funds increases")]
@tpl("a44_shift", 1)
def _(R):
    t, c, z, y = R.choice(LFE); L_ = R.choice(LANDS); code = (-z, z) if c == "S" else (z, z)
    return move(R, f"In {L_} {t[0].lower() + t[1:]}. What happens in the market for loanable funds to the real interest rate and to the quantity of funds?" if "abroad" not in t else f"{t}. What happens in the market for loanable funds to the real interest rate and to the quantity of funds?", ["the real interest rate", "the quantity of loanable funds"], code, y + ".", key="a44s" + t)
@tpl("a44_cause", 2)
def _(R):
    (r, q) = R.choice([(1, 1), (-1, -1), (1, -1), (-1, 1)]); res_ = lambda e: (-e[2], e[2]) if e[1] == "S" else (e[2], e[2]); g = [e for e in LFE if res_(e) == (r, q)]; b = [e for e in LFE if res_(e) != (r, q)]; e = R.choice(g); w = lambda v: "rose" if v > 0 else "fell"
    return mc(f"In the market for loanable funds the real interest rate {w(r)}, and the quantity of funds {w(q)}. Which event alone can explain both changes?", e[0], [x[0] for x in R.sample(b, 4)], f"{e[3]}.")
@tpl("a44_eq", 2)
def _(R):
    b, d = R.choice([10, 20, 30, 40]), R.choice([10, 20, 30, 40]); r0 = R.randint(3, 6); q0 = R.randrange(200, 700, 20); sh = R.choice([0, b + d]); g = R.choice([1, 2]) if sh else 0; w = R.choice(["r", "q", "gov"]); rs = list(range(1, 8)); D = [q0 - b * (r - r0) for r in rs]; S = [q0 + d * (r - r0) for r in rs]; i = rs.index(r0)
    if min(D + S) <= 0: return None
    t = f"The table shows a market for loanable funds, in billions of dollars.\n\n{table(['real interest rate', 'quantity demanded', 'quantity supplied'], [(f'{r}%', x, y) for r, x, y in zip(rs, D, S)])}\n\n"
    if w == "r": return num(R, t + "What is the equilibrium real interest rate?", r0, [x for x in rs if x != r0][:6], f"At {r0}% both quantities are {bn(q0)}.", pct)
    if w == "q": return num(R, t + "How much is lent and borrowed in equilibrium?", q0, [D[0], S[0], D[i + 1], S[i + 1], S[i - 1]], f"At {r0}% both quantities are equal: {bn(q0)}.", bn)
    k = R.choice([1, 2]); G = (b + d) * k; 
    if r0 + k > 7: return None
    return num(R, t + f"Now the government borrows {bn(G)} more at every interest rate. What is the new equilibrium real interest rate?", r0 + k, [r0, r0 - k, r0 + k + 1, r0 + 2 * k + 1, 1], f"The quantity demanded at each rate is {G} billion larger. At {r0 + k}% it is {D[i + k]} + {G} = {D[i + k] + G}, and the quantity supplied is {S[i + k]} billion.", pct)
@tpl("a44_sav", 1)
def _(R):
    Y, C, G, T_, TR = R.randrange(800, 2000, 50), R.randrange(400, 1100, 50), R.randrange(100, 400, 10), R.randrange(100, 500, 10), R.randrange(0, 90, 10); S = Y - T_ + TR - C; P = T_ - TR - G; w = R.choice(["s", "p", "n"])
    if S <= 0 or P == 0 or Y - C - G <= 0 or TR == 0: return None
    s = f"In a closed economy GDP is {bn(Y)}, consumption is {bn(C)}, government purchases are {bn(G)}, taxes are {bn(T_)}, and transfer payments are {bn(TR)}. "
    if w == "s": return num(R, s + "How large are private savings?", S, [Y - C, Y - C - G, Y - T_ - C if Y - T_ - C > 0 else None, S + P if S + P > 0 else None, S + TR], f"Disposable income is {Y} − {T_} + {TR} = {Y - T_ + TR}. Minus consumption: {bn(S)}.", bn)
    if w == "p": return num(R, s + "How large are public savings?", P, [T_ - G, G - T_, -P, P + 2 * TR, T_], f"{T_} − {TR} − {G} = {bn(P)}. {'The budget has a surplus' if P > 0 else 'The budget has a deficit'}.", bn, neg=True)
    return num(R, s + "How large are national savings?", Y - C - G, [S, Y - C, Y - G, S - P, abs(P)], f"National savings are private plus public savings: {S} + ({dec(P)}) = {bn(Y - C - G)}. The same is Y − C − G.", bn)
@tpl("a44_graph", 2)
def _(R):
    q, r = R.choice([4, 5, 6]), R.choice([4, 5, 6]); kind = R.choice("SD"); z = R.choice([1, -1]); d = 2; L = lambda k: down(q + r + k)[0]; S = lambda k: [(max(.3, q - r + k + .5), max(.5, r - q - k + .3)), (min(9.4, q - r + k + 9.9), min(9.9, r - q - k + 9.4))]; ls = [L(0), S(0), L(z * d) if kind == "D" else S(z * d)]; nm = ["D", "S", kind + "₂"]
    tg = [(*(down(q + r + (z * d if n[-1] == "₂" else 0))[1] if n[0] == "D" else p[1]), n) for p, n in zip(ls, nm)]; w = {("S", 1): "Families began to save more", ("S", -1): "Families began to save less", ("D", 1): "Firms began to expect higher profits from investment", ("D", -1): "Firms began to expect lower profits from investment"}; dots = [(q, r), (q + F(z * d, 2), r + F(z * d, 2) * (1 if kind == "D" else -1))]
    return mc("The graph shows a market for loanable funds before and after a change; the number 2 marks the new curve. Which event does it show?", w[kind, z], [v for k, v in w.items() if k != (kind, z)] + ["The real interest rate changed, and nothing else did"], f"{'The demand for' if kind == 'D' else 'The supply of'} loanable funds moved to the {'right' if z > 0 else 'left'}. The real interest rate {'rose' if dots[1][1] > r else 'fell'}.", key=f"a44g{kind}{z}{q}{r}", g=graph((0, 11.5), (0, 11.5), ls, tg, dots, xl="quantity of loanable funds", yl="real interest rate"))
deck5("a44_deck", 2, """
Who supplies loanable funds? | People and firms that save, and savers from abroad | Firms that build new factories ;; Families that buy houses on credit ;; The government when it has a deficit ;; Only the central bank | The supply comes from savings.
Who demands loanable funds? | Firms, families, and governments that want to borrow | Families that put money into deposits ;; Savers from abroad ;; The government when it has a surplus ;; Only the central bank | Funds are borrowed for investment, for houses, and for deficits.
Why does the demand for loanable funds slope downward? | At a lower real interest rate more projects are profitable | At a lower rate people save more ;; At a lower rate banks have fewer customers ;; At a lower rate prices rise ;; At a lower rate the government borrows nothing | A firm invests when the expected return is higher than the cost of the loan.
Which interest rate is on the axis of the loanable funds graph? | The real interest rate | The nominal interest rate ;; The discount rate ;; The rate of inflation ;; The growth rate of GDP | Savers and borrowers care about what a loan is worth in goods.
What are national savings in a closed economy equal to? | Investment | Consumption ;; Government purchases ;; Taxes ;; The supply of money | Y − C − G = I when there is no foreign trade.
How does a capital inflow change the equation between savings and investment? | Investment can be larger than national savings | Investment has to be zero ;; National savings have to grow by the same amount ;; Consumption has to be zero ;; Nothing can be financed from abroad | In an open economy investment = national savings + net capital inflow.
""")
facts5("a44_facts", 1, "the market for loanable funds", """
+ Higher savings lower the real interest rate
+ The supply of loanable funds slopes upward
+ A budget deficit lowers national savings
+ Optimism of firms raises the demand for loanable funds
+ A capital inflow raises the supply of loanable funds
+ At a lower real interest rate firms want to invest more
+ A budget surplus is a positive public saving
- The loanable funds graph shows the nominal interest rate
- Higher savings raise the real interest rate
- Firms that build factories are the main suppliers of loanable funds
- A budget deficit raises national savings
- At a higher real interest rate firms invest more
- A capital outflow raises the supply of loanable funds
- The demand for loanable funds comes from people who save
""")

# ======== Phillips curve ========
@tpl("a51_move", 2)
def _(R):
    w = R.choice(["AD", "SR", "exp"]); z = R.choice([1, -1]); L_ = R.choice(LANDS)
    if w == "AD": t = R.choice(["the government cuts taxes", "the central bank lowers interest rates", "consumer spending rises", "exports grow because of a boom abroad"] if z > 0 else ["the government raises taxes", "the central bank raises interest rates", "consumer spending falls", "exports fall because of a recession abroad"]); return move(R, f"In {L_} {t}. What happens in the short run to inflation and to unemployment?", ["the inflation rate", "the unemployment rate"], (z, -z), f"Aggregate demand shifts to the {'right' if z > 0 else 'left'}. The economy moves along its short-run Phillips curve.", key="a51m" + t)
    if w == "SR": t = R.choice(["the price of oil falls sharply", "the prices of imported materials fall", "a great harvest makes food cheaper"] if z > 0 else ["the price of oil rises sharply", "the prices of imported materials rise", "a drought makes food and materials more expensive"]); return move(R, f"In {L_} {t}. What happens in the short run to inflation and to unemployment?", ["the inflation rate", "the unemployment rate"], (-z, -z), f"Short-run aggregate supply shifts to the {'right' if z > 0 else 'left'}, and the short-run Phillips curve shifts to the {'left' if z > 0 else 'right'}.", key="a51m" + t)
    return move(R, f"The economy of {L_} is at its natural rate of unemployment. People begin to expect {'higher' if z > 0 else 'lower'} inflation. What happens in the **long run** to inflation and to unemployment?", ["the inflation rate", "the unemployment rate"], (z, 0), f"The short-run Phillips curve shifts {'up' if z > 0 else 'down'}. In the long run unemployment is at its natural rate, whatever the inflation.", key=f"a51x{z}")
@tpl("a51_curve", 2)
def _(R):
    E = [("the government raises its purchases", 0), ("the central bank lowers interest rates", 0), ("families spend more", 0), ("the government raises taxes", 1), ("the central bank raises interest rates", 1), ("families spend less", 1), ("the price of oil jumps", 2), ("workers and firms begin to expect higher inflation", 2), ("the prices of most materials rise", 2), ("energy becomes much cheaper", 3), ("workers and firms begin to expect lower inflation", 3), ("better training and job websites lower structural and frictional unemployment", 4)]
    t, i = R.choice(E); A = ["The economy moves up and to the left along the short-run curve", "The economy moves down and to the right along the short-run curve", "The short-run curve shifts to the right", "The short-run curve shifts to the left", "The long-run curve shifts to the left"]
    return mc(f"How is this shown on the graph of the Phillips curve: {t}?", A[i], [x for j, x in enumerate(A) if j != i], ["Aggregate demand rises: inflation goes up, and unemployment goes down.", "Aggregate demand falls: inflation goes down, and unemployment goes up.", "Costs or expected inflation rise, so each rate of unemployment comes with higher inflation.", "Costs or expected inflation fall, so each rate of unemployment comes with lower inflation.", "The natural rate of unemployment becomes lower. (The short-run curve moves with it.)"][i])
def phg(R):
    return R.choice([4, 5, 6]), R.choice([4, 5, 6])
@tpl("a51_graph", 2)
def _(R):
    n, e = phg(R); d = R.choice([1.5, 2]); f = lambda u: e - (u - n) * .9; lo, hi = max(.6, n - (9.5 - e) / .9), min(10.5, n + (e - 1.7) / .9); P = {"A": (n, f(n)), "B": (n - d, f(n - d)), "C": (n + d, f(n + d))}; i = R.randrange(3); A = ["Output is equal to its potential", "There is an inflationary gap", "There is a recessionary gap"]; nm = R.sample("ABC", 3); p = list(P.values())[i]
    g = graph((0, 11.5), (0, 11), [[(lo, f(lo)), (hi, f(hi))], [(n, 0), (n, 9.6)]], [(hi, f(hi), "SRPC"), (n, 9.6, "LRPC"), (*p, nm[0])], [p], xl="unemployment rate, %", yl="inflation rate, %")
    return mc(f"The graph shows the Phillips curves of a country. What is true at point {nm[0]}?", A[i], [x for j, x in enumerate(A) if j != i] + ["Short-run aggregate supply has just shifted", "The natural rate of unemployment has changed"], f"The long-run curve shows the natural rate, {n}%. At point {nm[0]} unemployment is {['equal to it', 'below it', 'above it'][i]}.", key=f"a51g{n}{e}{i}{d}", g=g)
@tpl("a51_num", 2)
def _(R):
    n = R.randint(4, 7); pe = R.randint(2, 8); k = R.choice([F(1, 2), 1, 2]); du = R.choice([-2, -1, 1, 2]); u = n + du; pi = pe - k * du; w = R.choice(["pi", "long", "now"]); L_ = R.choice(LANDS)
    if pi < 0 or k == 1 and w == "pi" and False: return None
    s = f"The natural rate of unemployment in {L_} is {n}%, and people expect inflation of {pe}%. Each percentage point of unemployment below the natural rate raises inflation by {dec(k)} percentage point{'s' if k == 2 else ''}, and each point above lowers it by the same amount. "
    if w == "pi": return num(R, s + f"The unemployment rate is {u}%. What is the inflation rate in the short run?", pi, [pe + k * du if pe + k * du >= 0 else None, pe, pe + 1, n, k * abs(du), pi + 2], f"Unemployment is {abs(du)} point{'s' if abs(du) > 1 else ''} {'below' if du < 0 else 'above'} the natural rate, so inflation is {pe} {'+' if du < 0 else '−'} {dec(k)} × {abs(du)} = {pct(pi)}.", pct)
    if w == "now":
        if not nice(pi, 1) or pi == pe: return None
        return num(R, s + f"Inflation is {pct(pi)} now. What is the unemployment rate?", u, [n - du, n, n + k * du * 2 if nice(n + k * du * 2, 1) and n + k * du * 2 > 0 else None, pe, u + 1, u - 1], f"Inflation is {dec(abs(pi - pe))} point{'s' if abs(pi - pe) != 1 else ''} {'above' if pi > pe else 'below'} what people expect, so unemployment is {abs(du)} point{'s' if abs(du) > 1 else ''} {'below' if du < 0 else 'above'} the natural rate: {u}%.", pct)
    a = R.choice([x for x in range(1, 12) if x != pe]); return num(R, s + f"In the long run inflation settles at {a}%, and people come to expect it. What is the unemployment rate in the long run?", n, [n - k * (a - pe) if n - k * (a - pe) > 0 else None, a, n + 1, n - 1, pe], f"When actual and expected inflation are equal, unemployment is at its natural rate of {n}%.", pct)
@tpl("a51_match", 2)
def _(R):
    E = [("an inflationary gap", "a point on the short-run Phillips curve to the left of the long-run curve"), ("a recessionary gap", "a point on the short-run Phillips curve to the right of the long-run curve"), ("long-run equilibrium", "the point where the short-run and the long-run Phillips curves cross"), ("a shift of short-run aggregate supply to the left", "a shift of the short-run Phillips curve to the right"), ("a shift of short-run aggregate supply to the right", "a shift of the short-run Phillips curve to the left")]
    i = R.randrange(5); a, b = E[i]; d = R.random() < .5; s = f"On the graph of aggregate demand and supply there is {a}. What is there on the graph of the Phillips curve?" if d else f"On the graph of the Phillips curve {'there is ' if b[:7] == 'a shift' else 'the economy is at '}{b}. What is there on the graph of aggregate demand and supply?"
    return mc(s, up(b if d else a), [up(y if d else x) for j, (x, y) in enumerate(E) if j != i], "Output above its potential means unemployment below its natural rate. Higher costs make inflation higher at each rate of unemployment.", key=f"a51t{i}{d}")
deck5("a51_deck", 2, """
What does the short-run Phillips curve show? | Lower unemployment goes together with higher inflation | Lower unemployment goes together with lower inflation ;; Inflation does not depend on unemployment ;; Higher wages go together with lower prices ;; Money supply goes together with exports | It is the other side of a shift of aggregate demand along the SRAS curve.
Why is the long-run Phillips curve vertical? | In the long run unemployment returns to its natural rate at any inflation | Inflation is zero in the long run ;; The central bank fixes unemployment by law ;; Wages never change ;; Everybody has a job in the long run | When expectations adjust, there is no trade-off any more.
What moves the long-run Phillips curve to the right? | A rise of structural unemployment | A rise of government purchases ;; A rise of the supply of money ;; A fall of oil prices ;; A cut of income taxes | The curve stands at the natural rate of unemployment.
The central bank keeps unemployment below its natural rate for years. What follows? | Inflation gets higher and higher, because people keep raising their expectations | Inflation falls to zero ;; The natural rate falls to the same level ;; Real GDP grows faster for ever ;; The long-run curve becomes flat | The short-run curve shifts up each time when people see higher inflation.
How can a country lower its expected inflation at a small cost? | The central bank makes a firm promise to fight inflation, and people believe it | The government raises all prices at once ;; The central bank buys as many bonds as it can ;; The parliament cuts taxes ;; Firms raise wages faster | If expectations fall at once, the short-run curve shifts down without a long recession.
Stagflation appears in a country. What has happened to its short-run Phillips curve? | It has shifted to the right | It has shifted to the left ;; The economy has moved up along it ;; The economy has moved down along it ;; It has become vertical | Both inflation and unemployment are higher than before.
""")
facts5("a51_facts", 1, "the Phillips curve", """
+ A rise of aggregate demand moves the economy up along the short-run curve
+ The long-run Phillips curve stands at the natural rate of unemployment
+ A jump of oil prices shifts the short-run curve to the right
+ Higher expected inflation shifts the short-run curve up
+ In the long run there is no trade-off between inflation and unemployment
+ Contractionary policy lowers inflation and raises unemployment in the short run
+ A lower natural rate shifts the long-run curve to the left
- The long-run Phillips curve slopes downward
- A cut of taxes shifts the long-run Phillips curve to the left
- A fall of aggregate demand shifts the short-run curve to the right
- In the long run higher inflation lowers unemployment
- A point to the left of the long-run curve shows a recession
- Lower energy prices raise both inflation and unemployment
- Expected inflation has no effect on the short-run curve
""")

# ======== Crowding out ========
@tpl("a52_move", 1)
def _(R):
    z = R.choice([1, -1]); L_ = R.choice(LANDS); t = R.choice([f"The government of {L_} finances a larger deficit by borrowing", f"The government of {L_} raises its purchases without higher taxes and borrows the money", f"The government of {L_} cuts taxes, keeps its spending, and borrows the difference"] if z > 0 else [f"The government of {L_} cuts its budget deficit and borrows less", f"The government of {L_} turns its deficit into a surplus and pays back a part of its debt", f"The government of {L_} lowers its purchases, keeps its taxes, and borrows less"])
    P = R.choice([(["the real interest rate", "private investment"], (z, -z)), (["the real interest rate", "the future stock of capital"], (z, -z)), (["private investment", "long-run economic growth"], (-z, -z)), (["the demand for loanable funds", "private investment"], (z, -z))])
    return move(R, f"{t}. Other things are equal. What happens to {P[0][0]} and to {P[0][1]}?", *P, f"The government competes {'more' if z > 0 else 'less'} with firms for loans, so the real interest rate {'rises' if z > 0 else 'falls'}. This {'crowds out' if z > 0 else 'helps'} private investment and {'slows down' if z > 0 else 'speeds up'} the growth of capital.", key=f"a52m{t.replace(L_, '')}{P[0]}")
@tpl("a52_num", 2)
def _(R):
    b, d = R.choice([10, 20, 30, 40, 50]), R.choice([10, 20, 30, 40, 50]); k = R.choice([1, 2, 3]); G = (b + d) * k; r0 = R.randint(2, 6); i0 = R.randrange(200, 600, 20); w = R.choice(["r", "crowd", "inv"]); L_ = R.choice(LANDS)
    s = f"In {L_} the real interest rate is {r0}%, and private investment is {bn(i0)}. Each percentage point more lowers private investment by {bn(b)} and raises savings by {bn(d)}. The government begins to borrow {bn(G)}; before that its budget was balanced. "
    if i0 - b * k <= 0: return None
    if w == "r": return num(R, s + "What is the new real interest rate?", r0 + k, [r0, r0 - k if r0 > k else None, F(G, b) + r0 if nice(F(G, b)) and G != b * k else None, F(G, d) + r0 if nice(F(G, d)) else None, r0 + k + 1, r0 + 2 * k], f"At a rate {k} point{'s' if k > 1 else ''} higher savings grow by {d * k}, and private investment falls by {b * k}. Together this gives {G} billion for the government.", pct)
    if w == "crowd": return num(R, s + "How much private investment is crowded out?", b * k, [G, d * k if d != b else G // 2 + 5, b * k * 2 if b * k * 2 != G else b * k * 3, b, i0 - b * k], f"The rate rises by {G} : ({b} + {d}) = {k} point{'s' if k > 1 else ''}, so private investment falls by {b} × {k} = {bn(b * k)}.", bn)
    return num(R, s + "What is private investment after that?", i0 - b * k, [i0, i0 - G if i0 > G else None, i0 + b * k, i0 - d * k if d != b else i0 - b, i0 + G], f"The rate rises by {G} : ({b} + {d}) = {k} point{'s' if k > 1 else ''}. {i0} − {b} × {k} = {bn(i0 - b * k)}.", bn)
@tpl("a52_part", 2)
def _(R):
    G = R.randrange(20, 200, 10); c = R.randrange(5, G, 5); m = R.choice([F(1, 2), F(3, 5), F(3, 4), F(4, 5)]); k = 1 / (1 - m); v = k * (G - c)
    if G == 2 * c: return None
    return num(R, f"The government raises its purchases by {bn(G)} and borrows the money. Interest rates rise, and private investment falls by {bn(c)}. The marginal propensity to consume is {dec(m)}. By how much can real GDP rise at most?", v, [k * G, G - c, k * c, k * (G + c), G, v / 2], f"Spending rises by {G} − {c} = {G - c} billion at first. The multiplier is {dec(k)}: {G - c} × {dec(k)} = {bn(v)}. Without crowding out it would be {dec(k * G)} billion.", bn)
@tpl("a52_debt", 2)
def _(R):
    Y, d0 = R.randrange(500, 3000, 100), R.choice([20, 30, 40, 50, 60, 80, 90, 110, 120]); D = F(Y * d0, 100); w = R.choice(["ratio", "int", "next"]); i = R.choice([2, 3, 4, 5, 6])
    if w == "ratio": return num(R, f"The national debt of a country is {bn(D)}, and its GDP is {bn(Y)}. What is the ratio of debt to GDP?", d0, [100 - d0 if 0 < d0 < 100 else None, F(100 * Y) / D if nice(F(100 * Y) / D, 10) else None, d0 + 10, d0 / 2, d0 * 2], f"{dec(D)} : {Y} = {d0}%.", pct)
    if w == "int": return num(R, f"The national debt is {bn(D)}, and the government pays {i}% of interest on it. How much interest does it pay in a year?", D * i / 100, [D * i / 1000, D / i if nice(D / i) else None, D * (100 + i) / 100, D * i / 50, F(Y * i, 100)], f"{i}% of {dec(D)} billion is {bn(D * i / 100)}. This money cannot be spent on schools or roads.", bn) if nice(D * i / 100) else None
    a = R.choice([-1, 1]) * R.randrange(10, 100, 10); g = R.choice([0, 1]); return num(R, f"The national debt is {bn(D)} at the start of a year. In this year the budget has a {'deficit' if a > 0 else 'surplus'} of {bn(abs(a))}. What is the debt at the end of the year?", D + a, [D - a, D, abs(a), D + 2 * a, Y + a], f"A {'deficit adds to' if a > 0 else 'surplus lowers'} the debt: {dec(D)} {'+' if a > 0 else '−'} {abs(a)} = {bn(D + a)}.", bn)
@tpl("a52_cause", 2)
def _(R):
    i = R.randrange(3); A = [("The government borrowed more to pay for its deficit", "The demand for loanable funds from the government raised the real interest rate, and firms borrowed less."), ("The government paid back a part of its debt from a budget surplus", "Less borrowing by the government lowered the real interest rate, and firms borrowed more."), ("Firms began to expect higher profits from new machines", "Both the real interest rate and private investment grew, so the demand of firms for loans must have increased.")]; s = ["The real interest rate rose, and private investment fell", "The real interest rate fell, and private investment rose", "The real interest rate rose, and private investment rose as well"][i]
    al = ["Firms began to expect lower profits from new machines", "Families began to save much more, while firms kept the same plans" if i != 1 else "Families began to save much less, while firms kept the same plans", *[x[0] for j, x in enumerate(A) if j != i]]
    return mc(f"{s} in {R.choice(LANDS)}. Which event alone can explain this?", A[i][0], al, A[i][1], key=f"a52c{i}")
deck5("a52_deck", 2, """
What is crowding out? | Borrowing by the government raises the real interest rate and lowers private investment | Imports push goods made at home out of shops ;; Workers from abroad take the jobs of others ;; Firms leave a market because of losses ;; The central bank raises the supply of money | It makes the effect of expansionary fiscal policy smaller.
Why does crowding out matter for the long run? | Less investment today means less capital and lower growth later | It raises the natural rate of unemployment to 100% ;; It lowers the price level for ever ;; It makes the multiplier infinite ;; It stops foreign trade | Capital is one of the sources of growth of potential output.
When is crowding out likely to be small? | In a deep recession, when firms borrow little anyway | At full employment ;; When the economy is above its potential ;; When savings are very low ;; When interest rates are already rising fast | If there are unused savings, additional borrowing hardly raises interest rates.
How can a central bank soften the rise of interest rates that a deficit causes? | By expansionary monetary policy | By a higher interest rate on reserves ;; By selling bonds ;; By a higher discount rate ;; By higher taxes | Lower policy rates bring other rates down, at the risk of higher inflation.
Which use of borrowed money could make up for crowding out in the long run? | Good roads and schools that raise productivity | Higher payments for old debts ;; Fireworks for a holiday ;; A larger number of officials with the same work ;; Gifts to families who spend them on imports | Public capital and education also add to potential output.
A government has a deficit for many years. What is a cost of the larger debt? | A growing part of taxes goes to interest payments | The deficit lowers the debt ;; People have to stop saving ;; The money multiplier falls to zero ;; Exports become illegal | Money spent on interest cannot be used for other purposes.
""")
facts5("a52_facts", 1, "deficits and crowding out", """
+ Government borrowing raises the demand for loanable funds
+ Crowding out lowers private investment
+ A surplus of the budget can lower the real interest rate
+ Crowding out makes the effect of government purchases on output smaller
+ Less investment today slows down the growth of capital
+ The national debt grows when the budget has a deficit
+ Interest on the debt has to be paid from the budget
- Crowding out means that government spending raises private investment
- A larger deficit lowers the real interest rate
- The national debt is the deficit of one year
- Crowding out makes the multiplier effect larger
- A budget surplus raises the demand for loanable funds
- Crowding out is the largest in a deep recession
- Borrowing by the government has no effect on firms
""")

# ======== Growth ========
@tpl("a53_rate", 1)
def _(R):
    a = R.choice([200, 400, 500, 800, 1000, 1250, 2000, 2500, 4000, 5000]); g = R.choice([-4, -3, -2, 1, 2, 3, 4, 5, 6, 8, 10]); b = F(a * (100 + g), 100)
    if b.denominator > 1: return None
    if R.random() < .6: return num(R, f"Real GDP {'grew' if g > 0 else 'fell'} from {bn(a)} to {bn(b)} in a year. What was the rate of economic growth?", g, [-g, F(100 * (b - a), b) if nice(F(100 * (b - a), b), 10) else None, g + 1, g * 2, 100 + g, g - 1 if g != 1 else None], f"({dec(b)} − {a}) : {a} = {pct(g)}.", pct, neg=g < 0)
    p = R.choice([1, 2, 3]); d = g - p; L_ = R.choice(LANDS); o = lambda x: f"It {'rose' if x > 0 else 'fell'} by about {abs(x)}%" if x else "It did not change"; wr = [x for x in dict.fromkeys([o(-d) if d else o(g), o(g + p) if g + p else o(p), o(g), o(p), o(-p), o(d + 2), o(d - 2)]) if x != o(d)][:4]
    return mc(f"Last year the real GDP of {L_} {'grew' if g > 0 else 'fell'} by {abs(g)}%, and its population grew by {p}%. What happened to real GDP per person?", o(d), wr, f"The change per person is about the growth of real GDP minus the growth of the population: {dec(g)}% − {p}% = {d}%.".replace("-", "−"))
@tpl("a53_seventy", 1)
def _(R):
    g = R.choice([1, 2, F(5, 2), F(7, 2), 4, 5, 7, 10, 14]); t = F(70) / g; w = R.choice(["t", "g", "times"]); L_ = R.choice(LANDS)
    if w == "t": return num(R, f"The real GDP per person of {L_} grows by {pct(g)} a year. About how many years will it take to double?", t, [F(100) / g if nice(F(100) / g) else None, 70 * g if g < 3 else t * 2, t + 5, t / 2, 2 * t], f"Rule of 70: 70 : {dec(g)} = {dec(t)} years.")
    if w == "g": return num(R, f"The real GDP per person of {L_} doubled in {dec(t)} years. About how fast did it grow each year?", g, [F(100) / t if nice(F(100) / t, 10) else None, g + 1, 2 * g, t / 10 if nice(t / 10, 10) else None, g / 2], f"Rule of 70: 70 : {dec(t)} = {pct(g)}.", pct) if nice(t, 1) else None
    n = R.choice([2, 3]); return num(R, f"The real GDP per person of {L_} grows by {pct(g)} a year. About how many times as large will it be after {dec(t * n)} years?", 2 ** n, [2 * n if n != 2 else 3, n, 2 ** (n + 1), 2 ** n + 2, n + 3], f"It doubles every 70 : {dec(g)} = {dec(t)} years. In {dec(t * n)} years it doubles {'twice' if n == 2 else 'three times'}: {' × '.join(['2'] * n)} = {2 ** n}.") if nice(t, 1) else None
@tpl("a53_prod", 1)
def _(R):
    L1, h = R.randrange(20, 200, 10), R.choice([1000, 1500, 2000]); y = R.randrange(20, 90, 5); Y = F(L1 * h * y, 1000); w = R.choice(["y", "ppf"]); K = R.choice(LANDS)
    if w == "y": return num(R, f"In {K} {L1} million workers work {h} hours a year each and make a real GDP of {bn(Y)}. What is labor productivity per hour?", y, [Y / L1 if nice(Y / L1) else None, y * 2, y + 10, F(Y, h) if nice(F(Y, h)) else None, y - 5], f"Hours: {L1} million × {h} = {dec(F(L1 * h, 1000))} billion. {dec(Y)} : {dec(F(L1 * h, 1000))} = {usd(y)} an hour.", usd)
    g1, g2 = R.randint(1, 4), R.randint(1, 4); return num(R, f"In {K} the number of working hours grows by {g1}% a year, and output per hour grows by {g2}% a year. About how fast does real GDP grow?", g1 + g2, [g1 * g2, abs(g1 - g2), g1 if g1 != g2 else g1 + 4, g2, g1 + g2 + 1, F(g1 + g2, 2)], f"Growth of output is about the growth of hours plus the growth of productivity: {g1} + {g2} = {g1 + g2}%.", pct)
sets5("a53_sets", 1, """
growth of physical capital : a country builds new ports and power plants ; farms buy more tractors ; firms put new robots into their factories ; a railway is built between two cities
growth of human capital : more young people finish college ; workers take courses on new software ; better health care keeps workers strong ; a country teaches all its children to read
new technology : scientists find a cheaper way to make fertilizer ; engineers invent a better battery ; a new kind of rice gives twice the harvest ; a program lets firms plan their deliveries without waste
only a recovery from a recession, without growth of potential output : idle factories begin to work again after a slump ; workers who lost their jobs in a recession are hired back ; spending of families returns to its usual level ; shops that were empty in a slump have customers again
""", "Which of these is an example of {}?", "", "")
@tpl("a53_pol", 2)
def _(R):
    g = ["A tax credit for firms that do research", "More money for schools and colleges", "A program that builds modern roads and ports", "Laws that protect patents and property", "Tax rules that reward savings and investment", "Free job training for adults", "Cheap loans for firms that buy new machines"]; b = ["A tax on savings", "A rule that stops all imports of machines", "Cuts in spending on schools", "Higher payments to families that are spent on holidays", "A large deficit that raises real interest rates", "A higher tax on firms that invest", "A rule that lets anyone copy inventions at once without payment", "A program that pays young people for leaving school early"]
    if R.random() < .5: return mc(f"Which policy is most likely to raise the **long-run** growth of an economy?", R.choice(g), R.sample(b, 4), "Long-run growth comes from more physical and human capital and from better technology.")
    return mc("Which policy is **least** likely to raise the long-run growth of an economy?", R.choice(b), R.sample(g, 4), "Growth needs savings, investment, education, and a reward for new ideas. This policy works against one of them or only changes spending.")
@tpl("a53_show", 2)
def _(R):
    i = R.randrange(4); E = [("A country builds up its capital and technology for many years", "The production possibilities curve and the long-run aggregate supply curve both shift outward"), ("A country recovers from a recession with the same resources", "A point inside the production possibilities curve moves toward the curve"), ("A country at full employment moves workers from making clothes to making machines", "A point moves along the production possibilities curve"), ("An earthquake destroys many factories of a country", "The production possibilities curve and the long-run aggregate supply curve both shift inward")]
    return mc(f"{E[i][0]}. How is this shown on a graph?", E[i][1], [x[1] for j, x in enumerate(E) if j != i] + ["Only the aggregate demand curve shifts, and the production possibilities curve stays the same"], "Growth of potential output is a shift of the whole curve. A recovery uses idle resources, and a new mix of goods is a movement along the curve.", key=f"a53w{i}")
deck5("a53_deck", 2, """
What is economic growth in the long run? | A rise of potential output | A rise of the price level ;; A short rise of spending ;; A fall of cyclical unemployment ;; A rise of the supply of money | It is shown by a shift of LRAS and of the production possibilities curve.
What raises labor productivity? | More capital per worker, better skills, and better technology | More hours of work with the same tools ;; A higher price level ;; A larger number of workers with the same machines ;; A larger national debt | Productivity is output per worker or per hour.
Why does more and more capital alone raise output per worker by less and less? | Capital has diminishing returns | Capital loses its value through inflation ;; Workers refuse to use machines ;; Capital raises unemployment ;; The price of capital is fixed | The second computer on the same desk helps less than the first. Technology can offset this.
A country chooses to make more machines and fewer consumer goods today. What is likely in the future? | Its production possibilities curve shifts outward faster | Its production possibilities curve shifts inward ;; Its output of consumer goods falls for ever ;; Its labor force becomes smaller ;; It cannot trade with other countries | Capital goods of today make more goods of all kinds possible tomorrow.
What does supply-side fiscal policy try to do? | To raise potential output through incentives to work, save, and invest | To raise only the demand for imports ;; To lower potential output ;; To fix all prices ;; To raise interest rates | For example, lower taxes on investment change both aggregate demand and long-run aggregate supply.
Why does real GDP per person show living standards better than total real GDP? | A large country can have a large output and still little for each person | It includes inflation ;; It leaves out children ;; It counts unpaid work ;; It is equal for all people of a country | The same output has to be shared by more people.
""")
facts5("a53_facts", 1, "economic growth", """
+ Education raises human capital
+ Better technology raises output from the same resources
+ By the rule of 70 a growth of 2% doubles output in about 35 years
+ Growth of potential output shifts the long-run aggregate supply curve to the right
+ If the population grows faster than real GDP, output per person falls
+ Higher savings can speed up growth through more investment
+ Labor productivity is output per worker or per hour of work
- A recovery from a recession always raises potential output
- A higher price level means economic growth
- By the rule of 70 a growth of 7% doubles output in 70 years
- Higher real interest rates speed up the growth of capital
- Growth is shown by a movement along the production possibilities curve
- More workers always raise output per worker
- Only natural resources decide how rich a country is
""")

# ======== Balance of payments ========
@tpl("a61_sets", 1)
def _(R):
    cr = [("a firm sells cars abroad", "CA", 1), ("foreign tourists pay for hotels in the country", "CA", 1), ("a citizen receives dividends from a foreign company", "CA", 1), ("workers abroad send money home to their families in the country", "CA", 1), ("the country receives a gift of food aid money from abroad", "CA", 1), ("a family buys a phone made abroad", "CA", -1), ("a firm pays interest on a loan to a foreign bank", "CA", -1), ("students pay for courses at a foreign university", "CA", -1), ("foreign workers send a part of their wages to their families abroad", "CA", -1),
          ("a foreign firm buys a factory in the country", "FA", 1), ("foreigners buy government bonds of the country", "FA", 1), ("a foreign fund buys shares of a local company", "FA", 1), ("a citizen buys shares of a foreign company", "FA", -1), ("a local firm builds a plant abroad", "FA", -1), ("a local bank buys bonds of a foreign government", "FA", -1)]
    i = R.randrange(len(cr)); t, a, z = cr[i]; f = lambda x, y: f"In the {'current' if x == 'CA' else 'financial'} account, as {'an inflow' if y > 0 else 'an outflow'} of money"
    return mc(f"How is this recorded in the balance of payments of a country: {t}?", f(a, z), [f(a, -z), *[f("FA" if a == "CA" else "CA", y) for y in (1, -1)], "Nowhere, because no goods and no assets are traded"], ("Trade in goods and services, income, and transfers belong to the current account. " if a == "CA" else "Purchases and sales of assets belong to the financial account. ") + f"Money {'comes into' if z > 0 else 'leaves'} the country.", key=f"a61s{i}")
@tpl("a61_sum", 2)
def _(R):
    X, M = R.randrange(100, 700, 10), R.randrange(100, 700, 10); inc, tr = R.choice([-40, -30, -20, -10, 10, 20, 30, 40]), R.choice([-30, -20, -10, 10, 20, 30]); ca = X - M + inc + tr; w = R.choice(["ca", "fa", "tb"]); g = lambda v: bn(v)
    if ca == 0 or X == M: return None
    s = f"The table shows the payments of a country with the rest of the world, in billions of dollars.\n\n{table(['item', 'amount'], [('exports of goods and services', X), ('imports of goods and services', M), ('net income from abroad', dec(inc)), ('net transfers from abroad', dec(tr))])}\n\n"
    if w == "tb": return num(R, s + "What is the balance of trade (net exports)?", X - M, [M - X, ca, X + M, X - M + inc, X], f"{X} − {M} = {bn(X - M)}.", bn, neg=True)
    if w == "ca": return num(R, s + "What is the balance of the current account?", ca, [X - M, -ca, X - M - inc - tr, X - M + inc, X + M + inc + tr], f"{X} − {M} + ({dec(inc)}) + ({dec(tr)}) = {bn(ca)}.", bn, neg=True)
    return num(R, s + "The central bank does not trade in currencies. What is the balance of the capital and financial account?", -ca, [ca, 0, X - M if X - M != -ca else X, M - X if M - X != -ca else M, -ca + 2 * inc], f"The current account is {bn(ca)}. Both accounts add up to zero, so the other one is {bn(-ca)}.", bn, neg=True)
@tpl("a61_move", 2)
def _(R):
    E = [("Incomes in the country grow fast, and people buy many more foreign goods", (-1, 1), "More imports lower the current account, and the financial account has to rise by the same amount."), ("A recession abroad cuts the exports of the country", (-1, 1), "Fewer exports lower the current account, and the financial account rises by the same amount."), ("A boom abroad raises the exports of the country", (1, -1), "More exports raise the current account, and the financial account falls by the same amount."), ("People in the country buy fewer foreign goods", (1, -1), "Fewer imports raise the current account, and the financial account falls by the same amount."), ("Many foreign tourists discover the country and spend money there", (1, -1), "Services for tourists are exports, so the current account rises.")]
    i = R.randrange(len(E)); t, c, y = E[i]; return move(R, f"{t}. What happens to the balance of its current account and to the balance of its capital and financial account?", ["the current account balance", "the financial account balance"], c, y, key=f"a61m{i}")
@tpl("a61_pair", 2)
def _(R):
    v = R.randrange(10, 400, 10); z = R.choice([1, -1]); A, B = R.sample(LANDS, 2); f = lambda a, b: f"{a} of {bn(b)}"; w = R.random() < .5
    if w: return mc(f"{A} has a current account {'surplus' if z > 0 else 'deficit'} of {bn(v)}. What must its capital and financial account show?", f("A deficit" if z > 0 else "A surplus", v), [f("A surplus" if z > 0 else "A deficit", v), f("A deficit" if z > 0 else "A surplus", 2 * v), f("A surplus" if z > 0 else "A deficit", 2 * v), "A balance of zero"], f"The two accounts add up to zero. A country that {'sells more than it buys lends or invests the difference abroad' if z > 0 else 'buys more than it sells pays for the difference by selling assets or borrowing abroad'}.")
    S, I = R.randrange(200, 900, 20), R.randrange(200, 900, 20)
    if S == I: return None
    return num(R, f"National savings of {A} are {bn(S)}, and investment there is {bn(I)}. What are its net exports, if other payments with the world are zero?", S - I, [I - S, S + I, S, I, S - I + 20], f"In an open economy national savings minus investment is equal to net exports: {S} − {I} = {bn(S - I)}." + (" The missing savings come from abroad." if S < I else " The extra savings flow abroad."), bn, neg=True)
@tpl("a61_diff", 1)
def _(R):
    E = [("the current account", ["payments for imported oil", "dividends from foreign shares", "gifts of money to relatives abroad", "fees for a foreign movie", "spending of tourists from abroad"]), ("the financial account", ["a purchase of foreign bonds", "a purchase of a factory abroad", "a sale of local shares to a foreign fund", "a purchase of an office building by a foreign firm"]), ("neither account, because no one from abroad takes part", ["a local bank gives a loan to a local baker", "a family buys a local car", "the government pays pensions to people at home", "a local fund buys shares of a local firm"])]
    i = R.randrange(3); g, m = E[i]; r = R.choice(m); o = [x for j, (_h, xs) in enumerate(E) if j != i for x in xs]
    return mc(f"Which of these belongs to {g}?", up(r), [up(x) for x in R.sample(o, 4)], "The current account has trade in goods and services, income, and transfers. The financial account has purchases and sales of assets between countries.")
deck5("a61_deck", 2, """
What is the balance of payments? | A record of all payments between a country and the rest of the world | The budget of the government ;; The sum of all bank deposits ;; The debt of all families ;; The difference between taxes and spending | It has a current account and a capital and financial account.
Why do the two parts of the balance of payments add up to zero? | Each payment for foreign goods has to be matched by goods or assets that go the other way | The government makes them equal by taxes ;; Exports are always equal to imports ;; Countries do not trade on credit ;; The central bank forbids deficits | A country that imports more than it exports sells assets or borrows abroad.
Which statement about a trade deficit is correct? | The country imports more goods and services than it exports | The government spends more than it collects ;; Exports are greater than imports ;; The country has no foreign currency ;; The country's GDP is negative | A trade deficit is not the same as a budget deficit.
A country has a large financial account surplus. What does this mean? | Foreigners buy more of its assets than its people buy abroad | It exports more goods than it imports ;; Its government has a budget surplus ;; Its people do not save at all ;; It lends more abroad than it borrows | Capital flows into the country, and its current account has a deficit.
How do net exports change GDP? | A rise of net exports raises aggregate demand and GDP | A rise of net exports lowers aggregate demand ;; They are not a part of GDP ;; Only imports are counted ;; They change only prices abroad | Net exports are one of the four parts of spending.
A firm from Belmont builds a plant in Corvia. What is this for Corvia? | A capital inflow | A capital outflow ;; An export of goods ;; A transfer ;; An import of services | Money comes in to buy or to create an asset in Corvia. This is called foreign direct investment.
""")
facts5("a61_facts", 1, "the balance of payments", """
+ Exports of services belong to the current account
+ A purchase of foreign shares belongs to the financial account
+ A current account deficit goes together with a financial account surplus
+ Money that workers send home to another country belongs to the current account
+ A trade surplus means that exports are greater than imports
+ Spending of foreign tourists counts as exports
+ A sale of government bonds to foreigners is a capital inflow
- A trade deficit is the same as a budget deficit
- A purchase of a foreign factory belongs to the current account
- The two accounts have to be equal and have the same sign
- Imports are an inflow of money in the current account
- A country with a current account surplus has a financial account surplus
- Dividends from abroad belong to the financial account
- Sales of goods between two local firms are in the balance of payments
""")

# ======== Exchange rates ========
CUR = [("dollar", "euro"), ("dollar", "peso"), ("dollar", "tenge"), ("euro", "yen"), ("dollar", "pound"), ("dollar", "won")]
def cu(v, c): return f"{dec(v)} {c if c in ('yen', 'won', 'tenge') or F(v) == 1 else c + 's'}"
def rate(R, b): return R.choice({"euro": [F(4, 5), F(1, 2), F(5, 8), F(9, 10)], "peso": [10, 16, 20, 25], "tenge": [400, 450, 500], "yen": [100, 120, 150, 160], "pound": [F(4, 5), F(1, 2), F(5, 8), F(3, 4)], "won": [1000, 1200, 1250]}[b])
@tpl("a62_conv", 1)
def _(R):
    a, b = R.choice(CUR); r = rate(R, b); p = R.choice([10, 20, 40, 50, 80, 100, 200, 400, 1000]); g = R.choice(["a jacket", "a hotel room", "a pair of shoes", "a bicycle", "a concert ticket", "a phone"]); w = R.random() < .5
    if w: v = p * r; return num(R, f"One {a} costs {cu(r, b)}. {up(g)} costs {cu(p, a)}. What is its price in {b if b in ('yen', 'won', 'tenge') else b + 's'}?", v, [p / r if nice(p / r) else None, p + r, v * 2, v / 2, p], f"{p} × {dec(r)} = {cu(v, b)}.", lambda z: cu(z, b)) if nice(v) else None
    v = p * r; return num(R, f"One {a} costs {cu(r, b)}. {up(g)} costs {cu(v, b)}. What is its price in {a}s?", p, [v * r if nice(v * r) and v * r < 9999 else None, v if v < 9999 else None, p * 2, p / 2, p + 10], f"{dec(v)} : {dec(r)} = {cu(p, a)}.", lambda z: cu(z, a)) if nice(v) else None
@tpl("a62_inv", 1)
def _(R):
    a, b = R.choice([("lira", "crown"), ("crown", "florin"), ("florin", "ducat"), ("ducat", "lira")]); r = R.choice([F(1, 2), F(4, 5), F(5, 8), 2, 4, 5, 8, 10, 20, 25, 50, F(5, 4), F(5, 2), 100]); v = 1 / F(r)
    return num(R, f"One {a} costs {cu(r, b)}. How many {a}s does one {b} cost?", v, [r, 1 + r, v * 2, v / 2, abs(1 - r) if r != 1 else None, v * 10], f"1 : {dec(r)} = {cu(v, a)}.", lambda z: cu(z, a)) if nice(v) else None
@tpl("a62_app", 1)
def _(R):
    a, b = R.choice(CUR); r = F(rate(R, b)); k = R.choice([F(4, 5), F(9, 10), F(11, 10), F(5, 4), F(6, 5), F(3, 2), F(1, 2), 2]); r2 = r * k; z = k > 1
    if not nice(r2): return None
    f = lambda c, x: f"The {c} has {'appreciated' if x else 'depreciated'}"; T_ = lambda x, y: f"{f(a, x)}, and the {b} has {'appreciated' if y else 'depreciated'}"
    return mc(f"Last year one {a} cost {cu(r, b)}. Now it costs {cu(r2, b)}. What has happened to the two currencies?", T_(z, not z), [T_(not z, z), T_(z, z), T_(not z, not z), "Neither has changed, because one unit is still one unit"], f"One {a} buys {'more' if z else 'less'} of the other currency than before, so the {a} has become {'stronger' if z else 'weaker'} and the {b} {'weaker' if z else 'stronger'}.")
@tpl("a62_eff", 2)
def _(R):
    L_, M_ = R.sample(LANDS, 2); z = R.choice([1, -1]); P = R.choice([(["exports", "imports"], (-z, z)), (["net exports", "aggregate demand"], (-z, -z)), (["the price of imported goods at home", "the quantity of imported goods"], (-z, z)), (["the price of its goods for foreigners", "exports"], (z, -z)), (["real GDP", "the unemployment rate"], (-z, z))])
    return move(R, f"The currency of {L_} {'appreciates' if z > 0 else 'depreciates'} against the currency of {M_}. What is the short-run effect for {L_} on {P[0][0]} and {P[0][1]}?", *P, f"Goods of {L_} become {'more expensive' if z > 0 else 'cheaper'} for foreigners, and foreign goods become {'cheaper' if z > 0 else 'more expensive'} in {L_}. So net exports {'fall' if z > 0 else 'rise'}.", key=f"a62e{z}{P[0]}")
@tpl("a62_who", 2)
def _(R):
    z = R.choice([1, -1]); a = R.choice(["dollar", "euro", "pound"]); S = [f"A tourist who has {a}s and travels abroad", f"A shop at home that sells imported coffee", f"A family at home that wants to buy a foreign car", f"A firm at home that buys machines abroad"]; W_ = [f"A firm at home that exports cheese", f"A hotel at home that lives on foreign tourists", f"A worker at home who competes with imported goods", f"A foreign tourist who comes with another currency", f"A foreign student who pays for a local university in {a}s"]; win = R.random() < .5; A, B = (S, W_) if (z > 0) == win else (W_, S)
    return mc(f"The {a} {'appreciates' if z > 0 else 'depreciates'} strongly. Who {'gains' if win else 'loses'} from this?", R.choice(A), R.sample(B, 4), f"A {'stronger' if z > 0 else 'weaker'} {a} buys {'more' if z > 0 else 'less'} abroad, while goods and services that are sold for {a}s become {'more expensive' if z > 0 else 'cheaper'} for foreigners.")
@tpl("a62_pct", 2)
def _(R):
    a, b = R.choice(CUR); r = F(rate(R, b)); r2 = r * R.choice([F(1, 2), F(4, 5), F(5, 4), 2, F(3, 2)]); p = R.choice([20, 40, 60, 80, 100, 200]); v1, v2 = p * r, p * r2
    if not (nice(v1) and nice(v2) and nice(r2)) or r == r2: return None
    f = lambda x, y: f"It {'rises' if y > x else 'falls'} from {cu(x, b)} to {cu(y, b)}"; w1, w2 = p / r, p / r2; wr = [f(v2, v1), f"It stays at {cu(v1, b)}", f(v1, v1 + abs(v2 - v1) * 2) if v2 > v1 else f(v1, v1 * 2), f(v1, v2 * 3 / 4) if v2 < v1 else f(v1, v1 * F(3, 4))]
    return mc(f"A firm sells a tool for {cu(p, a)} and does not change this price. One {a} cost {cu(r, b)} before, and it costs {cu(r2, b)} now. What happens to the price for buyers who pay in {b if b in ('yen', 'won', 'tenge') else b + 's'}?", f(v1, v2), wr, f"{p} × {dec(r)} = {dec(v1)}, and {p} × {dec(r2)} = {dec(v2)}. The {a} has {'appreciated, so its goods became more expensive' if r2 > r else 'depreciated, so its goods became cheaper'} abroad.")
deck5("a62_deck", 2, """
What is an exchange rate? | The price of one currency in units of another | The rate at which banks lend money ;; The difference between exports and imports ;; The number of banknotes in a country ;; The rate of inflation abroad | For example, one dollar can cost 20 pesos.
What does it mean that a currency appreciates? | It buys more of other currencies than before | It buys fewer goods at home ;; It is used by more people ;; It is printed in larger amounts ;; Its banknotes become larger | When one currency appreciates, the other one depreciates.
What is a real exchange rate? | The nominal rate corrected for the price levels of the two countries | The rate written on a board in a bank ;; The rate for cash only ;; The average rate of ten years ;; The rate fixed by law | It compares how many goods can be bought at home and abroad.
Prices in Arland rise much faster than in Belmont. What tends to happen to the currency of Arland in the long run? | It depreciates | It appreciates ;; It does not change, because inflation has no effect on trade ;; It becomes the currency of Belmont ;; Its real value doubles | Goods of Arland become relatively expensive, so fewer people want to buy its currency.
What is the difference between a floating and a fixed exchange rate? | A floating rate is set by demand and supply, and a fixed one is kept by the central bank | A floating rate is only for travelers ;; A fixed rate changes every minute ;; A floating rate is set by parliament ;; A fixed rate is used only inside one city | To keep a fixed rate a central bank buys and sells currencies.
Why may a country like a weaker currency during a recession? | Its exports become cheaper abroad, and aggregate demand grows | Imports become cheaper ;; Its people can travel abroad for less ;; Its debts in foreign currency become smaller ;; The price level falls | The cost is that imported goods become more expensive.
""")
facts5("a62_facts", 1, "exchange rates", """
+ When the dollar appreciates against the euro, the euro depreciates against the dollar
+ A weaker currency makes exports cheaper for foreigners
+ A stronger currency makes trips abroad cheaper
+ If one dollar costs 0.8 euros, one euro costs 1.25 dollars
+ A depreciation tends to raise net exports
+ A floating exchange rate depends on demand and supply
+ A stronger currency lowers the price of imported goods at home
- A currency appreciates when it buys less of other currencies
- A stronger currency helps exporters
- When one currency appreciates, all others appreciate too
- A weaker currency makes imported goods cheaper
- Exchange rates are always fixed by the government
- If one dollar costs 20 pesos, one peso costs 20 dollars
- A depreciation lowers aggregate demand
""")

# ======== Foreign exchange market ========
FXE = [("people in {B} want to buy more goods made in {A}", "D", 1, "They need the currency of {A} to pay"), ("people in {B} lose interest in goods made in {A}", "D", -1, "They need less of the currency of {A}"), ("people in {A} want to buy more goods made in {B}", "S", 1, "They offer more of their own currency in exchange"), ("people in {A} buy fewer goods made in {B}", "S", -1, "They offer less of their own currency in exchange"),
       ("real interest rates in {A} rise above those in {B}", "D", 1, "Savers from {B} want to buy assets in {A}"), ("real interest rates in {A} fall below those in {B}", "D", -1, "Savers from {B} want fewer assets in {A}"), ("incomes in {B} grow fast, and its people buy more imports", "D", 1, "They need the currency of {A} to pay for its goods"), ("a recession in {B} cuts its imports", "D", -1, "They need less of the currency of {A}"), ("more tourists from {B} travel to {A}", "D", 1, "They need the currency of {A} for hotels and food"), ("more tourists from {A} travel to {B}", "S", 1, "They offer their own currency in exchange"), ("firms from {B} build new plants in {A}", "D", 1, "They need the currency of {A} to pay for land and work"), ("people expect that the currency of {A} will lose value soon", "D", -1, "Fewer people want to hold it")]
@tpl("a63_shift", 1)
def _(R):
    i = R.randrange(len(FXE)); t, c, z, y = FXE[i]; A, B = R.sample(LANDS, 2); u = z if c == "D" else -z; f = lambda s: s.format(A=A, B=B)
    w = [(x, v) for x in ("demand for", "supply of") for v in (1, -1)]; T_ = lambda x, v, a: f"The {x} the currency {'increases' if v > 0 else 'decreases'}, and it {'appreciates' if a > 0 else 'depreciates'}"; k = "demand for" if c == "D" else "supply of"
    return mc(f"In the market for the currency of {A} the following happens: {f(t)}. What is the effect?", T_(k, z, u), [T_(k, -z, -u), T_(k, z, -u), T_("supply of" if c == "D" else "demand for", z, -u), T_("supply of" if c == "D" else "demand for", -z, u)][:4], f"{f(y)}. The {k} the currency of {A} {'increases' if z > 0 else 'decreases'}, so the currency {'appreciates' if u > 0 else 'depreciates'}.", key=f"a63s{i}{A}" if R.random() < 0 else f"a63s{i}") if c == "D" or i in (2, 3, 9) else None
@tpl("a63_chain", 3)
def _(R):
    A, B = R.sample(LANDS, 2); z = R.choice([1, -1]); s = R.choice([("The central bank of {A} raises interest rates", "The central bank of {A} lowers interest rates"), ("The government of {A} borrows much more, and real interest rates there rise", "The government of {A} borrows much less, and real interest rates there fall")]); t = (s[0] if z > 0 else s[1]).format(A=A)
    P = R.choice([(["the international value of its currency", "net exports"], (z, -z)), (["the flow of financial capital into the country", "the international value of its currency"], (z, z)), (["the demand for its currency", "exports"], (z, -z)), (["the flow of financial capital into the country", "the current account balance"], (z, -z))])
    return move(R, f"{t}, while rates in {B} stay the same. What happens in {A} to {P[0][0]} and to {P[0][1]}?", *P, f"Savers look for the higher return, so capital flows {'into' if z > 0 else 'out of'} {A}. Its currency {'appreciates' if z > 0 else 'depreciates'}, its goods become {'more expensive' if z > 0 else 'cheaper'} abroad, and net exports {'fall' if z > 0 else 'rise'}.", key=f"a63c{t.replace(A, '')}{P[0]}")
@tpl("a63_eq", 2)
def _(R):
    b, d = R.choice([10, 20, 30]), R.choice([10, 20, 30]); i = R.randint(1, 3); q = R.randrange(100, 400, 10); base = R.choice([2, 4, 6, 8]); P = [base + j for j in range(5)]; D = [q - b * (j - i) for j in range(5)]; S = [q + d * (j - i) for j in range(5)]; A, B = R.sample(LANDS, 2); w = R.choice(["e", "gap", "sh"])
    t = f"The table shows the market for the currency of {A}, the lira. Its price is given in crowns, the currency of {B}.\n\n{table(['price of one lira, crowns', 'liras demanded, millions', 'liras supplied, millions'], [(p, x, y) for p, x, y in zip(P, D, S)])}\n\n"
    if min(D + S) <= 0: return None
    if w == "e": return mc(t + "What is the equilibrium exchange rate?", f"{P[i]} crowns for one lira", [f"{p} crowns for one lira" for p in P if p != P[i]], f"At {P[i]} crowns both quantities are {q} million.")
    if w == "gap":
        j = R.choice([x for x in range(5) if x != i]); sh = D[j] > S[j]; v = abs(D[j] - S[j]); f = lambda a, c: f"A {'shortage' if a else 'surplus'} of {c} million liras"; return mc(t + f"The government fixes the price of one lira at {P[j]} crowns. What is the result?", f(sh, v), [f(not sh, v), f(sh, D[j] + S[j]), f(not sh, max(D[j], S[j])), "Equilibrium"], f"At {P[j]} crowns {D[j]} million liras are demanded, and {S[j]} million are supplied. To keep this rate the central bank has to {'sell' if sh else 'buy'} liras.")
    k = R.choice([1, -1]); x = (b + d) * k; j = i + k; return mc(t + f"Buyers from {B} now want {abs(x)} million {'more' if k > 0 else 'fewer'} liras at each price. What is the new exchange rate?", f"{P[j]} crowns for one lira", [f"{p} crowns for one lira" for p in P if p != P[j]], f"At {P[j]} crowns the quantity demanded is now {D[j]} {'+' if k > 0 else '−'} {abs(x)} = {D[j] + x} million, which is equal to the quantity supplied. The lira {'appreciates' if k > 0 else 'depreciates'}.")
@tpl("a63_graph", 2)
def _(R):
    q, r = R.choice([4, 5, 6]), R.choice([4, 5, 6]); kind = R.choice("SD"); z = R.choice([1, -1]); d = 2; L = lambda k: down(q + r + k)[0]; S = lambda k: [(max(.3, q - r + k + .5), max(.5, r - q - k + .3)), (min(9.4, q - r + k + 9.9), min(9.9, r - q - k + 9.4))]; ls = [L(0), S(0), L(z * d) if kind == "D" else S(z * d)]; nm = ["D", "S", kind + "₂"]
    tg = [(*(down(q + r + (z * d if n[-1] == "₂" else 0))[1] if n[0] == "D" else p[1]), n) for p, n in zip(ls, nm)]; A, B = R.sample(LANDS, 2); w = {("S", 1): f"People in {A} began to buy more goods from {B}", ("S", -1): f"People in {A} began to buy fewer goods from {B}", ("D", 1): f"People in {B} began to buy more goods from {A}", ("D", -1): f"People in {B} began to buy fewer goods from {A}"}; u = z if kind == "D" else -z; dots = [(q, r), (q + F(z * d, 2), r + F(z * d, 2) * (1 if kind == "D" else -1))]
    return mc(f"The graph shows the market for the currency of {A}. Its price is measured in the currency of {B}, and the number 2 marks the new curve. Which event does the graph show?", w[kind, z], [v for k, v in w.items() if k != (kind, z)] + ["The exchange rate was fixed by law, and no curve moved"], f"{'The demand' if kind == 'D' else 'The supply'} moved to the {'right' if z > 0 else 'left'}, and the currency of {A} {'appreciated' if u > 0 else 'depreciated'}.", key=f"a63g{kind}{z}{q}{r}", g=graph((0, 11.5), (0, 11.5), ls, tg, dots, xl=f"quantity of the currency of {A}", yl="exchange rate"))
@tpl("a63_other", 2)
def _(R):
    a, b = R.choice([("dollars", "euros"), ("dollars", "pesos"), ("euros", "yen"), ("pounds", "dollars")]); E = [(f"Europeans buy more American movies", "dollars", "euros"), (f"Americans buy more Mexican fruit", "pesos", "dollars"), ("Americans buy more Japanese cars", "yen", "dollars"), ("Mexicans buy more American machines", "dollars", "pesos"), ("Japanese tourists travel to France in large numbers", "euros", "yen"), ("Germans buy more bonds of the United States", "dollars", "euros"), ("American students pay for courses in Britain", "pounds", "dollars"), ("Britain imports more wine from Italy", "euros", "pounds")]; i = R.randrange(len(E)); t, x, y = E[i]; f = lambda p, q: f"The demand for {p} and the supply of {q} increase"; o = R.choice([c for c in ("dollars", "euros", "yen", "pesos", "pounds") if c not in (x, y)])
    return mc(f"{t}. What happens in the market for currencies?", f(x, y), [f(y, x), f"The demand for {y} and for {x} decrease", f"The supply of {x} and the demand for {y} increase, and then both fall back" if False else f"The supply of {x} and the supply of {y} decrease", f(o, x)], f"Buyers have to pay in {x}, and they get them in exchange for {y}. One side of a currency trade is demand, and the other side is supply.", key=f"a63o{i}")
deck5("a63_deck", 2, """
Who demands the currency of a country in the foreign exchange market? | People abroad who want its goods, services, or assets | People at home who want foreign goods ;; Its own government when it pays pensions ;; Tourists who leave the country ;; Firms at home that build plants abroad | To buy something in a country you usually need its currency.
Why do higher real interest rates make a currency stronger? | Savers from abroad want assets of this country and need its currency | Loans become cheaper ;; Exports become cheaper ;; The government prints less money ;; People at home buy more foreign goods | The demand for the currency increases, and its supply decreases, because savings stay at home.
Expansionary monetary policy lowers interest rates. What is its effect through the currency market? | The currency depreciates, and net exports rise | The currency appreciates, and net exports fall ;; The currency appreciates, and net exports rise ;; The currency depreciates, and net exports fall ;; Nothing changes, because money is neutral in the short run | This makes the effect on aggregate demand even stronger.
A budget deficit raises real interest rates. How can it lower exports? | Capital flows in, the currency appreciates, and goods become more expensive abroad | Capital flows out, and the currency depreciates ;; The government forbids exports ;; Foreigners become poorer ;; Firms at home pay lower wages | This is the crowding out of net exports.
What does a central bank do to keep its currency from losing value? | It buys its own currency with foreign reserves | It sells its own currency ;; It lowers its interest rates ;; It prints more banknotes ;; It asks people to import more | Buying raises the demand for the currency. Higher interest rates would work as well.
Arland puts a quota on goods from Belmont. What happens to the currency of Arland at first? | Its supply falls, so it appreciates | Its supply rises, so it depreciates ;; Its demand falls, so it depreciates ;; Its demand and supply do not change ;; It is no longer used | People of Arland buy fewer foreign goods and offer less of their currency in exchange.
What does a tariff on imports do in the country that sets it? | It raises the price at home and lowers the quantity of imports | It lowers the price at home ;; It raises the quantity of imports ;; It lowers the output of local producers ;; It makes all families better off | Producers at home gain, buyers lose more than that, and total surplus falls.
""")
facts5("a63_facts", 1, "the foreign exchange market", """
+ Higher real interest rates attract capital from abroad
+ When people at home want more foreign goods, they supply more of their own currency
+ A rise of demand for a currency makes it appreciate
+ Foreign tourists raise the demand for the currency of the country that they visit
+ A capital outflow makes a currency depreciate
+ A stronger currency lowers net exports
+ The demand for one currency is at the same time a supply of another
- More imports raise the demand for the currency of the importing country
- Lower real interest rates make a currency appreciate
- A capital inflow makes the currency of the country depreciate
- Foreigners who buy local bonds supply the local currency to get foreign currency
- A rise of the supply of a currency makes it appreciate
- Exchange rates do not depend on interest rates
- Tourists who leave a country raise the demand for its currency
""")
