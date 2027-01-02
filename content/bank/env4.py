"""AP Environmental Science, part 4: units 7-9 (air pollution; water, soil, and waste; global change). English only."""
from .env import *
# ================= 7.1 smog and air pollutants =================
sets1("v71_prim", 1, """
primary pollutants, which are released directly : carbon monoxide from a car ; sulfur dioxide from a coal plant ; soot from a diesel engine ; nitrogen monoxide from an engine
secondary pollutants, which form in the air : ozone near the ground ; sulfuric acid in a cloud ; nitric acid in rain ; peroxyacyl nitrates in smog
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
sets1("v71_dev", 1, """
catalytic converter : a device in the exhaust of a car ; turning carbon monoxide into carbon dioxide ; turning nitrogen oxides into nitrogen
scrubber : spraying the gases of a coal plant with a mixture of limestone and water ; the removal of most of the sulfur dioxide
electrostatic precipitator : giving particles an electric charge and collecting them on plates ; the removal of fly ash with high voltage
vapor recovery nozzle : a part of a gas pump that sucks gasoline fumes back into the tank ; keeping volatile organic compounds in at a gas station
""", "Which of these is connected with this device: {}?", "Which of these is **not** connected with this device: {}?", "With which device is this connected: {}?")
order1("v71_order", 1, """
the formation of photochemical smog on a sunny day | cars release nitrogen monoxide in the morning traffic ; nitrogen dioxide forms in the air ; sunlight splits nitrogen dioxide ; a free oxygen atom joins with oxygen gas to form ozone ; ozone reaches its peak in the afternoon | Volatile organic compounds keep the ozone from breaking down again.
""")
deck1("v71_deck", 2, """
What is needed for photochemical smog to form? | Nitrogen oxides, volatile organic compounds, and sunlight | Sulfur dioxide, fog, and darkness ;; Carbon dioxide, rain, and wind ;; Lead, snow, and low temperature | That is why it is the worst on hot sunny days in cities with much traffic.
Ozone protects life in one layer of the atmosphere and harms it in another. Where is it harmful? | Near the ground, in the troposphere | In the stratosphere ;; In the mesosphere ;; In space | Near the ground it irritates the lungs and damages plants.
Why is the ozone level in a city the highest in the afternoon? | Ozone forms with the help of sunlight from gases released earlier in the day | Cars release ozone only in the afternoon ;; Plants make ozone when they rest ;; Ozone falls from the stratosphere every noon | It is a secondary pollutant.
How does industrial smog differ from photochemical smog? | It comes mainly from burning coal and contains sulfur dioxide and soot | It needs bright sunlight ;; It consists of ozone only ;; It forms from the scent of trees | It is gray, and it is typical of cold, damp weather. The London smog of 1952 is an example.
Which law of the United States set limits for the main air pollutants? | The Clean Air Act | The Clean Water Act ;; The Endangered Species Act ;; The Safe Drinking Water Act | It also led to gasoline without lead.
The use of gasoline with lead was ended. What was the main reason? | Lead harms the nervous system, above all in children | Lead makes the ozone layer thicker ;; Lead cools the engine too much ;; Lead is a greenhouse gas | The lead in the blood of children fell greatly after that.
Which natural source adds volatile organic compounds to the air? | Trees such as pines and oaks | Glaciers ;; The ozone layer ;; Deserts without plants | The scent of a pine forest is made of such compounds.
Why are fine particles more dangerous than coarse ones? | They get deep into the lungs and can enter the blood | They fall to the ground at once ;; They are seen more easily ;; They dissolve in the nose | Particles smaller than 2.5 micrometers are called PM2.5.
How does carbon monoxide harm the body? | It takes the place of oxygen on hemoglobin | It turns into ozone in the lungs ;; It cools the blood ;; It dissolves the bones | The blood then carries less oxygen.
Which step reduces photochemical smog in a city the most? | Less car traffic | More cars with old engines ;; More gas stations ;; Cutting down the city parks at night | Cars release both nitrogen oxides and volatile organic compounds.
How are nitrogen oxides formed in an engine? | Nitrogen and oxygen of the air react at high temperature | Gasoline consists of nitrogen ;; The metal of the engine gives off nitrogen ;; The tires lose nitrogen | That is why every burning at high temperature forms some of them.
Which pollutants are limited under the Clean Air Act as the six criteria pollutants? | Carbon monoxide, lead, nitrogen dioxide, ozone, particles, and sulfur dioxide | Carbon dioxide, methane, water vapor, nitrogen, oxygen, and argon ;; Mercury, DDT, radon, asbestos, helium, and oil ;; Ozone, oxygen, salt, pollen, steam, and hydrogen | They harm the health of people, and the limits are set for the air outdoors.
""")
facts1("v71_fact", 1, "air pollution", """
+ Ozone near the ground irritates the lungs.
+ Sunlight drives the formation of photochemical smog.
+ Burning of coal releases sulfur dioxide.
+ Nitrogen dioxide gives smog its brown color.
+ Ozone damages the leaves of plants.
+ Catalytic converters reduce the carbon monoxide from cars.
+ Particles in the air can come from dust and fires as well as from engines.
+ Volatile organic compounds evaporate from gasoline and paint.
- Ozone near the ground protects people from ultraviolet light and is useful for the lungs.
- Photochemical smog is the worst on cold, dark days.
- Ozone is released directly from the exhaust of cars.
- Scrubbers add sulfur dioxide to the smoke.
- Wind makes smog in a city worse.
- Carbon monoxide has a strong smell that warns people.
- The Clean Air Act forbids all cars.
- Trees release no volatile organic compounds.
""")
@tpl("v71_ctrl", 2)
def _(R):
    d, x, e = R.choice([("A scrubber", "sulfur dioxide", [90, 95, 80]), ("An electrostatic precipitator", "particles", [98, 99, 95]), ("A catalytic converter", "carbon monoxide", [90, 80, 95]), ("A bag filter", "dust", [95, 99, 90])]); e = R.choice(e); m = R.choice([50, 80, 120, 200, 250, 400, 500, 600, 800, 1000, 2000]); u = "g" if "converter" in d else R.choice(["kg", "tons"]); w = R.randrange(3); l = F(m * (100 - e), 100)
    if w == 0: return an(R, f"{d} removes {e}% of the {x}. {m} {u} of {x} enter it. How much is still released?", l, [F(m * e, 100), 10 * l, l / 2, m - e if m > e else None], f"{100 - e}% passes: $\\frac{{{100 - e}}}{{100}} \\cdot {m} = {n_(l)}$ {u}.", f" {u}") if ok(l, 3) else None
    if w == 1: return an(R, f"{m} {u} of {x} enter a filter, and {n_(l)} {u} leave it. What percent is removed?", e, [100 - e, F(e, 2), e - 10, e - 25], f"$\\frac{{{m} - {n_(l)}}}{{{m}}} \\cdot 100\\% = {e}\\%$.", "%") if ok(l, 3) else None
    return an(R, f"{d} removes {e}% of the {x}. {n_(l)} {u} are released. How much {x} entered it?", m, [F(l * 100, e), l + e, F(m * e, 100), 2 * m], f"${n_(l)}$ {u} are {100 - e}%: $\\frac{{{n_(l)}}}{{{n_(F(100 - e, 100))}}} = {m}$ {u}.", f" {u}") if ok(l, 3) and ok(F(l * 100, e), 3) else None
@tpl("v71_emit", 2)
def _(R):
    n = R.choice([1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000]); d = R.choice([10, 15, 20, 25, 30, 40]); g = R.choice([F(1, 20), F(1, 10), F(1, 5), F(2, 5), F(1, 2), 1, 2, 3]); x = "carbon monoxide" if g >= 1 else "nitrogen oxides"; m = n * d * F(g) / 1000; w = R.randrange(2)
    if w: k = R.choice([10, 20, 25, 30, 40, 50]); v = m * k / 100; return an(R, f"{n} cars drive {d} km a day each in a city. A car releases {n_(g)} g of {x} per kilometer. {k}% of the drivers change to trains. By how many kilograms do the emissions fall in a day?", v, [m, m - v if k != 50 else 2 * m, 1000 * v, v / 10], f"All cars: $\\frac{{{n} \\cdot {d} \\cdot {n_(g)}}}{{1000}} = {n_(m)}$ kg. {k}% of it is ${n_(v)}$ kg.", " kg") if ok(v, 3) else None
    return an(R, f"{n} cars drive {d} km a day each in a city. A car releases {n_(g)} g of {x} per kilometer. How many kilograms are released in a day?", m, [1000 * m, m / 10, n * F(g) / 1000, 2 * m], f"$\\frac{{{n} \\cdot {d} \\cdot {n_(g)}}}{{1000}} = {n_(m)}$ kg.", " kg") if ok(m, 3) else None
@tpl("v71_ppm", 2)
def _(R):
    v = R.choice([20, 40, 50, 60, 80, 100, 120, 150, 200, 250, 400]); c = R.choice([2, 5, 9, 10, 20, 25, 35, 40, 50]); x = F(v * c, 1); w = R.randrange(2); lim = R.choice([9, 35])
    if w: return an(R, f"The air in a garage of {v} m³ contains {c} ppm of carbon monoxide. How many milliliters of carbon monoxide is this? (1 m³ = 1,000,000 mL)", x, [x / 10, 10 * x, F(v, c) if ok(F(v, c), 3) else None, 2 * x], f"1 ppm is one part in a million, so each cubic meter contains {c} mL: ${v} \\cdot {c} = {n_(x)}$ mL.", " mL") if ok(x, 3) else None
    return an(R, f"A garage of {v} m³ contains {n_(x)} mL of carbon monoxide. What is its concentration in ppm? (1 m³ = 1,000,000 mL)", c, [10 * c, F(c, 10), x, 2 * c], f"$\\frac{{{n_(x)}}}{{{v} \\cdot 1\\,000\\,000}} \\cdot 1\\,000\\,000 = {c}$ ppm.", " ppm") if ok(x, 4) else None
trend1("v71_trend", 2, """
The air of a city was measured on a sunny day. | time of day | - | 6:00, 9:00, 12:00, 15:00, 18:00 | ozone | ppb | 18, 31, 64, 92, 58 | Ozone reaches its peak in the afternoon | Ozone is the highest at sunrise ;; Ozone stays the same all day ;; Ozone falls from morning until afternoon | Ozone forms from the gases of the traffic under sunlight, and this takes some hours | Cars release pure ozone at 15:00 ;; Ozone comes up from the soil at noon ;; Trees take up all the ozone at 15:00 | Nitrogen oxides have their peak earlier, in the morning traffic.
Scientists compared days with different highest temperatures in the same city. | highest temperature of the day | °C | 15, 20, 25, 30, 35 | ozone | ppb | 32, 41, 55, 74, 96 | The warmer the day, the more ozone is found near the ground | The warmer the day, the less ozone is found near the ground ;; The ozone does not depend on the temperature ;; The ozone is the highest on the coolest days | On hot sunny days there is more light, and more organic compounds evaporate | Heat carries ozone down from space ;; Cold air makes cars release more ozone ;; Rain forms ozone on hot days | Smog alerts are typical of hot summer days.
""")
comp1("v71_comp", 2, """
The table shows the sources of nitrogen oxides in a region. | +nitrogen oxides | thousand tons | 0 | traffic : 60-120 ; power plants : 20-50 ; factories : 15-40 ; soil and lightning : 5-12
The table shows fine particles in the air of several places. | fine particles | µg/m³ | 0 | mountain village : 3-6 ; small town : 8-12 ; large city : 18-30 ; city near forest fires : 60-150
""")
# ================= 7.2 inversion =================
def nn(x): return n_(x).replace("-", "−")
@tpl("v72_prof", 2)
def _(R):
    """Is there an inversion in the table, and between which heights?"""
    t = R.randint(2, 20); hs = [0, 200, 400, 600, 800, 1000]; inv = R.choice([None, 0, 1, 2, 3]); v = [t]
    for i in range(5): v.append(v[-1] + (R.choice([2, 3, 4]) if inv is not None and i == inv else -R.choice([1, 1, 2])))
    tb = "The temperature of the air over a city was measured at several heights.\n\n| height, m | " + " | ".join(map(str, hs)) + " |\n|" + "---|" * 7 + "\n| temperature, °C | " + " | ".join(nn(x) for x in v) + " |\n\n"; rg = [f"Yes, between {hs[i]} and {hs[i + 1]} m" for i in range(5)]
    if inv is None: k = R.sample(range(5), 3); return mc(tb + "Is there a thermal inversion?", "No, it gets colder with height all the way up", [rg[i] for i in k], "An inversion is a layer in which the air gets warmer with height. There is no such layer here.")
    o = R.sample([i for i in range(5) if i != inv], 2); return mc(tb + "Is there a thermal inversion?", rg[inv], [rg[i] for i in o] + ["No, it gets colder with height all the way up"], f"Between {hs[inv]} and {hs[inv + 1]} m the temperature rises from {nn(v[inv])} to {nn(v[inv + 1])} °C. Warm air lies over cooler air there.")
order1("v72_order", 2, """
the formation of an inversion in a valley | the ground cools on a clear night ; the air near the ground cools ; warmer air lies above it like a lid ; exhaust gases stay near the ground ; the smog becomes thicker during the morning traffic | The inversion ends when the Sun warms the ground.
""")
deck1("v72_deck", 2, """
What is a thermal inversion? | A layer of warm air lies over cooler air near the ground | Cold air lies over warm air ;; The air has the same temperature at all heights ;; The ground is warmer than the air | Normally the air gets colder with height.
Why does an inversion make air pollution worse? | The cool air cannot rise through the warm layer, so pollutants stay near the ground | The warm layer makes new pollutants ;; The cool air burns the fuel better ;; The wind becomes stronger | The warm layer acts like a lid.
Why do pollutants normally rise and spread? | Warm air near the ground is less dense than the cooler air above it | Pollutants are always lighter than air ;; The wind blows only upward ;; Cold air from above pulls them by gravity | An inversion stops this mixing.
Which city is the most likely to have inversions often? | A city in a valley surrounded by mountains | A city on an open windy plain ;; A city on the top of a hill ;; A city on a windy island | Mountains keep the cool air and the pollutants in place.
At what time is an inversion over land the most common? | On a clear, calm night and in the early morning | At noon in summer ;; During a storm ;; On a windy afternoon | The ground loses heat quickly under a clear sky.
What usually ends a morning inversion? | The Sun warms the ground, and the air begins to rise | More cars in the streets ;; A fall in the temperature of the ground ;; The smoke of chimneys | Strong wind or a change of weather can end it too.
In 1948 a cloud of smog stayed over the town of Donora in Pennsylvania for days, and many people fell ill. What made it so dangerous? | An inversion kept the gases of the factories in the valley | A hole in the ozone layer ;; A strong wind from the sea ;; An earthquake under the town | Such events helped to bring about laws on clean air.
A cool wind from the sea moves under the warm air over Los Angeles. What can follow? | An inversion with smog between the sea and the mountains | A rain shadow over the sea ;; A cold desert in the mountains ;; A stronger ozone layer | The mountains to the east keep the air from leaving.
Which measure helps the most on a day with an inversion? | Driving less and burning less wood | Opening all windows at the main road ;; Running factories at full power ;; Watering the streets with gasoline | What is released stays in the air that people breathe.
Air balloons measure 8 °C at the ground, 12 °C at 300 m, and 9 °C at 900 m. Where does the lid lie? | In the warm layer at about 300 m | At the ground ;; Above 900 m ;; There is no lid, because 9 °C is more than 8 °C | The cool air at the ground cannot rise above the warmer layer.
""")
facts1("v72_fact", 1, "thermal inversions", """
+ During an inversion the air near the ground is cooler than the air above it.
+ Inversions trap smog and particles near the ground.
+ Valleys have inversions more often than plains.
+ In normal conditions the temperature falls with height in the troposphere.
+ Inversions often form on clear, calm nights.
+ Cool air is denser than warm air.
+ Wind can break up an inversion.
+ Asthma attacks are more frequent during long inversions in cities.
- An inversion carries pollutants high into the atmosphere.
- During an inversion the coldest air lies on top.
- An inversion is a permanent state of the atmosphere.
- Inversions are caused by chlorofluorocarbons.
- Warm air is denser than cool air.
- Strong wind makes an inversion last longer.
- Inversions lower the concentration of carbon monoxide in the streets.
- Inversions happen only over the ocean.
""")
@tpl("v72_conc", 2)
def _(R):
    h0 = R.choice([600, 800, 1000, 1200, 1500, 2000]); k = R.choice([2, 3, 4, 5, 6, 8, 10]); h = F(h0, k); c = R.choice([5, 8, 10, 12, 15, 20, 25, 30]); w = R.randrange(2); x = R.choice(["fine particles", "nitrogen dioxide", "carbon monoxide"])
    if h.denominator > 1: return None
    if w: return an(R, f"On a normal day the gases of a city mix with the air up to a height of {h0} m, and the content of {x} is {c} µg/m³. During an inversion they mix only up to {n_(h)} m. What is the content if the same amount is released?", c * k, [F(c, k), c, c + k, c * k * 2], f"The volume of air becomes {k} times smaller, so the content becomes {k} times greater: ${c} \\cdot {k} = {c * k}$ µg/m³.", " µg/m³")
    return an(R, f"On a normal day the content of {x} in a city is {c} µg/m³. During an inversion it is {c * k} µg/m³, although the same amount is released. On a normal day the air is mixed up to {h0} m. Up to what height is it mixed during the inversion?", h, [h0 * k, h0, h * 2, h / 2], f"The content is {k} times as great, so the height is {k} times smaller: $\\frac{{{h0}}}{{{k}}} = {n_(h)}$ m.", " m")
@tpl("v72_rate", 1)
def _(R):
    a, b = R.randint(0, 24), R.randint(-6, 24); h = R.choice([200, 400, 500, 1000, 2000]); d = b - a; q = F(d * 1000, h)
    if d == 0 or abs(q) > 25: return None
    o = ["Inversion: it gets warmer with height", "Normal: it gets colder with height", "Inversion: it gets colder with height", "Normal: it gets warmer with height"]
    return fixed(f"The air has a temperature of {nn(a)} °C at the ground and {nn(b)} °C at a height of {h} m. Is this an inversion or the normal state?", o, 0 if d > 0 else 1, f"With height the temperature {'rises' if d > 0 else 'falls'} by {abs(d)} °C. In the normal state it falls.")
trend1("v72_trend", 2, """
Fine particles were measured in a valley town during five winter days. An inversion began on the second day and ended on the fifth. | day | - | 1, 2, 3, 4, 5 | fine particles | µg/m³ | 15, 34, 62, 88, 20 | The particles became more and more numerous until the fourth day and then fell sharply | The particles fell during all five days ;; The number of particles did not change ;; The particles were the most numerous on the first day | The warm layer kept the smoke of the town in the valley, and wind removed it on the fifth day | The snow released particles each day ;; The people stopped heating on the second day ;; The Sun made the particles heavier | As long as the lid lasts, each day adds more pollution.
""")
comp1("v72_comp", 2, """
The table shows the carbon monoxide in the streets of a city. | carbon monoxide | ppm | 1 | windy day : 0.5-1.5 ; calm day : 2-4 ; first day of an inversion : 5-8 ; third day of an inversion : 10-16
The table shows the days with an inversion in several cities in one winter. | days | - | 0 | city on a windy plain : 4-10 ; city on the coast : 12-25 ; city in a wide valley : 30-50 ; city in a deep valley : 60-85
""")
# ================= 7.3 indoor air and noise =================
sets1("v73_src", 1, """
radon : decay of uranium in the rock under a house ; a radioactive gas in the basement ; the second leading cause of lung cancer after smoking in the United States
carbon monoxide : a faulty gas heater ; a car engine running in a closed garage ; a gas without smell that causes headache and death
asbestos : old insulation around pipes ; fibers that stay in the lungs ; old floor tiles that crumble
formaldehyde : new furniture made of pressed wood ; fumes from new carpets and glue
mold : a damp wall in a bathroom ; spores that cause allergies
lead : old paint that peels off ; water from old pipes ; damage to the brain of small children
""", "Which of these is connected with this pollutant: {}?", "Which of these is **not** connected with this pollutant: {}?", "With which pollutant is this connected: {}?")
deck1("v73_deck", 2, """
How does radon get into a house? | Through cracks in the foundation from the rock below | Through the electric wires ;; From new furniture ;; From the smoke of candles | It is a gas that forms when uranium in the rock decays.
What is the best way to lower the radon level in a basement? | Sealing cracks and ventilating the space under the house | Painting the walls red ;; Closing all windows forever ;; Adding more furniture | A test kit shows whether the level is high.
Why is carbon monoxide called a silent killer? | It has no color and no smell | It makes people deaf ;; It is released only at night ;; It works only in quiet rooms | A detector is the only warning.
Why can the air in a well-insulated new house be worse than the air outside? | Little fresh air comes in, so pollutants collect | Insulation makes oxygen disappear at once ;; New houses are built only in cities ;; The air outside contains no oxygen | Regular airing or a ventilation system helps.
Why does undisturbed asbestos do little harm? | It is dangerous when its fibers get into the air and are breathed in | It turns into wood after some years ;; It is a gas at room temperature ;; It is poisonous only when it is wet | It should be removed only by trained workers.
What is the largest indoor air problem in developing countries? | Smoke from wood, dung, or coal used for cooking and heating | Formaldehyde from new carpets ;; Radon in high buildings ;; Ozone from copy machines | About two billion people cook this way.
People feel ill in an office and feel better at home. What is this called? | Sick building syndrome | A thermal inversion ;; The heat island effect ;; Bioaccumulation | Poor ventilation, mold, and fumes of furniture are typical causes.
Which group has the highest risk from peeling lead paint? | Small children | Adult visitors ;; Houseplants ;; Birds outside the house | They put pieces and dust into their mouths, and their brains are still growing.
How does smoking increase the danger of radon? | Together the two raise the risk of lung cancer much more than each alone | Smoke turns radon into oxygen ;; Smoke keeps radon out of the lungs ;; Smoking makes the rock release less radon | This is a synergistic effect.
How can loud noise of ships harm whales? | It disturbs their communication and their search for food | It warms the water ;; It takes oxygen out of the water ;; It makes the sea salty | Noise is a form of pollution too.
What is a natural source of indoor particles? | Dust and pollen | Asbestos tiles ;; Cigarettes ;; Paint | Not all pollutants are made by people.
""")
facts1("v73_fact", 1, "indoor air pollution", """
+ Radon is a radioactive gas.
+ Carbon monoxide binds to hemoglobin.
+ Ventilation lowers the level of indoor pollutants.
+ Formaldehyde can evaporate from furniture and carpets.
+ Asbestos fibers can cause lung disease.
+ Tobacco smoke is an indoor pollutant.
+ Mold grows in damp rooms.
+ Lead from old paint can harm the brain of children.
- Radon has a strong smell.
- Indoor air is always cleaner than outdoor air.
- Carbon monoxide forms when fuel burns with too much oxygen.
- Radon comes from the exhaust of cars.
- Airtight houses have the best indoor air.
- Asbestos is a gas released by the ground.
- Smoke from a cooking fire does no harm in a closed room.
- Houseplants are the main source of formaldehyde.
""")
@tpl("v73_db", 2)
def _(R):
    a = R.choice([50, 60, 65, 70, 75, 80, 85, 90]); k = R.choice([1, 2, 3, 4]); b = a + 10 * k; w = R.randrange(2); p = lambda e: f"{10 ** e:,} times"
    if w: return mc(f"An increase of 10 decibels means a sound of 10 times the intensity. A street has {a} dB, and a concert has {b} dB. How many times as great is the intensity at the concert?", p(k), [f"{10 * k if k > 1 else 2} times", p(k + 1), f"{k + 1 if k > 1 else 5} times"], f"${b} - {a} = {10 * k}$ dB, which is {k} step{'s' if k > 1 else ''} of 10 dB: $10^{k} = {10 ** k}$.")
    return mc(f"An increase of 10 decibels means a sound of 10 times the intensity. A machine makes {b} dB. A cover makes the intensity {10 ** k:,} times smaller. What is the new level?", f"{a} dB", [f"{b - k} dB", f"{b - 5 * k if k != 2 else b - 15} dB", f"{a - 10} dB"], f"${10 ** k} = 10^{k}$, so the level falls by ${k} \\cdot 10 = {10 * k}$ dB.")
@tpl("v73_vent", 2)
def _(R):
    v = R.choice([40, 50, 60, 80, 100, 120, 150, 200, 240, 300]); r = R.choice([F(1, 4), F(1, 2), 1, 2, 3, 4, 5, 6]); q = v * F(r); w = R.randrange(2)
    if w: return an(R, f"A fan brings {n_(q)} m³ of fresh air an hour into a room of {v} m³. How many times an hour is the air of the room replaced?", r, [q * v, F(v, 1) / q if r != 1 else 2, 2 * F(r), F(r) / 2], f"$\\frac{{{n_(q)}}}{{{v}}} = {n_(r)}$.")
    return an(R, f"The air in a classroom of {v} m³ has to be replaced {n_(r)} time{'s' if r > 1 else 's' if r < 1 else ''} an hour. How much fresh air is needed in an hour?", q, [v / F(r) if r != 1 else 2 * v, v + r, 2 * q if r != 1 else v * 60, q / 2], f"${v} \\cdot {n_(r)} = {n_(q)}$ m³.", " m³") if r >= 1 else None
@tpl("v73_radon", 1)
def _(R):
    a = R.choice([8, 10, 12, 16, 20, 24, 32, 40]); p = R.choice([50, 60, 75, 80, 90]); b = F(a * (100 - p), 100); w = R.randrange(3); lim = 4
    if w == 0: return an(R, f"A basement has a radon level of {a} pCi/L. A ventilation system lowers it by {p}%. What is the new level?", b, [F(a * p, 100) if p != 50 else F(a, 4), a - F(p, 100), b / 2, a], f"${a} \\cdot {n_(F(100 - p, 100))} = {n_(b)}$ pCi/L.", " pCi/L") if ok(b, 3) else None
    if w == 1: q = F(100 * (a - lim), a); return an(R, f"A basement has a radon level of {a} pCi/L. Action is advised at 4 pCi/L or more. By what percent does the level have to fall to reach 4 pCi/L?", q, [F(400, a), 100 - q, F(q, 2), a - lim], f"$\\frac{{{a} - 4}}{{{a}}} \\cdot 100\\% = {n_(q)}\\%$.", "%") if ok(q, 3) else None
    return fixed(f"Action is advised when the radon level is 4 pCi/L or more. A house had {a} pCi/L, and after repairs the level fell by {p}%. Is more work advised?", [f"Yes, the level is now {n_(b)} pCi/L", f"No, the level is now {n_(b)} pCi/L", "Yes, because every repair raises the level", "No, because radon is harmless"], 0 if b >= lim else 1, f"${a} \\cdot {n_(F(100 - p, 100))} = {n_(b)}$ pCi/L. This is {'not below' if b >= lim else 'below'} 4 pCi/L.") if ok(b, 3) else None
trend1("v73_trend", 2, """
The same room was aired for different times each hour, and a wood stove was used. | airing | minutes an hour | 0, 5, 10, 20, 30 | particles in the air | µg/m³ | 420, 290, 190, 95, 60 | The longer the room is aired, the fewer particles are left | The longer the room is aired, the more particles are found ;; Airing has no effect ;; The air is the cleanest without airing | Fresh air carries the smoke out of the room | The stove burns better without oxygen ;; The particles come from outside ;; Cold air makes new particles | Ventilation is the simplest measure against indoor pollution.
Workers were exposed to different levels of noise for many years. | noise at work | dB | 70, 80, 85, 90, 95 | workers with hearing loss | % | 3, 5, 11, 22, 37 | Above about 80 dB the share of workers with hearing loss grows quickly | Noise protects the hearing ;; The share does not depend on the noise ;; The share is the greatest at 70 dB | Loud noise damages the sensory cells of the inner ear | Noise takes oxygen out of the air ;; The ears grow under noise ;; Quiet work makes people deaf | Ear protection is required at loud workplaces.
""")
comp1("v73_comp", 2, """
The table shows the radon level in the rooms of a house. | radon | pCi/L | 1 | basement : 8-15 ; ground floor : 3-6 ; first floor : 1-2.5 ; garden : 0.2-0.5
The table shows formaldehyde in the air of several rooms. | formaldehyde | µg/m³ | 0 | room with new furniture : 90-160 ; room with new carpet : 60-110 ; room with old furniture : 15-30 ; room aired often : 5-12
""")
# ================= 7.4 acid rain =================
@tpl("v74_ph", 1)
def _(R):
    a = R.choice([3, 4, 5, 6, 7, F(7, 2), F(9, 2), F(11, 2)]); k = R.choice([1, 2, 3]); b = a + k; w = R.randrange(3); p = lambda e: f"{10 ** e:,} times"; pl = R.choice([("Rain", "normal rain"), ("The water of a lake", "the water of another lake"), ("Fog", "the water of a stream"), ("The runoff of a mine", "the water of a river")])
    if b > 8: return None
    if w == 0: return mc(f"{pl[0]} has a pH of {n_(a)}, and {pl[1]} has a pH of {n_(b)}. How many times as acidic is the first one?", p(k), [f"{10 * k if k > 1 else 2} times", p(k + 1), f"{k if k > 1 else 100 + 10 * k} times" if k > 1 else "5 times"], f"One unit of pH means a factor of 10: $10^{{{n_(b)} - {n_(a)}}} = {10 ** k}$.")
    if w == 1: return mc(f"The water of a lake had a pH of {n_(b)}. Acid rain made it {10 ** k:,} times as acidic. What is the pH now?", n_(a), [n_(b + k) if b + k <= 14 else n_(b - F(1, 2)), n_(a - 1) if a > 1 else n_(b), n_(a + F(1, 2)) if k > 1 else n_(b - F(1, 10))], f"${10 ** k:,} = 10^{k}$".replace(",", "{,}") + f", so the pH falls by {k}: ${n_(b)} - {k} = {n_(a)}$.")
    return mc(f"Limestone raised the pH of a lake from {n_(a)} to {n_(b)}. What happened to the concentration of hydrogen ions?", f"It became {10 ** k:,} times smaller", [f"It became {10 ** k:,} times greater", f"It became {k + 1} times smaller", f"It became {10 ** (k + 1):,} times smaller"], f"The pH rose by {k}, and each unit means a factor of 10.")
sets1("v74_eff", 1, """
effects of acid rain : aluminum washed out of the soil into lakes ; eaten-away marble statues ; yellow needles of spruces on mountains ; lakes without young fish
causes of acid rain : burning coal with much sulfur ; exhaust of trucks ; smelting of sulfide ores ; an erupting volcano
measures against acid rain : scrubbers in power plants ; coal with little sulfur ; catalytic converters ; changing from coal to wind power
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
order1("v74_order", 2, """
the way from coal to a lake without fish | coal with sulfur is burned ; sulfur dioxide gets into the air ; it reacts with oxygen and water ; sulfuric acid falls with the rain ; aluminum is washed out of the soil ; the gills of fish are damaged | The damage can appear hundreds of kilometers from the power plant.
""")
deck1("v74_deck", 2, """
Which two groups of gases cause acid rain? | Sulfur oxides and nitrogen oxides | Methane and carbon dioxide ;; Ozone and oxygen ;; Chlorofluorocarbons and helium | They form sulfuric and nitric acid.
Why is normal rain slightly acidic, with a pH of about 5.6? | Carbon dioxide from the air dissolves in it | Salt from the sea dissolves in it ;; Dust from limestone dissolves in it ;; It contains sulfuric acid in every place | Carbonic acid is a weak acid. Acid rain has a lower pH.
Two lakes get the same acid rain. One lies on limestone, and the other on granite. Which one keeps its pH? | The one on limestone, because it neutralizes the acid | The one on granite, because it is harder ;; Neither, because rock has no effect ;; The one on granite, because it contains more acid | This ability is called buffering.
Forests in the north of a country die from acid rain, but there are no factories there. Where does the acid come from? | From power plants far away in the direction of the wind | From the trees themselves ;; From the snow ;; From the groundwater of the forest | The gases travel far before they fall as acid. This leads to conflicts between regions and countries.
How does acid rain harm trees? | It washes nutrients out of the soil and sets aluminum free | It adds too much calcium to the soil ;; It makes the leaves greener ;; It raises the pH of the soil | Weak trees then suffer from frost and insects.
Statues of marble in a city lose their details. Why? | Marble is calcium carbonate, which reacts with acids | Marble is eaten by pigeons ;; Marble melts in the sun ;; Marble turns into granite | The same happens to limestone buildings.
What was the effect of the limits on sulfur dioxide in the United States since 1990? | The emissions fell, and rain became less acidic | The emissions doubled ;; The pH of rain fell to 2 ;; The number of coal mines with much sulfur grew | Power plants could trade permits under a fixed total limit.
A lake has become acidic. What gives quick help for some years? | Adding crushed limestone | Adding fish ;; Adding vinegar ;; Removing all plants from the shore | It treats the symptom, and the cause remains.
Why do many fish species disappear from a lake at a pH of 5? | Their eggs do not develop, and aluminum harms their gills | They turn into salt-water fish ;; The water has too much oxygen ;; The water becomes too warm | Snails and young fish disappear first.
Why did very tall chimneys not solve the problem of acid rain? | They only carried the gases to other regions | They made the gases basic ;; They filtered all the sulfur ;; They cooled the sea | The air in the city became cleaner, but the acid fell farther away.
Which fuel for a power plant causes the least acid rain? | Natural gas | Coal with 4% of sulfur ;; Lignite ;; Heavy oil | It contains almost no sulfur.
""")
facts1("v74_fact", 1, "acid rain", """
+ Sulfur dioxide and nitrogen oxides cause acid rain.
+ Normal rain has a pH a little below 6.
+ Limestone can neutralize acid in a lake.
+ Acid rain can fall far from the source of the pollution.
+ A lower pH means a more acidic solution.
+ Acid rain damages buildings of marble and limestone.
+ Acid rain can free aluminum in the soil.
+ Scrubbers reduce the emissions that cause acid rain.
- Acid rain has a pH of more than 7.
- Acid rain is caused by the hole in the ozone layer.
- Rain with a pH of 4 is twice as acidic as rain with a pH of 5.
- Lakes on granite are protected from acid rain better than lakes on limestone.
- Acid rain makes the soil richer in calcium.
- Wind turbines are a main cause of acid rain.
- Acid rain falls only on the town where the gases are released.
- Burning of natural gas releases more sulfur than burning of coal.
""")
@tpl("v74_sulf", 2)
def _(R):
    m = R.choice([100, 200, 400, 500, 1000, 2000, 5000]); s = R.choice([F(1, 2), 1, F(3, 2), 2, F(5, 2), 3, 4]); so = m * F(s) / 100; x = 2 * so; w = R.randrange(3); T_ = f"A power plant burns {m} tons of coal a day. The coal contains {n_(s)}% of sulfur, and 1 ton of sulfur gives 2 tons of sulfur dioxide."
    if w == 0: return an(R, f"{T_} How much sulfur dioxide forms in a day?", x, [so, 10 * x, x / 10, 2 * x], f"Sulfur: ${m} \\cdot {n_(F(s) / 100)} = {n_(so)}$ t. Sulfur dioxide: $2 \\cdot {n_(so)} = {n_(x)}$ t.", " t")
    e = R.choice([80, 90, 95]); v = x * (100 - e) / 100
    if w == 1: return an(R, f"{T_} A scrubber removes {e}% of the sulfur dioxide. How much is released in a day?", v, [x * e / 100, x, 10 * v, so * (100 - e) / 100], f"${n_(x)}$ t of sulfur dioxide form. {100 - e}% of it is ${n_(v)}$ t.", " t") if ok(v, 3) else None
    s2 = F(s) / 2; return an(R, f"{T_} The plant changes to coal with {n_(s2)}% of sulfur. By how much do the emissions fall in a day?", x / 2, [x, 2 * x, x / 10, x / 4], f"Before: $2 \\cdot {n_(so)} = {n_(x)}$ t. Now: $2 \\cdot {n_(so / 2)} = {n_(x / 2)}$ t. The difference is ${n_(x / 2)}$ t.", " t")
trend1("v74_trend", 2, """
Lakes of a region were grouped by their pH. | pH of the lake | pH | 7.0, 6.5, 6.0, 5.5, 5.0, 4.5 | fish species | - | 12, 11, 8, 5, 2, 0 | The more acidic the lake, the fewer species of fish live in it | The more acidic the lake, the more species of fish live in it ;; The number of species does not depend on the pH ;; Most species live at a pH of 5 | Low pH harms eggs and gills | Acidic lakes contain more food ;; Fish make the lake acidic ;; Low pH means too little hydrogen ions | Each species has its own range of tolerance.
The table shows data for a country after limits on emissions were set. | year | - | 1990, 1998, 2006, 2014, 2020 | emissions of sulfur dioxide | million tons | 15.7, 13.1, 9.4, 3.2, 0.8 | The emissions fell during the whole time | The emissions rose until 2006 ;; The emissions did not change ;; The emissions were the lowest in 1990 | Scrubbers, coal with less sulfur, and the change to natural gas | The growth of coal use without filters ;; The end of all car traffic ;; The loss of forests | The pH of rain rose in the same time.
""")
comp1("v74_comp", 1, """
The table shows the sources of sulfur dioxide in a region. | +sulfur dioxide | thousand tons | 0 | coal plants : 80-160 ; smelters : 20-50 ; ships : 10-25 ; volcanoes : 4-9
The table shows the area of damaged forest at different heights. | +area | km² | 0 | below 300 m : 2-6 ; 300 to 600 m : 10-20 ; 600 to 900 m : 30-60 ; above 900 m : 50-90
""")
labs1("v74_lab", 3, """
Bean seeds were watered with solutions of pH 3, 4, and 5 and with tap water of pH 7. The seeds that sprouted were counted after a week. | the pH of the water | the number of seeds that sprouted | the kind of seeds ;; the temperature | the seeds watered with tap water of pH 7 | the seeds watered at pH 3 ;; the seeds watered at pH 4 ;; the seeds watered at pH 5
Pieces of marble were kept for a month in vinegar, in lemon juice, in water with carbon dioxide, and in pure water. Their loss of mass was measured. | the liquid | the loss of mass | the mass of the pieces at the start ;; the time in the liquid | the piece in pure water | the piece in vinegar ;; the piece in lemon juice ;; the piece in water with carbon dioxide
""")
# ================= 8.1 dead zones, water pollution =================
order1("v81_order", 1, """
the formation of a dead zone | fertilizer is washed into the sea ; algae grow fast and form a bloom ; the algae die and sink ; bacteria break them down ; the bacteria use up the oxygen ; fish leave or die | The bacteria, not the algae, use up most of the oxygen.
what happens below a pipe with sewage in a river | organic waste enters the clean river ; bacteria multiply ; the oxygen falls to its lowest level ; the waste is used up ; the oxygen rises again ; clean-water insects and fish return | The fall and rise of oxygen is called the oxygen sag curve.
""")
sets1("v81_point", 1, """
point sources of pollution : a pipe from a factory ; the outflow of a sewage plant ; a leaking oil tanker ; a single chimney
nonpoint sources of pollution : fertilizer from many fields ; oil washed off the streets of a city ; pesticides from lawns ; soil from eroding hills
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
deck1("v81_deck", 2, """
What is eutrophication? | Too many nutrients in water lead to strong growth of algae | Water becomes too cold for plants ;; A lake loses all its nutrients ;; Salt collects in a river | It can end with a lack of oxygen.
Why do fish die after a bloom of algae? | Bacteria that break down the dead algae use up the oxygen | Algae eat the fish ;; Algae make the water too clean ;; Algae give off too much oxygen | Water with very little oxygen is called hypoxic.
Every summer a dead zone forms in the Gulf of Mexico. What is its main cause? | Fertilizer from farms in the watershed of the Mississippi River | Oil from one tanker ;; Cold water from the Arctic ;; Too few nutrients | Nitrogen and phosphorus from a large part of the country end up there.
A power plant returns warm water to a river. Why is this harmful to trout? | Warm water holds less oxygen | Warm water is acidic ;; Warm water has too many trout eggs ;; Warm water contains more salt | This is thermal pollution. Cooling towers help.
Oil from a tanker covers sea birds. What is the immediate danger for them? | Their feathers no longer keep them warm and dry | They grow more feathers ;; They cannot see in the dark ;; They eat too much fish | Many birds die of cold or swallow oil while they clean themselves.
What services do wetlands give? | They filter water, hold back floods, and are a habitat for many species | They make water salty and raise floods ;; They release all their carbon each summer ;; They only give building land | Draining them for farms and houses takes these services away.
Why do clean-water insects such as mayfly larvae serve as indicators? | They live only where there is much oxygen | They live only in sewage ;; They turn red in acidic water ;; They make the water clean by themselves in a day | If they are missing, the water is likely to be polluted.
Sediment from a building site flows into a stream. What harm does it do? | It makes the water cloudy and covers the eggs of fish | It adds much oxygen ;; It cools the water ;; It feeds the algae with light | Less light reaches the water plants.
What does a high biochemical oxygen demand show? | There is much organic waste in the water | The water is very clean ;; The water contains much oxygen ;; The water has no bacteria | Bacteria need much oxygen to break the waste down.
Mangroves are cut down for shrimp farms. What does the coast lose? | Protection from storm waves and a nursery for young fish | A source of fertilizer ;; A source of oil ;; A barrier that keeps fish out of the sea | Their roots also hold the mud in place.
Coral reefs near a coast are covered by mud and algae. What is the most likely cause? | Runoff with soil and nutrients from the land | Too few ships ;; Too much salt from the deep sea ;; A lack of nutrients | The reefs get less light.
Plastic bags float in the sea. Why are they dangerous for turtles? | Turtles take them for jellyfish and swallow them | They make the water too warm ;; They are poisonous for algae only ;; They dissolve within a day | The bags block the intestines.
""")
facts1("v81_fact", 1, "water pollution", """
+ Bacteria use up oxygen when they break down dead algae.
+ Nitrogen and phosphorus can cause blooms of algae.
+ Cold water can hold more oxygen than warm water.
+ Wetlands filter pollutants out of water.
+ Runoff from fields is a nonpoint source of pollution.
+ A dead zone has too little oxygen for most animals.
+ Buffer strips of plants along rivers reduce the runoff of nutrients.
+ Nonpoint sources are harder to control than point sources.
- Eutrophication is caused by a lack of nutrients.
- Blooms of algae raise the oxygen at the bottom for a long time.
- A pipe from a factory is a nonpoint source.
- Thermal pollution adds oxygen to the water.
- Wetlands increase the floods downstream.
- Dead zones are places with no salt in the water.
- Oil mixes with sea water and disappears within an hour.
- Clear water with many mayfly larvae is a sign of heavy pollution.
""")
@tpl("v81_bod", 2)
def _(R):
    a = R.choice([8, F(17, 2), 9, F(19, 2), 10]); b = R.choice([1, 2, 3, F(5, 2), 4, 5, 6, F(9, 2)]); w = R.randrange(3); d = R.choice([1, 1, 2, 5, 10, 20]); v = (F(a) - b) * d
    if w == 0 or d == 1: return an(R, f"A bottle of river water contains {n_(a)} mg/L of oxygen. After five days in the dark {n_(b)} mg/L are left. What is the biochemical oxygen demand for five days?", F(a) - b, [a + b, b, a, F(F(a) - b, 5) if ok(F(F(a) - b, 5), 3) else None], f"${n_(a)} - {n_(b)} = {n_(F(a) - b)}$ mg/L of oxygen were used by bacteria.", " mg/L")
    return an(R, f"Sewage is diluted with clean water {d} times. At the start the mixture contains {n_(a)} mg/L of oxygen, and after five days {n_(b)} mg/L. The clean water uses no oxygen. What is the biochemical oxygen demand of the sewage?", v, [F(a) - b, F(F(a) - b, d) if ok(F(F(a) - b, d), 3) else None, a * d, b * d], f"The mixture uses ${n_(a)} - {n_(b)} = {n_(F(a) - b)}$ mg/L. The sewage was diluted {d} times: ${n_(F(a) - b)} \\cdot {d} = {n_(v)}$ mg/L.", " mg/L")
@tpl("v81_load", 2)
def _(R):
    q = R.choice([5, 10, 20, 40, 50, 100, 200]); c = R.choice([F(1, 2), 1, 2, 3, 4, 5, 8, 10]); w = R.randrange(3); m = q * c
    if w == 0: return an(R, f"A river carries {q} m³ of water a second with {n_(c)} mg/L of nitrate. How many grams of nitrate pass a point every second? (1 mg/L = 1 g/m³)", m, [F(q) / c, 10 * m, m / 10, 1000 * m], f"${q} \\cdot {n_(c)} = {n_(m)}$ g.", " g") if ok(m, 3) else None
    t = m * 86400 / 1000000
    if w == 1: return an(R, f"A river carries {q} m³ of water a second with {n_(c)} mg/L of nitrate. How many tons of nitrate does it carry in a day? (1 mg/L = 1 g/m³; a day has 86,400 s; 1 t = 1,000,000 g)", t, [t / 24, 10 * t, 1000 * t, t / 2], f"${q} \\cdot {n_(c)} = {n_(m)}$ g a second. ${n_(m)} \\cdot 86\\,400 = {n_(m * 86400)}$ g, which is ${n_(t)}$ t.", " t") if ok(t, 3) else None
    q2, c2 = R.choice([5, 10, 20, 30]), R.choice([10, 15, 20, 30]); v = (q * F(c) + q2 * c2) / (q + q2); return an(R, f"A river with {q} m³ of water a second and {n_(c)} mg/L of nitrate meets a stream with {q2} m³ a second and {c2} mg/L. What is the concentration after they have mixed?", v, [(F(c) + c2) / 2, F(c) + c2, c2 - F(c), v / 2], f"$\\frac{{{q} \\cdot {n_(c)} + {q2} \\cdot {c2}}}{{{q} + {q2}}} = {n_(v)}$ mg/L.", " mg/L") if ok(v, 3) else None
@tpl("v81_sag", 2)
def _(R):
    """Dissolved oxygen along a river below a pipe with sewage."""
    a = R.choice([8, F(17, 2), 9, F(19, 2)]); lo = R.choice([1, F(3, 2), 2, F(5, 2)]); i = R.choice([2, 3]); xs = R.choice([[0, 5, 10, 20, 40, 60, 80], [0, 2, 5, 10, 20, 30, 50], [0, 10, 20, 30, 50, 70, 100]]); v = [F(a)]
    v += [a - (a - lo) * F(j, i) for j in range(1, i)] + [F(lo)]; r = 7 - len(v); v += [lo + (F(a) - F(1, 2) - lo) * F(j, r) for j in range(1, r + 1)]; v = [F(round(x * 10), 10) for x in v]; tb = "Oxygen was measured in a river below a pipe with sewage. The first value was taken just above the pipe.\n\n| distance, km | " + " | ".join(map(str, xs)) + " |\n|" + "---|" * 8 + "\n| oxygen, mg/L | " + " | ".join(n_(x) for x in v) + " |\n\n"; w = R.randrange(3)
    if w == 0: L = R.choice([4, 5]); good = [x for x, y in zip(xs, v) if y >= L]; bad = [x for x, y in zip(xs, v) if y < L]; x = R.choice(bad); return mc(tb + f"Trout need at least {L} mg/L of oxygen. At which of these points can they **not** live?", f"At {x} km", [f"At {y} km" for y in R.sample(good, min(3, len(good)))], f"At {x} km the water has only {n_(v[xs.index(x)])} mg/L of oxygen.") if len(good) > 2 else None
    if w == 1: return mc(tb + f"Why does the oxygen fall down to {xs[i]} km?", "Bacteria use it to break down the sewage", ["The sewage cools the water", "Fish leave the river and take the oxygen with them", "The river flows faster there"], "The more organic waste, the more oxygen the bacteria need.", key=f"sag{v}{xs}a")
    return mc(tb + f"Why does the oxygen rise again after {xs[i]} km?", "Most of the waste has been broken down, and oxygen enters from the air", ["New sewage flows in", "The bacteria begin to make oxygen", "The water has become much warmer"], "When the waste is used up, the bacteria need less oxygen than the air and the plants supply.", key=f"sag{v}{xs}b")
trend1("v81_trend", 2, """
The area of a dead zone was compared with the nitrogen that a river had brought in spring. | nitrogen in spring | thousand tons | 60, 90, 120, 150, 180 | area of the dead zone in summer | thousand km² | 7, 11, 15, 19, 22 | The more nitrogen the river brings, the larger the dead zone | The more nitrogen the river brings, the smaller the dead zone ;; The area does not depend on the nitrogen ;; The dead zone is the largest at 60 thousand tons | Nitrogen feeds algae, and bacteria use up oxygen when the algae decay | Nitrogen takes the place of oxygen in the gills ;; Nitrogen makes the water colder ;; Fish use up the nitrogen | For this reason plans to save the sea begin on farms far from the coast.
The oxygen that water can hold was measured at different temperatures. | temperature | °C | 0, 10, 20, 30, 40 | dissolved oxygen | mg/L | 14.6, 11.3, 9.1, 7.5, 6.4 | The warmer the water, the less oxygen it can hold | The warmer the water, the more oxygen it can hold ;; The temperature has no effect ;; Water holds the most oxygen at 20 °C | Gases dissolve less well in warm water | Warm water has more fish ;; Warm water becomes ice ;; Oxygen turns into nitrogen in warm water | Thermal pollution is dangerous for this reason.
""")
comp1("v81_comp", 2, """
The table shows the sources of nitrogen in a bay. | +nitrogen | tons a year | -1 | farms : 800-1500 ; sewage plants : 300-600 ; air : 200-500 ; lawns : 100-250
The table shows the oxygen in several waters. | oxygen | mg/L | 1 | mountain stream : 9-12 ; lake : 7-9 ; river below a city : 4-6 ; bottom of a dead zone : 0.5-1.8
""")
labs1("v81_lab", 3, """
Four equal jars with pond water got 0, 1, 2, or 4 drops of liquid fertilizer. The green color of the water was measured after two weeks. | the amount of fertilizer | the green color of the water | the amount of light ;; the volume of water | the jar without fertilizer | the jar with 1 drop ;; the jar with 2 drops ;; the jar with 4 drops
""")
# ================= 8.2 bioaccumulation and toxicology =================
deck1("v82_deck", 2, """
What is bioaccumulation? | A substance collects in the body of one organism over its life | A substance becomes more dilute in the sea ;; An organism gets rid of all poisons ;; A population grows without limit | It happens with substances that are taken up faster than they are removed.
What is biomagnification? | The concentration of a substance grows from one trophic level to the next | Organisms become larger at higher trophic levels ;; The number of predators grows ;; A poison breaks down in the food chain | Top predators get the highest concentrations.
Which properties make a substance likely to biomagnify? | It is persistent and dissolves in fat | It breaks down in a day and dissolves in water ;; It is a gas that leaves the body at once ;; It is used up as energy | DDT and methylmercury are examples.
Why did eagles and pelicans become rare in the 1960s? | DDT made the shells of their eggs thin | DDT killed the fish that they ate ;; DDT made them lay too many eggs ;; DDT made their nests too heavy | After the ban of DDT their numbers grew again.
Why are pregnant women advised to eat little tuna and swordfish? | These large predators contain much mercury | They contain no protein ;; They contain too much oxygen ;; They are herbivores with many pesticides | Mercury harms the nervous system of the child.
How does most of the mercury from human activity get into the air? | From burning coal and from small-scale gold mining | From wind turbines ;; From forests ;; From the ozone layer | It falls into water, and bacteria turn it into methylmercury.
What are endocrine disruptors? | Substances that interfere with the hormones of animals | Substances that make bones harder ;; Hormones that plants need to grow ;; Bacteria in the intestine | They can cause fish of one sex to develop features of the other.
What does LD50 mean? | The dose that kills half of the test animals | The dose that kills all test animals ;; The dose without any effect ;; The time in which half of the poison breaks down | The smaller the LD50, the more poisonous the substance.
Substance A has an LD50 of 5 mg/kg, and substance B of 500 mg/kg. What is true? | A is more poisonous | B is more poisonous ;; Both are equally poisonous ;; Neither is poisonous | A hundred times less of A is enough for the same effect.
What does the threshold on a dose-response curve show? | The lowest dose with an effect that can be seen | The dose that kills half of the animals ;; The highest dose that was tested ;; The dose at the end of the curve | Below it no harm is found.
Persistent organic pollutants are found in the bodies of polar bears, although no factories are near. Why? | Air and ocean currents carry them, and the food chain concentrates them | Polar bears make them in the liver ;; They come from melting ice made of oil ;; Polar bears migrate to factories | They travel far because they break down slowly.
Two medicines are harmless alone, but together they damage the liver. What is this called? | Synergism | Mutualism ;; Biomagnification ;; Tolerance | The joint effect is greater than the sum of the single effects.
""")
facts1("v82_fact", 1, "toxic substances in food chains", """
+ Top predators often have the highest concentration of persistent pollutants.
+ DDT dissolves in fat.
+ Methylmercury harms the nervous system.
+ A low LD50 means a very poisonous substance.
+ Persistent pollutants break down slowly.
+ Endocrine disruptors can act at very low doses.
+ Bacteria in water can turn mercury into methylmercury.
+ PCBs are persistent organic pollutants.
- Substances that dissolve well in water biomagnify the most.
- Producers have the highest concentration of DDT in a food chain.
- A high LD50 means a very poisonous substance.
- DDT made the shells of bird eggs thicker.
- Mercury breaks down into harmless substances within a week.
- Biomagnification lowers the concentration at each trophic level.
- Plants are harmed by mercury more than all predators because they eat fish.
- Persistent pollutants stay only at the place where they were released.
""")
@tpl("v82_mag", 2)
def _(R):
    """Concentrations along a food chain that grow by a factor."""
    ch = R.choice([["water", "plankton", "small fish", "large fish", "osprey"], ["water", "algae", "shrimp", "trout", "eagle"], ["water", "plankton", "herring", "tuna", "shark"]]); a = R.choice([F(1, 1000), F(2, 1000), F(3, 1000), F(5, 1000)]); k = R.choice([5, 10, 4, 8]); v = [a * 10 / 100]; c = a
    pl = R.choice(["DDT", "mercury", "PCBs"]); cs = [c * k ** i for i in range(4)]; w = R.randrange(4)
    if not all(ok(x, 4) for x in cs): return None
    tb = f"The table shows the concentration of {pl} in a food chain.\n\n| | concentration, mg/kg |\n|---|---|\n" + "\n".join(f"| {x} | {n_(y)} |" for x, y in zip(ch[1:], cs)) + "\n\n"
    if w == 0: return an(R, tb + f"How many times as great is the concentration in the row “{ch[4]}” as in the row “{ch[1]}”?", k ** 3, [3 * k, k, k ** 2, k ** 4], f"$\\frac{{{n_(cs[3])}}}{{{n_(cs[0])}}} = {k ** 3}$.", " times")
    if w == 1: return an(R, tb + f"How many times does the concentration grow with each step of the chain?", k, [3 * k, k ** 2, F(k, 2), k + 3], f"$\\frac{{{n_(cs[1])}}}{{{n_(cs[0])}}} = {k}$, and the other steps give the same number.", " times")
    if w == 2: m = R.choice([2, 3, 4, 5, 10]); u = cs[3] * m; return an(R, tb + f"How many milligrams of {pl} are there in {'an' if ch[4][0] in 'aeo' else 'a'} {ch[4]} with a mass of {m} kg?" if ch[4] != "shark" else tb + f"How many milligrams of {pl} are there in {m} kg of shark meat?", u, [cs[3], cs[2] * m, cs[3] / m if ok(cs[3] / m, 3) else None, 10 * u], f"${n_(cs[3])} \\cdot {m} = {n_(u)}$ mg.", " mg") if ok(u, 3) else None
    return mc(tb + f"Why is the concentration the highest in the last row?", f"Each level eats much food, and {pl} stays in the body", [f"{up(ch[4])}s make {pl} themselves" if pl == "DDT" else f"The last animal drinks the most water", f"{up(pl)} breaks down faster in large animals", "The last animal is the closest to the source"], f"{up(pl)} dissolves in fat or binds to tissue and is hardly removed, so it is concentrated at each step.", key=f"{pl}{cs}{ch[4]}why")
@tpl("v82_ld", 2)
def _(R):
    l = R.choice([F(1, 2), 1, 2, 4, 5, 10, 20, 25, 50, 100, 150, 200, 300]); m = R.choice([F(1, 4), F(1, 5), F(1, 2), 2, 3, 4, 5, 10, 20, 40, 50, 60]); d = l * m; w = R.randrange(3); an_ = {F(1, 4): "rat", F(1, 5): "rat", F(1, 2): "pigeon"}.get(m, "dog" if 5 <= m < 50 else "rabbit" if m < 5 else "sheep")
    if w == 0: return an(R, f"The LD50 of a substance is {n_(l)} mg per kilogram of body mass. What dose would kill half of a group of animals with a mass of {n_(m)} kg each?", d, [F(l) / m, F(m) / l if ok(F(m) / l, 3) else None, l + m, 2 * d], f"${n_(l)} \\cdot {n_(m)} = {n_(d)}$ mg for each animal.", " mg") if ok(d, 3) else None
    if w == 1: k = R.choice([100, 1000]); s = F(l) / k; return an(R, f"The LD50 of a substance for rats is {n_(l)} mg/kg. To set a safe level for people, it is divided by {k}. What is the safe dose for a person with a mass of {R.choice([50]) if True else 0} kg?", s * 50, [l * 50, s, F(l) * 50 / (k * 10), s * 500], f"$\\frac{{{n_(l)}}}{{{k}}} \\cdot 50 = {n_(s * 50)}$ mg.", " mg") if ok(s * 50, 3) else None
    o = R.sample([F(1, 2), 2, 5, 12, 25, 60, 150, 300, 900], 4); lo = R.random() < .5; i = o.index(min(o) if lo else max(o)); return fixed("| substance | LD50, mg/kg |\n|---|---|\n" + "\n".join(f"| {x} | {n_(y)} |" for x, y in zip("KLMN", o)) + f"\n\nWhich substance is the {'most' if lo else 'least'} poisonous?", [f"Substance {x}" for x in "KLMN"], i, f"The {'smaller' if lo else 'larger'} the LD50, the {'less' if lo else 'more'} of the substance is needed to kill half of the animals.")
@tpl("v82_curve", 2)
def _(R):
    """A dose-response table: LD50 and threshold are read from it."""
    st = R.choice([1, 2, 5, 10, 20]); ds = [0, 1, 2, 4, 6, 8, 10]; ds = [x * st for x in ds]; i = R.choice([2, 3]); v = [0] * i; j = R.choice([4, 5]) if i == 3 else R.choice([3, 4]); below = sorted(R.sample(range(5, 45, 5), j - i)); v += below + [50]; r = 7 - len(v); v += sorted(R.sample(range(60, 96, 5), r)) if r else []
    if len(v) != 7: return None
    tb = f"Groups of test animals got different doses of a substance.\n\n| dose, mg/kg | " + " | ".join(map(str, ds)) + " |\n|" + "---|" * 8 + "\n| animals that died, % | " + " | ".join(map(str, v)) + " |\n\n"; w = R.randrange(2)
    if w == 0: return an(R, tb + "What is the LD50 of the substance?", ds[j], [ds[i], ds[6], 50 if ds[j] != 50 else 25, ds[j - 1]], f"At a dose of {ds[j]} mg/kg half of the animals died.", " mg/kg")
    return an(R, tb + "What is the lowest dose in the table that had an effect?", ds[i], [ds[1] if i != 1 else ds[2], ds[j] if j != i else ds[6], ds[6], ds[i - 1] or None], f"Up to {ds[i - 1]} mg/kg no animal died. At {ds[i]} mg/kg {v[i]}% died.", " mg/kg")
trend1("v82_trend", 2, """
Eggs of a bird of prey were studied in several regions. | DDE, a product of DDT, in the eggs | mg/kg | 0.5, 2, 5, 10, 20 | thickness of the shell | mm | 0.62, 0.58, 0.52, 0.46, 0.40 | The more DDE in the eggs, the thinner the shells | The more DDE in the eggs, the thicker the shells ;; The thickness does not depend on DDE ;; The shells are the thinnest at 2 mg/kg | The substance disturbs the supply of calcium for the shell | The substance adds calcium to the shell ;; The birds lay larger eggs ;; The birds sit on the eggs for a shorter time | Thin shells break under the weight of the parents.
Mercury was measured in fish of one species but of different ages. | age of the fish | years | 1, 3, 5, 8, 12 | mercury | mg/kg | 0.05, 0.14, 0.24, 0.38, 0.60 | The older the fish, the more mercury it contains per kilogram | The older the fish, the less mercury it contains per kilogram ;; The mercury does not depend on the age ;; The youngest fish contain the most mercury | Mercury is taken up with food and hardly leaves the body | Mercury is made in the bones of old fish ;; Young fish drink more water ;; Old fish stop eating | This is bioaccumulation in one organism.
""")
comp1("v82_comp", 2, """
The table shows mercury in different foods from the sea. | mercury | mg/kg | 2 | shark : 0.8-1.2 ; tuna : 0.3-0.6 ; cod : 0.08-0.15 ; salmon : 0.02-0.05 ; shrimp : 0.01-0.03
""")
# ================= 8.3 solid waste =================
sets1("v83_r", 1, """
reduce : buying products with less packaging ; printing on both sides of the paper ; repairing nothing because you bought less in the first place
reuse : filling a glass bottle again ; selling old clothes to another owner ; making a flower pot out of an old can
recycle : melting aluminum cans to make new cans ; making paper from old newspapers ; making a fleece jacket from plastic bottles
compost : turning food scraps into soil for the garden ; letting leaves decay in a heap
""".replace(" ; repairing nothing because you bought less in the first place", " ; drinking tap water without buying bottles"), "Which of these is an example of this step: {}?", "Which of these is **not** an example of this step: {}?", "Which step is this: {}?")
sets1("v83_part", 1, """
bottom liner of plastic and clay : keeping polluted water out of the groundwater ; the lowest layer of a modern landfill
leachate collection system : pipes that remove the liquid at the bottom of a landfill ; pumping dirty water to a treatment plant
methane recovery system : wells that collect gas from decaying waste ; fuel for a small power plant at a landfill
cap : a cover of clay and soil that keeps rain out ; the top layer with grass on a closed landfill
""", "Which of these describes this part of a landfill: {}?", "", "Which part of a landfill does this describe: {}?")
deck1("v83_deck", 2, """
What is leachate? | Water that has run through waste and taken up pollutants | Gas from decaying waste ;; Ash from an incinerator ;; Soil that covers a landfill | The liner and the pipes keep it away from the groundwater.
Why does food decay slowly in a landfill? | There is little oxygen and water | There are too many worms ;; The waste is stirred every day ;; The Sun shines on it all the time | Newspapers can still be read after decades.
Which gas forms when waste decays without oxygen? | Methane | Ozone ;; Oxygen ;; Helium | It can be collected and burned for electricity.
What is the main advantage of burning waste? | It makes the volume of waste much smaller and can give energy | It makes no pollutants ;; It costs nothing ;; It leaves nothing behind | The ash and the gases have to be treated, because they can contain heavy metals and dioxins.
Which of the three R's helps the environment the most? | Reduce | Recycle ;; Reuse ;; They are all equal in every case | What is not made needs no raw materials, no energy, and no landfill.
Why should old batteries and phones not be thrown into normal trash? | They contain heavy metals that can reach the groundwater | They take up most of the space ;; They decay into methane ;; They make compost too wet | Electronic waste also contains valuable metals.
What is a disadvantage of recycling? | Collecting and sorting cost energy and money | It fills landfills faster ;; It needs more ore ;; It makes new mines necessary | For aluminum the gain is very large, and for some plastics it is small.
What is composting? | The controlled decay of organic waste with oxygen | The burning of plastic ;; The melting of glass ;; The storage of nuclear waste | The product improves the soil.
Which law makes polluters pay for the cleanup of old sites with dangerous waste? | CERCLA, the Superfund act | The Clean Air Act ;; The Endangered Species Act ;; CITES | RCRA, another law, controls dangerous waste from its origin to its disposal.
What is the largest part of household waste in the United States by mass before recycling? | Paper and cardboard | Glass ;; Batteries ;; Clothes | Food and plastics are also large parts.
A town has to choose a place for a landfill. Which place is the best? | One with thick clay soil far from rivers and wells | A sandy place next to a river ;; A wetland ;; The top of an aquifer with gravel | Little water passes through clay, so the groundwater is protected.
What is illegal dumping often used for in the case of tires, and what follows? | Tires are left in heaps, and mosquitoes breed in the water inside | Tires turn into soil within a month, and crops grow better ;; Tires sink into the groundwater and clean it ;; Tires give off oxygen, and the air becomes cleaner | Such heaps can also burn for months.
""")
facts1("v83_fact", 1, "solid waste", """
+ Modern landfills have a liner at the bottom.
+ Composting turns organic waste into material for the soil.
+ Incineration reduces the volume of waste.
+ Recycling of aluminum saves much energy.
+ Landfills release methane.
+ Electronic waste can contain lead and mercury.
+ Reducing waste at the source is better than recycling it.
+ Ash from incinerators can be toxic.
- Waste in a landfill decays completely within a year.
- Burning waste leaves no ash.
- Leachate is clean enough to drink.
- Plastics are the best material for compost.
- Recycling uses more energy than making aluminum from ore.
- A landfill should be built on sand above an aquifer.
- People in rich countries make less waste than people in poor countries.
- Composting needs a place without any oxygen.
""")
@tpl("v83_share", 1)
def _(R):
    t = R.choice([40, 50, 80, 100, 120, 200, 250, 400, 500]); pr = R.choice([(25, 20, 15, 10, 30), (30, 20, 10, 15, 25), (35, 15, 15, 5, 30), (20, 30, 10, 15, 25), (40, 20, 15, 5, 20)]); nm = ["paper", "food", "plastic", "glass", "other"]; v = [F(t * p, 100) for p in pr]
    if any(x.denominator > 1 for x in v): return None
    w = R.randrange(3); i = R.randrange(4); tb = "The table shows the household waste of a town in a week.\n\n| | mass, tons |\n|---|---|\n" + "\n".join(f"| {a} | {int(b)} |" for a, b in zip(nm, v)) + "\n\n"
    if w == 0: return an(R, tb + f"What percent of the waste is {nm[i]}?", pr[i], [v[i] if v[i] != pr[i] else pr[i] + 5, 100 - pr[i], F(pr[i], 2), pr[(i + 1) % 4]], f"The total is {t} t. $\\frac{{{int(v[i])}}}{{{t}}} \\cdot 100\\% = {pr[i]}\\%$.", "%")
    if w == 1: k = R.choice([50, 60, 80, 90]); s = v[i] * k / 100; return an(R, tb + f"The town begins to {'compost' if i == 1 else 'recycle'} {k}% of the {nm[i]}. How many tons go to the landfill then?", t - s, [s, t - v[i], v[i] - s if v[i] != s * 2 else 2 * s, t], f"$\\frac{{{k}}}{{100}} \\cdot {int(v[i])} = {n_(s)}$ t less: ${t} - {n_(s)} = {n_(t - s)}$ t.", " t") if ok(t - s, 4) else None
    n = R.choice([5000, 10000, 20000, 40000, 50000]); q = F(t * 1000, n * 7); return an(R, tb + f"{n} people live in the town. How much waste does a person make in a week?", F(t * 1000, n), [F(t * 1000, n) * 7, F(n, t), F(t * 100, n), 2 * F(t * 1000, n)], f"{t} t = {t * 1000} kg: $\\frac{{{t * 1000}}}{{{n}}} = {n_(F(t * 1000, n))}$ kg.", " kg") if ok(F(t * 1000, n), 3) else None
@tpl("v83_life", 2)
def _(R):
    c = R.choice([2, 3, 4, 5, 6, 8, 10, 12]); u = R.choice([100, 150, 200, 250, 300, 400, 500]); t = F(c * 1000, u); w = R.randrange(3)
    if not ok(t, 3): return None
    if w == 0: return an(R, f"A landfill has room for {c} million tons of waste. A city brings {u} thousand tons a year. How long will it last?", t, [t * 10, t / 10, F(c * u, 100), 2 * t], f"$\\frac{{{c}\\,000}}{{{u}}} = {n_(t)}$ years.", " years")
    p = R.choice([20, 25, 40, 50, 60]); v = t * 100 / (100 - p)
    if w == 1: return an(R, f"A landfill has room for {c} million tons of waste. A city makes {u} thousand tons a year and recycles {p}% of it. How long will the landfill last?", v, [t, t * (100 - p) / 100, t * (100 + p) / 100, 2 * v], f"{100 - p}% of {u} thousand tons is ${n_(F(u * (100 - p), 100))}$ thousand tons a year: $\\frac{{{c}\\,000}}{{{n_(F(u * (100 - p), 100))}}} = {n_(v)}$ years.", " years") if ok(v, 3) else None
    n, k = R.choice([100, 200, 400, 500, 1000, 2000]), R.choice([1, F(3, 2), 2]); x = n * k * 365; return an(R, f"{n} thousand people live in a city, and each makes {n_(k)} kg of waste a day. How many tons of waste does the city make in a day?", n * k, [n * k * 1000, n * k / 10, F(n) / k if k != 1 else 2 * n, n * k * 7], f"${n}\\,000 \\cdot {n_(k)} = {n_(n * k * 1000)}$ kg, which is ${n_(n * k)}$ t.", " t")
trend1("v83_trend", 2, """
The table shows data of a town in which people began to pay for each bag of trash. | years after the start | - | 0, 1, 2, 4, 6 | trash to the landfill | kg per person | 480, 390, 350, 320, 310 | The trash fell, and it fell the most in the first year | The trash grew every year ;; The trash did not change ;; The trash fell the most in the last years | People recycled and composted more to save money | People moved to the landfill ;; The bags became heavier ;; The landfill closed in the first year | Prices can change what people do.
The gas from a landfill was measured after it had been closed. | years after closing | - | 1, 5, 10, 20, 40 | methane | m³ a day | 9000, 7200, 5400, 3000, 950 | The methane becomes less with time, but it still forms after 40 years | The methane grows with time ;; The methane stops after one year ;; The methane does not change | The organic waste is slowly used up by bacteria | The bacteria learn to use plastic ;; The cap makes new methane ;; The waste turns into oxygen | Landfills have to be watched for decades.
""")
comp1("v83_comp", 2, """
The table shows the waste that one person makes in a day in several countries. | waste | kg | 1 | country A : 2-2.6 ; country B : 1.3-1.8 ; country C : 0.7-1.1 ; country D : 0.3-0.6
The table shows the energy that is saved when a ton of material is recycled. | energy | GJ | 0 | aluminum : 180-210 ; plastic : 30-50 ; steel : 12-20 ; paper : 6-12 ; glass : 1-3
""")
# ================= 8.4 sewage treatment and pathogens =================
order1("v84_order", 1, """
the treatment of sewage | screens and grit tanks remove trash and sand ; primary treatment lets solids settle ; secondary treatment lets bacteria break down organic matter ; tertiary treatment removes nitrogen and phosphorus ; disinfection kills pathogens ; clean water flows into a river | Many plants leave out the tertiary treatment because it is expensive.
""")
sets1("v84_stage", 1, """
primary treatment : letting solids settle in large tanks ; physical removal of about half of the solids ; skimming grease off the surface
secondary treatment : bacteria that break down organic matter ; tanks into which air is pumped ; the biological step
tertiary treatment : removal of nitrates and phosphates ; the step that prevents eutrophication the best ; chemical or ecological filtering after the bacteria
disinfection : ultraviolet light that kills pathogens ; chlorine added before the water is released ; the last step against disease
""", "Which of these describes {}?", "Which of these does **not** describe {}?", "Which step does this describe: {}?")
sets1("v84_path", 1, """
diseases spread by polluted water : cholera ; dysentery ; typhoid fever
diseases spread by mosquitoes : malaria ; West Nile fever ; Zika
diseases spread mainly through the air from person to person : tuberculosis ; influenza ; COVID-19
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "To which group does this belong: {}?")
deck1("v84_deck", 2, """
Why is air pumped into the tanks of the secondary treatment? | Bacteria need oxygen to break down the organic matter | Air makes the solids sink ;; Air kills the bacteria ;; Air removes the phosphorus | They turn organic matter into carbon dioxide, water, and sludge.
What happens if only primary and secondary treatment are used? | Nitrogen and phosphorus can still cause blooms of algae | All the trash stays in the water ;; The water is too clean for fish ;; The water has no nutrients | Tertiary treatment removes them.
What is a disadvantage of chlorine for disinfection? | It can form harmful substances in the water | It adds pathogens ;; It removes too little color ;; It makes the water acidic like vinegar in every case | Ultraviolet light and ozone are other methods.
Heavy rain overloads the sewers of an old city. What can happen? | Untreated sewage flows into the river | The sewage becomes cleaner ;; The treatment plant makes more energy ;; The groundwater disappears | In old cities rain water and sewage run through the same pipes.
What can be done with the sludge of a treatment plant? | It can be dried and used as fertilizer if it contains no poisons | It is always drunk by cattle ;; It is poured into lakes to feed fish ;; It turns into clean water | It can also give biogas.
Coliform bacteria are found in a lake. What does this show? | The water is polluted with feces, so pathogens may be present | The water is safe to drink ;; The lake is too salty ;; The water contains heavy metals | Coliform bacteria live in the intestines of people and animals. They are an indicator.
Why does cholera spread after floods and earthquakes? | Sewage gets into the drinking water | Mosquitoes carry it from the sea ;; Cold air carries it ;; It comes out of cracks in the rock | Clean water and sanitation stop it.
How does a warmer climate affect malaria? | The mosquitoes can live in new areas | The mosquitoes die out everywhere ;; People become immune to it at once ;; The disease begins to spread through water | Areas at higher latitudes and altitudes get a new risk.
Which simple measure protects a village from malaria? | Nets over the beds and removal of standing water | Boiling the drinking water only ;; Washing hands only ;; Chlorine in the river | The disease is spread by mosquito bites.
Houses in the country without sewers use septic tanks. What is a risk? | A leaking tank can pollute wells nearby | The tank makes the soil too dry ;; The tank removes the groundwater ;; The tank makes ozone | Nitrate and bacteria can get into the groundwater.
A wetland is built behind a small treatment plant. Why? | Its plants and microbes remove nutrients | It adds organic waste ;; It makes the water saltier ;; It heats the water | It is a cheap form of tertiary treatment and a habitat as well.
""")
facts1("v84_fact", 1, "sewage and disease", """
+ Secondary treatment is a biological process.
+ Primary treatment removes solids by settling.
+ Tertiary treatment removes nutrients.
+ Ultraviolet light can kill pathogens in water.
+ Cholera is spread by polluted water.
+ Malaria is spread by mosquitoes.
+ Coliform bacteria are a sign of pollution with feces.
+ Lack of sanitation makes the spread of disease easier.
- Secondary treatment works best without any bacteria.
- Primary treatment removes all the phosphorus.
- Cholera is spread by mosquitoes.
- Sludge forms only in rivers without treatment plants.
- Chlorine is used to feed the bacteria in the last step.
- Sewage needs no treatment if it is clear.
- Tertiary treatment is the cheapest step and is used everywhere.
- Malaria is caused by drinking polluted water.
""")
@tpl("v84_rem", 2)
def _(R):
    c = R.choice([100, 200, 250, 300, 400, 500]); p, s = R.choice([20, 25, 30, 40]), R.choice([80, 85, 90]); a = F(c * (100 - p), 100); b = a * (100 - s) / 100; w = R.randrange(3)
    if not ok(b, 3): return None
    T_ = f"Sewage contains {c} mg/L of organic matter. Primary treatment removes {p}% of it, and secondary treatment removes {s}% of the rest."
    if w == 0: return an(R, f"{T_} How much is left?", b, [F(c * (100 - s), 100), a, F(c * max(100 - p - s, 0), 100) or None, c - b], f"After the first step: ${c} \\cdot {n_(F(100 - p, 100))} = {n_(a)}$ mg/L. After the second: ${n_(a)} \\cdot {n_(F(100 - s, 100))} = {n_(b)}$ mg/L.", " mg/L")
    q = 100 * (c - b) / c
    if w == 1: return an(R, f"{T_} What percent is removed in all?", q, [s, 100 - q, F(p + s, 2), F(p * s, 100)], f"${n_(a)}$ mg/L are left after the first step and ${n_(b)}$ mg/L after the second. $\\frac{{{c} - {n_(b)}}}{{{c}}} \\cdot 100\\% = {n_(q)}\\%$.", "%") if ok(q, 3) else None
    f = R.choice([1000, 2000, 5000, 10000, 20000]); m = b * f / 1000; return an(R, f"{T_} The plant treats {f} m³ of sewage a day. How many kilograms of organic matter reach the river in a day? (1 mg/L = 1 g/m³)", m, [1000 * m, m / 10, a * f / 1000, c * F(f, 1000)], f"${n_(b)}$ mg/L are left. ${n_(b)} \\cdot {f} = {n_(b * f)}$ g, which is ${n_(m)}$ kg.", " kg") if ok(m, 3) else None
@tpl("v84_size", 1)
def _(R):
    n = R.choice([1000, 2000, 5000, 10000, 20000, 50000, 100000]); q = R.choice([100, 150, 200, 250, 300, 400]); v = F(n * q, 1000); w = R.randrange(3)
    if w == 0: return an(R, f"{n} people live in a town, and each uses {q} L of water a day. How many cubic meters of sewage come to the treatment plant in a day? (1 m³ = 1000 L)", v, [1000 * v, 10 * v, v / 10, 2 * v], f"${n} \\cdot {q} = {n_(n * q)}$ L, which is ${n_(v)}$ m³.", " m³")
    t = R.choice([2, 4, 6, 8, 12]); x = v * t / 24
    if w == 1: return an(R, f"A treatment plant gets {n_(v)} m³ of sewage a day. The sewage has to stay in the tank for {t} hours. What volume must the tank have?", x, [v * t, v, v * 24 / t if v * 24 / t != v else 2 * v, x / 2], f"In an hour $\\frac{{{n_(v)}}}{{24}}$ m³ come in. In {t} hours it is $\\frac{{{n_(v)} \\cdot {t}}}{{24}} = {n_(x)}$ m³.", " m³") if ok(x, 3) else None
    c = R.choice([20, 40, 50, 100]); r = R.choice([2, 4, 5, 10]); return an(R, f"A sample of lake water had {c * r} bacteria in 100 mL. After disinfection {c} are left. What percent was killed?", 100 - F(100, r), [F(100, r), F(100, 2 * r), 100 - F(100, 2 * r), r * 10 - 5], f"$\\frac{{{c * r} - {c}}}{{{c * r}}} \\cdot 100\\% = {n_(100 - F(100, r))}\\%$.", "%")
trend1("v84_trend", 2, """
The number of bacteria was counted in sewage that had been lit with ultraviolet light. | time in the light | s | 0, 5, 10, 20, 40 | bacteria in 100 mL | - | 100000, 21000, 4500, 200, 2 | The longer the light acts, the fewer bacteria survive | The longer the light acts, the more bacteria grow ;; The light has no effect ;; All bacteria die within 5 s | Ultraviolet light damages the DNA of the bacteria | The light makes the water boil ;; The light feeds the bacteria ;; The light adds chlorine | No harmful substances are left in the water.
The table shows data of five countries. | people with clean water | % | 40, 55, 70, 85, 99 | deaths of children from diarrhea | per 100,000 | 190, 130, 75, 30, 2 | The more people have clean water, the fewer children die of diarrhea | The more people have clean water, the more children die of diarrhea ;; Clean water has no connection with the deaths ;; The fewest children die where 40% have clean water | Pathogens from sewage are spread by drinking water | Clean water contains more bacteria ;; Diarrhea is spread by mosquitoes only ;; Children in these countries drink only milk | Sanitation is one of the cheapest ways to save lives.
""")
comp1("v84_comp", 2, """
The table shows phosphorus in water during treatment. | phosphorus | mg/L | 1 | raw sewage : 8-12 ; after primary treatment : 6-8 ; after secondary treatment : 4-6 ; after tertiary treatment : 0.2-0.9
The table shows the coliform bacteria at several beaches. | bacteria | per 100 mL | 0 | beach A : 10-30 ; beach B : 50-90 ; beach C : 150-240 ; beach D : 400-900
""")
# ================= 9.1 ozone layer =================
order1("v91_order", 1, """
the destruction of ozone | a chlorofluorocarbon rises into the stratosphere ; ultraviolet light splits off a chlorine atom ; the chlorine atom takes an oxygen atom from ozone ; chlorine monoxide and oxygen gas form ; chlorine monoxide meets a free oxygen atom ; the chlorine atom is free again | One chlorine atom can destroy many thousands of ozone molecules.
""")
sets1("v91_where", 1, """
ozone in the stratosphere : a shield against ultraviolet light ; the gas that is destroyed by chlorine atoms ; useful ozone
ozone near the ground : a part of photochemical smog ; a gas that harms the lungs ; a pollutant made from the exhaust of cars
""", "Which of these describes {}?", "Which of these does **not** describe {}?", "")
deck1("v91_deck", 2, """
What is the main role of the ozone layer? | It absorbs most of the harmful ultraviolet light | It keeps the warmth of the Earth like a blanket ;; It makes oxygen for breathing ;; It stops meteors | Without it life on land would hardly be possible.
Which substances were the main cause of the loss of ozone? | Chlorofluorocarbons | Carbon dioxide and methane ;; Sulfur dioxide and ash ;; Water vapor and nitrogen | They were used in refrigerators, air conditioners, and spray cans.
Why can a single chlorine atom destroy thousands of ozone molecules? | It is a catalyst and is not used up | It grows with each reaction ;; It turns into ozone itself ;; It moves at the speed of light | It is set free again at the end of each cycle.
What was decided in the Montreal Protocol of 1987? | To phase out substances that destroy ozone | To limit carbon dioxide from cars ;; To protect whales ;; To stop trade in ivory | It is seen as the most successful environmental treaty.
Why does the ozone layer recover only slowly although chlorofluorocarbons are banned? | They stay in the atmosphere for many decades | They are made by plants ;; Ozone is heavier than air ;; The Sun gives no more ultraviolet light | A full recovery over Antarctica is expected only after the middle of the century.
Why is the loss of ozone the greatest over Antarctica in spring? | Ice clouds of the cold winter set chlorine free, and sunlight then starts the reactions | Penguins release chlorine ;; The most refrigerators are used there ;; There is no sunlight in spring | The very cold stratosphere of the winter is needed for these clouds.
Which harm is caused by more ultraviolet light at the surface? | More skin cancer and cataracts | More rain ;; A rise of the sea level ;; More earthquakes | Plants and plankton are harmed too.
Hydrofluorocarbons took the place of chlorofluorocarbons. What is their disadvantage? | They are strong greenhouse gases | They destroy ozone faster ;; They are poisonous in water ;; They cost nothing | They contain no chlorine. An agreement of 2016 reduces their use as well.
How is the hole in the ozone layer connected with the greenhouse effect? | They are two different problems with different main causes | The hole lets in the heat that causes all global warming ;; Carbon dioxide makes the hole ;; They are two names for one problem | Some gases, such as chlorofluorocarbons, play a role in both.
Which form of ultraviolet light is absorbed completely by the ozone layer? | UV-C | UV-A ;; Visible light ;; Infrared light | UV-B is absorbed in large part, and most of UV-A reaches the ground.
How does ozone form in the stratosphere? | Ultraviolet light splits oxygen molecules, and the atoms join with other oxygen molecules | Plants release it at night ;; Lightning carries it up from cars ;; Chlorine joins with water | In nature ozone is made and destroyed at about the same rate.
""")
facts1("v91_fact", 1, "the ozone layer", """
+ The ozone layer lies in the stratosphere.
+ Chlorofluorocarbons contain chlorine, fluorine, and carbon.
+ The Montreal Protocol limited the production of chlorofluorocarbons.
+ Ultraviolet light can damage DNA.
+ Chlorine acts as a catalyst in the destruction of ozone.
+ Less ozone in the stratosphere means more UV-B at the ground.
+ The ozone hole over Antarctica is the largest in the spring of the Southern Hemisphere.
+ Hydrofluorocarbons do not destroy the ozone layer but warm the climate.
- The ozone layer is destroyed by carbon dioxide from cars.
- Chlorofluorocarbons break down within a few days.
- The ozone hole is the main cause of global warming.
- Ozone molecules consist of two oxygen atoms.
- The ozone layer absorbs all visible light.
- Each chlorine atom destroys only one ozone molecule.
- The Montreal Protocol deals with endangered species.
- The loss of ozone lowers the risk of skin cancer.
""")
@tpl("v91_du", 1)
def _(R):
    a = R.choice([200, 220, 240, 250, 280, 300, 320, 350, 400]); p = R.choice([10, 20, 25, 30, 40, 50, 60]); b = F(a * (100 - p), 100); w = R.randrange(3)
    if b.denominator > 1: return None
    pl = R.choice(["over Antarctica", "over a research station in Chile", "over the south of Australia", "over a polar station"])
    if w == 0: return an(R, f"The ozone {pl} fell from {a} to {int(b)} Dobson units. By what percent did it fall?", p, [F(100 * (a - b), b), 100 - p, a - b, F(p, 2)], f"$\\frac{{{a} - {int(b)}}}{{{a}}} \\cdot 100\\% = {p}\\%$.", "%")
    if w == 1: return an(R, f"The ozone {pl} was {a} Dobson units and fell by {p}%. What is it now?", b, [F(a * p, 100) if p != 50 else F(a, 4), a - p if a - p != b else None, a + F(a * p, 100), b / 2], f"${a} \\cdot {n_(F(100 - p, 100))} = {int(b)}$ Dobson units.", " Dobson units")
    return an(R, f"100 Dobson units are a layer of 1 mm of pure ozone at the ground. How thick is the layer for {a} Dobson units?", F(a, 100), [a, F(a, 10), F(a, 1000), F(a, 50)], f"$\\frac{{{a}}}{{100}} = {n_(F(a, 100))}$ mm.", " mm")
@tpl("v91_uv", 2)
def _(R):
    k = R.choice([1, F(3, 2), 2]); p = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20]); w = R.randrange(3); q = k * p; n = R.choice([200, 400, 500, 800, 1000, 2000, 5000])
    if w == 0: return an(R, f"A loss of 1% of the ozone raises the UV-B light at the ground by about {n_(k) if k != 1 else '1'}%. The ozone falls by {p}%. By how many percent does the UV-B light rise?", q, [p if k != 1 else 2 * p, F(p) / k if k != 1 else F(p, 2), p + k, q / 10], f"${p} \\cdot {n_(k)} = {n_(q)}\\%$.", "%") if ok(q, 3) else None
    m = F(n * p, 100)
    if w == 1: return an(R, f"A region has {n} new cases of skin cancer a year. More ultraviolet light raises the number by {p}%. How many cases are there then?", n + m, [m, n + p, n - m, n + 2 * m], f"${n} \\cdot {n_(F(100 + p, 100))} = {n_(n + m)}$.") if m.denominator == 1 else None
    c = R.choice([2, 4, 5, 10]) * 1000; h = R.choice([5, 10, 20, 50]); return an(R, f"One chlorine atom destroys about {c} ozone molecules a day in a certain region. How many does it destroy in {h} days?", c * h, [c, F(c, h), c + h, c * h * 10], f"${c} \\cdot {h} = {c * h}$. The atom is a catalyst, so it is not used up.")
trend1("v91_trend", 2, """
The ozone over a station in Antarctica was measured each October. | year | - | 1972, 1980, 1985, 1990, 1994 | ozone | Dobson units | 285, 225, 185, 165, 125 | The ozone fell from the 1970s to the 1990s | The ozone rose during this time ;; The ozone did not change ;; The ozone was the lowest in 1972 | Chlorine from chlorofluorocarbons destroyed the ozone | The Sun stopped giving ultraviolet light ;; Carbon dioxide took the place of the ozone ;; The ice took up the ozone | Since about 2000 the values have slowly improved.
The chlorine in the stratosphere is shown for some years before and after the ban. The data are rounded. | year | - | 1980, 1990, 2000, 2010, 2020 | chlorine from human-made gases | ppb | 1.9, 3.1, 3.6, 3.4, 3.2 | The chlorine rose until about 2000 and then began to fall slowly | The chlorine fell during the whole time ;; The chlorine rose during the whole time ;; The chlorine disappeared right after the ban | The gases were banned, but they stay in the air for decades | New refrigerators release pure chlorine ;; Plants make more chlorine each year ;; The ban began only in 2020 | That is why the ozone layer needs many decades to recover.
""")
comp1("v91_comp", 1, """
The table shows the lifetime of some gases in the atmosphere. | lifetime | years | 0 | CFC-12 : 95-105 ; CFC-11 : 48-56 ; HCFC-22 : 11-13 ; methyl bromide : 1-2
The table shows how the use of chlorofluorocarbons was divided in a country before the ban. | +use | thousand tons | 0 | cooling : 40-80 ; spray cans : 50-90 ; foams : 30-60 ; cleaning : 10-30
""")
# ================= 9.2 climate change =================
sets1("v92_gas", 1, """
carbon dioxide : the greenhouse gas that is used as the unit for global warming potential ; released by burning fossil fuels ; taken up by growing forests
methane : released by cattle and rice fields ; the main part of natural gas ; formed in landfills and wetlands without oxygen
nitrous oxide : released from soil with much nitrogen fertilizer ; a gas about 270 times as strong as carbon dioxide over 100 years
water vapor : the most common greenhouse gas ; a gas whose amount depends on the temperature of the air
""", "Which of these describes {}?", "Which of these does **not** describe {}?", "Which gas does this describe: {}?")
sets1("v92_fb", 1, """
positive feedback, which makes the warming stronger : ice melts, and dark water absorbs more light ; frozen ground thaws and releases methane ; warm air holds more water vapor, which is a greenhouse gas
negative feedback, which makes the warming weaker : plants grow faster with more carbon dioxide and take up more of it ; a warmer surface gives off more heat to space
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Of what is this an example: {}?")
order1("v92_order", 1, """
the greenhouse effect | sunlight reaches the surface of the Earth ; the surface warms up ; it gives off infrared radiation ; greenhouse gases absorb this radiation ; a part of the heat is sent back to the surface | Without this effect the average temperature would be about −18 °C.
the ice-albedo feedback | the air gets warmer ; sea ice melts ; dark water takes the place of bright ice ; more sunlight is absorbed ; the water and the air get even warmer | This is one reason why the Arctic warms faster than the rest of the Earth.
""")
deck1("v92_deck", 2, """
What do greenhouse gases do? | They absorb infrared radiation from the surface and send a part of it back | They reflect all sunlight to space ;; They make a hole in the ozone layer ;; They absorb visible light only | In this way the lower atmosphere stays warm.
Which two processes raise the sea level in a warmer climate? | Melting of ice on land and expansion of warm water | Melting of sea ice and evaporation ;; More rain and less wind ;; Cooling of the sea and growth of glaciers | Floating sea ice has already pushed its own mass of water aside, so its melting hardly changes the level.
What does global warming potential compare? | How much heat a gas traps compared with the same mass of carbon dioxide | How hot a gas burns ;; How long a country needs to warm up ;; How much ozone a gas destroys | Carbon dioxide has the value 1.
Why does carbon dioxide have the greatest effect on climate although methane is stronger per kilogram? | Far more carbon dioxide is released, and it stays for a long time | Carbon dioxide has a higher global warming potential ;; Methane does not absorb heat ;; Methane is released only by volcanoes | Methane stays for about 12 years.
How do scientists know the carbon dioxide of the air 500,000 years ago? | From air bubbles in ice cores | From old books ;; From measurements with balloons ;; From the salt of the sea | The ice also gives information about temperature.
The carbon dioxide measured in Hawaii falls every summer and rises every winter. Why? | Plants of the Northern Hemisphere take it up in the growing season | Volcanoes rest in summer ;; People burn no fuel in summer ;; The sea freezes in winter | There is more land with plants in the north than in the south.
Frozen ground in the Arctic thaws. Why does this worry scientists? | Dead plants in it decay and release methane and carbon dioxide | The ground takes up all the methane ;; The ground turns into ice again faster ;; The ground reflects more light | This is a positive feedback.
How does a warmer climate change the ranges of many species? | They move toward the poles and up the mountains | They move toward the equator ;; They move to deserts ;; They do not change | Species on mountain tops cannot move farther.
Which measure is an example of adaptation to climate change and not of slowing it down? | Building a wall against higher floods | Using wind power ;; Planting forests ;; Insulating houses | Adaptation deals with the effects, and mitigation with the causes.
Which human activity adds the most carbon dioxide to the air? | Burning of fossil fuels | Breathing ;; Making salt from sea water ;; Use of wind turbines | Cutting down forests and making cement come next.
Why does water vapor not count as the cause of the present warming although it is the most common greenhouse gas? | Its amount follows the temperature and falls out as rain within days | It does not absorb infrared radiation ;; It is found only in the stratosphere ;; People cannot make water | It makes the warming stronger as a feedback.
What did the Kyoto Protocol and the Paris Agreement deal with? | Limiting emissions of greenhouse gases | Trade with endangered species ;; Whaling ;; The ozone layer | The Montreal Protocol deals with the ozone layer.
""")
facts1("v92_fact", 1, "climate change", """
+ Burning of fossil fuels adds carbon dioxide to the atmosphere.
+ Methane is a stronger greenhouse gas than carbon dioxide per kilogram.
+ Warm sea water takes up more space than cold sea water.
+ The Arctic warms faster than the tropics.
+ The natural greenhouse effect makes the Earth warm enough for life.
+ Cutting down forests adds to the carbon dioxide in the air.
+ Melting glaciers on land raise the sea level.
+ Air bubbles in ice show the composition of the air in the past.
- Nitrogen is the most important greenhouse gas.
- Greenhouse gases absorb ultraviolet light only.
- Melting of floating sea ice is the main cause of the rise of the sea level.
- The greenhouse effect did not exist before the year 1800.
- Snow has a lower albedo than the open ocean.
- Carbon dioxide leaves the atmosphere within a week.
- Carbon dioxide is released when a forest grows.
- A warmer climate makes glaciers on land grow everywhere.
""")
@tpl("v92_gwp", 2)
def _(R):
    g, p = R.choice([("methane", 28), ("nitrous oxide", 273), ("methane", 28), ("HFC-134a", 1500), ("sulfur hexafluoride", 25000)]); m = R.choice([2, 3, 4, 5, 8, 10, 20, 50, 100]); w = R.randrange(3); e = m * p; T_ = f"{up(g) if g[0] != 'H' else g} has a global warming potential of about {p} over 100 years."
    if w == 0: return an(R, f"{T_} To how many tons of carbon dioxide are {m} tons of it equal?", e, [F(p, m) if ok(F(p, m), 3) else None, p, p + m, 10 * e], f"${m} \\cdot {p} = {e}$ t.", " t")
    if w == 1: return an(R, f"{T_} A company releases an amount that is equal to {e} tons of carbon dioxide. How many tons of the gas is this?", m, [e * p, e - p, 10 * m, F(m, 2)], f"$\\frac{{{e}}}{{{p}}} = {m}$ t.", " t")
    c = R.choice([100, 200, 400, 500, 1000]); return an(R, f"{T_} A farm releases {c} tons of carbon dioxide and {m} tons of {g} a year. What is the total in tons of carbon dioxide?" if g in ("methane", "nitrous oxide") else f"{T_} A factory releases {c} tons of carbon dioxide and {m} tons of this gas a year. What is the total in tons of carbon dioxide?", c + e, [c + m, e, (c + m) * p, c + p], f"${c} + {m} \\cdot {p} = {c + e}$ t.", " t")
@tpl("v92_carb", 2)
def _(R):
    w = R.randrange(4)
    if w == 0: a, b = R.choice([(315, 378), (320, 400), (350, 420), (280, 420), (280, 350), (300, 360), (375, 420), (250, 300), (280, 406), (320, 416)]); q = F(100 * (b - a), a); return an(R, f"The carbon dioxide in the air rose from {a} to {b} ppm. By what percent did it rise?", q, [F(100 * (b - a), b), b - a, 2 * q, q / 2], f"$\\frac{{{b} - {a}}}{{{a}}} \\cdot 100\\% = {n_(q)}\\%$.", "%") if ok(q, 3) else None
    if w == 1: a = R.choice([380, 390, 400, 410, 420, 425]); r = R.choice([F(3, 2), 2, F(5, 2), 3]); t = R.choice([4, 8, 10, 12, 20, 24, 30, 40]); v = a + r * t; return an(R, f"The air contains {a} ppm of carbon dioxide, and the value rises by {n_(r)} ppm a year. What will it be in {t} years?", v, [a + t, r * t, a - r * t, a + 2 * r * t], f"${a} + {n_(r)} \\cdot {t} = {n_(v)}$ ppm.", " ppm") if ok(v, 3) else None
    if w == 2: k = R.choice([5, 8, 10, 12, 15, 20, 40]); g = R.choice([F(23, 10), F(12, 5), F(5, 2)]); u = R.choice([1000, 1200, 1500, 2000]); return an(R, f"A car needs {k // 1} L of gasoline for 100 km. 1 L gives {n_(g)} kg of carbon dioxide. How much is released on {u * 10} km?", F(u * 10 * k, 100) * g, [F(u * 10 * k, 100), F(u * k, 100) * g, F(u * 100 * k, 100) * g, F(u * 10 * k, 200) * g], f"$\\frac{{{u * 10}}}{{100}} \\cdot {k} = {n_(F(u * 10 * k, 100))}$ L, and ${n_(F(u * 10 * k, 100))} \\cdot {n_(g)} = {n_(F(u * 10 * k, 100) * g)}$ kg.", " kg") if k <= 15 and ok(F(u * 10 * k, 100) * g, 3) else None
    e = R.choice([2, 4, 5, 6, 8, 10, 12]); h = R.choice([5, 10, 20, 25]); return an(R, f"A hectare of young forest takes up {h} tons of carbon dioxide a year. A family releases {e} tons a year. How many such families does a forest of {100} hectares make up for?", F(100 * h, e), [F(h, e) if ok(F(h, e), 3) else None, 100 * h, F(100 * e, h), F(50 * h, e)], f"$\\frac{{100 \\cdot {h}}}{{{e}}} = {n_(F(100 * h, e))}$.") if F(100 * h, e).denominator == 1 else None
@tpl("v92_sea", 2)
def _(R):
    r = R.choice([2, 3, F(7, 2), 4, 5, 6]); t = R.choice([10, 20, 25, 30, 40, 50, 75, 80, 100]); mm = r * t; w = R.randrange(3)
    if w == 0: return an(R, f"The sea level rises by {n_(r)} mm a year. By how many centimeters does it rise in {t} years?", F(mm, 10), [mm, F(mm, 100), F(mm, 5), t], f"${n_(r)} \\cdot {t} = {n_(mm)}$ mm, which is ${n_(F(mm, 10))}$ cm.", " cm") if ok(F(mm, 10), 3) else None
    if w == 1: return an(R, f"The sea level at a coast rose by {n_(F(mm, 10))} cm in {t} years. What is the average rate?", r, [10 * F(r), F(r, 1) / 10, 2 * F(r), F(t, 1) / r if ok(F(t, 1) / r, 3) else None], f"{n_(F(mm, 10))} cm = {n_(mm)} mm: $\\frac{{{n_(mm)}}}{{{t}}} = {n_(r)}$ mm a year.", " mm a year") if ok(F(mm, 10), 3) else None
    s = R.choice([F(1, 2), 1, 2]); h = R.choice([10, 20, 30, 40, 50, 60]); d = F(h, 1) / s; return an(R, f"A flat beach rises by {n_(s)} cm for every meter away from the water. The sea level rises by {h} cm. How many meters of the beach are flooded?", d, [h * s if s != 1 else 2 * h, F(h, 100), d / 10, 2 * d if s != 1 else h * 3], f"$\\frac{{{h}}}{{{n_(s)}}} = {n_(d)}$ m.", " m")
trend1("v92_trend", 2, """
!Carbon dioxide in the air over Hawaii, yearly averages, rounded. | year | - | 1960, 1980, 2000, 2010, 2020 | carbon dioxide | ppm | 317, 339, 370, 390, 414 | The carbon dioxide rises, and it rises faster and faster | The carbon dioxide falls ;; The carbon dioxide rises more slowly with time ;; The carbon dioxide does not change | More and more fossil fuel has been burned | The volcanoes of Hawaii become stronger each year ;; The forests of the Earth have doubled ;; The ozone layer lets carbon dioxide in | From 1960 to 1980 it rose by 22 ppm, and from 2000 to 2020 by 44 ppm.
Ice cores were studied for different times before today. | carbon dioxide in the bubbles | ppm | 185, 200, 230, 260, 280 | temperature compared with today | °C | -8, -6.5, -4, -1.5, 0 | Warm times had more carbon dioxide in the air | Warm times had less carbon dioxide in the air ;; There is no connection ;; The coldest time had the most carbon dioxide | Carbon dioxide and temperature influence each other through the greenhouse effect and the oceans | Ice makes carbon dioxide when it gets warm ;; People burned more coal in warm times ;; Bubbles form only in summer | Warm oceans release carbon dioxide, and this gas makes the air even warmer.
""")
comp1("v92_comp", 2, """
The table shows the emissions of greenhouse gases in a country, counted as carbon dioxide. | +emissions | million tons | 0 | transport : 120-200 ; electricity : 100-180 ; industry : 80-140 ; farming : 40-70 ; homes : 40-80
The table shows the emissions for one kilogram of food. | emissions | kg of carbon dioxide | 0 | beef : 50-90 ; cheese : 18-24 ; chicken : 6-10 ; rice : 3-5 ; potatoes : 1-2
""")
# ================= 9.3 ocean acidification and warming =================
order1("v93_order", 1, """
how carbon dioxide harms mussels | carbon dioxide from the air dissolves in sea water ; carbonic acid forms ; hydrogen ions are set free ; they bind carbonate ions ; less carbonate is left for shells ; mussels and corals build their shells more slowly | The more carbon dioxide in the air, the lower the pH of the sea.
coral bleaching | the sea stays too warm for weeks ; the corals push out their algae ; the white skeleton shows through the tissue ; the corals get too little food ; they die if the heat lasts | Corals can recover if the water cools soon.
""")
deck1("v93_deck", 2, """
Why does the pH of the ocean fall? | The ocean takes up carbon dioxide, which forms carbonic acid | The ocean gets warmer and loses its salt ;; Acid rain falls mainly on the ocean ;; Fish release acid | About a quarter to a third of the carbon dioxide from human activity ends up in the ocean.
Which organisms are harmed the most directly by ocean acidification? | Those that build shells or skeletons of calcium carbonate | Those that live on land ;; Sharks without bones ;; Plants in deserts | Corals, mussels, and some plankton belong to them.
The pH of the sea falls from 8.2 to 8.1. Is the sea acidic now? | No, it is still slightly basic, but it has become more acidic than before | Yes, every fall makes water an acid ;; Yes, because 8.1 is below 8.2 ;; No, it has become more basic | The neutral value is 7.
Why does the fall of pH by only 0.1 matter? | The scale is logarithmic, so it means about 26% more hydrogen ions | It means ten times as many hydrogen ions ;; It cannot be measured ;; It means that the sea is 1% warmer | One whole unit means a factor of 10.
What do corals give to the algae in their tissue, and what do they get? | Shelter and carbon dioxide, for sugars made by photosynthesis | Light, for salt ;; Oxygen, for carbon dioxide at noon ;; Nothing, because the algae are parasites | This is mutualism.
What is coral bleaching? | Corals lose their algae under stress and turn white | Corals are covered with snow ;; Corals are cleaned by fish ;; Corals grow a second skeleton | Water that is too warm is the most frequent cause.
Why are coral reefs so important? | They are a habitat for about a quarter of all sea species | They take all the salt out of the sea ;; They make most of the oxygen of the Earth ;; They cause storms | They protect the coast from waves as well.
What slows down ocean acidification the most directly? | Releasing less carbon dioxide | Banning plastic bags ;; Repairing the ozone layer ;; Adding fertilizer to the sea | The cause is the carbon dioxide in the air.
The sea gets warmer. Which effect does this have on its oxygen? | It holds less oxygen | It holds more oxygen ;; The oxygen turns into ozone ;; There is no effect | Gases dissolve less well in warm water.
How does a warmer ocean change the range of fish such as cod? | They move to cooler water toward the poles | They move to the equator ;; They move to rivers in the tropics ;; They stay, because fish do not feel temperature | Fisheries have to follow them.
An aquarium gets more carbon dioxide than usual for a year. What is the likely result for the young mussels in it? | Thinner shells and slower growth | Thicker shells and faster growth ;; More eggs in each season ;; No change, because mussels do not breathe | There is less carbonate for the shells.
""")
facts1("v93_fact", 1, "changes in the ocean", """
+ The ocean takes up a large part of the carbon dioxide released by people.
+ Carbonic acid lowers the pH of sea water.
+ Corals live together with algae.
+ A warm sea can cause coral bleaching.
+ Shells of mussels consist of calcium carbonate.
+ A lower pH means more hydrogen ions.
+ The ocean has taken up most of the additional heat of global warming.
+ Sea water is slightly basic.
- Ocean acidification is caused by sulfur from volcanoes alone.
- Ocean acidification makes shells thicker.
- Bleached corals have more algae than healthy ones.
- The pH of sea water is about 5.
- Coral reefs grow best in cold, dark water.
- Carbon dioxide raises the pH of sea water.
- Warm water holds more dissolved carbon dioxide than cold water.
- Bleached corals are always dead.
""")
@tpl("v93_ph", 2)
def _(R):
    d, pc = R.choice([(F(1, 10), 26), (F(2, 10), 58), (F(3, 10), 100), (F(4, 10), 151)]); a = R.choice([F(82, 10), F(81, 10), 8, F(79, 10)]); b = a - d; w = R.randrange(2)
    o = {26: [1, 10, 90], 58: [2, 20, 80], 100: [3, 30, 300], 151: [4, 40, 400]}[pc]
    if w: return mc(f"The pH of sea water falls from {n_(a)} to {n_(b)}. Use $10^{{{n_(d)}}} \\approx {n_(F(100 + pc, 100))}$. By about what percent does the concentration of hydrogen ions rise?", f"{pc}%", [f"{x}%" for x in o], f"The concentration becomes ${n_(F(100 + pc, 100))}$ times as great, so it rises by {pc}%.")
    return mc(f"The pH of sea water falls from {n_(a)} to {n_(b)}. What happens to the water?", "It becomes more acidic but is still basic", ["It becomes an acid", "It becomes more basic", "Nothing, because the change is less than 1"], f"{n_(b)} is still above 7, the neutral value. The concentration of hydrogen ions has grown.") 
@tpl("v93_grow", 1)
def _(R):
    a = R.choice([2, 4, 5, 8, 10, 12, 15, 20]); p = R.choice([10, 15, 20, 25, 30, 40, 50]); b = F(a * (100 - p), 100); t = R.choice([5, 10, 20, 25, 50]); w = R.randrange(3); k = R.choice([("A coral grows", "mm"), ("The shell of a young mussel grows", "mm"), ("A branching coral grows", "cm")])
    if not ok(b, 3): return None
    if w == 0: return an(R, f"{k[0]} by {a} {k[1]} a year. In more acidic water it grows {p}% more slowly. How much does it grow in a year then?", b, [F(a * p, 100) if p != 50 else F(a, 4), a - F(p, 100), a * F(100 + p, 100), b / 2], f"${a} \\cdot {n_(F(100 - p, 100))} = {n_(b)}$ {k[1]}.", f" {k[1]}")
    if w == 1: return an(R, f"{k[0]} by {a} {k[1]} a year in water of normal pH and by {n_(b)} {k[1]} a year in more acidic water. By what percent does the growth fall?", p, [F(100 * (a - b), b), 100 - p, 2 * p if 2 * p < 100 else 5, F(p, 2)], f"$\\frac{{{a} - {n_(b)}}}{{{a}}} \\cdot 100\\% = {p}\\%$.", "%")
    return an(R, f"{k[0]} by {a} {k[1]} a year, and in more acidic water by {n_(b)} {k[1]}. How much less does it grow in {t} years in the acidic water?", (a - b) * t, [b * t, a * t, a - b, (a - b) * t / 2], f"$({a} - {n_(b)}) \\cdot {t} = {n_((a - b) * t)}$ {k[1]}.", f" {k[1]}") if ok((a - b) * t, 3) else None
@tpl("v93_reef", 1)
def _(R):
    a = R.choice([40, 50, 60, 80, 120, 150, 200, 250, 300, 400, 500, 800]); b = R.choice([20, 25, 30, 40, 50, 60, 75, 80]); d = R.choice([10, 20, 25, 30, 40, 50]); x = F(a * b, 100); y = x * d / 100; w = R.randrange(3)
    if not ok(x, 3) or not ok(y, 3): return None
    if w == 0: return an(R, f"A reef has an area of {a} km². In a hot summer {b}% of it bleaches, and {d}% of the bleached corals die. What area dies?", y, [x, F(a * d, 100), x - y if d != 50 else 2 * x, a - y], f"${a} \\cdot {n_(F(b, 100))} = {n_(x)}$ km² bleach. {d}% of it is ${n_(y)}$ km².", " km²")
    if w == 1: return an(R, f"A reef has an area of {a} km². In a hot summer {b}% of it bleaches, and {d}% of the bleached corals die. What area of bleached corals recovers?", x - y, [y if d != 50 else x, x if d != 50 else a, a - x, F(a * (100 - d), 100)], f"${n_(x)}$ km² bleach, and {100 - d}% of it recovers: ${n_(x - y)}$ km².", " km²") if ok(x - y, 3) else None
    return an(R, f"{n_(x)} km² of a reef of {a} km² have bleached. What percent is this?", b, [100 - b, F(b, 2), x if x < 100 and x != b else None, 2 * b if b < 50 else b - 15], f"$\\frac{{{n_(x)}}}{{{a}}} \\cdot 100\\% = {b}\\%$.", "%")
trend1("v93_trend", 2, """
Oyster larvae were kept in water with different pH. | pH of the water | pH | 8.2, 8.0, 7.8, 7.6, 7.4 | larvae with normal shells | % | 88, 79, 61, 38, 17 | The lower the pH, the fewer larvae form normal shells | The lower the pH, the more larvae form normal shells ;; The pH has no effect ;; The best pH for the larvae is 7.4 | In more acidic water there is less carbonate for the shells | Acidic water has more carbonate ;; The larvae eat the acid ;; The larvae make the water acidic | Oyster farms have lost many larvae in acidic water.
Reefs were observed in summers with different heat. | weeks with water 1 °C above the usual summer maximum | - | 0, 2, 4, 8, 12 | bleached corals | % | 1, 6, 24, 58, 85 | The longer the heat lasts, the more corals bleach | The longer the heat lasts, the fewer corals bleach ;; Heat has no effect on corals ;; All corals bleach after two weeks | Heat stress makes the corals lose their algae | Heat brings more food for the corals ;; The corals turn white to reflect light and grow faster ;; The algae become larger in warm water | After 8 weeks and more many corals die.
""")
comp1("v93_comp", 2, """
The table shows where the carbon dioxide released by people in one year went. | +carbon dioxide | billion tons | 0 | stays in the air : 16-20 ; taken up by plants on land : 9-13 ; taken up by the ocean : 8-11
The table shows the area of healthy coral on several reefs. | +area | km² | 0 | reef A : 20-60 ; reef B : 70-120 ; reef C : 10-30 ; reef D : 130-200
""")
labs1("v93_lab", 3, """
Equal pieces of chalk lay for a week in water with pH 8.2, 7.9, 7.6, and 7.3. Normal sea water has a pH of 8.2. The loss of mass was measured. | the pH of the water | the loss of mass of the chalk | the mass of the chalk at the start ;; the temperature of the water | the chalk at pH 8.2 | the chalk at pH 7.9 ;; the chalk at pH 7.6 ;; the chalk at pH 7.3
""")
# ================= 9.4 invasive species, biodiversity =================
sets1("v94_hippco", 1, """
habitat destruction : a wetland drained for houses ; a rainforest cut for palm oil ; a highway that cuts a forest in two
invasive species : zebra mussels in the Great Lakes ; kudzu that covers trees in the South ; brown tree snakes that came to Guam with ships
pollution : eggs of birds thinned by DDT ; an oil spill on a beach ; a dead zone at the mouth of a river
climate change : a frog that lives on a mountain top and has nowhere to go ; sea ice that melts under polar bears
overexploitation : rhinos hunted for their horns ; cod caught faster than they multiply ; parrots caught for the pet trade
""", "Which of these is an example of this threat: {}?", "Which of these is **not** an example of this threat: {}?", "Of which threat is this an example: {}?")
sets1("v94_risk", 1, """
features that raise the risk of extinction : few offspring ; a diet of one plant only ; a range of one small island ; a need for large undisturbed areas
features of many invasive species : many offspring ; a diet of many kinds of food ; growth in many kinds of habitat ; few natural enemies in the new place
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", "")
order1("v94_order", 1, """
the way of an invasive species | a few individuals come to a new place, often with ships ; they survive and multiply ; they spread without their natural enemies ; they take food and space from native species ; native species become rare | Early action is the cheapest way to stop them.
""")
deck1("v94_deck", 2, """
What makes a species invasive? | It lives outside its native range and harms the ecosystem there | It is rare in its native range ;; It is a predator ;; It is larger than the native species | Not every species brought from elsewhere becomes invasive.
Why can an invasive species multiply so fast in a new place? | Its natural enemies and diseases are missing there | It gets less food there ;; It has fewer offspring there ;; The climate is always colder there | Nothing keeps its number down.
How did zebra mussels get into the Great Lakes? | In the ballast water of ships | On the feathers of geese ;; With the rain ;; Through the groundwater | They block water pipes and take plankton from other species.
Why are wildlife corridors built between parts of a forest? | They let animals move and mate between the parts | They keep the animals in one part ;; They let hunters in ;; They increase the edge of the forest | This raises the genetic diversity of small populations.
What does CITES regulate? | International trade in endangered species | Emissions of carbon dioxide ;; The use of pesticides ;; The quality of drinking water | The trade in ivory is an example.
What does the Endangered Species Act of the United States do? | It protects listed species and their habitats | It limits air pollutants ;; It pays for landfills ;; It controls the number of births | The bald eagle and the gray wolf recovered under it.
Why does a habitat cut into small pieces lose species? | The populations are small, and there are more edges | The pieces get more rain ;; Large predators prefer small pieces ;; The pieces have no edges | Species of the forest interior suffer the most.
A small population of cheetahs has very low genetic diversity. Why is this a problem? | One disease could kill most of them | They multiply too fast ;; They become a new species at once ;; They need less food | All individuals react in a similar way.
Cane toads were brought to Australia to eat beetles in the sugar cane. What happened? | They became invasive and poisoned native predators | They ate all the beetles and died out ;; They became food for crocodiles without harm ;; They never left the fields | It shows the risk of biological control that was not tested.
Which measure keeps invasive species out the best? | Checks of ships, goods, and firewood | Feeding them in winter ;; Cutting down native forests ;; Releasing unwanted pets into lakes | Prevention is much cheaper than removal.
Which reserve protects the most species, all else being equal? | One large round area | Many tiny pieces with the same total area ;; A long narrow strip ;; An area with many roads | It has less edge and room for large animals.
Why do many scientists speak of a sixth mass extinction? | Species are lost much faster than the natural background rate | Every species dies out each million years ;; A meteor has hit the Earth recently ;; New species form faster than ever | This time people are the main cause.
""")
facts1("v94_fact", 1, "the loss of biodiversity", """
+ Habitat loss is the greatest threat to biodiversity.
+ Invasive species often have few natural enemies in a new area.
+ Specialists are in greater danger of extinction than generalists.
+ Poaching can bring a species close to extinction.
+ Small populations have less genetic diversity.
+ Zebra mussels are an invasive species in North America.
+ Wildlife corridors connect separated populations.
+ Domestication of wild animals can have a negative effect on biodiversity.
- All species brought by people are harmful.
- Invasive species usually have a very narrow diet.
- Small pieces of forest have more interior species than large forests.
- Extinct species come back after their habitat is restored.
- Edges of forests have exactly the same conditions as the interior.
- Species with many offspring and a wide range are in the greatest danger.
- Invasive species always raise the number of native species.
- CITES is an agreement about the ozone layer.
""")
@tpl("v94_frag", 2)
def _(R):
    a = R.choice([4, 5, 6, 8, 10, 12, 20]); e = R.choice([F(1, 2), 1, F(3, 2), 2]); i = a - 2 * e; w = R.randrange(3)
    if i <= 0: return None
    T_ = f"A square forest has a side of {a} km. The edge zone, where the conditions are changed, is {n_(e)} km wide."
    if w == 0: return an(R, f"{T_} What is the area of the undisturbed interior?", i * i, [a * a, (a - e) ** 2, a * a - i * i, i * 4], f"The interior is a square with a side of ${a} - 2 \\cdot {n_(e)} = {n_(i)}$ km: ${n_(i)}^2 = {n_(i * i)}$ km².", " km²") if ok(i * i, 3) else None
    q = 100 * F(i * i) / (a * a)
    if w == 1: return an(R, f"{T_} What percent of the forest is undisturbed interior?", q, [100 - q, 100 * F(i) / a, 100 * F(a - e) / a, q / 2], f"The interior has a side of ${n_(i)}$ km: $\\frac{{{n_(i * i)}}}{{{a * a}}} \\cdot 100\\% = {n_(q)}\\%$.", "%") if ok(q, 3) else None
    h = F(a, 2); j = h - 2 * e; old = i * i; new = 4 * j * j if j > 0 else 0
    return an(R, f"{T_} Two roads divide it into 4 equal squares, each with its own edge zone. What is the area of the undisturbed interior in all?", new, [old, j * j, 2 * j * j, a * a], f"Each square has a side of ${n_(h)}$ km, and its interior has a side of ${n_(h)} - 2 \\cdot {n_(e)} = {n_(j)}$ km. $4 \\cdot {n_(j)}^2 = {n_(new)}$ km². Before the roads it was ${n_(old)}$ km².", " km²") if j > 0 and ok(new, 3) else None
@tpl("v94_spread", 2)
def _(R):
    n = R.choice([5, 10, 20, 40, 50, 100]); k = R.choice([2, 3]); t = R.choice([2, 3, 4, 5]); w = R.randrange(3); sp = R.choice(["zebra mussels", "lionfish", "kudzu plants", "cane toads", "Asian carp"])
    if w == 0: return an(R, f"The number of {sp} in a new area becomes {'twice' if k == 2 else 'three times'} as great every year. There are {n} now. How many will there be in {t} years?", n * k ** t, [n * k * t if n * k * t != n * k ** t else n * k ** t + n, n * k ** (t - 1), n * k ** (t + 1), n + k * t], f"${n} \\cdot {k}^{t} = {n * k ** t}$.")
    r = R.choice([2, 5, 8, 10, 15, 20, 30, 50]); y = R.choice([4, 5, 10, 12, 20, 30])
    if w == 1: return an(R, f"{up(sp)} spread by {r} km a year. In how many years will they reach a reserve that is {r * y} km away?", y, [r * y * r, r * y - r, 2 * y, F(y, 2)], f"$\\frac{{{r * y}}}{{{r}}} = {y}$.", " years")
    a = R.choice([20, 40, 50, 80, 100, 200]); b = R.choice([10, 20, 25, 50, 75, 80, 90]); return an(R, f"Before {sp} came, {a} native species lived in an area. Now {n_(F(a * (100 - b), 100))} are left. What percent has disappeared?", b, [100 - b, F(b, 2), F(100 * b, 100 - b) if F(100 * b, 100 - b) < 100 else None, F(a * b, 100)], f"$\\frac{{{a} - {n_(F(a * (100 - b), 100))}}}{{{a}}} \\cdot 100\\% = {b}\\%$.", "%") if F(a * (100 - b), 100).denominator == 1 else None
@tpl("v94_rate", 2)
def _(R):
    n = R.choice([1000, 2000, 4000, 5000, 10000, 20000]); t = R.choice([50, 100, 200, 500]); k = R.choice([2, 4, 5, 10, 20, 40, 50]); w = R.randrange(2); r = F(k * 1000000, n * t)
    if r.denominator > 1 or r < 2: return None
    if w: return an(R, f"A group has {n} species. {k} of them died out in {t} years. The natural rate is about 1 extinction a year for every million species. How many times as high is the observed rate?", r, [r / 10, 10 * r, k, r / 2], f"At the natural rate $\\frac{{{n} \\cdot {t}}}{{1\\,000\\,000}} = {n_(F(n * t, 1000000))}$ species would die out. $\\frac{{{k}}}{{{n_(F(n * t, 1000000))}}} = {n_(r)}$.", " times") if ok(F(n * t, 1000000), 3) else None
    p = F(100 * k, n); return an(R, f"A group has {n} species. {k} of them died out in {t} years. What percent of the species is this?", p, [10 * p, p / 10, 100 * p if p < 1 else p / 2, F(100 * k, t) if F(100 * k, t) < 100 else None], f"$\\frac{{{k}}}{{{n}}} \\cdot 100\\% = {n_(p)}\\%$.", "%") if ok(p, 2) else None
trend1("v94_trend", 2, """
The brown tree snake came to an island with ships. The forest birds were counted. | year | - | 1950, 1965, 1975, 1985, 1990 | species of native forest birds | - | 12, 11, 8, 3, 2 | The number of native bird species fell | The number of native bird species rose ;; The number did not change ;; The most species were lost before 1965 | The birds had no defense against a new predator | The snakes brought new birds ;; The birds began to eat snakes ;; The island became larger | Species on islands have often evolved without such predators.
Pieces of forest of different size were studied. | area | ha | 1, 10, 100, 1000, 10000 | species of forest birds | - | 4, 11, 22, 37, 54 | The larger the piece, the more species live in it | The larger the piece, the fewer species live in it ;; The area has no effect ;; Each step of area adds the same number of species per hectare | Large areas have more kinds of habitat and room for larger populations | Small pieces have less edge ;; Large pieces get no sunlight ;; Birds cannot fly out of large pieces | Cutting a forest into pieces leads to the loss of species.
""")
comp1("v94_comp", 2, """
The table shows the main threats for endangered species in a region. One main threat was given for each species. | +number of species | - | 0 | habitat loss : 80-140 ; invasive species : 30-60 ; pollution : 15-35 ; overexploitation : 10-30 ; climate change : 10-25
""")
