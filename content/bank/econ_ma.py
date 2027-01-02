"""AP Macroeconomics, part 1: indicators and the business cycle, national income and the price level."""
from .econ import *

def ups(z): return "increases" if z > 0 else "decreases"

# ======== GDP ========
@tpl("a21_sum", 1)
def _(R):
    C, I, G, X, M = R.randrange(300, 900, 20), R.randrange(60, 300, 20), R.randrange(80, 300, 20), R.randrange(40, 200, 10), R.randrange(40, 200, 10); T_ = R.randrange(30, 120, 10); W_ = R.randrange(20, 90, 10)
    rows = [("consumer spending", C), ("gross private investment", I), ("government purchases of goods and services", G), ("exports", X), ("imports", M), ("transfer payments to families", T_), ("purchases of shares and bonds", W_)]; R.shuffle(rows); v = C + I + G + X - M
    if X == M: return None
    return num(R, f"The table shows data for one year, in billions of dollars.\n\n{table(['item', 'amount'], rows)}\n\nWhat is the gross domestic product?", v, [v + T_, v + 2 * M, v + M, v + W_, v - X + M, v + T_ + W_], f"GDP = C + I + G + (X − M) = {C} + {I} + {G} + ({X} − {M}) = {bn(v)}. Transfer payments and purchases of shares and bonds are not payments for new goods and services.", bn)
@tpl("a21_find", 2)
def _(R):
    C, I, G, X, M = R.randrange(300, 900, 20), R.randrange(60, 300, 20), R.randrange(80, 300, 20), R.randrange(40, 200, 10), R.randrange(40, 200, 10); v = C + I + G + X - M; w = R.choice([("consumer spending", C), ("gross private investment", I), ("government purchases", G), ("net exports", X - M)])
    if X == M: return None
    d = [("Consumer spending", C), ("Gross private investment", I), ("Government purchases", G), ("Exports", X), ("Imports", M)]; s = " ".join(f"{a} {'are' if a[-1] == 's' else 'is'} {bn(b)}." for a, b in d if a.lower() != w[0] and not (w[0] == "net exports" and a in ("Exports", "Imports")))
    return num(R, f"The GDP of a country is {bn(v)}. {s} How large {'are' if w[0][-1] == 's' else 'is'} {w[0]}?", w[1], [w[1] + 2 * M if w[0] != "net exports" else M - X, w[1] + M, v - w[1], w[1] + 20, w[1] - 20, w[1] + X], f"GDP = C + I + G + (X − M), so {w[0]} = {bn(w[1])}.", bn, neg=True)
sets5("a21_sets", 1, """
consumption : a family pays for a haircut ; a student buys a new textbook ; a person pays rent for an apartment ; a tourist at home pays for a train ride ; a family pays a doctor
investment : a bakery buys a new oven ; a family buys a newly built house ; a shoe factory puts unsold new shoes into its storehouse ; a firm builds a new office ; an airline buys a new plane made at home
government purchases : a city pays for a new bridge ; the state pays the salary of a teacher in a public school ; the army buys new trucks made at home ; a town hires a firm to clean its streets
exports : a firm sells cheese to a shop abroad ; a foreign student pays for a course at a local university ; a local film company sells a new movie to a foreign channel ; a foreign airline has its planes repaired by a local firm
what is **not** counted in this year's GDP : a retired person receives a pension from the state ; a person sells a ten-year-old car to a neighbor ; a family buys shares of a company ; a parent cleans the house without pay ; a furniture maker buys wood that will become part of new chairs sold this year
""", "Which of these belongs to {}?", "Which of these does **not** belong to {}?", "To which part of spending does this belong: {}?")
@tpl("a21_real", 2)
def _(R):
    (x, y) = R.choice([("bread", "milk"), ("coffee", "shirts"), ("rice", "phones"), ("cars", "apples"), ("bikes", "books")]); p = [R.randint(2, 12), R.randint(2, 20)]; q = [R.randrange(20, 120, 10), R.randrange(20, 120, 10)]; p2 = [z + R.randint(1, 4) for z in p]; q2 = [z + R.randrange(0, 50, 10) for z in q]; w = R.choice(["real", "nominal", "growth", "defl"])
    nom2, real2, n1 = sum(a * b for a, b in zip(p2, q2)), sum(a * b for a, b in zip(p, q2)), sum(a * b for a, b in zip(p, q)); mix = sum(a * b for a, b in zip(p2, q)); s = f"A country makes only two goods. Year 1 is the base year.\n\n{table(['year', f'price of {x}', f'quantity of {x}', f'price of {y}', f'quantity of {y}'], [(1, usd(p[0]), q[0], usd(p[1]), q[1]), (2, usd(p2[0]), q2[0], usd(p2[1]), q2[1])])}\n\n"
    if real2 == n1: return None
    if w == "real": return num(R, s + "What is real GDP in year 2?", real2, [nom2, n1, mix, nom2 - n1, real2 - n1], f"Take the quantities of year 2 and the prices of the base year: {q2[0]} × {p[0]} + {q2[1]} × {p[1]} = {usd(real2)}.", usd)
    if w == "nominal": return num(R, s + "What is nominal GDP in year 2?", nom2, [real2, n1, mix, nom2 - n1, sum(p2) * sum(q2)], f"Take the quantities and the prices of year 2: {q2[0]} × {p2[0]} + {q2[1]} × {p2[1]} = {usd(nom2)}.", usd)
    if w == "growth": g = F(100 * (real2 - n1), n1); return num(R, s + "By how many percent did real GDP grow from year 1 to year 2?", g, [F(100 * (nom2 - n1), n1) if nice(F(100 * (nom2 - n1), n1), 10) else None, 100 * F(nom2 - real2, real2) if nice(100 * F(nom2 - real2, real2), 10) else None, g / 2, g + 10, g * 2], f"Real GDP is {usd(n1)} in year 1 and {usd(real2)} in year 2 (both at the prices of year 1). The growth is {real2 - n1} : {n1} = {pct(g)}.", pct) if nice(g, 10) else None
    g = F(100 * nom2, real2); return num(R, s + "What is the GDP deflator in year 2?", g, [F(100 * real2, nom2) if nice(F(100 * real2, nom2), 10) else None, 100, F(100 * nom2, n1) if nice(F(100 * nom2, n1), 10) else None, g - 100, g + 10], f"The deflator is nominal GDP : real GDP × 100 = {nom2} : {real2} × 100 = {dec(g)}.") if nice(g, 10) else None
@tpl("a21_defl", 1)
def _(R):
    d = R.choice([80, 90, 105, 110, 120, 125, 130, 140, 150, 160, 200]); r = R.randrange(100, 2000, 20); n = F(r * d, 100); w = R.choice(["n", "r", "d"])
    if n.denominator > 1: return None
    if w == "r": return num(R, f"Nominal GDP is {bn(n)}, and the GDP deflator is {d}. What is real GDP?", r, [n * d / 100, n, n - d, n / 2, n * 100 / r if nice(n * 100 / r) else None], f"Real GDP = nominal GDP : deflator × 100 = {dec(n)} : {d} × 100 = {bn(r)}.", bn)
    if w == "n": return num(R, f"Real GDP is {bn(r)}, and the GDP deflator is {d}. What is nominal GDP?", n, [r, F(r * 100, d) if nice(F(r * 100, d)) else None, r + d, n + r, n * 2], f"Nominal GDP = real GDP × deflator : 100 = {r} × {d} : 100 = {bn(n)}.", bn)
    return num(R, f"Nominal GDP is {bn(n)}, and real GDP is {bn(r)}. What is the GDP deflator?", d, [F(r * 100) / n if nice(F(r * 100) / n) else None, n - r if n > r else r - n, 100, d + 10, d - 10, 200 - d if d < 200 else None], f"Deflator = nominal GDP : real GDP × 100 = {dec(n)} : {r} × 100 = {d}.")
@tpl("a21_value", 2)
def _(R):
    ch = R.choice([("A farmer sells wheat to a mill", "the mill sells flour to a bakery", "the bakery sells bread to families"), ("A forest firm sells logs to a sawmill", "the sawmill sells boards to a carpenter", "the carpenter sells tables to families"), ("A farm sells wool to a spinner", "the spinner sells yarn to a knitter", "the knitter sells sweaters to families"), ("A mine sells ore to a steel plant", "the plant sells steel to a factory", "the factory sells bicycles to families")]); a, b, c = sorted(R.sample(range(100, 1500, 50), 3)); w = R.choice(["gdp", "va", "va3"]); s = f"{ch[0]} for {usd(a)}. Then {ch[1]} for {usd(b)}, and {ch[2]} for {usd(c)}. "
    if w == "gdp": return num(R, s + "How much do these sales add to GDP?", c, [a + b + c, b + c, a + b, c - a, c - b], f"Only the final good is counted: {usd(c)}. The same sum is the value added at the three steps: {a} + {b - a} + {c - b}.", usd)
    v, k, t = (b - a, "second", f"{b} − {a}") if w == "va" else (c - b, "third", f"{c} − {b}"); return num(R, s + f"What value is added by the **{k}** seller?", v, [b if w == "va" else c, a, c - a, a + b, c], f"Value added is the value of sales minus the materials that were bought: {t} = {usd(v)}.", usd)
@tpl("a21_cap", 2)
def _(R):
    p1, g1 = R.choice([10, 20, 25, 40, 50]), R.choice([10, 12, 15, 20, 24, 30]); dp, c2 = R.choice([0, 10, 20, 25]), R.choice([-2, -1, 1, 2, 3, 4, 6]); p2 = F(p1 * (100 + dp), 100); n2 = g1 + c2
    if p2.denominator > 1 or n2 <= 0: return None
    G1, G2 = p1 * g1, p2 * n2; L_ = R.choice(LANDS); ask = R.random() < .5; z = F(100 * c2, g1)
    if ask: return num(R, f"The real GDP of {L_} is {bn(G2)}, and {dec(p2)} million people live there. What is real GDP per person?", n2 * 1000, [G2 * p2, n2 * 100, g1 * 1000, (n2 + 1) * 1000, n2 * 2000], f"{dec(G2)} billion : {dec(p2)} million = {dec(n2)} thousand dollars.", usd)
    i = 0 if z > 0 else 1; A = ["It rose", "It fell", "It did not change", "It cannot be found without the price level", "It cannot be found without the number of workers"]
    return mc(f"In {L_} real GDP changed from {bn(G1)} to {bn(G2)}, and the population changed from {p1} million to {dec(p2)} million. What happened to real GDP per person?".replace(f"and the population changed from {p1} million to {p1} million", f"and the population stayed at {p1} million"), A[i], [x for j, x in enumerate(A) if j != i], f"It was {G1} : {p1} = {g1} thousand dollars, and it became {dec(G2)} : {dec(p2)} = {n2} thousand dollars. Real GDP has the price level removed already.")
deck5("a21_deck", 2, """
Why are materials that a firm buys from another firm not added to GDP separately? | Their value is already in the price of the final good | They have no value ;; They are always imported ;; They belong to government purchases ;; They are paid for by families | To add both would count the same value twice.
Why is real GDP better than nominal GDP for comparing output over the years? | It leaves out changes in prices | It includes used goods ;; It counts work at home ;; It is always larger ;; It includes imports | Nominal GDP can grow only because prices grow.
A country's nominal GDP rose by 6%, and its price level rose by 6%. What happened to real GDP? | It stayed about the same | It rose by about 12% ;; It rose by about 6% ;; It fell by about 6% ;; It fell by about 12% | The whole growth came from higher prices.
In the circular flow model, what do households give to firms in the factor market? | Labor and other resources | Goods and services ;; Taxes ;; Transfer payments ;; Exports | Firms pay wages, rent, interest, and profit for them, and households spend this income on goods.
Why does total income in an economy equal total spending? | Every dollar that someone spends is income for someone else | The government makes them equal by taxes ;; People spend all they earn ;; Prices do not change ;; Exports are equal to imports | This is why GDP can be measured by spending or by income.
Which of these would raise measured GDP although people do not become better off? | Families that used to cook at home begin to pay each other for the same meals | A family grows more vegetables in its garden for itself ;; Parents spend more time with their children ;; Air becomes cleaner at no cost ;; A person sells an old bicycle to a friend | Work at home is not counted, but paid work is.
A firm made more cars this year than it sold. How does GDP treat the unsold new cars? | As investment in inventories | As consumption ;; As exports ;; They are not counted until they are sold ;; As government purchases | GDP counts what was produced in the year.
Which of these is a limit of GDP as a measure of well-being? | It does not show how income is shared | It counts only goods and no services ;; It falls when people earn more ;; It does not include government purchases ;; It cannot be compared with last year | Leisure, unpaid work, the environment, and inequality stay outside of GDP.
A company from Belmont has a factory in Corvia. To which GDP does the output of this factory belong? | To the GDP of Corvia, because it is made there | To the GDP of Belmont, because the owner is from there ;; Half to each country ;; To neither ;; To the GDP of the country where the goods are sold | “Domestic” means inside the borders, whoever owns the factory.
""")
facts5("a21_facts", 1, "gross domestic product", """
+ GDP is the market value of final goods and services produced in a country in a year
+ Imports are subtracted, because they are included in consumption, investment, and government purchases
+ A newly built house is counted as investment
+ Transfer payments are not a part of GDP
+ Real GDP uses the prices of the base year
+ In the base year nominal GDP is equal to real GDP
+ The sale of a used car does not add the value of the car to GDP
- GDP includes the value of all goods sold, new and used
- Shares of stock are counted as investment in GDP
- Nominal GDP is corrected for inflation
- Pensions paid by the state are government purchases
- GDP includes the value of unpaid work at home
- Exports are subtracted from GDP
- GDP counts both the flour in a bakery and the bread made of it
""")

# ======== Unemployment ========
def people(R):
    u = R.choice([4, 5, 6, 8, 10, 12]); lf = R.choice([50, 75, 100, 125, 150, 200]); U = F(lf * u, 100); E = lf - U; p = R.choice([50, 60, 62, 64, 75, 80]); A = F(lf * 100, p); return (u, lf, U, E, p, A) if all(x.denominator == 1 for x in (U, E, A)) else None
@tpl("a22_rate", 1)
def _(R):
    d = people(R)
    if not d: return None
    u, lf, U, E, p, A = d; L_ = R.choice(LANDS); w = R.choice(["u", "p", "u"]); s = f"In {L_} {dec(A)} million people are old enough to work. Of them {dec(E)} million have a job, and {dec(U)} million have no job and are looking for one. "
    if w == "u": return num(R, s + "What is the unemployment rate?", u, [100 * U / A if nice(100 * U / A, 10) else None, 100 * U / E if nice(100 * U / E, 10) else None, 100 * (A - E) / A if nice(100 * (A - E) / A, 10) else None, 100 - p, u + 2], f"The labor force is {dec(E)} + {dec(U)} = {lf} million. The rate is {dec(U)} : {lf} = {u}%. Those who do not look for a job are not in the labor force.", pct)
    return num(R, s + "What is the labor force participation rate?", p, [100 * E / A if nice(100 * E / A, 10) else None, 100 - u, 100 - p, u, p + 5], f"The labor force is {dec(E)} + {dec(U)} = {lf} million, and {lf} : {dec(A)} = {p}%.", pct)
@tpl("a22_find", 2)
def _(R):
    d = people(R)
    if not d: return None
    u, lf, U, E, p, A = d; L_ = R.choice(LANDS); w = R.choice(["E", "U", "out"]); M = lambda v: dec(v) + " million"
    if w == "out": return num(R, f"In {L_} {M(A)} people are old enough to work. The labor force participation rate is {p}%. How many of these people are **not** in the labor force?", A - lf, [lf, U, E, A - E, A - lf + U], f"The labor force is {p}% of {dec(A)} million, which is {lf} million. The others, {M(A - lf)}, neither work nor look for a job.", M)
    return num(R, f"The labor force of {L_} is {lf} million people, and the unemployment rate is {u}%. How many people have {'a job' if w == 'E' else 'no job'}{' and are looking for one' if w == 'U' else ''}?", E if w == "E" else U, [U if w == "E" else E, lf, E - U if w == "E" else 2 * U, lf + U, E + 1 if w == "E" else U + 1], f"{u}% of {lf} million is {M(U)}. " + (f"The others, {M(E)}, have a job." if w == "E" else "These are the unemployed."), M)
UT = [("Frictional", "a programmer has quit a job and is choosing between offers"), ("Frictional", "a graduate has just begun to look for a first job"), ("Frictional", "a nurse has moved to another city and is looking for work there"), ("Frictional", "a cook left a cafe last week to find a better one"), ("Frictional", "a parent comes back to the labor force and is comparing jobs"),
      ("Structural", "a cashier lost the job because machines now take the payments"), ("Structural", "a miner cannot find work after coal was replaced by wind power, and other jobs need new skills"), ("Structural", "a typist has no work, because everybody types on a computer now"), ("Structural", "a worker of a closed textile mill lacks the skills for the jobs that are offered"), ("Structural", "workers of a factory lose their jobs for good because robots do their work"),
      ("Cyclical", "a car factory lets workers go because people buy fewer cars in a recession"), ("Cyclical", "a hotel fires waiters as spending in the whole economy falls"), ("Cyclical", "a builder has no work because a slump stopped most construction"), ("Cyclical", "a shop closes because total demand in the country has collapsed"), ("Cyclical", "a travel agency lets people go during a deep recession"),
      ("This person is not counted as unemployed", "a student studies full time and does not look for a job"), ("This person is not counted as unemployed", "an engineer without a job gave up looking a year ago"), ("This person is not counted as unemployed", "a musician works 10 hours a week and would like to work more"), ("This person is not counted as unemployed", "a retired teacher enjoys gardening")]
@tpl("a22_type", 1)
def _(R):
    i = R.randrange(len(UT)); k, t = UT[i]; A = ["Frictional", "Structural", "Cyclical", "This person is not counted as unemployed", "Natural, because it can never be changed"]; y = {"Frictional": "It takes time to find the right job, even in good times.", "Structural": "The skills of the worker do not fit the jobs that exist.", "Cyclical": "It comes from a fall of spending in a recession.", A[3]: "To be counted, a person has to be without any job and to be looking for one."}[k]
    return mc(f"Which type of unemployment is this: {t}?", k, [x for x in A if x != k], y, key=f"a22t{i}")
@tpl("a22_move", 2)
def _(R):
    E = [("Many unemployed people lose hope and stop looking for a job", (-1, -1), "They leave the labor force, so both the number of unemployed and the labor force get smaller by the same number."), ("Many students who did not look for work start looking, and have not found a job yet", (1, 1), "They enter the labor force as unemployed."), ("Many unemployed people find jobs", (-1, 0), "They stay in the labor force but move from the unemployed to the employed."), ("Many workers lose their jobs and begin to look for new ones at once", (1, 0), "They stay in the labor force but move from the employed to the unemployed."), ("Many retired people return to work, and all of them find a job at once", (-1, 1), "The labor force grows, and the number of unemployed stays the same, so their share becomes smaller."), ("Many people with jobs retire", (1, -1), "The labor force shrinks, and the number of unemployed stays the same, so their share becomes larger.")]
    t, c, y = R.choice(E); L_ = R.choice(LANDS); return move(R, f"In {L_} {t[0].lower() + t[1:]}. What happens there to the unemployment rate and to the labor force participation rate?", ["the unemployment rate", "the participation rate"], c, y, key="a22m" + t)
@tpl("a22_nat", 2)
def _(R):
    f, s, c = R.randint(1, 4), R.randint(1, 4), R.choice([0, 1, 2, 3, 4, 5]); w = R.choice(["nat", "act", "cyc", "cyc2"]); L_ = R.choice(LANDS)
    if w == "nat": return num(R, f"In {L_} frictional unemployment is {f}%, structural unemployment is {s}%, and cyclical unemployment is {c}%. What is the natural rate of unemployment?", f + s, [f + s + c, c, f, s, f + c, s + c], f"The natural rate is frictional plus structural unemployment: {f} + {s} = {f + s}%.", pct)
    if w == "act": return num(R, f"In {L_} frictional unemployment is {f}%, structural unemployment is {s}%, and cyclical unemployment is {c}%. What is the actual unemployment rate?", f + s + c, [f + s, c, f + c, s + c, f + s - c if f + s > c else None], f"All three types together: {f} + {s} + {c} = {f + s + c}%.", pct)
    u = f + s + (c if w == "cyc" else -R.randint(0, 2)); d = u - f - s; A = ["It is in a recession: there is cyclical unemployment", "It works at full employment: there is no cyclical unemployment", "It produces more than its potential output", "It has no frictional unemployment", "Its structural unemployment is zero"]; i = 0 if d > 0 else 1 if d == 0 else 2
    return mc(f"The natural rate of unemployment in {L_} is {f + s}%, and the actual rate is {u}%. What can be said about its economy?", A[i], [x for j, x in enumerate(A) if j != i], f"The difference between the actual and the natural rate is {dec(d)} percentage point{'' if abs(d) == 1 else 's'}. At full employment the two are equal.")
@tpl("a22_table", 2)
def _(R):
    E1, U1, N1 = R.randrange(80, 200, 5), R.randrange(4, 20), R.randrange(40, 120, 5); E2, U2, N2 = E1 + R.choice([-10, -5, 0, 5, 10]), U1 + R.choice([-3, -2, 2, 3]), N1 + R.choice([-5, 0, 5]); r1, r2 = F(100 * U1, E1 + U1), F(100 * U2, E2 + U2); p1, p2 = F(E1 + U1, E1 + U1 + N1), F(E2 + U2, E2 + U2 + N2)
    if U2 < 2 or r1 == r2 or abs(p1 - p2) < F(1, 200): return None
    return move(R, f"The table shows the adult population of {R.choice(LANDS)}, in millions.\n\n{table(['', 'year 1', 'year 2'], [('have a job', E1, E2), ('have no job and look for one', U1, U2), ('have no job and do not look for one', N1, N2)])}\n\nWhat happened from year 1 to year 2?", ["the unemployment rate", "the participation rate"], (1 if r2 > r1 else -1, 1 if p2 > p1 else -1), f"The unemployment rate went from {U1} : {E1 + U1} ≈ {dec(round(r1, 1))}% to {U2} : {E2 + U2} ≈ {dec(round(r2, 1))}%. The participation rate went from {E1 + U1} : {E1 + U1 + N1} ≈ {dec(round(p1 * 100, 1))}% to {E2 + U2} : {E2 + U2 + N2} ≈ {dec(round(p2 * 100, 1))}%.")
deck5("a22_deck", 2, """
Who belongs to the labor force? | People who have a job and people who are looking for one | All people of a country ;; Only people who have a job ;; All adults ;; Only people who work full time | Students, retired people, and those who gave up looking are outside of it if they do not work.
Why can the official unemployment rate show too little? | It leaves out people who have given up looking for a job | It counts students as unemployed ;; It counts retired people as unemployed ;; It includes frictional unemployment ;; It counts people with two jobs twice as unemployed | Discouraged workers are not in the labor force, and part-time workers who want more hours are counted as employed.
What is true at full employment? | Cyclical unemployment is zero | Unemployment is zero ;; Everybody has a full-time job ;; Frictional unemployment is zero ;; Structural unemployment is zero | There are always people between jobs and people whose skills do not fit.
Which policy lowers structural unemployment? | Courses that teach workers new skills | A cut of government spending ;; A higher interest rate ;; A rule that forbids people to change jobs ;; Lower exports | Structural unemployment comes from a gap between the skills of workers and the needs of firms.
Which change lowers frictional unemployment? | A website that brings workers and employers together faster | Higher payments to the unemployed for a longer time ;; A recession ;; New machines that replace workers ;; A lower demand for goods | It shortens the time that people need to find a fitting job.
Why is some frictional unemployment useful? | People find jobs that fit them better | It lowers the labor force to zero ;; It raises prices ;; It shows that the economy is in a recession ;; It means that wages are equal for all | A short search leads to a better match, and then productivity is higher.
The unemployment rate falls, and the number of people with a job falls as well. How is this possible? | Many unemployed people stopped looking for work | Many unemployed people found jobs ;; The population grew, and everybody found a job ;; The participation rate rose ;; Cyclical unemployment rose | Those who stop looking leave the labor force, so the rate can fall without new jobs.
A person works five hours a week in a cafe and is looking for a full-time job. How is this person counted? | As employed | As unemployed ;; As half unemployed ;; As not in the labor force ;; As structurally unemployed | Any paid work makes a person employed in the official data.
""")
facts5("a22_facts", 1, "unemployment", """
+ The unemployment rate is the share of the labor force that has no job and looks for one
+ People who do not look for work are not in the labor force
+ The natural rate is the sum of frictional and structural unemployment
+ Cyclical unemployment rises in a recession
+ The natural rate of unemployment is greater than zero
+ Structural unemployment can come from new technology
+ A part-time worker is counted as employed
- The unemployment rate is the share of all adults without a job
- Full employment means that the unemployment rate is zero
- Discouraged workers are counted as unemployed
- Frictional unemployment appears only in a recession
- Cyclical unemployment is a part of the natural rate
- A full-time student who does not look for a job is unemployed
- The labor force consists only of people who have a job
""")

# ======== Inflation ========
@tpl("a23_cpi", 1)
def _(R):
    b = R.choice([200, 250, 400, 500, 800, 1000]); k = R.choice([90, 95, 105, 108, 110, 112, 115, 120, 125, 130, 140, 150]); c = F(b * k, 100)
    return num(R, f"A fixed basket of goods cost {usd(b)} in the base year and costs {usd(c)} now. What is the consumer price index now?", k, [F(100 * b) / c if nice(F(100 * b) / c, 10) else None, abs(c - b), 100, abs(k - 100), k + 10], f"CPI = {dec(c)} : {b} × 100 = {k}.")
@tpl("a23_rate", 1)
def _(R):
    a = R.choice([100, 110, 120, 125, 140, 150, 160, 180, 200, 220, 240, 250]); g = R.choice([-5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25]); b = F(a * (100 + g), 100)
    if not nice(b, 10) or a == 100 and R.random() < .6: return None
    return num(R, f"The consumer price index changes from {a} to {dec(b)} in a year. What is the rate of inflation?", g, [b - a if b - a != g else b - 100, b - 100, F(100 * (b - a), b) if nice(F(100 * (b - a), b), 10) else None, b - a + 5, 2 * g, -g], f"({dec(b)} − {a}) : {a} = {pct(g)}." + (" The price level falls: this is deflation." if g < 0 else " Divide by the old index and not by 100."), pct, neg=g < 0)
@tpl("a23_basket", 2)
def _(R):
    gs = R.choice([("loaves of bread", "liters of milk", "bus tickets"), ("meals", "shirts", "books"), ("kilograms of rice", "haircuts", "concert tickets")]); n = [R.randint(1, 10) for _i in range(3)]; p = [R.randint(1, 12) for _i in range(3)]; p2 = [z + R.randint(0, 3) for z in p]; c1, c2 = sum(a * b for a, b in zip(n, p)), sum(a * b for a, b in zip(n, p2)); v = F(100 * c2, c1)
    if not nice(v, 10) or c1 == c2: return None
    w = F(100 * sum(p2), sum(p)); return num(R, f"A typical family buys the same basket every month. Year 1 is the base year.\n\n{table(['good', 'quantity', 'price in year 1', 'price in year 2'], [(g, a, usd(b), usd(c)) for g, a, b, c in zip(gs, n, p, p2)])}\n\nWhat is the consumer price index in year 2?", v, [w if nice(w, 10) else None, v - 100, 100 + c2 - c1, c2, F(100 * c1, c2) if nice(F(100 * c1, c2), 10) else None], f"The basket costs {usd(c1)} in year 1 and {usd(c2)} in year 2. {c2} : {c1} × 100 = {dec(v)}. The prices have to be weighted by the quantities.")
@tpl("a23_real", 2)
def _(R):
    i = R.choice([2, 3, 4, 5, 6, 8, 10]); w = R.choice([0, 1, 2, 3, 4, 5, 6, 8, 10, 12]); n = R.choice(NAMES); A = ["rose", "fell", "did not change"]; z = 0 if w > i else 1 if w < i else 2
    d = abs(w - i); o = lambda a, v: f"It {a} by about {v}%" if a != "did not change" else "It did not change"; r = o(A[z], d)
    wr = [o(A[1 - z] if z < 2 else "rose", d if z < 2 else i), o("rose", w + i), o("rose", w) if w else o("fell", 2 * i), "It did not change" if z < 2 else o("fell", i), o("fell", w + i), o("fell", i + 1)]; wr = [x for x in dict.fromkeys(wr) if x != r][:4]
    return mc(f"The wage of {n} {'did not change' if w == 0 else f'rose by {w}%'} last year, and the price level rose by {i}%. What happened to the real wage of {n}?", r, wr, f"The change of the real wage is about the change of the nominal wage minus inflation: {w}% − {i}% = {pct(w - i)}.")
@tpl("a23_fisher", 1)
def _(R):
    r, p = R.randint(1, 6), R.randint(1, 9); n = r + p; w = R.choice(["r", "n", "act", "p"]); a = R.randint(0, 11); b = R.choice(["A bank", "A credit union", "A fund"])
    if w == "n": return num(R, f"{b} wants a real return of {r}% and expects inflation of {p}%. Which nominal interest rate should it set?", n, [r, p, abs(r - p), r * p, n + 1], f"Nominal rate = real rate + expected inflation = {r} + {p} = {n}%.", pct)
    if w == "r": return num(R, f"The nominal interest rate is {n}%, and expected inflation is {p}%. What is the expected real interest rate?", r, [n, p, n + p, p - r if p > r else None, r + 1], f"Real rate = nominal rate − inflation = {n} − {p} = {r}%.", pct)
    if w == "p": return num(R, f"The nominal interest rate is {n}%, and the real interest rate is {r}%. Which rate of inflation do lenders expect?", p, [n, r, n + r, p + 1, n * r], f"Expected inflation = nominal rate − real rate = {n} − {r} = {p}%.", pct)
    if a == p: return None
    return num(R, f"{b} gives a loan at a fixed nominal rate of {n}% and expects inflation of {p}%. In fact inflation is {a}%. What is the actual real interest rate?", n - a, [r, n + a, a, n, p - a, a - p], f"Actual real rate = {n} − {a} = {pct(n - a)}. It is {'lower' if a > p else 'higher'} than the expected {r}%, so the {'borrower' if a > p else 'lender'} gains.", pct, neg=True)
WHO = [("a family that pays back a loan with a fixed interest rate", 1), ("a government with a large debt at fixed rates", 1), ("a firm that borrowed at a fixed rate last year", 1), ("a student with a loan at a fixed rate", 1), ("a bank that gave many loans at a fixed rate", -1), ("a retired person with a fixed pension", -1), ("a person who keeps savings in cash", -1), ("a worker whose wage is fixed by a contract for three years", -1), ("an owner of bonds with a fixed interest rate", -1), ("a landlord who rents out an apartment at a fixed rent for five years", -1), ("a tenant with a fixed rent for five years", 1)]
@tpl("a23_who", 2)
def _(R):
    g, l = [x for x, z in WHO if z > 0], [x for x, z in WHO if z < 0]; up1 = R.random() < .6; win = R.random() < .5; A, B = (g, l) if win == up1 else (l, g)
    return mc(f"Inflation turns out to be much {'higher' if up1 else 'lower'} than everybody expected. Who {'gains' if win else 'loses'}?", up(R.choice(A)), [up(x) for x in R.sample(B, 4)], f"With unexpectedly {'high' if up1 else 'low'} inflation fixed payments are worth {'less' if up1 else 'more'} than planned. This helps those who {'pay' if up1 else 'receive'} them and hurts those who {'receive' if up1 else 'pay'} them.")
@tpl("a23_conv", 2)
def _(R):
    c1, k = R.choice([40, 50, 60, 80, 100, 120, 125]), R.choice([F(5, 4), F(3, 2), 2, F(5, 2), 3, 4, F(6, 5)]); c2 = c1 * k; w1 = R.choice([6, 8, 10, 12, 16, 20, 24, 30]); e = w1 * k; w2 = e + R.choice([-4, -2, -1, 1, 2, 4, 6]); y1, y2 = R.choice([(1990, 2020), (1995, 2025), (2000, 2020), (1985, 2015), (2005, 2025)])
    if c2.denominator > 1 or e.denominator > 1 or w2 <= 0: return None
    if R.random() < .55: return num(R, f"In {y1} a wage was {usd(w1)} an hour, and the consumer price index was {c1}. In {y2} the index was {dec(c2)}. Which wage in {y2} would buy as much?", e, [w1 + (c2 - c1) if c2 - c1 < 100 else w1 + 10, w1, w1 / k if nice(w1 / k) else None, e + 2, w1 * 2 if k != 2 else w1 * 3], f"{w1} × {dec(c2)} : {c1} = {usd(e)}.", usd)
    A = ["It rose", "It fell", "It did not change", "It cannot be found without the population", "It cannot be found without real GDP"]; i = 0 if w2 > e else 1
    return mc(f"An hourly wage was {usd(w1)} in {y1} and {usd(w2)} in {y2}. The consumer price index rose from {c1} to {dec(c2)}. What happened to the real wage?", A[i], [x for j, x in enumerate(A) if j != i], f"Prices became {dec(k)} times as high, so {usd(e)} would be needed to keep the same purchasing power. The new wage is {'higher' if i == 0 else 'lower'}.")
deck5("a23_deck", 2, """
Why does the consumer price index tend to overstate the rise in the cost of living? | People switch to goods that have become cheaper, but the basket stays the same | It leaves out all services ;; It counts the prices of machines for factories ;; It uses prices of the base year only ;; It includes exports | Substitution, new goods, and better quality are not fully seen in a fixed basket.
What is disinflation? | Prices still rise, but more slowly than before | Prices fall ;; Prices rise faster than before ;; Prices do not change at all ;; Prices of imports rise | With deflation the price level itself falls. With disinflation only the rate becomes lower.
What are menu costs? | The costs of changing prices | The costs of eating in restaurants ;; The costs of a longer way to the shop ;; The taxes on food ;; The costs of keeping money in a bank | With high inflation price lists, labels, and programs have to be changed often.
Why can expected deflation harm an economy? | People put off purchases, because they wait for lower prices | People buy everything at once ;; Debts become easier to pay ;; The labor force grows too fast ;; Exports become more expensive | Lower spending reduces output. Besides, old debts become heavier in real terms.
What makes the GDP deflator different from the consumer price index? | The deflator covers all goods produced at home, and not only what families buy | The deflator includes imported goods, and the index does not ;; The deflator uses a fixed basket ;; The index includes the prices of machines ;; The two are always equal | Imported consumer goods are in the index but not in the deflator.
Everybody expects inflation correctly, and all contracts take it into account. What costs of inflation remain? | Costs of changing prices and of holding less cash | Losses of all lenders ;; Losses of all workers ;; A fall of real wages by the rate of inflation ;; A gain of all borrowers | Redistribution between borrowers and lenders comes only from unexpected inflation.
The nominal interest rate is 5%, and inflation is 7%. What is true for a person who keeps money in the bank? | The purchasing power of the savings falls | The purchasing power of the savings grows by 12% ;; The savings fall in dollars ;; The real interest rate is 2% ;; The real interest rate is 12% | The real rate is 5% − 7% = −2%.
What does a consumer price index of 130 mean? | Prices are 30% higher than in the base year | Prices are 130% higher than in the base year ;; Inflation this year is 30% ;; Inflation this year is 130% ;; A basket costs 130 dollars | The index compares with the base year, in which it is 100.
""")
facts5("a23_facts", 1, "inflation and price indexes", """
+ The real interest rate is about the nominal rate minus inflation
+ Unexpected inflation helps those who pay back loans at a fixed rate
+ The consumer price index is 100 in the base year
+ With deflation the price level falls
+ If the nominal wage grows more slowly than prices, the real wage falls
+ The consumer price index uses a fixed basket of goods
+ Inflation lowers the purchasing power of money
- Disinflation means that the price level falls
- Unexpected inflation helps banks that gave loans at a fixed rate
- The real interest rate is the nominal rate plus inflation
- If the index rises from 150 to 160, inflation is 10%
- Inflation means that all prices rise by the same percentage
- People with fixed incomes gain from inflation
- The consumer price index measures the prices of everything that is produced in a country
""")

# ======== Business cycles ========
def cycle():
    """Real GDP that swings around a rising trend."""
    f = lambda x: 4 + .55 * x + 1.7 * math.sin(x * math.pi / 4 - .6); return f, [(i / 5, round(f(i / 5), 2)) for i in range(0, 61)]
@tpl("a24_graph", 1)
def _(R):
    f, pts = cycle(); xs = [i / 50 for i in range(20, 600)]; top = max(xs[:200], key=f); bot = min((x for x in xs if top < x < top + 5), key=f); kinds = {"peak": top, "trough": bot, "recession": (top + bot) / 2, "expansion": bot + 1.9}; names = R.sample("ABCD", 4); pl = dict(zip(kinds, names)); w = R.choice(list(kinds)); ques = {"peak": ["the peak of the cycle", "the moment when real GDP stops growing and begins to fall"], "trough": ["the trough of the cycle", "the moment when a recession ends"], "recession": ["a recession", "a time when real GDP falls"], "expansion": ["an expansion", "a time when real GDP grows and cyclical unemployment falls"]}[w]
    return fixed(f"The graph shows the real GDP of a country over time. Which point shows {R.choice(ques)}?", [f"Point {z}" for z in "ABCD"] + ["None of them"], "ABCD".index(pl[w]), "Real GDP grows in an expansion up to a peak, falls in a recession down to a trough, and then grows again.", key=f"a24{w}{''.join(names)}", g=graph((0, 12), (0, 12), [pts], [(x, f(x) + (.1 if k != "trough" else -1.3), pl[k]) for k, x in kinds.items()], [(round(x, 2), round(f(x), 2)) for x in kinds.values()], xl="time", yl="real GDP"))
@tpl("a24_gap", 1)
def _(R):
    y, d = R.randrange(300, 3000, 20), R.randrange(10, 200, 10) * R.choice([1, -1]); a = y + d; L_ = R.choice(LANDS); f = lambda n, v: f"{n} gap of {bn(v)}"; N = ("An inflationary", "A recessionary"); i = 0 if d > 0 else 1
    return mc(f"The potential real GDP of {L_} is {bn(y)}, and its actual real GDP is {bn(a)}. What kind of output gap does it have?", f(N[i], abs(d)), [f(N[1 - i], abs(d)), f(N[i], y + a), f(N[1 - i], a), "No gap, because both numbers are positive"], f"Actual output is {'above' if d > 0 else 'below'} the potential by {bn(abs(d))}.")
@tpl("a24_move", 2)
def _(R):
    z = R.choice([1, -1]); L_ = R.choice(LANDS); P = R.choice([(["real income", "cyclical unemployment"], (z, -z), f"Firms {'need more' if z > 0 else 'need fewer'} workers, and incomes {'grow' if z > 0 else 'fall'}."), (["real GDP", "the number of people with a job"], (z, z), "Output and employment move together over the cycle."), (["consumer spending", "cyclical unemployment"], (z, -z), f"Families have {'more' if z > 0 else 'less'} income to spend, and firms {'hire' if z > 0 else 'let people go'}.") , (["industrial production", "the payments to the unemployed"], (z, -z), f"{'Fewer' if z > 0 else 'More'} people are without a job, and factories make {'more' if z > 0 else 'less'}.")])
    return move(R, f"The economy of {L_} {'is in the middle of an expansion after a deep trough' if z > 0 else 'has passed its peak and is in a recession'}. What usually happens to {P[0][0]} and to {P[0][1]}?", *P, key=f"a24m{z}{P[0]}")
@tpl("a24_table", 2)
def _(R):
    y0 = R.randint(2001, 2018); pot = R.randrange(500, 900, 20); g = [0]; 
    P = [pot + 20 * i for i in range(5)]; shp = R.choice([(20, 30, 0, -30, -10), (-10, 0, 20, 40, 10), (-40, -60, -30, -10, 0), (0, 10, 30, 0, -40), (10, -20, -60, -40, -10), (0, 40, 20, -30, -50)]); Y = [p + d for p, d in zip(P, shp)]; w = R.choice(["fall", "full", "gap"]); t = table(["year", "real GDP", "potential real GDP"], [(y0 + i, Y[i], P[i]) for i in range(5)]); s = f"The table is in billions of dollars.\n\n{t}\n\n"; yr = [str(y0 + i) for i in range(5)]
    if w == "full":
        c = [i for i in range(5) if shp[i] == 0]; return mc(s + "In which year was the economy at full employment?", yr[c[0]], [yr[i] for i in range(5) if i != c[0]], "At full employment real GDP is equal to its potential.") if len(c) == 1 else None
    if w == "gap": i = min(range(5), key=lambda j: shp[j]); return mc(s + "In which year was cyclical unemployment the highest?", yr[i], [yr[j] for j in range(5) if j != i], f"The recessionary gap was the largest in {yr[i]}: {P[i]} − {Y[i]} = {P[i] - Y[i]} billion dollars.") if sorted(shp)[0] != sorted(shp)[1] else None
    d = [Y[i] - Y[i - 1] for i in range(1, 5)]; c = [i for i in range(4) if d[i] < 0]
    return mc(s + "In which year was real GDP lower than in the year before?", yr[c[0] + 1], [yr[j] for j in range(5) if j != c[0] + 1], f"Real GDP went from {Y[c[0]]} to {Y[c[0] + 1]}. In all the other years it grew.") if len(c) == 1 else None
terms1("a24_terms", 1, """
peak = the point where an expansion ends and real GDP begins to fall
trough = the lowest point of real GDP in a cycle
recession = a period in which real GDP falls for many months
expansion = a period in which real GDP grows after a trough
potential output = the real GDP that an economy makes at full employment
inflationary gap = a situation in which real GDP is above its potential
recessionary gap = a situation in which real GDP is below its potential
growth trend = the long-run rise of potential output behind the ups and downs of the cycle
""")
deck5("a24_deck", 1, """
What does the business cycle describe? | Ups and downs of real GDP around its long-run trend | The life of one firm from its start to its end ;; The change of fashion in a year ;; The flow of goods between households and firms ;; The growth of the population | Output grows over the long run, but not evenly.
At which point of the cycle is cyclical unemployment the highest? | At the trough | At the peak ;; In the middle of an expansion ;; At full employment ;; It is the same at all points | Output is the farthest below its potential there.
What is true when actual output is equal to potential output? | The unemployment rate is equal to its natural rate | The unemployment rate is zero ;; The economy is at a trough ;; There is a recessionary gap ;; Inflation must be zero | Only frictional and structural unemployment are left.
How can real GDP be greater than potential output for some time? | Workers work overtime, and machines are used more than usual | Potential output is the largest possible output, so it cannot ;; Only if prices fall ;; Only if all imports stop ;; Only if the population falls | Potential output is normal output and not a technical limit.
Which of these is a typical sign of a recession? | Firms have unsold goods and hire fewer people | Shops cannot find enough workers ;; Wages and prices grow faster and faster ;; The unemployment rate is below its natural rate ;; Real GDP grows for the third year | Falling sales lead to lower output and fewer jobs.
The output gap of a country is negative. What does this mean? | Actual output is below potential output | Output is negative ;; Potential output falls ;; Prices fall ;; Exports are below imports | The gap is the actual output minus the potential one.
What makes the growth trend itself rise? | More resources and better technology | A short rise of spending ;; The end of a recession ;; A fall of cyclical unemployment ;; A rise of the price level | The end of a recession brings output back to the trend but does not move it.
""")
facts5("a24_facts", 1, "the business cycle", """
+ In a recession real GDP falls and unemployment rises
+ A trough is followed by an expansion
+ At full employment there is still some unemployment
+ Real GDP can be above potential output for a short time
+ Potential output grows when a country has more capital
+ The length of business cycles is not always the same
+ A recessionary gap means that the unemployment rate is above its natural rate
- A peak is the point with the highest unemployment
- Every cycle lasts exactly ten years
- In a recession the unemployment rate is below its natural rate
- Potential output is the output with zero unemployment
- An expansion begins at a peak
- An inflationary gap means that output is below its potential
- The growth trend falls in every recession to zero
""")

# ======== Aggregate demand ========
ADE = [("Families become more sure about their future incomes", 1, "consumption"), ("The prices of houses fall sharply, and families feel poorer", -1, "consumption"), ("The government cuts income taxes", 1, "consumption"), ("The government raises income taxes", -1, "consumption"), ("Families expect a recession and begin to save more", -1, "consumption"), ("Share prices rise a lot, and families feel richer", 1, "consumption"),
       ("The central bank lowers interest rates", 1, "investment"), ("The central bank raises interest rates", -1, "investment"), ("Firms expect high sales in the coming years", 1, "investment"), ("Firms lose trust in the future and stop building plants", -1, "investment"), ("The tax on the profits of firms is cut", 1, "investment"),
       ("The government builds new highways", 1, "government purchases"), ("The government buys less equipment for its army", -1, "government purchases"), ("The state hires more teachers for public schools", 1, "government purchases"), ("Cities stop repairing their bridges to save money", -1, "government purchases"),
       ("The main trading partner falls into a recession", -1, "net exports"), ("Incomes grow fast in the countries that buy its goods", 1, "net exports"), ("Its currency loses value, so its goods become cheaper abroad", 1, "net exports"), ("Its currency gains value, so foreign goods become cheaper", -1, "net exports")]
@tpl("a31_shift", 1)
def _(R):
    t, z, c = R.choice(ADE); L_ = R.choice(LANDS); return move(R, f"In {L_} the following happens: {t[0].lower() + t[1:]}. What is the short-run effect on real GDP and on the price level?", ["real GDP", "the price level"], (z, z), f"This {'raises' if z > 0 else 'lowers'} {c}. Aggregate demand shifts to the {'right' if z > 0 else 'left'}, and the economy moves along its short-run aggregate supply curve.", key="a31s" + t)
@tpl("a31_comp", 1)
def _(R):
    t, z, c = R.choice(ADE); cs = ["consumption", "investment", "government purchases", "net exports"]; f = lambda a, b: f"{up(a)} {'increase' if a[-1] == 's' else 'increases'}, and AD shifts to the right" if b > 0 else f"{up(a)} {'decrease' if a[-1] == 's' else 'decreases'}, and AD shifts to the left"
    return mc(f"{t}. Which part of aggregate demand (AD) changes first, and how?", f(c, z), [f(c, -z), *[f(x, z) for x in cs if x != c]], f"The first change is in {c}. An increase of any part of spending shifts aggregate demand to the right, and a decrease shifts it to the left.")
@tpl("a31_cause", 2)
def _(R):
    z = R.choice([1, -1]); t, _z, c = R.choice([x for x in ADE if x[1] == z]); al = ["The price level rises", "The price level falls", "Oil becomes much more expensive for all firms", "Nominal wages rise in all industries", "Workers become more productive", "The labor force grows", "New technology makes production cheaper"]; oth = R.sample([x[0] for x in ADE if x[1] == -z], 2) + R.sample(al, 2)
    return mc(f"The aggregate demand curve of a country has shifted to the {'right' if z > 0 else 'left'}. Which event could be the cause?", t, oth, f"It {'raises' if z > 0 else 'lowers'} {c} at every price level. A change of the price level itself is a movement along the curve, and costs of firms shift aggregate supply.")
EFF = [("wealth effect", "The money that people hold buys less, so they spend less on goods", "The money that people hold buys more, so they spend more on goods"), ("interest rate effect", "People need more money for purchases, interest rates rise, and firms invest less", "People need less money for purchases, interest rates fall, and firms invest more"), ("exchange rate effect", "Goods made at home become more expensive than foreign ones, so net exports fall", "Goods made at home become cheaper than foreign ones, so net exports rise")]
@tpl("a31_eff", 2)
def _(R):
    i = R.randrange(3); d = R.randrange(2); n, *t = EFF[i]; if_up = d == 0
    if R.random() < .5: return mc(f"The price level {'rises' if if_up else 'falls'}. {t[d]}. What is this called?", up(n), [up(EFF[j][0]) for j in range(3) if j != i] + ["Multiplier effect", "Substitution effect between two goods"], "Three effects explain why the aggregate demand curve slopes downward: the wealth effect, the interest rate effect, and the exchange rate effect.", key=f"a31e{i}{d}")
    return mc(f"Which change shows the **{n}** when the price level {'rises' if if_up else 'falls'}?", t[d], [t[1 - d], *[EFF[j][1 + d] for j in range(3) if j != i], "Families switch from coffee to tea, because only coffee has changed its price"], f"The {n} is one of the three reasons for the downward slope of aggregate demand.", key=f"a31f{i}{d}")
@tpl("a31_sum", 2)
def _(R):
    d = [R.choice([-40, -30, -20, -10, 10, 20, 30, 40]) for _i in range(3)]; s = sum(d); N = ["consumption", "investment", "government purchases"]; e = R.choice([-20, -10, 10, 20]); v = s + e
    if v == 0: return None
    f = lambda x: f"to the {'right' if x > 0 else 'left'} by {bn(abs(x))}"; W_ = lambda x: f"{'rises' if x > 0 else 'falls'} by {bn(abs(x))}"; V_ = lambda x: f"{'rise' if x > 0 else 'fall'} by {bn(abs(x))}"; wr = [x for x in dict.fromkeys([f(-v), f(sum(abs(z) for z in d) + abs(e)), f(s - e) if s != e else f(v + 10), f(s) if s else f(v - 30), f(v + 50) if v != -50 else f(v - 20), f(v * 2)]) if x != f(v)][:4]
    return mc(f"At the same price level consumption {W_(d[0])}, investment {W_(d[1])}, government purchases {V_(d[2])}, and net exports {V_(e)}. Leave out further rounds of spending. Where does the aggregate demand curve shift?", up(f(v)), [up(x) for x in wr], f"Add the changes: {' + '.join(f'({dec(x)})' if x < 0 else dec(x) for x in [*d, e])} = {dec(v)} billion dollars.")
deck5("a31_deck", 2, """
What does the aggregate demand curve show? | The total quantity of goods and services that all buyers want at each price level | The demand for the most important good ;; The quantity that firms want to produce at each price level ;; The demand for money at each interest rate ;; The income of all families | It adds consumption, investment, government purchases, and net exports.
Why does the aggregate demand curve slope downward? | A lower price level raises real wealth, lowers interest rates, and makes exports cheaper | Goods become better when they are cheaper ;; Firms produce less at a lower price level ;; People switch from one good to another ;; Wages are fixed by contracts | Substitution between two goods explains the demand for one good and not for all goods together.
Which change is a movement **along** the aggregate demand curve? | A lower price level raises net exports | A tax cut raises consumption ;; Firms become more optimistic and invest more ;; The government builds a new port ;; A boom abroad raises exports | The curve stays in its place only if the price level itself causes the change.
Why does a fall of interest rates raise aggregate demand? | Loans for houses and machines become cheaper | People earn more on their savings ;; The government has to pay more for its debt ;; The currency gains value ;; Firms pay higher wages | Investment and purchases on credit depend on the interest rate.
How does a strong currency change aggregate demand? | It lowers net exports and so aggregate demand | It raises net exports and so aggregate demand ;; It raises government purchases ;; It has no effect ;; It raises investment in all cases | Goods made at home become expensive for foreigners, and imports become cheap.
Why do expectations matter for aggregate demand? | People spend more today if they expect higher incomes tomorrow | Expectations change the amount of labor ;; Expectations change past spending ;; The central bank pays people for optimism ;; Expectations change only prices of imports | Consumption and investment depend on how people see the future.
""")
facts5("a31_facts", 1, "aggregate demand", """
+ A cut of income taxes shifts aggregate demand to the right
+ Aggregate demand is the sum of C, I, G, and net exports
+ A higher price level lowers the quantity of output demanded
+ A recession abroad lowers the exports of a country
+ A rise of government purchases shifts aggregate demand to the right
+ The wealth effect is a reason for the downward slope of aggregate demand
+ Higher interest rates lower investment
- A higher price level shifts the aggregate demand curve to the left
- Aggregate demand slopes downward because of the law of diminishing returns
- Higher nominal wages shift aggregate demand to the left
- A stronger currency raises net exports
- Aggregate demand includes only the purchases of families
- Imports raise aggregate demand for goods made at home
- Optimism of firms shifts aggregate demand to the left
""")

# ======== Aggregate supply ========
ASE = [("the price of oil rises sharply", -1, "It costs more to produce"), ("nominal wages rise in most industries", -1, "It costs more to produce"), ("workers expect higher inflation and get higher nominal wages", -1, "Costs of firms grow"), ("a drought ruins crops all over the country", -1, "Less can be produced at each price level"), ("the prices of imported materials rise", -1, "It costs more to produce"), ("firms get a new tax on each unit of output", -1, "It costs more to produce"),
       ("the price of oil falls sharply", 1, "It costs less to produce"), ("nominal wages fall in most industries", 1, "It costs less to produce"), ("energy becomes cheaper for all firms", 1, "It costs less to produce"), ("the government gives firms a subsidy for each unit", 1, "It costs less to produce"), ("workers and firms expect lower inflation, and new contracts have lower nominal wages", 1, "Costs of firms fall")]
@tpl("a32_shift", 1)
def _(R):
    t, z, y = R.choice(ASE); L_ = R.choice(LANDS); return move(R, f"In {L_} {t}. Aggregate demand stays the same. What happens in the short run to real GDP and to the price level?", ["real GDP", "the price level"], (z, -z), f"{y}. The short-run aggregate supply curve shifts to the {'right' if z > 0 else 'left'}.", key="a32s" + t)
LRE = [("The labor force grows because of immigration", 1), ("New technology makes workers more productive", 1), ("Firms have built up much more capital over the years", 1), ("Better schools raise human capital", 1), ("A war destroys many factories", -1), ("Many skilled workers leave the country for good", -1), ("An earthquake destroys roads and plants", -1), ("Large new deposits of minerals are found", 1)]
@tpl("a32_lras", 2)
def _(R):
    t, z = R.choice(LRE); i = R.random() < .5; no = ["The price level rises because people spend more", "The central bank increases the supply of money", "The government cuts taxes for one year", "Nominal wages rise together with prices", "Families become more optimistic", "Exports grow because of a boom abroad", "Cyclical unemployment falls at the end of a recession"]
    if i: return mc(f"Which event shifts the **long-run** aggregate supply curve to the {'right' if z > 0 else 'left'}?", t, R.sample([x for x, k in LRE if k == -z], 1) + R.sample(no, 3), "Long-run aggregate supply depends on resources and technology and not on spending or the price level.")
    return move(R, f"{t}. What happens to potential output and to the production possibilities curve?", ["potential output", "the set of possible combinations of goods"], (z, z), f"The long-run aggregate supply curve and the production possibilities curve both shift {'outward (to the right)' if z > 0 else 'inward (to the left)'}.")
@tpl("a32_graph", 2)
def _(R):
    i = R.randrange(3); pe, ye = R.choice([(5, 5), (6, 5), (5, 6), (6, 6)]); gap = R.choice([1, 1.5, 2]); yl_ = ye + [0, gap, -gap][i]; X, Y = 11, 11; A = ["Long-run equilibrium: output is equal to its potential", "A recessionary gap: unemployment is above its natural rate", "An inflationary gap: unemployment is below its natural rate"]
    g = graph((0, X), (0, Y), [down(ye + pe, 10)[0], [(max(.5, ye - pe + 1), max(1, pe - ye + .5)), (min(10, ye - pe + 10), min(10, pe - ye + 10))], [(yl_, 0), (yl_, 9.6)]], [(*down(ye + pe, 10)[1], "AD"), (min(10, ye - pe + 10) - .2, min(10, pe - ye + 10), "SRAS"), (yl_, 9.6, "LRAS")], [(ye, pe)], xl="real GDP", yl="price level")
    return mc("What does the graph show?", A[i], [x for j, x in enumerate(A) if j != i] + ["A shift of long-run aggregate supply: potential output has grown", "Full employment, because AD crosses SRAS"], f"AD and SRAS cross at {'the LRAS line' if i == 0 else 'an output below the LRAS line' if i == 1 else 'an output above the LRAS line'}. " + ["The economy makes its potential output.", "Actual output is below the potential one.", "Actual output is above the potential one."][i], key=f"a32g{i}{pe}{ye}{gap}", g=g)
@tpl("a32_self", 3)
def _(R):
    z = R.choice([1, -1]); L_ = R.choice(LANDS); w = R.choice(["wage", "end"]); s = f"{L_} has {'an inflationary' if z > 0 else 'a recessionary'} gap, and neither the government nor the central bank does anything. "
    if w == "wage": return move(R, s + "What happens over time to nominal wages and to short-run aggregate supply?", ["nominal wages", "short-run aggregate supply"], (z, -z), f"{'Workers are hard to find, so wages are pushed up' if z > 0 else 'Many people look for work, so wages are pushed down'}. Costs change, and the SRAS curve shifts to the {'left' if z > 0 else 'right'} until output is equal to its potential.", key=f"a32w{z}")
    return move(R, s + "What happens over time to real GDP and to the price level?", ["real GDP", "the price level"], (-z, z), f"Nominal wages {'rise' if z > 0 else 'fall'}, and the SRAS curve shifts to the {'left' if z > 0 else 'right'}. Output returns to its potential at a {'higher' if z > 0 else 'lower'} price level.", key=f"a32x{z}")
@tpl("a32_long", 3)
def _(R):
    t, z, c = R.choice([x for x in ADE if "interest" not in x[0]]); L_ = R.choice(LANDS); return move(R, f"{L_} is in long-run equilibrium. Then {t[0].lower() + t[1:]}. Compared with the start, what has changed in the **long run**, if there is no policy reaction?", ["the price level", "real GDP"], (z, 0), f"At first AD shifts to the {'right' if z > 0 else 'left'}, and both output and the price level {'rise' if z > 0 else 'fall'}. Then nominal wages {'rise' if z > 0 else 'fall'}, SRAS shifts to the {'left' if z > 0 else 'right'}, and output returns to its potential.", key="a32l" + t)
@tpl("a32_both", 3)
def _(R):
    a, b = R.choice(ADE), R.choice(ASE); z1, z2 = a[1], b[1]; code = (z1, 2) if z1 == z2 else (2, z1); L_ = R.choice(LANDS)
    return move(R, f"Two things happen in {L_} at the same time: {a[0][0].lower() + a[0][1:]}, and {b[0]}. What is the short-run effect?", ["real GDP", "the price level"], code, f"Aggregate demand shifts to the {'right' if z1 > 0 else 'left'}, and short-run aggregate supply shifts to the {'right' if z2 > 0 else 'left'}. Both push {'real GDP' if z1 == z2 else 'the price level'} the same way, and {'the price level' if z1 == z2 else 'real GDP'} in opposite directions.")
@tpl("a32_eq", 2)
def _(R):
    n = 5; i = R.randint(1, 3); y = R.randrange(300, 900, 20); d, s = R.choice([20, 30, 40]), R.choice([20, 30, 40]); P = [90 + 10 * j for j in range(n)]; D = [y + d * (i - j) for j in range(n)]; S = [y - s * (i - j) for j in range(n)]; pot = y + R.choice([-60, -40, -20, 0, 20, 40, 60]); w = R.choice(["y", "p", "gap"]); t = f"The table is in billions of dollars.\n\n{table(['price level', 'output demanded', 'output supplied in the short run'], [(P[j], D[j], S[j]) for j in range(n)])}\n\n"
    if w == "y": return num(R, t + "What is real GDP in short-run equilibrium?", y, [D[0], S[0], D[i - 1], S[i + 1], D[4]], f"The two quantities are equal at a price level of {P[i]}.", bn)
    if w == "p": return mc(t + "What is the price level in short-run equilibrium?", str(P[i]), [str(p) for p in P if p != P[i]], f"At {P[i]} both quantities are {y} billion dollars.")
    f = lambda a, v: f"{'An inflationary' if a > 0 else 'A recessionary'} gap of {bn(v)}"; g = y - pot; N = "No gap: output is equal to its potential"; r = f(g, abs(g)) if g else N; wr = [f(-g or 1, abs(g) or 20), f(g or -1, abs(g) * 2 or 20), f(-g or 1, abs(g) + 10), N if g else f(-1, 40), f(g or 1, abs(g) + 30)]
    return mc(t + f"Potential output is {bn(pot)}. What output gap is there?", r, [x for x in dict.fromkeys(wr) if x != r][:4], f"Short-run equilibrium is at {y} billion dollars, and the potential is {pot}.")
deck5("a32_deck", 2, """
Why does the short-run aggregate supply curve slope upward? | Many wages and prices of inputs are fixed for some time, so a higher price level raises profits and output | Resources are unlimited ;; People buy more when prices rise ;; The government sets higher prices ;; Technology improves when prices rise | Costs do not change at once, so firms gain from a higher price level and make more.
Why is the long-run aggregate supply curve vertical? | In the long run all wages and prices adjust, and output depends only on resources and technology | The price level never changes ;; Firms cannot change their output in the long run ;; The government sets the output ;; Demand is fixed | A higher price level with equally higher wages gives firms no reason to make more.
What is stagflation? | Falling output together with a rising price level | Rising output together with a falling price level ;; A long period without any change ;; A falling price level in a recession ;; A rising output with stable prices | It comes from a leftward shift of short-run aggregate supply, for example because of expensive oil.
How can an economy get out of a recessionary gap without any policy? | Nominal wages fall, and short-run aggregate supply grows | Nominal wages rise, and aggregate demand grows ;; Potential output falls to the actual level ;; The price level rises ;; The labor force disappears | This can take a long time, because wages fall slowly.
Aggregate demand grows, and output is now above its potential. Why can this not last? | Scarce labor pushes wages up, and short-run supply falls | The price level has to fall ;; The government forbids it ;; People stop buying goods ;; Potential output always catches up in a month | In the long run output returns to its potential at a higher price level.
Which shock raises both unemployment and inflation in the short run? | A jump of energy prices | A fall of consumer spending ;; A cut of government purchases ;; A boom abroad ;; A fall of energy prices | It shifts short-run aggregate supply to the left.
Which curve moves when firms and workers begin to expect higher inflation? | The short-run aggregate supply curve, to the left | The long-run aggregate supply curve, to the right ;; The long-run aggregate supply curve, to the left ;; The short-run aggregate supply curve, to the right ;; No curve | New contracts bring higher nominal wages, so costs grow.
""")
facts5("a32_facts", 1, "aggregate supply", """
+ The long-run aggregate supply curve is vertical at potential output
+ A fall of energy prices shifts short-run aggregate supply to the right
+ In the long run a rise of aggregate demand raises only the price level
+ Better technology shifts long-run aggregate supply to the right
+ With sticky wages a higher price level raises output in the short run
+ A rise of nominal wages shifts short-run aggregate supply to the left
+ At long-run equilibrium AD, SRAS, and LRAS cross at one point
- A higher price level shifts long-run aggregate supply to the right
- A rise of consumer spending shifts short-run aggregate supply to the right
- The short-run aggregate supply curve is vertical
- In the long run output depends only on aggregate demand
- A recessionary gap closes by itself through higher wages
- A fall of short-run aggregate supply lowers the price level
- Potential output grows each time when the government cuts taxes for a year
""")

# ======== Multipliers ========
MPC = [F(1, 2), F(3, 5), F(3, 4), F(4, 5), F(9, 10)]
@tpl("a33_mpc", 1)
def _(R):
    m = R.choice(MPC + [F(7, 10), F(2, 5), F(13, 20), F(17, 20)]); dy = R.randrange(100, 2000, 100); dc = m * dy; w = R.choice(["mpc", "mps", "ds"]); n = R.choice(NAMES); y = R.randrange(20000, 60000, 1000)
    if dc.denominator > 1: return None
    s = f"When the disposable income of {n} grows from {usd(y)} to {usd(y + dy)}, consumption grows by {usd(dc)}. "
    if w == "mpc": return num(R, s + "What is the marginal propensity to consume?", m, [1 - m, 1 / (1 - m) if nice(1 / (1 - m)) else None, F(dc, 1) / 1000, m + F(1, 10), m - F(1, 10), 1 / m if nice(1 / m) else None], f"{dec(dc)} : {dy} = {dec(m)}.")
    if w == "mps": return num(R, s + "What is the marginal propensity to save?", 1 - m, [m, 1 / (1 - m) if nice(1 / (1 - m)) else None, 1 - m + F(1, 10), 1 - m / 2, F(1, 20)], f"Savings grow by {dy} − {dec(dc)} = {dec(dy - dc)} dollars, and {dec(dy - dc)} : {dy} = {dec(1 - m)}.")
    return num(R, s + "By how much do savings grow?", dy - dc, [dc, dy, dy + dc, (dy - dc) / 2, dy - dc + 50], f"What is not spent is saved: {dy} − {dec(dc)} = {usd(dy - dc)}.", usd)
@tpl("a33_mult", 1)
def _(R):
    m = R.choice(MPC); k = 1 / (1 - m); w = R.choice(["k", "mpc", "tax", "kmps"])
    if w == "k": return num(R, f"The marginal propensity to consume is {dec(m)}. What is the spending multiplier?", k, [1 / m if nice(1 / m) else None, m * 10, k - 1, k + 1, k * 2, 1 - m], f"1 : (1 − {dec(m)}) = {dec(k)}.")
    if w == "kmps": return num(R, f"Families save {dec((1 - m) * 100)} cents of each additional dollar of disposable income. What is the spending multiplier?", k, [1 / m if nice(1 / m) else None, k - 1, k + 1, (1 - m) * 100, m * 10], f"The marginal propensity to save is {dec(1 - m)}, and 1 : {dec(1 - m)} = {dec(k)}.")
    if w == "tax": return num(R, f"The marginal propensity to consume is {dec(m)}. What is the tax multiplier?", -(k - 1), [k - 1, k, -k, -m, -(k + 1)], f"−MPC : (1 − MPC) = −{dec(m)} : {dec(1 - m)} = {dec(-(k - 1))}. The minus shows that higher taxes lower output.", neg=True)
    return num(R, f"The spending multiplier is {dec(k)}. What is the marginal propensity to consume?", m, [1 - m, 1 / k + F(1, 20), m - F(1, 10), m + F(1, 20), m / 2], f"1 : (1 − MPC) = {dec(k)}, so 1 − MPC = {dec(1 - m)}, and MPC = {dec(m)}.")
@tpl("a33_dy", 2)
def _(R):
    m = R.choice(MPC); k = 1 / (1 - m); a = R.randrange(5, 100, 5); z = R.choice([1, -1]); w = R.choice(["G", "I", "X", "T", "TR"]); v = k * a; t = (k - 1) * a; A = {"G": ("Government purchases {} by {}", "rise", "fall"), "I": ("Firms {} their investment by {}", "raise", "cut"), "X": ("Exports {} by {}", "rise", "fall"), "T": ("The government {} taxes by {}", "cuts", "raises"), "TR": ("The government {} transfer payments to families by {}", "raises", "cuts")}[w]; r = t if w in ("T", "TR") else v
    return num(R, f"{A[0].format(A[1] if z > 0 else A[2], bn(a))}. The marginal propensity to consume is {dec(m)}. By how much can real GDP {'rise' if z > 0 else 'fall'} at most?", r, [v if r == t else t, a, m * a, k * a * m * 2, a / m if nice(a / m) else None, r + a * 2], (f"The multiplier is 1 : (1 − {dec(m)}) = {dec(k)}, and {dec(k)} × {a} = {dec(v)} billion dollars." if r == v else f"A part of the money, {dec(1 - m)} of it, is saved and not spent. The multiplier is {dec(m)} : {dec(1 - m)} = {dec(k - 1)}, and {dec(k - 1)} × {a} = {dec(t)} billion dollars."), bn)
@tpl("a33_need", 2)
def _(R):
    m = R.choice(MPC); k = 1 / (1 - m); x = R.randrange(5, 60, 5); w = R.choice(["G", "T"]); mult = k if w == "G" else k - 1; gap = mult * x; z = R.choice([1, -1]); L_ = R.choice(LANDS)
    if gap.denominator > 1: return None
    return num(R, f"{L_} has {'a recessionary' if z > 0 else 'an inflationary'} gap of {bn(gap)}. The marginal propensity to consume is {dec(m)}. What is the smallest change of {'government purchases' if w == 'G' else 'taxes'} that can close the gap?", x, [gap, gap / k if w == "T" and nice(gap / k) else None, gap / (k - 1) if w == "G" and nice(gap / (k - 1)) else None, gap * m, gap * (1 - m), gap / 2, x * 2], f"The multiplier is {dec(mult)}{' (without the minus sign)' if w == 'T' else ''}, so {dec(gap)} : {dec(mult)} = {dec(x)} billion dollars. {'Purchases' if w == 'G' else 'Taxes'} have to {('rise' if z > 0 else 'fall') if w == 'G' else ('fall' if z > 0 else 'rise')} by this amount.", bn)
@tpl("a33_bal", 3)
def _(R):
    m = R.choice(MPC); k = 1 / (1 - m); a = R.randrange(5, 100, 5); z = R.choice([1, -1])
    return num(R, f"The government {'raises' if z > 0 else 'cuts'} both its purchases and taxes by {bn(a)}. The marginal propensity to consume is {dec(m)}. By how much does real GDP {'rise' if z > 0 else 'fall'} at most?", a, [0, k * a, (k - 1) * a, 2 * a, (2 * k - 1) * a, m * a], f"Purchases change GDP by {dec(k)} × {a} = {dec(k * a)}, and taxes change it the other way by {dec(k - 1)} × {a} = {dec((k - 1) * a)}. The sum is {a} billion dollars: the balanced-budget multiplier is 1.", bn)
@tpl("a33_round", 2)
def _(R):
    m = R.choice([F(1, 2), F(3, 5), F(4, 5), F(9, 10)]); a = R.choice([100, 200, 500, 1000]); n = R.choice([2, 3]); v = a * m ** (n - 1); w = R.random() < .6
    if w: return num(R, f"The government spends {usd(a)} million on a new road. The marginal propensity to consume is {dec(m)}. How much is spent in the **{'second' if n == 2 else 'third'}** round?", v, [a, a * m ** n, a * m ** (n - 2) if n == 3 else a * (1 - m), a * (1 - m) ** (n - 1), a / (1 - m), a + v], f"Each round is {dec(m)} of the round before: {' → '.join(dec(a * m ** i) for i in range(n))} million dollars.", mn)
    s = sum(a * m ** i for i in range(n)); return num(R, f"The government spends {usd(a)} million on a new road. The marginal propensity to consume is {dec(m)}. What is the total spending in the first **{'two' if n == 2 else 'three'}** rounds?", s, [a / (1 - m), v, a * n, s - a, s + v], f"{' + '.join(dec(a * m ** i) for i in range(n))} = {dec(s)} million dollars. All rounds together would give {dec(a / (1 - m))} million.", mn)
@tpl("a33_table", 2)
def _(R):
    m = R.choice(MPC + [F(7, 10)]); c0 = R.randrange(20, 120, 10); st = R.choice([50, 100, 200]); Y = [st * j for j in range(5)]; C = [c0 + m * y for y in Y]; w = R.choice(["mpc", "k", "be"])
    if any(c.denominator > 1 for c in C): return None
    t = f"The table is in billions of dollars.\n\n{table(['disposable income', 'consumption'], [(y, dec(c)) for y, c in zip(Y, C)])}\n\n"; k = 1 / (1 - m)
    if w == "mpc": return num(R, t + "What is the marginal propensity to consume?", m, [1 - m, C[1] / Y[1] if nice(C[1] / Y[1]) else None, C[4] / Y[4] if nice(C[4] / Y[4]) else None, m + F(1, 10), m - F(1, 10)], f"When income grows by {st}, consumption grows by {dec(m * st)}: {dec(m * st)} : {st} = {dec(m)}.")
    if w == "k": return num(R, t + "What is the spending multiplier?", k, [m, 1 / m if nice(1 / m) else None, k - 1, k + 1, 1 - m], f"MPC = {dec(m * st)} : {st} = {dec(m)}, and 1 : (1 − {dec(m)}) = {dec(k)}.") if nice(k) else None
    i = R.randint(1, 4); s = Y[i] - C[i]; return num(R, t + f"How much do families save at a disposable income of {bn(Y[i])}?", s, [C[i], -s, (1 - m) * Y[i], Y[i], s + c0, 0], f"{Y[i]} − {dec(C[i])} = {dec(s)} billion dollars." + (" Families spend more than they earn and use up old savings." if s < 0 else ""), bn, neg=True)
deck5("a33_deck", 2, """
Why is the spending multiplier greater than 1? | The spending of one person is income for another, who spends a part of it again | The government prints new money for each purchase ;; Prices rise after each purchase ;; People save all their new income ;; Firms pay taxes twice | The rounds get smaller and smaller, and their sum is the multiplied effect.
What makes the multiplier larger? | A larger marginal propensity to consume | A larger marginal propensity to save ;; More imports bought with each new dollar ;; A higher tax on each new dollar of income ;; A lower marginal propensity to consume | The more of each new dollar is spent, the longer the chain of spending.
Why is the effect of a tax cut smaller than that of equal government purchases? | A part of the tax cut is saved at once | A tax cut lowers spending ;; Government purchases are not taxed ;; A tax cut helps only imports ;; The government saves all its money | Purchases enter spending in full in the first round.
What do the marginal propensity to consume and the marginal propensity to save add up to? | 1 | 0 ;; The spending multiplier ;; 100 dollars ;; The tax multiplier | Each new dollar of disposable income is either spent or saved.
In reality the multiplier is smaller than 1 : (1 − MPC). Why? | A part of new income goes to taxes and imports, and prices can rise | People do not save at all ;; The MPC is always greater than 1 ;; The government hides its spending ;; Each round is larger than the one before | Such leaks reduce the spending on goods made at home.
What is autonomous spending? | Spending that does not depend on current income | Spending of the government only ;; Spending that grows with each dollar of income ;; Spending on cars ;; Spending from borrowed money only | For example, even without income people have to eat, and they use savings for it.
""")
facts5("a33_facts", 1, "multipliers", """
+ If the marginal propensity to save is 0.25, the spending multiplier is 4
+ The tax multiplier is smaller in size than the spending multiplier
+ A larger marginal propensity to consume makes the multiplier larger
+ The marginal propensity to consume lies between 0 and 1
+ An equal rise of purchases and taxes raises output by the same amount
+ The multiplier works for a fall of spending as well
+ With an MPC of 0.8 a rise of purchases by 10 billion can raise GDP by 50 billion
- The marginal propensity to consume is total consumption divided by total income
- If people save more of each new dollar, the multiplier grows
- The tax multiplier is equal to the spending multiplier
- The multiplier works only for government purchases
- An equal rise of purchases and taxes leaves output unchanged
- With an MPC of 0.5 the spending multiplier is 5
- A rise of taxes raises consumption
""")

# ======== Fiscal policy ========
@tpl("a34_tool", 1)
def _(R):
    z = R.choice([1, -1]); L_ = R.choice(LANDS); s = R.choice([f"{L_} is in a deep recession", f"The unemployment rate in {L_} is far above its natural rate", f"Real GDP of {L_} is below its potential"] if z > 0 else [f"Output in {L_} is above its potential, and prices grow fast", f"The unemployment rate in {L_} is below its natural rate, and inflation speeds up", f"{L_} has an inflationary gap"])
    P = ["Raise government purchases and cut taxes", "Cut government purchases and raise taxes", "Cut government purchases and lower transfer payments" if z > 0 else "Raise government purchases and transfer payments", "Raise taxes and keep purchases the same" if z > 0 else "Cut taxes and keep purchases the same", "Change nothing in its budget and ask people to save more" if z > 0 else "Change nothing in its budget and ask people to spend more"]; i = 0 if z > 0 else 1
    return mc(f"{s}. Which fiscal policy fits this situation?", P[i], [x for j, x in enumerate(P) if j != i], f"{'Expansionary' if z > 0 else 'Contractionary'} policy shifts aggregate demand to the {'right' if z > 0 else 'left'}.", key="a34t" + s.replace(L_, ""))
@tpl("a34_eff", 2)
def _(R):
    E = [("raises its purchases", 1), ("cuts income taxes", 1), ("raises transfer payments to families", 1), ("cuts its purchases", -1), ("raises income taxes", -1), ("cuts transfer payments to families", -1)]; t, z = R.choice(E); L_ = R.choice(LANDS); pr = R.choice([(["real GDP", "the unemployment rate"], (z, -z)), (["the price level", "real GDP"], (z, z)), (["the price level", "the unemployment rate"], (z, -z)), (["aggregate demand", "the budget deficit"], (z, z))])
    return move(R, f"The government of {L_} {t}. What is the short-run effect on {pr[0][0]} and {pr[0][1]}?", *pr, f"This is {'expansionary' if z > 0 else 'contractionary'} fiscal policy. Aggregate demand shifts to the {'right' if z > 0 else 'left'}.", key=f"a34e{t}{pr[0]}")
@tpl("a34_plan", 3)
def _(R):
    m = R.choice(MPC); k = 1 / (1 - m); y = R.randrange(400, 2000, 50); x = R.randrange(5, 60, 5); w = R.choice([0, 1]); d = (k if w == 0 else k - 1) * x; z = R.choice([1, -1]); pot = y + z * d
    if d.denominator > 1 or d * 5 > y: return None
    f = lambda a, up1, v: f"{'Raise' if up1 else 'Cut'} {a} by {bn(v)}"; r = f("purchases", z > 0, x) if w == 0 else f("taxes", z < 0, x); o = d / (k - 1) if w == 0 else d / k
    wr = [f("purchases", z < 0, x) if w == 0 else f("taxes", z > 0, x), f("purchases", z > 0, d), f("taxes", z < 0, d), f("taxes", z > 0, d), f("taxes", z < 0, x) if w == 0 and o != x else f("purchases", z > 0, x)]; wr = [q for q in dict.fromkeys(wr) if q != r]
    if k == 2: wr = [q for q in wr if q != f("taxes", z < 0, d)]
    if len(wr) < 4: return None
    return mc(f"Real GDP is {bn(y)}, potential output is {bn(pot)}, and the marginal propensity to consume is {dec(m)}. Which action can bring the economy to full employment?", r, wr[:4], f"The gap is {dec(d)} billion dollars. The multiplier of {'purchases' if w == 0 else 'taxes'} is {dec(k if w == 0 else k - 1)} in size, so {dec(d)} : {dec(k if w == 0 else k - 1)} = {x} billion dollars is enough.")
@tpl("a34_bud", 1)
def _(R):
    T_, G, tr, i = R.randrange(200, 900, 10), R.randrange(100, 500, 10), R.randrange(50, 300, 10), R.randrange(10, 60, 10); s = T_ - G - tr - i; debt = R.randrange(500, 3000, 100); w = R.random() < .5
    if s == 0: return None
    if w: return num(R, f"In a year a government collects {bn(T_)} in taxes, spends {bn(G)} on goods and services, pays {bn(tr)} in transfer payments and {bn(i)} of interest on its debt. At the start of the year the debt was {bn(debt)}. What is the debt at the end of the year?", debt - s, [debt + s, debt, abs(s), debt + G + tr + i, debt - s + i], f"The budget {'surplus' if s > 0 else 'deficit'} is {bn(abs(s))}. A deficit adds to the debt, and a surplus lowers it.", bn)
    f = lambda a, v: f"A {'surplus' if a > 0 else 'deficit'} of {bn(v)}"; r = f(s, abs(s)); wr = [f(-s, abs(s)), f(1 if T_ > G else -1, abs(T_ - G)), f(1 if s + i > 0 else -1, abs(s + i) or 5), f(1 if s + tr > 0 else -1, abs(s + tr) or 15), f(1, T_), f(-1, G + tr + i)]; return mc(f"In a year a government collects {bn(T_)} in taxes, spends {bn(G)} on goods and services, pays {bn(tr)} in transfer payments and {bn(i)} of interest on its debt. What is the result of its budget?", r, [x for x in dict.fromkeys(wr) if x != r][:4], f"{T_} − {G} − {tr} − {i} = {dec(s)} billion dollars.")
sets5("a34_sets", 1, """
an automatic stabilizer : payments to people who lose their jobs rise in a recession without a new law ; people with lower incomes move to a lower tax rate by themselves ; income tax payments fall when incomes fall ; more families get food aid under the old rules when a recession begins ; tax payments of firms fall together with their profits
a discretionary fiscal policy : the parliament passes a law to build highways in a recession ; the government decides to cut tax rates for two years ; a new law gives each family a one-time payment ; the parliament votes to cut the spending on the army in order to slow down inflation
a monetary policy : the central bank lowers the interest that it pays on bank reserves ; the central bank buys bonds from banks ; the central bank raises its discount rate ; the central bank changes its target for interest rates
""", "Which of these is {}?", "Which of these is **not** {}?", "")
@tpl("a34_stab", 2)
def _(R):
    z = R.choice([1, -1]); L_ = R.choice(LANDS); pr = R.choice([(["tax revenue", "transfer payments"], (z, -z)), (["the budget deficit", "transfer payments"], (-z, -z)), (["tax revenue", "the budget deficit"], (z, -z))])
    return move(R, f"{L_} enters {'a strong expansion' if z > 0 else 'a recession'}. The parliament does not change any laws. What happens to {pr[0][0]} and {pr[0][1]}?", *pr, f"When incomes {'grow' if z > 0 else 'fall'}, people pay {'more' if z > 0 else 'less'} tax, and {'fewer' if z > 0 else 'more'} of them need help. These automatic stabilizers {'slow down the boom' if z > 0 else 'soften the recession'}.", key=f"a34s{z}{pr[0]}")
deck5("a34_deck", 2, """
What is fiscal policy? | Changes of government spending and taxes that influence the economy | Changes of the money supply by the central bank ;; Changes of the exchange rate by banks ;; Changes of wages by firms ;; Changes of savings by families | Fiscal policy is made by the government and the parliament, and monetary policy by the central bank.
Why can discretionary fiscal policy come too late? | It takes time to see the problem, to pass a law, and to spend the money | Taxes cannot be changed in a recession ;; The multiplier is zero in a recession ;; The central bank has to approve each law ;; Aggregate demand does not depend on spending | By the time it works, the economy may have recovered, and then it adds to inflation.
What makes automatic stabilizers different from discretionary policy? | They work without any new decision | They work only in an inflationary gap ;; They raise aggregate demand at all times ;; They are run by the central bank ;; They change potential output | Taxes and payments follow incomes under the old rules.
The government raises its purchases when the economy is already at full employment. What happens in the long run? | The price level is higher, and output returns to its potential | Output stays above its potential for ever ;; The price level falls ;; Unemployment falls to zero ;; The price level and output do not change | After a time nominal wages rise, and short-run aggregate supply falls.
What is the difference between a budget deficit and a national debt? | A deficit is for one year, and the debt is the sum of past deficits minus surpluses | A deficit is the debt of families ;; They are the same ;; The debt is for one year, and the deficit is the sum of debts ;; A deficit appears only in wars | Each deficit adds to the debt.
A country has high unemployment and a high price level at the same time. Why is this hard for fiscal policy? | Policy that lowers one of them makes the other one worse | Fiscal policy changes only exports ;; Taxes cannot be raised ;; Aggregate demand does not exist in this case ;; The multiplier becomes negative | A shift of aggregate demand moves output and the price level in the same direction.
Which tax change helps aggregate demand **and** long-run aggregate supply? | A lower tax for firms that buy new machines | A higher tax on all incomes ;; A one-time gift to families ;; A higher tax on profits ;; A higher tax on energy | Investment is a part of spending today and adds to capital for the future.
""")
facts5("a34_facts", 1, "fiscal policy", """
+ Expansionary fiscal policy raises aggregate demand
+ A cut of taxes raises the disposable income of families
+ Automatic stabilizers soften recessions without new laws
+ A budget deficit adds to the national debt
+ Contractionary fiscal policy can close an inflationary gap
+ Government purchases and taxes are tools of fiscal policy
+ In a recession tax revenue falls even if tax rates stay the same
- Fiscal policy is made by the central bank
- To fight a recession, a government should raise taxes
- A tax cut raises output by more than an equal rise of purchases
- Automatic stabilizers need a vote of the parliament each time
- A budget surplus raises the national debt
- Contractionary fiscal policy lowers unemployment in the short run
- Transfer payments are counted as government purchases in GDP
""")
