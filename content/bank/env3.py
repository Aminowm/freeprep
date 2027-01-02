"""AP Environmental Science, part 3: units 5-6 (land and water use; energy). English only."""
from .env import *
# ================= 5.1 agriculture =================
sets1("v51_soil", 1, """
methods that protect soil from erosion : plowing along the contour lines of a hill ; planting rows of trees as windbreaks ; no-till planting ; building terraces on a steep slope
methods that bring nutrients back to the soil : rotating corn with beans ; spreading compost ; plowing in a green cover crop ; spreading manure from the farm's own cows
practices that damage soil : plowing straight down a slope ; letting too many cattle graze on one pasture ; leaving fields bare in winter ; growing one crop year after year
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
sets1("v51_green", 1, """
parts of the Green Revolution : new high-yield varieties of wheat and rice ; synthetic fertilizers ; large-scale irrigation ; tractors and combines in place of hand work
parts of traditional low-input farming : saving seeds of many local varieties ; weeding by hand ; letting fields rest for some years ; using animals to pull the plow
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v51_deck", 2, """
What is the main advantage of the Green Revolution? | More food from the same area of land | Less use of fuel ;; A greater variety of crops in each field ;; No need for fertilizers | New varieties, fertilizers, irrigation, and machines raised the yields.
Which disadvantage did the Green Revolution have? | A greater use of fossil fuels, water, and chemicals | Lower yields of grain ;; More people working in the fields by hand ;; A smaller use of irrigation | High yields depend on large inputs.
A whole region grows one variety of potato. What is the danger? | One disease can destroy the whole harvest | The potatoes will cross with wheat ;; The soil will turn into clay ;; The number of insects will fall to zero | All the plants are genetically alike. This happened in Ireland in the 1840s.
Why does slash-and-burn farming in a rainforest work only for a few years? | The nutrients of the ash are used up or washed away | The ash makes the soil too fertile ;; The rain stops when the trees are gone for a day ;; The crops turn into trees | Most of the nutrients were in the burned plants and not in the soil.
Why do cattle in a feedlot grow faster than on a pasture? | They get energy-rich grain and move little | They eat only grass ;; They get no water ;; They live without bacteria | The meat is cheaper, but the waste and the use of antibiotics are a problem.
What is the main environmental problem of a large feedlot? | Its waste can pollute the water with nutrients and bacteria | It uses too much land per animal ;; It lowers the production of methane ;; It makes the soil too dry | Thousands of animals live on a small area.
What is the main disadvantage of free-range grazing? | It needs more land for each animal | It needs more antibiotics ;; It produces a lake of liquid waste ;; It uses more grain | The meat costs more, but the manure is spread over the land.
A hillside is plowed across the slope along its contour lines. Why? | The furrows hold water back, so less soil is washed away | The water runs down faster ;; The crops get more sunlight ;; The tractor uses no fuel | Each furrow acts like a small dam.
How does no-till farming protect the soil? | Roots and plant remains stay in place and cover the ground | The soil is turned over more often ;; Weeds are burned every week ;; The field stays bare all winter | The soil is not disturbed, so wind and water carry away less of it.
Why are beans planted between two seasons of corn? | They add nitrogen compounds to the soil | They take all the water from the soil ;; They need more nitrogen fertilizer than corn ;; They turn the soil into sand | This is crop rotation. It also breaks the life cycle of pests.
How would eating less beef change the use of land? | Less land would be needed for feed and pasture | More land would be needed for feed ;; The use of land would not change ;; All land would become desert | Beef needs about 20 times as much land as plant food with the same amount of protein.
Too many goats graze on a dry grassland. What can happen in the end? | The plants disappear, and the land turns into desert | The grass grows back thicker ;; The soil becomes deeper ;; The climate becomes wetter | The process is called desertification. Rotational grazing helps to prevent it.
""")
facts1("v51_fact", 1, "agriculture", """
+ Synthetic fertilizers can be washed from fields into rivers.
+ Genetically modified crops can be made resistant to insects.
+ Terraces reduce erosion on steep slopes.
+ Crop rotation helps to keep the soil fertile.
+ Feedlots produce much meat on a small area of land.
+ Windbreaks reduce the erosion of soil by wind.
+ Meat production releases methane.
+ Plowing makes soil easier to erode.
- No-till farming increases erosion.
- Monocultures have a high genetic diversity.
- Feedlots produce almost no waste.
- Synthetic fertilizers add much organic matter to the soil.
- The Green Revolution reduced the use of irrigation.
- Overgrazing makes the soil of a pasture deeper.
- It takes less land to produce a kilogram of beef than a kilogram of wheat.
- Contour plowing is used on flat land to drain swamps.
""")
@tpl("v51_feed", 2)
def _(R):
    f = {"beef": R.choice([7, 8, 10, 12]), "pork": R.choice([3, 4]), "chicken": R.choice([2, F(5, 2)])}; a, b = R.sample(list(f), 2); m = R.choice([10, 20, 40, 50, 60, 80, 100, 200]); w = R.randrange(3); tb = "| meat | feed for 1 kg of meat |\n|---|---|\n" + "\n".join(f"| {x} | {n_(y)} kg |" for x, y in f.items()) + "\n\n"
    if w == 0: return an(R, tb + f"How much feed is needed to produce {m} kg of {a}?", m * f[a], [m * f[b], F(m) / f[a], m + f[a], m], f"${m} \\cdot {n_(f[a])} = {n_(m * f[a])}$ kg.", " kg")
    if f[a] < f[b]: a, b = b, a
    if w == 1: return an(R, tb + f"A family eats {m} kg of {a} a year and changes to the same amount of {b}. How much feed is saved?", m * (f[a] - f[b]), [m * f[a], m * f[b], f[a] - f[b], m * (f[a] + f[b])], f"${m} \\cdot ({n_(f[a])} - {n_(f[b])}) = {n_(m * (f[a] - f[b]))}$ kg.", " kg")
    g = R.choice([2, 4, 5, 6, 8]) * 1000; r = F(g) / f[a]; return an(R, tb + f"A field gives {g} kg of grain for feed. How much {a} can be produced with it?", r, [g * f[a], F(g) / f[b], g - f[a], 2 * r], f"$\\frac{{{g}}}{{{n_(f[a])}}} = {n_(r)}$ kg.", " kg") if ok(r, 3) else None
@tpl("v51_yield", 1)
def _(R):
    a = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20, 25, 40, 50]); y = R.choice([2, F(5, 2), 3, 4, 5, 6, 8]); n = R.choice([200, 250, 400, 500]); w = R.randrange(3); c = R.choice(["wheat", "rice", "corn", "barley"]); t = a * y
    if w == 0: p = F(t * 1000, n); return an(R, f"A farm of {a} hectares harvests {n_(y)} tons of {c} per hectare. One person needs {n} kg of grain a year. How many people can the farm feed? (1 t = 1000 kg)", p, [10 * p, p / 10, F(t, 1) if t != p else None, F(y * 1000, n)], f"The harvest is ${a} \\cdot {n_(y)} = {n_(t)}$ t = {n_(t * 1000)} kg. $\\frac{{{n_(t * 1000)}}}{{{n}}} = {n_(p)}$.", " people") if F(p).denominator == 1 and ok(p, 3) else None
    if w == 1: k = R.choice([10, 20, 25, 30, 40, 50, 60, 75, 80, 100, 150]); v = y * F(100 + k, 100); return an(R, f"A new variety of {c} raises the yield of {n_(y)} tons per hectare by {k}%. What is the new yield?", v, [y * F(k, 100) if k != 100 else 3 * y, y + k, y * F(100 - k, 100) if k < 100 else y, v + y], f"${n_(y)} \\cdot {n_(F(100 + k, 100))} = {n_(v)}$ tons per hectare.", " tons per hectare") if ok(v, 3) else None
    return an(R, f"A village needs {n_(t)} tons of {c} a year. Its fields give {n_(y)} tons per hectare. How many hectares does it have to plant?", a, [t * y, t - y, 2 * a, F(a, 2)], f"$\\frac{{{n_(t)}}}{{{n_(y)}}} = {a}$ ha.", " ha")
@tpl("v51_fert", 2)
def _(R):
    a = R.choice([5, 10, 20, 25, 40, 50, 80, 100]); m = R.choice([60, 80, 100, 120, 150, 180, 200]); u = R.choice([40, 50, 60, 70, 75, 80]); l = F(a * m * (100 - u), 100); w = R.randrange(2)
    if w: return an(R, f"A farmer spreads {m} kg of nitrogen per hectare on {a} hectares. The crop takes up {u}% of it. How much nitrogen is left and can be lost to water and air?", l, [F(a * m * u, 100) if u != 50 else a * m, a * m if u != 50 else 2 * a * m, F(m * (100 - u), 100), l / 10], f"${a} \\cdot {m} = {a * m}$ kg are spread. {100 - u}% of it is ${n_(l)}$ kg.", " kg") if ok(l, 3) else None
    return an(R, f"A crop needs {n_(F(m * u, 100))} kg of nitrogen per hectare, but it takes up only {u}% of what is spread. How much has to be spread per hectare?", m, [F(m * u * u, 10000), F(m * u, 100) + 100 - u, 2 * m, F(m * u, 200)], f"$\\frac{{{n_(F(m * u, 100))}}}{{{n_(F(u, 100))}}} = {m}$ kg.", " kg")
trend1("v51_trend", 2, """
Plots of wheat got different amounts of nitrogen fertilizer. | nitrogen | kg/ha | 0, 50, 100, 150, 200, 250 | yield | t/ha | 2.1, 3.4, 4.6, 5.3, 5.5, 5.5 | The yield grows with the nitrogen up to about 200 kg/ha and then hardly changes | The yield falls when nitrogen is added ;; The yield is proportional to the nitrogen over the whole range ;; The nitrogen has no effect | At high amounts something other than nitrogen limits the growth | Nitrogen turns into a poison for weeds only ;; Wheat stops photosynthesis at 150 kg/ha ;; The soil has no water at 0 kg/ha | More fertilizer then only costs money and pollutes the water.
Soil was collected below plots with the same slope and crop but with different ways of work. | way of work | - | plowing down the slope, plowing along the contours, strip cropping, no-till | lost soil | t/ha | 36, 18, 9, 3 | No-till farming lost the least soil | Plowing down the slope lost the least soil ;; All ways lost the same amount of soil ;; Strip cropping lost more soil than contour plowing | Roots and plant remains that stay in place hold the soil | No-till plots got less rain ;; Plowing makes the soil heavier ;; Furrows down the slope hold the water back | The less the soil is disturbed, the less of it is washed away.
""")
comp1("v51_comp", 2, """
The table shows the area of land that is needed for 1 kg of food. | area | m² | 0 | beef : 160-320 ; pork : 10-20 ; chicken : 8-14 ; beans : 6-10 ; wheat : 3-5
The table shows the water that is needed for 1 kg of food. | water | L | -2 | beef : 12000-16000 ; rice : 2000-3000 ; wheat : 1000-1800 ; potatoes : 200-400
""")
# ================= 5.2 irrigation =================
sets1("v52_kind", 1, """
drip irrigation : hoses with small holes that lead water to the roots ; the method with the smallest loss of water ; an expensive system for orchards and vegetables
flood irrigation : a whole field put under water ; the usual method for rice paddies ; a cheap method that can waterlog the soil
furrow irrigation : water that runs in trenches between rows of crops ; an old and cheap method that loses about one third of the water
spray irrigation : sprinklers that throw water into the air ; a center pivot that draws green circles on dry land ; a method that needs energy for pumps and nozzles
""", "Which of these describes {}?", "Which of these does **not** describe {}?", "Which method does this describe: {}?")
deck1("v52_deck", 2, """
Which method of irrigation loses the least water to evaporation and runoff? | Drip irrigation | Flood irrigation ;; Furrow irrigation ;; Spray irrigation at noon | Water drips slowly next to the roots. Only about 5% is lost.
Fields in a dry region have been irrigated for 50 years. A white crust covers the ground. What is it? | Salt left behind when the water evaporated | Nitrogen gas that froze ;; Chalk made by earthworms ;; Ash from volcanoes | This is salinization. It makes it hard for roots to take up water.
How can farmers wash salt out of the soil? | By flushing it with a large amount of fresh water | By adding more salty water ;; By letting the field dry completely ;; By spraying pesticides | The water carries the salt below the roots. Good drainage is needed.
The roots of plants in a waterlogged field die. Why? | They get no oxygen | They get too much light ;; They freeze ;; They get too much carbon dioxide from the air | Water fills the pores of the soil, so there is no air for the roots.
Farms on the Great Plains pump more water from the Ogallala Aquifer than rain brings back. What is the result? | The water table falls, and wells have to be deeper | The aquifer becomes larger ;; The water becomes salty because of the sea ;; The rain becomes heavier | Water is used much faster than it is renewed.
A city on the coast pumps much groundwater. Its wells turn salty. Why? | Sea water moves into the aquifer in place of the fresh water | Salt falls with the rain ;; Pumps turn fresh water into salt water ;; Fish bring salt into the wells | This is saltwater intrusion.
Around a well that is pumped hard, the water table has the shape of a funnel. What is it called? | A cone of depression | A rain shadow ;; A dead zone ;; An oxygen sag | Shallow wells nearby can run dry.
Why is it better to water a field early in the morning than at noon? | Less water evaporates | More water evaporates ;; Plants do not need water at noon ;; The soil takes up salt only in the morning | It is cooler, and there is less wind.
What is the largest human use of fresh water in the world? | Irrigation in agriculture | Drinking ;; Showers and toilets ;; Swimming pools | About 70% of the fresh water that people take is used in agriculture.
An aquifer lies between two layers of clay. Why does it refill slowly? | Water passes through the clay very slowly | Clay pushes water up ;; Clay turns water into ice ;; Rain does not fall on clay | It is a confined aquifer. It gets its water only where the rock layer reaches the surface.
Why do farmers in poor regions often use furrows although they waste water? | They are cheap and need no pumps or pipes | They lose the least water ;; They need no water ;; They add nitrogen to the soil | The best method also depends on the money that is available.
""")
facts1("v52_fact", 1, "irrigation and groundwater", """
+ Drip irrigation is the most efficient method but costs more to install.
+ Agriculture is the largest human use of fresh water.
+ Too much irrigation can waterlog the soil.
+ Evaporation of irrigation water leaves salt in the soil.
+ An aquifer can be emptied if water is pumped faster than it is renewed.
+ Spray irrigation needs energy for pumps.
+ Flood irrigation is often used for rice.
+ Saltwater intrusion threatens wells near the coast.
- Furrow irrigation loses the least water of all methods.
- Waterlogged soil contains too much oxygen for roots.
- Salt in the soil helps roots take up water.
- Groundwater is renewed within a few hours in every aquifer.
- Most of the fresh water that people use goes to drinking.
- Drip irrigation puts the whole field under water.
- Spray irrigation has no loss by evaporation.
- Pumping out groundwater raises the water table.
""")
@tpl("v52_need", 2)
def _(R):
    eff = {"furrow irrigation": R.choice([60, 65]), "flood irrigation": R.choice([70, 75, 80]), "spray irrigation": R.choice([75, 80, 85]), "drip irrigation": R.choice([90, 95])}; a, b = R.sample(list(eff), 2); w = R.randrange(4); g = R.choice([300, 400, 600, 900, 1200, 1500, 1800, 2400, 3600, 5400]); tb = "The table shows what part of the water reaches the roots.\n\n| method | share |\n|---|---|\n" + "\n".join(f"| {x} | {y}% |" for x, y in eff.items()) + "\n\n"
    if w < 2: v = F(g * 100, eff[a]); return an(R, tb + f"The crop in a field needs {g} m³ of water at its roots. How much water has to be supplied with {a}?", v, [F(g * eff[a], 100), F(g * (200 - eff[a]), 100), g + eff[a], F(g * (100 - eff[a]), 100)], f"$\\frac{{{g}}}{{{n_(F(eff[a], 100))}}} = {n_(v)}$ m³.", " m³") if ok(v, 3) else None
    if w == 2: v = F(g * eff[a], 100); return an(R, tb + f"A farmer supplies {g} m³ of water with {a}. How much of it is lost?", g - v, [v if v != g - v else 2 * v, F(g - v, 10), F(g * (100 - eff[b]), 100), g], f"{100 - eff[a]}% is lost: $\\frac{{{100 - eff[a]}}}{{100}} \\cdot {g} = {n_(g - v)}$ m³.", " m³") if ok(g - v, 3) else None
    if eff[a] <= eff[b]: a, b = b, a
    x, y = F(g * 100, eff[a]), F(g * 100, eff[b]); d = y - x; return an(R, tb + f"The crop needs {g} m³ of water at its roots. How much water does a farmer save by changing from {b} to {a}?", d, [F(g * (eff[a] - eff[b]), 100), x, y, 2 * d], f"$\\frac{{{g}}}{{{n_(F(eff[b], 100))}}} - \\frac{{{g}}}{{{n_(F(eff[a], 100))}}} = {n_(y)} - {n_(x)} = {n_(d)}$ m³.", " m³") if d > 0 and ok(d, 3) and ok(x, 4) and ok(y, 4) else None
@tpl("v52_aqui", 2)
def _(R):
    o, i = R.choice([5, 6, 8, 9, 10, 12, 15, 20, 25]), R.choice([1, 2, 3, 4, 5, 6]); n = o - i; t = R.choice([20, 25, 30, 40, 50, 60, 80, 100]); v = n * t; w = R.randrange(3)
    if n <= 0: return None
    if w == 0: return an(R, f"An aquifer holds {v} million m³ of water. Every year {o} million m³ are pumped out, and {i} million m³ come back with rain. In how many years will it be empty?", t, [F(v, o), F(v, i), F(v, o + i), 2 * t], f"The net loss is ${o} - {i} = {n}$ million m³ a year: $\\frac{{{v}}}{{{n}}} = {t}$.", " years")
    if w == 1: k = R.choice([2, 3, 4, 5, 8, 10]); return an(R, f"An aquifer holds {v} million m³ of water. Every year {o} million m³ are pumped out, and {i} million m³ come back with rain. How much water is left after {k} years?", v - k * n, [v - k * o, v + k * n, k * n, v - n], f"${v} - {k} \\cdot ({o} - {i}) = {v - k * n}$ million m³.", " million m³")
    d = R.choice([30, 40, 50, 60, 80, 90]); s = R.choice([40, 50, 60, 75, 80, 120, 150]); y = F(d * 100, s); return an(R, f"The water table lies {d} m above the bottom of an aquifer and falls by {s} cm a year. In how many years will the aquifer be empty?", y, [F(d, s) * 1000, d * s / 100 if d * s % 100 == 0 else 2 * y, y / 2, F(d * 10, s)], f"{d} m = {d * 100} cm: $\\frac{{{d * 100}}}{{{s}}} = {n_(y)}$.", " years") if ok(y, 3) else None
@tpl("v52_salt", 3)
def _(R):
    c = R.choice([F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(3, 5), F(4, 5), 1, F(3, 2)]); h = R.choice([200, 300, 400, 500, 600, 800, 1000]); a = R.choice([1, 2, 3, 4, 5]); v = h * 10 * a; m = c * v; w = R.randrange(2)
    if not ok(m, 3): return None
    if w: return an(R, f"Irrigation water contains {n_(c)} kg of salt per m³. A field of {a} hectare{'s' if a > 1 else ''} gets {h} mm of this water in a season, and all the salt stays in the soil. How much salt is it? (1 ha = 10,000 m²)", m, [10 * m, m / 10, c * h, 2 * m], f"The volume is ${n_(F(h, 1000))} \\cdot {a} \\cdot 10\\,000 = {n_(v)}$ m³. ${n_(c)} \\cdot {n_(v)} = {n_(m)}$ kg.", " kg")
    k = R.choice([5, 10, 20]); return an(R, f"Each year a hectare of a field gets {n_(h * 10)} m³ of water with {n_(c)} kg of salt per m³. How many tons of salt collect on a hectare in {k} years if nothing is washed out?", F(c * h * 10 * k, 1000), [F(c * h * 10, 1000) if k != 10 else F(c * h * 20, 1000), c * h * 10 * k, F(c * h * k, 1000), F(c * h * 20 * k, 1000)], f"In a year: ${n_(c)} \\cdot {n_(h * 10)} = {n_(c * h * 10)}$ kg. In {k} years: ${n_(F(c * h * 10 * k, 1000))}$ t.", " t")
trend1("v52_trend", 2, """
Tomato plants were watered with water of different salt content. | salt in the water | g/L | 0, 1, 2, 4, 8 | mass of tomatoes per plant | kg | 4.2, 4.1, 3.5, 2.2, 0.6 | Above about 1 g/L the harvest falls as the salt content grows | The harvest grows with the salt content ;; The salt has no effect ;; The harvest is the greatest at 4 g/L | Salt in the soil makes it hard for the roots to take up water | Salt feeds the plants with nitrogen ;; Salty water contains no oxygen atoms ;; Salt keeps the light away from the leaves | Salinization lowers the yields of irrigated fields.
The depth of the water table under a farming region was measured in wells. | year | - | 1960, 1975, 1990, 2005, 2020 | depth of the water table | m | 20, 27, 36, 47, 60 | The water table falls faster and faster | The water table rises ;; The water table stays at the same depth ;; The water table falls more slowly with time | More water is pumped out than comes back with rain | Rain brings more and more water into the aquifer ;; The wells push the water down ;; Plants stop using water | The depth grows by 7, 9, 11, and 13 m in equal periods.
""")
comp1("v52_comp", 2, """
The table shows the use of fresh water in a country. | +water | km³ a year | 0 | irrigation : 120-200 ; power plants : 30-60 ; factories : 15-30 ; homes : 12-28
Farmers measured the water that they needed for a hectare of vegetables. | water | m³ | -2 | furrows : 8000-9500 ; flooding : 7000-8000 ; sprinklers : 5500-6800 ; drip hoses : 4000-5000
""")
# ================= 5.3 pest control =================
sets1("v53_ipm", 1, """
biological control : ladybugs released against aphids ; a fish that eats mosquito larvae ; bacteria that infect caterpillars only
physical or mechanical control : pulling weeds by hand ; nets over fruit trees ; traps for beetles
cultural control by the way of farming : changing the crop every year ; planting several crops side by side ; planting after the pest has laid its eggs
chemical control : spraying an insecticide ; treating seeds with a fungicide ; an herbicide between the rows
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Of what kind of control is this an example: {}?")
sets1("v53_kill", 1, """
herbicides : chemicals against weeds ; a spray that kills dandelions in wheat
insecticides : chemicals against beetles and aphids ; DDT against mosquitoes
fungicides : chemicals against mold on grapes ; a treatment of seeds against mildew
rodenticides : chemicals against rats ; poisoned grain against mice
""", "Which of these belongs to the {}?", "", "To which group does this belong: {}?")
order1("v53_order", 2, """
the rise of resistance to a pesticide | a field is sprayed for the first time ; most of the insects die ; a few insects with resistance genes survive ; the survivors pass on their genes ; most insects of later generations are resistant ; the farmer needs more or stronger chemicals | This repeated race is called the pesticide treadmill.
the steps of integrated pest management | the farmer learns which pests live in the field ; the pests are counted regularly ; nets, traps, and natural enemies are used ; pesticides are used in a small amount as the last step | Chemicals are not forbidden, but they come last.
""")
deck1("v53_deck", 2, """
A field is sprayed with the same insecticide for ten years, and it works less and less. Why? | Resistant insects survived and passed on their genes | The insects learned to avoid the field ;; The chemical made every insect stronger ;; The insects ate the chemical as food | This is natural selection.
What is the goal of integrated pest management? | To keep pests at a low level with little harm to the environment | To kill every insect in the field ;; To use as much pesticide as possible ;; To replace all crops with forest | Several methods are combined, and pesticides come last.
A crop was given a gene from bacteria, and it makes a protein that kills caterpillars. What is an advantage? | Less insecticide has to be sprayed | The crop needs no water ;; The crop has more genetic diversity ;; Caterpillars can never become resistant | This is Bt corn. Resistance is still possible.
A crop is resistant to an herbicide. How does the farmer use this? | The herbicide kills the weeds but not the crop | The herbicide feeds the crop ;; The crop kills insects with the herbicide ;; The weeds become crops | A risk is that weeds become resistant too.
A wasp is brought from another continent to control a beetle. What is the main risk? | The wasp may attack other species and become invasive | The wasp may be eaten by farmers ;; The beetle may turn into a wasp ;; The wasp may use up the nitrogen in the soil | Natural enemies have to be tested before they are released.
What is a disadvantage of integrated pest management? | It takes more knowledge and time, and it can cost more at first | It uses more chemicals than spraying on a schedule ;; It kills all useful insects ;; It makes pests resistant faster | The farmer has to watch the field and plan.
An insecticide kills many insects of different kinds. What harm can it do to an orchard? | It also kills bees and the natural enemies of pests | It makes the trees grow into the soil ;; It adds too much nitrogen ;; It makes all pests disappear forever | It is a broad-spectrum pesticide. The pest may come back in greater numbers.
Some pesticides break down within days, and others stay for years. What is the problem with the second group? | They collect in the bodies of animals and move up the food chain | They have to be sprayed every day ;; They have no effect on insects ;; They turn into fertilizer | They are persistent.
Mosquitoes breed in old tires filled with water. Which method is the cheapest and the safest? | Emptying the tires | Spraying the whole town with insecticide ;; Filling the tires with more water ;; Killing the birds that eat mosquitoes | Without standing water the larvae cannot develop.
Why does a mixed field of corn, beans, and squash have fewer pests than a field of corn alone? | A pest finds less of its food in one place, and more natural enemies live there | Beans kill all insects ;; Corn stops growing in mixtures ;; Mixed fields get no sunlight | This is intercropping.
Why should a farmer leave a part of a field of Bt corn with ordinary corn? | Insects without resistance survive there and mate with resistant ones | Ordinary corn kills resistant insects ;; The birds need a place to sleep ;; The Bt corn gets more light | Such a refuge slows down the rise of resistance.
""")
facts1("v53_fact", 1, "pest control", """
+ Pests can become resistant to a pesticide through natural selection.
+ Integrated pest management combines several methods.
+ Biological control uses natural enemies of a pest.
+ Crop rotation can break the life cycle of a pest.
+ Pesticides can harm organisms that were not the target.
+ Genetically modified crops can reduce the use of insecticides.
+ Pesticides can reach groundwater and rivers.
+ Monocultures make it easy for a pest to spread.
- Integrated pest management uses only chemicals.
- Each insect becomes resistant because it gets used to the pesticide.
- Pesticides never harm bees.
- Resistance of pests makes a pesticide work better.
- Biological control has no risks at all.
- A herbicide is used against rats.
- Planting the same crop every year reduces its pests.
- Persistent pesticides break down within a few hours.
""")
@tpl("v53_resist", 3)
def _(R):
    n = R.choice([10000, 20000, 50000, 100000, 200000]); p = R.choice([1, 2, 4, 5]); k = R.choice([90, 95, 98, 99]); r = F(n * p, 100); s = n - r; left = s * (100 - k) / 100; t = r + left; w = R.randrange(2)
    if left.denominator > 1: return None
    T_ = f"{n} beetles live in a field, and {p}% of them are resistant to an insecticide. Spraying kills {k}% of the other beetles and none of the resistant ones."
    if w: return an(R, f"{T_} How many beetles survive?", t, [r, left, F(n * (100 - k), 100), n * F(k, 100)], f"Resistant: ${n_(r)}$. Others: ${n_(s)}$, of which {100 - k}% survive: ${n_(left)}$. Together: ${n_(t)}$.") if ok(t, 4) else None
    x = 100 * r / t; q = round(float(x)); o = [p, 100 - q, 100 - k, min(99, p + k)]; o = [y for y in dict.fromkeys(o) if abs(y - q) > 3 and y > 0]
    return mc(f"{T_} About what percent of the survivors are resistant?", f"{q}%", [f"{y}%" for y in o[:4]], f"Resistant: {int(r)}. Others that survive: {int(left)}. $\\frac{{{int(r)}}}{{{int(r + left)}}} \\cdot 100\\% \\approx {q}\\%$. Before the spraying it was {p}%.") if len(o) > 2 else None
@tpl("v53_half", 2)
def _(R):
    h = R.choice([3, 5, 6, 7, 10, 12, 14, 20, 30, 50]); k = R.choice([2, 3, 4]); a = R.choice([16, 24, 32, 40, 48, 64, 80, 160, 320, 400, 800]); v = F(a, 2 ** k); w = R.randrange(3); u = R.choice(["mg/kg", "µg/kg"])
    if w == 0: return an(R, f"A pesticide breaks down with a half-life of {h} days. The soil contains {a} {u} after spraying. How much is left after {h * k} days?", v, [F(a, k) if k not in (2, 4) else F(a, k + 1) if a % (k + 1) == 0 else None, F(a, 2), a - v, v / 2], f"$\\frac{{{h * k}}}{{{h}}} = {k}$ half-lives: ${a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{k} = {n_(v)}$.", f" {u}")
    if w == 1: return an(R, f"A pesticide breaks down with a half-life of {h} days. After how many days does its content in the soil fall from {a} to {n_(v)} {u}?", h * k, [h * 2 ** k if k > 2 else h * 3, h, h * (k + 1), F(h * k, 2) if k != 2 else h * 5], f"${a}$ halved {k} times is ${n_(v)}$: ${k} \\cdot {h} = {h * k}$ days.", " days")
    return an(R, f"The content of a pesticide in the soil falls from {a} to {n_(v)} {u} in {h * k} days. What is its half-life?", h, [h * k, F(h * k, 2) if k != 2 else 4 * h, 2 * h if k != 2 else 3 * h, F(h, 2)], f"${a}$ halved {k} times is ${n_(v)}$: $\\frac{{{h * k}}}{{{k}}} = {h}$ days.", " days")
@tpl("v53_cost", 2)
def _(R):
    a = R.choice([10, 20, 25, 40, 50]); y = R.choice([6, 8, 10, 12]); pr = R.choice([150, 200, 250, 300]); l1, l2 = R.choice([(20, 5), (25, 5), (30, 10), (40, 10), (15, 5)]); c = R.choice([40, 50, 60, 80, 100]); g = F(y * pr * (l1 - l2), 100); n = (g - c) * a
    if n <= 0 or not ok(n, 3): return None
    return an(R, f"A farm of {a} hectares grows corn. Without pests it would harvest {y} tons per hectare, and a ton costs \\${pr}. Pests destroy {l1}% of the harvest. With traps and natural enemies the loss is only {l2}%, and this costs \\${c} per hectare. How much does the farm gain in all?", n, [g * a, (g + c) * a, g - c, n / 10], f"The saved harvest is {l1 - l2}% of ${y} \\cdot {pr} = {y * pr}$ dollars, which is ${n_(g)}$ dollars per hectare. ${a} \\cdot ({n_(g)} - {c}) = {n_(n)}$ dollars.", " dollars")
trend1("v53_trend", 2, """
The same insecticide was used in a region every year. Scientists tested which part of the beetles survives its usual dose. | years of use | - | 1, 4, 8, 12, 16 | beetles that survive | % | 2, 8, 27, 58, 81 | The part of the beetles that survives grows with time | The part of the beetles that survives falls with time ;; The part stays the same ;; All beetles survive from the first year on | Beetles with resistance genes survive and have more offspring | Each beetle gets used to the insecticide during its life ;; The beetles change their genes on purpose ;; The insecticide becomes stronger every year | This is natural selection, and it makes the insecticide useless in the end.
Different numbers of ladybugs were released on equal plants with aphids. The aphids were counted after a week. | ladybugs on a plant | - | 0, 2, 5, 10, 20 | aphids on a plant | - | 420, 290, 150, 60, 20 | The more ladybugs, the fewer aphids are left | The more ladybugs, the more aphids are left ;; Ladybugs have no effect on the aphids ;; The number of aphids is the smallest without ladybugs | Ladybugs eat the aphids | Ladybugs bring aphids to the plant ;; Ladybugs make the leaves grow ;; Aphids eat the ladybugs | This is biological control.
""")
labs1("v53_lab", 3, """
Plots of cabbage were sprayed with water, a chemical insecticide, a soap solution, or an extract of garlic. The caterpillars were counted after ten days. | the liquid that was sprayed | the number of caterpillars | the size of the plots ;; the variety of cabbage | the plots sprayed with water | the plots with the insecticide ;; the plots with the soap solution ;; the plots with the garlic extract
""")
comp1("v53_comp", 2, """
The table shows the use of pesticides on several farms. | pesticide | kg per hectare | 1 | farm with a fixed schedule of spraying : 8-12 ; farm with spraying when needed : 4-6 ; farm with integrated pest management : 1-3 ; farm with Bt corn : 2-4
""")
# ================= 5.4 mining =================
terms1("v54_term", 1, """
ore = rock that contains enough of a metal to be worth mining
overburden = the soil and rock that lie above the ore
tailings = the waste that is left after the metal has been taken out of the ore
smelting = the heating of ore to separate the metal from it
reclamation = the restoration of land after mining
acid mine drainage = acidic water that forms when sulfide minerals meet air and water
strip mining = the removal of long strips of soil and rock to reach a shallow seam
subsurface mining = the mining of deep ore through shafts and tunnels
mountaintop removal = the blasting away of the top of a mountain to reach coal
mineral reserve = the amount of a mineral that can be mined with profit today
""")
deck1("v54_deck", 2, """
Rich ores have been used up, and poorer ones are mined. What follows? | More waste rock and more energy for each ton of metal | Less waste and less energy ;; A smaller area of mines ;; A lower price of energy | More rock has to be moved and crushed to get the same amount of metal.
Water flows out of an old coal mine. It is orange, and its pH is 3. Why? | Sulfide minerals reacted with oxygen and water to form an acid | Coal is a strong base ;; Fish made the water acidic ;; The water is rich in oxygen | This is acid mine drainage. It harms life in streams.
Coal lies 15 m under flat land. Which method is likely to be used? | Surface mining | Subsurface mining ;; Drilling a geothermal well ;; Fracking | Shallow seams are cheaper to reach from above.
What is an advantage of subsurface mining over surface mining? | It disturbs less land on the surface | It is safer for the workers ;; It costs less ;; It needs no energy | It is used when the ore lies deep. It is more expensive and more dangerous.
Which danger is typical of underground coal mines? | Lung disease from coal dust, and explosions of methane | Sunburn ;; Loss of hearing caused by silence ;; Too much fresh air | Ventilation reduces both.
Why do smelters need filters and scrubbers? | They release sulfur dioxide and heavy metals | They release pure oxygen ;; They make noise only ;; They take up too much carbon dioxide | Many ores are sulfides, and sulfur dioxide forms when they are heated.
After mining the topsoil is put back and grass and trees are planted. What is this called? | Reclamation | Overburden ;; Smelting ;; Salinization | It reduces erosion, but the old ecosystem does not return quickly.
How does recycling of aluminum help the environment? | It uses much less energy than making aluminum from ore | It uses more ore ;; It makes more tailings ;; It needs new mines | About 95% of the energy is saved.
Rain washes a heap of tailings with lead into a river. Which organisms are in danger? | Fish and the animals and people that eat them | Only plants on the other side of the mountain ;; None, because lead is a natural element ;; Only the bacteria in the heap | Heavy metals are poisonous and collect in living tissue.
Why does erosion increase near a surface mine? | The plants and the topsoil have been removed | The mine makes the rain weaker ;; The heaps of rock hold the soil ;; The roots grow deeper there | Bare ground is washed away easily.
The price of copper doubles. What happens to the reserves of copper? | They grow, because poorer ores become worth mining | They fall to zero ;; They do not change, because the Earth has a fixed amount of copper ;; They fall, because people need less copper | Reserves are only what can be mined with profit at the present price.
""")
facts1("v54_fact", 1, "mining", """
+ Surface mining destroys the habitat above the ore.
+ Overburden has to be removed before the ore can be reached.
+ Tailings can contain poisonous metals.
+ Mining of poorer ores produces more waste.
+ Recycling of metals reduces the need for new mines.
+ Coal mining can release methane.
+ Acid mine drainage lowers the pH of streams.
+ Surface mining is usually cheaper than subsurface mining.
- Subsurface mining removes the whole landscape.
- Ores are mined in the order from the poorest to the richest.
- Tailings are pure metal.
- Mining has no influence on groundwater.
- Reclamation means the opening of a new mine.
- Making aluminum from ore takes less energy than recycling it.
- Mineral resources are renewed within a human lifetime.
- Acid mine drainage makes rivers basic.
""")
@tpl("v54_grade", 1)
def _(R):
    g = R.choice([F(1, 2), F(4, 5), 1, 2, F(5, 2), 4, 5, 10, 20, 25, 40]); m = R.choice([1, 2, 4, 5, 8, 10, 20, 50]); o = m * 100 / F(g); me = R.choice(["copper", "nickel", "zinc", "lead"] if g <= 10 else ["iron", "aluminum"]); w = R.randrange(3)
    if not ok(o, 3): return None
    if w == 0: return an(R, f"An ore contains {n_(g)}% of {me}. How many tons of ore are needed for {m} ton{'s' if m > 1 else ''} of {me}?", o, [m * F(g), o / 10, 10 * o, o - m], f"$\\frac{{{m}}}{{{n_(F(g) / 100)}}} = {n_(o)}$ t.", " t")
    if w == 1: return an(R, f"An ore contains {n_(g)}% of {me}. How much {me} is there in {n_(o)} tons of the ore?", m, [o * F(g) if g != 1 else 10 * m, 10 * m, F(m, 10), o - m], f"${n_(F(g) / 100)} \\cdot {n_(o)} = {m}$ t.", " t")
    return an(R, f"{n_(o)} tons of an ore gave {m} ton{'s' if m > 1 else ''} of {me}. How many tons of waste were left?", o - m, [o, m, o + m, (o - m) / 2], f"${n_(o)} - {m} = {n_(o - m)}$ t.", " t") if ok(o - m, 4) else None
@tpl("v54_waste", 2)
def _(R):
    r = R.choice([2, 3, 4, 5, 6, 8]); g = R.choice([F(1, 2), 1, 2, F(5, 2), 4, 5]); m = R.choice([1, 2, 3, 4, 5, 10]); o = m * 100 / F(g); v = o * (1 + r) - m; w = R.randrange(2)
    if w: return an(R, f"In an open mine {r} tons of rock are removed for every ton of ore. The ore contains {n_(g)}% of copper. How much rock and ore has to be moved in all for {m} ton{'s' if m > 1 else ''} of copper?", o * (1 + r), [o, o * r, m * (1 + r), o + r], f"Ore: $\\frac{{{m}}}{{{n_(F(g) / 100)}}} = {n_(o)}$ t. Rock: ${r} \\cdot {n_(o)} = {n_(o * r)}$ t. Together: ${n_(o * (1 + r))}$ t.", " t") if ok(o * (1 + r), 3) else None
    g2 = F(g) / 2; return an(R, f"A mine used an ore with {n_(g)}% of copper. Now it uses one with {n_(g2)}%. How many more tons of ore are needed for {m} ton{'s' if m > 1 else ''} of copper?", o, [2 * o, o / 2, m * 100, 3 * o], f"Before: $\\frac{{{m}}}{{{n_(F(g) / 100)}}} = {n_(o)}$ t. Now: $\\frac{{{m}}}{{{n_(g2 / 100)}}} = {n_(2 * o)}$ t. The difference is ${n_(o)}$ t.", " t") if ok(o, 3) else None
@tpl("v54_recyc", 2)
def _(R):
    me, e, s = R.choice([("aluminum", 200, 95), ("steel", 20, 60), ("steel", 20, 75), ("copper", 60, 85), ("aluminum", 220, 95), ("copper", 50, 80)]); m = R.choice([1, 2, 3, 4, 5, 10, 20, 50]); w = R.randrange(2); q = F(m * e * s, 100)
    if w: return an(R, f"Making a ton of {me} from ore takes {e} GJ of energy. Recycling takes {s}% less. How much energy is saved when {m} ton{'s are' if m > 1 else ' is'} recycled?", q, [m * e, m * e - q, F(e * s, 1000), q / 2], f"${m} \\cdot {e} \\cdot {n_(F(s, 100))} = {n_(q)}$ GJ.", " GJ") if ok(q, 3) else None
    return an(R, f"Making a ton of {me} from ore takes {e} GJ of energy. Recycling takes {s}% less. How much energy does it take to recycle {m} ton{'s' if m > 1 else ''}?", m * e - q, [q, m * e, F(m * e * (100 - s), 1000), 2 * (m * e - q)], f"{100 - s}% is needed: ${m} \\cdot {e} \\cdot {n_(F(100 - s, 100))} = {n_(m * e - q)}$ GJ.", " GJ") if ok(m * e - q, 3) else None
@tpl("v54_last", 2)
def _(R):
    t = R.choice([20, 25, 30, 40, 50, 60, 80, 100]); u = R.choice([2, 3, 4, 5, 8, 12, 20]); x = t * u; w = R.randrange(2); me = R.choice(["copper", "tin", "nickel", "zinc", "phosphate"]); k = R.choice([2, F(5, 4), F(8, 5)]) 
    if w == 0: return an(R, f"The reserves of {me} in a region are {x} million tons, and {u} million tons are mined every year. How long will the reserves last at this rate?", t, [x * u, x - u, 2 * t, F(t, 10)], f"$\\frac{{{x}}}{{{u}}} = {t}$ years.", " years")
    v = F(t) / k; return an(R, f"The reserves of {me} in a region are {x} million tons, and {u} million tons were mined every year. Now {n_(100 * (k - 1))}% more is mined. How long will the reserves last?", v, [t, F(t) * k, x / (k * u) * 2, v / 2], f"${u} \\cdot {n_(k)} = {n_(u * k)}$ million tons a year: $\\frac{{{x}}}{{{n_(u * k)}}} = {n_(v)}$ years.", " years") if ok(v, 3) else None
trend1("v54_trend", 2, """
Copper ores with different contents of copper were used. The energy for one ton of copper was measured. | copper in the ore | % | 0.3, 0.5, 1.0, 2.0, 4.0 | energy for a ton of copper | GJ | 210, 130, 72, 44, 30 | The poorer the ore, the more energy is needed for a ton of copper | The poorer the ore, the less energy is needed ;; The energy does not depend on the ore ;; The energy is the greatest for an ore with 2% | More rock has to be dug, moved, and crushed for the same amount of metal | Poor ores burn more easily ;; Rich ores contain more coal ;; Copper from poor ores melts at a higher temperature | The best ores are used first, so mining takes more and more energy.
The water of a stream was tested below an old mine. | distance from the mine | km | 0.5, 2, 5, 10, 20 | pH of the water | pH | 3.2, 4.1, 5.3, 6.2, 6.8 | The farther from the mine, the less acidic the water | The farther from the mine, the more acidic the water ;; The water is basic near the mine ;; The pH does not depend on the distance | Acid from the mine is diluted and neutralized on the way | Fish make the water acidic near the mine ;; The stream flows toward the mine ;; The pH grows because the water gets colder | Minerals in the bed of the stream and clean side streams raise the pH.
""")
comp1("v54_comp", 2, """
The table shows the waste that is left for one ton of metal. | waste | tons | -1 | iron : 2-6 ; aluminum : 4-9 ; nickel : 60-120 ; copper : 110-220
The table shows the mass that was moved in a mine in a month. | +mass | thousand tons | 0 | overburden : 400-700 ; ore : 90-180 ; tailings : 80-150 ; topsoil kept for later : 20-50
""")
# ================= 5.5 urbanization =================
sets1("v55_run", 1, """
measures that reduce urban runoff : permeable pavement ; planting trees along streets ; roofs covered with plants ; building upward and not outward
changes that increase urban runoff : a new shopping center with a large parking lot ; a stream put into a concrete channel ; lawns replaced by driveways ; a forest cut down for houses
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v55_deck", 2, """
People move from a city to new suburbs around it. What is this called? | Urban sprawl | Urban heating ;; Succession ;; Demographic transition | It uses up farmland and habitat and makes people drive more.
What is an environmental disadvantage of urban sprawl? | More driving and loss of farmland and habitat | Less use of cars ;; Less land covered by roads ;; A smaller use of fuel | Houses, shops, and work lie far from each other.
Why are cities often several degrees warmer than the land around them? | Asphalt and roofs absorb heat, and there are few plants to cool the air | Cities are closer to the Sun ;; Cities have more wind ;; The ground under cities is volcanic | This is the urban heat island effect.
What happens to rain that falls on a parking lot? | It runs off quickly with oil and trash into streams | It soaks into the ground at once ;; It is taken up by roots ;; It turns into groundwater under the asphalt | Impervious surfaces increase runoff and pollution.
How does permeable pavement help a city? | Water soaks through it, so there is less runoff and more groundwater | It makes the water run off faster ;; It makes the streets warmer ;; It stops the rain | It costs more, and it works best where traffic is light.
Which city plan leads to the smallest use of cars? | High buildings with homes, shops, and work near train stations | Houses far from shops with wide highways ;; Factories and homes at opposite ends of the city ;; Large parking lots around each house | This is called smart growth.
Farms near a growing city are sold and built over. What is lost for the city? | A near source of food and land where rain can soak in | The supply of asphalt ;; The heat island ;; The runoff from storms | Food has to come from farther away.
What does an ecological footprint measure? | The area of land and water that is needed for the resources and the waste of a person or a group | The size of a shoe of an average person ;; The number of species on a hectare ;; The area of a house only | It is often given in global hectares per person.
The ecological footprint of all people is larger than the area that is available. What does this mean? | Resources are used faster than they are renewed | There are resources for many more people ;; The Earth grows in size ;; People use only renewable resources | This is called ecological overshoot. Stores such as forests and fish become smaller.
Which change reduces the footprint of a family the most? | Flying less and eating less beef | Buying a second car ;; Leaving the lights on ;; Changing the color of the house | Transport, food, and energy at home make up the largest parts.
What does sustainable use of a resource mean? | It is used no faster than it is renewed | It is used as fast as possible ;; It is never used ;; It is used only by one country | In this way the resource is there for later generations.
Why does a city with much groundwater use sometimes sink? | The soil and rock are pressed together when the water is removed | The buildings become lighter ;; Groundwater pushes the city down ;; Roots pull the soil down | This is called subsidence.
""")
facts1("v55_fact", 1, "urbanization and sustainability", """
+ Impervious surfaces increase runoff.
+ Green roofs take up rain and cool buildings.
+ Urban sprawl increases the use of cars.
+ Cities are usually warmer than the surrounding land.
+ People in industrialized countries have larger ecological footprints on average.
+ More than half of the people in the world live in cities.
+ Less infiltration in a city means less new groundwater.
+ Public transport reduces the emissions per passenger.
- Parking lots increase infiltration.
- Urban sprawl protects farmland.
- The ecological footprint of a person does not depend on the food he or she eats.
- Trees make streets warmer in summer.
- Permeable pavement increases runoff.
- Cities produce all the food that they need.
- A sustainable fishery catches more fish than are born.
- Urbanization makes floods less frequent.
""")
@tpl("v55_runoff", 2)
def _(R):
    sf = R.sample([("asphalt", 90), ("roofs", 80), ("a lawn", 20), ("a forest", 10), ("permeable pavement", 30), ("gravel", 50)], 2); a = R.choice([100, 200, 400, 500, 1000, 2000]); h = R.choice([10, 20, 25, 30, 40, 50]); (n1, c1), (n2, c2) = sf; v1, v2 = F(a * h * c1, 100000), F(a * h * c2, 100000); w = R.randrange(3); T_ = f"{h} mm of rain fall on {a} m² of {n1}. {c1}% of the water runs off."
    if w == 0: return an(R, f"{T_} What is the volume of the runoff?", v1, [F(a * h, 1000), F(a * h * (100 - c1), 100000) if c1 != 50 else v1 / 4, 10 * v1, v1 / 10], f"${n_(F(h, 1000))} \\cdot {a} \\cdot {n_(F(c1, 100))} = {n_(v1)}$ m³.", " m³") if ok(v1, 3) else None
    if c1 < c2: n1, c1, n2, c2, v1, v2 = n2, c2, n1, c1, v2, v1
    d = v1 - v2; return an(R, f"{h} mm of rain fall on {a} m² of {n1}, where {c1}% of the water runs off. The surface is replaced by {n2}, where only {c2}% runs off. By how much does the runoff fall?", d, [v1, v2, F(a * h, 1000), 10 * d], f"${n_(F(h, 1000))} \\cdot {a} = {n_(F(a * h, 1000))}$ m³ of rain. The runoff falls by {c1 - c2}% of it: ${n_(d)}$ m³.", " m³") if ok(d, 3) else None
@tpl("v55_foot", 1)
def _(R):
    f = R.choice([F(6, 5), F(8, 5), 2, F(12, 5), 3, F(16, 5), 4, F(24, 5), 6, 8]); n = R.choice([2, 3, 4, 5, 10, 20, 25, 40, 50, 60]); w = R.randrange(3)
    if w == 0: return an(R, f"The average ecological footprint in a country is {n_(f)} global hectares per person. {n} million people live there. What is the footprint of the country?", f * n, [n / F(f), f + n, f * n * 10, f * n / 2], f"${n_(f)} \\cdot {n} = {n_(f * n)}$ million global hectares.", " million global hectares") if ok(f * n, 3) else None
    b = F(8, 5); k = f / b
    if w == 1: return an(R, f"The Earth has about 1.6 global hectares of productive area for each person. How many Earths would be needed if everyone had a footprint of {n_(f)} global hectares?", k, [f * b, abs(f - b) if f != b else 2, f, 2 * k], f"$\\frac{{{n_(f)}}}{{1.6}} = {n_(k)}$.") if ok(k, 3) and k != 1 else None
    p = R.choice([10, 20, 25, 30, 40, 50]); v = f * F(100 - p, 100); return an(R, f"A person has a footprint of {n_(f)} global hectares and lowers it by {p}% by driving and flying less. What is the new footprint?", v, [f * F(p, 100) if p != 50 else f / 4, f - F(p, 10) if f > F(p, 10) and f - F(p, 10) != v else None, f * F(100 + p, 100), v / 2], f"${n_(f)} \\cdot {n_(F(100 - p, 100))} = {n_(v)}$ global hectares.", " global hectares") if ok(v, 3) else None
@tpl("v55_grow", 2)
def _(R):
    a = R.choice([50, 80, 100, 120, 200, 250, 400]); p = R.choice([20, 25, 40, 50, 60, 75, 100]); q = R.choice([5, 10, 20, 25]); n = R.choice([200, 400, 500, 800, 1000]); a2 = F(a * (100 + p), 100); n2 = F(n * (100 + q), 100); d, d2 = F(n * 1000, a), n2 * 1000 / a2
    if p <= q or not ok(d, 3) or not ok(d2, 3) or a2.denominator > 1 or n2.denominator > 1: return None
    return an(R, f"In 20 years the area of a city grew from {a} to {int(a2)} km², and the number of its people from {n} to {int(n2)} thousand. What is the density of the population now?", d2, [d, n2 * 1000 / a, F(n * 1000) / a2, d2 / 10], f"$\\frac{{{int(n2)}\\,000}}{{{int(a2)}}} = {n_(d2)}$ people per km². It was ${n_(d)}$ before. The area grew faster than the number of people: this is urban sprawl.", " per km²")
trend1("v55_trend", 2, """
The temperature was measured on the same summer evening at places with different numbers of trees. | ground shaded by trees | % | 0, 15, 30, 50, 70 | temperature of the air | °C | 33.8, 32.4, 31.0, 29.3, 28.0 | The more trees, the cooler the air | The more trees, the warmer the air ;; The temperature does not depend on trees ;; The air is the coolest without trees | Trees give shade and cool the air by transpiration | Trees give off heat in the evening ;; Trees stop the wind and dry the air ;; Asphalt reflects more light than leaves | Planting trees reduces the heat island of a city.
The table compares city districts. | people per km² | - | 1000, 3000, 6000, 12000, 20000 | driving per person | km a day | 42, 30, 21, 13, 8 | In denser districts people drive less | In denser districts people drive more ;; The driving does not depend on the density ;; People drive the most at 12,000 people per km² | Shops, work, and public transport are closer in dense districts | Dense districts have wider highways ;; In dense districts there are more farms ;; Cars use more fuel in dense districts | Compact cities need fewer cars.
""")
comp1("v55_comp", 2, """
The table shows the ecological footprint of an average person in several countries. | footprint | global hectares | 1 | country A : 7-10 ; country B : 4-6 ; country C : 2-3 ; country D : 0.8-1.4
The table shows the parts of the footprint of a family. | +footprint | global hectares | 1 | food : 2-4 ; transport : 2-5 ; home : 1-3 ; goods : 1-2
""")
# ================= 5.6 forests and fishing =================
deck1("v56_deck", 2, """
Each fisher on a lake earns more by catching more fish, and in the end there are no fish left. What is this called? | The tragedy of the commons | Commensalism ;; Ecological succession ;; The demographic transition | Each user gets the whole profit, but the damage is shared by all.
Which measure can prevent the tragedy of the commons in a fishery? | A limit on the catch of each boat | Free access for more boats ;; Payments for larger nets ;; A ban on counting the fish | Permits, quotas, and closed seasons protect a shared resource.
Which place is a typical commons? | The open ocean | A private garden ;; A fenced farm ;; A family house | No one owns it, and many use it.
All trees of a forest on a slope are cut at once. What happens to the nearest stream? | It gets warmer and carries more soil | It gets colder and clearer ;; It gets less water after storms ;; It gets more shade | There is no shade and no roots to hold the soil.
What is an economic advantage of clearcutting? | It is the cheapest way to get much timber | It protects the soil ;; It keeps the habitat of forest birds ;; It makes the forest grow back with trees of all ages | It harms the soil, streams, and habitats.
How does cutting down forests add to climate change? | Trees no longer take up carbon dioxide, and burned or decaying wood releases it | Bare soil takes up more carbon dioxide than trees ;; Trees had released more carbon dioxide than they took up ;; The stumps make oxygen into carbon dioxide | Forests are a store of carbon.
Foresters cut only some of the trees, of different ages, and leave the rest. What is the advantage? | The soil stays covered, and the habitat is largely kept | More timber is cut in one day ;; The roads are not needed ;; All trees have the same age after that | This is selective cutting.
Foresters light small controlled fires. What is the purpose? | To remove dry wood so that there are no huge fires later | To make more charcoal for sale ;; To kill all the trees ;; To warm the soil in winter | This is a prescribed burn.
The catch of cod grew for decades and then collapsed. The fishery was closed. What is the best explanation? | More fish had been caught than were born for a long time | The fish moved to fresh water ;; The fish became too old to be caught ;; The sea ran out of salt | When too few adults are left, the population cannot recover quickly.
A huge net is pulled along the floor of the sea. What harm does it do besides catching fish? | It destroys the habitat on the bottom | It adds oxygen to the deep water ;; It feeds the corals ;; It cools the sea | This is bottom trawling.
Turtles and dolphins are caught in nets for tuna. What is this called? | Bycatch | Aquaculture ;; A food chain ;; Overburden | Special nets with exits for turtles reduce it.
What is an advantage of fish farms? | They produce much protein on a small area and with little fuel | They never pollute the water ;; They raise the diversity of wild fish ;; They need no food for the fish | Aquaculture also has disadvantages: waste, disease, and fish that escape.
Salmon escape from a fish farm into a river with wild salmon. What is the danger? | They bring diseases and mix with the wild population | They clean the river ;; They turn into trout ;; They raise the genetic diversity of the wild fish to a new record in every case | Farmed fish are genetically similar and are often less fit for life in nature.
""")
facts1("v56_fact", 1, "forests and fisheries", """
+ Clearcutting increases erosion.
+ Overfishing can lead to the collapse of a fishery.
+ Bycatch is the catch of species that were not the target.
+ Forests store carbon and filter water.
+ Reforestation is the planting of trees where a forest was cut.
+ Shared resources can be used up when nobody limits their use.
+ Waste from crowded fish farms can pollute the water.
+ The use of certified wood helps to protect forests.
- Clearcutting lowers the temperature of streams.
- Fish populations can never be used up because the ocean is so large.
- Selective cutting removes all the trees of a forest at once.
- Aquaculture has no environmental problems.
- The tragedy of the commons happens only on private land.
- Forests release more carbon dioxide than they take up while they grow.
- Prescribed burns are used to destroy a forest completely.
- Larger nets with small holes protect young fish.
""")
sets1("v56_sus", 1, """
methods of sustainable forestry : planting a new tree for every tree that is cut ; using wood again ; buying wood with a certificate ; cutting single trees of different ages
practices that harm forests : cutting a whole slope at once ; building many roads into an old forest ; burning a rainforest for pasture
measures that protect fish populations : a closed season during spawning ; a quota for each boat ; nets with large holes that let young fish escape ; a marine reserve without fishing
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
@tpl("v56_msy", 2)
def _(R):
    K_ = R.choice([800, 1000, 2000, 4000, 6000, 8000, 10000]); r = R.choice([F(2, 10), F(3, 10), F(4, 10), F(5, 10), F(6, 10)]); xs = [F(K_ * i, 8) for i in (1, 2, 4, 6, 7)]; g = [r * x * (1 - x / K_) for x in xs]
    if any(x.denominator > 1 for x in xs + g): return None
    w = R.randrange(3); sp = R.choice(["cod", "trout", "herring", "perch", "crabs"]); tb = f"The table shows how many {sp} a population adds in a year at different sizes.\n\n| size of the population | " + " | ".join(str(int(x)) for x in xs) + " |\n|" + "---|" * 6 + "\n| added in a year | " + " | ".join(str(int(x)) for x in g) + " |\n\n"
    if w == 0: return an(R, tb + "At which of these sizes can people take the largest catch every year without making the population smaller?", xs[2], [xs[0], xs[4], xs[3], xs[1]], f"The population adds the most, {int(g[2])} a year, at a size of {int(xs[2])}. Exactly this number can be taken every year.")
    i = R.choice([0, 1, 3, 4]); c = g[2]
    if w == 1: return an(R, tb + f"The population has {int(xs[i])} {sp}. How many can be taken in a year so that its size does not change?", g[i], [g[2], xs[i], xs[i] - g[i], g[i] / 2], f"The catch has to be equal to the number that is added: {int(g[i])}.") if g[i] != g[2] else None
    i = R.choice([0, 1]); return an(R, tb + f"The population has {int(xs[i])} {sp}, and people take {int(c)} a year. By how many does it become smaller in the first year?", c - g[i], [c, g[i], c + g[i], xs[i] - c], f"${int(c)} - {int(g[i])} = {int(c - g[i])}$. The catch is greater than the growth, so this is overfishing.")
@tpl("v56_rot", 2)
def _(R):
    a = R.choice([200, 400, 600, 800, 1000, 1200, 1500, 2400, 3000]); t = R.choice([20, 25, 30, 40, 50, 60, 80, 100]); y = R.choice([100, 150, 200, 250, 300, 400]); q = F(a, t); w = R.randrange(3)
    if q.denominator > 1: return None
    if w == 0: return an(R, f"Trees in a forest of {a} hectares need {t} years to grow to full size. How many hectares can be cut every year if the forest is to last forever?", q, [F(a, 2 * t), a - t, 10 * q, t], f"$\\frac{{{a}}}{{{t}}} = {n_(q)}$ ha. After {t} years the first part is ready again.", " ha")
    if w == 1: return an(R, f"Trees in a forest of {a} hectares need {t} years to grow to full size. A hectare then gives {y} m³ of wood. How much wood can be taken every year without making the forest smaller?", q * y, [F(a * y, 1), y, q * y / 2, t * y], f"$\\frac{{{a}}}{{{t}}} = {n_(q)}$ ha a year, and ${n_(q)} \\cdot {y} = {n_(q * y)}$ m³.", " m³") if ok(q * y, 3) else None
    c = q * R.choice([2, 4, 5]); return an(R, f"Trees in a forest of {a} hectares need {t} years to grow to full size. {n_(c)} hectares are cut every year. In how many years will all the old trees be gone?", a / c, [t, F(a, c) * 2, a - c, F(c, 2)], f"$\\frac{{{a}}}{{{n_(c)}}} = {n_(a / c)}$ years. This is less than {t} years, so the use is not sustainable.", " years") if ok(a / c, 3) else None
@tpl("v56_loss", 1)
def _(R):
    a = R.choice([200, 400, 500, 800, 1000, 2000, 2500, 4000, 5000]); p = R.choice([1, 2, 3, 4, 5, 10]); k = R.choice([5, 10, 20]); w = R.randrange(2); l = F(a * p, 100)
    if w and k * p < 100: return an(R, f"A country has {a} thousand km² of forest. Every year it loses {n_(l)} thousand km². What percent of the forest is lost in {k} years?", k * p, [p, 100 - k * p, F(k * p, 2), 2 * k * p], f"$\\frac{{{k} \\cdot {n_(l)}}}{{{a}}} \\cdot 100\\% = {k * p}\\%$.", "%")
    return an(R, f"A country has {a} thousand km² of forest and loses {n_(l)} thousand km² every year. How much is left after {k} years?", a - k * l, [a - l, k * l, a + k * l, a - 2 * k * l], f"${a} - {k} \\cdot {n_(l)} = {n_(a - k * l)}$ thousand km².", " thousand km²") if a > k * l else None
trend1("v56_trend", 2, """
The table shows the yearly catch of a fish in the Atlantic Ocean. | year | - | 1955, 1968, 1975, 1985, 1993 | catch | thousand tons | 280, 800, 290, 240, 5 | The catch rose to a peak and then collapsed | The catch grew during the whole time ;; The catch did not change ;; The catch was the smallest in 1968 | More fish were caught than could be born | The fish learned to avoid nets in one year ;; People stopped eating fish in 1968 ;; The ocean became smaller | Large ships with good equipment caught even the last large groups of fish.
Streams were studied in forests in which different parts of the trees had been cut. | trees that were cut | % | 0, 20, 40, 70, 100 | highest temperature of the stream in summer | °C | 14.5, 15.2, 16.9, 19.8, 23.5 | The more trees are cut, the warmer the stream | The more trees are cut, the colder the stream ;; The temperature does not depend on the trees ;; The stream is the coldest at 70% | The stream gets less shade | The stumps heat the water ;; The stream gets more groundwater ;; The logs give off heat when they decay in the water | Warm water holds less oxygen, which is dangerous for trout.
""")
comp1("v56_comp", 2, """
Soil in the runoff was measured in forests with different kinds of cutting. | lost soil | t/ha | 1 | no cutting : 0.1-0.4 ; selective cutting : 0.5-1.2 ; strip cutting : 2-4 ; clearcutting : 8-20
The table shows what was in the net of a shrimp boat. | +mass | kg | 0 | shrimp : 60-150 ; fish : 200-500 ; crabs : 40-90 ; turtles : 20-60
""")

# ================= 6.1 fossil fuels =================
order1("v61_order", 1, """
the stages in the formation of coal | swamp plants ; peat ; lignite ; bituminous coal ; anthracite | Pressure, heat, and time raise the content of carbon and the energy per kilogram.
the work of a coal power plant | coal is burned ; water is heated and turns into steam ; the steam turns a turbine ; the turbine drives a generator ; electricity goes into the grid | Nuclear plants work in the same way, but the heat comes from fission.
fracking | a deep well is drilled ; the well turns sideways into the shale ; water, sand, and chemicals are pumped in under high pressure ; the rock cracks ; gas flows up through the well | The sand keeps the cracks open.
""")
sets1("v61_renew", 1, """
nonrenewable energy sources : coal ; natural gas ; crude oil ; uranium
renewable energy sources : wind ; sunlight ; flowing water ; heat from inside the Earth
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v61_deck", 2, """
Which fossil fuel releases the least carbon dioxide for the same amount of energy? | Natural gas | Coal ;; Crude oil ;; Peat | It is mostly methane, which has much hydrogen and little carbon.
Why is natural gas not free of climate problems although it burns cleanly? | Methane leaks from wells and pipes, and it is a strong greenhouse gas | It contains more sulfur than coal ;; It gives no energy ;; It leaves much ash | Burning it also releases carbon dioxide, though less than coal.
Which type of coal has the most energy per kilogram? | Anthracite | Lignite ;; Peat ;; Bituminous coal | It has the highest content of carbon.
Where does most of the energy of the coal in a power plant go? | It is lost as heat | It becomes electricity ;; It becomes light ;; It stays in the ash | A typical plant turns about one third of the energy into electricity.
A plant makes electricity and also uses its waste heat to warm homes. What is this called? | Cogeneration | Fracking ;; Gasification ;; Smelting | More of the energy of the fuel is used.
What is a danger of fracking for a region? | Pollution of groundwater and small earthquakes | A shortage of natural gas ;; Too much clean water ;; A rise of the water table to the surface everywhere | The waste water contains salts and chemicals.
Why are fossil fuels called nonrenewable? | They form over millions of years, much slower than they are used | They cannot be burned twice in the same stove ;; They are found only in the sea ;; They form every spring | The stores are limited.
What are tar sands? | Sand mixed with water and a thick kind of oil called bitumen | Sand heated by lava ;; Pure coal on a beach ;; Salt that burns | Much energy and water are needed to take the oil out.
A country becomes richer and builds factories. How does its use of fossil fuels usually change? | It grows | It falls to zero ;; It does not change ;; It is replaced by wood | Development and the use of energy go together, and at first fossil fuels are the cheapest.
In many poor regions people cook with wood. Which problems follow? | Deforestation and smoke inside the homes | A rise of the ozone layer ;; A surplus of electricity ;; Radioactive waste | Wood is easy to get and cheap.
Which product of a coal power plant causes acid rain? | Sulfur dioxide | Oxygen ;; Steam ;; Nitrogen gas | Coal contains sulfur. Scrubbers remove much of the sulfur dioxide.
Why does the price of crude oil affect the price of food? | Farms use fuel for machines, transport, and the production of fertilizers and pesticides | Food is made of crude oil ;; Oil fields cover all the farmland ;; Plants take up oil with their roots | Modern agriculture depends on energy.
""")
facts1("v61_fact", 1, "fossil fuels", """
+ Coal releases more carbon dioxide per unit of energy than natural gas.
+ Fossil fuels formed from the remains of organisms.
+ Burning of a hydrocarbon releases carbon dioxide and water.
+ Most of the energy used in the world comes from fossil fuels.
+ Crude oil is refined into gasoline, diesel, and other products.
+ The reserves of fossil fuels are not spread evenly over the Earth.
+ Fracking is used to get natural gas and oil out of shale.
+ Coal ash can contain mercury and arsenic.
- Natural gas is a renewable resource.
- Lignite has more energy per kilogram than anthracite.
- Coal is the cleanest fossil fuel.
- A coal power plant turns almost all the energy of coal into electricity.
- Fossil fuels form within a hundred years.
- Burning of natural gas releases no carbon dioxide.
- Most of the energy used in the world comes from the wind.
- Peat forms from anthracite.
""")
@tpl("v61_eff", 2)
def _(R):
    e = R.choice([25, 30, 32, 35, 40, 45, 50, 60]); q = R.choice([200, 400, 500, 800, 1000, 1500, 2000, 2400, 3000]); o = F(q * e, 100); w = R.randrange(4); pl = R.choice(["coal", "natural gas", "oil"])
    if w == 0: return an(R, f"A power plant gets {q} MJ of energy from {pl} and gives {n_(o)} MJ of electricity. What is its efficiency?", e, [100 - e, F(e, 2), F(100 * (q - o), q), e + 10], f"$\\frac{{{n_(o)}}}{{{q}}} \\cdot 100\\% = {e}\\%$.", "%")
    if w == 1: return an(R, f"A power plant has an efficiency of {e}% and gets {q} MJ of energy from {pl}. How much energy is lost as heat?", q - o, [o if e != 50 else q, q if e != 50 else 2 * q, q - e, F(q - o, 2)], f"{100 - e}% is lost: $\\frac{{{100 - e}}}{{100}} \\cdot {q} = {n_(q - o)}$ MJ.", " MJ")
    if w == 2: return an(R, f"A power plant has an efficiency of {e}%. How much energy from {pl} does it need for {n_(o)} MJ of electricity?", q, [F(o * e, 100), o + e, 2 * q, q - o if e != 50 else 4 * o], f"$\\frac{{{n_(o)}}}{{{n_(F(e, 100))}}} = {q}$ MJ.", " MJ")
    l = R.choice([90, 92, 95]); b = R.choice([5, 10, 20]); v = F(e * l * b, 10000); return an(R, f"A power plant has an efficiency of {e}%. {l}% of the electricity reaches a home through the grid, and a lamp turns {b}% of it into light. What percent of the energy of the {pl} becomes light?", v, [F(e * l, 100), F(e * b, 100), b, v * 10 if v * 10 < 100 else None], f"${n_(F(e, 100))} \\cdot {n_(F(l, 100))} \\cdot {n_(F(b, 100))} = {n_(v / 100)}$, which is ${n_(v)}\\%$.", "%") if ok(v, 3) else None
@tpl("v61_mass", 2)
def _(R):
    f, h, c = R.choice([("coal", 24, F(12, 5)), ("coal", 25, F(5, 2)), ("coal", 30, 3), ("oil", 42, F(16, 5)), ("natural gas", 50, F(11, 4)), ("gasoline", 45, F(31, 10))]); m = R.choice([2, 4, 5, 8, 10, 20, 50, 100]); w = R.randrange(3); q = m * h
    if w == 0: return an(R, f"1 kg of {f} gives {h} MJ of heat. How much {f} has to be burned for {q} MJ?", m, [q * h, q - h, 2 * m, F(m, 2)], f"$\\frac{{{q}}}{{{h}}} = {m}$ kg.", " kg")
    if w == 1: return an(R, f"Burning 1 kg of {f} gives {h} MJ of heat and {n_(c)} kg of carbon dioxide. How much carbon dioxide is released for {q} MJ?", m * c, [q * c, m / c, c, 2 * m * c], f"$\\frac{{{q}}}{{{h}}} = {m}$ kg of {f}, and ${m} \\cdot {n_(c)} = {n_(m * c)}$ kg of carbon dioxide.", " kg") if ok(m * c, 3) else None
    e = R.choice([40, 50]) if f != "natural gas" else R.choice([50, 60]); k = m * 36; x = F(k * 36, 10) * 100 / e / h; return an(R, f"1 kg of {f} gives {h} MJ of heat. A power plant with an efficiency of {e}% has to give {k} kWh of electricity. How much {f} does it burn? (1 kWh = 3.6 MJ)", x, [x * F(e, 100), F(k * 36, 10) / h * F(e, 100), F(k, h), 2 * x], f"${k} \\cdot 3.6 = {n_(F(k * 36, 10))}$ MJ of electricity need $\\frac{{{n_(F(k * 36, 10))}}}{{{n_(F(e, 100))}}} = {n_(F(k * 36, 10) * 100 / e)}$ MJ of heat: $\\frac{{{n_(F(k * 36, 10) * 100 / e)}}}{{{h}}} = {n_(x)}$ kg.", " kg") if ok(x, 3) else None
trend1("v61_trend", 2, """
The table shows the energy of different kinds of coal. | kind of coal | - | peat, lignite, bituminous, anthracite | heat of burning | MJ/kg | 9, 15, 27, 32 | The more a fuel was changed by pressure and heat, the more energy it gives | Peat gives the most energy ;; All kinds give the same energy ;; Lignite gives more energy than bituminous coal | The content of carbon grows, and the content of water falls | The content of water grows ;; Old coal contains more living plants ;; The coal becomes wood again | Coal forms from peat in several stages.
The table shows data for five countries. | income per person | thousand dollars a year | 2, 8, 20, 40, 60 | energy use per person | GJ a year | 15, 45, 110, 180, 230 | Richer countries use more energy per person | Richer countries use less energy per person ;; The use of energy does not depend on income ;; The use of energy is the greatest at 20 thousand dollars | People in richer countries have more machines, cars, and heated or cooled homes | Poor countries have no sunlight ;; Energy is free in rich countries ;; People in rich countries use only wood | The demand for energy grows when a country develops.
""")
comp1("v61_comp", 2, """
The table shows the carbon dioxide released for the same amount of electricity. | carbon dioxide | g per kWh | -1 | coal : 900-1050 ; oil : 650-780 ; natural gas : 400-500 ; biomass : 180-260
The table shows the sources of the energy used in a country. | +energy | EJ | 0 | oil : 30-40 ; natural gas : 25-35 ; coal : 10-20 ; nuclear : 6-10 ; renewable sources : 8-16
""")
# ================= 6.2 nuclear =================
@tpl("v62_half", 1)
def _(R):
    iso, h, u = R.choice([("iodine-131", 8, "days"), ("cesium-137", 30, "years"), ("strontium-90", 29, "years"), ("cobalt-60", 5, "years"), ("plutonium-239", 24000, "years"), ("tritium", 12, "years"), ("krypton-85", 11, "years"), ("radon-222", 4, "days")]); k = R.choice([1, 2, 3, 4, 5]); a = R.choice([32, 64, 80, 96, 160, 200, 320, 400, 640, 800]); v = F(a, 2 ** k); w = R.randrange(4); x = f"{iso[0].upper() + iso[1:]} has a half-life of about {h} {u}."
    if w == 0: return an(R, f"{x} A sample contains {a} g of it. How much is left after {h * k} {u}?", v, [F(a, 2 * k) if k not in (1, 2) else None, F(a, k + 1) if k != 1 and a % (k + 1) == 0 else None, a - v if k > 1 else a / 4, v / 2], f"$\\frac{{{h * k}}}{{{h}}} = {k}$ half-li{'fe' if k == 1 else 'ves'}: ${a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{k} = {n_(v)}$ g.", " g") if ok(v, 3) else None
    if w == 1: return an(R, f"{x} After what time is only {n_(v)} g of {a} g left?", h * k, [h * 2 ** k if k > 2 else h * (k + 2), h * (k + 1), h if k > 1 else F(h, 2), F(h * k, 2)], f"${a}$ halved {k} time{'s' if k > 1 else ''} is ${n_(v)}$: ${k} \\cdot {h} = {h * k}$ {u}.", f" {u}") if ok(v, 3) else None
    fr_ = {1: "one half", 2: "one fourth", 3: "one eighth", 4: "one sixteenth", 5: "one thirty-second"}
    if w == 2: return mc(f"{x} What part of a sample is left after {h * k} {u}?", up(fr_[k]), [up(fr_[j]) for j in fr_ if j != k][:4] + ["None of it"], f"{h * k} {u} {'is' if k == 1 else 'are'} {k} half-li{'fe' if k == 1 else 'ves'}: $\\left(\\frac{{1}}{{2}}\\right)^{k}$.", key=f"{iso}{k}part")
    p = 100 - F(100, 2 ** k); return an(R, f"{x} What percent of a sample has decayed after {h * k} {u}?", p, [100 - p if k != 1 else 25, F(p, 2), 10 * k, F(100 * k, k + 1) if k not in (1,) else 75], f"After {k} half-li{'fe' if k == 1 else 'ves'} ${n_(100 - p)}\\%$ is left, so ${n_(p)}\\%$ has decayed.", "%") if ok(p, 4) and ok(p, 3) else None
@tpl("v62_safe", 2)
def _(R):
    h = R.choice([5, 8, 10, 12, 29, 30, 1600, 5700, 24000]); k = R.choice([3, 4, 5, 6]); n = 2 ** k; w = R.randrange(2); u = "years"
    if w: return an(R, f"Waste has a half-life of {h} years. Its activity is {n} times as high as the safe level. After how many years will it reach the safe level?", h * k, [h * n, h * (k - 1), h * (k + 1), F(h * n, 2)], f"${n} = 2^{k}$, so {k} half-lives are needed: ${k} \\cdot {h} = {h * k}$ years.", " years")
    m = R.choice([2, 3, 4]); return an(R, f"A sample gives {n * 10 * m} counts a minute today and will give {10 * m} counts a minute in {h * k} years. What is the half-life of the substance?", h, [h * k, F(h * k, 2), 2 * h, F(h, 2)], f"$\\frac{{{n * 10 * m}}}{{{10 * m}}} = {n} = 2^{k}$, so {k} half-lives pass: $\\frac{{{h * k}}}{{{k}}} = {h}$ years.", " years")
order1("v62_order", 1, """
the work of a nuclear power plant | nuclei of uranium-235 split ; the reaction heats water ; steam forms ; the steam turns a turbine ; a generator makes electricity ; the steam is cooled and turns into water again | Only the source of heat differs from that of a coal plant.
the way of nuclear fuel | uranium ore is mined ; the share of uranium-235 is raised ; the fuel is formed into pellets and rods ; the rods work in a reactor for some years ; the used rods are cooled in pools ; the waste is stored in dry casks | A safe place for thousands of years has still to be found in most countries.
""")
deck1("v62_deck", 2, """
What is the source of energy in a nuclear power plant? | The splitting of uranium-235 nuclei | The burning of uranium in oxygen ;; The joining of hydrogen nuclei ;; The decay of coal | Neutrons split the nuclei, and more neutrons are released, so there is a chain reaction.
What is the role of the control rods in a reactor? | They absorb neutrons and slow down the reaction | They add fuel ;; They cool the steam ;; They turn heat into electricity | Without them the chain reaction could go too fast.
What is a meltdown? | The melting of the reactor core because of overheating | The freezing of the cooling water ;; The normal end of a fuel rod ;; The cooling of steam in a tower | It can release radioactive substances.
What is the main advantage of nuclear power for the climate? | It makes electricity without carbon dioxide | It uses a renewable fuel ;; It leaves no waste ;; It cools the rivers | Carbon dioxide is released only by mining, transport, and building.
What happened at Chernobyl in 1986 and at Fukushima in 2011? | Accidents at nuclear power plants released radioactive substances | New types of solar power plants were opened ;; Oil spills polluted the sea ;; Dams broke and flooded cities | Three Mile Island in 1979 is another known accident.
Why is used nuclear fuel a problem? | It stays radioactive for a very long time and has to be stored safely | It burns in air ;; It is a greenhouse gas ;; It takes up too much land in every city | Some of its isotopes have half-lives of thousands of years.
The water from the cooling system of a nuclear plant flows back into a river. Which problem can it cause? | Thermal pollution | Acid rain ;; Eutrophication ;; Smog | Warm water holds less oxygen.
Why is uranium called a nonrenewable resource? | The amount of uranium ore on the Earth is limited | It is used only once a year ;; It is made in reactors from water ;; It grows back slowly in mines | Nuclear power has low emissions, but it is not renewable.
What is the white cloud above the cooling tower of a nuclear plant? | Water droplets from condensed steam | Carbon dioxide ;; Radioactive smoke ;; Sulfur dioxide | The water of the cooling circuit does not touch the fuel.
Why does a small mass of uranium replace a large mass of coal? | The splitting of nuclei releases far more energy than a chemical reaction | Uranium burns hotter than coal in air ;; Uranium contains more carbon ;; Coal contains no energy | One kilogram of fuel rods gives as much energy as many tons of coal.
Cesium-137 from an accident has a half-life of 30 years. Why is the area dangerous for more than a century? | After 120 years one sixteenth of it is still there | It does not decay at all ;; It decays completely after 30 years ;; Its amount grows with time | Each half-life removes only half of the rest.
""")
facts1("v62_fact", 1, "nuclear power", """
+ Nuclear power plants use fission.
+ Uranium is a nonrenewable resource.
+ A nuclear plant releases no sulfur dioxide while it works.
+ Radioactive waste has to be kept away from living things for a long time.
+ The half-life is the time in which half of a radioactive sample decays.
+ Cooling water from a plant can warm a river.
+ Steam turns the turbine of a nuclear plant.
+ Building a nuclear plant is expensive and takes many years.
- Nuclear power plants burn uranium with oxygen.
- All radioactive waste becomes harmless within a year.
- Nuclear power is a renewable source of energy.
- After two half-lives nothing is left of a radioactive sample.
- Nuclear power plants are the main source of acid rain.
- Control rods speed up the chain reaction.
- A nuclear plant makes electricity without a turbine.
- The half-life of a substance becomes shorter when there is less of it.
""")
trend1("v62_trend", 2, """
The activity of a sample of waste was measured. | time | years | 0, 30, 60, 90, 120 | activity | units | 800, 400, 200, 100, 50 | The activity falls by half every 30 years | The activity falls by the same number of units every 30 years ;; The activity does not change ;; The activity falls to zero after 60 years | Half of the remaining unstable nuclei decay in each half-life | The nuclei decay faster when it is warm ;; The sample is used up by bacteria ;; New radioactive nuclei form from air | The half-life of this substance is 30 years.
""")
comp1("v62_comp", 2, """
The table shows the carbon dioxide for 1 kWh of electricity, counted from the mine to the end of use. | carbon dioxide | g | 0 | coal : 800-1000 ; natural gas : 400-500 ; solar panels : 30-50 ; nuclear : 10-20 ; wind : 8-16
The table shows the sources of electricity in a country. | +electricity | TWh a year | 0 | nuclear : 60-120 ; coal : 80-160 ; natural gas : 100-200 ; hydropower : 30-70 ; wind : 20-60
""")
@tpl("v62_power", 2)
def _(R):
    p = R.choice([500, 800, 1000, 1200, 1500]); c = R.choice([80, 90, 95]); h = R.choice([10, 20, 24, 100]); w = R.randrange(2); e = F(p * c * h, 100)
    if w: return an(R, f"A reactor with a power of {p} MW works at {c}% of its power on average. How much electricity does it give in {h} hours?", e, [p * h, F(p * c, 100), F(p * h * (100 - c), 100), e / 2], f"${p} \\cdot {n_(F(c, 100))} \\cdot {h} = {n_(e)}$ MWh.", " MWh") if ok(e, 3) else None
    n = R.choice([10, 20, 25, 30]); v = F(p * c, 100) * 24 * 1000 / n; return an(R, f"A reactor gives {n_(F(p * c, 100))} MW on average. A home uses {n} kWh a day. How many homes can the reactor supply?", v, [v / 24, v * 10, v / 10, 2 * v], f"In a day the reactor gives ${n_(F(p * c, 100))} \\cdot 24 = {n_(F(p * c * 24, 100))}$ MWh, or ${n_(F(p * c * 24 * 10))}$ kWh. Divided by {n} kWh it is ${n_(v)}$ homes.") if ok(v, 3) else None
# ================= 6.3 solar =================
sets1("v63_kind", 1, """
passive solar heating : large windows on the sunny side of a house ; a thick stone floor that stores warmth ; roof edges that shade the windows in summer
active solar systems : a pump that moves heated liquid from a roof collector into a tank ; mirrors that heat a fluid to make steam ; a fan that moves air warmed in a collector
photovoltaic cells : panels that turn light directly into electricity ; silicon plates on a roof that charge a battery ; the power supply of a satellite
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Of what is this an example: {}?")
deck1("v63_deck", 2, """
What do photovoltaic cells do? | They turn sunlight directly into electricity | They heat water to make steam ;; They store heat in stones ;; They turn electricity into light | No moving parts are needed.
What is the difference between passive and active solar heating? | The passive one uses no pumps or other devices | The passive one works only at night ;; The active one uses no sunlight ;; The passive one makes electricity | An active system moves a heated liquid or air with pumps or fans.
What is the main disadvantage of solar panels? | They give no electricity at night and little on cloudy days | They release much carbon dioxide while they work ;; They need uranium ;; They make loud noise | Storage, such as batteries, or other sources are needed.
On which side of a house in the United States should large windows be for passive heating? | On the south side | On the north side ;; On the side away from the sunlight ;; Under the ground | In the Northern Hemisphere the Sun stands in the south at noon.
A large solar plant is planned in a desert. What is a possible environmental harm? | It takes habitat away from desert animals and plants | It makes acid rain ;; It uses up the sunlight for other countries ;; It leaves radioactive waste | The plants and animals of a desert are sensitive to disturbance.
Why are solar panels placed on the roofs of a city a good choice? | They use an area that is already built on | They need more land than a forest ;; They work without light ;; They make the city darker | No new land is needed.
In which place will the same panel give the most electricity in a year? | In a desert near 30° of latitude | In a cloudy region near 60° ;; At the North Pole ;; In a deep valley that is often in fog | There is much direct light and few clouds.
Why is a greenhouse an example of passive solar heating? | It lets light in and keeps warmth without any machines | It has pumps that move hot water ;; It turns light into electricity ;; It burns gas at night | The same idea is used in houses with large windows.
What happens to the output of a panel that is covered with dust? | It falls | It rises ;; It does not change ;; The panel begins to work at night | Less light reaches the cells.
Which emissions are connected with solar panels? | Those from mining the materials and making the panels | Those from burning the panels every day ;; Methane from the cells ;; None at any stage of their life | While the panels work, they release no pollutants.
Why does a home with solar panels often stay connected to the grid? | It can take electricity at night and sell it on sunny days | The panels work only with coal power ;; The grid makes the sunlight stronger ;; The panels need gas | This takes the place of a large battery.
""")
facts1("v63_fact", 1, "solar energy", """
+ Solar energy is a renewable source.
+ Photovoltaic cells release no carbon dioxide while they work.
+ Passive solar design can lower the cost of heating.
+ Solar panels give less electricity on cloudy days.
+ Mirrors can focus sunlight to make steam for a turbine.
+ Batteries can store electricity from solar panels for the night.
+ The price of solar panels has fallen greatly since 1980.
+ Making solar panels needs materials from mines.
- Photovoltaic cells turn all the energy of light into electricity.
- Passive solar heating needs electric pumps.
- Solar panels work the best at midnight.
- Solar energy is a fossil fuel.
- Solar panels give the same amount of electricity at all latitudes.
- Solar panels release sulfur dioxide while they work.
- An active solar system has no moving parts.
- Sunlight can be used up by too many panels.
""")
@tpl("v63_panel", 2)
def _(R):
    a = R.choice([2, 4, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50]); s = R.choice([4, 5, 6, F(11, 2), 8]); e = R.choice([15, 18, 20, 22, 25]); q = F(a * e, 100) * s; w = R.randrange(4)
    if not ok(q, 3): return None
    if w < 2: return an(R, f"Each square meter of a roof gets {n_(s)} kWh of sunlight a day. Panels with an efficiency of {e}% cover {a} m². How much electricity do they give in a day?", q, [a * s, q / 10, 10 * q, F(a * (100 - e), 100) * s], f"${n_(s)} \\cdot {a} \\cdot {n_(F(e, 100))} = {n_(q)}$ kWh.", " kWh")
    if w == 2: return an(R, f"A home needs {n_(q)} kWh of electricity a day. Each square meter of its roof gets {n_(s)} kWh of sunlight a day, and the panels have an efficiency of {e}%. What area of panels is needed?", a, [q / s, F(a, 10), 2 * a, q * s], f"One square meter gives ${n_(s)} \\cdot {n_(F(e, 100))} = {n_(s * F(e, 100))}$ kWh: $\\frac{{{n_(q)}}}{{{n_(s * F(e, 100))}}} = {a}$ m².", " m²")
    return an(R, f"Panels with an area of {a} m² get {n_(s)} kWh of sunlight per square meter a day and give {n_(q)} kWh of electricity. What is their efficiency?", e, [100 - e, 2 * e, F(e, 2), 10 * F(e) if e < 10 else F(e) + 10], f"The sunlight: ${a} \\cdot {n_(s)} = {n_(a * s)}$ kWh. $\\frac{{{n_(q)}}}{{{n_(a * s)}}} \\cdot 100\\% = {e}\\%$.", "%")
@tpl("v63_pay", 2)
def _(R):
    c = R.choice([4000, 6000, 8000, 9000, 10000, 12000, 15000, 16000, 18000, 20000]); k = R.choice([2000, 2500, 3000, 4000, 5000, 6000, 8000, 10000]); p = R.choice([10, 12, 15, 20, 25, 30]); s = F(k * p, 100); t = c / s; g = R.choice([0, 20, 25, 30, 40]); w = 1 if g else 0
    c2 = F(c * (100 - g), 100); t2 = c2 / s
    if not ok(t2, 3) or t2 > 40 or t2 < 3 or t2.denominator > 2: return None
    if w: return an(R, f"Solar panels cost \\${c}. The state pays {g}% of it. The panels give {k} kWh a year, and a kilowatt-hour from the grid costs {p} cents. After how many years is the money of the owner back?", t2, [t, F(c * g, 100) / s, 2 * t2, t2 / 2], f"The owner pays ${n_(c2)}$ dollars and saves ${k} \\cdot {n_(F(p, 100))} = {n_(s)}$ dollars a year: $\\frac{{{n_(c2)}}}{{{n_(s)}}} = {n_(t2)}$.", " years")
    return an(R, f"Solar panels cost \\${c} and give {k} kWh a year. A kilowatt-hour from the grid costs {p} cents. After how many years have they paid for themselves?", t2, [F(c, k), 2 * t2, t2 / 2, 10 * t2], f"${k} \\cdot {n_(F(p, 100))} = {n_(s)}$ dollars are saved a year: $\\frac{{{c}}}{{{n_(s)}}} = {n_(t2)}$.", " years")
trend1("v63_trend", 2, """
The output of a solar panel was measured on a clear day. | time of day | - | 6:00, 9:00, 12:00, 15:00, 18:00 | power | W | 15, 190, 310, 200, 18 | The output is the greatest at noon | The output is the same all day ;; The output is the greatest in the morning ;; The output grows until the evening | The Sun stands the highest at noon, and the light is the strongest | The panel is the coldest at noon ;; The panel stores light from the night ;; The clouds are the thickest at noon | In the morning and in the evening the light falls at a small angle and passes through more air.
Equal panels were set at different angles to the sunlight. | angle between the panel and the light | ° | 90, 70, 50, 30, 10 | power | W | 300, 282, 230, 150, 52 | The output is the greatest when the light falls straight on the panel | The output is the greatest at the smallest angle ;; The angle has no effect ;; The output is the greatest at 50° | At a smaller angle less light falls on the same panel | The panel gets hotter at a small angle and gives more ;; Light is slower at a small angle ;; The panel becomes larger at 90° | For this reason some panels turn to follow the Sun.
""")
comp1("v63_comp", 2, """
The table shows the electricity that equal solar panels gave in one year. | electricity | kWh | -1 | city in a desert : 1700-2000 ; city on a cloudy coast : 800-1000 ; city in the mountains : 1400-1600 ; city in the far north : 650-800
The table shows the electricity from a roof in four seasons. | +electricity | kWh | -1 | spring : 1100-1400 ; summer : 1500-1900 ; fall : 700-1000 ; winter : 300-600
""")
labs1("v63_lab", 3, """
Four equal boxes with a glass window stood in the sun. Their floors were painted black, gray, green, or white. The temperature inside was measured after an hour. A white floor is the usual one in such boxes. | the color of the floor | the temperature inside the box | the size of the window ;; the time in the sun | the box with the white floor | the box with the black floor ;; the box with the gray floor ;; the box with the green floor
""")
# ================= 6.4 wind =================
deck1("v64_deck", 2, """
How does a wind turbine make electricity? | The wind turns the blades, and they drive a generator | The blades heat water to make steam ;; The tower absorbs sunlight ;; The blades store wind in batteries | The energy of motion of the air is turned into electrical energy.
The speed of the wind doubles. How does the power in the wind change? | It becomes 8 times as great | It becomes 2 times as great ;; It becomes 4 times as great ;; It does not change | The power depends on the cube of the speed: $2^3 = 8$.
What is the main disadvantage of wind power? | The wind does not blow all the time | It needs a large amount of cooling water ;; It releases carbon dioxide while it works ;; It uses up the wind | Other sources or storage are needed for calm days.
Which animals are harmed by wind turbines in particular? | Birds and bats | Earthworms ;; Fish in lakes ;; Frogs | They can be hit by the blades. Turbines should not stand on migration routes.
Why can farmers and wind turbines share the same land? | A turbine needs only a small area on the ground | Crops grow only in the shade of the blades ;; The turbines water the fields ;; Turbines work only on bare soil | Between the towers crops can be grown and cattle can graze.
Why are wind parks built in the sea although this is expensive? | The wind there is stronger and steadier | Salt water drives the generators ;; There are no waves near turbines ;; The air over the sea contains more oxygen | There are also fewer complaints about noise and views.
What causes wind in the end? | Uneven heating of the surface of the Earth by the Sun | The rotation of turbines ;; The gravity of the Moon ;; The heat of volcanoes | Warm air rises, and cooler air flows in. So wind is an indirect form of solar energy.
Which place is the best for a wind park? | An open plain with steady strong wind | A deep valley without wind ;; A dense forest ;; A street between high buildings | The speed of the wind is the most important factor.
Why are modern wind turbines so tall? | The wind is faster and steadier high above the ground | The air is warmer there ;; Birds fly only near the ground ;; The blades need less oxygen | Trees and buildings slow the wind near the ground.
A wind turbine has a power of 3 MW, but in a year it gives only 35% of the energy that is possible at full power. What is the reason? | The wind is often too weak or too strong for full power | 65% of the electricity is radioactive ;; The blades work only at night ;; The generator burns the rest | This share is called the capacity factor.
Why does wind power need a good grid? | The windy places are often far from the cities | Wind power cannot be sent through wires ;; Turbines need coal from the grid ;; Cities have the strongest winds | Electricity has to be carried over long distances.
""")
facts1("v64_fact", 1, "wind energy", """
+ Wind is a renewable source of energy.
+ Wind turbines release no air pollutants while they work.
+ The power of the wind depends strongly on its speed.
+ Longer blades catch more of the energy of the wind.
+ Wind turbines can kill birds and bats.
+ Wind energy comes from the uneven heating of the Earth by the Sun.
+ Offshore wind parks are more expensive to build than those on land.
+ Land under wind turbines can still be used for farming.
- Wind turbines burn natural gas to turn the blades.
- Doubling the speed of the wind doubles its power.
- Wind turbines give the same power on every day of the year.
- Wind energy is a nonrenewable resource.
- Wind turbines need much water for cooling.
- The wind is usually the strongest near the ground in a forest.
- Wind turbines work the best in windless valleys.
- Short blades give more energy than long ones at the same wind.
""")
@tpl("v64_cube", 2)
def _(R):
    k = R.choice([2, 3, F(1, 2), 2]); v = R.choice([3, 4, 5, 6, 7]) if k != F(1, 2) else R.choice([8, 10, 12, 14]); p = R.choice([10, 20, 25, 30, 40, 50, 60]) if k != F(1, 2) else R.choice([80, 160, 240, 400, 800, 1200]); r = F(k) ** 3; w = R.randrange(2)
    if w: return an(R, f"At a wind speed of {v} m/s a turbine gives {p} kW. Its power is proportional to the cube of the wind speed. What power does it give at {n_(v * k)} m/s?", p * r, [p * k, p * k ** 2, p * k ** 4, p + v], f"The speed changes by a factor of ${n_(k)}$, and the power by a factor of ${n_(k)}^3 = {n_(r)}$: ${p} \\cdot {n_(r)} = {n_(p * r)}$ kW.", " kW") if ok(p * r, 4) else None
    return an(R, f"The power of a wind turbine is proportional to the square of the length of its blades. A turbine with blades of {v * 5} m gives {p * 10} kW. What power does one with blades of {n_(v * 5 * k)} m give in the same wind?", p * 10 * k ** 2, [p * 10 * k, p * 10 * k ** 3, p * 10 * (k + 1), p * 10], f"The length changes by a factor of ${n_(k)}$, and the power by a factor of ${n_(k)}^2 = {n_(F(k) ** 2)}$: ${p * 10} \\cdot {n_(F(k) ** 2)} = {n_(p * 10 * F(k) ** 2)}$ kW.", " kW")
@tpl("v64_cap", 2)
def _(R):
    p = R.choice([1, F(3, 2), 2, F(5, 2), 3, 4, 5]); c = R.choice([20, 25, 30, 35, 40, 50]); n = R.choice([1, 5, 10, 20, 40, 50]); h = R.choice([24, 100, 720, 1000]); e = p * n * F(c, 100) * h; w = R.randrange(3)
    if w == 0: return an(R, f"A wind park has {n} turbine{'s' if n > 1 else ''} of {n_(p)} MW. On average {'it works' if n == 1 else 'they work'} at {c}% of full power. How much electricity does the park give in {h} hours?", e, [p * n * h, p * n * F(c, 100) if p * n * F(c, 100) != e else None, e / 10, 2 * e], f"${n} \\cdot {n_(p)} \\cdot {n_(F(c, 100))} \\cdot {h} = {n_(e)}$ MWh.", " MWh") if ok(e, 3) else None
    if w == 1: return an(R, f"A turbine of {n_(p)} MW gave {n_(p * F(c, 100) * h)} MWh in {h} hours. What is its capacity factor, the share of the energy that is possible at full power?", c, [100 - c, 2 * c, F(c, 2), 10], f"At full power it would give ${n_(p)} \\cdot {h} = {n_(p * h)}$ MWh. $\\frac{{{n_(p * F(c, 100) * h)}}}{{{n_(p * h)}}} \\cdot 100\\% = {c}\\%$.", "%") if ok(p * F(c, 100) * h, 4) else None
    u = R.choice([20, 24, 25, 30]); v = p * n * F(c, 100) * 24 * 1000 / u; return an(R, f"A wind park gives {n_(p * n * F(c, 100))} MW on average. A home uses {u} kWh a day. How many homes can the park supply?", v, [v / 24, 10 * v, v / 10, 2 * v], f"${n_(p * n * F(c, 100))} \\cdot 24 = {n_(p * n * F(c, 100) * 24)}$ MWh a day, or ${n_(p * n * F(c, 100) * 24000)}$ kWh. Divided by {u} kWh it is ${n_(v)}$.") if ok(v, 3) and v.denominator == 1 else None
trend1("v64_trend", 2, """
The power of a wind turbine was measured at different speeds of the wind. | speed of the wind | m/s | 2, 4, 6, 8, 12, 15 | power | kW | 0, 90, 310, 740, 2000, 2010 | Between 4 and 12 m/s the power grows much faster than the speed, and above 12 m/s it hardly changes | The power is proportional to the speed over the whole range ;; The power falls when the wind becomes stronger ;; The turbine gives the most power at 2 m/s | The power of the wind depends on the cube of its speed, and above a limit the turbine keeps its full power | The air becomes heavier at high speed ;; The turbine burns more fuel in strong wind ;; The blades become longer in strong wind | From 4 to 8 m/s the speed doubles, and the power becomes about 8 times as great.
The speed of the wind was measured on a mast at different heights. | height | m | 10, 30, 60, 100, 150 | speed of the wind | m/s | 4.6, 5.8, 6.7, 7.5, 8.2 | The wind is faster at a greater height | The wind is slower at a greater height ;; The wind has the same speed at all heights ;; The wind is the fastest at 30 m | Trees, houses, and the ground slow the air near the surface | The air is warmer and faster near the ground ;; Gravity pulls the wind up ;; The mast blocks the wind at the top | For this reason turbines stand on tall towers.
""")
comp1("v64_comp", 2, """
The table shows the average speed of the wind at several places. | speed of the wind | m/s | 1 | forest : 2-3 ; valley : 3-4 ; open plain : 6-8 ; ridge of a hill : 7-9 ; sea : 8-11
The table shows the electricity of the turbines of a wind park in a month. | +electricity | MWh | 0 | turbine 1 : 400-700 ; turbine 2 : 350-650 ; turbine 3 : 500-900 ; turbine 4 : 200-500
""")
labs1("v64_lab", 3, """
A model wind turbine with 2, 3, 4, or 6 equal blades was placed in front of a fan. The voltage of its generator was measured. Real turbines usually have 3 blades, and this model was used for comparison. | the number of blades | the voltage of the generator | the speed of the fan ;; the distance from the fan | the turbine with 3 blades | the turbine with 2 blades ;; the turbine with 4 blades ;; the turbine with 6 blades
""")
# ================= 6.5 conservation =================
sets1("v65_scale", 1, """
steps of a single household : setting the thermostat lower in winter ; drying clothes on a line ; choosing LED lamps ; planting a shade tree next to the house
steps of a city or a country : fuel standards for all new cars ; a new subway line ; rules for the insulation of new buildings ; taxes on fuel
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v65_deck", 2, """
Which change saves the most energy in a typical home in a cold climate? | Better insulation and a lower temperature of the heating | Turning off the phone charger ;; A new doorbell ;; A smaller clock | Heating uses the largest part of the energy of a home.
What is the difference between an LED lamp and an old incandescent lamp with the same brightness? | The LED lamp uses much less electricity and gives off less heat | The LED lamp gives off more heat ;; The LED lamp uses more electricity ;; There is no difference in the use of energy | An incandescent lamp turns about 5–10% of the energy into light, and the rest becomes heat.
Why does a hybrid car use less gasoline in the city? | It stores energy from braking in a battery | It weighs nothing ;; It burns water ;; It uses sunlight only | The energy of braking is used when the car starts again.
How do trees next to a house save energy? | They give shade in summer and slow cold winds in winter | They heat the house at night ;; They make electricity ;; They take oxygen out of the house | Less cooling and heating are needed.
A device on standby still uses electricity. What helps? | Unplugging it or using a power strip with a switch | Setting it to a brighter color ;; Covering it with a cloth ;; Turning up the volume | The use of many devices on standby adds up.
What does the rating of 40 miles per gallon mean for a car? | It goes 40 miles on one gallon of fuel | It uses 40 gallons for one mile ;; Its tank holds 40 gallons ;; Its speed is 40 miles per hour | The higher the number, the less fuel is used for a trip.
Which measure saves energy on a large scale? | Electric trains and buses in place of single cars | Wider highways ;; A lower price of gasoline ;; More parking lots | One train takes the place of hundreds of cars.
Why is saving energy called the cheapest source of energy? | Energy that is not used does not have to be produced | It costs more than a new power plant ;; It uses only coal ;; It makes more waste | A kilowatt-hour saved costs less than one from a new plant.
What does a green roof do for the energy use of a building? | It insulates, so less cooling and heating are needed | It makes the building heavier and hotter in summer ;; It turns plants into electricity ;; It raises the use of water heaters | It also holds rain.
Warm water is used for a shower. Which step lowers the use of energy the most? | A shorter shower with a water-saving head | A longer shower with the window open ;; A larger tank of hot water ;; A brighter bathroom | Less water has to be heated.
Office buildings are lit by daylight, and sensors turn off lamps in empty rooms. What is this an example of? | Energy conservation | Cogeneration ;; Fracking ;; Resource partitioning | The same work is done with less energy.
""")
facts1("v65_fact", 1, "energy conservation", """
+ LED lamps use less electricity than incandescent lamps of the same brightness.
+ Insulation lowers the loss of heat from a house.
+ Devices on standby use electricity.
+ Public transport lowers the use of fuel per passenger.
+ Saving electricity lowers the emissions of power plants.
+ A kilowatt-hour is a unit of energy.
+ A lower thermostat setting in winter saves energy.
+ Cars with good fuel economy need fewer gallons for the same distance.
- A kilowatt-hour is a unit of power.
- Incandescent lamps turn most of the electricity into light.
- Insulation is useful only in cold countries.
- A car that goes 20 miles per gallon uses less fuel than one that goes 40.
- Saving energy at home has no effect on emissions.
- A device uses no electricity on standby.
- Cooling a house to 18 °C in summer saves energy.
- Hybrid cars need more fuel than ordinary cars of the same size.
""")
@tpl("v65_kwh", 1)
def _(R):
    d, ps = R.choice([("A heater", [1000, 1500, 2000]), ("A lamp", [40, 60, 75, 100]), ("A television", [80, 100, 120, 150]), ("An air conditioner", [800, 1000, 1200, 1500]), ("A computer", [50, 80, 150, 200]), ("A refrigerator", [100, 120, 150])]); p = R.choice(ps); h = R.choice([2, 3, 4, 5, 6, 8, 10, 12]); t = R.choice([1, 7, 10, 20, 30]); c = R.choice([10, 12, 15, 20, 25]); e = F(p * h * t, 1000); w = R.randrange(3)
    if w == 0: return an(R, f"{d} with a power of {p} W works {h} hours a day. How much electricity does it use in {t} day{'s' if t > 1 else ''}?", e, [1000 * e, e / 10 if t != 10 else e * 2, F(p * h, 1000) if t > 1 else F(p, 1000), F(p * t, 1000) if t > 1 else 2 * e], f"$\\frac{{{p}}}{{1000}} \\cdot {h} \\cdot {t} = {n_(e)}$ kWh.", " kWh") if ok(e, 3) else None
    m = e * F(c, 100)
    if w == 1: return an(R, f"{d} with a power of {p} W works {h} hours a day. A kilowatt-hour costs {c} cents. What does it cost in {t} day{'s' if t > 1 else ''}?", m, [100 * m, e, m / 10, 2 * m], f"The energy is ${n_(e)}$ kWh, and ${n_(e)} \\cdot {n_(F(c, 100))} = {n_(m)}$ dollars.", " dollars") if ok(m, 3) and (m * 100).denominator == 1 else None
    return an(R, f"{d} worked for {h} hours and used {n_(F(p * h, 1000))} kWh. What is its power?", p, [F(p * h * h, 1), F(p, 10), 10 * p, 2 * p], f"$\\frac{{{n_(F(p * h, 1000))}}}{{{h}}} = {n_(F(p, 1000))}$ kW = {p} W.", " W")
@tpl("v65_led", 2)
def _(R):
    a, b = R.choice([(60, 10), (100, 15), (75, 12), (40, 6), (100, 20), (60, 9)]); n = R.choice([1, 5, 8, 10, 20, 25, 40]); h = R.choice([2, 4, 5, 6, 8, 10]); t = R.choice([30, 100, 200, 300, 365]); c = R.choice([10, 12, 15, 20]); e = F((a - b) * n * h * t, 1000); w = R.randrange(3)
    if w == 0: return an(R, f"{n} lamp{'s' if n > 1 else ''} of {a} W {'are' if n > 1 else 'is'} replaced by LED lamps of {b} W. They work {h} hours a day. How much electricity is saved in {t} days?", e, [F(a * n * h * t, 1000), F(b * n * h * t, 1000), F((a - b) * n * t, 1000), e / 10], f"$\\frac{{({a} - {b}) \\cdot {n}}}{{1000}} \\cdot {h} \\cdot {t} = {n_(e)}$ kWh.", " kWh") if ok(e, 3) else None
    if w == 1: m = e * F(c, 100); return an(R, f"{n} lamp{'s' if n > 1 else ''} of {a} W {'are' if n > 1 else 'is'} replaced by LED lamps of {b} W. They work {h} hours a day, and a kilowatt-hour costs {c} cents. How much money is saved in {t} days?", m, [e, 10 * m, F(a * n * h * t * c, 100000), m / 2], f"${n_(e)}$ kWh are saved: ${n_(e)} \\cdot {n_(F(c, 100))} = {n_(m)}$ dollars.", " dollars") if ok(m, 3) and (m * 100).denominator == 1 else None
    p = F(100 * (a - b), a); return an(R, f"A lamp of {a} W is replaced by an LED lamp of {b} W. By what percent does the use of electricity fall?", p, [100 - p, F(100 * b, a), a - b, F(p, 2)], f"$\\frac{{{a} - {b}}}{{{a}}} \\cdot 100\\% = {n_(p)}\\%$.", "%") if ok(p, 3) else None
@tpl("v65_mpg", 1)
def _(R):
    a, b = sorted(R.sample([15, 20, 24, 25, 30, 32, 40, 48, 50, 60], 2)); d = R.choice([240, 300, 480, 600, 1200, 2400, 6000, 9600, 12000]); x, y = F(d, a), F(d, b); w = R.randrange(3); c = R.choice([3, F(7, 2), 4, 5])
    if w == 0: return an(R, f"A car goes {a} miles on a gallon of gasoline. How many gallons does it need for {d} miles?", x, [d * a, F(a, 1), 2 * x, x / 2], f"$\\frac{{{d}}}{{{a}}} = {n_(x)}$ gallons.", " gallons") if ok(x, 3) else None
    s = x - y
    if not ok(s, 3) or not ok(x, 3) or not ok(y, 3): return None
    if w == 1: return an(R, f"A family drives {d} miles a year. It replaces a car that goes {a} miles on a gallon by one that goes {b} miles. How many gallons are saved in a year?", s, [F(d, b - a) if ok(F(d, b - a), 3) else None, x, y, x + y], f"$\\frac{{{d}}}{{{a}}} - \\frac{{{d}}}{{{b}}} = {n_(x)} - {n_(y)} = {n_(s)}$ gallons.", " gallons")
    return an(R, f"A family drives {d} miles a year. It replaces a car that goes {a} miles on a gallon by one that goes {b} miles. A gallon costs \\${n_(c) if c != F(7, 2) else '3.50'}. How much money is saved in a year?", s * c, [x * c, y * c, s, (x + y) * c], f"${n_(x)} - {n_(y)} = {n_(s)}$ gallons are saved: ${n_(s)} \\cdot {n_(c)} = {n_(s * c)}$ dollars.", " dollars") if ok(s * c, 3) else None
trend1("v65_trend", 2, """
The use of gas for heating was compared in equal houses with different insulation in the attic. | thickness of the insulation | cm | 0, 5, 10, 20, 30 | gas for a winter | m³ | 2400, 1750, 1480, 1300, 1230 | More insulation saves gas, but each extra layer saves less than the one before | More insulation raises the use of gas ;; The insulation has no effect ;; Each centimeter saves the same amount of gas | Insulation slows the loss of heat through the roof | Insulation makes heat by itself ;; Insulation cools the house in winter ;; Gas burns better in thick walls | The first centimeters bring the largest saving.
The fuel use of a car was measured at different speeds. | speed | miles per hour | 50, 60, 70, 80 | distance on a gallon | miles | 38, 33, 28, 23 | At a higher speed the car goes a shorter distance on a gallon | At a higher speed the car goes a longer distance on a gallon ;; The speed has no effect ;; The distance is the longest at 80 miles per hour | The resistance of the air grows fast with the speed | The car becomes lighter at high speed ;; The engine stops at high speed ;; The fuel freezes at high speed | Driving more slowly saves fuel.
""")
comp1("v65_comp", 2, """
The table shows the use of energy in a home in a year. | +energy | kWh | -1 | heating : 6000-10000 ; hot water : 2000-3500 ; refrigerator : 400-700 ; lamps : 300-900 ; cooking : 500-900
The table shows the energy for one passenger on a trip of 100 km. | energy | kWh | 0 | car with one person : 60-80 ; car with four people : 15-20 ; bus : 10-15 ; train : 5-9 ; plane : 45-60
""")
# ================= 6.6 water, biomass, heat of the Earth, hydrogen =================
sets1("v66_kind", 1, """
hydroelectric power : a turbine turned by water from a reservoir ; a plant that uses the tides in a bay ; a small turbine in a fast mountain river
geothermal energy : steam from hot rock that drives a turbine ; hot springs that heat homes in Iceland ; wells drilled into hot rock near a volcano
biomass energy : burning wood in a stove ; ethanol made from corn ; gas from cow manure ; charcoal
hydrogen fuel cells : a car that gives off only water vapor ; a device that joins a gas with oxygen to make electricity
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Of what is this an example: {}?")
deck1("v66_deck", 2, """
How does a large dam change the river below it? | Less sediment reaches the lower river, and the temperature and flow of the water change | The river gets more sediment ;; The river becomes salty ;; Nothing changes, because the same water flows | Beaches and deltas lose their supply of sand.
Why can salmon die out in a river with dams? | They cannot reach the places where they lay eggs | The water above the dam is too salty ;; The turbines feed them too much ;; They turn into lake fish | Fish ladders help some of them to pass.
What is an advantage of hydroelectric power? | It gives electricity without burning fuel and can be turned on quickly | It needs no water ;; It never harms any ecosystem ;; It works only at night | Water in the reservoir is stored energy.
A valley is flooded for a reservoir. Which greenhouse gas can come out of the reservoir? | Methane from decaying plants under water | Ozone from the turbines ;; Helium from the dam ;; Oxygen from the fish | Plants decay without oxygen on the bottom.
Why is burning wood sometimes called carbon neutral? | New trees can take up as much carbon dioxide as the burning releases | Burning wood releases no carbon dioxide ;; Wood contains no carbon ;; Smoke turns into coal at once | It holds only if the trees are replaced and grow back.
What is the main health problem of cooking with wood inside a house? | Smoke with carbon monoxide and fine particles | Radioactive gas from the wood ;; Too much oxygen in the room ;; Noise of the fire | It is a serious problem in many poor regions.
Which disadvantage does ethanol from corn have? | It uses farmland, water, and fertilizer that could serve to grow food | It cannot be burned ;; It is a fossil fuel ;; It gives more energy per gallon than gasoline | A gallon of ethanol also gives less energy than a gallon of gasoline.
Where can geothermal power plants be built the most easily? | Near the edges of plates, where hot rock is close to the surface | In the middle of old, cold continents ;; On thick ice ;; In any sandy desert | Iceland is an example.
What is a disadvantage of geothermal energy? | It is available only in some places, and hydrogen sulfide can be released | It works only when the Sun shines ;; It needs coal ;; It uses up all the heat of the Earth in a year | Drilling is also expensive.
What does a hydrogen fuel cell give off? | Water | Carbon dioxide ;; Sulfur dioxide ;; Soot | Hydrogen joins with oxygen from the air.
Why is hydrogen not always a clean fuel? | Energy is needed to make it, and this energy often comes from fossil fuels | It gives off much carbon dioxide in the fuel cell ;; It is radioactive ;; It cannot give electricity | With electricity from the wind or the Sun it can be made without emissions.
Which renewable source gives power at any time of the day and in any weather? | Geothermal energy | Solar panels ;; Wind turbines ;; Waves on a calm day | The heat of the Earth does not depend on the weather.
""")
facts1("v66_fact", 1, "energy from water, biomass, and the heat of the Earth", """
+ Hydroelectric power is a renewable source.
+ Dams can block the way of migrating fish.
+ Burning biomass releases carbon dioxide and fine particles.
+ Geothermal energy uses heat from inside the Earth.
+ Hydrogen fuel cells give off water.
+ A reservoir can be used for water supply and recreation as well.
+ Cutting trees for fuel faster than they grow leads to deforestation.
+ Tidal energy comes from the movement of sea water.
- Dams increase the amount of sediment that reaches the delta.
- Biomass is a fossil fuel.
- Geothermal plants can be built with equal ease in every place.
- A hydrogen fuel cell gives off carbon monoxide.
- Hydroelectric plants burn coal to heat the water.
- Burning wood inside a house is good for the lungs.
- Ethanol has more energy per gallon than gasoline.
- A reservoir never changes the habitat of a river valley.
""")
@tpl("v66_hydro", 2)
def _(R):
    q = R.choice([10, 20, 40, 50, 80, 100, 200, 500]); h = R.choice([10, 20, 25, 40, 50, 60, 80, 100]); e = R.choice([80, 90]); p = F(q * h * e, 10000); w = R.randrange(3); T_ = "1 m³ of water that falls by 1 m gives 10 kJ of energy."
    if w == 0: return an(R, f"{T_} In a power plant {q} m³ of water fall by {h} m every second. The efficiency is {e}%. What is the power of the plant?", p, [F(q * h, 100), p * 10, p / 10, 2 * p], f"${q} \\cdot {h} \\cdot 10 = {n_(q * h * 10)}$ kJ every second, which is ${n_(F(q * h, 100))}$ MW. {e}% of it is ${n_(p)}$ MW.", " MW") if ok(p, 3) else None
    if w == 1: return an(R, f"{T_} How much energy do {q} m³ of water give when they fall by {h} m? Losses can be ignored.", F(q * h, 100), [F(q * h, 10), F(q * h, 1000), F(q * h, 50), F(q, h) if ok(F(q, h), 3) else None], f"${q} \\cdot {h} \\cdot 10 = {n_(q * h * 10)}$ kJ $= {n_(F(q * h, 100))}$ MJ.", " MJ")
    k = R.choice([2, 3, 4, 5]); return an(R, f"A hydroelectric plant gives {n_(p)} MW. In a dry summer only one {['', '', 'half', 'third', 'fourth', 'fifth'][k]} of the usual water flows through its turbines from the same height. What power does it give?", p / k, [p * k, p - k if p > k else None, p / (k + 1) if ok(p / (k + 1), 3) else None, p / (2 * k)], f"The power is proportional to the flow: $\\frac{{{n_(p)}}}{{{k}}} = {n_(p / k)}$ MW.", " MW") if ok(p / k, 3) and ok(p, 3) else None
@tpl("v66_bio", 2)
def _(R):
    w = R.randrange(3)
    if w == 0: y, h, d = R.choice([2000, 3000, 4000, 5000, 7000]), R.choice([10, 20, 50, 100, 200]), R.choice([500, 1000, 2000]); return an(R, f"A hectare of corn gives {y} L of ethanol a year. A car uses {d} L a year. How many cars can run on the ethanol from {h} hectares?", F(y * h, d), [F(y, d) if h > 1 else None, y * h, F(y * h, 2 * d), F(y * h, 10 * d)], f"$\\frac{{{y} \\cdot {h}}}{{{d}}} = {n_(F(y * h, d))}$.") if F(y * h, d).denominator == 1 and ok(F(y * h, d), 3) else None
    if w == 1: n, c, m = R.choice([100, 200, 400, 500, 1000]), R.choice([F(6, 5), F(3, 2), 2]), R.choice([2, F(5, 2)]); return an(R, f"The manure of one cow gives {n_(c)} m³ of biogas a day, and 1 m³ of biogas gives {n_(m)} kWh of electricity. How much electricity does a farm with {n} cows get in a day?", n * c * m, [n * c, n * m, n * c / m, 2 * n * c * m], f"${n} \\cdot {n_(c)} \\cdot {n_(m)} = {n_(n * c * m)}$ kWh.", " kWh") if ok(n * c * m, 3) else None
    f, g, a = R.choice([3, 4, 5, 6, 8]), R.choice([2, 4, 5, 10]), R.choice([50, 100, 200, 400]); k = R.choice([2, 3, 4]); return an(R, f"Each of {a} families burns {f} tons of wood a year. A hectare of forest adds {g} tons of wood a year. What area of forest is needed so that the forest does not become smaller?", F(a * f, g), [F(a * f * g, 1), F(a, g), a * f, F(a * f, 2 * g)], f"${a} \\cdot {f} = {a * f}$ tons are burned a year: $\\frac{{{a * f}}}{{{g}}} = {n_(F(a * f, g))}$ ha.", " ha") if ok(F(a * f, g), 3) else None
trend1("v66_trend", 2, """
Salmon were counted in a river before and after dams were built. | year | - | 1930, 1950, 1970, 1990, 2010 | dams on the river | - | 0, 2, 5, 8, 8 | The number of dams grew until about 1990 and then stayed the same | The number of dams fell ;; The number of dams did not change ;; The number of dams grew the most after 1990 | Few good places for dams were left, and their harm to fish had become known | There was no water left in the river ;; Salmon can build dams ;; Hydropower began to release much sulfur dioxide | Later dams were planned more carefully, and some old ones were removed.
The temperature was measured in a deep borehole. | depth | km | 0, 1, 2, 3, 4 | temperature | °C | 10, 42, 75, 110, 145 | The temperature grows with depth, by about 30 °C and more per kilometer | The temperature falls with depth ;; The temperature does not change below 1 km ;; The temperature is the highest at 2 km | Heat flows from the hot inner part of the Earth to its surface | The Sun heats the deep rock the most ;; The water in the borehole boils at the top ;; The drill cools the surface | This heat is the source of geothermal energy.
""")
comp1("v66_comp", 2, """
The table shows the renewable electricity of a country in a year. | +electricity | TWh | 0 | hydropower : 60-120 ; wind : 40-90 ; solar : 20-60 ; biomass : 10-30 ; geothermal : 2-10
The table shows the particles that are released when a meal is cooked. | particles | g | 1 | wood stove : 4-8 ; charcoal stove : 2-4 ; gas stove : 0.2-0.4 ; stove with a chimney : 1-2
""")
