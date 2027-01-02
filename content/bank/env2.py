"""AP Environmental Science, part 2: units 3-4 (populations; earth systems and resources). English only."""
from .env import *
# ================= 3.1 survivorship =================
sets1("v31_rk", 1, """
r-selected species : mosquitoes ; dandelions ; mice ; algae that bloom in a few days
K-selected species : elephants ; whales ; condors that raise one chick in two years ; oak trees that live for centuries
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
sets1("v31_curve", 1, """
a Type I survivorship curve : elephants, which mostly die at an old age ; people in a country with good medicine ; large mammals that care for their few young for years
a Type II survivorship curve : many songbirds, which die at about the same rate at any age ; some lizards with an equal risk of death every year
a Type III survivorship curve : oysters that release millions of eggs ; sea turtles, most of which die soon after they hatch ; maples with thousands of seeds
""", "Which of these has {}?", "Which of these does **not** have {}?", "Which curve is typical of this group: {}?")
sets1("v31_gen", 1, """
generalist species : raccoons that eat almost anything ; coyotes that live in deserts, forests, and suburbs ; cockroaches ; rats
specialist species : giant pandas that eat bamboo ; koalas that eat eucalyptus leaves ; monarch caterpillars that eat only milkweed ; a woodpecker that nests only in old pines
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v31_deck", 2, """
Which features belong to an r-selected species? | Many small offspring, little care, and early maturity | Few large offspring and much care ;; A long life and late maturity ;; One offspring every few years | Such species grow fast in number when conditions are good.
Why do K-selected species recover slowly after heavy hunting? | They have few offspring and mature late | They need no resources ;; Their offspring get no care ;; They die in the first weeks of life | The population grows slowly even in good conditions.
Which kind of species is the most likely to do well in a habitat that changes often? | A generalist | A specialist ;; A species that eats only one plant ;; A K-selected specialist | A generalist can use other food and other places.
In a stable rainforest two species compete for fruit. One uses only figs and does it very well. What is its advantage? | In a stable habitat a specialist can use its resource better than others | A specialist can change to any food ;; A specialist has no competitors for space ;; A specialist survives any change | Specialists have an advantage in habitats that stay the same.
On a survivorship curve the line drops very fast at a young age and then becomes almost flat. What does this mean? | Most individuals die young, and the few that remain live long | Most individuals die old ;; The risk of death is the same at every age ;; No individual dies young | This is a Type III curve.
On a graph with a logarithmic vertical axis the survivorship curve is a straight line that goes down. What does it mean? | The risk of death is about the same at every age | Nobody dies before old age ;; Most die in the first days ;; The population grows | This is a Type II curve.
What does the survivorship curve of a cohort show? | How many of the individuals born at the same time are still alive at each age | How many offspring one female has in each year ;; How many individuals move into the area ;; How many individuals one square kilometer can feed | A cohort is a group of individuals of the same age.
A zoo wants to protect a species with one offspring every four years. Which threat is the most dangerous for it in nature? | A small rise in the death rate of adults | A short period with little food for the young ;; A mild winter ;; A greater number of plants | K-selected species cannot make up for the loss of adults.
Which pest is the hardest to control by killing adults once? | An insect with hundreds of eggs and a generation of two weeks | A beaver with three young a year ;; A deer with one fawn a year ;; A wild boar with one litter a year | The survivors fill the field again in a few weeks.
Weeds cover a bare field in a month. Which strategy do they show? | r-selection | K-selection ;; Parasitism ;; Mutualism | They have many seeds and grow fast.
Medical care for young children improves in a country. How does the survivorship curve of its people change? | It becomes flatter at a young age, closer to Type I | It drops faster at a young age, closer to Type III ;; It becomes a straight line down from birth ;; It does not change, because the curve belongs to the species | Fewer children die, so more people reach old age.
""")
facts1("v31_fact", 1, "reproductive strategies and survivorship", """
+ r-selected species usually have many offspring and give them little care.
+ K-selected species usually live in populations close to the carrying capacity.
+ Invasive species are often r-selected.
+ In a Type I curve most individuals die at an old age.
+ In a Type III curve most individuals die early in life.
+ Many species have features of both strategies.
+ K-selected species are harmed more than r-selected ones when invaders come.
+ Survivorship curves are drawn for a cohort.
- K-selected species have thousands of offspring at a time.
- r-selected species mature late and live long.
- In a Type II curve nearly all individuals die in the first days.
- In a Type I curve most individuals die right after birth.
- Generalists are at a disadvantage in a changing habitat compared with specialists.
- Elephants are a typical r-selected species.
- Every species is either purely r-selected or purely K-selected.
- Survivorship curves show how many young each female has.
""")
@tpl("v31_life", 2)
def _(R):
    n = R.choice([200, 400, 500, 800, 1000, 2000]); ty = R.randrange(3); q = [[F(98, 100), F(95, 100), F(90, 100), F(75, 100), F(10, 100)], [F(1, 2), F(1, 4), F(1, 8), F(1, 16), F(1, 32)], [F(5, 100), F(4, 100), F(3, 100), F(5, 200), F(2, 100)]][ty]; v = [n] + [round(n * x * F(R.randint(97, 103), 100)) for x in q] if ty != 1 else [n] + [round(n * x) for x in q]
    if v != sorted(v, reverse=True) or len(set(v)) < 6: return None
    st = R.choice([1, 2, 3, 5]); an_ = R.choice(["animals", "fish", "birds", "lizards", "mammals"]); tb = f"{n} {an_} were born in the same season, and scientists counted how many of them were still alive.\n\n| age, years | " + " | ".join(str(st * i) for i in range(6)) + " |\n|" + "---|" * 7 + "\n| alive | " + " | ".join(map(str, v)) + " |\n\n"; w = R.randrange(3)
    if w == 0: return fixed(tb + "Which survivorship curve fits these data?", ["Type I", "Type II", "Type III", "None, because the number alive falls"], ty, ["Most of them live to an old age, and then the number falls fast.", "About the same share of the living, one half, dies in every period.", "Most of them die very young, and the rest live long."][ty])
    i = R.choice([1, 2, 3]); p = F(100 * v[i], n)
    if w == 1: return an(R, tb + f"What percent of the {an_} live to the age of {st * i} years?", p, [100 - p, F(100 * v[i], v[i - 1]), F(100 * (n - v[i]), v[i]) if v[i] else None, p / 2], f"$\\frac{{{v[i]}}}{{{n}}} \\cdot 100\\% = {n_(p)}\\%$.", "%") if ok(p, 3) and p != F(100 * v[i], v[i - 1]) else None
    d = F(100 * (v[i] - v[i + 1]), v[i]); return an(R, tb + f"What percent of those alive at the age of {st * i} years die before the age of {st * (i + 1)}?", d, [F(100 * (v[i] - v[i + 1]), n), 100 - d, F(100 * v[i + 1], n), 2 * d], f"$\\frac{{{v[i]} - {v[i + 1]}}}{{{v[i]}}} \\cdot 100\\% = {n_(d)}\\%$.", "%") if ok(d, 3) else None
@tpl("v31_off", 1)
def _(R):
    w = R.randrange(2); a = R.choice([("A cod", "eggs", [1, 2, 4, 5], 1000000, [1, 2, 5, 10]), ("An oyster", "eggs", [2, 5, 10, 20], 1000000, [1, 2, 4, 10]), ("A sea turtle", "eggs in her life", [1000, 2000, 3000, 4000], 1, [1, 2, 4]), ("A salmon", "eggs", [2000, 3000, 4000, 5000], 1, [2, 3, 4, 5, 10]), ("A frog", "eggs", [1000, 1500, 2000, 4000], 1, [2, 3, 5, 10])]); m, k = R.choice(a[2]), R.choice(a[4]); t = m * a[3]; p = F(100 * k, t)
    if not ok(p, 2): return None
    if w: return an(R, f"{a[0]} lays {t} {a[1]}, and {k} of them become {'an adult' if k == 1 else 'adults'}. What percent survive?", p, [100 * p, p / 100, 10 * p, 100 - p], f"$\\frac{{{k}}}{{{t}}} \\cdot 100\\% = {n_(p)}\\%$. So few survivors are typical of an r-selected species with a Type III curve.", "%")
    return an(R, f"{a[0]} lays {t} {a[1]}. Only ${n_(p)}\\%$ of them become adults. How many adults is this?", k, [10 * k, 100 * k, 1000 * k], f"$\\frac{{{n_(p)}}}{{100}} \\cdot {t} = {k}$.")
trend1("v31_trend", 2, """
Scientists followed 1000 seedlings of a tree that were born in the same year. | age | years | 0, 1, 5, 20, 60 | seedlings and trees alive | - | 1000, 60, 25, 20, 18 | Most of the plants die in the first year, and the survivors live long | Most of the plants die after 20 years ;; The same number dies in each year ;; Hardly any plants die before 60 years | Small seedlings are eaten or lack light and water, while grown trees are hard to kill | Old trees poison the young ones each year at the same rate ;; Seedlings get more care from their parents than grown trees ;; The seeds were too few | This is a Type III curve, typical of species with many offspring.
""")
comp1("v31_comp", 2, """
The table shows the average number of offspring of one female in a year. | number of offspring | - | 0 | rabbit : 15-30 ; mouse : 40-80 ; wild boar : 4-8 ; duck : 6-12 ; lizard : 5-20
The table shows the age at which animals begin to reproduce. | age | months | 0 | rat : 2-4 ; rabbit : 4-7 ; coyote : 9-12 ; elk : 24-36 ; bear : 48-72
""")
# ================= 3.2 carrying capacity =================
@tpl("v32_rate", 1)
def _(R):
    n = R.choice([200, 400, 500, 800, 1000, 2000, 2500, 4000, 5000]); b, d, i, e = [R.choice([0, 5, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 150]) * n // 500 for _ in range(4)]; g = b + i - d - e; p = F(100 * g, n)
    if min(b, d) < 1 or not ok(p, 2) or p == 0 or p < -20: return None
    sp = R.choice(["deer", "geese", "trout", "foxes", "seals", "wild horses"]); T_ = f"A population of {n} {sp} has {b} births, {d} deaths, {i} arrivals from other places, and {e} departures in a year."; w = R.randrange(2); why = f"Change: $({b} + {i}) - ({d} + {e}) = {g}$."
    if w: return whole(R, f"{T_} How many {sp} are there at the end of the year?", n + g, [n + b - d, n + b + i, n - g, n + b + i + e - d], why + f" ${n} {'+' if g > 0 else '-'} {abs(g)} = {n + g}$.")
    f = lambda x: ("It grows by " if x > 0 else "It falls by ") + n_(abs(x)) + "%"; o = [x for x in dict.fromkeys([-p, F(100 * (b - d), n), F(100 * (b + i), n), p * 2, p / 2, 10 * p if abs(p) < 10 else p / 10]) if x != p and x and ok(x, 3)]
    return mc(f"{T_} By what percent does it change?", f(p), [f(x) for x in o[:3]], why + f" $\\frac{{{g}}}{{{n}}} \\cdot 100\\% = {n_(p)}\\%$.") if len(o) > 2 else None
@tpl("v32_seventy", 1)
def _(R):
    r = R.choice([F(1, 2), F(7, 10), 1, F(7, 5), 2, F(5, 2), F(7, 2), 4, 5, 7, 10, 14]); t = 70 / F(r); w = R.randrange(3); pl = R.choice(["A population of bacteria-eating worms" if r > 5 else "A country", "A city", "A herd of wild horses", "A population of rabbits", "A town"]); n = R.choice([2000, 5000, 20000, 30000, 100000])
    if not ok(t, 3): return None
    if w == 0: return an(R, f"{pl} grows by {n_(r)}% a year. In how many years does its number double? Use the rule of 70.", t, [70 * F(r), 100 / F(r), t / 2, 2 * t], f"$\\frac{{70}}{{{n_(r)}}} = {n_(t)}$.", " years")
    if w == 1: return an(R, f"{pl} doubles its number in {n_(t)} years. What is its growth rate? Use the rule of 70.", r, [t, 2 * F(r), F(r) / 2, 100 / t], f"$\\frac{{70}}{{{n_(t)}}} = {n_(r)}\\%$ a year.", "% a year")
    k = R.choice([2, 3]); return an(R, f"{pl} has {n} individuals and grows by {n_(r)}% a year. How many will there be in {n_(t * k)} years? Use the rule of 70.", n * 2 ** k, [n * 2 * k if k == 3 else n * 2, n * (k + 1), n * 2 ** (k + 1), n * 2 ** (k - 1)], f"The number doubles in $\\frac{{70}}{{{n_(r)}}} = {n_(t)}$ years, so it doubles {k} times: ${n} \\cdot 2^{k} = {n * 2 ** k}$.")
@tpl("v32_dens", 1)
def _(R):
    d = R.choice([2, 3, 4, 5, 6, 8, 12, 15, 20, 25, 40]); a = R.choice([5, 8, 10, 12, 20, 25, 30, 40, 50, 80]); sp, u = R.choice([("elk", "km²"), ("owls", "km²"), ("turtles", "hectares"), ("voles", "hectares"), ("pine trees", "hectares"), ("wolves", "hundreds of km²")]); w = R.randrange(3); one = {"km²": "km²", "hectares": "hectare", "hundreds of km²": "100 km²"}[u]; n = d * a; a_ = f"{a} {u}" if "hund" not in u else f"{a * 100} km²"
    if w == 0: return an(R, f"{n} {sp} live in an area of {a_}. What is the density of the population?", d, [F(a, d), n - a if n > a else n, 2 * d, n], f"$\\frac{{{n}}}{{{a}}} = {d}$.", f" per {one}")
    if w == 1: return an(R, f"The density of {sp} in a reserve is {d} per {one}. The reserve has an area of {a_}. How many {sp} live there?", n, [a + d, F(a, d), 10 * n, n - d], f"${d} \\cdot {a} = {n}$.")
    if "trees" in sp: return None   # trees cannot move
    k = R.choice([F(1, 2), F(4, 5), F(3, 4)]); return an(R, f"{n} {sp} live in an area of {a_}. Houses are built on a part of it, and {n_(100 * (1 - k))}% of the area is lost. All the {sp} move to the rest. What is the new density?", d / k, [d, d * k, d * (2 - k) if k != F(1, 2) else 3 * d, d / k + d], f"${n_(k)} \\cdot {a} = {n_(a * k)}$ {u} are left: $\\frac{{{n}}}{{{n_(a * k)}}} = {n_(d / k)}$.", f" per {one}") if ok(d / k, 3) else None
@tpl("v32_graph", 2)
def _(R):
    K_ = R.choice([200, 400, 500, 600, 800, 1000]); q = [F(5, 100), F(15, 100), F(40, 100), F(72, 100), F(92, 100), 1, F(98, 100), F(101, 100)]; v = [round(K_ * x) for x in q]; sp = R.choice(["rabbits on an island", "deer in a valley", "duckweed plants in a pond", "sheep on a new pasture", "beetles in a jar with flour"]); w = R.randrange(3); u = R.choice(["years", "years", "months"]); tb = f"The table shows the number of {sp}.\n\n| time, {u} | " + " | ".join(str(i * 2) for i in range(8)) + " |\n|" + "---|" * 9 + "\n| number | " + " | ".join(map(str, v)) + " |\n\n"
    if w == 0: return an(R, tb + "What is the carrying capacity for this population, approximately?", K_, [v[2], v[3], 2 * K_, v[1]], f"The number stops growing at about {K_}.")
    gr = [v[i + 1] - v[i] for i in range(7)]; i = gr.index(max(gr))
    if w == 1: return mc(tb + "When does the population grow the fastest?", f"Between {2 * i} and {2 * i + 2} {u}", [f"Between {a} and {a + 2} {u}" for a in (0, 2, 8, 10, 12) if a != 2 * i][:4], f"In this period the number grows by ${v[i + 1]} - {v[i]} = {gr[i]}$, more than in any other. Growth is the fastest when the number is near one half of the carrying capacity.")
    return mc(tb + f"Why does the number hardly change after {10} {u}?", "Limited resources make the birth and death rates about equal", ["There are no births and no deaths any more", "The resources have become unlimited", "All the individuals have left"], "The population has reached the carrying capacity. Individuals are still born and still die.", key=f"why{sp}")
@tpl("v32_over", 3)
def _(R):
    k = R.choice([300, 400, 500, 800, 1000, 1200, 2000]); p = R.choice([20, 25, 40, 50, 60, 75]); m = R.choice([30, 40, 50, 60, 70, 75, 80]); pk = k * (100 + p) // 100; lo = F(pk * (100 - m), 100); w = R.randrange(2); sp = R.choice(["reindeer", "deer", "goats", "sheep", "moose"])
    if lo.denominator > 1 or lo >= k: return None
    T_ = f"An island can feed {k} {sp}. Without predators their number overshoots this limit by {p}% and then falls by {m}% in one hard winter."
    if w: return whole(R, f"{T_} How many {sp} are left?", int(lo), [k * (100 - m) // 100, pk - k, pk * m // 100, k - m], f"The peak: $\\frac{{{100 + p}}}{{100}} \\cdot {k} = {pk}$. After the winter: $\\frac{{{100 - m}}}{{100}} \\cdot {pk} = {int(lo)}$.")
    q = 100 * lo / k; return an(R, f"{T_} What percent of the carrying capacity is the number after the winter?", q, [100 - m, 100 - q, m, 100 + p - m], f"The peak: {pk}. After the winter: {int(lo)}. $\\frac{{{int(lo)}}}{{{k}}} \\cdot 100\\% = {n_(q)}\\%$.", "%") if ok(q, 3) and q != 100 - m else None
sets1("v32_limit", 1, """
density-dependent factors : spread of a disease in a crowded herd ; competition for food ; lack of nesting places ; predators that turn to the most common prey
density-independent factors : a hurricane ; a hard frost in spring ; a forest fire ; a volcanic eruption
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v32_deck", 2, """
What is the carrying capacity of a habitat? | The largest number of individuals that it can support for a long time | The number of individuals that are born in a year ;; The largest number that was ever counted ;; The number of species in the habitat | It depends on food, water, space, and other resources.
What usually follows when a population overshoots the carrying capacity by much? | Resources run short, and the population falls sharply | The population grows even faster ;; The carrying capacity rises to the new number ;; Births and deaths both stop | This fall is called dieback. Damage to the plants can lower the carrying capacity.
With unlimited food bacteria double every hour. What shape does the graph of their number have? | A J-shaped curve | An S-shaped curve ;; A straight line ;; A curve that falls to zero | This is exponential growth.
Lynx eat hares. The number of lynx reaches its peak one or two years after the number of hares. Why? | It takes time until more food leads to more young lynx | Lynx do not depend on hares ;; Hares hunt young lynx ;; Lynx grow in number only when hares are rare | After that many lynx eat many hares, and both numbers fall.
A drought halves the grass of a savanna. What happens to the carrying capacity for zebras? | It falls | It rises ;; It does not change, because it belongs to the species ;; It becomes zero for all animals | The carrying capacity changes together with the resources.
Farmers use water from deep wells and can feed many more people. Later the wells dry up. What does this show? | Technology can raise the carrying capacity, but not forever if it uses up a resource | The carrying capacity for people is fixed ;; People do not depend on water ;; Wells have no influence on the supply of food | The higher number of people depended on a resource that was not renewed.
A storm kills half of the birds of a large colony and half of the birds of a small one. What kind of factor is the storm? | A density-independent factor | A density-dependent factor ;; A biotic factor ;; A factor that acts only on large colonies | The share of dead birds does not depend on how crowded the colony is.
Fleas spread faster among crowded prairie dogs. What kind of factor is the disease? | A density-dependent factor | A density-independent factor ;; An abiotic factor ;; A factor that raises the carrying capacity | Crowding makes infection easier.
Why do managers of a reserve let hunters take some deer where wolves have disappeared? | Without predators the deer overshoot the carrying capacity and destroy the plants | Deer become predators without wolves ;; Hunting raises the birth rate of wolves ;; Deer have no influence on plants | Hunting takes over a part of the role of the wolves.
A population is at its carrying capacity. Food becomes 30% more plentiful and stays so. What is the most likely result? | The population grows to a new, higher level and then levels off | The population grows without limit ;; The population falls to zero ;; The population does not change | A new limit is reached when resources run short again.
Two populations of fish have the same number, but one lives in a pond half the size. Which one is likely to feel competition first? | The one in the smaller pond, because its density is higher | The one in the larger pond, because there is more water ;; Both at the same time, because the numbers are equal ;; Neither, because fish do not compete | Density is the number per unit of area or volume.
""")
facts1("v32_fact", 1, "the growth of populations", """
+ The carrying capacity depends on the available resources.
+ A population can overshoot its carrying capacity for a short time.
+ Exponential growth gives a J-shaped curve.
+ Logistic growth gives an S-shaped curve.
+ Births and immigration make a population larger.
+ The rule of 70 estimates the time in which a quantity doubles.
+ Density-dependent factors act more strongly in crowded populations.
+ A dieback can follow an overshoot.
- The carrying capacity of a habitat can never change.
- A drought is a density-dependent factor.
- Deaths and emigration make a population larger.
- At the carrying capacity there are no births.
- Populations in nature grow exponentially forever.
- A growth rate of 2% a year means doubling in 2 years.
- An S-shaped curve shows growth without limits.
- Resources have no influence on the birth rate.
""")
trend1("v32_trend", 2, """
!In 1944 a few reindeer were brought to an island in the Bering Sea with much lichen and no predators. | year | - | 1944, 1957, 1963, 1966 | number of reindeer | - | 29, 1350, 6000, 42 | The population grew fast and then crashed | The population grew until the last year ;; The population stayed at the carrying capacity ;; The population fell from the beginning | The reindeer overshot the carrying capacity and destroyed the lichen that they ate | Wolves came to the island in 1957 ;; The reindeer became a new species ;; There were too few males from the start | After the lichen was gone, a hard winter killed almost the whole herd.
Different numbers of flour beetles were kept in equal jars with the same amount of flour. | beetles in the jar at the start | - | 5, 20, 50, 100, 200 | offspring per female | - | 62, 50, 31, 16, 6 | The more crowded the jar, the fewer offspring each female has | The number of offspring does not depend on the crowding ;; Each female has the most offspring in the most crowded jar ;; The offspring grow in number with the crowding up to 100 beetles | Competition for food and space lowers the birth rate | Females in crowded jars live longer and lay more eggs ;; Flour becomes more plentiful in crowded jars ;; Temperature is a density-dependent factor | The birth rate depends on the density.
""")
# ================= 3.3 human population =================
@tpl("v33_rate", 1)
def _(R):
    b, d = R.choice([8, 9, 10, 11, 12, 14, 16, 18, 20, 22, 25, 28, 30, 32, 35, 38, 40]), R.choice([5, 6, 7, 8, 9, 10, 11, 12, 13, 15]); g = F(b - d, 10); w = R.randrange(3)
    if g == 0 or abs(g) > 3: return None
    f = lambda x: ("It grows by " if x > 0 else "It falls by ") + n_(abs(x)) + "% a year"; T_ = f"A country has a crude birth rate of {b} and a crude death rate of {d} per 1000 people a year. Migration can be ignored."
    if w: return mc(f"{T_} How does its population change?", f(g), [f(x) for x in [10 * g, -g, F(b + d, 10), g / 10 if g != 1 else 2 * g]], f"$\\frac{{{b} - {d}}}{{10}} = {n_(g)}\\%$. Dividing by 10 turns “per 1000” into percent.")
    if g < 0 or not ok(70 / g, 3): return None
    return an(R, f"{T_} In how many years will its population double at this rate?", 70 / g, [F(70, b - d), 70 * g, 100 / g, 35 / g], f"The growth rate is $\\frac{{{b} - {d}}}{{10}} = {n_(g)}\\%$. The rule of 70: $\\frac{{70}}{{{n_(g)}}} = {n_(70 / g)}$.", " years")
@tpl("v33_mig", 2)
def _(R):
    n = R.choice([2, 4, 5, 8, 10, 20, 25, 40, 50]); b, d, i, e = R.randint(9, 30), R.randint(6, 12), R.choice([0, 1, 2, 3, 4, 5, 6, 8]), R.choice([0, 1, 2, 3, 4]); g = b - d + i - e; w = R.randrange(2)
    if i == e or g <= 0 or g == b - d: return None
    T_ = f"A country of {n} million people has the following yearly rates per 1000 people: {b} births, {d} deaths, {i} immigrant{'s' * (i != 1)}, {e} emigrant{'s' * (e != 1)}."
    if w: return an(R, f"{T_} What is its growth rate?", F(g, 10), [F(b - d, 10), g, F(b + i, 10), F(b - d + e - i, 10) if b - d + e > i else F(g, 20)], f"$\\frac{{({b} + {i}) - ({d} + {e})}}{{10}} = {n_(F(g, 10))}\\%$.", "% a year")
    v = g * n; return an(R, f"{T_} By how many thousand people does the population grow in a year?", v, [(b - d) * n, 10 * v, F(v, 10), (b + i) * n], f"For every 1000 people there are $({b} + {i}) - ({d} + {e}) = {g}$ more. In {n} million people there are {n * 1000} thousands: ${g} \\cdot {n * 1000} = {v * 1000}$, which is {v} thousand.", " thousand")
STG = {1: ((38, 46), (35, 45), "Both rates are high, so the population hardly grows."), 2: ((36, 45), (12, 24), "The death rate has fallen, but the birth rate is still high, so the population grows very fast."), 3: ((17, 26), (6, 10), "The birth rate is falling, and the death rate is already low, so the growth becomes slower."), 4: ((10, 12), (9, 11), "Both rates are low, so the population hardly changes.")}
@tpl("v33_stage", 2)
def _(R):
    s = R.choice([1, 2, 3, 4]); (a, b), (c, d), why = STG[s]; x, y = R.randint(a, b), R.randint(c, d)
    if s in (1, 4) and abs(x - y) > (3 if s == 1 else 2): return None
    return fixed(f"A country has a crude birth rate of {x} and a crude death rate of {y} per 1000 people. At which stage of the demographic transition is it most likely to be?", [f"Stage {i}" for i in range(1, 5)], s - 1, why)
@tpl("v33_age", 2)
def _(R):
    k = R.randrange(3); a = R.randint(*[(40, 46), (20, 24), (11, 14)][k]); c = R.randint(*[(11, 15), (33, 38), (50, 56)][k]); o = ["It will grow fast", "It will stay about the same or grow slowly", "It will fall", "It cannot change, because the shares add up to 100%"]
    return fixed(f"The table shows the age structure of a country. Migration can be ignored.\n\n| age | share of the population |\n|---|---|\n| before the reproductive age, 0–14 | {a}% |\n| reproductive age, 15–44 | {100 - a - c}% |\n| after the reproductive age, 45 and older | {c}% |\n\nWhat is likely to happen to its population in the next decades?", o, k, ["There are many children who will have children themselves. The age structure diagram has a wide base.", "The share of children is moderate, so the young replace the old. The sides of the diagram are almost vertical.", "There are few children and many old people. The diagram is narrow at the base."][k])
@tpl("v33_tfr", 2)
def _(R):
    t = R.choice([11, 12, 13, 14, 15, 16, 17, 18, 21, 25, 28, 32, 36, 41, 45, 52]); pl = R.choice(["a country", "an island state", "a region"]); k = 0 if t > 21 else 1 if t == 21 else 2; o = ["The population grows in the long run", "The population stays about the same in the long run", "The population falls in the long run", "The population doubles every year"]
    return fixed(f"The total fertility rate in {pl} with low infant mortality is {n_(F(t, 10))}. It stays at this level, and there is no migration. What follows?", o, k, f"The replacement level is about 2.1 children per woman. {n_(F(t, 10))} is {'above it' if k == 0 else 'this level' if k == 1 else 'below it'}." + (" The number can still grow for some time if there are many young people." if k == 2 else ""))
deck1("v33_deck", 2, """
Why is the replacement level of fertility a little more than 2? | Some children die before they can have children of their own | Each family needs three children to keep the number ;; More women than men are born ;; People live longer than before | In countries with high infant mortality the replacement level is even higher.
Girls in a country begin to go to school for more years. How does the total fertility rate usually change? | It falls | It rises ;; It does not change ;; It falls only if the death rate rises | Educated women marry later, have more opportunities to work, and know more about family planning.
Why does the death rate fall first in the demographic transition? | Food, clean water, and medicine improve before families become smaller | Families become smaller before medicine improves ;; People move to other countries ;; The birth rate rises at the same time | The number of children that families want changes more slowly.
A country has a fertility rate of 1.9, but its population still grows. There is no migration. Why? | Many people are at a young age and have children now | The death rate is higher than the birth rate ;; A rate of 1.9 is above the replacement level ;; Old people have more children | This is population momentum.
Infant mortality in a poor country falls. What usually happens to the fertility rate after some years? | It falls, because parents expect more of their children to survive | It rises, because more women die ;; It becomes equal to the death rate ;; It does not change, because the two are not connected | Fewer births are needed for the same number of grown children.
Which age structure diagram belongs to a country with fast growth? | One with a wide base and a narrow top | One with a narrow base and a wide middle ;; One with sides that are almost vertical ;; One with a base as narrow as its top | There are many more children than adults.
What did Malthus claim? | The human population can grow faster than the supply of food | The human population never grows ;; Food production always grows faster than the population ;; People do not need natural resources | He expected hunger to limit the population.
Which factor slows the growth of the human population as a density-dependent one? | The spread of an infectious disease in a crowded city | A tsunami ;; A heat wave ;; A volcanic eruption | It acts more strongly where people live close to each other.
Japan and Germany have many old people and few children. Which problem do they face? | Few workers for each retired person | Too few schools for the many children ;; A very fast growth of the population ;; A very high infant mortality | Pensions and care for the old have to be paid by fewer workers.
What is typical of a country that has just entered Stage 2 of the demographic transition? | Fast growth of the population | A falling population ;; Low birth and death rates ;; A high death rate together with a low birth rate | The death rate has fallen, and the birth rate is still high.
Two countries have the same growth rate of 1%. One has 10 million people, and the other 100 million. What is true? | The second one adds ten times as many people a year | Both add the same number of people ;; The first one doubles faster ;; The second one doubles ten times faster | The doubling time is the same, 70 years, but 1% of a larger number is larger.
""")
facts1("v33_fact", 1, "the human population", """
+ The total fertility rate is the average number of children a woman has in her life.
+ The replacement level of fertility is about 2.1 in developed countries.
+ Education of women usually lowers the birth rate.
+ A wide base of the age structure diagram means fast growth.
+ Access to family planning lowers the fertility rate.
+ The death rate falls before the birth rate in the demographic transition.
+ The growth rate in percent is the birth rate minus the death rate, both per 1000, divided by 10.
+ Industrialized countries usually have a lower infant mortality.
- The total fertility rate is the number of births per 1000 people.
- A country with a narrow base of the age structure diagram grows the fastest.
- High infant mortality usually goes together with a low birth rate.
- In Stage 1 of the demographic transition the population grows very fast.
- In Stage 4 both the birth and the death rate are high.
- Better medicine raises the crude death rate of children.
- Migration never changes the population of a country.
- A fertility rate of 1.5 makes the population grow in the long run.
""")
terms1("v33_term", 1, """
crude birth rate = the number of births per 1000 people in a year
crude death rate = the number of deaths per 1000 people in a year
total fertility rate = the average number of children that a woman has in her life
infant mortality rate = the number of deaths of children under one year per 1000 live births
doubling time = the time in which a population becomes twice as large
replacement level = the fertility at which a population keeps its size in the long run
life expectancy = the average number of years that a newborn can expect to live
population momentum = growth that goes on after fertility has fallen, because many people are young
""")
comp1("v33_comp", 2, """
The table shows the crude birth rate of several countries. | crude birth rate | per 1000 people | 0 | country A : 8-12 ; country B : 14-20 ; country C : 24-30 ; country D : 32-40 ; country E : 42-48
The table shows the population of the regions of a country. | +population | million | 0 | the north : 4-12 ; the south : 15-30 ; the coast : 30-60 ; the mountains : 1-4 ; the capital : 10-20
""")
trend1("v33_trend", 2, """
The table shows data for five countries. | average number of school years of women | years | 2, 5, 8, 11, 14 | total fertility rate | children | 6.2, 4.7, 3.3, 2.2, 1.6 | The more years women go to school, the fewer children they have on average | The more years women go to school, the more children they have ;; The fertility rate does not depend on school years ;; The fertility rate is the lowest at 8 school years | Educated women marry later and have more choices in work and family planning | School lowers the life expectancy of women ;; Women without school live in cities ;; Children are born only after the end of school in every country | This connection is found in many countries.
The table shows the crude death rate of a country during its industrialization. | year | - | 1820, 1860, 1900, 1940, 1980 | crude death rate | per 1000 | 38, 31, 20, 13, 9 | The death rate fell during the whole time | The death rate rose until 1900 ;; The death rate did not change ;; The death rate fell only after 1940 | Clean water, more food, and better medicine | A falling supply of food ;; A rising birth rate alone ;; A rising share of very old people | The birth rate usually falls later.
""")

# ================= 4.1 plate tectonics =================
sets1("v41_bound", 1, """
divergent boundary : a mid-ocean ridge ; a rift valley in East Africa ; new ocean floor that forms from magma ; the spreading center under Iceland
convergent boundary : a deep ocean trench ; the Himalayas ; a chain of volcanic islands next to a trench ; the Andes along the coast of South America
transform boundary : the San Andreas Fault ; two plates that slide past each other ; a place with many earthquakes and almost no volcanoes
hotspot : the Hawaiian Islands in the middle of a plate ; a chain of old volcanoes that leads away from an active one ; the heat under Yellowstone
""", "Which of these is connected with this kind of place: {}?", "Which of these is **not** connected with this kind of place: {}?", "With which kind of place is this connected: {}?")
deck1("v41_deck", 2, """
Two continental plates collide. What forms? | High folded mountains | A deep ocean trench with volcanic islands ;; A mid-ocean ridge ;; A new ocean | Both plates are too light to sink, so the rock is folded and lifted.
An oceanic plate meets a continental plate. Which one sinks, and why? | The oceanic plate, because it is denser | The continental plate, because it is thicker ;; The continental plate, because it is older ;; Neither, because plates do not move | This is subduction. It makes a trench and volcanoes.
What moves the tectonic plates? | Slow movement of hot rock in the mantle | The pull of the Moon on the oceans ;; Winds at the surface ;; The melting of glaciers | Heat from inside the Earth drives convection and the sinking of cold plates.
Why are there many earthquakes at a transform boundary? | The plates stick, stress builds up, and then they slip suddenly | Magma flows out evenly all the time ;; One plate melts under the other ;; The plates move apart without friction | The energy that was stored in the rock is released.
Maps of plate boundaries help to find places with a high risk. Of what? | Earthquakes and volcanic eruptions | Hurricanes ;; Droughts ;; Acid rain | Most earthquakes and volcanoes lie along the edges of plates.
Fossils of the same land reptile are found in South America and Africa. What is the best explanation? | The continents were once joined | The reptiles swam across the ocean ;; The same species formed twice ;; The fossils were carried by wind | The continents have moved apart since then.
The rock of the ocean floor is the youngest at the mid-ocean ridge and gets older away from it. Why? | New crust forms at the ridge and moves to both sides | Old crust rises at the ridge ;; The sea washes the rock away from the ridge ;; The ridge is a transform boundary | This is evidence for the spreading of the sea floor.
In a chain of volcanic islands only the last one is active, and the others are older the farther away they are. What does this show? | The plate moves over a hotspot | The hotspot is at a transform boundary ;; The islands swim on the water ;; The volcanoes light each other one after another | The hotspot stays, and the plate carries the old volcanoes away.
Soil near a volcano is often very fertile. Why? | Weathered ash and lava give it many minerals | Lava keeps the soil hot all year ;; There are no plants near volcanoes ;; Ash contains seeds | This is one reason why people live near volcanoes in spite of the danger.
An earthquake happens under the floor of the ocean and lifts it suddenly. What is the danger for the coast? | A tsunami | A tornado ;; A thermal inversion ;; A flood caused by melting snow | The water above the floor is moved and runs to the shore as a wave.
How can a large volcanic eruption cool the climate for a year or two? | Sulfur compounds in the stratosphere reflect sunlight | Lava takes heat from the air ;; Carbon dioxide from the volcano reflects sunlight ;; The Earth moves away from the Sun | The particles fall out after a few years, and the cooling ends.
""")
facts1("v41_fact", 1, "plate tectonics", """
+ New oceanic crust forms at divergent boundaries.
+ Subduction zones have deep trenches and volcanoes.
+ Most earthquakes happen near the edges of plates.
+ Oceanic crust is denser than continental crust.
+ The plates move a few centimeters a year.
+ A hotspot can lie far from the edge of a plate.
+ Island arcs form where one oceanic plate sinks under another.
+ The lithosphere is broken into plates that lie on the softer asthenosphere.
- The plates move several kilometers a year.
- Volcanoes are typical of transform boundaries.
- Continental crust is denser than oceanic crust.
- The Himalayas formed at a divergent boundary.
- Earthquakes happen only on the floor of the ocean.
- The continents have always been at the same places.
- The core of the Earth is the coldest part of the planet.
- At a mid-ocean ridge the plates move toward each other.
""")
@tpl("v41_speed", 2)
def _(R):
    v = R.choice([1, 2, F(5, 2), 3, 4, 5, 6, 8, 10]); t = R.choice([1, 2, 4, 5, 8, 10, 15, 20, 30, 40, 50, 60]); d = v * t * 10; w = R.randrange(3); ps = R.choice(["A plate moves", "A plate with a chain of volcanic islands moves", "The floor of an ocean moves away from a ridge"])
    if w == 0: return an(R, f"{ps} at {n_(v)} cm a year. How far does it move in {t} million years? (1 km = 100,000 cm)", d, [10 * d, F(d, 10), F(d, 100), 2 * d], f"${n_(v)} \\cdot {t}\\,000\\,000 = {n_(v * t * 1000000)}$ cm, which is ${n_(d)}$ km. At 1 cm a year it is 10 km in a million years.", " km")
    if w == 1: return an(R, f"{'An island' if 'islands' in ps else 'A rock on the ocean floor'} formed at {'a hotspot' if 'islands' in ps else 'a ridge'} {t} million years ago and is now {n_(d)} km away from it. How fast did the plate move on average? (1 km = 100,000 cm)", v, [10 * F(v), F(v, 10) if v != 10 else 100, 2 * F(v), F(d, 1)], f"$\\frac{{{n_(d)} \\cdot 100\\,000}}{{{t}\\,000\\,000}} = {n_(v)}$ cm a year.", " cm a year")
    return an(R, f"{ps} at {n_(v)} cm a year. How long does it take to move {n_(d)} km? (1 km = 100,000 cm)", t, [10 * t, F(t, 10), 2 * t, 100 * t], f"$\\frac{{{n_(d)} \\cdot 100\\,000}}{{{n_(v)}}} = {n_(F(t * 1000000))}$ years, which is {t} million years.", " million years")
@tpl("v41_rich", 2)
def _(R):
    a = R.choice([4, 5, F(11, 2), 6]); k = R.choice([1, 2]); w = R.randrange(2)
    if w: return mc(f"An earthquake has a magnitude of {n_(a + k)}, and another one has {n_(a)}. How many times as great is the movement of the ground in the first one? One unit of magnitude means a factor of 10.", f"{10 ** k} times", [f"{k if k > 1 else 2} times", f"{10 * k if k > 1 else 100} times", f"{10 ** (k + 1) if k > 1 else 1000} times"], f"$10^{k} = {10 ** k}$.")
    return mc(f"The movement of the ground in an earthquake of magnitude {n_(a)} is taken as 1. In another earthquake it is {10 ** k} times as great. What is the magnitude of the second one? One unit of magnitude means a factor of 10.", n_(a + k), [n_(a * 10 ** k) if k == 1 else n_(a + 1), n_(a + 3), n_(a - k)], f"${10 ** k} = 10^{k}$, so the magnitude is greater by {k}.")
comp1("v41_comp", 1, """
Seismologists counted the earthquakes of magnitude 4 and more in one year. | +number of earthquakes | - | 0 | a transform boundary : 60-120 ; a subduction zone : 150-300 ; a mid-ocean ridge : 40-80 ; the middle of a plate : 2-8
The table shows the speed of several plates. | speed | cm a year | 1 | plate K : 1-3 ; plate L : 4-6 ; plate M : 7-10 ; plate N : 2-4
""")
trend1("v41_trend", 2, """
Samples of rock were taken from the floor of the Atlantic Ocean at different distances from the ridge. | distance from the ridge | km | 0, 200, 500, 1000, 1600 | age of the rock | million years | 0.5, 11, 28, 56, 90 | The farther from the ridge, the older the rock | The farther from the ridge, the younger the rock ;; All the rock has the same age ;; The oldest rock lies at the ridge | New crust forms at the ridge and moves away from it | The ridge is a place where old plates sink ;; The water is colder near the ridge ;; Sediments make the rock younger | The sea floor spreads from the ridge to both sides.
Islands of a volcanic chain were dated. The distance is measured from the active volcano. | distance | km | 0, 180, 300, 500, 600 | age of the island | million years | 0.4, 1.8, 3.4, 4.8, 5.6 | The age of the islands grows with the distance from the active volcano | The islands become younger with the distance ;; The islands have the same age ;; The age does not depend on the distance | The plate moves over a hotspot and carries the old volcanoes away | The volcanoes erupt all at the same time ;; Waves carry the islands away from each other ;; A trench opens under the active volcano | The hotspot itself stays at about the same place.
""")
# ================= 4.2 soil =================
def texture(s, c):
    """The class of a soil from its percent of sand and clay (rules of the USDA)."""
    i = 100 - s - c
    if i + 1.5 * c < 15: return "sand"
    if i + 1.5 * c >= 15 and i + 2 * c < 30: return "loamy sand"
    if 7 <= c < 20 and s > 52 and i + 2 * c >= 30 or c < 7 and i < 50 and i + 2 * c >= 30: return "sandy loam"
    if 7 <= c < 27 and 28 <= i < 50 and s <= 52: return "loam"
    if i >= 50 and 12 <= c < 27 or 50 <= i < 80 and c < 12: return "silt loam"
    if i >= 80 and c < 12: return "silt"
    if 20 <= c < 35 and i < 28 and s > 45: return "sandy clay loam"
    if 27 <= c < 40 and 20 < s <= 45: return "clay loam"
    if 27 <= c < 40 and s <= 20: return "silty clay loam"
    if c >= 35 and s > 45: return "sandy clay"
    if c >= 40 and i >= 40: return "silty clay"
    return "clay"
RULE = {"sand": "sand over 90%, clay under 7%", "loam": "sand 30–50%, silt 30–50%, clay 10–25%", "clay": "clay over 45%, silt under 35%", "silt loam": "silt 55–75%, clay under 25%", "sandy loam": "sand 55–75%, clay under 18%"}
def inside(nm, s, i, c): return {"sand": s > 90 and c < 7, "loam": 30 <= s <= 50 and 30 <= i <= 50 and 10 <= c <= 25, "clay": c > 45 and i < 35, "silt loam": 55 <= i <= 75 and c < 25, "sandy loam": 55 <= s <= 75 and c < 18}[nm]
@tpl("v42_text", 2)
def _(R):
    s = R.randrange(5, 95); c = R.randrange(3, 75); i = 100 - s - c
    if i < 3: return None
    hit = [n for n in RULE if inside(n, s, i, c)]
    if len(hit) != 1 or texture(s, c) != hit[0]: return None
    m = R.choice([50, 100, 200]); v = [F(m * x, 100) for x in (s, i, c)]; w = R.randrange(2); o = [x for x in RULE if x != hit[0]]
    tb = "| kind of soil | content |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in RULE.items()) + "\n\n"; st = f"Students shook soil with water in a jar and let it settle. Out of {m} mL of soil there were {n_(v[0])} mL of sand, {n_(v[1])} mL of silt, and {n_(v[2])} mL of clay." if w else f"A sample of soil contains {s}% of sand, {i}% of silt, and the rest is clay."
    return mc(tb + st + " Which kind of soil is it?", up(hit[0]), [up(x) for x in R.sample(o, 3)], f"Sand {s}%, silt {i}%, clay {c}%. This fits only one row: {RULE[hit[0]]}.")
@tpl("v42_pct", 1)
def _(R):
    t = R.choice([40, 50, 60, 80, 100, 120, 150, 200, 250]); a, b = R.choice([20, 25, 30, 40, 50, 60]), R.choice([10, 15, 20, 25, 30]); x, y = F(t * a, 100), F(t * b, 100); z = t - x - y
    if z <= 0 or x.denominator > 1 or y.denominator > 1 or len({x, y, z}) < 3: return None
    nm = R.sample(["sand", "silt", "clay"], 3); w = R.randrange(2); p = 100 - a - b; T_ = f"Dry soil with a mass of {t} g was passed through sieves. It contained {n_(x)} g of {nm[0]} and {n_(y)} g of {nm[1]}. The rest was {nm[2]}."
    if w: return an(R, f"{T_} What percent of the soil is {nm[2]}?", p, [a, b, 100 - p, z if z != p else a + 5], f"${t} - {n_(x)} - {n_(y)} = {n_(z)}$ g. $\\frac{{{n_(z)}}}{{{t}}} \\cdot 100\\% = {p}\\%$.", "%")
    return an(R, f"{T_} What percent of the soil is {nm[0]}?", a, [b, p, 100 - a, x if x != a else a + 15], f"$\\frac{{{n_(x)}}}{{{t}}} \\cdot 100\\% = {a}\\%$.", "%")
@tpl("v42_eros", 2)
def _(R):
    d = R.choice([10, 12, 15, 18, 20, 24, 25, 30]); r = R.choice([F(1, 2), F(3, 5), F(4, 5), 1, F(3, 2), 2, F(5, 2), 3]); g = R.choice([0, F(1, 10), F(1, 5)]); n = r - g; t = d * 10 / F(n); w = R.randrange(2)
    if g and w or not ok(t, 3) or n <= 0: return None
    if g: return an(R, f"A field has {d} cm of topsoil. Every year erosion removes {n_(r)} mm of it, and {n_(g)} mm of new soil form. In how many years will the topsoil be gone?", t, [d * 10 / F(r), F(d) / n, d * 10 / (r + g), 2 * t], f"The net loss is ${n_(r)} - {n_(g)} = {n_(n)}$ mm a year. {d} cm = {d * 10} mm: $\\frac{{{d * 10}}}{{{n_(n)}}} = {n_(t)}$.", " years")
    if w: return an(R, f"A field loses {n_(r)} mm of topsoil a year. What thickness is lost in {R.choice([20])} years?", 2 * F(r), [20 * F(r), F(r) / 5, F(r), 4 * F(r)], f"$20 \\cdot {n_(r)} = {n_(20 * F(r))}$ mm, which is ${n_(2 * F(r))}$ cm.", " cm")
    return an(R, f"A field has {d} cm of topsoil and loses {n_(r)} mm a year. New soil forms so slowly that it can be ignored. In how many years will the topsoil be gone?", t, [F(d) / F(r), 2 * t, d * F(r), t / 4], f"{d} cm = {d * 10} mm: $\\frac{{{d * 10}}}{{{n_(r)}}} = {n_(t)}$.", " years")
@tpl("v42_perm", 1)
def _(R):
    so = R.sample([("gravel", 90, 99), ("coarse sand", 60, 80), ("fine sand", 35, 50), ("loam", 15, 25), ("silt", 6, 10), ("clay", 1, 3)], 4); v = [R.randint(a, b) for _, a, b in so]; w = R.randrange(3); tb = "100 mL of water were poured on equal columns of dry soil. The table shows how much water had run through after ten minutes.\n\n| soil | water, mL |\n|---|---|\n" + "\n".join(f"| {a[0]} | {x} |" for a, x in zip(so, v)) + "\n\n"; hi, lo = v.index(max(v)), v.index(min(v)); nm = [up(a[0]) for a in so]
    if w == 0: return fixed(tb + "Which soil has the highest permeability?", nm, hi, f"Water runs through {so[hi][0]} the fastest: {v[hi]} mL.")
    if w == 1: return fixed(tb + "Which soil would be the best bottom layer for a pond that should hold its water?", nm, lo, f"Water runs through {so[lo][0]} the slowest: only {v[lo]} mL.")
    return fixed(tb + "In which soil will a chemical that was spilled on the surface reach the groundwater first?", nm, hi, f"The chemical moves down with the water, and the water moves the fastest in {so[hi][0]}.")
sets1("v42_hor", 1, """
O horizon : fallen leaves and humus on the surface ; the layer with the most decaying matter
A horizon : topsoil, where minerals and humus are mixed ; the dark layer with most of the roots, under the leaf litter
E horizon : a pale layer from which water has washed out clay and minerals ; the zone of leaching
B horizon : subsoil that collects minerals washed down from above ; the layer where iron and clay build up
C horizon : broken pieces of the parent rock ; the layer just above the solid bedrock
""", "Which of these describes the {}?", "", "Which soil horizon does this describe: {}?")
order1("v42_order", 2, """
the soil horizons from the surface down | O horizon ; A horizon ; E horizon ; B horizon ; C horizon ; bedrock | The leaf litter is at the top, and the solid rock is at the bottom.
the soils from the largest to the smallest particles | gravel ; sand ; silt ; clay | The smaller the particles, the slower water passes between them.
the formation of soil on bare rock | rock breaks into pieces through frost and water ; lichens and mosses settle on the pieces ; dead matter mixes with the minerals ; larger plants grow roots into the thin soil ; clear horizons develop | It takes hundreds of years to form a few centimeters.
""")
deck1("v42_deck", 2, """
Why does clay hold more water than sand? | Its particles are very small and have a large total surface | Its particles are large and round ;; Water passes through it fast ;; It contains no pores at all | Water clings to the surfaces of the small particles.
Which soil is the best for most crops? | Loam | Pure sand ;; Pure clay ;; Gravel | It holds water and nutrients, and water and air can still move in it.
A farmer removes trees along the edge of a field on a windy plain. What is the likely result? | More erosion of the topsoil by wind | Less erosion, because roots no longer loosen the soil ;; A thicker topsoil ;; More humus | Rows of trees slow the wind. They are called windbreaks.
How do plant roots reduce erosion? | They hold the soil together | They turn soil into rock ;; They stop the rain ;; They make the soil heavier with iron | Bare soil is washed or blown away easily.
Why is soil treated as a resource that is hard to renew? | It forms much more slowly than it can be lost | It cannot form at all now ;; It is made only by volcanoes ;; It is used up by decomposers | A few centimeters take hundreds of years.
A soil test shows a pH of 4.5. What can a farmer add to raise it? | Lime, which is calcium carbonate | Sulfur ;; Pine needles ;; Table salt | Lime neutralizes the acid.
Water stands on a field for days after rain. Which soil is it most likely to be? | Clay | Coarse sand ;; Gravel ;; Sandy loam | Water passes through clay very slowly.
Which soil will need water the most often in a dry summer? | Sandy soil | Clay soil ;; Loam with much humus ;; Silty clay | Water runs through sand fast and is not held.
Why does erosion of fields harm rivers? | Soil particles make the water cloudy and carry nutrients and pesticides into it | Soil makes the water clearer ;; Soil takes salt out of the water ;; Soil stops the growth of algae by adding oxygen | Sediment also covers the eggs of fish.
Which change shows that humus was added to a sandy soil? | It holds more water and nutrients | It holds less water ;; Its particles become larger ;; Its pH becomes 14 | Organic matter acts like a sponge.
What do chemical and physical weathering have in common? | Both break down rock | Both need living plants ;; Both make new bedrock ;; Both happen only in deserts | Physical weathering breaks rock into pieces, and chemical weathering changes its minerals.
Wetlands and soil filter water on its way down. Why does this protect groundwater? | Particles and some pollutants are held in the soil | Soil adds new pollutants to make the water safe ;; Water does not move through soil ;; Soil turns water into ice | Filtration by soil is a reason to keep it healthy.
""")
facts1("v42_fact", 1, "soil", """
+ Sand particles are larger than silt particles, and silt particles are larger than clay particles.
+ Water passes faster through sand than through clay.
+ Topsoil contains more organic matter than subsoil.
+ Climate, parent rock, living things, slope, and time influence the formation of soil.
+ Erosion by wind and water can move soil into rivers.
+ A cover of plants protects soil from erosion.
+ Loam contains sand, silt, and clay.
+ Worms and fungi make soil more fertile.
- Clay particles are the largest particles of soil.
- Water passes faster through clay than through sand.
- The B horizon lies on the surface.
- Soil forms within a few weeks.
- Bare soil loses less topsoil than soil under grass.
- Sand holds more nutrients than clay.
- Porosity is the percent of clay in the soil.
- Living things have no role in the formation of soil.
""")
trend1("v42_trend", 2, """
Rain of the same strength fell on plots with different cover of plants. The soil in the runoff was collected. | ground covered by plants | % | 0, 20, 40, 70, 100 | soil that was lost | kg per plot | 48, 30, 17, 5, 1 | The more plants cover the ground, the less soil is lost | The more plants cover the ground, the more soil is lost ;; The loss does not depend on the plants ;; The loss is the greatest at 40% of cover | Leaves slow the rain drops, and roots hold the soil | Plants make the rain stronger ;; Plants turn soil into water ;; Bare soil takes up all the water | Bare ground is hit by the drops, and its particles are washed away.
Equal pots of soil were mixed with different amounts of compost, watered, and weighed after a day. | compost in the soil | % | 0, 5, 10, 20, 30 | water held by the soil | g | 90, 118, 142, 188, 230 | Soil with more compost holds more water | Soil with more compost holds less water ;; The compost has no effect ;; The soil with 5% of compost holds the most water | Organic matter has many small pores and takes up water | Compost makes the soil particles into sand ;; Compost stops the evaporation in all pots ;; Compost contains no water | Compost improves dry sandy soil.
""")
labs1("v42_lab", 3, """
Boxes with the same soil were tilted at 0, 5, 10, and 20° and watered in the same way. The mass of soil in the runoff was measured. | the slope of the box | the mass of soil in the runoff | the amount of water ;; the kind of soil | the box that is not tilted | the box at 5° ;; the box at 10° ;; the box at 20°
Radishes grew in sand, loam, clay, and the soil of the school garden, which is used every year. Their mass was measured after five weeks. | the kind of soil | the mass of the radishes | the amount of water ;; the number of seeds in a pot | the radishes in the garden soil | the radishes in sand ;; the radishes in loam ;; the radishes in clay
""")
# ================= 4.3 atmosphere, winds, seasons =================
sets1("v43_layer", 1, """
troposphere : the layer with weather and clouds ; the lowest layer, which contains most of the air ; the layer in which people live
stratosphere : the layer with most of the ozone ; the second layer, where it gets warmer with height ; the layer that absorbs most of the harmful ultraviolet light
mesosphere : the coldest layer, above the stratosphere ; the layer where most meteors burn up
thermosphere : the layer with the auroras ; the layer where very thin gas is heated to more than 1000 °C
""", "Which of these describes the {}?", "Which of these does **not** describe the {}?", "Which layer does this describe: {}?")
order1("v43_order", 1, """
the layers of the atmosphere from the ground up | troposphere ; stratosphere ; mesosphere ; thermosphere ; exosphere | The ozone layer lies in the stratosphere.
the movement of air in a Hadley cell | the Sun heats the air at the equator ; warm, moist air rises ; the air cools and its water falls as rain ; dry air moves toward 30° of latitude ; cool, dry air sinks ; air flows along the ground back to the equator | Rain falls near the equator, and deserts lie near 30°.
""")
deck1("v43_deck", 2, """
Why are many large deserts found near 30° north and south? | Dry air sinks there | Warm, moist air rises there ;; The Sun never shines directly there ;; Ocean currents carry away the soil | The air has lost its water as rain near the equator.
Why does much rain fall near the equator? | Warm, moist air rises and cools | Cold, dry air sinks ;; The ground is very high ;; Winds blow away from the sea all year | Cool air holds less water vapor, so clouds form.
What causes the seasons on the Earth? | The tilt of its axis | The change of its distance from the Sun ;; The change in the energy that the Sun gives off ;; The spots on the Sun | The hemisphere that is tilted toward the Sun gets more direct light and longer days.
Winds in the Northern Hemisphere are turned to the right. What is the cause? | The rotation of the Earth | The pull of the Moon ;; The tilt of the axis ;; The magnetic field of the Earth | This is the Coriolis effect.
Why does a square meter at the equator get more solar energy than one near a pole? | The light falls at a steeper angle and is spread over a smaller area | The equator is much closer to the Sun ;; The air at the poles is thicker because of ice ;; The Sun shines only at the equator | Near the poles the same beam covers a larger area.
Wet air from the sea meets a mountain range. Where is a desert likely to lie? | On the side away from the sea | On the side toward the sea ;; At the top of the mountains only ;; In the sea near the shore | The air loses its water while it rises. This is the rain shadow effect.
Why is the climate of a coast milder than that of a place far from the sea at the same latitude? | Water warms up and cools down slowly | The sea is always warmer than the land ;; There is no wind at a coast ;; The coast gets more sunlight | The sea cools the coast in summer and warms it in winter.
Why does the temperature fall with height in the troposphere? | The air is heated mainly from the ground | The ozone is at the top of the troposphere ;; The air gets closer to the cold Sun ;; The pressure of the air grows with height | The ground absorbs sunlight and warms the air above it.
Why does the temperature rise with height in the stratosphere? | Ozone absorbs ultraviolet light | The stratosphere is heated by volcanoes ;; Water vapor freezes there ;; The air is the densest there | The energy of the absorbed light heats the gas.
What is the connection between albedo and temperature? | Surfaces with a high albedo reflect light and stay cooler | Surfaces with a high albedo absorb light and get hotter ;; Albedo depends only on the temperature of the air ;; Dark surfaces have the highest albedo | Snow reflects most of the light, and asphalt reflects little.
On which day does the Northern Hemisphere get the most daylight? | The June solstice | The December solstice ;; The March equinox ;; The September equinox | On this day the North Pole is tilted toward the Sun the most.
""")
facts1("v43_fact", 1, "the atmosphere and climate", """
+ Nitrogen is the most common gas in the atmosphere.
+ Oxygen makes up about 21% of dry air.
+ Most of the ozone is in the stratosphere.
+ Weather happens in the troposphere.
+ Warm air can hold more water vapor than cold air.
+ The Coriolis effect is caused by the rotation of the Earth.
+ The equator gets the most solar energy per area over a year.
+ Trade winds blow toward the equator from the east.
- Carbon dioxide makes up about 20% of the atmosphere.
- Oxygen is the most common gas in the atmosphere.
- Air sinks at the equator, and this brings rain.
- The seasons are caused by the changing distance to the Sun.
- Cold air holds more water vapor than warm air.
- The ozone layer lies in the troposphere.
- The windward side of a mountain is drier than the leeward side.
- In the Southern Hemisphere summer begins in June.
""")
@tpl("v43_gas", 1)
def _(R):
    v = R.choice([50, 100, 150, 200, 250, 300, 400, 500, 800, 1000, 2000]); g, p = R.choice([("nitrogen", 78), ("oxygen", 21)]); w = R.randrange(3); pl = R.choice(["A room contains", "A balloon is filled with", "A tank is filled with", "A greenhouse contains"]); u = "L" if pl in ("A balloon is filled with", "A tank is filled with") else "m³"
    if w == 0: return an(R, f"{pl} {v} {u} of dry air. About {p}% of it is {g}. What is the volume of the {g}?", F(v * p, 100), [F(v * (100 - p), 100), F(v, p) if ok(F(v, p), 3) else None, F(v * p, 10), F(v, 100)], f"$\\frac{{{p}}}{{100}} \\cdot {v} = {n_(F(v * p, 100))}$.", f" {u}")
    c = R.choice([400, 420, 430, 450]); x = F(v * c, 1000000) * 1000
    if w == 1: return an(R, f"{pl} {v} {u} of air with {c} ppm of carbon dioxide. How many {'milliliters' if u == 'L' else 'liters'} of carbon dioxide is this? (1 {u} = 1000 {'mL' if u == 'L' else 'L'})", x, [10 * x, x / 10, 1000 * x, x / 2], f"{c} ppm means {c} parts in a million: $\\frac{{{c}}}{{1\\,000\\,000}} \\cdot {v} \\cdot 1000 = {n_(x)}$.", " mL" if u == "L" else " L") if ok(x, 3) else None
    q = F(c, 10000); return an(R, f"Air contains {c} ppm of carbon dioxide. What is this in percent?", q, [10 * q, q / 10, 100 * q], f"1% is 10,000 ppm: $\\frac{{{c}}}{{10\\,000}} = {n_(q)}\\%$.", "%")
@tpl("v43_lapse", 2)
def _(R):
    t = R.choice([8, 12, 15, 18, 20, 22, 25, 28, 30]); h = R.choice([1, 2, 3, 4, 5, 6]); h0 = R.choice([0, 0, 1]); v = t - F(13, 2) * h; f = lambda x: ("−" if x < 0 else "") + n_(abs(x)) + " °C"; wr = [t + F(13, 2) * h, v + F(13, 2), v - F(13, 2), t - F(13, 2), F(t) - h]; out = [x for x in dict.fromkeys(wr) if x != v]
    return mc(f"In the troposphere the temperature falls by about 6.5 °C per kilometer. It is {t} °C {'at sea level' if not h0 else 'in a valley at a height of 1 km'}. What is the temperature at a height of {h + h0} km?", f(v), [f(x) for x in out[:3]], f"The height changes by {h} km, so the temperature falls by ${h} \\cdot 6.5 = {n_(F(13, 2) * h)}$ °C.")
@tpl("v43_profile", 2)
def _(R):
    st = R.choice([0, 1]); hs = R.choice([[1, 4, 7, 10], [0, 3, 6, 9], [2, 5, 8, 11]]) if not st else R.choice([[22, 30, 38, 46], [20, 28, 36, 44], [25, 32, 39, 46]]); v = [20 - F(13, 2) * h for h in hs] if not st else [-54 + F(21, 10) * (h - 20) for h in hs]; v = [round(x + R.randint(-1, 1)) for x in v]; o = ["The troposphere, because it gets colder with height", "The stratosphere, because it gets warmer with height", "The stratosphere, because it gets colder with height", "The troposphere, because it gets warmer with height"]; n = lambda x: str(x).replace("-", "−"); sh = R.choice([0, 3]) if not st else 0
    return fixed("A balloon measured the temperature of the air on its way up. The heights were not recorded, but each point is higher than the one before it.\n\n| point | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|\n| temperature, °C | " + " | ".join(n(x) for x in v) + " |\n\nIn which layer was the balloon?", o, 1 if st else 0, "In the troposphere the temperature falls with height, because the ground heats the air. In the stratosphere it rises, because ozone absorbs ultraviolet light.", key=f"v43p{st}{v}")
@tpl("v43_albedo", 2)
def _(R):
    s = R.sample([("fresh snow", 80, 90), ("sand", 30, 40), ("grass", 20, 26), ("a pine forest", 9, 15), ("ocean water", 5, 8), ("asphalt", 4, 12), ("sea ice", 50, 65)], 4); v = [R.randint(a, b) for _, a, b in s]; e = R.choice([400, 500, 600, 800, 1000]); i = R.randrange(4); ab = F(e * (100 - v[i]), 100); w = R.randrange(2); tb = "| surface | albedo |\n|---|---|\n" + "\n".join(f"| {a[0]} | {x}% |" for a, x in zip(s, v)) + "\n\n"
    if w and len(set(v)) == 4: k = v.index(min(v)); return fixed(tb + "Which surface absorbs the largest part of the sunlight?", [up(a[0]) for a in s], k, f"The albedo is the part of the light that is reflected. {up(s[k][0])} reflects only {v[k]}% and absorbs {100 - v[k]}%.")
    return an(R, tb + f"{e} W/m² of sunlight fall on {s[i][0]}. How much is absorbed?", ab, [F(e * v[i], 100), e, e - v[i], F(ab, 2)], f"{v[i]}% is reflected, and {100 - v[i]}% is absorbed: $\\frac{{{100 - v[i]}}}{{100}} \\cdot {e} = {n_(ab)}$.", " W/m²") if ok(ab, 3) else None
trend1("v43_trend", 2, """
The solar energy on the ground was measured at noon on the same day of March at different latitudes. | latitude | ° N | 0, 20, 40, 60, 80 | solar energy | W/m² | 1000, 940, 765, 500, 175 | The farther from the equator, the less energy reaches a square meter | The farther from the equator, the more energy reaches a square meter ;; The energy does not depend on the latitude ;; The energy is the greatest at 40° | The light falls at a smaller angle and is spread over a larger area | The Earth is much farther from the Sun at the poles ;; The Sun gives off less light in the north ;; The night is longer everywhere except at the equator in March | On the equinox day and night are equally long everywhere, so the angle explains the difference.
Weather stations stand along a line from the sea across a mountain range. | place | - | shore, lower slope toward the sea, upper slope toward the sea, slope behind the top, plain behind the mountains | precipitation | cm a year | 95, 160, 240, 60, 22 | It rains the most on the upper slope toward the sea and the least behind the mountains | It rains the most behind the mountains ;; The precipitation is the same at all stations ;; It rains the most at the shore | Air from the sea rises and loses its water before it crosses the mountains | The plain gets less sunlight ;; The mountains stop the rotation of the Earth ;; Dry air from the plain rises over the sea | Behind the mountains dry air sinks and gets warmer. This is a rain shadow.
""")
comp1("v43_comp", 1, """
The table shows the average precipitation at several latitudes. | precipitation | cm a year | 0 | the equator : 180-260 ; 30° N : 20-50 ; 50° N : 70-110 ; 80° N : 10-25
""")
# ================= 4.4 watersheds =================
@tpl("v44_grad", 1)
def _(R):
    l = R.choice([4, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50]); g = R.choice([2, 3, 4, 5, 6, 8, 12, 15, 20, 25]); lo = R.choice([10, 50, 100, 120, 200, 350]); d = l * g; w = R.randrange(3)
    if w == 0: return an(R, f"A river begins at a height of {lo + d} m and ends {l} km farther at a height of {lo} m. What is its average gradient?", g, [F(lo + d, l), d, 2 * g, F(l, g)], f"$\\frac{{{lo + d} - {lo}}}{{{l}}} = {g}$ m per km.", " m per km")
    if w == 1: return an(R, f"A river falls by {g} m per kilometer on average. It is {l} km long and ends at a height of {lo} m. At what height does it begin?", lo + d, [d, abs(d - lo), lo + g, lo + l], f"${g} \\cdot {l} = {d}$ m, and ${lo} + {d} = {lo + d}$ m.", " m")
    return an(R, f"A river begins at a height of {lo + d} m, ends at {lo} m, and falls by {g} m per kilometer on average. How long is it?", l, [F(lo + d, g), d, 2 * l, F(l, 2)], f"$\\frac{{{lo + d} - {lo}}}{{{g}}} = {l}$ km.", " km")
@tpl("v44_rain", 2)
def _(R):
    a = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 40, 50]); h = R.choice([10, 20, 25, 30, 40, 50, 60, 80]); p = R.choice([20, 25, 30, 40, 50, 60]); w = R.randrange(3); v = a * h * 1000; T_ = f"{h} mm of rain fall on a watershed of {a} km²."; cv = " (1 km² = 1,000,000 m²)"
    if w == 0: return an(R, f"{T_} What volume of water is this?{cv}", v, [v * 10, F(v, 10), v * 1000, 2 * v], f"{h} mm = {n_(F(h, 1000))} m: ${n_(F(h, 1000))} \\cdot {a}\\,000\\,000 = {n_(v)}$ m³.", " m³") if ok(v, 3) else None
    x = F(v * p, 100)
    if w == 1: return an(R, f"{T_} {p}% of the water runs into the river. What volume is this?{cv}", x, [F(v * (100 - p), 100) if p != 50 else v, v if p != 50 else 2 * v, 10 * x, x / 10], f"The volume of the rain is ${n_(F(h, 1000))} \\cdot {a}\\,000\\,000 = {n_(v)}$ m³. $\\frac{{{p}}}{{100}}$ of it is ${n_(x)}$ m³.", " m³") if ok(x, 3) else None
    return an(R, f"{n_(x)} m³ of water ran into the river after {h} mm of rain on a watershed of {a} km². What percent of the rain was it?{cv}", p, [100 - p, F(p, 2), F(p, 10), 2 * p], f"The rain: ${n_(F(h, 1000))} \\cdot {a}\\,000\\,000 = {n_(v)}$ m³. $\\frac{{{n_(x)}}}{{{n_(v)}}} \\cdot 100\\% = {p}\\%$.", "%") if ok(x, 3) else None
@tpl("v44_disch", 1)
def _(R):
    b, h, v = R.choice([4, 5, 6, 8, 10, 12, 15, 20]), R.choice([F(1, 2), 1, F(3, 2), 2, F(5, 2), 3]), R.choice([F(1, 5), F(2, 5), F(1, 2), F(4, 5), 1, F(6, 5), F(3, 2), 2]); q = b * h * v; w = R.randrange(2)
    if not ok(q, 3): return None
    if w: return an(R, f"A stream is {b} m wide and {n_(h)} m deep, and the water moves at {n_(v)} m/s. How much water passes a point in a second?", q, [b * h, b * F(v), q / 10, b + h + v], f"${b} \\cdot {n_(h)} \\cdot {n_(v)} = {n_(q)}$ m³.", " m³")
    return an(R, f"Every second {n_(q)} m³ of water pass a point of a stream that is {b} m wide and {n_(h)} m deep. How fast does the water move?", v, [q, b * h / q, q / b, 2 * F(v)], f"$\\frac{{{n_(q)}}}{{{b} \\cdot {n_(h)}}} = {n_(v)}$ m/s.", " m/s")
sets1("v44_effect", 1, """
more runoff after a storm : paving a meadow ; cutting down a forest on a slope ; draining a wetland ; packing the soil with heavy machines
less runoff after a storm : planting trees on bare hills ; building a rain garden ; laying permeable pavement ; restoring a wetland
""", "Which of these leads to {}?", "Which of these does **not** lead to {}?", "To what does this lead: {}?")
deck1("v44_deck", 2, """
What is a watershed? | The land from which all water drains into the same river or lake | The place where a river flows into the sea ;; A building for the treatment of water ;; The deepest part of a river | Ridges and hills separate neighboring watersheds.
What separates two watersheds? | A ridge of high land | A river ;; A road ;; The border of a country | Rain on one side flows one way, and rain on the other side flows the other way.
Fertilizer is used on farms in the middle of a continent. Why does it cause a problem in the sea a thousand kilometers away? | The farms lie in the watershed of a river that flows into this sea | Fertilizer is carried as a gas by trade winds ;; The sea water flows upstream ;; Fish carry it on their skin | Runoff from the whole watershed comes together in the river.
Two watersheds get the same rain. One has steep rocky slopes, and the other has gentle slopes with forest. Where does the river rise faster? | In the steep and rocky one | In the forest ;; In both at the same time ;; In neither, because rivers do not depend on rain | Water runs off quickly where it cannot soak into the soil.
A forest in a watershed is replaced by parking lots and houses. What happens to the groundwater? | Less water reaches it | More water reaches it ;; It does not change ;; It turns into sea water at once | Water cannot soak through asphalt.
Trees are planted along the banks of a stream. What is the main benefit for the water? | Roots hold the soil, and plants take up nutrients before they reach the stream | The stream becomes wider ;; The water becomes warmer in the sun ;; The fish get more pesticides | Such a strip is called a riparian buffer. Its shade keeps the water cool.
Oil is spilled on a road at the top of a hill. Where is it likely to end up after rain? | In the stream at the lowest point of this watershed | In the watershed on the other side of the ridge ;; At the top of the hill ;; In the clouds | Runoff moves downhill within the watershed.
Which features of a watershed have to be known to predict its floods? | Its area, slope, soil, and plants | Its name and its borders on a political map ;; The color of its river ;; The number of fish species | They decide how much water runs off and how fast.
Why do rivers in a region with clay soil rise quickly after rain? | Clay lets little water soak in | Clay absorbs all the rain at once ;; Clay is found only under rivers ;; Clay makes more rain | More of the rain becomes runoff.
A dam is built on a river. What happens to the sediment that the river carries? | It settles behind the dam, and less of it reaches the delta | It passes the dam faster ;; It turns into nutrients for the turbines ;; It flows back to the source | The delta and its beaches lose their supply of sand.
What can people in the whole watershed of a bay do to help the bay? | Use less fertilizer and keep buffer strips along streams | Move the bay farther from the shore ;; Straighten all rivers so that the water gets there faster ;; Pave the banks of the rivers | What happens upstream has an effect downstream.
""")
facts1("v44_fact", 1, "watersheds", """
+ All the land drained by one river belongs to its watershed.
+ Ridges form the borders between watersheds.
+ Plants in a watershed slow down runoff.
+ Small watersheds are parts of larger ones.
+ A steep slope leads to faster runoff.
+ Pollution in the upper part of a watershed can reach the sea.
+ Soil that water passes through easily reduces runoff.
+ Cutting down forests increases erosion in a watershed.
- A watershed consists only of the river itself.
- Watersheds follow the borders of states.
- Parking lots increase infiltration.
- Water flows from one watershed to another over the ridge after each rain.
- Forests increase runoff after a storm.
- A gentle slope leads to the fastest runoff.
- Human activity has no influence on a watershed.
- Groundwater is never refilled by rain.
""")
trend1("v44_trend", 2, """
A town grew in a small watershed. After storms of equal strength the highest flow of its stream was measured. | land covered by roofs and asphalt | % | 5, 15, 30, 45, 60 | highest flow | m³/s | 4.0, 6.5, 11.0, 16.5, 23.0 | The more land is covered, the higher the peak flow | The more land is covered, the lower the peak flow ;; The peak flow does not depend on the town ;; The peak flow is the highest at 15% of covered land | Water cannot soak into the ground and runs into the stream quickly | Asphalt makes the storms stronger ;; Roofs take up most of the rain ;; The people of the town use the water of the stream during the storm | The stream rises faster and higher, and erosion of its banks grows.
Nitrate was measured in a river from its source to the sea. Farms lie along its lower half. | distance from the source | km | 10, 50, 100, 150, 200 | nitrate | mg/L | 0.5, 0.6, 2.4, 5.0, 8.2 | The nitrate rises in the part with farms | The nitrate falls toward the sea ;; The nitrate is the highest at the source ;; The nitrate does not change | Runoff from fields brings fertilizer into the river | The river takes nitrogen gas from the air near the sea ;; Fish release nitrate only near the source ;; Farms take nitrate out of the river | The river collects the runoff of its whole watershed.
""")
comp1("v44_comp", 2, """
The table shows what happened to the rain of one year in a watershed. | +water | cm | 0 | evaporation and transpiration : 40-60 ; runoff into the river : 15-35 ; infiltration into groundwater : 10-20 ; storage in the soil : 2-6
The table shows the area of the watersheds of several streams. | +area | km² | 0 | stream A : 12-30 ; stream B : 40-80 ; stream C : 90-150 ; stream D : 200-320
""")
# ================= 4.5 El Niño =================
sets1("v45_phase", 1, """
El Niño : trade winds become weak or turn around ; warm water moves east toward South America ; fewer nutrients and fewer fish off the coast of Peru ; drought in Indonesia and Australia
La Niña : trade winds are stronger than usual ; the eastern Pacific is colder than usual ; upwelling near Peru is stronger than usual ; more rain than usual in Indonesia
""", "Which of these is typical of {}?", "Which of these is **not** typical of {}?", "")
order1("v45_order", 2, """
what happens in an El Niño year | the trade winds become weaker ; warm surface water moves toward South America ; upwelling of cold water off Peru becomes weaker ; fewer nutrients reach the surface ; phytoplankton becomes scarce ; the catch of anchovies falls | The change begins with the winds and ends with the fish.
what happens off Peru in a normal year | trade winds blow from east to west ; surface water moves away from South America ; cold deep water rises near the coast ; nutrients reach the sunlit layer ; phytoplankton grows fast ; many fish find food | Upwelling makes the sea off Peru rich in fish.
""")
deck1("v45_deck", 2, """
What drives the warm surface water of the tropical Pacific to the west in a normal year? | The trade winds | The tides ;; The heat of volcanoes ;; The rotation of the Moon | The water piles up near Indonesia, where it is warm and rainy.
Why do fishers in Peru catch less in an El Niño year? | Upwelling becomes weaker, so there are fewer nutrients and less plankton | The water becomes too cold for fish ;; The fish eat too much plankton ;; The trade winds carry the fish to the west | The food chain begins with phytoplankton that needs nutrients from the deep.
What often happens in Australia and Indonesia in an El Niño year? | Drought and forest fires | Heavy floods ;; Snow at sea level ;; Stronger upwelling of cold water | The rising air and its rain move to the central and eastern Pacific.
What often happens on the coast of Peru and Ecuador in an El Niño year? | Heavy rain and floods | A long drought ;; Colder water and more fog ;; A record catch of anchovies | Warm water near the coast brings more evaporation and rain.
How often does El Niño come? | Every few years, without an exact period | Every summer ;; Once in a hundred years ;; Every full moon | The pattern comes back about every 2 to 7 years.
What is the driving factor of El Niño? | A change in winds and in the temperature of the ocean surface | A change in the tilt of the axis of the Earth ;; A hole in the ozone layer ;; An eruption of a volcano in Peru | Ocean and atmosphere act on each other.
How does El Niño affect hurricanes in the Atlantic? | There are usually fewer of them | There are always twice as many ;; They form only over land ;; They move to the poles | Stronger winds at a height tear the storms apart.
A buoy near Peru shows water that is 3 °C colder than usual, and the trade winds are strong. What is happening? | La Niña | El Niño ;; A thermal inversion ;; Ocean acidification | Strong winds push more warm water to the west, and more cold water rises.
Coral reefs in the central Pacific bleach in many El Niño years. Why? | The water becomes too warm for the algae that live in the corals | The water becomes too cold ;; The corals get too many nutrients ;; The sea level falls by 10 m | Corals lose their algae when they are stressed by heat.
Why can El Niño change the weather in places far from the Pacific? | It changes the large patterns of winds and pressure | The warm water flows around all continents in a week ;; It changes the distance to the Sun ;; It stops the rotation of the Earth | For example, the southern United States is often wetter in such winters.
""")
facts1("v45_fact", 1, "El Niño and La Niña", """
+ El Niño begins with weaker trade winds.
+ In an El Niño year the eastern tropical Pacific is warmer than usual.
+ In a La Niña year the eastern tropical Pacific is colder than usual.
+ Upwelling brings nutrients to the surface.
+ El Niño weakens the upwelling off Peru.
+ The effects of El Niño differ from place to place.
+ In a normal year the western tropical Pacific is warmer than the eastern part.
+ La Niña comes with stronger trade winds than usual.
- El Niño is caused by the burning of coal in Peru.
- In an El Niño year more nutrients rise near Peru.
- La Niña makes the eastern tropical Pacific warmer than usual.
- El Niño changes the weather only in Peru.
- In a normal year the trade winds blow from Asia to South America.
- Upwelling brings warm surface water down to the bottom.
- El Niño happens every year at the same strength.
- Fish off Peru are the most numerous in strong El Niño years.
""")
@tpl("v45_index", 2)
def _(R):
    k = R.randrange(3); v = R.choice([[14, 15, 17, 18, 20, 22, 25], [-9, -12, -14, -16, -18, -20], [-3, -2, -1, 1, 2, 3]][k]); a = F(v, 10); b = R.choice([25, 26, F(53, 2), 27]); w = R.randrange(2); f = lambda x: n_(x).replace("-", "−"); o = ["El Niño", "La Niña", "A normal year", "A rain shadow"]; T_ = "The index is the difference between the temperature of the sea surface in the central tropical Pacific and its usual value. A value of +0.5 °C or more for many months means El Niño, and −0.5 °C or less means La Niña."
    if w: return fixed(f"{T_} The index has been {'+' if a > 0 else '−'}{n_(abs(a))} °C for eight months. What is happening?", o, k, f"{'+' if a > 0 else '−'}{n_(abs(a))} °C is {['above +0.5', 'below −0.5', 'between −0.5 and +0.5'][k]}.")
    return fixed(f"{T_} The usual temperature is {n_(b)} °C. For eight months {n_(b + a)} °C has been measured. What is happening?", o, k, f"The difference is ${n_(b + a)} - {n_(b)} = {n_(a)}$ °C. It is {['above +0.5', 'below −0.5', 'between −0.5 and +0.5'][k]}.")
@tpl("v45_fish", 2)
def _(R):
    a = R.choice([2, 4, 5, 6, 8, 10, 12]); p = R.choice([40, 50, 60, 70, 75, 80]); b = F(a * (100 - p), 100); w = R.randrange(3)
    if w == 0: return an(R, f"Fishers of a coast with upwelling catch {a} million tons of anchovies in a normal year and {n_(b)} million tons in an El Niño year. By what percent does the catch fall?", p, [100 - p, F(100 * (a - b), b), a - b, F(p, 2)], f"$\\frac{{{a} - {n_(b)}}}{{{a}}} \\cdot 100\\% = {p}\\%$.", "%") if ok(b, 3) else None
    if w == 1: return an(R, f"In a normal year fishers catch {a} million tons of anchovies. In an El Niño year the catch is {p}% smaller. How much do they catch?", b, [F(a * p, 100) if p != 50 else F(a, 4), a - F(p, 100), b / 10, 2 * a - b], f"${a} \\cdot \\frac{{{100 - p}}}{{100}} = {n_(b)}$ million tons.", " million tons")
    c = R.choice([150, 200, 250, 300, 400]); return an(R, f"In a normal year fishers catch {a} million tons of anchovies. In an El Niño year the catch is {p}% smaller. A ton costs \\${c}. What is the loss of income?", F(a * p * c, 100), [b * c if p != 50 else a * c, a * c if p != 50 else 2 * a * c, F(a * p * c, 1000), F(a * p * c, 50)], f"The catch falls by ${n_(F(a * p, 100))}$ million tons: ${n_(F(a * p, 100))} \\cdot {c} = {n_(F(a * p * c, 100))}$ million dollars.", " million dollars") if ok(F(a * p * c, 100), 3) else None
@tpl("v45_table", 2)
def _(R):
    """Sea surface temperatures on both sides of the Pacific in three years."""
    kinds = {"normal": ((28, 29), (22, 23)), "El Niño": ((27, 28), (27, 28)), "La Niña": ((29, 30), (19, 20))}; o = list(kinds); R.shuffle(o); ask = R.choice(o); ys = R.sample(["A", "B", "C"], 3); ys.sort(); tb = "| year | sea near Indonesia, °C | sea near Peru, °C | trade winds |\n|---|---|---|---|\n" + "\n".join(f"| {y} | {R.randint(*kinds[k][0])} | {R.randint(*kinds[k][1])} | {dict([('normal', 'usual strength'), ('El Niño', 'weak'), ('La Niña', 'very strong')])[k]} |" for y, k in zip(ys, o)) + "\n\n"; w = R.randrange(3); at = {k: y for y, k in zip(ys, o)}; c = [f"Year {y}" for y in ys] + ["None of these years"]
    if w == 0: return fixed(tb + f"Which year was {'a normal year' if ask == 'normal' else 'a year with ' + ask}?", c, ys.index(at[ask]), {"normal": "The winds have their usual strength, and the west is warmer than the east.", "El Niño": "The winds are weak, and the sea near Peru is unusually warm.", "La Niña": "The winds are strong, and the sea near Peru is unusually cold."}[ask])
    q, k = [("In which year was the catch of fish near Peru probably the smallest?", "El Niño"), ("In which year was the upwelling near Peru probably the strongest?", "La Niña")][w - 1]; return fixed(tb + q, c, ys.index(at[k]), "Weak winds and a warm sea near Peru mean little upwelling and few nutrients." if w == 1 else "Strong winds push the surface water away from Peru, so more cold deep water rises.")
trend1("v45_trend", 2, """
The temperature of the sea surface near Peru was measured every two months during one year. | month | - | January, March, May, July, September, November | temperature | °C | 24.0, 25.2, 26.1, 26.8, 27.4, 27.9 | The sea near Peru became warmer all the time | The sea near Peru became colder all the time ;; The temperature did not change ;; The sea was the warmest in January | The trade winds became weaker, and warm water came from the west | The trade winds became stronger, and more deep water came up ;; The tilt of the axis of the Earth changed ;; Rivers brought hot water from the Andes | The sea usually gets colder there from July to September, so the warming is a sign of El Niño.
Scientists compared years with different strengths of the trade winds. | speed of the trade winds | m/s | 2, 4, 6, 8, 10 | nitrate at the surface near Peru | µmol/L | 2.0, 6.0, 12.0, 18.0, 23.0 | The stronger the trade winds, the more nitrate reaches the surface | The stronger the trade winds, the less nitrate reaches the surface ;; The nitrate does not depend on the winds ;; The nitrate is the highest when the winds are the weakest | Winds push surface water away from the coast, and deep water rich in nutrients rises | Winds carry nitrate from the fields of Asia ;; Winds kill the plankton that makes nitrate ;; Winds warm the surface water | This is upwelling. It is weak in El Niño years.
""")
comp1("v45_comp", 2, """
The table shows the rain in a city on the coast of Ecuador in several years. | rain | cm | 0 | a La Niña year : 20-40 ; a normal year : 60-90 ; a weak El Niño : 110-160 ; a strong El Niño : 280-400
The table shows the area of forest fires in Indonesia in several years. | area | thousand km² | 1 | a La Niña year : 1-3 ; a normal year : 4-8 ; a weak El Niño : 10-16 ; a strong El Niño : 24-45
""")
