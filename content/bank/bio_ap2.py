"""AP Biology, part 2: units 3-4 (energy, signals, the cell cycle). English only."""
from .core import *
from .phys import n_, ok, an, ratio
from .bio_ap import *
# ================= 3.1 enzymes =================
terms1("l31_term", 1, """
active site = the part of an enzyme where the substrate binds
substrate = the substance that an enzyme acts on
activation energy = the energy needed to start a reaction
competitive inhibitor = a molecule that takes the place of the substrate in the active site
noncompetitive inhibitor = a molecule that binds away from the active site and changes its shape
cofactor = a metal ion or another helper that an enzyme needs to work
denaturation = the loss of the working shape of a protein
optimum temperature = the temperature at which an enzyme works the fastest
feedback inhibition = the product of the last step stops an enzyme of the first step
exergonic reaction = a reaction that releases free energy
endergonic reaction = a reaction that takes in free energy
enzyme saturation = a state in which all the active sites are occupied
""")
deck1("l31_deck", 2, """
How does an enzyme make a reaction faster? | It lowers the activation energy | It raises the temperature of the cell ;; It gives the reaction more free energy ;; It makes the products more stable | The energies of the reactants and products stay the same.
What happens to an enzyme after it has changed one molecule of substrate? | It is free to work with the next one | It is used up ;; It becomes part of the product ;; It turns into the substrate | That is why a small amount of an enzyme is enough.
An enzyme works at 37 °C, was heated to 90 °C, and was cooled to 37 °C again. It does not work. Why? | Heat has destroyed its shape for good | The active site is still full of product ;; The cold has broken its peptide bonds ;; It needs a new gene in order to cool | The shape of the active site is lost.
An enzyme works at 37 °C, was cooled to 4 °C, and was warmed to 37 °C again. What is its activity? | The same as before | Zero, because cold denatures enzymes for good ;; Twice as high ;; Half, because half of the molecules were used up | In the cold molecules only move more slowly and meet less often.
Much more substrate is added, and the effect of an inhibitor almost disappears. What kind of inhibitor is it? | A competitive one | A noncompetitive one ;; One that breaks peptide bonds ;; One that destroys the substrate | The substrate wins the competition for the active site.
Much more substrate is added, but an inhibitor still slows the reaction by half. Where does the inhibitor bind? | Away from the active site | In the active site ;; To the product ;; To the substrate | It is a noncompetitive inhibitor.
Isoleucine is made from threonine in five steps, and extra isoleucine stops the first enzyme. What is the use of this? | The cell does not waste materials when it has enough isoleucine | The cell makes isoleucine without a limit ;; The cell turns isoleucine into energy ;; The first enzyme becomes the product | This is feedback inhibition.
Pepsin of the stomach stops working in the small intestine. Why? | The pH there is much higher | The temperature there is much higher ;; There is no protein there ;; There is no water there | The optimum of pepsin is near pH 2.
In an experiment the amount of enzyme is doubled, and there is plenty of substrate. What happens to the initial rate? | It becomes about twice as high | It stays the same ;; It becomes twice as low ;; It falls to zero | There are twice as many active sites.
All the active sites are occupied. What will make the reaction faster? | More enzyme | More substrate ;; A competitive inhibitor ;; Less enzyme | At saturation the amount of enzyme limits the rate.
Why does an enzyme that breaks down lactose not break down sucrose? | Sucrose does not fit its active site | Sucrose has no covalent bonds ;; Sucrose is not made of sugars ;; Sucrose denatures every enzyme | The shape and charges of the active site fit one substrate.
How do cells carry out reactions that need free energy, such as the making of proteins? | They couple them with the hydrolysis of ATP | They lower the temperature ;; They use enzymes that create energy ;; They remove all the water | The energy released by one reaction is enough for the other.
""")
facts1("l31_fact", 1, "enzymes", """
+ Enzymes lower the activation energy of a reaction.
+ An enzyme can be used many times.
+ The active site fits only certain molecules.
+ A change of pH can change the shape of an enzyme.
+ Most enzymes are proteins.
+ An enzyme does not change the free energy of the products.
+ Some enzymes need metal ions to work.
- Enzymes supply the energy for a reaction.
- Each enzyme works with every kind of substrate.
- Enzymes are used up in the reaction.
- All enzymes work best at pH 7.
- A noncompetitive inhibitor binds in the active site.
- Cooling to 0 °C breaks the peptide bonds of an enzyme.
- Enzymes make a reaction release more free energy.
""")
ENZ = ["lactase", "catalase", "amylase", "an enzyme of yeast", "an enzyme from a mushroom", "an enzyme of the liver", "an enzyme from a seed", "an enzyme of a bacterium"]
@tpl("l31_inh", 3)
def _(R):
    V, K = R.choice([40, 50, 60, 80, 100, 120, 150, 200]), R.choice([2, 4, 5]); S = [1, 2, 5, 20, 200]; c = R.random() < .5; f = lambda v, k: [round(F(v * x, k + x)) for x in S]; A = f(V, K); B = f(V, 3 * K) if c else f(V * F(R.choice([40, 50, 60]), 100), K); w = R.randrange(3); e = R.choice(ENZ)
    tb = f"The rate of a reaction with {e} was measured with and without substance Z.\n\n| substrate, mM | " + " | ".join(map(str, S)) + " |\n|" + "---|" * 6 + "\n| rate without Z | " + " | ".join(map(str, A)) + " |\n| rate with Z | " + " | ".join(map(str, B)) + " |\n\n"; why = f"At 200 mM the rates are {A[-1]} and {B[-1]}. " + ("With much substrate Z hardly matters, so it competes for the active site." if c else "Even with much substrate the rate stays low, so Z does not compete for the active site.")
    if w == 0: return mc(tb + "What is Z?", "A competitive inhibitor" if c else "A noncompetitive inhibitor", ["A noncompetitive inhibitor" if c else "A competitive inhibitor", "A cofactor of the enzyme", "A second substrate that speeds up the reaction"], why)
    if w == 1: return mc(tb + "Where does Z most likely bind?", "In the active site" if c else "To another part of the enzyme", ["To another part of the enzyme" if c else "In the active site", "To the product of the reaction", "To the DNA that codes for the enzyme"], why)
    return mc(tb + f"What is expected if the amount of substrate is raised to 400 mM?", f"The rate with Z will {'be almost the same as' if c else 'still be much lower than'} without it", [f"The rate with Z will {'still be much lower than' if c else 'be almost the same as'} without it", "Both rates will fall to zero", "Both rates will become twice as high"], why)
@tpl("l31_energy", 2)
def _(R):
    a, p = R.randrange(20, 90, 5), R.randrange(10, 90, 5); t = max(a, p) + R.randrange(40, 100, 5); z = max(a, p) + R.randrange(10, 35, 5); w = R.randrange(4); s = f"The free energy of the reactants is {a} kJ/mol, and that of the products is {p} kJ/mol. At the top of the energy barrier it is {t} kJ/mol without an enzyme and {z} kJ/mol with it. "
    if abs(a - p) < 10: return None
    if w == 0: return an(R, s + "What is the activation energy **with** the enzyme?", z - a, [z - p, t - a, z, t - z], f"From the reactants to the top of the barrier: ${z} - {a} = {z - a}$.", " kJ/mol")
    if w == 1: return an(R, s + "By how much does the enzyme lower the activation energy?", t - z, [t - a, z - a, t - p, abs(a - p)], f"${t} - {z} = {t - z}$.", " kJ/mol")
    if w == 2: return an(R, s + "What is the change of free energy of the reaction with the enzyme?", p - a, [a - p, z - a, t - a, p - z], f"$\\Delta G = {p} - {a} = {p - a}$. An enzyme does not change it.", " kJ/mol")
    g = p > a; return mc(s + "What kind of reaction is it?", f"{'Endergonic' if g else 'Exergonic'}, and the enzyme does not change this", [f"{'Exergonic' if g else 'Endergonic'}, and the enzyme does not change this", "Exergonic only with the enzyme", "Endergonic only without the enzyme"], f"The products have {'more' if g else 'less'} free energy than the reactants: $\\Delta G = {p - a}$ kJ/mol.")
ORG = {15: ["a fish of Antarctic waters", "a bacterium of sea ice", "a deep-sea shrimp"], 37: ["a human", "a bacterium of the human gut", "a mouse"], 75: ["a bacterium of hot springs", "an archaeon of a geyser"]}
@tpl("l31_temp", 2)
def _(R):
    ts = [5, 15, 37, 55, 75, 90]; o = [15, 37, 75]; R.shuffle(o); tab = {15: [60, 100, 45, 5, 0, 0], 37: [8, 25, 100, 30, 0, 0], 75: [2, 5, 20, 55, 100, 40]}; j = lambda v: v if v in (0, 100) else max(1, v + R.randint(-4, 4)); rows = [[j(v) for v in tab[x]] for x in o]; i = R.randrange(3); org = R.choice(ORG[o[i]]); w = R.randrange(3)
    tb = "The activity of three forms of one enzyme was measured, in percent of the greatest value.\n\n| temperature, °C | " + " | ".join(map(str, ts)) + " |\n|" + "---|" * 7 + "\n" + "\n".join(f"| enzyme {k + 1} | " + " | ".join(map(str, r)) + " |" for k, r in enumerate(rows)) + "\n\n"
    if w == 0: return mc(tb + f"Which enzyme most likely comes from {org}?", f"Enzyme {i + 1}", [f"Enzyme {k + 1}" for k in range(3) if k != i] + ["None of them, because every enzyme works best at 37 °C"], f"Its optimum is {o[i]} °C, close to the temperature at which the organism lives.")
    k = o.index(75) if w == 1 else o.index(15)
    if w == 1: return mc(tb + "Detergents often work in hot water, near 70 °C. Which enzyme fits best?", f"Enzyme {k + 1}", [f"Enzyme {x + 1}" for x in range(3) if x != k] + ["All of them equally"], "Only this enzyme keeps a high activity near 70 °C.")
    return mc(tb + f"Why is the activity of enzyme {k + 1} zero at 75 °C?", "The enzyme has lost its shape", ["The molecules move too slowly", "The substrate has turned into an enzyme", "The enzyme was used up at 15 °C"], "It is denatured. At a low temperature the reason would be slow movement.")
rates1("l31_rates", 2, """
Catalase breaks down hydrogen peroxide, and the volume of oxygen is measured. | volume of oxygen | mL | s | 10 | 0.4, 0.6, 0.8, 1, 1.2, 1.6 | 0
Amylase breaks down starch, and the amount of maltose is measured. | amount of maltose | µmol | min | 2 | 3, 4, 5, 6, 8, 10 | 0
Lactase breaks down lactose in milk. | concentration of lactose | mM | min | 5 | 0.8, 1, 1.2, 1.6, 2 | 60
An enzyme of the liver breaks down a drug. | amount of the drug | µg | min | 4 | 2, 2.5, 3, 4 | 80
""")
labs1("l31_lab", 2, """
Pieces of liver were added to hydrogen peroxide at pH 3, 5, 7, and 9. The liver cells have a pH of about 7. The height of the foam was measured. | the pH of the solution | the height of the foam | the mass of the liver ;; the amount of hydrogen peroxide | the tube at pH 7, as in the cells | the tube at pH 3 ;; the tube at pH 5 ;; the tube at pH 9
Amylase was mixed with starch and with 0, 1, 2, and 5 mM of a substance that may be an inhibitor. The time until the starch disappeared was measured with iodine. | the concentration of the substance | the time until the starch disappears | the amount of amylase ;; the temperature | the tube with 0 mM of the substance | the tube with 1 mM of the substance ;; the tube with 2 mM of the substance ;; the tube with 5 mM of the substance
""")
# ================= 3.2 photosynthesis =================
sets1("l32_stage", 1, """
the light reactions of photosynthesis : splitting of water ; release of oxygen ; making of NADPH ; movement of electrons along the thylakoid membrane
the Calvin cycle : binding of carbon dioxide to a five-carbon sugar ; use of NADPH ; making of the three-carbon sugar G3P ; work of the enzyme rubisco
glycolysis : splitting of glucose into two molecules of pyruvate ; net gain of 2 ATP in the cytosol ; first stage of both respiration and fermentation
the electron transport chain of mitochondria : joining of electrons and H⁺ with oxygen ; pumping of H⁺ out of the matrix ; formation of water from oxygen
""", "What belongs to this stage: {}?", "What does **not** belong to this stage: {}?", "To which stage does this belong: {}?")
deck1("l32_deck", 2, """
Where does the oxygen that plants give off come from? | From water | From carbon dioxide ;; From glucose ;; From chlorophyll | Water is split in the light reactions. Experiments with heavy oxygen showed this.
Where does the carbon of the glucose made by a plant come from? | From carbon dioxide | From water ;; From the minerals of the soil ;; From chlorophyll | Carbon dioxide is fixed in the Calvin cycle.
The light is switched off. Why does the Calvin cycle soon stop, though it does not use light directly? | ATP and NADPH run out | Oxygen runs out ;; Rubisco turns into chlorophyll ;; Carbon dioxide leaves the leaf | They are made only in the light reactions.
What gives the energy for ATP synthase in a chloroplast? | The flow of H⁺ out of the thylakoids | The flow of electrons out of the leaf ;; The splitting of glucose ;; The flow of carbon dioxide into the stroma | H⁺ collects inside the thylakoids in the light.
Leaves look green. What does this mean? | Chlorophyll reflects green light more than red and blue | Chlorophyll absorbs green light the best ;; Chlorophyll gives off its own green light ;; Green light is the only light that reaches a leaf | The absorbed colors, red and blue, are used for photosynthesis.
A poison stops the flow of electrons from photosystem II. What happens first? | Oxygen is no longer released | The plant takes in more carbon dioxide ;; The thylakoids become more acidic ;; More NADPH is made | Water is split to replace the electrons that leave photosystem II.
On a hot dry day the stomata close. What happens in the leaves of many plants? | The level of carbon dioxide falls, and the Calvin cycle slows down | The level of carbon dioxide rises, and the Calvin cycle speeds up ;; The leaves make more oxygen than before ;; Water enters through the stomata | Carbon dioxide enters through the stomata.
Why does rubisco sometimes lower the yield of a plant? | It can bind oxygen in place of carbon dioxide | It destroys chlorophyll ;; It works only in the dark ;; It uses glucose as its substrate | This process is called photorespiration.
How do C₄ plants such as corn save carbon in hot places? | They first collect carbon dioxide in special cells, where rubisco works | They open their stomata only at noon ;; They have no rubisco ;; They make sugar without carbon dioxide | Rubisco meets much carbon dioxide and little oxygen.
When do cactuses and other CAM plants open their stomata? | At night | At noon ;; All day long ;; Never | They store carbon dioxide at night and lose less water.
What happens to the electrons of chlorophyll when it absorbs light? | They are raised to a higher energy level and passed on | They leave the plant as electricity ;; They join oxygen to form ozone ;; They lose energy and stop moving | The electron transport chain takes them.
What is the role of NADPH in photosynthesis? | It carries electrons with high energy to the Calvin cycle | It absorbs light in the thylakoids ;; It carries oxygen out of the leaf ;; It splits water | With these electrons carbon dioxide is reduced to sugar.
""")
facts1("l32_fact", 1, "photosynthesis", """
+ The light reactions take place in the thylakoid membranes.
+ The Calvin cycle takes place in the stroma.
+ The light reactions make ATP and NADPH.
+ Plants carry out cellular respiration as well as photosynthesis.
+ Cyanobacteria carry out photosynthesis without chloroplasts.
+ Oxygen is released when water is split.
+ Carbon dioxide is reduced to sugar in the Calvin cycle.
- Oxygen is released when carbon dioxide is split.
- The Calvin cycle makes the ATP for the light reactions.
- Plants carry out respiration only at night.
- Chlorophyll absorbs green light the best.
- The light reactions take place in the cytosol.
- Photosynthesis in a cell needs mitochondria to absorb light.
- NADPH is made in the Calvin cycle.
""")
@tpl("l32_calvin", 2)
def _(R):
    n = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 40, 50]); gl = R.random() < .5; k = 2 if gl else 1; a, u = R.choice([("carbon dioxide", 3), ("ATP", 9), ("NADPH", 6)]); v = n * k * u; what = "glucose" if gl else "G3P"; m = "s" if n > 1 else ""
    if R.random() < .3: return whole(R, f"In the Calvin cycle 3 CO₂, 9 ATP, and 6 NADPH give one molecule of G3P, and two molecules of G3P are needed for one molecule of glucose. A plant fixed {6 * n} molecules of carbon dioxide. How many molecules of glucose can it make?", n, [2 * n, 3 * n, 6 * n], f"One glucose needs 6 CO₂: $\\frac{{{6 * n}}}{{6}} = {n}$.")
    return whole(R, f"In the Calvin cycle 3 CO₂, 9 ATP, and 6 NADPH give one molecule of G3P, and two molecules of G3P are needed for one molecule of glucose. How many molecules of {a} are used to make {n} molecule{m} of {what}?", v, [n * k * x for x in (3, 9, 6) if x != u] + [v // 2 if gl else v * 2], (f"{n} glucose is {2 * n} G3P. " if gl else "") + f"${n * k} \\cdot {u} = {v}$.")
@tpl("l32_net", 2)
def _(R):
    g, r = R.randrange(10, 70, 2), R.randrange(2, 20, 1); w = R.randrange(4); pl = R.choice(["A water plant", "A culture of algae", "A leaf", "A pot with seedlings", "A culture of cyanobacteria"])
    if r >= g: return None
    s = f"{pl} gives off {g} units of oxygen an hour in bright light and takes in {r} units an hour in the dark. The rate of respiration is the same in the light. "
    if w == 0: return whole(R, s + "How much oxygen does its photosynthesis make in an hour of light?", g + r, [g - r, g, r], f"Part of the oxygen is used at once in respiration: ${g} + {r} = {g + r}$.")
    if w == 1: h = R.choice([8, 10, 12, 14, 16]); v = g * h - r * (24 - h); return whole(R, s + f"How much oxygen does it give off in a full day with {h} hours of light?", v, [g * h, (g + r) * h, g * h - r * 24], f"${g} \\cdot {h} - {r} \\cdot {24 - h} = {v}$.") if v > 0 else None
    if w == 2: return mc(s + "At another, weaker light it gives off and takes in no oxygen at all. What is true?", "Photosynthesis makes as much oxygen as respiration uses", ["Photosynthesis and respiration have both stopped", "Respiration has stopped, and photosynthesis goes on", "Photosynthesis makes more oxygen than respiration uses"], f"Both go on at {r} units an hour. This is the compensation point.")
    return whole(R, f"{pl} makes {g + r} units of oxygen an hour by photosynthesis in the light and uses {r} units an hour for respiration. How much oxygen is given off in an hour of light?", g, [g + r, g + 2 * r, r], f"${g + r} - {r} = {g}$.")
@tpl("l32_limit", 3)
def _(R):
    a = R.choice([4, 5, 6, 8, 10]); L_ = [0, 1, 2, 3, 4, 5]; k1, k2 = R.choice([(2, 4), (2, 5), (3, 5)]); A = [a * min(x, k1) for x in L_]; B = [a * min(x, k2) for x in L_]; w = R.randrange(4); u = R.choice(["cucumber", "tomato", "wheat", "pondweed", "spinach"])
    tb = f"The rate of photosynthesis of {u} was measured at two concentrations of carbon dioxide.\n\n| light, units | " + " | ".join(map(str, L_)) + " |\n|" + "---|" * 7 + "\n| rate at 0.04% CO₂ | " + " | ".join(map(str, A)) + " |\n| rate at 0.10% CO₂ | " + " | ".join(map(str, B)) + " |\n\n"
    if w == 0: return mc(tb + f"What limits the rate at 0.04% CO₂ and {R.choice([x for x in L_ if x > k1])} units of light?", "The amount of carbon dioxide", ["The amount of light", "The amount of oxygen", "Nothing, the rate can only fall"], "More light does not raise the rate any more, but more carbon dioxide does.")
    if w == 1: x = R.choice([x for x in L_ if 0 < x < k1] + [1]); return mc(tb + f"What limits the rate at 0.04% CO₂ and {x} unit{'s' if x > 1 else ''} of light?", "The amount of light", ["The amount of carbon dioxide", "The amount of oxygen", "The temperature only"], "More carbon dioxide gives the same rate here, and more light makes it higher.")
    if w == 2: return whole(R, tb + "By how many units does the greatest rate grow when the concentration of carbon dioxide is raised to 0.10%?", B[-1] - A[-1], [B[-1], A[-1], B[-1] + A[-1]], f"${B[-1]} - {A[-1]} = {B[-1] - A[-1]}$.")
    return mc(tb + "A farmer has a greenhouse with air of 0.04% CO₂. From which amount of light on is it useless to add more light?", f"{k1} units", [f"{x} unit{'s' if x > 1 else ''}" for x in (1, 2, 3, 4, 5) if x != k1], f"From {k1} units on the rate stays at {A[-1]}.")
@tpl("l32_color", 2)
def _(R):
    nm = ["430 nm (violet)", "470 nm (blue)", "550 nm (green)", "660 nm (red)"]; j = lambda v: v + R.randint(-6, 6); v = [j(82), j(70), j(14), j(58)]; x = R.randrange(3); s = R.choice(["the leaves of spinach", "the leaves of clover", "a green alga", "the needles of a pine"]); tb = f"An extract of pigments from {s} absorbed this share of light:\n\n| wavelength | " + " | ".join(nm) + " |\n|" + "---|" * 5 + "\n| absorbed, % | " + " | ".join(map(str, v)) + " |\n\n"
    i = v.index(min(v)) if x < 2 else v.index(max(v)); return mc(tb + ["Under which light is the rate of photosynthesis expected to be the lowest?", "Under which lamp would this plant grow the worst?", "Under which light is the rate of photosynthesis expected to be the highest, if the number of photons is the same?"][x], nm[i], [y for k, y in enumerate(nm) if k != i], "Only the light that is absorbed can be used for photosynthesis.") if x < 2 or sorted(v)[-1] - sorted(v)[-2] > 4 else None
rates1("l32_rates", 2, """
A water plant stands under a lamp, and the gas it gives off is collected. | volume of gas | mL | min | 5 | 0.2, 0.4, 0.6, 0.8, 1 | 0
Algae grow in a closed flask in the light. | amount of oxygen | µmol | min | 10 | 1, 2, 3, 4, 5 | 0
A leaf is put into a closed chamber in the light. | concentration of carbon dioxide | ppm | min | 2 | 10, 15, 20, 25, 30 | 400
""")
errb1("l32_err", 2, """
Disks cut from leaves rise in water when oxygen collects in them. The number of disks that floated after 10 minutes was counted. Baking soda is a source of carbon dioxide. | number of floating disks | - | water, light ;; water, weak light ;; water, green light ;; baking soda, light+ | 1, 20
Seedlings of one plant grew for a month under lamps of different colors. | dry mass | g | green lamp ;; yellow lamp ;; orange lamp ;; red lamp+ | 1, 9
""")
labs1("l32_lab", 2, """
A water plant was put 10, 20, 40, and 80 cm from a lamp, and once it was kept in the dark. The bubbles of oxygen were counted. | the distance from the lamp | the number of bubbles | the species of plant ;; the temperature of the water | the plant in the dark | the plant 10 cm from the lamp ;; the plant 40 cm from the lamp ;; the plant 80 cm from the lamp
Leaf disks were put into solutions with 0, 0.5, 1, and 2% of baking soda, a source of carbon dioxide, and the time until they floated was measured. | the concentration of baking soda | the time until the disks float | the size of the disks ;; the brightness of the light | the disks in water without baking soda | the disks in 0.5% baking soda ;; the disks in 1% baking soda ;; the disks in 2% baking soda
""")
# ================= 3.3 respiration =================
sets1("l33_stage", 2, """
glycolysis : takes place in the cytosol ; turns glucose into pyruvate ; does not need oxygen and gives 2 ATP net
the Krebs cycle : takes place in the matrix of the mitochondrion ; releases carbon dioxide from acetyl-CoA ; loads NAD⁺ and FAD with electrons and gives 2 ATP for each glucose
the electron transport chain with ATP synthase : takes place on the inner membrane of the mitochondrion ; uses oxygen as the last acceptor of electrons ; makes most of the ATP
alcoholic fermentation : gives ethanol ; releases carbon dioxide in the cytosol without oxygen ; turns NADH back into NAD⁺ in yeast
""", "What is true about this: {}?", "What is **not** true about this: {}?", "Which process is it: it {}?")
deck1("l33_deck", 2, """
What is the role of oxygen in cellular respiration? | It accepts electrons at the end of the transport chain | It breaks glucose in glycolysis ;; It carries carbon dioxide out of the cell ;; It gives H⁺ to ATP synthase | Together with H⁺ it forms water.
Why does a cell without oxygen carry out fermentation after glycolysis? | To turn NADH back into NAD⁺, which glycolysis needs | To make more ATP than with oxygen ;; To get rid of extra glucose ;; To make oxygen | Fermentation itself gives no extra ATP.
A poison blocks ATP synthase but not the electron transport chain. What happens to the H⁺ gradient? | It becomes steeper | It disappears at once ;; It does not change ;; It turns around | H⁺ is still pumped out but cannot flow back.
A substance makes the inner membrane of mitochondria leaky for H⁺. What happens in the cell? | Oxygen use goes up, but less ATP is made | Oxygen use stops, and more ATP is made ;; Glucose is no longer broken down ;; Both oxygen use and ATP go up | The energy of the gradient is lost as heat.
Brown fat of newborns has mitochondria with a channel for H⁺. What is it for? | To give off heat | To make more ATP ;; To store oxygen ;; To make glucose | H⁺ flows back past ATP synthase, and the energy turns into heat.
Cyanide stops the last protein of the electron transport chain. What happens to the use of oxygen and the making of ATP? | Both fall | Both rise ;; Oxygen use rises, and ATP falls ;; Oxygen use falls, and ATP rises | Electrons cannot reach oxygen, so the pumping of H⁺ stops.
Where do the carbon atoms of glucose go in aerobic respiration? | Into carbon dioxide | Into water ;; Into ATP ;; Into oxygen | All six of them leave as CO₂ before the electron transport chain.
What happens in a muscle during a very fast run, when oxygen does not arrive in time? | Lactate is formed from pyruvate | Ethanol is formed from pyruvate ;; Glycolysis stops ;; Oxygen is formed from water | This is lactic acid fermentation.
Which molecule brings electrons from the Krebs cycle to the inner membrane? | NADH | ATP ;; Pyruvate ;; Carbon dioxide | FADH₂ does this as well.
High levels of ATP slow down an enzyme of glycolysis. Why is this useful? | Glucose is saved when the cell has enough ATP | Glucose is used faster when the cell has enough ATP ;; ATP turns into glucose ;; The cell stops making proteins | It is feedback inhibition.
What do the folds of the inner membrane of a mitochondrion and the thylakoids have in common? | They hold electron carriers and ATP synthase | They hold chlorophyll ;; They split water ;; They release carbon dioxide | Both use a gradient of H⁺ to make ATP.
Yeast is moved from a flask with air to a flask without it. It grows at the same rate. What happens to its use of glucose? | It becomes much greater | It becomes much smaller ;; It stays the same ;; It stops | Fermentation gives much less ATP for each glucose.
""")
facts1("l33_fact", 1, "cellular respiration", """
+ Glycolysis takes place in the cytosol.
+ Most of the ATP is made with the help of a gradient of H⁺.
+ Oxygen turns into water at the end of the electron transport chain.
+ Fermentation takes place without oxygen.
+ Plants have mitochondria and carry out respiration.
+ The Krebs cycle releases carbon dioxide.
+ Cells can use fats and proteins as fuel as well.
- Glycolysis needs oxygen.
- Oxygen turns into carbon dioxide at the end of the electron transport chain.
- Fermentation gives more ATP than respiration with oxygen.
- The Krebs cycle takes place in the nucleus.
- H⁺ is pumped into the matrix to make ATP.
- Plants get all their ATP directly from sunlight and need no respiration.
- Yeast makes lactic acid in bread.
""")
RES = [("carbon dioxide", "in all stages of aerobic respiration", 6), ("carbon dioxide", "in the Krebs cycle", 4), ("carbon dioxide", "when pyruvate turns into acetyl-CoA", 2), ("pyruvate", "in glycolysis", 2), ("NADH", "in glycolysis", 2), ("NADH", "in the Krebs cycle", 6), ("ethanol", "in alcoholic fermentation", 2), ("lactate", "in lactic acid fermentation", 2), ("acetyl-CoA", "before the Krebs cycle", 2), ("FADH₂", "in the Krebs cycle", 2)]
@tpl("l33_count", 2)
def _(R):
    n = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 50]); a, b, k = R.choice(RES); return whole(R, f"{n} molecule{'s' if n > 1 else ''} of glucose {'are' if n > 1 else 'is'} used. How many molecules of {a} are formed {b}?", n * k, [n * x for x in (1, 2, 3, 4, 6) if x != k], f"One molecule of glucose gives {k}: ${n} \\cdot {k} = {n * k}$.")
@tpl("l33_yield", 2)
def _(R):
    n = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20, 30, 50]); w = R.randrange(3); s = "Take 30 ATP for one molecule of glucose in aerobic respiration and 2 ATP in fermentation. "
    if w == 0: return whole(R, s + f"Yeast used {n} molecules of glucose with oxygen. How many molecules of glucose does it need without oxygen to get as much ATP?", 15 * n, [30 * n, 28 * n, 2 * n, 60 * n], f"$\\frac{{30}}{{2}} = 15$ times as much: ${15 * n}$.")
    if w == 1: m = R.choice([2, 3, 4, 5, 10]); return whole(R, s + f"A muscle broke down {n} molecules of glucose with oxygen and {m} without it. How much ATP did it get?", 30 * n + 2 * m, [30 * (n + m), 32 * (n + m), 2 * n + 30 * m], f"$30 \\cdot {n} + 2 \\cdot {m} = {30 * n + 2 * m}$.")
    return whole(R, s + f"A cell needs {60 * n} ATP. How many more molecules of glucose does it use without oxygen than with it?", 28 * n, [30 * n, 15 * n, 2 * n], f"$\\frac{{{60 * n}}}{{2}} - \\frac{{{60 * n}}}{{30}} = {30 * n} - {2 * n} = {28 * n}$.")
@tpl("l33_meter", 3)
def _(R):
    t = R.choice([5, 10, 20]); k = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 20), F(3, 20)]); b = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5)]); g = k * t + b; w = R.randrange(3); org = R.choice(["germinating peas", "crickets", "germinating corn", "mealworms", "germinating beans"]); s = f"Two sealed tubes contain a substance that absorbs carbon dioxide. In {t} minutes the volume of gas fell by {n_(g)} mL in the tube with {org} and by {n_(b)} mL in the tube with glass beads. "
    if k * t == b: return None
    if w == 0: return an(R, s + f"What is the rate at which the {org} use oxygen?", k, [g / t, b / t, (g + b) / t, g - b], f"The change in the tube with beads comes from temperature and pressure and is subtracted: $\\frac{{{n_(g)} - {n_(b)}}}{{{t}}} = {n_(k)}$.", " mL/min") if ok(k) else None
    if w == 1: return mc(s + "What is the tube with beads for?", "To show changes of volume that come from temperature and pressure", ["To show how fast beads use oxygen", "To absorb the oxygen that is left over", "To give the living things more carbon dioxide"], "The beads do not breathe, so any change in this tube has another cause.")
    return mc(s + "Why does the volume of gas fall at all?", "Oxygen is used, and the carbon dioxide given off is absorbed", ["Carbon dioxide is used, and the oxygen given off is absorbed", "Oxygen is given off, and it turns into water", "The living things use up nitrogen from the air"], "Without the substance that absorbs carbon dioxide the volume would hardly change.")
POI = [("Cyanide blocks the last protein of the electron transport chain", ("falls", "falls", "falls")), ("Oligomycin blocks ATP synthase", ("falls", "rises", "falls")), ("DNP lets H⁺ leak through the inner membrane", ("rises", "falls", "falls"))]
@tpl("l33_poison", 3)
def _(R):
    i, w = R.randrange(3), R.randrange(2); p, v = POI[i]; nm = [x[0].split(" ")[0] for x in POI]; q = ["the use of oxygen", "the gradient of H⁺", "the making of ATP"]; j = lambda d: 100 + (R.randint(20, 60) if d == "rises" else -R.randint(40, 90)); d = [j(x) for x in v]; cell = R.choice(["Liver cells", "Yeast cells", "Muscle cells", "Mitochondria from a heart"])
    if w: return mc(". ".join(x[0] for x in POI) + f".\n\n{cell} got one of these substances, and the values were compared with the usual 100%.\n\n| value | % of the usual |\n|---|---|\n" + "\n".join(f"| {up(a)} | {b} |" for a, b in zip(q, d)) + "\n\nWhich substance was it?", nm[i], [x for k, x in enumerate(nm) if k != i] + ["None of them"], f"{p}. So the use of oxygen {v[0]}, the gradient {v[1]}, and the making of ATP {v[2]}.")
    f = lambda t: f"Oxygen use {t[0]}, the gradient {'becomes steeper' if t[1] == 'rises' else 'becomes weaker'}, and ATP {t[2]}"; return mc(f"{p}. {cell} got this substance. What happens in the first minutes?", f(v), [f(x[1]) for k, x in enumerate(POI) if k != i] + [f(("rises", "rises", "rises"))], "ATP synthase needs the gradient, and the gradient needs the flow of electrons to oxygen.")
rates1("l33_rates", 2, """
Yeast with sugar stands in a closed flask, and the gas is collected. | volume of carbon dioxide | mL | min | 5 | 0.4, 0.6, 0.8, 1, 1.2, 2 | 0
Germinating seeds lie in a tube in which carbon dioxide is absorbed. | volume of oxygen used | mL | min | 10 | 0.02, 0.04, 0.05, 0.06, 0.08 | 0
Mitochondria are put into a closed cell with an oxygen sensor. | concentration of oxygen | µM | min | 1 | 20, 25, 30, 40 | 200
""")
errb1("l33_err", 2, """
The use of oxygen was measured for the same mass of germinating seeds. | use of oxygen | mL/h | 10 °C, in the light ;; 10 °C, in the dark ;; 10 °C, wrapped in foil ;; 25 °C, in the light+ | 0.2, 9
Yeast got different sugars, and the gas given off in 20 minutes was measured. | volume of carbon dioxide | mL | glucose ;; sugar A ;; sugar B ;; sugar C | 2, 28
""")
labs1("l33_lab", 2, """
Yeast was mixed with 0, 2, 5, and 10% of glucose, and the volume of carbon dioxide was measured after 30 minutes. | the concentration of glucose | the volume of carbon dioxide | the amount of yeast ;; the temperature | the yeast without glucose | the yeast with 2% of glucose ;; the yeast with 5% of glucose ;; the yeast with 10% of glucose
Germinating peas were kept at 10, 20, and 30 °C, and their use of oxygen was measured. A tube with glass beads stood next to each tube with peas. | the temperature | the use of oxygen | the mass of the peas ;; the age of the peas | the tubes with glass beads | the peas at 10 °C ;; the peas at 20 °C ;; the peas at 30 °C
""")
# ================= 4.1 signals =================
sets1("l41_stage", 1, """
reception of a signal : a hormone binds to a protein of the membrane ; a steroid joins its receptor in the cytosol ; a receptor changes its shape when a ligand fits it
transduction of a signal : one kinase adds phosphate groups to the next ; cyclic AMP spreads through the cytosol ; a G protein turns on an enzyme
response of the cell : a gene is switched on ; glycogen is broken down to glucose ; the cell begins to divide
end of a signal : a phosphatase removes phosphate groups ; the ligand leaves the receptor ; cyclic AMP is broken down
""", "Which event belongs to this: {}?", "Which event does **not** belong to this: {}?", "To which part of signaling does this belong: {}?")
sets1("l41_dist", 1, """
signals through direct contact : plant cells pass molecules through plasmodesmata ; an immune cell touches a fragment shown by another cell ; ions pass through gap junctions of the heart
signals to close neighbors : growth factors act on cells of the same wound ; a neurotransmitter crosses a synapse ; histamine acts near the place of an injury
signals over a long distance : insulin travels in the blood from the pancreas to the muscles ; epinephrine from the adrenal glands reaches the heart ; growth hormone from the pituitary gland acts on the bones
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", None)
sets1("l41_lig", 2, """
signals whose receptors are inside the cell : testosterone ; estrogen ; cortisol
signals whose receptors are on the cell surface : insulin ; epinephrine ; glucagon ; a protein growth factor
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", None)
terms1("l41_term", 1, """
ligand = a signal molecule that binds to a receptor
receptor = a protein that recognizes a certain signal molecule
second messenger = a small molecule that spreads the signal inside the cell
kinase = an enzyme that adds a phosphate group to a protein
phosphatase = an enzyme that removes a phosphate group from a protein
G protein = a membrane protein that is switched on when it binds GTP
adenylyl cyclase = an enzyme that turns ATP into cyclic AMP
signal transduction = the passing of a signal from the receptor to its target in the cell
apoptosis = the death of a cell according to a program
quorum sensing = the way bacteria respond to the number of their neighbors
""")
deck1("l41_deck", 2, """
Epinephrine makes liver cells release glucose, but it does not act on some other cells. Why? | Those cells have no receptor for it | Those cells have no DNA ;; Epinephrine is destroyed in the blood ;; Those cells have no membranes | Only a cell with the right receptor can respond.
The same hormone speeds up the heart and relaxes the muscles of the airways. How is this possible? | The cells have different proteins after the receptor | The hormone changes its formula in each organ ;; The cells have different genes ;; The hormone enters only one of them | The same signal can lead to different responses.
Why can one molecule of a hormone lead to the release of millions of molecules of glucose? | Each enzyme of the cascade turns on many others | The hormone is copied like DNA ;; The hormone turns into glucose ;; Each step uses up the previous protein | This is amplification.
A hormone that is a large protein acts on a cell. Where does it bind? | On the outer surface of the membrane | To DNA in the nucleus ;; To ribosomes in the cytosol ;; Inside the mitochondria | It cannot pass through the lipid bilayer.
Steroid hormones act more slowly than epinephrine, but for longer. Why? | They change which genes are used | They never enter the cell ;; They are destroyed in a second ;; They open ion channels | New proteins take time to make, and then they work for a long time.
A mutation keeps a G protein bound to GTP all the time. What happens? | The cell acts as if the signal never ends | The cell never responds to the signal ;; The receptor disappears ;; The ligand cannot bind any more | The G protein switches itself off when it turns GTP into GDP.
Cholera toxin keeps the level of cyclic AMP in gut cells high. Chloride ions leave the cells. What follows? | Water leaves the cells by osmosis, and the person loses much water | Water enters the cells, and they burst ;; The cells stop losing ions ;; The blood takes in more water from the gut | Water follows the ions.
A drug has the same shape as a ligand but does not turn the receptor on. What does it do? | It blocks the signal | It makes the signal stronger ;; It destroys the cell ;; It turns into a second messenger | It takes the place of the ligand.
Caffeine slows down the enzyme that breaks down cyclic AMP. What does this do to a signal that uses it? | The response lasts longer | The response ends sooner ;; The receptor is destroyed ;; The ligand is not released | The second messenger stays in the cell for a longer time.
Bacteria begin to glow only when there are many of them. How do they know their number? | They release a signal molecule and sense its concentration | They see each other ;; They count their divisions ;; They share one nucleus | It is quorum sensing.
A cell has a receptor that is an ion channel. What happens first when the ligand binds? | The channel opens, and ions flow down their gradient | A gene is copied ;; The ligand enters the nucleus ;; The channel pumps ions against their gradient | The charge on the two sides of the membrane changes at once.
Similar signaling proteins are found in yeast and in humans. What does this suggest? | They come from a common ancestor | Yeast got them from humans ;; They appeared by chance twice ;; All living things need hormones | Conserved pathways are evidence of common ancestry.
""")
facts1("l41_fact", 1, "cell signaling", """
+ A cell responds only to signals for which it has receptors.
+ A ligand changes the shape of its receptor.
+ Phosphorylation can switch a protein on or off.
+ A cascade of enzymes amplifies a signal.
+ Steroid hormones can cross the cell membrane.
+ The response of a cell can be a change in the activity of its genes.
+ A mutation in a receptor can stop the response of the cell.
- Every hormone acts on all the cells of the body.
- Protein hormones pass freely through the membrane.
- A signal becomes weaker at every step of a cascade of kinases.
- Kinases remove phosphate groups from proteins.
- A receptor binds any molecule that comes close.
- Cyclic AMP is a hormone that travels in the blood from one organ to another.
- Plants and bacteria have no cell signaling.
""")
@tpl("l41_amp", 2)
def _(R):
    a, b, c = R.choice([5, 10, 20, 50, 100]), R.choice([10, 20, 50, 100]), R.choice([10, 20, 50, 100]); w = R.randrange(3); s = f"One bound receptor turns on {a} G proteins, and each of them leads to one active enzyme. Each enzyme makes {b} molecules of cyclic AMP"
    if w == 0: return whole(R, s + ". How many molecules of cyclic AMP are made because of one bound receptor?", a * b, [a + b, b, 10 * a * b], f"${a} \\cdot {b} = {a * b}$.")
    if w == 1: return whole(R, s + f", and every {c // 5} of them turn on one kinase. How many kinases are switched on because of one bound receptor?", a * b * 5 // c, [a * b, a * b * c, a + b + c], f"${a} \\cdot {b} = {a * b}$ molecules of cyclic AMP, and $\\frac{{{a * b}}}{{{c // 5}}} = {a * b * 5 // c}$.") if a * b * 5 % c == 0 and c > 5 else None
    k = R.choice([2, 3, 4, 5]); return whole(R, s + f". A mutation makes each enzyme {k} times slower, so it makes only {n_(F(b, k))} molecules. By how many molecules does the amount of cyclic AMP fall?", a * b - a * b // k, [a * b // k, b - b // k, a * b], f"${a * b} - {a * b // k} = {a * b - a * b // k}$.") if b % k == 0 else None
@tpl("l41_logic", 3)
def _(R):
    """A chain of proteins with activation and inhibition; one of them is broken."""
    n = R.choice([3, 4]); nm = R.sample(list("PQRSTVWXZ"), n); sg = [R.choice([1, 1, -1]) for _ in range(n - 1)]; i = R.randrange(n); kind = R.choice([0, 1]); sig = R.choice([0, 1]); val = [sig]
    if i == 0: val[0] = kind
    for j in range(1, n): val.append(kind if j == i else (val[-1] if sg[j - 1] > 0 else 1 - val[-1]))
    ss = [f"A hormone switches on protein {nm[0]}."] + [f"Active {nm[j]} switches {nm[j + 1]} {'on' if sg[j] > 0 else 'off'}" + (", and without it " + nm[j + 1] + " is on." if sg[j] < 0 else ".") for j in range(n - 1)]; norm = [sig]
    for x in sg: norm.append(norm[-1] if x > 0 else 1 - norm[-1])
    st = f"Active {nm[-1]} starts cell division. A mutation makes {nm[i]} {'always active' if kind else 'never active'}. There is {'much of the' if sig else 'no'} hormone."; y = val[-1]; ch = norm[-1] != y
    f = lambda a, b: f"{'Yes' if a else 'No'}, and this is {'different from' if b else 'the same as in'} a normal cell"
    return mc(" ".join(ss) + " " + st + " Does the cell divide?", f(y, ch), [f(a, b) for a in (0, 1) for b in (0, 1) if (a, b) != (y, ch)], "In the mutant: " + ", ".join(f"{a} is {'on' if v else 'off'}" for a, v in zip(nm, val)) + f". In a normal cell {nm[-1]} would be {'on' if norm[-1] else 'off'}.")
errb1("l41_err", 2, """
Cells got a hormone together with one of three drugs, and the level of cyclic AMP was measured. | level of cyclic AMP | pmol | hormone only ;; with drug A ;; with drug B ;; with drug C | 5, 95
Cells of four lines got the same dose of a growth factor, and their divisions were counted. | number of divisions | - | normal cells ;; line 1 ;; line 2 ;; line 3 | 10, 90
""")
labs1("l41_lab", 2, """
Liver cells got epinephrine in doses of 0, 1, 10, and 100 nM, and the glucose that they released was measured. | the dose of epinephrine | the amount of glucose released | the number of cells ;; the temperature | the cells without epinephrine | the cells with 1 nM of epinephrine ;; the cells with 10 nM of epinephrine ;; the cells with 100 nM of epinephrine
Yeast cells of one mating type were put into a medium with 0, 1, 5, and 20 units of a signal molecule of the other type. The share of cells that changed their shape was counted. | the amount of the signal molecule | the share of cells that changed their shape | the temperature of the medium ;; the time of the experiment | the yeast without the signal molecule | the yeast with 1 unit ;; the yeast with 5 units ;; the yeast with 20 units
""")
# ================= 4.2 feedback =================
sets1("l42_type", 1, """
negative feedback : sweating when the body gets too hot ; release of insulin after a meal ; shivering in the cold ; release of glucagon during a fast ; a thermostat that turns the heater off when it is warm
positive feedback : contractions of birth that release more oxytocin ; ripening fruit that gives off ethylene and ripens its neighbors ; clotting of blood in which platelets call more platelets ; sucking of a baby that leads to more milk ; sodium channels of a neuron that open more sodium channels
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", None)
terms1("l42_term", 1, """
homeostasis = keeping the conditions inside an organism steady
negative feedback = a response that brings a value back toward its usual level
positive feedback = a response that makes the first change even greater
set point = the level around which a value is kept
effector = an organ or cell that carries out the response
sensor = a part of the body that notices a change
insulin = a hormone that lowers the level of glucose in the blood
glucagon = a hormone that raises the level of glucose in the blood
ADH = a hormone that makes the kidneys save water
""")
deck1("l42_deck", 2, """
A person drinks no water on a hot day, and the level of ADH rises. What do the kidneys do? | They take back more water, and the urine is concentrated | They take back less water, and the urine is dilute ;; They stop working ;; They give off more glucose | When the amount of water is normal again, the release of ADH falls: this is negative feedback.
In a type of diabetes cells of the pancreas do not make insulin. What is the blood like after a meal? | Its level of glucose stays high | Its level of glucose falls below normal ;; It contains no glucose ;; It contains too much insulin | Without insulin most cells do not take up glucose.
Why does positive feedback usually need an outside event to stop it? | Each step makes the change greater | Each step makes the change smaller ;; It does not depend on signals ;; It keeps values at a set point | The birth of the child ends the contractions.
A thyroid hormone lowers the release of the hormone that stimulates the thyroid. The thyroid is removed. What happens to the stimulating hormone? | Its level rises | Its level falls to zero ;; Its level does not change ;; It turns into the thyroid hormone | Nothing holds it back any more.
What would happen if sweating made the body even hotter? | The temperature would move farther and farther from the set point | The temperature would return to the set point faster ;; The temperature would not change ;; Sweating would stop at once | That would be positive feedback.
One ripe apple is put into a box of green ones, and they ripen faster. Which kind of regulation is it? | Positive feedback, because the gas ethylene causes the release of more ethylene | Negative feedback, because the gas ethylene stops its own release ;; Homeostasis, because the apples keep their color ;; No feedback, because fruit has no signals | The change grows from fruit to fruit.
Blood vessels of the skin widen when the body is hot. How does it help? | More heat is given off through the skin | Less heat is given off through the skin ;; The heart stops faster ;; The blood makes more glucose | It brings the temperature back down.
Blood pressure falls after a wound, and the heart beats faster. Which kind of regulation is it? | Negative feedback, because the pressure rises back | Positive feedback, because the pressure rises back ;; Positive feedback, because the pressure falls even more ;; No feedback, because the heart is a muscle | The response works against the first change.
Insulin is injected into a healthy animal that has not eaten. Which hormone will its body release? | Glucagon | Insulin ;; Oxytocin ;; ADH only | The level of glucose falls, and glucagon raises it.
Which change would make the body temperature settle at a higher level, as in a fever? | A higher set point in the brain | A lower set point in the brain ;; Loss of all sensors ;; A lack of glucose | The body shivers until the new level is reached.
""")
facts1("l42_fact", 1, "feedback in living things", """
+ Negative feedback works against a change.
+ Positive feedback makes a change stronger.
+ Insulin and glucagon have opposite effects.
+ Homeostasis is kept mostly by negative feedback.
+ A healthy level of glucose goes up and down a little around a set point.
+ Blood clotting includes positive feedback.
+ Plants use feedback as well, for example when fruit ripens.
- Negative feedback is always harmful to the body.
- Positive feedback keeps a value near its set point.
- Glucagon lowers the level of glucose in the blood.
- Homeostasis means that nothing in the body ever changes.
- Birth is controlled by negative feedback of oxytocin.
- Insulin is released when the level of glucose is low.
- Only animals have feedback.
""")
@tpl("l42_loop", 3)
def _(R):
    n = R.choice([2, 3, 4]); nm = R.sample(["A", "B", "C", "D", "E", "K", "M", "P"], n); sg = [R.choice([1, 1, -1]) for _ in range(n)]; neg = math.prod(sg) < 0; v = {1: ["stimulates", "raises the level of", "switches on"], -1: ["inhibits", "lowers the level of", "switches off"]}; x = R.choice([0, 1]); th = R.choice(["Hormone", "Substance", "Protein"])
    s = " ".join(f"{th} {nm[j]} {R.choice(v[sg[j]])} {th.lower()} {nm[(j + 1) % n]}." for j in range(n)); k = sg.count(-1)
    if x: return mc(s + " Which kind of regulation is it?", "Negative feedback" if neg else "Positive feedback", ["Positive feedback" if neg else "Negative feedback", "There is no feedback, because the chain is not closed", "It cannot be feedback with so many steps"], f"Follow an increase of {nm[0]} around the loop. There {'is' if k == 1 else 'are'} {k} inhibiting step{'' if k == 1 else 's'}, so {nm[0]} is {'lowered' if neg else 'raised even more'} in the end.")
    return mc(s + f" The level of {nm[0]} suddenly rises. What does the loop do to {nm[0]}?", "It brings the level back down" if neg else "It raises the level even more", ["It raises the level even more" if neg else "It brings the level back down", "It has no effect on the level", f"It turns {nm[0]} into {nm[1]}"], f"Each inhibiting step turns the direction of the change around, and there {'is' if k == 1 else 'are'} {k} of them. An {'odd' if neg else 'even'} number gives {'negative' if neg else 'positive'} feedback.")
@tpl("l42_diab", 2)
def _(R):
    i = R.randrange(4); g = [R.randint(82, 98), R.randint(190, 280), R.randint(180, 260), R.randint(38, 55)][i]; s = [R.randint(6, 12), R.randint(0, 2), R.randint(28, 45), R.randint(40, 70)][i]; nm = ["The person is healthy", "The pancreas does not make enough insulin", "The cells do not respond to insulin", "The pancreas releases too much insulin"]
    return mc(f"Blood is tested before breakfast. The usual values are 70–100 mg/dL of glucose and 5–15 units of insulin.\n\n| value | result |\n|---|---|\n| glucose | {g} mg/dL |\n| insulin | {s} units |\n\nWhich explanation fits best?", nm[i], [x for k, x in enumerate(nm) if k != i], ["Both values are in the usual range.", "The level of glucose is high, and there is almost no insulin, as in type 1 diabetes.", "There is much insulin, but the level of glucose is still high, as in type 2 diabetes.", "Much insulin makes the cells take up too much glucose, and its level in the blood falls."][i])
@tpl("l42_gluc", 2)
def _(R):
    hi = R.random() < .5; g = R.randint(135, 190) if hi else R.randint(60, 72); c = R.choice(["An hour after a large meal", "After a glass of sweet juice", "Soon after a dessert"] if hi else ["After a day without food", "After a long run", "Early in the morning after a day of fasting"]); w = R.randrange(3); a, b = ("Insulin", "Glucagon") if hi else ("Glucagon", "Insulin"); s = f"{c} the blood of a healthy person contains {g} mg/dL of glucose. The usual level is about 90. "
    if w == 0: return mc(s + "Which hormone is released more than usual?", f"{a}, which {'lowers' if hi else 'raises'} the level", [f"{b}, which {'raises' if hi else 'lowers'} the level", f"{a}, which {'raises' if hi else 'lowers'} the level", "Neither of them, because the level is not regulated"], "The response works against the change. It is negative feedback.")
    if w == 1: return mc(s + "What does the liver do?", "Stores glucose as glycogen" if hi else "Breaks glycogen down to glucose", ["Breaks glycogen down to glucose" if hi else "Stores glucose as glycogen", "Turns glucose into oxygen", "Stops taking part in the regulation"], f"The signal is {a.lower()}.")
    return mc(s + f"What is expected in the next hour or two?", f"The level will {'fall' if hi else 'rise'} toward 90", [f"The level will {'rise' if hi else 'fall'} farther from 90", f"The level will stay at {g}", "The level will become zero"], "Negative feedback brings the level back to the set point.")
rates1("l42_rates", 2, """
Insulin is injected into a mouse with diabetes. | level of glucose | mg/dL | min | 10 | 4, 5, 6, 8 | 300
A person does not eat, and the liver breaks down its glycogen. | amount of glycogen in the liver | g | h | 2 | 3, 4, 5, 6 | 90
""")
errb1("l42_err", 2, """
Mice with a high level of glucose got one of three drugs, and the level was measured after a day. | level of glucose | mg/dL | no drug ;; drug A ;; drug B ;; drug C | 80, 320
Rats drank a different amount of water for three days, and the level of ADH was measured. | level of ADH | pg/mL | usual amount ;; a little more ;; a little less ;; no water for a day+ | 2, 14
""")
# ================= 4.3 mitosis =================
sets1("l43_phase", 1, """
interphase : DNA is copied ; the cell grows and makes proteins ; the nucleolus can be seen in a nucleus with an envelope
prophase : chromosomes become short and thick and can be seen ; the spindle begins to form ; the nucleolus disappears
metaphase : chromosomes line up at the middle of the cell ; each chromosome is held by threads from both poles ; chromosomes are the easiest to count
anaphase : sister chromatids separate ; single chromosomes move to opposite poles ; the centromeres split
telophase : new nuclear envelopes form around two sets of chromosomes ; chromosomes unwind at the poles ; the spindle disappears
""", "What happens in {}?", "What does **not** happen in {}?", "In which phase does this happen: {}?")
deck1("l43_deck", 2, """
What is the result of mitosis? | Two nuclei with the same genes as the first one | Four nuclei with half the chromosomes ;; Two nuclei with half the chromosomes ;; Four nuclei with the same genes | The chromatids of each chromosome go to different cells.
A drug stops the building of microtubules. In which phase do the cells stop? | Metaphase | S phase ;; G₁ phase ;; Telophase | Without a full spindle the chromosomes cannot be pulled apart.
How does the division of the cytoplasm differ in plant and animal cells? | A plant cell builds a plate in the middle, and an animal cell is pinched in two | A plant cell is pinched in two, and an animal cell builds a plate ;; Plant cells never divide their cytoplasm ;; Animal cells build a wall of cellulose | The stiff wall of a plant cell cannot be pinched.
Why are the tips of roots used to study mitosis? | Many cells divide there | Cells there have no DNA ;; Cells there are the oldest ;; Cells there have no walls | Growth of the root comes from these cells.
What holds sister chromatids together until anaphase? | Proteins called cohesins | Peptide bonds between their bases ;; The nuclear envelope ;; Molecules of ATP | An enzyme cuts these proteins when all the chromosomes are attached.
In which phase does the amount of DNA in a cell double? | S phase | G₁ phase ;; G₂ phase ;; Anaphase | In anaphase only the number of separate chromosomes doubles.
What is mitosis used for in an adult human? | For replacing skin and blood cells | For making egg cells and sperm ;; For lowering the number of chromosomes ;; For mixing the genes of the parents | Sex cells are made by meiosis.
Single-celled organisms such as an amoeba divide by mitosis. What does it mean for them? | They reproduce, and the offspring have the same genes | They grow in size without reproducing ;; They form sex cells ;; They lose half of their DNA | It is asexual reproduction.
A cell goes through mitosis, but its cytoplasm does not divide. What is the result? | One cell with two nuclei | Two cells without nuclei ;; One cell with half the chromosomes ;; Four cells with one nucleus each | Skeletal muscle and some fungi have cells with many nuclei.
To what do the threads of the spindle attach on a chromosome? | To the kinetochore at the centromere | To the ends of the chromosome ;; To each gene ;; To the nucleolus | Each chromatid has its own kinetochore.
How does a cell of the skin compare with a nerve cell of the same person? | They have the same genes but use different ones | They have different genes ;; The nerve cell has half as many genes ;; The skin cell has no DNA | All of them come from one cell by mitosis.
""")
facts1("l43_fact", 1, "the cell cycle and mitosis", """
+ A cell spends most of the cell cycle in interphase.
+ DNA is copied before mitosis begins.
+ Sister chromatids carry copies of the same DNA.
+ In anaphase the number of separate chromosomes in the cell doubles for a short time.
+ The two cells after mitosis have the same genes.
+ The spindle is made of microtubules.
+ Mitosis is used for growth and for the repair of tissues.
- DNA is copied in metaphase.
- Mitosis gives cells with half the number of chromosomes.
- Homologous chromosomes pair up in mitosis.
- Interphase is a time in which the cell does nothing.
- The spindle is made of DNA.
- Chromosomes line up at the middle of the cell in telophase.
- Crossing over takes place in every mitosis.
""")
ORGN = [("onion", 16), ("fruit fly", 8), ("pea plant", 14), ("corn plant", 20), ("mouse", 40), ("human", 46), ("dog", 78), ("rice plant", 24), ("cat", 38), ("horse", 64), ("tomato plant", 24), ("rabbit", 44)]
@tpl("l43_num", 2)
def _(R):
    o, n = R.choice(ORGN); a = "an" if o[0] in "aeiou" else "a"; q = [(f"How many DNA molecules are there in the nucleus of a body cell of {a} {o} in G₁?", n, "before replication each chromosome is one molecule of DNA"), (f"How many DNA molecules are there in the nucleus of a body cell of {a} {o} in G₂?", 2 * n, "after replication each chromosome has two chromatids, and each is a molecule of DNA"), (f"How many chromatids are there in a body cell of {a} {o} in metaphase of mitosis?", 2 * n, "each chromosome still has two chromatids"), (f"How many chromosomes move to **each** pole in anaphase of mitosis in {a} {o}?", n, "each new cell gets the full set"), (f"How many chromosomes does a cell of {a} {o} have right after mitosis and division of the cytoplasm?", n, "mitosis keeps the number of chromosomes"), (f"How many centromeres are there in a body cell of {a} {o} in metaphase of mitosis, if each chromosome has one?", n, "the chromatids of a chromosome are still joined at one centromere")]
    s, v, e = R.choice(q); return whole(R, f"The body cells of {a} {o} have {n} chromosomes. " + s, v, [n // 2, n, 2 * n, 4 * n], f"The number is {v}, because {e}.")
@tpl("l43_time", 2)
def _(R):
    T_ = R.choice([12, 16, 18, 20, 24, 30]); N = R.choice([200, 240, 250, 300, 400, 500, 600, 1000]); ph = ["prophase", "metaphase", "anaphase", "telophase"]; c = [R.randint(6, 18) * N // 250, R.randint(3, 9) * N // 250, R.randint(2, 5) * N // 250, R.randint(3, 8) * N // 250]; i = R.randrange(4); w = R.randrange(3); inte = N - sum(c); o = R.choice(["an onion root tip", "a garlic root tip", "a culture of skin cells", "a fish embryo"])
    tb = f"Cells of {o} were counted under a microscope. The cell cycle takes {T_} hours.\n\n| phase | number of cells |\n|---|---|\n| interphase | {inte} |\n" + "\n".join(f"| {a} | {b} |" for a, b in zip(ph, c)) + "\n\n"
    if w == 0: v = F(c[i] * T_ * 60, N); return an(R, tb + f"About how many minutes does {ph[i]} take?", v, [F(c[i] * T_, N), F(c[i] * 60, N) * 10, F(c[i] * T_ * 60, sum(c)), v / 2], f"The share of cells in a phase is the share of the cycle that it takes: $\\frac{{{c[i]}}}{{{N}}} \\cdot {T_} \\cdot 60 = {n_(v)}$.", " min") if v == int(v) else None
    if w == 1: v = F(100 * sum(c), N); return an(R, tb + "What percent of the cells are in mitosis?", v, [F(100 * inte, N), v / 2, F(100 * sum(c[:3]), N), F(100 * sum(c), inte)], f"${' + '.join(map(str, c))} = {sum(c)}$, and $\\frac{{{sum(c)}}}{{{N}}} \\cdot 100\\% = {n_(v)}\\%$.", "%") if ok(v) else None
    m = c.index(min(c)); return mc(tb + "Which phase of mitosis is the shortest?", up(ph[m]), [up(x) for k, x in enumerate(ph) if k != m], "The fewer cells are caught in a phase, the less time it takes.") if c.count(min(c)) == 1 else None
errb1("l43_err", 2, """
Onion roots grew for two days in water with different substances. | share of cells in mitosis | % | water ;; substance A ;; substance B ;; substance C | 2, 20
Cells of a culture got different drugs for a day. | share of cells in mitosis | % | no drug ;; drug A ;; drug B ;; a drug that breaks the spindle+ | 2, 25
""")
labs1("l43_lab", 2, """
Roots of onions grew in water with 0, 5, 10, and 20 µg/mL of a protein from beans. The cells in mitosis were counted under a microscope. | the concentration of the protein | the share of cells in mitosis | the temperature ;; the age of the roots | the roots in water without the protein | the roots with 5 µg/mL of the protein ;; the roots with 10 µg/mL of the protein ;; the roots with 20 µg/mL of the protein
""")
# ================= 4.4 control of the cycle =================
terms1("l44_term", 1, """
checkpoint = a point at which the cell cycle waits for a signal to go on
cyclin = a protein whose amount rises and falls during the cell cycle
CDK = a kinase that works only together with a cyclin
growth factor = a protein from other cells that makes a cell divide
G₀ phase = a state in which the cell works but does not prepare to divide
proto-oncogene = a normal gene whose product makes cells divide
oncogene = a mutated gene that makes cells divide without a signal
tumor suppressor gene = a gene whose product stops division or repairs DNA
p53 = a protein that stops the cycle when DNA is damaged
metastasis = the spread of cancer cells to other parts of the body
apoptosis = the death of a damaged cell according to a program
contact inhibition = the stop of division when cells touch each other
""")
sets1("l44_check", 2, """
checkpoint at the end of G₁ : is the cell large enough to divide ; is the DNA undamaged before it is copied ; have growth factors arrived
checkpoint at the end of G₂ : has all the DNA been copied ; has the DNA been repaired after copying
checkpoint in metaphase : are all chromosomes attached to the spindle ; is each chromosome pulled from both poles
""", "What is checked at the {}?", "What is **not** checked at the {}?", None)
deck1("l44_deck", 2, """
Both copies of the gene for p53 are lost in a cell. What becomes more likely? | Division of cells with damaged DNA | Death of every damaged cell ;; A stop of the cycle in G₁ ;; Repair of all mutations | p53 normally stops the cycle or starts apoptosis.
One copy of a proto-oncogene mutates, and the cell begins to divide without signals. Why is one copy enough? | The mutant protein is active, and the normal copy cannot stop it | The normal copy is always lost as well ;; Cells have only one copy of each gene ;; The mutant protein is not made at all | It is like a gas pedal that is stuck.
Why must both copies of a tumor suppressor gene usually be damaged before the control is lost? | One working copy still makes the protein that stops division | One working copy makes the cell divide faster ;; The two copies are on the same chromosome ;; The genes work only in pairs | It is like a car with two brakes.
The amount of cyclin B falls sharply at the end of mitosis. Why? | It is broken down | It turns into DNA ;; Its gene is lost ;; It leaves the cell with the spindle | Without the cyclin the CDK stops, and the cell leaves mitosis.
The amount of CDK in a cell is steady, but its activity rises and falls. What explains it? | CDK is active only when it is bound to a cyclin | CDK is active only when it is bound to DNA ;; CDK is destroyed in every phase ;; CDK is made only in mitosis | The amount of cyclin changes during the cycle.
Normal cells in a dish stop when they cover the bottom in one layer. What do cancer cells do? | They go on dividing and pile up | They stop earlier ;; They die at once ;; They turn into normal cells | They have lost contact inhibition.
A cell in G₁ gets no growth factors. What is it most likely to do? | To go into the G₀ phase | To copy its DNA ;; To begin mitosis ;; To fuse with another cell | The checkpoint at the end of G₁ lets through only cells with a signal to divide.
Most nerve cells of an adult do not divide. In which state are they? | G₀ phase | S phase ;; G₂ phase ;; Metaphase | They work but have left the cell cycle.
A drug against cancer breaks the DNA of cells that divide. Why does hair fall out as well? | Cells of the hair roots divide often | Hair is made of cancer cells ;; Cells of the hair roots have no DNA ;; The drug is attracted to hair | The drug harms all cells that divide fast.
The fluid of a cell in mitosis is injected into a cell in interphase, and its chromosomes condense. What does this show? | The cytoplasm of a dividing cell contains signals that start mitosis | Mitosis is started by light ;; Chromosomes of interphase have no DNA ;; The injected cell copies its DNA a second time | The signal is the pair of a cyclin and a CDK.
During the development of a hand the cells between the fingers die. What is this process? | Apoptosis | Mitosis ;; Metastasis ;; Meiosis | The death of these cells is part of the program.
""")
facts1("l44_fact", 1, "the control of the cell cycle", """
+ Cyclins switch on kinases called CDKs.
+ A cell with damaged DNA can stop its cycle and repair it.
+ Many cancers begin with mutations in genes that control the cell cycle.
+ Growth factors come from outside the cell.
+ Apoptosis removes cells that could be dangerous.
+ Cells in G₀ do not prepare to divide.
+ Cancer cells often ignore contact with their neighbors.
- The amount of cyclins is the same during the whole cycle.
- A single mutation always leads to cancer.
- Tumor suppressor genes make cells divide faster.
- Checkpoints let every cell through.
- Cancer cells stop dividing when they touch each other.
- p53 speeds up the division of cells with damaged DNA.
- All the cells of an adult divide all the time.
""")
@tpl("l44_flow", 3)
def _(R):
    a = [R.randint(50, 62), R.randint(18, 28)]; a.append(100 - sum(a)); i = R.randrange(3); b = [[R.randint(84, 95), R.randint(2, 6)], [R.randint(20, 30), R.randint(58, 70)], [R.randint(8, 18), R.randint(4, 10)]][i]; b.append(100 - sum(b)); nm = ["Before the DNA is copied", "While the DNA is copied", "After the DNA is copied and before the cells divide"]; d = R.choice(["Drug X", "Drug Y", "A plant extract", "A new substance"]); cl = R.choice(["skin cells", "cancer cells", "liver cells", "cells of a hamster"])
    return mc(f"{d} was added to {cl} for a day. Then the amount of DNA in each cell was measured. A cell in G₁ has 1 unit of DNA.\n\n| amount of DNA | without the drug, % of cells | with the drug, % of cells |\n|---|---|---|\n| 1 unit | {a[0]} | {b[0]} |\n| between 1 and 2 units | {a[1]} | {b[1]} |\n| 2 units | {a[2]} | {b[2]} |\n\nAt which point does the drug stop the cells?", nm[i], [x for k, x in enumerate(nm) if k != i] + ["It does not stop them"], ["With the drug almost all cells have 1 unit, so they stay in G₁ and do not enter S phase.", "With the drug most cells have between 1 and 2 units: they have begun S phase and cannot finish it.", "With the drug most cells have 2 units: they have finished S phase but do not divide."][i])
@tpl("l44_grow", 2)
def _(R):
    T_ = R.choice([12, 18, 20, 24, 30]); k = R.choice([2, 3, 4, 5, 6]); N = R.choice([100, 200, 300, 500, 1000, 2000, 5000]); w = R.randrange(3); cl = R.choice(["cancer cells", "skin cells", "yeast cells", "cells of an embryo"])
    if w == 0: return whole(R, f"A culture has {N} {cl}, and each divides once every {T_} hours. How many cells will there be after {T_ * k} hours if none of them die?", N * 2 ** k, [N * 2 * k, N * 2 ** (k - 1), N * 2 ** (k + 1), N * k], f"That is {k} divisions: ${N} \\cdot 2^{k} = {N * 2 ** k}$.")
    if w == 1: return whole(R, f"A culture grew from {N} to {N * 2 ** k} {cl} in {T_ * k} hours. How long is one cell cycle if no cells died?", T_, [T_ * k // 2, F(T_ * k, 2 ** k), T_ * k, 2 * T_], f"$\\frac{{{N * 2 ** k}}}{{{N}}} = {2 ** k} = 2^{k}$, so there were {k} divisions: $\\frac{{{T_ * k}}}{{{k}}} = {T_}$ hours.", " hours")
    return whole(R, f"One cell with a cycle of {T_} hours lost control and began to divide. In how many hours will there be {2 ** (k + 3)} cells?", T_ * (k + 3), [T_ * 2 ** (k + 3), T_ * (k + 2), T_ * 2 * (k + 3), T_ * (k + 4)], f"${2 ** (k + 3)} = 2^{k + 3}$, so {k + 3} divisions are needed: ${k + 3} \\cdot {T_} = {T_ * (k + 3)}$.", " hours")
@tpl("l44_len", 2)
def _(R):
    T_ = R.choice([18, 20, 22, 24, 26, 30]); g1, s, g2, m = R.randint(5, 12), R.randint(6, 9), R.randint(3, 5), R.choice([1, 2]); g1 = T_ - s - g2 - m
    if g1 < 4: return None
    ph = {"G₁": g1, "S": s, "G₂": g2, "mitosis": m}; w = R.randrange(3)
    if w == 0: q = R.choice(list(ph)); o = [f"{k} takes {v} hour{'s' if v > 1 else ''}" for k, v in ph.items() if k != q]; return whole(R, f"The cycle of a cell takes {T_} hours. {up(o[0])}, {o[1]}, and {o[2]}. How long does {q} take?", ph[q], [T_ - ph[q], *[v for k, v in ph.items() if k != q]], f"${T_} - {T_ - ph[q]} = {ph[q]}$.", " hours")
    if w == 1: v = F(100 * (T_ - m), T_); return an(R, f"In a cell cycle G₁ takes {g1} hours, S takes {s}, G₂ takes {g2}, and mitosis takes {m}. What share of the cycle is interphase?", v, [F(100 * m, T_), F(100 * s, T_), F(100 * (g1 + g2), T_)], f"$\\frac{{{g1} + {s} + {g2}}}{{{T_}}} \\cdot 100\\% = {n_(v)}\\%$.", "%") if ok(v) else None
    return whole(R, f"In a cell cycle G₁ takes {g1} hours, S takes {s}, G₂ takes {g2}, and mitosis takes {m}. Cells get a labeled nucleotide for a few minutes, and only cells in S phase take it in. How many hours later do the first labeled cells enter mitosis?", g2, [s, s + g2, g1, g1 + s], f"The first ones were at the very end of S phase, so they only have to pass G₂: {g2} hours.", " hours")
errb1("l44_err", 2, """
Cells grew in dishes with different additions, and their number in a field of view was counted after three days. | number of cells | - | no growth factors ;; addition A ;; addition B ;; growth factors+ | 10, 120
Tumors of mice were measured after a month of treatment. | volume of the tumor | mm³ | no drug ;; drug A ;; drug B ;; drug C | 100, 900
""")
labs1("l44_lab", 2, """
Cells in a dish got 0, 1, 5, and 20 units of ultraviolet light. After an hour the amount of the protein p53 was measured. | the dose of ultraviolet light | the amount of p53 | the kind of cells ;; the time after the light | the cells without ultraviolet light | the cells with 1 unit of light ;; the cells with 5 units of light ;; the cells with 20 units of light
""")
