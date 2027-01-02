"""AP Environmental Science, part 1: helpers (processes in order, trends in tables, comparisons) and units 1-2. English only."""
from .core import *
from . import phys
from .phys import ok
from .bio_ap import lines, semi, up, deck1, facts1, terms1, sets1, labs1, pct1, whole
import math, re
def plain(f):
    """Tons, dollars, and liters are written out up to a hundred million."""
    def g(*a, **k):
        phys.BIG = 1e8
        try: return f(*a, **k)
        finally: phys.BIG = 1e5
    return g
n_, an0 = plain(phys.n_), plain(phys.an)
def an(R, stem, v, wrong, why, unit="", **kw):
    """A numerical question. If the answer is a share, no choice is above 100%."""
    if unit == "%" and 0 < v < 100:
        v = F(v); more = [x for x in (v / 2, v * F(3, 2), (100 + v) / 2, v * F(3, 4), v * F(5, 4), (v + 50) / 2, v / 4) if x < 100 and x != v and ok(x, 3)]
        wrong = [F(x) for x in wrong if x is not None and 0 < x < 100] + R.sample(more, min(3, len(more)))
    return an0(R, stem, v, wrong, why, unit, **kw)
def then(x): return ", then ".join(x)
def order1(name, level, text):
    """process | step ; step ; step ; step | explanation. The steps are short and go in one order only."""
    rows = [(p, [y.strip() for y in s.split(" ; ")], e) for p, s, e in lines(text, 3)]
    for r in rows: assert len(r[1]) >= 4, r[0]
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(rows)); p, s, e = rows[i]; w = R.randrange(3); why = f"The order is: {then(s)}. {e}"
        if w == 0:
            out = []
            for _i in range(40):
                x = s[:]; a, b = R.sample(range(len(s)), 2); x[a], x[b] = x[b], x[a]
                if R.random() < .4: x = x[::-1]
                if x != s and x not in out: out.append(x)
            return mc(f"Which is the correct order of {p}?", up(then(s)), [up(then(x)) for x in out[:3]], why, key=f"{name}{i}o") if len(out) > 2 else None
        j = R.randrange(len(s) - 1); q, r = (s[j], s[j + 1]) if w == 1 else (s[j + 1], s[j]); o = [x for x in s if x not in (q, r)]
        if len(o) < 3: return None
        return mc(f"The question is about {p}. What comes right {'after' if w == 1 else 'before'} this: {q}?", up(r), [up(x) for x in R.sample(o, 3)], why, key=f"{name}{i}{j}{w}")
def trend1(name, level, text):
    """A story that begins with "!" has real numbers, which are not changed.
    story | x name | x unit | x values | y name | y unit | y values | what the data show | wrong ;; wrong ;; wrong | the cause | wrong ;; wrong ;; wrong | explanation"""
    rows = [(s, xn, xu, xs.split(","), yn, yu, ys.split(","), a, semi(aw), c, semi(cw), e) for s, xn, xu, xs, yn, yu, ys, a, aw, c, cw, e in lines(text, 12)]
    for r in rows: assert len(r[3]) == len(r[6]) >= 4 and len({r[7], *r[8]}) == len(r[8]) + 1 >= 4 and len({r[9], *r[10]}) == len(r[10]) + 1 >= 4, r[0]
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(rows)); s, xn, xu, xs, yn, yu, ys, a, aw, c, cw, e = rows[i]; dg = max(len(y.strip().partition(".")[2]) for y in ys); v = [float(y) for y in ys]; real = s[0] == "!"; s = s.lstrip("!"); k = R.uniform(.94, 1.06) if not real and yu not in ("pH", "-", "%") else 1
        z = [round(y * k * R.uniform(.985, 1.015), dg) if yu not in ("pH", "-") and not real else y for y in v]; sg = lambda q: [(q[j + 1] > q[j]) - (q[j + 1] < q[j]) for j in range(len(q) - 1)]
        if sg(z) != sg(v) or yu == "%" and max(z) > 100: return None
        f = lambda x: f"{x:.{dg}f}"; un = lambda u: "" if u in ("-", "pH") else f", {u}"
        tb = f"{s}\n\n| {xn}{un(xu)} | " + " | ".join(x.strip() for x in xs) + " |\n|" + "---|" * (len(xs) + 1) + f"\n| {yn}{un(yu)} | " + " | ".join(f(x) for x in z) + " |\n\n"; w = R.randrange(5)
        if w < 2: return mc(tb + "Which statement do the data support?", a, R.sample(aw, 3), f"Compare the numbers in the row “{yn}”. {e}", key=f"{name}{i}a")
        if w < 4: return mc(tb + f"What explains this result best?", c, R.sample(cw, 3), e, key=f"{name}{i}c")
        if yu in ("pH", "-", "%") or min(z) <= 0: return None
        p, q = sorted(R.sample(range(len(z)), 2)); d = (z[q] - z[p]) / z[p] * 100; r = round(d); w0 = lambda x: f"It {'rose' if x > 0 else 'fell'} by about {abs(x)}%"
        if abs(r) < 8 or abs(d - r) > .42: return None
        o = [x for x in dict.fromkeys([-r, round((z[q] - z[p]) / z[q] * 100), round(z[q] / z[p] * 100), round(r / 2), 2 * r, r + 25 if r > 0 else r - 12]) if x and abs(x - r) > max(3, abs(r) // 12) and x > -100]
        g = lambda j: f"{xs[j].strip()}{'' if xu == '%' else ' '}{xu}".strip() if xu != "-" else f"“{xs[j].strip()}”"
        if xu == "-" and not any(re.match(r"\d|[A-Z][a-z]+ \d", x.strip()) for x in xs) and xn not in ("day", "time", "month", "year", "season"):   # groups are compared, nothing changes in time
            return mc(tb + f"Compare the values in the row “{yn}”. By what percent is the value for {g(q)} {'higher' if r > 0 else 'lower'} than the value for {g(p)}?", f"About {abs(r)}%", [f"About {x}%" for x in dict.fromkeys(abs(x) for x in o if abs(x) != abs(r))][:3], f"$\\frac{{{f(z[q])} - {f(z[p])}}}{{{f(z[p])}}} \\cdot 100\\% \\approx {r}\\%$. The difference is compared with the value for {g(p)}.", key=f"{name}{i}{p}{q}") if len({abs(x) for x in o if abs(x) != abs(r)}) > 2 else None
        return mc(tb + f"By what percent did the value in the row “{yn}” change between {g(p)} and {g(q)}?", w0(r), [w0(x) for x in o[:3]], f"$\\frac{{{f(z[q])} - {f(z[p])}}}{{{f(z[p])}}} \\cdot 100\\% \\approx {r}\\%$.", key=f"{name}{i}{p}{q}") if len(o) > 2 else None
def comp1(name, level, text):
    """story | quantity | unit | digits after the point | item : lo-hi ; item : lo-hi …   Questions: percent more, times as great, mean, share of the sum (only if the quantity can be added: a + before the name)."""
    rows = [(s, q.lstrip("+"), q[0] == "+", u, int(d), [(a.strip(), *map(float, b.split("-"))) for a, b in (x.split(" : ") for x in it.split(";"))]) for s, q, u, d, it in lines(text, 5)]
    @tpl(name, level)
    def _(R):
        s, q, add, u, d, it = R.choice(rows); it = R.sample(it, min(len(it), R.choice([4, 5]))); D = F(10) ** d; v = [F(round(R.uniform(lo, hi) * D), D) for _, lo, hi in it]; nm = [x[0] for x in it]; un = "" if u == "-" else f" {u}"
        if min(v) <= 0 or len(set(v)) < len(v): return None
        tb = f"{s}\n\n| | {q}{', ' + u if un else ''} |\n|---|---|\n" + "\n".join(f"| {a} | {n_(x)} |" for a, x in zip(nm, v)) + "\n\n"; w = R.randrange(4 if add else 3); i, j = R.sample(range(len(v)), 2)
        if v[i] < v[j]: i, j = j, i
        if w == 0:
            p = (v[i] - v[j]) / v[j] * 100
            if p.denominator > 1 or p > 400 or p < 5: return None
            return an(R, tb + f"By what percent is the value in the row “{nm[i]}” greater than in the row “{nm[j]}”?", p, [100 * v[j] / v[i], 100 * (v[i] - v[j]) / v[i], v[i] - v[j], p + 100], f"$\\frac{{{n_(v[i])} - {n_(v[j])}}}{{{n_(v[j])}}} \\cdot 100\\% = {n_(p)}\\%$. The difference is compared with the smaller number, because the question asks “than in the row {nm[j]}”.", "%") if ok(p) else None
        if w == 1:
            r = v[i] / v[j]
            if not ok(r, 2) or r < F(3, 2): return None
            return an(R, tb + f"How many times as great is the value in the row “{nm[i]}” as in the row “{nm[j]}”?", r, [r - 1, v[i] - v[j], 2 * r, r + 1], f"$\\frac{{{n_(v[i])}}}{{{n_(v[j])}}} = {n_(r)}$.", " times")
        if w == 2:
            m = sum(v) / len(v); so = sorted(v)
            return an(R, tb + f"What is the mean of the {len(v)} values in the table?", m, [(so[0] + so[-1]) / 2, so[len(v) // 2], sum(v) / (len(v) - 1), so[-1] - so[0]], f"$\\frac{{{' + '.join(n_(x) for x in v)}}}{{{len(v)}}} = {n_(m)}$.", un) if ok(m, 4) else None
        t = sum(v); p = 100 * v[i] / t
        return an(R, tb + f"What percent of the total of these {len(v)} rows is in the row “{nm[i]}”?", p, [100 * v[i] / (t - v[i]), 100 - p, 100 * v[j] / t, F(100, len(v))], f"The total is ${n_(t)}$. $\\frac{{{n_(v[i])}}}{{{n_(t)}}} \\cdot 100\\% = {n_(p)}\\%$.", "%") if ok(p, 3) else None

# ================= 1.1 biomes =================
# name: temperature of the coldest and the warmest month, °C; precipitation in the dry and in the wet half-year, cm
BIOM = {"tundra": ((-32, -22), (3, 9), (5, 9), (10, 15)), "taiga": ((-26, -14), (12, 18), (14, 20), (25, 35)), "temperate deciduous forest": ((-6, 2), (19, 25), (40, 50), (52, 70)), "tropical rainforest": ((24, 26), (26, 28), (95, 120), (125, 160)), "savanna": ((18, 22), (26, 30), (4, 12), (75, 110)), "hot desert": ((8, 14), (30, 36), (1, 4), (5, 12)), "temperate grassland": ((-12, -3), (21, 27), (12, 18), (30, 45)), "shrubland (chaparral)": ((7, 11), (20, 25), (3, 8), (35, 55))}
BWHY = {"tundra": "It is below 0 °C for most of the year, the summer is short and cool, and there is little precipitation.", "taiga": "The winter is long and very cold, the summer is short and mild, and the precipitation is moderate.", "temperate deciduous forest": "There are warm summers and cold winters, and precipitation falls evenly in all seasons.", "tropical rainforest": "It is warm all year, and there is a great deal of rain in every season.", "savanna": "It is warm all year, with one wet and one dry season.", "hot desert": "There are less than 25 cm of precipitation a year.", "temperate grassland": "The summers are hot, the winters are cold, and there is too little rain for a forest.", "shrubland (chaparral)": "The winter is mild and wet, and the summer is hot and dry."}
@tpl("v11_climate", 2)
def _(R):
    b = R.choice(list(BIOM)); c, h, d, w = [R.randint(*x) for x in BIOM[b]]; far = {"tundra": ["taiga"], "taiga": ["tundra", "temperate grassland"], "temperate grassland": ["taiga", "shrubland (chaparral)"], "shrubland (chaparral)": ["temperate grassland", "savanna"], "savanna": ["shrubland (chaparral)"], "temperate deciduous forest": ["temperate grassland"]}.get(b, [])
    o = [x for x in BIOM if x != b and x not in far]; win = b in ("shrubland (chaparral)",); tb = f"| | cool half of the year | warm half of the year |\n|---|---|---|\n| mean temperature of the coldest or warmest month, °C | {c} | {h} |\n| precipitation, cm | {w if win else d} | {d if win else w} |\n\n"
    return mc(f"The table shows the climate of a place.\n\n{tb}Which biome is it most likely to be?", up(b), [up(x) for x in R.sample(o, 3)], BWHY[b])
sets1("v11_who", 1, """
tundra : a layer of permafrost ; low mosses and lichens ; a growing season of about two months
taiga : conifers with needles on acidic soil ; spruce and fir forests of Canada and Siberia ; forests with long, snowy winters and few tree species
tropical rainforest : thin, nutrient-poor soil under a dense canopy ; the greatest number of tree species on land ; almost no seasons and rain all year
hot desert : cacti that store water ; animals that are active mostly at night ; less than 25 cm of precipitation a year
temperate deciduous forest : oaks and maples that drop their leaves in fall ; fertile soil formed by fallen leaves ; four seasons with even precipitation
savanna : scattered acacia trees in tall grass ; herds of zebras that follow the rains ; a warm climate with a long dry season
""", "Which of these is typical of this biome: {}?", "Which of these is **not** typical of this biome: {}?", "Which biome does this describe: {}?")
sets1("v11_water", 1, """
estuary : a river mouth where fresh water mixes with salt water ; a salt marsh at a bay ; a nursery for young fish with changing salinity
coral reef : warm, clear, shallow sea with corals ; a limestone structure built by small animals with algae in their tissue ; the sea habitat with the greatest variety of species
open ocean : the largest aquatic biome, with low productivity per square meter ; water far from the shore where phytoplankton makes the food ; a zone in which light reaches only the upper 200 m
freshwater lake : a body of standing water with a littoral and a limnetic zone ; still water that forms warm and cold layers in summer ; standing fresh water with cattails at its edge
intertidal zone : a rocky shore that is under water twice a day ; a place where barnacles hold on against waves ; a shore that dries out at low tide
""", "Which of these describes this aquatic habitat: {}?", "Which of these does **not** describe this aquatic habitat: {}?", "Which aquatic habitat does this describe: {}?")
deck1("v11_deck", 2, """
Why is the soil of a tropical rainforest poor in nutrients although plants grow there so well? | Dead matter decomposes fast, and plants take up the nutrients at once or rain washes them away | Nothing decomposes in the warm climate ;; The trees take no nutrients from the soil ;; The soil is frozen for part of the year | Most of the nutrients are in the living plants, so cleared land loses its fertility in a few years.
Why do trees not grow in the tundra? | Permafrost and a very short growing season do not let deep roots and wood develop | The soil is too dry in summer because there is no water ;; Large herbivores eat all the seedlings ;; There is too much light in summer | Above the permafrost only a thin layer of soil thaws.
Why do conifers of the taiga keep their needles in winter? | They can begin photosynthesis as soon as it is warm enough, without growing new leaves | Needles take nitrogen from the air ;; Needles lose more water than broad leaves ;; They need the needles to store seeds | The summer is short, and the soil is poor, so new leaves every year would cost too much.
Two places lie at the same latitude. One is a grassland, and the other is a forest. Which factor explains the difference best? | The amount of precipitation | The length of the day ;; The force of gravity ;; The amount of oxygen in the air | Temperature and precipitation decide which biome develops. The latitude gives both places about the same light.
On a tall mountain near the equator the plants change from rainforest at the foot to tundra-like plants near the top. Why? | The air gets colder with height, just as it does toward the poles | The air gets denser with height ;; The day gets shorter with height ;; The soil gets more fertile with height | The belts of a mountain repeat the biomes from the equator to the poles.
Which change in climate would turn a temperate forest into a grassland over a long time? | Less precipitation at the same temperature | More precipitation in every season ;; A shorter dry season ;; Milder winters with more rain | Trees need more water than grasses.
Two species of warblers feed on insects in the same tree, one near the top and the other near the trunk. What is this called? | Resource partitioning | Mutualism ;; Predation ;; Primary succession | The species use different parts of one resource, so they compete less.
Algae live in the tissue of corals. They get shelter and carbon dioxide, and the corals get sugar. What kind of relationship is it? | Mutualism | Commensalism ;; Parasitism ;; Competition | Both partners benefit.
A tapeworm lives in the intestine of a deer and takes food from it. What kind of relationship is it? | Parasitism | Mutualism ;; Commensalism ;; Resource partitioning | One partner benefits, and the other is harmed.
Why is so little of the deep ocean floor covered with algae? | Too little light reaches it for photosynthesis | The water there contains no carbon dioxide ;; The water there is too warm ;; Fish eat all the algae | Algae live only in the photic zone.
Fires are frequent in the chaparral, and many of its shrubs grow back from their roots. What is this an example of? | An adaptation to a regular disturbance | A mutualism with fire ;; Primary succession ;; The result of too much rain in summer | Plants that could survive fires left more descendants there.
Which two biomes are the most suitable for growing wheat without much irrigation after the natural plants have been cleared? | Temperate grassland and temperate deciduous forest | Tundra and taiga ;; Hot desert and tundra ;; Taiga and hot desert | They have fertile soil and enough rain in the growing season.
""")
facts1("v11_fact", 1, "biomes", """
+ Temperature and precipitation are the main factors that decide which biome develops.
+ Permafrost is found in the tundra.
+ Deserts can be cold as well as hot.
+ The taiga is the largest forest biome on land.
+ Coral reefs grow mostly in warm, shallow, clear water.
+ Salinity, depth, temperature, and light set the limits of aquatic biomes.
+ Grassland soil is often fertile because dead roots add much organic matter.
+ The distribution of biomes changes when the climate changes.
- All deserts are hot all year.
- Tropical rainforests have the most fertile soil of all biomes.
- The taiga consists mostly of trees that lose their leaves in fall.
- The open ocean has the highest productivity per square meter.
- Savannas have heavy rain in every month of the year.
- Coral reefs grow best in cold, deep water.
- A biome is made up of one population only.
- The tundra gets more precipitation than a rainforest.
""")
comp1("v11_rain", 1, """
The table shows the precipitation in one year at several weather stations. | +precipitation | cm | 0 | station in a desert : 8-22 ; station in a tundra : 15-25 ; station in a grassland : 40-80 ; station in a deciduous forest : 80-150 ; station in a rainforest : 200-360
Students counted the species of trees on plots of one hectare. | number of tree species | - | 0 | taiga : 2-8 ; deciduous forest : 12-30 ; savanna : 5-15 ; rainforest : 120-280 ; chaparral : 4-10
""")
# ================= 1.2 nutrient cycles =================
terms1("v12_term", 1, """
nitrogen fixation = the change of nitrogen gas into ammonia
nitrification = the change of ammonium into nitrite and then nitrate by bacteria
assimilation = the uptake of nitrogen compounds by plants and their use in proteins
ammonification = the change of nitrogen from dead matter and waste into ammonium
denitrification = the change of nitrate into nitrogen gas by bacteria
weathering = the slow release of phosphate and other ions from rock
transpiration = the loss of water vapor from leaves
infiltration = the soaking of water into the soil
sedimentation = the settling of particles that can turn into rock over a long time
combustion = the burning of matter, which releases carbon dioxide
percolation = the movement of water down through soil and rock into groundwater
""")
sets1("v12_dir", 1, """
carbon goes from the atmosphere into living things or water : photosynthesis of a forest ; growth of phytoplankton ; gas exchange in which cold seawater takes up carbon dioxide
carbon goes into the atmosphere : burning of coal ; respiration of soil bacteria ; a forest fire ; a volcanic eruption
carbon is stored underground or in rock for a very long time : formation of coal from swamp plants ; shells that become limestone ; formation of oil from sea plankton
""", "In which of these processes does this happen: {}?", "In which of these processes does this **not** happen: {}?", "What happens to carbon in this process: {}?")
sets1("v12_cyc", 1, """
the phosphorus cycle : weathering of apatite rock ; mining of guano and phosphate rock ; a cycle with no important gas phase
the nitrogen cycle : lightning that forms compounds later washed into the soil by rain ; root nodules of clover ; bacteria that turn nitrate into a gas
the carbon cycle : dissolving of a gas in the ocean to form an acid ; release of methane by wetlands ; burning of natural gas
the water cycle : evaporation from the sea ; melting of a glacier ; runoff after a storm
""", "Which of these belongs to {}?", "Which of these does **not** belong to {}?", "To which cycle does this belong most directly: {}?")
deck1("v12_deck", 2, """
Why is phosphorus often the limiting nutrient in lakes? | It is released slowly from rock, and there is no supply from the air | Plants do not need it ;; It escapes into the air as a gas ;; Bacteria fix it from the atmosphere | The phosphorus cycle has no gas phase, so it is slow.
Farmers plant beans in a field after corn. How does the nitrogen in the soil change? | It increases, because bacteria in the root nodules fix nitrogen | It decreases, because beans turn nitrate into a gas ;; It stays the same, because plants do not use nitrogen ;; It increases, because beans weather the rock | Legumes live together with bacteria that fix nitrogen.
What happens to the nitrogen in a waterlogged soil without oxygen? | Bacteria turn nitrate into nitrogen gas, which escapes | Nitrification goes faster than in dry soil ;; Plants turn nitrogen gas into nitrate ;; Nitrogen turns into phosphate | Denitrification goes on without oxygen.
Where is most of the carbon of the Earth stored? | In rocks and sediments | In the atmosphere ;; In living plants ;; In animals | Limestone and other sedimentary rock are by far the largest store.
Coal formed over millions of years is burned in a few decades. What does this do to the carbon cycle? | It moves carbon from a long-term store into the atmosphere much faster than it returns | It has no effect, because the amount of carbon on the Earth is constant ;; It moves carbon from the air into rock ;; It slows down the release of carbon dioxide | The total stays the same, but its distribution changes.
A forest next to a river is cut down. What happens first to the water cycle there? | Transpiration decreases, and runoff increases | Transpiration and runoff both decrease ;; Transpiration increases, and runoff decreases ;; Runoff stops | Trees take up water and slow its flow.
Which human activity adds the most nitrogen compounds to fields? | The use of synthetic fertilizers made from nitrogen gas | The burning of wood in stoves ;; The mining of iron ;; The building of dams | Factories fix nitrogen in the Haber-Bosch process.
Why can plants not use most of the nitrogen in the air? | The two atoms of its molecule are held by a strong triple bond, and plants have no enzyme to break it | The air contains too little nitrogen ;; Nitrogen is poisonous to plants ;; Nitrogen gas reaches only the roots | About 78% of the air is nitrogen gas, but it has to be fixed first.
A lake gets runoff with phosphate from fields. Algae grow fast. What does this show? | Phosphate had limited the growth of the algae | Algae had too much phosphate before ;; Phosphate kills the plants of the lake ;; Nitrogen gas had dissolved in the lake | Growth speeds up when the limiting nutrient is added.
Which process returns nitrogen from dead leaves to the soil as ammonium? | Ammonification by decomposers | Denitrification by bacteria ;; Assimilation by roots ;; Fixation by lightning | Bacteria and fungi break down proteins and release ammonium.
Scientists add up the carbon that a young forest takes in and gives off. It takes in more than it gives off. What is the forest? | A carbon sink | A carbon source ;; A limiting factor ;; A reservoir of fossil carbon | A sink stores more than it releases.
Large areas near a city are paved. What happens to the groundwater under the city? | Less water infiltrates, and the water table falls | More water infiltrates, and the water table rises ;; Nothing, because rain never reaches groundwater ;; The groundwater turns into salt water at once | Rain runs off hard surfaces into drains.
""")
facts1("v12_fact", 1, "the cycles of matter", """
+ Nitrogen gas makes up about 78% of the atmosphere.
+ The phosphorus cycle has no important gas phase.
+ Decomposers return nutrients from dead matter to the soil.
+ Burning of fossil fuels moves carbon from underground stores to the air.
+ The ocean is the main reservoir of water on the Earth.
+ The Sun provides the energy for the water cycle.
+ The ocean takes up part of the carbon dioxide released by people.
+ Ice caps and groundwater hold much more fresh water than rivers and lakes.
- Plants take most of their nitrogen directly from nitrogen gas.
- Phosphorus moves between continents mainly as a gas.
- Decomposers use sunlight to make sugar.
- Most of the water on the Earth is fresh water in rivers.
- Respiration removes carbon dioxide from the atmosphere.
- Denitrification makes the soil richer in nitrate.
- Matter flows through an ecosystem once and is then lost, while energy is recycled.
- Photosynthesis releases carbon dioxide into the air.
""")
@tpl("v12_budget", 3)
def _(R):
    f, l, o, p = R.randrange(80, 105) / 10, R.randrange(8, 20) / 10, R.randrange(20, 30) / 10, R.randrange(22, 36) / 10; f, l, o, p = [F(round(x * 10), 10) for x in (f, l, o, p)]; t = f + l - o - p; w = R.randrange(3)
    tb = f"The table shows a simplified carbon budget for one year, in billions of tons of carbon.\n\n| flow | amount |\n|---|---|\n| burning of fossil fuels, into the air | {n_(f)} |\n| clearing of forests, into the air | {n_(l)} |\n| uptake by the ocean | {n_(o)} |\n| uptake by plants and soil | {n_(p)} |\n\n"
    if w == 0: return an(R, tb + "How much carbon is added to the atmosphere in this year?", t, [f + l, f + l - o, f - o - p, f + l + o + p], f"Sources minus sinks: ${n_(f)} + {n_(l)} - {n_(o)} - {n_(p)} = {n_(t)}$.", " billion tons")
    if w == 1: k = R.choice([2, 3, 4, 5, 10]); return an(R, tb + f"The flows stay the same. How much carbon is added to the atmosphere in {k} years?", k * t, [k * (f + l), t, k * (f - o - p), (f + l) + k], f"In one year: ${n_(f)} + {n_(l)} - {n_(o)} - {n_(p)} = {n_(t)}$. In {k} years: ${k} \\cdot {n_(t)} = {n_(k * t)}$.", " billion tons")
    x = 100 * (o + p) / (f + l); return an(R, tb + "What percent of the released carbon do the ocean, plants, and soil take up?", x, [100 - x, 100 * o / (f + l), 100 * p / (f + l), 100 * (o + p) / f], f"Released: ${n_(f + l)}$. Taken up: ${n_(o + p)}$. $\\frac{{{n_(o + p)}}}{{{n_(f + l)}}} \\cdot 100\\% = {n_(x)}\\%$.", "%") if ok(x, 3) else None
@tpl("v12_resid", 2)
def _(R):
    a, u, n1, n2 = R.choice([("water in a lake", "million m³", "flows in", "flows out"), ("water in the atmosphere over a region", "km³", "evaporates into it", "falls as precipitation"), ("phosphorus in the upper layer of a lake", "tons", "enters it", "leaves it"), ("carbon in the plants of a forest", "thousand tons", "is taken up", "is given off"), ("nitrogen in the soil of a field", "kg", "is added", "is removed")]); t = R.choice([2, 4, 5, 8, 10, 12, 15, 20, 25, 40, 50]); f = R.choice([3, 4, 5, 6, 8, 12, 15, 20, 25, 30, 40, 60]); w = R.randrange(2)
    if w: return an(R, f"A store holds {t * f} {u} of {a}. Every year {f} {u} {n1}, and the same amount {n2}. How long does a particle stay in the store on average?", t, [f, t * f - f, F(f, t), 2 * t], f"The store divided by the yearly flow: $\\frac{{{t * f}}}{{{f}}} = {t}$ years.", " years")
    return an(R, f"On average, a particle stays {t} years in this store: {a}. The store is {t * f} {u} and does not change. How much {n2} every year?", f, [t, t * t * f, t * f - t, 2 * f], f"$\\frac{{{t * f}}}{{{t}}} = {f}$ {u} a year.", f" {u}")
trend1("v12_trend", 2, """
In an experiment one part of a small valley was cleared of trees. Scientists measured the nitrate in the stream that flows out of it. | time after the clearing | years | 0, 1, 2, 3, 6, 10 | nitrate in the stream | mg/L | 1.0, 22.0, 38.0, 26.0, 8.0, 2.0 | The nitrate rises sharply after the clearing and then falls again | The nitrate does not depend on the clearing ;; The nitrate grows evenly for ten years ;; The nitrate falls right after the clearing | Without trees to take it up, nitrate is washed out of the soil until new plants grow | Trees had added nitrate to the stream ;; The stream dissolved nitrogen gas from the air ;; The bare soil stopped all runoff | New plants take up nitrate again, so the loss becomes smaller after a few years.
Carbon dioxide in the air was measured at a station in the Northern Hemisphere during one year. | month | - | January, March, May, July, September, November | carbon dioxide | ppm | 424, 427, 430, 426, 420, 422 | The amount is the lowest at the end of summer and the highest in spring | The amount is the same in all months ;; The amount is the lowest in spring ;; The amount rises in every month of the year | In summer land plants take up more carbon dioxide than living things give off | In summer people burn no fuel at all ;; In summer all soil bacteria stop respiration ;; In summer volcanoes do not erupt | The Northern Hemisphere has most of the land plants. In winter respiration and decay are stronger than photosynthesis.
""")
# ================= 1.3 food webs =================
sets1("v13_level", 1, """
producers : phytoplankton ; grass ; seaweed ; a moss
primary consumers : a deer ; a grasshopper ; zooplankton that eats algae ; a rabbit
secondary consumers : a frog that eats grasshoppers ; a small fish that eats zooplankton ; a fox that eats rabbits
decomposers and detritivores : soil fungi ; earthworms ; bacteria in dead leaves ; a dung beetle
""", "Which of these belongs to this group: {}?", "Which of these does **not** belong to this group: {}?", "To which group does this belong: {}?")
CHN = [("grass", "grasshoppers", "frogs", "snakes", "hawks"), ("phytoplankton", "zooplankton", "sardines", "tuna", "sharks"), ("willows", "beavers", "wolves"), ("kelp", "sea urchins", "sea otters", "orcas"), ("oaks", "caterpillars", "warblers", "sparrow hawks"), ("algae", "snails", "crayfish", "raccoons"), ("sagebrush", "jackrabbits", "coyotes"), ("sea grass", "green turtles", "tiger sharks"), ("pond plants", "tadpoles", "perch", "pike", "ospreys"), ("clover", "voles", "weasels", "owls")]
@tpl("v13_casc", 2)
def _(R):
    c = R.choice([x for x in CHN if len(x) > 2]); n = len(c); i = R.randrange(1, n); d = R.choice([-1, 1]); t = R.choice([j for j in range(n) if 1 <= abs(j - i) <= 2]); s = d if t > i else d * (-1) ** (i - t); g = {1: "It grows", -1: "It falls"}
    verb = {1: "becomes much greater", -1: "becomes much smaller"}[d]; way = "They have more food." if t > i and d > 0 else "They have less food." if t > i else ("They are eaten " if t else "The plants are eaten ") + ("more." if s < 0 else "less.")
    return fixed(f"In a food chain each group feeds on the one before it: {', '.join(c)}. The number of {c[i]} {verb}. What happens first to the amount of {c[t]}?", ["It grows", "It falls", "It does not change", "It falls to zero in every case"], 0 if s > 0 else 1, f"{g[s]}. " + (f"The change goes through {c[(i + t) // 2]}. " if abs(i - t) == 2 else "") + way)
@tpl("v13_ten", 1)
def _(R):
    c = R.choice([x for x in CHN if len(x) > 2]); n = len(c); a, b = sorted(R.sample(range(n), 2)); m = R.choice([2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 24, 36, 45]); k = b - a; v = m * 10 ** R.choice([k, k + 1]); w = R.randrange(2); T_ = f"In the food chain “{', '.join(c)}” about 10% of the energy passes to the next level."
    if w: return an(R, f"{T_} The {c[a]} hold {v} kcal. How much energy reaches the {c[b]}?", F(v, 10 ** k), [F(v, 10 ** (k + 1)), F(v, 10 ** (k - 1)) if k > 1 else F(9 * v, 10), F(v, 10) if k > 1 else F(v, 2), F(v, 10 ** k) * 9], f"There {'is 1 step' if k == 1 else f'are {k} steps'}: $\\frac{{{v}}}{{{10 ** k}}} = {n_(F(v, 10 ** k))}$ kcal.", " kcal")
    return an(R, f"{T_} The {c[b]} get {m} kcal. How much energy did the {c[a]} hold?", m * 10 ** k, [m * 10 ** (k + 1), m * 10 ** (k - 1) if k > 1 else 2 * m, F(m, 10 ** k), 10 * k * m if k > 1 else 9 * m], f"There {'is 1 step' if k == 1 else f'are {k} steps'}: ${m} \\cdot {10 ** k} = {m * 10 ** k}$ kcal.", " kcal")
@tpl("v13_loss", 2)
def _(R):
    e = R.choice([200, 400, 500, 800, 1000, 1500, 2000, 2500, 4000]); a, b = R.choice([35, 40, 45, 50, 55]), R.choice([30, 32, 35, 38, 40]); g = 100 - a - b
    if g < 5 or g > 25: return None
    who, fd = R.choice([("A caterpillar", "leaves"), ("A deer", "grass"), ("A cow", "hay"), ("A vole", "seeds"), ("A goose", "grass"), ("A rabbit", "clover")]); w = R.randrange(3); T_ = f"{who} eats {fd} with {e} kJ of energy. {a}% of it leaves the body with waste, and {b}% is used in respiration."
    if w == 0: return an(R, f"{T_} How much energy goes into growth?", F(e * g, 100), [F(e * a, 100), F(e * b, 100), F(e * (100 - a), 100), F(e * (a + b), 100)], f"$100 - {a} - {b} = {g}\\%$ is left: $\\frac{{{g}}}{{100}} \\cdot {e} = {n_(F(e * g, 100))}$ kJ.", " kJ")
    if w == 1: return an(R, f"{T_} How much energy is given off in the end as heat from respiration?", F(e * b, 100), [F(e * a, 100), F(e * g, 100), F(e * (a + b), 100)], f"$\\frac{{{b}}}{{100}} \\cdot {e} = {n_(F(e * b, 100))}$ kJ.", " kJ")
    return an(R, f"{T_} What percent of the energy of the food can pass to the next level of the food chain?", g, [a, b, 100 - a, 100 - b], f"Only what goes into growth can be eaten by the next level: $100 - {a} - {b} = {g}\\%$.", "%")
deck1("v13_deck", 2, """
Why do food chains rarely have more than five levels? | Too little energy is left for another level | Predators are too slow ;; Producers cannot grow any faster ;; Matter cannot be recycled | About nine tenths of the energy is lost at each step.
Why can a field feed more people who eat grain than people who eat beef from cattle fed with that grain? | Energy is lost when grain is turned into meat | Meat contains no energy ;; Grain contains more protein than meat ;; Cattle make their own food | Cattle use most of the energy of the grain for their own life.
Wolves were returned to a park. The elk became fewer and more careful, and willows grew back along the rivers. What is this called? | A trophic cascade | Primary succession ;; Commensalism ;; A biogeochemical cycle | A change at the top of the food web goes down through its levels.
Sea otters disappear from a bay, and the kelp forest disappears as well. What is the role of the otters? | They are a keystone species | They are producers ;; They are decomposers ;; They are an invasive species | Otters eat the urchins that eat the kelp. Their effect is much greater than their number.
In the open ocean the biomass of zooplankton can be greater than that of phytoplankton. Why is this possible? | Phytoplankton reproduces so fast that a small amount feeds many animals | Zooplankton makes its own food ;; Energy flows from animals to plants there ;; Phytoplankton loses no energy | The pyramid of biomass can be inverted, but the pyramid of energy cannot.
What happens to most of the energy that an animal gets from food? | It is used in respiration and lost as heat, or it leaves with waste | It is stored in new tissue ;; It returns to the producers ;; It is passed on in full to the next level | On average only about a tenth goes into tissue that the next level can eat.
Why is a complex food web more stable than a single food chain? | If one prey disappears, a predator can eat another one | It contains no predators ;; It loses no energy ;; Every species in it eats only one kind of food | Many links replace each other.
What is the difference between the flow of energy and the movement of matter in an ecosystem? | Energy flows one way, and matter is recycled | Energy is recycled, and matter flows one way ;; Both are recycled ;; Both are lost after one step | Energy leaves as heat, so the Sun has to supply it all the time.
Which law explains why energy transfer between levels is never complete? | The second law of thermodynamics | The law of conservation of mass ;; The law of gravity ;; The law of supply | At each change of energy some of it turns into heat that cannot do work.
A scientist removes all decomposers from a closed model ecosystem. What happens in the end? | Nutrients stay locked in dead matter, and plants stop growing | Plants grow faster because of less competition ;; The energy of the Sun can no longer be absorbed ;; Consumers begin to make nitrate | Decomposers return nutrients to the soil.
Bears eat berries, fish, and insects. At which trophic levels do they feed? | At several levels at once | Only at the first level ;; Only at the level of decomposers ;; At no level, because they are omnivores | An omnivore is a primary consumer when it eats berries and a higher consumer when it eats fish.
""")
facts1("v13_fact", 1, "food webs", """
+ The arrows in a food web show the direction in which energy flows.
+ On average about 10% of the energy passes to the next trophic level.
+ Producers bring energy into the food web.
+ Top predators need large territories because little energy reaches them.
+ A food web consists of several connected food chains.
+ The energy that is not passed on leaves mostly as heat.
+ An increase in predators can help the producers by reducing the herbivores.
+ A pyramid of energy always has its widest part at the producers.
- The arrows in a food web point from the predator to its prey.
- About 90% of the energy passes to the next trophic level.
- Decomposers bring energy from the Sun into the food web.
- There is usually more biomass of hawks than of grass in a meadow.
- Energy is recycled from the top predators to the producers.
- Herbivores belong to the first trophic level.
- Removing one species never affects species that it does not eat.
- Food chains become longer when less energy is available.
""")
comp1("v13_mass", 2, """
Students estimated the dry biomass of several groups in a meadow. | +biomass | g/m² | 0 | plants : 400-900 ; insects : 30-80 ; spiders : 4-12 ; birds : 2-6
The table shows the biomass in a pond. | +biomass | g/m² | 0 | algae and plants : 300-800 ; snails and tadpoles : 40-90 ; small fish : 6-16 ; large fish : 2-5
""")
# ================= 1.4 productivity =================
@tpl("v14_npp", 1)
def _(R):
    n = R.choice([300, 450, 500, 600, 750, 800, 900, 1200, 1500, 1800, 2000, 2200]); r = R.choice([150, 200, 250, 300, 400, 500, 600, 700, 900]); g = n + r; pl = R.choice(["A forest", "A salt marsh", "A meadow", "A lake", "A field of corn", "A coral reef", "A bog"]); w = R.randrange(4); u = " g of carbon per m² a year"
    if w == 0: return an(R, f"{pl} has a gross primary productivity of {g}{u}. Its producers use {r} of it in respiration. What is the net primary productivity?", n, [g + r, r, g, F(g, 2)], f"$\\mathrm{{NPP}} = \\mathrm{{GPP}} - R = {g} - {r} = {n}$.", u)
    if w == 1: return an(R, f"{pl} has a net primary productivity of {n}{u}, and its producers use {r} in respiration. What is the gross primary productivity?", g, [abs(n - r), n, 2 * n, r], f"$\\mathrm{{GPP}} = \\mathrm{{NPP}} + R = {n} + {r} = {g}$.", u)
    if w == 2: return an(R, f"{pl} has a gross primary productivity of {g}{u} and a net primary productivity of {n}. How much do its producers use in respiration?", r, [n, g + n, g, F(n, 2)], f"$R = \\mathrm{{GPP}} - \\mathrm{{NPP}} = {g} - {n} = {r}$.", u)
    p = F(100 * r, g); return an(R, f"{pl} has a gross primary productivity of {g}{u} and a net primary productivity of {n}. What percent of the gross productivity do the producers use themselves?", p, [100 - p, F(100 * r, n), F(100 * n, g), F(p, 2)], f"$\\frac{{{g} - {n}}}{{{g}}} \\cdot 100\\% = {n_(p)}\\%$.", "%") if ok(p) else None
@tpl("v14_bottle", 2)
def _(R):
    s = R.choice([6, 7, 8, 9, 10]); a, b = R.choice([1, F(3, 2), 2, F(5, 2), 3, F(7, 2), 4]), R.choice([1, F(3, 2), 2, F(5, 2), 3]); li, da = s + a, s - b; h = R.choice([2, 4, 5, 6, 8, 10]); w = R.randrange(5)
    T_ = f"Two bottles are filled with water and algae from a {R.choice(['lake', 'pond', 'bay', 'slow river'])}. Each contains {s} mg/L of oxygen. One stands in the light and the other in the dark. After {h} hours the light bottle contains {n_(li)} mg/L and the dark bottle {n_(da)} mg/L."
    if w < 2: return an(R, f"{T_} What is the gross productivity in this time?", a + b, [a, b, abs(a - b), li], f"The light bottle shows the net change: ${n_(li)} - {s} = {n_(a)}$. The dark bottle shows the respiration: ${s} - {n_(da)} = {n_(b)}$. The gross value is their sum: ${n_(li)} - {n_(da)} = {n_(a + b)}$.", " mg/L of oxygen")
    if w == 2: return an(R, f"{T_} What is the net productivity in this time?", a, [a + b, b, abs(a - b), li], f"The light bottle has both photosynthesis and respiration: ${n_(li)} - {s} = {n_(a)}$.", " mg/L of oxygen")
    if w == 3: return an(R, f"{T_} How much oxygen do the organisms use in respiration in this time?", b, [a + b, a, da, abs(a - b)], f"In the dark there is only respiration: ${s} - {n_(da)} = {n_(b)}$.", " mg/L of oxygen")
    r = F(a + b, h); return an(R, f"{T_} What is the gross productivity per hour?", r, [F(a, h), F(b, h), a + b, F(li, h)], f"$\\frac{{{n_(li)} - {n_(da)}}}{{{h}}} = {n_(r)}$.", " mg/L of oxygen per hour") if ok(r) else None
@tpl("v14_area", 2)
def _(R):
    p = R.choice([125, 140, 250, 400, 500, 600, 800, 1200, 1500, 2000, 2200]); a = R.choice([2, 3, 4, 5, 6, 8, 12, 15, 20, 25]); pl = R.choice(["wetland", "forest", "grassland", "sea grass meadow", "orchard"]); w = R.randrange(2); v = F(p * a * 10000, 10 ** 6)
    if w: return an(R, f"A {pl} of {a} hectares produces {p} g of dry matter per m² a year. How many metric tons does it produce in a year? (1 ha = 10,000 m², 1 t = 1,000,000 g)", v, [v * 10, v / 10, F(p * a, 1000), v / 2], f"$\\frac{{{p} \\cdot {a} \\cdot 10\\,000}}{{1\\,000\\,000}} = {n_(v)}$ t.", " t")
    return an(R, f"A {pl} of {a} hectares produces {n_(v)} metric tons of dry matter a year. How many grams is this per m²? (1 ha = 10,000 m², 1 t = 1,000,000 g)", p, [p * a, F(p, 10), 10 * p, 2 * p], f"$\\frac{{{n_(v)} \\cdot 1\\,000\\,000}}{{{a} \\cdot 10\\,000}} = {p}$ g/m².", " g/m²")
@tpl("v14_light", 3)
def _(R):
    s = R.choice([1000000, 1200000, 1500000, 1600000, 2000000]); p = R.choice([F(1, 2), F(3, 4), 1, F(5, 4), F(3, 2), 2, F(5, 2)]); g = s * p / 100; r = R.choice([40, 50, 60]); n = g * (100 - r) / 100; w = R.randrange(2); T_ = f"Each year {s} kcal of sunlight reach a square meter of a {R.choice(['meadow', 'marsh', 'field', 'forest'])}. Plants turn {n_(p)}% of it into chemical energy"
    if w: return an(R, f"{T_}, and they use {r}% of this energy in respiration. What is the net primary productivity?", n, [g, g * r / 100 if r != 50 else g / 4, s * p, n / 10], f"$\\mathrm{{GPP}} = {n_(p / 100)} \\cdot {s} = {n_(g)}$. The plants keep {100 - r}%: ${n_(F(100 - r, 100))} \\cdot {n_(g)} = {n_(n)}$.", " kcal per m²") if ok(n, 3) else None
    return an(R, f"{T_}, and {r}% of this energy is used in respiration. About 10% of the net primary productivity becomes the tissue of herbivores. How much is this?", n / 10, [g / 10, n, n / 100, g * r / 1000 if r != 50 else n / 5], f"$\\mathrm{{GPP}} = {n_(g)}$, $\\mathrm{{NPP}} = {n_(n)}$, and a tenth of it is ${n_(n / 10)}$.", " kcal per m²") if ok(n, 3) else None
deck1("v14_deck", 2, """
Which ecosystem has the highest net primary productivity per square meter? | A swamp or a marsh | The open ocean ;; A hot desert ;; The tundra | Wetlands have much water, light, and nutrients.
The open ocean has a low productivity per square meter but gives a large part of the total productivity of the Earth. Why? | It covers most of the surface of the Earth | It has the most nutrients ;; Its algae do not respire ;; Light reaches its bottom everywhere | A small value is multiplied by a huge area.
What limits productivity in most of the open ocean? | Nutrients such as nitrogen and iron | Water ;; Carbon dioxide ;; Oxygen | Dead matter sinks, so the upper layer has few nutrients.
Red light is absorbed in the upper few meters of water. Which result does this have? | Photosynthesis becomes weaker with depth | Algae at 30 m get only red light ;; Respiration stops below 5 m ;; The water gets warmer with depth | Plants use mostly red and blue light. Blue light goes deeper.
A forest is old, and its biomass no longer changes. What is true of it? | Photosynthesis and the respiration of the whole community are about equal | It has no photosynthesis ;; Its plants do not respire ;; Its gross productivity is zero | What is made is used up by plants, animals, and decomposers.
Why does productivity rise where cold deep water comes to the surface near a coast? | The deep water brings nutrients | The deep water brings light ;; The cold stops respiration in all living things ;; The deep water contains no carbon dioxide | Upwelling supports rich fisheries.
In which units can primary productivity be measured? | kcal/m² per year | kcal per °C ;; m² per year ;; kg/m³ | It is the energy or the mass that is made on an area in a period of time.
A farmer covers a field with a net that lets through half of the light. What happens to the net productivity? | It falls, because photosynthesis falls and respiration hardly changes | It grows, because respiration stops ;; It does not change, because plants use only air and water ;; It becomes equal to the gross productivity | The difference between the two processes becomes smaller.
Why is the net productivity more important for herbivores than the gross productivity? | Only what the plants do not use themselves is stored in tissue that can be eaten | Herbivores eat the energy that plants use in respiration ;; The gross productivity is always smaller ;; The net productivity includes sunlight that was not absorbed | $\\mathrm{NPP} = \\mathrm{GPP} - R$.
Net primary productivity on land is the highest near the equator. What explains it best? | It is warm and wet all year, so the growing season never ends | The force of gravity is weaker there ;; The soil there is the richest in nutrients ;; The air there contains more carbon dioxide | Temperature and water are the main limits for plants on land.
""")
facts1("v14_fact", 1, "primary productivity", """
+ The net primary productivity equals the gross one minus the respiration of the producers.
+ Deserts and the open ocean have a low productivity per square meter.
+ Water, light, temperature, and nutrients can limit productivity.
+ Plants respire both in the light and in the dark.
+ Most of the sunlight that reaches a field is not turned into chemical energy.
+ Estuaries belong to the most productive ecosystems.
+ The net primary productivity is the energy available to consumers.
+ Blue light goes deeper into clear water than red light.
- The net primary productivity is greater than the gross one.
- Plants respire only at night.
- Plants turn about half of the sunlight into chemical energy.
- The open ocean has the highest productivity per square meter.
- Productivity does not depend on temperature.
- Herbivores set the gross primary productivity of an ecosystem directly by breathing.
- Red light goes deeper into water than blue light.
- Adding a nutrient that is not limiting always doubles the productivity.
""")
comp1("v14_comp", 2, """
The table shows the net primary productivity of several ecosystems. | net primary productivity | g/m² per year | 0 | open ocean : 100-150 ; hot desert : 50-90 ; taiga : 350-900 ; cornfield : 600-1000 ; rainforest : 1800-2400 ; swamp : 1800-2500
Scientists measured the net primary productivity of ponds with different amounts of nutrients. | net primary productivity | g/m² per year | 0 | no added nutrients : 80-160 ; nitrogen : 90-170 ; phosphorus : 240-400 ; nitrogen and phosphorus : 480-900
""")
trend1("v14_trend", 2, """
Students measured the release of oxygen by water plants at different depths of a lake. | depth | m | 1, 3, 5, 8, 12 | release of oxygen | mg/h | 9.0, 7.0, 4.5, 1.8, 0.3 | The release of oxygen falls with depth | The release of oxygen does not depend on depth ;; The release of oxygen is the greatest at 8 m ;; The release of oxygen grows evenly with depth | Less light reaches the deeper plants | Deeper plants have no carbon dioxide ;; Deeper plants get more red light ;; The water pressure releases oxygen | Water absorbs light, so photosynthesis becomes weaker with depth.
Plots of a dry grassland got different amounts of water during one summer. | added water | cm | 0, 5, 10, 20, 40 | new plant mass | g/m² | 110, 180, 240, 320, 325 | The plant mass grows with the water up to about 20 cm and then hardly changes | The plant mass falls when water is added ;; The plant mass is proportional to the water over the whole range ;; Water has no effect on the plant mass | At first water limits growth, and later another factor does | Plants stop respiration when they get water ;; The soil freezes when water is added ;; Water makes the day longer | When water is no longer the limiting factor, for example nitrogen becomes one.
""")
labs1("v14_lab", 3, """
Ponds in a field station got no fertilizer, nitrogen, phosphorus, or both. After a month the mass of algae was measured. | the nutrients that were added | the mass of algae | the volume of the ponds ;; the month in which the ponds were studied | the ponds without fertilizer | the ponds with nitrogen ;; the ponds with phosphorus ;; the ponds with both nutrients
Trays of grass grew under 100, 75, 50, and 25% of full light for six weeks. Then the dry mass was measured. | the share of full light | the dry mass of the grass | the amount of water ;; the kind of soil | the trays with 100% of light | the trays with 75% of light ;; the trays with 50% of light ;; the trays with 25% of light
""")

# ================= 2.1 ecosystem services =================
sets1("v21_serv", 1, """
provisioning services : timber from a forest ; fish from the sea ; fresh water from a mountain stream ; medicine made from a plant
regulating services : a wetland that filters water ; trees that take up carbon dioxide ; mangroves that protect a coast from waves ; owls that keep the number of mice low
cultural services : hiking in a national park ; a lake that is sacred for a people ; bird watching ; a school trip to a forest
supporting services : formation of soil ; cycling of nutrients ; photosynthesis that gives energy to the food web
""", "Which of these belongs to this group: {}?", "Which of these does **not** belong to this group: {}?", "To which group of ecosystem services does this belong: {}?")
deck1("v21_deck", 2, """
A city pays farmers to keep the forest in the hills above its reservoir. Which service does it pay for? | Filtering of water | Tourism ;; Pollination of fruit trees ;; Production of timber | It can be cheaper than building a plant that cleans the water.
Mangroves on a coast are cut down for shrimp ponds. Which service is lost first when a storm comes? | Protection of the shore from waves | Pollination of crops ;; Fixing of nitrogen gas by lightning ;; Formation of petroleum | The roots and stems of mangroves slow the waves and hold the soil.
Almond growers rent bee hives every spring. What does this show about pollination? | It is a service that has a price when wild insects are too few | It is a cultural service ;; Almonds are pollinated only by wind ;; It works without living things | The loss of wild pollinators costs money.
Wetlands around a river are drained. What is likely to happen downstream? | Floods become higher | Floods stop ;; The water becomes cleaner ;; The groundwater rises | Wetlands hold water like a sponge and release it slowly.
Why is it hard to keep ecosystem services when land is sold? | Many of them have no market price, so they are left out of the decision | They bring no benefit to people ;; They belong to only one owner by law ;; They grow when the ecosystem is removed | A parking lot brings income at once, while clean air has no bill.
Which population has the best chance to survive a new disease? | A population with high genetic diversity | A population of identical plants ;; A population that went through a bottleneck ;; A population with one pair of parents | Some individuals may have genes that protect them.
A hurricane leaves 30 birds of a species that had 5000. The number recovers, but the birds are now very much alike. What is this called? | A genetic bottleneck | Resource partitioning ;; A trophic cascade ;; Coevolution | The few survivors carry only a part of the old genes.
Two forests have 100 trees each and five species. In forest A there are 20 trees of each species, and in forest B 96 trees belong to one species. What is true? | Both have the same species richness, but A has a greater evenness | A has a greater richness, and the evenness is the same ;; B has a greater richness ;; Both have the same evenness | Richness is the number of species, and evenness shows how equal their shares are.
Which ecosystem is likely to recover the best after a fire or a drought? | One with many species | One with a single crop ;; One with the fewest species ;; One in which all individuals have the same genes | In a diverse community other species can take over the work of those that were lost.
A meadow is replaced by a field of one kind of corn. Which kinds of diversity fall? | Both the number of species and the genetic diversity | Only the number of species ;; Only the genetic diversity ;; None of them | There are fewer species, and the corn plants are very similar.
Which step would strengthen regulating services in a city? | Planting trees along the streets | Widening the parking lots ;; Covering a stream with concrete ;; Cutting down a park to build a stadium | Trees cool the air, filter dust, and slow runoff.
A specialist and a generalist live in a forest that is cut into small parts. Which one is at a greater risk? | The specialist, because it needs particular food or a particular habitat | The generalist, because it eats many kinds of food ;; Both equally, because the area is the same ;; Neither, because small forests are safer | Specialists lose more when their habitat is lost.
""")
facts1("v21_fact", 1, "biodiversity and ecosystem services", """
+ Biodiversity includes the diversity of genes, species, and habitats.
+ Species richness is the number of different species in a place.
+ Human activity can weaken ecosystem services.
+ Pollination by insects is important for many food crops.
+ A bottleneck reduces the genetic diversity of a population.
+ Wetlands reduce floods and filter water.
+ A diverse ecosystem usually recovers better after a disturbance.
+ The loss of an ecosystem service can have economic consequences.
- Species richness is the total number of individuals of one species.
- A bottleneck raises the genetic diversity of a population.
- Ecosystem services are useful only to wild animals.
- Draining wetlands protects towns from floods.
- All food crops are pollinated by wind.
- A field with a single crop has a high biodiversity.
- Cultural services include the production of timber and fish.
- Large specialists are the least likely to be harmed when habitat is lost.
""")
@tpl("v21_value", 2)
def _(R):
    a = R.choice([20, 40, 50, 80, 120, 200, 250, 400]); v = R.choice([1200, 1500, 2000, 2500, 4000, 5000, 6000]); c = R.choice([300, 400, 500, 600, 800, 1000]); w = R.randrange(3); pl = R.choice(["A wetland", "A mangrove forest", "A river forest", "A salt marsh"])
    T_ = f"{pl} of {a} hectares gives services worth \\${v} per hectare a year."
    if w == 0: return an(R, f"{T_} What are they worth in {R.choice([1])} year for the whole area?".replace("in 1 year for", "in a year for"), a * v, [v, F(v, a), a * v * 10, F(a * v, 2)], f"${a} \\cdot {v} = {a * v}$ dollars.", " dollars") if ok(a * v, 3) else None
    if w == 1: return an(R, f"{T_} Its protection costs \\${c} per hectare a year. What is the net benefit of the whole area in a year?", a * (v - c), [a * v, a * c, v - c, a * (v + c)], f"${a} \\cdot ({v} - {c}) = {a * (v - c)}$ dollars.", " dollars") if ok(a * (v - c), 3) and v > c else None
    k = R.choice([10, 20, 25, 40, 50]); return an(R, f"{T_} {k}% of its area is drained. What is the yearly loss?", F(a * v * k, 100), [F(a * v * (100 - k), 100), a * v, F(v * k, 100), F(a * v * k, 1000)], f"$\\frac{{{k}}}{{100}} \\cdot {a} \\cdot {v} = {n_(F(a * v * k, 100))}$ dollars.", " dollars") if ok(F(a * v * k, 100), 3) else None
@tpl("v21_rich", 2)
def _(R):
    sp = R.choice([["oak", "maple", "pine", "birch", "elm"], ["robin", "crow", "finch", "jay", "wren"], ["bass", "perch", "carp", "trout", "pike"], ["bee", "wasp", "moth", "beetle", "fly"]]); N_ = R.choice([50, 100, 200]); k = R.choice([4, 5]); sp = sp[:k]
    if N_ % k: return None
    ev = [N_ // k] * k; d = [0] * k; r = N_; 
    for i in range(1, k): d[i] = R.randint(1, N_ // 25 + 1); r -= d[i]
    d[0] = r; less = ev[:]; less[-1] = 0; less[0] += ev[-1]; c = [("A", ev), ("B", d)]; w = R.randrange(2)
    if w: c = [("A", d), ("B", ev)]
    tb = f"The number of individuals was counted in two places.\n\n| | {' | '.join(sp)} |\n|" + "---|" * (k + 1) + "\n" + "\n".join(f"| place {a} | {' | '.join(map(str, b))} |" for a, b in c) + "\n\n"; g, h = ("B", "A") if w else ("A", "B")
    return mc(tb + "Which conclusion is correct?", f"The richness is the same, and place {g} has a greater evenness", [f"The richness is the same, and place {h} has a greater evenness", f"Place {g} has a greater richness", f"Place {h} has a greater richness", "Both the richness and the evenness are the same"], f"There are {k} species in each place. In place {g} their shares are equal, and in place {h} most of the individuals belong to one species.")
comp1("v21_comp", 2, """
The table shows the estimated value of the services of several ecosystems. | yearly value | thousand dollars per hectare | 1 | grassland : 2-5 ; temperate forest : 3-6 ; lake : 8-14 ; salt marsh : 20-40 ; coral reef : 60-120
Beekeepers counted the fruit on 100 flowers of apple trees. | number of fruits | - | 0 | flowers covered with a net : 2-6 ; flowers open only to wild bees : 20-40 ; flowers open to all insects : 45-70 ; flowers pollinated by hand : 60-85
""")
trend1("v21_trend", 2, """
Scientists compared plots of a meadow with different numbers of plant species during a dry year. | number of plant species | - | 1, 2, 4, 8, 16 | loss of plant mass in the dry year | g/m² | 180, 150, 110, 70, 45 | Plots with more species lost less plant mass | Plots with more species lost more plant mass ;; The loss was the same in all plots ;; The smallest loss was in the plot with one species | In a diverse plot some species stand drought well and make up for the others | Plots with many species got more rain ;; One species uses less water than sixteen individuals ;; Drought kills only rare species | Diversity makes an ecosystem more stable.
A river basin lost its wetlands step by step. The highest water level after a storm of the same strength was compared. | wetlands left | % | 100, 80, 60, 40, 20 | height of the flood | m | 1.2, 1.5, 1.9, 2.5, 3.2 | The fewer wetlands are left, the higher the flood | The fewer wetlands are left, the lower the flood ;; The height does not depend on the wetlands ;; The flood is the highest when half of the wetlands are left | Wetlands hold back water and release it slowly | Wetlands add water to the river during a storm ;; Wetlands make storms stronger ;; Wetlands stop evaporation from the sea | Without wetlands the water runs into the river at once.
""")
# ================= 2.2 island biogeography =================
@tpl("v22_isl", 1)
def _(R):
    ar = R.sample([2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000], 2); ds = R.sample([5, 10, 20, 50, 100, 200, 400, 800], 2); a, b = sorted(ar); c, d = sorted(ds); most = R.random() < .5; al = [(x, y) for x in (a, b) for y in (c, d)]; R.shuffle(al); r = (b, c) if most else (a, d); nm = "ABCD"
    tb = "| island | area, km² | distance from the mainland, km |\n|---|---|---|\n" + "\n".join(f"| {nm[i]} | {x} | {y} |" for i, (x, y) in enumerate(al)) + "\n\n"
    return fixed(f"Four islands have the same climate.\n\n{tb}Which one is expected to have the {'greatest' if most else 'smallest'} number of species?", [f"Island {x}" for x in nm], al.index(r), f"Island {nm[al.index(r)]} is {'large and close' if most else 'small and far'}: it has {'a high immigration and a low extinction rate' if most else 'a low immigration and a high extinction rate'}.")
@tpl("v22_rate", 2)
def _(R):
    i, e = R.choice([2, 3, 4, 5, 6, 8, 10, 12]), R.choice([1, 2, 3, 4, 5, 6, 7, 9]); s = R.choice([20, 30, 40, 45, 60, 80, 100]); t = R.choice([2, 3, 4, 5]); 
    if i == e or s + (i - e) * t <= 0: return None
    v = s + (i - e) * t; return an(R, f"An island has {s} species of {R.choice(['birds', 'insects', 'plants', 'snails'])}. Every year {i} new species arrive, and {e} disappear. How many species will there be in {t} years if the rates stay the same?", v, [s + i * t, s - (i - e) * t, s + (i - e), s + (i + e) * t], f"Every year the number changes by ${i} - {e} = {i - e}$: ${s} {'+' if i > e else '-'} {abs(i - e)} \\cdot {t} = {v}$.", " species")
@tpl("v22_area", 3)
def _(R):
    s = R.choice([10, 12, 15, 20, 24, 30, 40, 50]); k = R.choice([1, 2]); a = R.choice([1, 2, 5, 8, 10]); w = R.randrange(2); q = R.choice(["lizards", "birds", "beetles", "butterflies"]); A = a * 10 ** k
    if w: return an(R, f"On a group of islands a tenfold larger area goes with twice as many species of {q}. An island of {a} km² has {s} species. How many species are expected on an island of {A} km²?", s * 2 ** k, [s * 10 ** k, s * 2 * (k + 1) if k == 1 else s * 2, s + 2 * k, s * (2 ** k + 1)], f"The area is ${10 ** k}$ times larger, which is {k} step{'s' if k > 1 else ''} of ten: ${s} \\cdot 2^{k} = {s * 2 ** k}$.", " species")
    return an(R, f"On a group of islands a tenfold larger area goes with twice as many species of {q}. A forest of {A} km² is cut down to {a} km², and the rule holds for it too. It had {s * 4} species. How many are left in the end?", s * 4 // 2 ** k, [s * 4 // 2 ** k + s, F(s * 4, 10 ** k) if s * 4 % 10 ** k == 0 else None, s * 4 - 2, s * 4 // 2 ** k + s // 2], f"The area becomes ${10 ** k}$ times smaller, and the number of species $2^{k} = {2 ** k}$ times smaller: $\\frac{{{s * 4}}}{{{2 ** k}}} = {s * 4 // 2 ** k}$.", " species")
deck1("v22_deck", 2, """
Why do large islands have more species than small ones at the same distance? | They have more habitats and larger populations, so fewer species die out | They are always closer to the equator ;; New species cannot reach small islands at all ;; Large islands have no predators | A large population is less likely to disappear by chance.
Why do islands near the mainland have more species than far ones of the same size? | New species reach them more often | Their species live longer ;; The sea around them is colder ;; They have no extinctions | Only some animals and seeds can cross a wide sea.
What does equilibrium mean in the theory of island biogeography? | As many species arrive as die out, so the number stays about the same | No species arrive, and none die out ;; The same species live on the island forever ;; The island has as many species as the mainland | The list of species changes, but their number does not.
Why are island species often harmed so much by new predators such as rats? | They evolved without such predators and have no defense against them | They reproduce faster than the predators ;; They are all generalists ;; They eat the predators' food | Many island birds cannot fly and nest on the ground.
Many species on a remote island eat only one kind of food. Why is this common? | Limited resources on the island favor specialists | The island has more food than the mainland ;; Specialists reach islands more easily ;; Generalists cannot live on land | Species divide the few resources among themselves.
How is a city park like an island? | It is a small habitat surrounded by land that many species cannot cross | It is surrounded by salt water ;; It has no plants from the region ;; It has the same species as a forest of any size | The theory also works for patches of habitat on land.
Two small reserves are joined by a strip of forest. What does the strip do? | It lets animals move between them, so fewer populations die out | It keeps the animals of the two reserves apart ;; It lowers the genetic diversity ;; It makes the two reserves smaller | Such a strip is called a wildlife corridor.
A road divides a forest into two halves. Which animals suffer the most? | Species that need a large territory and do not cross roads | Species that live in cities ;; Birds that fly over long distances ;; Weeds of the roadside | Each half can support only a smaller population.
A volcanic eruption kills all life on an island. Ten years later it has spiders, ferns, and sea birds. What does this show? | Species from other places settle on the island again | The old species survived in the lava ;; New species formed in ten years ;; The island has no connection with other land | Wind and animals carry spiders, spores, and seeds.
What happens to the rate of immigration of new species as an island fills up? | It falls, because most arrivals belong to species that are already there | It grows, because there is more food ;; It stays at zero ;; It becomes equal to the area of the island | The rate of extinction grows at the same time.
One large reserve or four small ones with the same total area: which is usually better for bears? | One large reserve, because a bear needs a large territory | Four small ones, because bears avoid each other ;; There is no difference, because the area is the same ;; Four small ones, because they have less edge | Small reserves also have more edge per area.
""")
facts1("v22_fact", 1, "island biogeography", """
+ A larger island usually has more species.
+ An island close to the mainland usually has more species than a distant one.
+ The extinction rate is usually higher on small islands.
+ Many island species are found nowhere else.
+ Invasive species are a special danger for islands.
+ The theory can be used to plan nature reserves.
+ Wildlife corridors lower the risk of extinction in small habitats.
+ At equilibrium the number of species stays about the same while the species change.
- Small islands usually have more species than large ones.
- The distance from the mainland has no effect on the number of species.
- The immigration rate is the highest on distant islands.
- Cutting a forest into small parts raises the number of species that need a large territory.
- At equilibrium no species dies out any more.
- Island species have strong defenses against all new predators.
- The theory works only for real islands in the sea.
- A corridor between reserves isolates their populations.
""")
terms1("v22_term", 1, """
endemic species = a species that is found in only one region and nowhere else
immigration rate = the number of new species that arrive in a period of time
extinction rate = the number of species that disappear from a place in a period of time
habitat fragmentation = the division of a habitat into small separate parts
wildlife corridor = a strip of habitat that joins two reserves
specialist species = a species that needs a narrow range of food or habitat
generalist species = a species that can use many kinds of food and habitat
edge effect = the change of conditions at the border of a habitat
adaptive radiation = the rise of many species from one ancestor in different niches
""")
trend1("v22_trend", 2, """
Biologists counted lizard species on islands of the same size at different distances from a large land. | distance from the large land | km | 5, 20, 80, 200, 600 | number of lizard species | - | 42, 31, 20, 12, 5 | The farther the island, the fewer species it has | The farther the island, the more species it has ;; The distance has no effect ;; Islands at 80 km have the most species | Fewer lizards reach distant islands | Distant islands are always larger ;; Lizards die out faster near the land ;; The climate is the same on all islands | The immigration rate falls with distance.
A rainforest was cut into pieces. Ten years later the species of birds in the pieces were counted. | area of the piece | ha | 1, 10, 100, 1000, 10000 | number of bird species | - | 15, 38, 74, 120, 190 | Larger pieces keep more species | Smaller pieces keep more species ;; All pieces keep the same number of species ;; The number of species is proportional to the area | Small populations in small pieces die out more easily | Birds prefer the edge of a forest to its inner part ;; Small pieces get more rain ;; New species appear quickly in large pieces | When the area becomes ten times larger, the number of species grows by much less than ten times.
""")
comp1("v22_comp", 2, """
The table shows the number of plant species on several islands. | number of species | - | 0 | island P : 20-40 ; island Q : 45-90 ; island R : 100-180 ; island S : 200-320 ; island T : 10-18
""")
# ================= 2.3 succession, tolerance, disturbance =================
order1("v23_order", 1, """
primary succession on bare rock | lichens and mosses ; grasses and small herbs ; shrubs ; fast-growing trees that need much light ; slow-growing trees that stand shade | Each group changes the soil and the light for the next one.
secondary succession in an abandoned field | annual weeds ; perennial grasses ; shrubs and pine seedlings ; a pine forest ; an oak and hickory forest | The soil is already there, so it starts with weeds and not with lichens.
the filling of a small lake | open water with plankton ; water lilies and other floating plants ; reeds and cattails at the edge ; a marsh ; a wet meadow with the first trees | Dead plants and sediment fill the lake from its edge.
""")
sets1("v23_type", 1, """
primary succession : plants on new lava ; life on rock left by a melting glacier ; the first plants on a new volcanic island
secondary succession : plants after a forest fire ; weeds on an abandoned farm ; trees growing back after logging ; recovery of a forest after a hurricane
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "")
sets1("v23_dist", 1, """
natural disturbances that come back in regular seasons : yearly floods of a river plain ; dry-season fires in a savanna ; monsoon rains
natural changes over very long times : a shift between ice ages and warm periods ; rise and fall of the sea level over thousands of years ; movement of continents
changes caused by people : clearing of a forest for a mine ; release of warm water by a power plant ; draining of a swamp for a road
""", "Which of these belongs to this group: {}?", "Which of these does **not** belong to this group: {}?", "To which group does this belong: {}?")
deck1("v23_deck", 2, """
Why does primary succession take much longer than secondary succession? | Soil has to form first | The climate is always colder there ;; Seeds cannot reach bare rock ;; There are more herbivores on bare rock | After a fire or on an old field the soil, seeds, and roots are still there.
How do lichens help other plants to settle on rock? | They break down the rock and add organic matter, so soil begins to form | They cover the rock with salt ;; They keep all seeds away ;; They bring trees with their roots | Lichens are pioneer species.
Pines grow up in an old field, but under them only oak seedlings survive. Why? | Young oaks stand shade better than young pines | Young pines need shade, and there is none ;; Oaks grow faster than pines in full light ;; Pines poison their own seeds only | This is why oaks replace pines in the end.
Small fires are put out in a forest for 80 years. What is the result? | Dead wood collects, and a later fire is much stronger | No fire can start any more ;; The soil becomes wetter every year ;; The trees become resistant to fire | Small fires would have burned the dry wood bit by bit.
Salmon eggs need water between 5 and 14 °C. A power plant warms the river to 18 °C. What happens to the salmon? | They disappear from this part of the river, because the limit of tolerance is passed | They reproduce faster in the warmth ;; Nothing, because fish can live at any temperature ;; They turn into a species that likes warm water in one year | Every species has a range of conditions in which it can live.
Where in its range of tolerance does a species have the most individuals? | In the optimal range in the middle | At the lower limit ;; At the upper limit ;; Outside the range | Near the limits only a few individuals survive.
Which species usually come first after a disturbance? | Species with many small seeds that grow fast in full light | Large trees with few heavy seeds ;; Species that need deep shade ;; Top predators with large territories | They are pioneer species, and most of them are r-selected.
A beaver builds a dam, and a pond forms with frogs, ducks, and water plants. What kind of species is the beaver? | An ecosystem engineer | An invasive species ;; A decomposer ;; A producer | It changes the habitat for many other species.
Lichens disappear from trees near a smelter but grow well 50 km away. How can people use this? | As a sign of the quality of the air | As a source of sulfur ;; As food for the workers ;; As a method to stop the pollution | Lichens are an indicator species: they are sensitive to sulfur dioxide.
The climate becomes drier over 10,000 years. Which populations are the most likely to survive? | Those with enough genetic differences for natural selection to act | Those with identical individuals ;; Those with the smallest number of individuals ;; Those that cannot move | Some individuals are better suited to the new conditions and leave more offspring.
What is typical of a mature forest compared with a field in its second year after being abandoned? | More biomass and a more complex food web | Less biomass and fewer species ;; Only annual plants ;; No decomposers | Biomass and the number of species grow during succession.
Birds of a species start to breed two weeks earlier than 50 years ago, and the caterpillars that they eat appear three weeks earlier. What is the danger? | The chicks hatch after the best time for food | The chicks hatch before there are any caterpillars ;; The birds get too much food ;; The caterpillars eat the eggs | A change in timing can separate a species from its food.
""")
facts1("v23_fact", 1, "succession and disturbance", """
+ Pioneer species are the first to settle in a bare place.
+ Secondary succession begins where soil is already present.
+ A keystone species has a much larger effect than its number suggests.
+ Some pine cones open only after a fire.
+ The sea level has changed many times because of changes in the amount of ice on land.
+ Each species can live only within its range of tolerance.
+ An indicator species shows the condition of an ecosystem.
+ Migration of animals can be a response to a natural disruption.
- Lichens appear only at the end of succession.
- Primary succession begins on fertile soil.
- A forest fire always leads to primary succession.
- Every disturbance is caused by people.
- All species have the same range of tolerance for temperature.
- The climate of the Earth did not change before there were people.
- Biomass falls during the whole course of succession.
- A keystone species is always the most numerous one.
""")
TOL = [("water temperature", "°C", [("brook trout", 0, 20), ("perch", 2, 30), ("carp", 3, 35), ("mosquito fish", 8, 38), ("arctic char", 0, 16), ("sunfish", 5, 32)]), ("pH of the lake", "", [("brook trout", 5, 9), ("smallmouth bass", 6, 9), ("crayfish", 6, 10), ("snails", 7, 9), ("wood frog eggs", 4, 9), ("mayfly larvae", 6, 9), ("acid-loving algae", 2, 6)]), ("salinity", "g/L", [("mangrove crab", 5, 45), ("freshwater snail", 0, 3), ("oyster", 8, 35), ("coral", 32, 42), ("flounder", 2, 36), ("brine shrimp", 30, 250)])]
@tpl("v23_tol", 2)
def _(R):
    q, u, sp = R.choice(TOL); sp = R.sample(sp, 4); x = R.choice([12, 18, 22, 26, 31, 34] if u == "°C" else [4, 5, 6, 7, 9] if not u else [1, 4, 10, 20, 34, 38, 50]); live = [a for a, lo, hi in sp if lo <= x <= hi]
    if any(x in (lo, hi) for _, lo, hi in sp) or not 1 <= len(live) <= 3: return None
    nm = lambda s: "only " + s[0] if len(s) == 1 else " and ".join(s) if len(s) == 2 else ", ".join(s[:-1]) + ", and " + s[-1]; un = f" {u}" if u else ""; al = [[a for j, (a, _, _) in enumerate(sp) if b >> j & 1] for b in range(1, 15)]; al = [a for a in al if a != live]; al.sort(key=lambda a: len(set(a) ^ set(live))); c = al[:6]; R.shuffle(c)
    tb = f"| species | range of tolerance for the {q} |\n|---|---|\n" + "\n".join(f"| {a} | {lo} to {hi}{un} |" for a, lo, hi in sp) + "\n\n"
    return mc(f"{tb}The {q} changes to {x}{un} and stays there. Which of these species can still live in this place?", up(nm(live)), [up(nm(a)) for a in c[:3]], f"A species survives if {x}{un} lies inside its range. The others are outside their limits.")
@tpl("v23_cover", 2)
def _(R):
    b = [R.randint(60, 75), R.randint(25, 40), R.randint(5, 12)]; k = R.choice([0, 1]); nm = ["bare ground", "grasses", "shrubs", "trees"]; rows = [[R.randint(55, 70), R.randint(25, 30), 0, 0], [R.randint(12, 20), R.randint(50, 60), R.randint(10, 20), 0], [R.randint(3, 6), R.randint(20, 28), R.randint(38, 46), 0], [R.randint(1, 3), R.randint(5, 10), R.randint(12, 20), 0]]
    for r in rows: r[3] = 100 - sum(r)
    if min(r[3] for r in rows) < 0: return None
    o = [0, 1, 2, 3]; R.shuffle(o); L_ = "PQRS"; tb = "| plot | " + " | ".join(nm) + " |\n|---|---|---|---|---|\n" + "\n".join(f"| {L_[i]} | " + " | ".join(f"{x}%" for x in rows[o[i]]) + " |" for i in range(4)) + "\n\n"; w = R.randrange(2); at = {o[i]: L_[i] for i in range(4)}
    if w: a = R.choice([0, 3]); return fixed(f"Four plots of the same region were burned in different years. The table shows what covers the ground.\n\n{tb}Which plot was burned the {'most recently' if a == 0 else 'longest ago'}?", [f"Plot {x}" for x in L_], L_.index(at[a]), "After a fire grasses come first, then shrubs, and then trees. " + ("There is the most bare ground soon after the fire." if a == 0 else "There are the most trees a long time after the fire."))
    r = ", ".join(at[i] for i in range(4)); out = set()
    while len(out) < 3:
        z = list(L_); R.shuffle(z); z = ", ".join(z)
        if z != r: out.add(z)
    return mc(f"Four plots of the same region were burned in different years. The table shows what covers the ground.\n\n{tb}In which order were they burned, beginning with the most recent fire?", r, sorted(out), "After a fire grasses come first, then shrubs, and then trees.")
trend1("v23_trend", 2, """
A glacier is melting back. Scientists measured the nitrogen in the soil at places that became free of ice at different times. | time since the ice left | years | 5, 25, 50, 100, 200 | nitrogen in the soil | g/m² | 4, 30, 120, 240, 260 | Nitrogen collects in the soil during succession, fast at first and then slowly | The amount of nitrogen falls with time ;; The nitrogen does not change after the ice leaves ;; The nitrogen grows faster and faster until the end | Plants with nitrogen-fixing bacteria and dead plant matter enrich the soil | The ice had contained all this nitrogen ;; Trees take nitrogen gas from the air with their leaves ;; The rock turns into nitrogen | Alders live with bacteria that fix nitrogen. Later the losses become about equal to the supply.
Plant species were counted in an abandoned field. | time since the last crop | years | 1, 5, 15, 40, 100 | number of plant species | - | 18, 32, 48, 65, 72 | The number of species grows during succession | The number of species falls during succession ;; The number of species stays the same ;; The number of species is the greatest in the first year | The plants create more kinds of habitat and a deeper soil with time | The field gets more fertilizer every year ;; The first weeds live for a hundred years ;; The animals of the field do not eat plants | Trees, shrubs, and herbs of different heights give room to many species.
""")
labs1("v23_lab", 3, """
Plots of a prairie were burned every year, every 4 years, every 20 years, or never. Then the species of plants were counted. | how often a plot is burned | the number of plant species | the size of the plots ;; the type of soil | the plots that were never burned | the plots burned every year ;; the plots burned every 4 years ;; the plots burned every 20 years
Eggs of trout were kept in water of 8, 12, 16, and 20 °C. A hatchery normally uses 12 °C. The share of eggs that hatched was counted. | the temperature of the water | the share of eggs that hatch | the amount of oxygen in the water ;; the number of eggs in a tank | the eggs at 12 °C | the eggs at 8 °C ;; the eggs at 16 °C ;; the eggs at 20 °C
""")
