"""AP Biology, part 4: units 7-8 (evolution, ecology). English only."""
from .core import *
from .phys import n_, ok, an, ratio
from .bio_ap import *
pct = lambda v: n_(F(v) * 100)
# ================= 7.1 Hardy-Weinberg, selection, drift =================
@tpl("l71_hw", 2)
def _(R):
    """From the share of the recessive phenotype to everything else."""
    q = F(R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9]), 10) if R.random() < .7 else F(R.choice([1, 3, 1, 1, 1]), R.choice([20, 25, 50])); p = 1 - q; N = R.choice([100, 200, 400, 500, 1000, 2000, 10000]); w = R.randrange(5); a, b, o = R.choice([("gray", "black", "moths"), ("brown", "blue", "beetles"), ("long-tailed", "tailless", "mice"), ("striped", "plain", "snails"), ("red", "white", "flowers of one species"), ("rough", "smooth", "guinea pigs"), ("winged", "wingless", "flies")]); x = q * q * N
    if x.denominator > 1 or x < 1: return None
    s = f"A population is in Hardy–Weinberg equilibrium. {int(x)} of {N} {o} are {b}, and this trait is recessive. "; e = f"$q^2 = \\frac{{{int(x)}}}{{{N}}} = {n_(q * q)}$, so $q = {n_(q)}$ and $p = {n_(p)}$. "
    if w == 0: return an(R, s + "What is the frequency of the recessive allele?", q, [q * q, p, 2 * p * q, q / 2], e)
    if w == 1: return an(R, s + "What is the frequency of the dominant allele?", p, [q, p * p, 1 - q * q, 2 * p * q], e)
    if w == 2: v = 2 * p * q; return an(R, s + "What share of the population is heterozygous?", v, [p * q, p * p, 1 - q * q, q], e + f"$2pq = 2 \\cdot {n_(p)} \\cdot {n_(q)} = {n_(v)}$.")
    if w == 3:
        v = 2 * p * q * N; return whole(R, s + f"How many of these {N} are expected to carry the recessive allele and still be {a}?", int(v), [int(p * q * N), int(p * p * N), N - int(x), int(x)], e + f"$2pq \\cdot {N} = {n_(v)}$.") if v.denominator == 1 and (p * p * N).denominator == 1 else None
    v = p * p * N; return whole(R, s + "How many are expected to be homozygous for the dominant allele?", int(v), [N - int(x), int(2 * p * q * N), int(p * N), int(x)], e + f"$p^2 \\cdot {N} = {n_(v)}$.") if v.denominator == 1 and v >= 1 else None
@tpl("l71_count", 2)
def _(R):
    """Allele frequencies counted from genotypes, and the comparison with the expected numbers."""
    N = R.choice([50, 100, 200, 400, 500, 1000]); a = R.randrange(5, 80) * N // 100; h = R.randrange(5, 80) * N // 100; r = N - a - h
    if r < 2 or a < 2 or h < 2: return None
    p = F(2 * a + h, 2 * N); q = 1 - p; w = R.randrange(3); t = f"The genotypes of {N} {R.choice(['fish of one lake', 'mice of one island', 'plants of one meadow', 'beetles of one forest', 'people of one village', 'birds of one valley'])} were found: {a} AA, {h} Aa, and {r} aa. "
    if not ok(p, 4) or p == q: return None
    if w < 2: z, y = ("A", p) if w else ("a", q); return an(R, t + f"What is the frequency of allele {z}?", y, [1 - y, F(a if w else r, N), F((a if w else r) + h, N), F(h, N), F(round(100 * y * y), 100), F(round(200 * p * q), 100)], f"Each individual has two alleles: $\\frac{{2 \\cdot {a if w else r} + {h}}}{{2 \\cdot {N}}} = {n_(y)}$.")
    H = 2 * p * q * N; d = h - H
    if abs(d) < F(N, 10) or not ok(H, 5): return None
    return mc(t + "How does the number of heterozygotes compare with the one expected at Hardy–Weinberg equilibrium?", f"It is {'greater' if d > 0 else 'smaller'}: {h} instead of about {n_(F(round(H)))}", [f"It is {'smaller' if d > 0 else 'greater'}: {h} instead of about {n_(F(round(h + d)))}", "It is equal to the expected number", f"Nothing was expected, because allele a is {'rare' if q < F(1, 2) else 'common'}"], f"$p = {n_(p)}$, $q = {n_(q)}$, and $2pq \\cdot {N} = {n_(H)}$." + ("" if d > 0 else " A lack of heterozygotes appears, for example, when relatives mate."))
deck1("l71_deck", 2, """
Which of these is a condition of Hardy–Weinberg equilibrium? | The population is very large | The population is very small ;; Individuals choose partners like themselves ;; Individuals often arrive from other populations | There must also be no mutation, no gene flow, no selection, and random mating.
A storm kills most birds of an island regardless of their genes. Allele frequencies among those that survive differ from the earlier ones. What is this called? | The bottleneck effect | Natural selection ;; Gene flow ;; Convergent evolution | It is a kind of genetic drift. Chance plays the main role.
Ten lizards reach an empty island on a log. Their descendants have a rare allele much more often than the mainland population. What explains it? | The founder effect | Stabilizing selection ;; Gene flow from the mainland ;; Mutations caused by the sea | A small group carries only a random part of the alleles.
Pollen from a neighboring field brings a new allele into a population of wild plants. What is this? | Gene flow | Genetic drift ;; Natural selection ;; A new mutation | Gene flow makes populations more alike.
Babies of average weight survive more often than very small and very large ones. Which kind of selection is it? | Stabilizing | Directional ;; Disruptive ;; Artificial | The average stays the same, and the variation becomes smaller.
Birds with thin and with thick beaks find food, but those with medium beaks starve. Which kind of selection is it? | Disruptive | Stabilizing ;; Directional ;; Sexual | Both extremes have an advantage.
During dry years the average beak of finches becomes larger, because only hard seeds are left. Which kind of selection is it? | Directional | Disruptive ;; Stabilizing ;; Artificial | The average moves in one direction.
A peacock with a bright tail is caught by predators more often, but the trait does not disappear. Why? | Females choose such males | The trait helps to hide from predators ;; The trait appears by mutation in each male ;; Predators choose dull males | It is sexual selection. Fitness is measured by the number of offspring.
What does fitness mean in evolution? | The number of fertile offspring that an individual leaves | The strength of its muscles ;; The length of its life ;; The size of its body | A strong animal without offspring has zero fitness.
What changes in natural selection? | The share of alleles in a population | The genes of each individual during its life ;; The needs of each individual ;; The number of chromosomes in each cell | Individuals do not evolve. Populations do.
In which population does chance change allele frequencies the most? | In one of 20 individuals | In one of 2,000 individuals ;; In one of 200,000 individuals ;; Equally in all of them | Genetic drift is stronger in small populations.
Cheetahs are genetically almost identical. Why is this dangerous? | One disease could kill most of them | They have too many alleles ;; They cannot mutate ;; They must leave their habitat | Without variation there may be no individuals that resist it.
""")
facts1("l71_fact", 1, "natural selection and the genes of populations", """
+ Natural selection acts on phenotypes.
+ Genetic drift is stronger in small populations.
+ Gene flow makes two populations more similar.
+ Without variation there is nothing for natural selection to choose from.
+ In Hardy–Weinberg equilibrium allele frequencies do not change.
+ A trait that helps in one environment can be harmful in another.
+ Mutations create new alleles.
- Individuals evolve during their lives.
- Natural selection creates the mutations that are needed.
- Genetic drift always makes a population better adapted.
- Recessive alleles always disappear with time.
- The fittest individual is always the strongest one.
- Traits acquired by exercise are passed on to children.
- A population with selection stays in Hardy–Weinberg equilibrium.
""")
sets1("l71_type", 1, """
natural selection : dark moths survive better on dark bark ; bacteria with resistance survive an antibiotic ; fast antelopes escape from lions more often
genetic drift : a fire kills most plants of a meadow by chance ; a few birds start a population on an empty island ; a rare allele is lost in a small population when one animal falls into a river
gene flow : pollen is carried to a neighboring valley ; a young wolf joins a pack from another region ; fish swim into a lake through a new canal
artificial selection : people keep only the cows that give the most milk ; gardeners sow seeds of the largest pumpkins ; breeders cross dogs with the shortest legs
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "What is it an example of: {}?")
@tpl("l71_fit", 3)
def _(R):
    """Change of an allele frequency over years: which force is the most likely?"""
    i = R.randrange(3); yr = [0, 10, 20, 30, 40, 50]; big = R.choice([20000, 50000, 100000])
    if i == 0: v = [R.randint(6, 14)]; [v.append(v[-1] + R.randint(9, 15)) for _ in range(5)]; n = big
    elif i == 1:
        v = [R.randint(40, 60)]; [v.append(v[-1] + R.choice([-1, 1]) * R.randint(8, 20)) for _ in range(5)]; n = R.choice([12, 16, 20, 25]); d = [b - a for a, b in zip(v, v[1:])]
        if min(v) < 5 or max(v) > 95 or sum(a * b < 0 for a, b in zip(d, d[1:])) < 2: return None
    else: b = R.randint(25, 75); v = [b + R.choice([-1, 0, 0, 1]) for _ in range(6)]; n = big
    nm = ["Natural selection in favor of the allele", "Genetic drift", "No force changes the population noticeably"]
    return mc(f"The frequency of an allele was followed in an isolated population of {n} {R.choice(['mice', 'snails', 'beetles', 'lizards', 'voles', 'fish'])}.\n\n| generation | " + " | ".join(map(str, yr)) + " |\n|" + "---|" * 7 + "\n| frequency, % | " + " | ".join(map(str, v)) + " |\n\nWhat explains these data best?", nm[i], [x for k, x in enumerate(nm) if k != i] + ["Gene flow from other populations"], ["In a large population the frequency grows steadily in one direction, as it does under selection. The population is isolated, so there is no gene flow.", "The population is tiny, and the frequency jumps up and down without a direction. This is chance.", "The population is large, and the frequency hardly changes, as in Hardy–Weinberg equilibrium."][i])
@tpl("l71_relf", 2)
def _(R):
    """Relative fitness."""
    m = R.choice([5, 8, 10, 20, 25, 40, 50]); v = [m, R.randrange(1, m), R.randrange(1, m)]; o = ["AA", "Aa", "aa"]; R.shuffle(v); i = R.choice([k for k in range(3) if v[k] < m]); x = F(v[i], m)
    if len(set(v)) < 3 or not ok(x, 3): return None
    return an(R, f"In a population plants of genotype AA leave {v[0]} offspring on average, Aa leave {v[1]}, and aa leave {v[2]}. The fitness of the best genotype is taken as 1. What is the relative fitness of {o[i]}?", x, [F(v[i], sum(v)), 1 - x, x / 2, F(sorted(v)[1], m) if v[i] != sorted(v)[1] else F(sorted(v)[0], m)], f"The best genotype leaves {m} offspring: $\\frac{{{v[i]}}}{{{m}}} = {n_(x)}$.")
errb1("l71_err", 2, """
Light and dark moths were released in a forest with dark bark, and the moths caught again were counted. | share of moths caught again | % | light moths ;; light moths with a white spot ;; light moths with a yellow spot ;; dark moths+ | 8, 60
The depth of the beaks of finches was measured before and after a dry year in which only hard seeds were left. | depth of the beak | mm | two years before the dry year ;; a year before the dry year ;; just before the dry year ;; after the dry year+ | 8, 12
Fish from four lakes were measured at the same age. | length of the body | mm | lake 1 ;; lake 2 ;; lake 3 ;; lake 4 | 15, 60
""")
labs1("l71_lab", 2, """
Guppies were kept for ten generations in pools with 0, 1, 3, and 6 predators. Then the number of colored spots on the males was counted. | the number of predators | the number of spots on the males | the size of the pools ;; the kind of food | the pool without predators | the pool with 1 predator ;; the pool with 3 predators ;; the pool with 6 predators
""")
# ================= 7.2 evidence =================
sets1("l72_kind", 1, """
homologous structures : the wing of a bat and the arm of a human ; the flipper of a whale and the leg of a horse ; the front leg of a cat and the wing of a bird as limbs with the same bones
analogous structures : the wing of a butterfly and the wing of a bird ; the fin of a shark and the flipper of a dolphin as tools for swimming ; the eye of an octopus and the eye of a human
vestigial structures : the small hip bones of a whale ; the tailbone of a human ; the eyes of blind cave fish
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "What is it an example of: {}?")
terms1("l72_term", 1, """
homologous structures = parts of different species that come from one part of a common ancestor
analogous structures = parts that do the same work but appeared independently
vestigial structure = a part that has lost most of its former work
fossil = a trace or remains of an organism of the past
half-life = the time in which half of a radioactive substance decays
convergent evolution = the appearance of similar traits in unrelated species under similar conditions
divergent evolution = the growth of differences between species with a common ancestor
transitional form = an extinct organism with traits of two groups
biogeography = the study of where species live on Earth
""")
deck1("l72_deck", 2, """
Why are the small hip bones of whales evidence of evolution? | They show that the ancestors of whales had legs | They show that whales will grow legs soon ;; They show that whales need legs for swimming ;; They show that whales are fish | A part without its former work is a trace of the past.
The same genetic code is used by almost all living things. What does this support? | The common origin of all life | The independent origin of each species ;; The absence of mutations ;; The equal complexity of all organisms | It would be a strange chance if the same code had appeared many times.
Dolphins and sharks have a similar shape of the body. What explains it? | They adapted to fast swimming independently | They have a recent common ancestor with this shape ;; Dolphins are fish ;; Sharks passed their genes to dolphins | This is convergent evolution.
A fossil has feathers, teeth, and a long bony tail. Why is it important? | It joins traits of reptiles and birds | It shows that birds have no ancestors ;; It lived at the same time as humans ;; It proves that all reptiles can fly | It is a transitional form.
In layers of rock that have not been moved, where are the oldest fossils? | In the lowest layers | In the highest layers ;; Equally in all layers ;; Only on the surface | Each new layer covers the earlier ones.
Most mammals of Australia have pouches, and they are found almost nowhere else. What is the best explanation? | Australia was separated for a long time, and its mammals evolved on their own | Pouches appear in each animal that comes to Australia ;; Mammals with pouches cannot live in other climates ;; People brought them there | This is evidence from biogeography.
Embryos of fish, birds, and humans all have folds in the neck region at an early stage. What does this suggest? | They have a common ancestor | Humans turn into fish before birth ;; All embryos grow into the same animal ;; Birds breathe with gills as adults | Common stages of development were kept from the ancestor.
Insects became resistant to a poison within 20 years. What does this show? | Evolution can be observed today | Evolution ended long ago ;; The poison gave each insect new genes that it needed ;; Insects are not affected by selection | Resistant insects left more offspring.
Species on islands are usually most like the species of the nearest mainland. Why? | Their ancestors came from there | The climate of the two places is always the same ;; The islands were created later than all species ;; Species travel back to the mainland each year | Over time they changed in their new home.
Two species have the same broken gene with the same mutation in the same place. What is the best explanation? | They got it from a common ancestor | The gene is useful when it is broken ;; The mutation appeared in both because they needed it ;; The gene was never used by anyone | The chance that the same error appears twice is very small.
""")
facts1("l72_fact", 1, "the evidence of evolution", """
+ Homologous structures come from a common ancestor.
+ Analogous structures appear under similar conditions.
+ The fewer differences in DNA, the closer the relationship usually is.
+ Deeper layers of rock usually hold older fossils.
+ Vestigial structures remind us of the former way of life.
+ Transitional fossils show traits of two groups.
+ Evolution of bacteria can be seen within a human life.
- The wings of a butterfly and a bird come from the same part of a common ancestor.
- Fossils of all species are found in the same layers.
- Humans come from the chimpanzees that live today.
- Similar structures always mean a close relationship.
- Evolution has a goal, and humans are its end.
- Vestigial structures appear because an animal will need them in the future.
- DNA gives no information about relationships.
""")
@tpl("l72_half", 2)
def _(R):
    T_, u, el = R.choice([(5730, "years", "carbon-14"), (1300, "million years", "potassium-40"), (700, "million years", "uranium-235"), (100, "years", "a radioactive element"), (20, "thousand years", "a radioactive element"), (80, "thousand years", "a radioactive element")]); k = R.choice([1, 2, 3, 4, 5]); w = R.randrange(3); s = f"The half-life of {el} is {T_} {u}. "
    if w == 0: return whole(R, s + f"A sample contains $\\frac{{1}}{{{2 ** k}}}$ of its first amount. How old is it?", T_ * k, [T_ * 2 ** k, T_ * (k + 1), T_ * (k - 1) if k > 1 else T_ // 2, T_ // (k + 1)], f"$\\frac{{1}}{{{2 ** k}}} = (\\frac{{1}}{{2}})^{k}$, so {k} half-li{'ves have' if k > 1 else 'fe has'} passed: ${k} \\cdot {T_} = {T_ * k}$.", " " + u)
    if w == 1: v = F(100, 2 ** k); return an(R, s + f"What percent of the first amount is left after {T_ * k} {u}?", v, [100 - v, v / 2, v * 2, F(100, k + 1)], f"${k}$ half-li{'ves' if k > 1 else 'fe'}: $(\\frac{{1}}{{2}})^{k} = {n_(v)}\\%$.", "%") if ok(v, 4) else None
    m = R.choice([64, 96, 160, 320, 800]); v = m // 2 ** k; return whole(R, s + f"A layer of rock had {m} µg of it at the beginning. How much is left after {T_ * k} {u}?", v, [m // (k + 1), m - v, v // 2, 2 * v], f"The amount is halved {k} time{'s' if k > 1 else ''}: {' → '.join(str(m // 2 ** j) for j in range(k + 1))}.", " µg")
SP = ["a chimpanzee", "a dog", "a chicken", "a frog", "a tuna", "a fruit fly", "yeast"]
@tpl("l72_aa", 1)
def _(R):
    pr = R.choice(["a protein of respiration", "a protein of blood", "an enzyme found in all cells"]); nm = R.sample(list("ABCDE"), 4); v = sorted(R.sample(range(1, 48), 4)); w = R.randrange(3)
    if min(b - a for a, b in zip(v, v[1:])) < 3: return None
    pa = list(zip(nm, v)); z = pa[:]; R.shuffle(z); t = f"The number of amino acids in which {pr} of a newly found animal differs from the same protein of four other species:\n\n| species | " + " | ".join(a for a, _ in z) + " |\n|" + "---|" * 5 + "\n| differences | " + " | ".join(str(b) for _, b in z) + " |\n\n"; i = 0 if w != 1 else 3
    return mc(t + ["Which species is its closest relative?", "Which species is its most distant relative?", "With which species did it have a common ancestor the most recently?"][w], f"Species {pa[i][0]}", [f"Species {a}" for a, _ in pa if a != pa[i][0]], f"Differences collect with time. Species {pa[i][0]} has the {'fewest' if i == 0 else 'most'}: {pa[i][1]}.")
@tpl("l72_layer", 1)
def _(R):
    fs = R.sample(["a shell with ribs", "a fish with armor", "a fern", "a three-lobed sea animal", "a small horse", "a snail", "a shark tooth", "a cone", "a reptile with a sail"], 4); w = R.randrange(3); t = "Layers of rock in a cliff, from the top to the bottom, have not been moved or turned over.\n\n| layer | fossil |\n|---|---|\n" + "\n".join(f"| {j + 1} | {f} |" for j, f in enumerate(fs)) + "\n\n"
    if w == 2: a = R.choice([40, 60, 90, 120]); b = a + R.choice([30, 50, 80]); return mc(t + f"Volcanic ash above layer 2 is {a} million years old, and ash below layer 3 is {b} million years old. How old can the fossil in layer 2 be?", f"Between {a} and {b} million years", [f"Less than {a} million years", f"More than {b} million years", f"Exactly {b - a} million years"], "Each layer is older than those above it and younger than those below it.")
    i = 3 if w == 0 else 0; return mc(t + f"Which of these fossils is the {'oldest' if w == 0 else 'youngest'}?", up(fs[i]), [up(f) for f in fs if f != fs[i]], "New layers are laid on top of the older ones.")
errb1("l72_err", 2, """
The share of identical DNA was compared with human DNA for several regions of the genome. | share of identical nucleotides | % | species 1 ;; species 2 ;; species 3 ;; species 4 | 55, 95
""")
pct1("l72_pct", 2, """
In layers that are 50 million years old the teeth of an animal are {a} units high, and in layers that are 20 million years old they are {b} units high. | height of the teeth | +20, 25, 40, 50, 60
The mean length of the leg of a mammal in old layers is {a} mm, and in younger layers it is {b} mm. | length of the leg | 80, 120, 150, 200, 240, 300
A population of lizards had toe pads of {a} units on average. Fifteen years after another lizard had arrived, it had {b} units. | size of the toe pads | +100, 120, 150, 200
""")
# ================= 7.3 phylogeny =================
TRS = ["jaws", "lungs", "four limbs", "hair", "a shell around the egg", "feathers", "a placenta", "wings", "scales of skin", "a long tail"]
@tpl("l73_table", 2)
def _(R):
    """A table of nested traits: outgroup, closest pair, order of appearance."""
    sp = R.sample(list("KLMNPQRST"), 5); tr = R.sample(["a bony skeleton", "four limbs", "a thick skin", "warm blood", "a folded brain", "a curved claw", "a flat tail", "a striped back", "a third eyelid"], 4); rows = [[1 if j < i else 0 for j in range(4)] for i in range(5)]; z = list(zip(sp, rows)); R.shuffle(z); co = list(range(4)); R.shuffle(co); w = R.randrange(4)
    t = "Here + means that a species has a trait.\n\n| species | " + " | ".join(tr[c] for c in co) + " |\n|" + "---|" * 5 + "\n" + "\n".join(f"| {a} | " + " | ".join("+" if r[c] else "–" for c in co) + " |" for a, r in z) + "\n\n"
    if w == 0: return mc(t + "Which species is the outgroup?", f"Species {sp[0]}", [f"Species {x}" for x in sp[1:]], f"Species {sp[0]} has none of the derived traits that the others share.")
    if w == 1: return mc(t + "Which trait appeared first?", up(tr[0]), [up(x) for x in tr[1:]], "The trait that most of the species share appeared the earliest.")
    if w == 2: return mc(t + "Which trait appeared last?", up(tr[3]), [up(x) for x in tr[:3]], f"Only species {sp[4]} has it, so it appeared after that species had separated from the others.")
    i = R.choice([1, 2, 3]); return mc(t + f"Which species is the closest relative of species {sp[4]}?", f"Species {sp[3]}", [f"Species {x}" for x in sp[:3]] + ["All of them equally"], f"Species {sp[3]} and {sp[4]} share the largest number of derived traits.")
def newick(t): return t if isinstance(t, str) else "(" + ", ".join(newick(x) for x in t) + ")"
def leaves(t): return [t] if isinstance(t, str) else [y for x in t for y in leaves(x)]
@tpl("l73_tree", 2)
def _(R):
    """A tree in brackets: the closest relatives, common ancestors, a clade."""
    a, b, c, d, e = R.sample(list("ABCDEFGH"), 5); tr = R.choice([((((a, b), c), d), e), (((a, b), (c, d)), e), ((a, b), ((c, d), e))]); w = R.randrange(3); cl = []
    def walk(t):
        if isinstance(t, str): return
        cl.append(sorted(leaves(t))); [walk(x) for x in t]
    walk(tr); s = f"The relationships of five species are written in brackets: {newick(tr)}. Species that stand together in the innermost brackets have the most recent common ancestor. "; sub = [x for x in cl if 1 < len(x) < 5]
    anc = lambda x, y: min(len(k) for k in cl if x in k and y in k)
    if w == 0:
        x = R.choice([a, b]); y = b if x == a else a; return mc(s + f"Which species is the closest relative of {x}?", y, [z for z in (c, d, e)] + ["All of them equally"], f"{x} and {y} stand in the innermost brackets.")
    if w == 1:
        g = R.choice(sub); bad = [sorted(R.sample([a, b, c, d, e], len(g))) for _ in range(12)]; bad = [x for x in {tuple(z): z for z in bad}.values() if x not in cl]; f = lambda v: ", ".join(v[:-1]) + (" and " if len(v) == 2 else ", and ") + v[-1]
        return mc(s + "Which group is a clade, that is, an ancestor with all its descendants?", f(g), [f(x) for x in bad[:3]], "A clade is everything inside one pair of brackets.") if len(bad) >= 3 else None
    x, y, z = R.sample([a, b, c, d, e], 3); p, q = anc(x, y), anc(x, z)
    ca = lambda m, n: [k for k in cl if m in k and n in k][-1]
    if ca(x, y) == ca(x, z): r = f"Equally close to {y} and {z}"
    else: r = f"Closer to {y} than to {z}" if set(ca(x, y)) < set(ca(x, z)) else f"Closer to {z} than to {y}"
    o = [f"Closer to {y} than to {z}", f"Closer to {z} than to {y}", f"Equally close to {y} and {z}"]; return mc(s + f"What can be said about species {x}?", r, [k for k in o if k != r] + ["Nothing, because the brackets do not show any common ancestors"], "Compare the smallest brackets that contain each pair. The smaller they are, the more recent the common ancestor.")
@tpl("l73_dist", 3)
def _(R):
    """A distance matrix built from a clock-like tree."""
    nm = R.sample(list("ABCDEFGH"), 4); t1, t2, t3 = sorted(R.sample(range(2, 30), 3)); 
    if t2 - t1 < 3 or t3 - t2 < 3: return None
    bal = R.random() < .5; D = {}; a, b, c, d = nm
    if bal: D = {(a, b): t1, (c, d): t2, (a, c): t3, (a, d): t3, (b, c): t3, (b, d): t3}; r = f"(({a}, {b}), ({c}, {d}))"; o = [f"((({a}, {b}), {c}), {d})", f"(({a}, {c}), ({b}, {d}))", f"(({a}, {d}), ({b}, {c}))"]
    else: D = {(a, b): t1, (a, c): t2, (b, c): t2, (a, d): t3, (b, d): t3, (c, d): t3}; r = f"((({a}, {b}), {c}), {d})"; o = [f"(({a}, {b}), ({c}, {d}))", f"((({a}, {c}), {b}), {d})", f"((({a}, {b}), {d}), {c})"]
    g = lambda x, y: 0 if x == y else 2 * D.get((x, y), D.get((y, x), 0)); z = sorted(nm); t = "The number of differences in one gene between four species:\n\n| | " + " | ".join(z) + " |\n|" + "---|" * 5 + "\n" + "\n".join(f"| **{x}** | " + " | ".join(str(g(x, y)) if z.index(x) <= z.index(y) else "" for y in z) + " |" for x in z) + "\n\n"
    return mc(t + "Which tree fits these data best? Species with the most recent common ancestor stand together in brackets.", r, o, f"The fewest differences, {2 * t1}, are between {a} and {b}, so they are the closest. " + (f"Then come {c} and {d} with {2 * t2}, and the two pairs differ from each other by {2 * t3}." if bal else f"{c} differs from both of them by {2 * t2}, and {d} differs from all by {2 * t3}."))
@tpl("l73_clock", 2)
def _(R):
    r = R.choice([2, 3, 4, 5, 6, 8, 10]); per = R.choice([5, 10, 20, 50, 100]); k = R.choice([2, 3, 4, 5, 6, 7, 8]); w = R.randrange(2); g = R.choice(["a gene", "a protein of blood", "a mitochondrial gene", "a gene of an enzyme"]); s = f"In {g} of two lines that have separated, {r} differences collect every {per} million years. "
    if w: return whole(R, s + f"How many differences are expected between species that separated {k * per} million years ago?", k * r, [k * per // r, r * per, (k - 1) * r, k + r], f"$\\frac{{{k * per}}}{{{per}}} \\cdot {r} = {k * r}$.")
    return whole(R, s + f"Two species have {k * r} differences. How long ago did they have a common ancestor?", k * per, [k * r, k * r * per, (k + 1) * per, k * per // 2], f"$\\frac{{{k * r}}}{{{r}}} \\cdot {per} = {k * per}$ million years.", " million years")
deck1("l73_deck", 2, """
What does a branching point on a phylogenetic tree show? | A common ancestor of the species after it | The extinction of a species ;; The place where the species live ;; A cross between two species | From this ancestor the lines went separate ways.
Two branches of a tree are turned around their common point, and nothing else is changed. What happens to the relationships? | They stay the same | The species at the top becomes older ;; The species become closer relatives ;; The outgroup changes | Only the order of branching matters.
Traits of a bird and a bat suggest that they are close, but their DNA suggests that they are not. Which data are usually more reliable? | DNA, because wings can appear independently | Wings, because they can be seen ;; Neither, because evolution cannot be studied ;; Wings, because DNA never changes | Similar conditions lead to similar shapes.
What is a shared derived trait? | A trait that appeared in a common ancestor and is found in its descendants | A trait that all living things have ;; A trait that only one species has ;; A trait that appeared in different lines independently | Such traits are used to build trees.
Why is an outgroup used when a tree is built? | To see which traits are older | To make the tree longer ;; To find out which species is the best ;; To exclude DNA from the data | Traits that the outgroup also has appeared earlier.
Of two possible trees one needs 5 changes of traits, and the other needs 9. Which one is usually chosen? | The one with 5 changes | The one with 9 changes ;; Both, because they are equal ;; Neither, because traits never change | This is the principle of parsimony.
What does it mean that phylogenetic trees are hypotheses? | They can be changed when new data appear | They are invented without any data ;; They can never be tested ;; They are proven for all time | New DNA data have changed many trees.
To which group are fungi more closely related? | To animals | To plants ;; To bacteria ;; To archaea | DNA shows this, though fungi do not move.
Birds are placed inside the group of reptiles on modern trees. Why? | Birds and crocodiles have a more recent common ancestor than crocodiles and lizards | Birds have cold blood ;; Birds lay eggs, and no other animals do ;; Birds turned into crocodiles | A clade must include all the descendants of an ancestor.
A sequence of a gene that changes slowly is used to compare bacteria with humans. Why not one that changes fast? | A fast gene would have changed beyond recognition | A fast gene is found only in humans ;; A slow gene has no mutations at all ;; A fast gene shows only recent living conditions | For close species, in contrast, fast genes are useful.
""")
facts1("l73_fact", 1, "phylogenetic trees", """
+ A phylogenetic tree shows a hypothesis about relationships.
+ Species with a more recent common ancestor are more closely related.
+ A clade includes an ancestor and all its descendants.
+ DNA and fossils can be used to build trees.
+ Turning branches around their common point does not change the relationships.
+ An outgroup separated earlier than the other species.
+ New data can change a tree.
- The species at the top of a tree is the most developed one.
- A branching point shows a species that lives today.
- The closer the names stand on the page, the closer the species always are.
- Trees show how complex organisms are.
- An outgroup is the closest relative of each species in the tree.
- Analogous traits are the best evidence of a close relationship.
- Species that stand side by side on a tree always have a common ancestor that is still alive.
""")
# ================= 7.4 speciation =================
sets1("l74_bar", 2, """
barriers before fertilization : two kinds of frogs sing different songs ; two kinds of plants bloom in different months ; pollen of one plant cannot grow on the flower of another ; insects live on different trees and never meet
barriers after fertilization : a mule is strong but has no offspring ; hybrid seeds do not sprout ; embryos of two kinds of frogs die early ; children of hybrids are weak and die young
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", None)
sets1("l74_type", 2, """
allopatric speciation : a new river divides a population of mice ; a glacier separates two groups of fish ; a few birds are carried by wind to a distant island
sympatric speciation : a plant with a double set of chromosomes appears in a field ; flies in one garden begin to lay eggs on apples and no longer on hawthorn ; fish in one lake choose partners of different colors
""", "Which of these can begin {}?", "Which of these is **not** an example of the beginning of {}?", None)
terms1("l74_term", 1, """
biological species = a group whose members can have fertile offspring with each other
allopatric speciation = the appearance of species when populations are separated by a barrier on the ground
sympatric speciation = the appearance of species without separation in space
reproductive isolation = a state in which two groups cannot have fertile offspring together
adaptive radiation = the fast appearance of many species from one ancestor in different conditions
polyploidy = the presence of more than two sets of chromosomes
punctuated equilibrium = long periods without changes broken by short periods of fast change
gradualism = slow and steady change of species
extinction = the disappearance of a species
hybrid = the offspring of two different species or varieties
""")
deck1("l74_deck", 2, """
Two populations of squirrels were divided by a canyon 10 thousand years ago. Now they do not mate even when they are put together. What are they? | Two species | Two populations of one species ;; One hybrid ;; A polyploid species | They are isolated in reproduction.
What must stop for one species to split into two? | Gene flow between the populations | Mutations in both populations ;; Natural selection in both populations ;; Growth of both populations | As long as genes are exchanged, the populations stay similar.
A plant with four sets of chromosomes appears among plants with two sets. Why can it become a new species at once? | Its offspring with the old plants have three sets and are usually sterile | It can no longer carry out photosynthesis ;; It grows on another continent ;; It has no genes in common with the old plants | Three sets cannot form proper pairs in meiosis.
Why is a mule usually sterile? | The chromosomes of its parents cannot form proper pairs in meiosis | It has no sex organs ;; It lives only a few days ;; It has too few cells | A horse has 64 chromosomes and a donkey has 62.
After dinosaurs died out, many new kinds of mammals appeared quickly. Why? | Many niches became free | Mammals learned to fly ;; Mutations stopped in other groups ;; The dinosaurs turned into mammals | It is adaptive radiation.
Finches of several islands come from one ancestor but have different beaks. What caused the differences? | Selection by different food and isolation of the islands | The wish of the birds to eat other food ;; Exchange of genes between all islands ;; The same conditions on all islands | It is a classical example of adaptive radiation.
Two kinds of fireflies live in one meadow but flash in different rhythms. Which barrier separates them? | Behavior | Geography ;; Sterility of hybrids ;; The structure of their chromosomes | Females answer only the rhythm of their own kind.
The concept of a biological species cannot be used for some organisms. For which ones? | For bacteria and fossils | For birds and mammals ;; For flowering plants only ;; For insects only | It needs to be known if they mate and have fertile offspring.
In the fossil record a snail did not change for 5 million years and then changed a lot in 50 thousand years. Which model does this fit? | Punctuated equilibrium | Gradualism ;; Genetic equilibrium ;; Artificial selection | Long quiet periods are broken by quick changes.
The water clears in a lake where fish choose partners by color, and then it becomes muddy. Two species begin to mix. Why? | The fish no longer see the colors | The fish have lost their genes for color ;; The fish need more oxygen ;; The chromosomes of the fish have doubled | The barrier of behavior has gone.
""")
facts1("l74_fact", 1, "the origin of species", """
+ A new species can appear when populations are separated for a long time.
+ Polyploidy can give a new plant species within one generation.
+ Fertile offspring are needed for two animals to belong to one biological species.
+ Gene flow slows down the separation of species.
+ Hybrids can be strong and still be sterile.
+ Free niches can speed up the appearance of species.
+ Most species that ever lived have died out.
- A new species appears only when an individual wants to change.
- Two populations with much gene flow quickly become two species.
- All hybrids are fertile.
- A new species always needs a mountain or a sea between the populations.
- Species never change after they appear.
- A horse and a donkey are one species, because they can have a mule.
- New species have not appeared since the time of the dinosaurs.
""")
@tpl("l74_poly", 2)
def _(R):
    a, b = R.sample(range(6, 30, 2), 2); w = R.randrange(5); s = f"Plant species P has {a} chromosomes in its body cells, and species Q has {b}. "
    if w == 0: return whole(R, s + "How many chromosomes does their hybrid have before any doubling?", (a + b) // 2, [a + b, a // 2, b // 2, 2 * (a + b)], f"Each parent gives a gamete with half of its chromosomes: ${a // 2} + {b // 2} = {(a + b) // 2}$.")
    if w == 1: return whole(R, s + "The hybrid doubled its chromosomes and became a new fertile species. How many chromosomes do its body cells have?", a + b, [(a + b) // 2, 2 * (a + b), 2 * a, 2 * b], f"The hybrid had ${a // 2} + {b // 2} = {(a + b) // 2}$ chromosomes, and after doubling there are {a + b}.")
    if w == 2: return whole(R, s + "A plant of species P with four sets of chromosomes appeared. It was crossed with an ordinary plant of species P. How many chromosomes do the offspring have?", 3 * a // 2, [2 * a, a, 5 * a // 2, 3 * a], f"The gametes have {a} and {a // 2} chromosomes: ${a} + {a // 2} = {3 * a // 2}$. These are three sets, so the offspring are usually sterile.")
    if w == 3: return mc(s + "Their hybrid does not form seeds. Why?", "Its chromosomes have no partners in meiosis", ["It has no chromosomes at all", "It has twice as many chromosomes as both parents together", "Its cells cannot divide by mitosis"], f"The hybrid has {a // 2} chromosomes of P and {b // 2} of Q, and they are not homologous.")
    return mc(s + f"A fertile plant with {a + b} chromosomes grows nearby. How did it most likely appear?", "A hybrid of P and Q doubled its chromosomes", ["Species P lost half of its chromosomes", "A gamete of P joined a gamete of Q without any doubling", "All chromosomes of species Q were doubled"], f"$\\frac{{{a}}}{{2}} + \\frac{{{b}}}{{2}} = {(a + b) // 2}$, and doubling gives {a + b}.") if a + b not in (2 * b, (a + b) // 2, a // 2) else None
@tpl("l74_cross", 2)
def _(R):
    """Mating table: which populations belong to one biological species?"""
    nm = R.sample(list("KLMNPRST"), 3); i = R.randrange(3); pr = [(0, 1), (0, 2), (1, 2)]; j = R.randrange(3); st = R.choice([("many", "no offspring"), ("many", "offspring that are all sterile"), ("many", "embryos that die early")]); rest = ["no offspring", "offspring that are all sterile", "embryos that die early", "they do not mate"]; v = [("fertile offspring" if k == j else R.choice(rest)) for k in range(3)]; x, y = pr[j]; z = 3 - x - y; an_ = R.choice(["beetles", "fish", "frogs", "mice", "birds", "lizards"])
    return mc(f"Three populations of {an_} were crossed.\n\n| cross | result |\n|---|---|\n" + "\n".join(f"| {nm[a]} and {nm[b]} | {r} |" for (a, b), r in zip(pr, v)) + "\n\nHow many biological species are there, and which populations belong together?", f"Two: {nm[x]} with {nm[y]}, and {nm[z]} on its own", ["One: all three populations together", "Three: each population on its own", f"Two: {nm[x]} with {nm[z]}, and {nm[y]} on its own", f"Two: {nm[y]} with {nm[z]}, and {nm[x]} on its own"], f"Only {nm[x]} and {nm[y]} have fertile offspring. A sterile hybrid does not count.")
errb1("l74_err", 2, """
Pairs of fly populations lived apart for forty generations, each population on its own food. Then the share of matings within one's own population was counted. Without any choice it would be 50%. | share of matings within one's own population | % | both on starch ;; both on maltose ;; both on sucrose ;; one on starch and one on maltose+ | 45, 85
The songs of birds of one species were compared in four valleys. | length of the song | s | valley 1 ;; valley 2 ;; valley 3 ;; valley 4 | 2, 9
""")
# ================= 8.1 energy =================
deck1("l81_deck", 2, """
Why are there usually only four or five levels in a food chain? | Most of the energy is lost at each level | Animals at the top eat plants as well ;; Energy returns to plants from the top ;; Each level has more energy than the last one | On average about 10% passes to the next level.
What happens to the energy that is not passed on in a food chain? | It is given off mostly as heat | It is destroyed ;; It returns to the sun ;; It turns into oxygen | Energy does not circulate, unlike matter.
What is net primary productivity? | What plants make minus what they use in respiration | What plants make in all ;; What animals eat in a year ;; What decomposers return to the soil | Only this part is open to consumers.
A mouse and a lizard have the same mass. Which one needs more food? | The mouse, because it keeps its body warm | The lizard, because it is cold ;; The lizard, because it lives on land ;; Both need the same amount | An endotherm spends much energy on heat.
How does the metabolic rate of an endotherm change when it becomes colder outside? | It rises | It falls ;; It does not change ;; It becomes zero | More heat must be made to keep the temperature.
How does the metabolic rate of an ectotherm change when it becomes colder outside? | It falls | It rises ;; It does not change ;; It doubles | The temperature of its body follows the surroundings.
Which animal uses the most energy for each gram of its body? | A shrew | An elephant ;; A horse ;; A human | A small body has a large surface for its volume and loses heat fast.
An animal takes in less energy than it uses for a long time. What happens? | It loses mass and may die | It grows faster ;; It has more offspring ;; Its temperature rises without a limit | First it uses up its stores.
The mass of algae in an ocean is smaller than that of the animals that eat them. How is this possible? | The algae reproduce very fast | The animals do not eat ;; The algae get energy from the animals ;; The law of energy does not work in water | The pyramid of energy still has algae as the widest level.
How do decomposers help an ecosystem? | They return minerals to the soil | They return energy to the sun ;; They make glucose from light ;; They stop the growth of plants | Matter circulates with their help.
Ground squirrels sleep through the winter with a low body temperature. What is it for? | To save energy when there is little food | To grow faster ;; To give birth to more offspring in winter ;; To store more water vapor | Their metabolic rate falls many times.
What is the source of energy for bacteria at hot springs on the dark ocean floor? | Chemical reactions with substances such as hydrogen sulfide | Sunlight ;; The heat of their own bodies ;; The movement of water | They are chemosynthetic producers.
""")
facts1("l81_fact", 1, "the flow of energy in ecosystems", """
+ Energy enters most ecosystems as light.
+ About 10% of energy passes to the next level on average.
+ Matter circulates in an ecosystem, and energy does not.
+ Producers use a part of what they make in their own respiration.
+ Small mammals use more energy for each gram than large ones.
+ Ectotherms need less food than endotherms of the same mass.
+ A change in the number of producers affects all other levels.
- Energy circulates in an ecosystem again and again.
- There is more energy at the top of a pyramid than at the bottom.
- Decomposers make energy from nothing.
- An endotherm uses less energy in the cold.
- Gross productivity is smaller than net productivity.
- Carnivores get all the energy of the plants in their ecosystem.
- Plants do not use any energy for their own life.
""")
@tpl("l81_npp", 2)
def _(R):
    g = R.randrange(1000, 30000, 500); r = g * R.choice([20, 30, 40, 50, 60]) // 100; n = g - r; w = R.randrange(4); e = R.choice(["A forest", "A meadow", "A lake", "A field of corn", "A swamp", "A reef"]); u = " kcal/m² a year"
    if w == 0: return whole(R, f"{e} has a gross primary productivity of {g}{u}. Its producers use {r}{u} in respiration. What is its net primary productivity?", n, [g + r, g, r, n // 2], f"${g} - {r} = {n}$.", u)
    if w == 1: return whole(R, f"{e} has a net primary productivity of {n}{u}, and its producers use {r}{u} in respiration. What is its gross primary productivity?", g, [abs(n - r), n, 2 * n + r, r], f"${n} + {r} = {g}$.", u)
    if w == 2: v = F(100 * r, g); return an(R, f"{e} has a gross primary productivity of {g}{u} and a net one of {n}{u}. What percent do its producers use in respiration?", v, [100 - v, v / 2, F(100 * n, g) / 2, F(100 * r, n)], f"$\\frac{{{g} - {n}}}{{{g}}} \\cdot 100\\% = {n_(v)}\\%$.", "%") if ok(v) else None
    a, d = R.choice([(5, 2), (6, 2), (8, 3), (7, 2), (9, 4), (6, 3), (10, 4), (5, 1)]); i = R.randrange(4, a + 3); b, k = i + (a - d), i - d
    return an(R, f"Two bottles with lake water contain {i} mg/L of oxygen. After a day there are {b} mg/L in the bottle in the light and {k} mg/L in the bottle in the dark. What is the gross productivity in mg of oxygen per liter a day?", b - k, [b - i, i - k, b, k], f"In the light: ${b} - {i} = {b - i}$ is the net productivity. In the dark: ${i} - {k} = {i - k}$ is respiration. In all ${b - i} + {i - k} = {b - k}$.", " mg/L") if k > 0 and len({b - k, b - i, i - k, b, k}) == 5 else None
@tpl("l81_eff", 2)
def _(R):
    a = R.choice([2000, 4000, 5000, 8000, 10000, 20000, 40000, 50000]); p = R.choice([5, 8, 10, 12, 15, 20]); q = R.choice([5, 8, 10, 15, 20]); b = F(a * p, 100); c = b * q / 100; w = R.randrange(3); s = f"Plants of an ecosystem store {a} kcal/m² a year"
    if b.denominator > 1 or not ok(c, 4): return None
    if w == 0: return an(R, s + f", and the animals that eat them store {n_(b)} kcal/m². What is the efficiency of the transfer?", p, [100 - p, F(p, 2), 2 * p, F(p, 10)], f"$\\frac{{{n_(b)}}}{{{a}}} \\cdot 100\\% = {p}\\%$.", "%")
    if w == 1: return an(R, s + f". The transfer to herbivores is {p}% efficient, and that to the carnivores that eat them is {q}%. How much do these carnivores store?", c, [b, F(a * q, 100), F(a * (p + q), 100), c / 10], f"${a} \\cdot {n_(F(p, 100))} \\cdot {n_(F(q, 100))} = {n_(c)}$.", " kcal/m²") if p != q else None
    k = R.choice([1, 2, 3]); m = R.choice([1, 2, 3, 5, 8, 20, 40]); v = m * 10 ** k; lv = ["herbivores", "small carnivores", "large carnivores"][k - 1]; return whole(R, f"10% of the energy passes from one level to the next. {up(lv)} of an ecosystem store {m} kcal/m² a year. How much must the plants store?", v, [v // 10, v * 10, m * 10 * (k + 1) if m * 10 * (k + 1) != v else v * 5, 90 * m], f"There {'is 1 step' if k == 1 else f'are {k} steps'} between them: ${m} \\cdot 10{'' if k == 1 else '^' + str(k)} = {v}$.", " kcal/m²")
@tpl("l81_budget", 2)
def _(R):
    """The energy budget of an animal: food = growth + respiration + waste."""
    f = R.randrange(100, 2000, 50); w_, r = f * R.choice([20, 30, 40, 50, 60]) // 100, f * R.choice([20, 25, 30, 35]) // 100; g = f - w_ - r; x = R.randrange(3); a = R.choice(["A caterpillar", "A mouse", "A cow", "A grasshopper", "A rabbit", "A bird"]); u = R.choice([" J", " kJ"])
    if g <= 0: return None
    s = f"{a} ate food with {f}{u} of energy. {w_}{u} left its body with waste, and {r}{u} were used in respiration. "
    if x == 0: return whole(R, s + "How much energy was stored in growth?", g, [f - w_, f - r, w_ + r, f], f"${f} - {w_} - {r} = {g}$.", u)
    if x == 1: v = F(100 * g, f); return an(R, s + "What percent of the energy of the food becomes available to the next level of the food chain?", v, [F(100 * r, f), F(100 * w_, f), F(100 * (f - w_), f), v / 2], f"${f} - {w_} - {r} = {g}$ is stored in the body: $\\frac{{{g}}}{{{f}}} \\cdot 100\\% = {n_(v)}\\%$.", "%") if ok(v) else None
    v = F(100 * r, f - w_); return an(R, s + "What percent of the energy that was taken in through the gut was used in respiration?", v, [F(100 * r, f), F(100 * g, f - w_), F(100 * g, f), v / 2], f"${f} - {w_} = {f - w_}$ was taken in: $\\frac{{{r}}}{{{f - w_}}} \\cdot 100\\% = {n_(v)}\\%$.", "%") if ok(v) else None
@tpl("l81_endo", 2)
def _(R):
    i = R.randrange(2); T_ = [5, 10, 15, 20, 25]; b = R.choice([8, 10, 12, 15, 18, 20]); st = R.choice([.12, .15, .18]); v = [round(b * (1 + st * (4 - j))) for j in range(5)] if i == 0 else [round(b * (.2 + .2 * j), 1) for j in range(5)]; v = [F(str(x)) for x in v]; w = R.randrange(2); t = f"The use of oxygen by an animal at rest was measured.\n\n| temperature of the air, °C | " + " | ".join(map(str, T_)) + " |\n|" + "---|" * 6 + "\n| oxygen, mL/h for each gram | " + " | ".join(n_(x / 10) for x in v) + " |\n\n"; nm = ["a mouse", "a lizard"]
    if w: return mc(t + "Which animal could it be?", up(nm[i]), [up(nm[1 - i]), "A frog" if i == 0 else "A small bird", "A snake" if i == 0 else "A squirrel"], "In the cold it uses more oxygen to keep its body warm, so it is an endotherm." if i == 0 else "In the cold its reactions slow down together with the temperature of its body, so it is an ectotherm.")
    return mc(t + "What explains the change?", "In the cold the animal makes more heat to keep its temperature" if i == 0 else "In the cold the body of the animal becomes cold, and its reactions slow down", ["In the cold the body of the animal becomes cold, and its reactions slow down" if i == 0 else "In the cold the animal makes more heat to keep its temperature", "In the cold the animal stores oxygen for the summer", "The animal uses oxygen only for movement"], "This is an endotherm." if i == 0 else "This is an ectotherm.")
labs1("l81_lab", 2, """
Mice rested at 5, 15, 25, and 30 °C, and their use of oxygen was measured. At 30 °C mice spend no extra energy on heat. | the temperature of the air | the use of oxygen | the mass of the mice ;; the time without food | the mice at 30 °C | the mice at 5 °C ;; the mice at 15 °C ;; the mice at 25 °C
Ponds got 0, 5, 10, and 20 units of phosphate, and after a month the mass of algae was measured. | the amount of phosphate | the mass of algae | the depth of the ponds ;; the amount of light | the pond without added phosphate | the pond with 5 units of phosphate ;; the pond with 10 units of phosphate ;; the pond with 20 units of phosphate
""")
errb1("l81_err", 2, """
The dry mass of plants that grew in a year was measured in four fields. | net productivity | kg/m² | field 1 ;; field 2 ;; field 3 ;; field 4 | 0.4, 3.5
The use of oxygen was measured for animals of equal mass at 10 °C. | use of oxygen | mL/h | lizards ;; snakes ;; frogs ;; mice+ | 3, 60
""")
# ================= 8.2 populations =================
@tpl("l82_log", 2)
def _(R):
    """dN/dt = rN(K - N)/K and dN/dt = rN."""
    K = R.choice([100, 200, 400, 500, 800, 1000, 2000, 5000]); N = K * R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9]) // 10; r = F(R.choice([5, 10, 20, 25, 30, 40, 50, 60]), 100); v = r * N * (K - N) / K; w = R.randrange(4); o = R.choice(["deer", "rabbits", "beetles", "mice", "geese", "voles", "fish"]); s = f"A population of {N} {o} has a maximum growth rate per individual of {n_(r)} a year, and the carrying capacity is {K}. "
    if w == 0 or w == 3: return an(R, s + "What is the growth rate of the population in individuals a year?", v, [r * N, r * K, r * (K - N), v / 2], f"$\\frac{{dN}}{{dt}} = rN \\cdot \\frac{{K - N}}{{K}} = {n_(r)} \\cdot {N} \\cdot \\frac{{{K - N}}}{{{K}}} = {n_(v)}$.") if ok(v) and v == int(v) else None
    if w == 1: x = r * N; return an(R, f"A population of {N} {o} grows without limits, and its growth rate per individual is {n_(r)} a year. How fast does the population grow, in individuals a year?", x, [N + x, N / (100 * r), x / 2, N * (1 - r)], f"$\\frac{{dN}}{{dt}} = rN = {n_(r)} \\cdot {N} = {n_(x)}$.") if x == int(x) else None
    return mc(s + "At which number of individuals will the population grow the fastest?", str(K // 2), [str(x) for x in (K, K // 4, K // 10, 9 * K // 10)], f"The product $N(K - N)$ is the greatest at $N = \\frac{{K}}{{2}} = {K // 2}$.")
@tpl("l82_bd", 1)
def _(R):
    N = R.choice([200, 400, 500, 800, 1000, 2000, 5000]); b, d = R.sample(range(5, 46), 2); B, D_ = F(N * b, 100), F(N * d, 100); im, em = R.choice([0, 0, R.randint(5, 40)]), R.choice([0, 0, R.randint(5, 40)]); w = R.randrange(3)
    if B.denominator > 1 or D_.denominator > 1: return None
    B, D_ = int(B), int(D_); mv = (f", {im} came from other places" if im else "") + (f", {em} left" if em else ""); o = R.choice(["hares", "sparrows", "turtles", "foxes", "seals", "butterflies"]); E_ = N + B - D_ + im - em
    if w == 0 and not (im or em): r = F(B - D_, N); return an(R, f"In a population of {N} {o} {B} are born and {D_} die in a year. What is the growth rate per individual?", r, [-r, F(B, N), F(D_, N), F(B + D_, N)], f"$r = \\frac{{{B} - {D_}}}{{{N}}} = {n_(r)}$.")
    ev = [f"{B} are born", f"{D_} die"] + ([f"{im} come from other places"] if im else []) + ([f"{em} leave"] if em else []); tx = (", ".join(ev[:-1]) + ("," if len(ev) > 2 else "") + " and " + ev[-1]).strip(); return whole(R, f"There are {N} {o} in a reserve. During a year {tx}. How many are there at the end of the year?", E_, [N + B - D_ + em - im if im or em else N + B, N - B + D_, N + B + D_, N + B], f"${N} + {B} - {D_}" + (f" + {im}" if im else "") + (f" - {em}" if em else "") + f" = {E_}$.")
@tpl("l82_exp", 2)
def _(R):
    N = R.choice([10, 20, 50, 100, 200, 500]); w = R.randrange(2)
    if w: k = R.choice([2, 3]); n = R.choice([2, 3, 4]); return whole(R, f"A population of insects becomes {k} times as large each month. Now there are {N} insects, and nothing limits their growth. How many will there be in {n} months?", N * k ** n, [N * k * n, N * k ** (n - 1), N * k ** (n + 1), N + k ** n], f"${N} \\cdot {k}^{n} = {N * k ** n}$.")
    p = R.choice([10, 20, 50]); v = N * F(100 + p, 100) ** 2; return an(R, f"A population of {N} animals grows by {p}% a year without limits. How many animals will there be in 2 years?", v, [N * F(100 + 2 * p, 100), N * F(100 + p, 100), N * F(p, 100) * 2, v * 2], f"${N} \\cdot {n_(F(100 + p, 100))}^2 = {n_(v)}$.") if v == int(v) else None
sets1("l82_dens", 1, """
factors that depend on the density of a population : lack of food in a crowded herd ; spread of a disease in a crowded colony ; fights for nesting places ; predators that turn to the most common prey
factors that do not depend on the density of a population : a hurricane ; a frost in late spring ; a forest fire ; a volcanic eruption
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", None)
sets1("l82_rk", 2, """
species that grow fast and have short lives : thousands of small eggs without care ; maturity within a few weeks ; numbers that jump up and down with the weather
species that grow slowly and live long : one large baby every few years ; long care for the young ; numbers that stay close to the carrying capacity
""", "Which trait fits {}?", "Which trait does **not** fit {}?", None)
deck1("l82_deck", 2, """
What does carrying capacity mean? | The greatest number of individuals that the environment can support for a long time | The mass that an animal can carry ;; The number of species in a place ;; The number of offspring of one female | It depends on food, water, and space.
A population has reached its carrying capacity. What can be said about births and deaths? | They are about equal | There are no births ;; There are no deaths ;; There are many more births than deaths | The number of individuals hardly changes.
A graph of a population has the shape of the letter J. What does it mean? | The population grows without limits | The population is dying out ;; The population has reached its limit ;; The population does not change | Such growth cannot last for long.
Deer were brought to an island without predators. Their number grew fast, passed the carrying capacity, and fell sharply. Why did it fall? | They had eaten most of the food | They had become too old at once ;; Their predators had returned ;; They had turned into another species | Damage to the plants can lower the carrying capacity as well.
Why does a disease spread faster in a dense population? | Individuals meet more often | Individuals have fewer genes ;; The disease needs less time to appear ;; Individuals move less | It is a factor that depends on density.
In one country most people are children, and in another most are old. Which one will grow faster in the next decades? | The one with many children | The one with many old people ;; Both equally ;; Neither will change | The children will soon have children of their own.
Most oysters die in the first days of life, and the few that are left live long. Which strategy is it? | Many offspring without care | Few offspring with much care ;; No offspring in most years ;; Care by both parents | Their survivorship curve falls sharply at the start.
What happens to the growth rate of a population when its size is close to zero, if the growth is logistic? | It is almost exponential | It is zero, because the carrying capacity has been reached ;; It is negative ;; It is at its greatest value | The factor $\\frac{K - N}{K}$ is close to 1.
An animal lives in groups, and in a group each one looks out for predators less. What does it gain? | More time for food | More fights for food ;; More parasites ;; A smaller number of offspring | Living together also has costs, such as diseases.
Lemmings are counted each year, and their number rises and falls every four years. After each peak the number of foxes grows. What does this show? | Predators and prey affect each other's numbers | Foxes do not eat lemmings ;; The carrying capacity of lemmings is zero ;; The weather repeats every four years exactly | More prey feeds more predators, and they then reduce the prey.
""")
facts1("l82_fact", 1, "populations", """
+ Exponential growth needs unlimited resources.
+ Near the carrying capacity a population grows slowly.
+ A disease usually spreads faster in a dense population.
+ A population falls when deaths and departures exceed births and arrivals.
+ A frost can kill the same share of a small and a large population.
+ The carrying capacity can change with time.
+ The growth of a population depends on the age of its members.
- A population can grow exponentially forever.
- At the carrying capacity nobody is born.
- The carrying capacity is the same for all species.
- A forest fire harms only dense populations.
- Logistic growth has no limit.
- Elephants have thousands of offspring without care.
- Arrivals from other places make a population smaller.
""")
@tpl("l82_mark", 2)
def _(R):
    M = R.choice([20, 30, 40, 50, 60, 80, 100, 120]); C = R.choice([30, 40, 50, 60, 80, 100]); m = R.choice([2, 4, 5, 6, 8, 10, 12, 15, 20]); v = F(M * C, m); o = R.choice(["turtles", "fish", "beetles", "mice", "snails", "frogs"])
    if v.denominator > 1 or v <= max(M, C) or m >= min(M, C): return None
    v = int(v); return whole(R, f"{M} {o} were caught, marked, and released. A week later {C} were caught, and {m} of them had marks. How many are there in the population?", v, [M + C - m, M + C, M * C // 10 if M * C // 10 != v else v + M, C * m], f"The share of marked ones is the same in the sample and in the population: $\\frac{{{m}}}{{{C}}} = \\frac{{{M}}}{{N}}$, and $N = {v}$.")
errb1("l82_err", 2, """
Beetles were kept in jars with different amounts of flour, and after two months they were counted. | number of beetles | - | 10 g of flour ;; 12 g of flour ;; 14 g of flour ;; 80 g of flour+ | 20, 190
Birds nest in four forests, and the young in each nest were counted. | number of young in a nest | - | forest 1 ;; forest 2 ;; forest 3 ;; forest 4 | 2, 9
""")
labs1("l82_lab", 2, """
Jars with the same amount of food got 2, 10, 40, and 80 flies. After two weeks the number of eggs for each female was counted. Two flies are never crowded. | the number of flies in a jar | the number of eggs for each female | the amount of food ;; the temperature | the jar with 2 flies | the jar with 10 flies ;; the jar with 40 flies ;; the jar with 80 flies
""")
# ================= 8.3 communities =================
sets1("l83_int", 1, """
mutualism : bees feed on nectar and carry pollen ; bacteria in the roots of beans give nitrogen and get sugar ; algae in corals make sugar and get shelter ; birds eat parasites from the skin of a buffalo
commensalism : barnacles ride on a whale and do not harm it ; an orchid grows on a branch without taking food from the tree ; a bird nests in a hole that a woodpecker has left
parasitism : a tick drinks the blood of a dog ; a tapeworm lives in the gut of a pig ; mistletoe takes water from a tree ; a wasp lays eggs in a living caterpillar and its young eat it
competition : two kinds of barnacles need the same place on a rock ; weeds and wheat take water from the same soil ; lions and hyenas hunt the same antelopes
predation : an owl catches a mouse ; a starfish eats mussels ; a spider eats a fly
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Which relationship is it: {}?")
@tpl("l83_sign", 1)
def _(R):
    q = {"Mutualism": ("grows better", "grows better"), "Commensalism": ("grows better", "does not change"), "Parasitism or predation": ("grows better", "grows worse"), "Competition": ("grows worse", "grows worse")}; i = R.choice(list(q)); a, b = R.sample(["species P", "species Q", "species R", "species S", "species T", "species V"], 2); u, v = q[i]
    if R.random() < .5: a, b = b, a
    nb = R.randint(20, 80); nc = R.randint(20, 80); f = lambda n, s: n if s == "does not change" else n + R.randint(12, 40) if s == "grows better" else max(3, n - R.randint(12, 40) * n // 60); s2 = [(a, nb, f(nb, u)), (b, nc, f(nc, v))]; R.shuffle(s2)
    for _, x, y in s2:
        if x != y and abs(x - y) < 6: return None
    return mc("Two species were grown apart and then together, and their numbers were counted.\n\n| species | apart | together |\n|---|---|---|\n" + "\n".join(f"| {k.split()[1]} | {x} | {y} |" for k, x, y in s2) + "\n\nWhich relationship fits these data?", i, [x for x in q if x != i], f"For {s2[0][0]} life together is {'better' if s2[0][2] > s2[0][1] else 'worse' if s2[0][2] < s2[0][1] else 'neither better nor worse'}, and for {s2[1][0]} it is {'better' if s2[1][2] > s2[1][1] else 'worse' if s2[1][2] < s2[1][1] else 'neither better nor worse'}.")
def simp(v): N = sum(v); return 1 - sum(F(x, N) ** 2 for x in v)
@tpl("l83_simp", 2)
def _(R):
    N = R.choice([10, 20, 20, 50, 100]); k = R.choice([2, 3, 4]); c = sorted(R.sample(range(1, 10), k - 1)); c = [0] + c + [10]; v = [(b - a) * N // 10 for a, b in zip(c, c[1:])]; D_ = simp(v); nm = R.sample(["oaks", "maples", "birches", "pines", "ashes", "elms"], k)
    if not ok(D_, 3) or min(v) < 2: return None
    return an(R, f"Simpson's diversity index is $1 - \\sum \\left(\\frac{{n}}{{N}}\\right)^2$. In a forest plot there are " + ", ".join(f"{b} {a}" for a, b in zip(nm[:-1], v)) + ("," if k > 2 else "") + f" and {v[-1]} {nm[-1]}. What is the index?", D_, [1 - D_, D_ / 2, 1 - max(F(x, N) for x in v), F(1, k)], f"$1 - ({' + '.join(n_(F(x, N)) + '^2' for x in v)}) = 1 - {n_(1 - D_)} = {n_(D_)}$.")
deck1("l83_deck", 2, """
What is a keystone species? | One that affects its community much more than its numbers suggest | The most common species of the community ;; The largest plant of the community ;; A species that came from another continent | Sea otters are an example: without them urchins eat the kelp.
Starfish are removed from a rocky shore, and mussels push out most other species. What was the starfish? | A keystone predator | A parasite of mussels ;; A producer ;; A species without a role | It kept the strongest competitor in check.
Two species use exactly the same resource in the same place. What is expected in the long run? | One of them disappears there or changes its niche | Both grow without limits ;; They join into one species ;; The resource becomes endless | This is the principle of competitive exclusion.
Five kinds of warblers feed in one spruce, each in its own part of the tree. What is this called? | Resource partitioning | Parasitism ;; Competitive exclusion ;; Succession | It makes life together possible.
Wolves return to a park. Elk visit the river banks less often, and willows grow there again. What is this an example of? | A trophic cascade | Primary succession ;; Commensalism ;; Convergent evolution | A change at the top affects the levels below.
A harmless snake has the colors of a poisonous one. Who gains from this? | The harmless snake, because predators avoid it | The poisonous snake, because it is eaten less often ;; The predators, because they find food faster ;; Nobody | The more common the harmless kind becomes, the weaker the protection.
A niche includes more than a habitat. What else? | The way in which a species uses resources and interacts with others | Only the temperature of the place ;; Only the number of its predators ;; The number of its chromosomes | The habitat is the address, and the niche is the occupation.
Alone, a barnacle lives in both the upper and the lower zone of a shore. Next to another kind it lives only in the upper zone. What does this show? | Competition has narrowed its niche | It cannot live in the lower zone at all ;; The other kind helps it ;; Its genes have changed within a day | The realized niche is smaller than the fundamental one.
An acacia gives ants food and shelter, and the ants attack animals that eat its leaves. All the ants are removed. What happens to the tree? | More of its leaves are eaten | It grows faster without the ants ;; It turns into an animal ;; Nothing changes, because the ants were parasites | This was mutualism.
What happens to the number of mosquitoes if all the frogs and fish that eat them are removed from a pond? | It grows | It falls ;; It does not change ;; It becomes zero | The pressure of predators is gone.
""")
facts1("l83_fact", 1, "communities of organisms", """
+ In mutualism both species gain.
+ A keystone species has a large effect on its community.
+ Species with the same needs compete.
+ Dividing resources lets similar species live together.
+ A parasite gains while its host loses.
+ Removal of a predator can lower the number of species.
+ Diversity depends on the number of species and on how evenly they are represented.
- In commensalism both species are harmed.
- A keystone species is always the most common one.
- Two species with exactly the same niche can live together forever.
- A parasite always kills its host at once.
- Competition helps both species.
- Predators have no effect on plants.
- A community with one very common species and nine rare ones is the most diverse.
""")
@tpl("l83_web", 2)
def _(R):
    """A short chain: what happens to the numbers when one level changes?"""
    ch = R.choice([["kelp", "sea urchins", "sea otters"], ["grass", "hares", "foxes"], ["algae", "snails", "crabs"], ["leaves of oaks", "caterpillars", "small birds", "hawks"], ["tiny algae", "tiny animals of the plankton", "small fish", "large fish"], ["willows", "elk", "wolves"]]); i = R.randrange(1, len(ch)); up_ = R.choice([True, False]); s = {i: 1 if up_ else -1}
    for j in range(i - 1, -1, -1): s[j] = -s[j + 1]
    t = R.randrange(0, i); z = "much greater" if up_ else "much smaller"; r = "It grows" if s[t] > 0 else "It falls"; return mc(f"In a food chain {', '.join(ch[1:-1])}{' and ' if len(ch) == 3 else ', and '}{ch[-1]} each feed on the previous level, and the first level is {ch[0]}. The number of {ch[i]} becomes {z}. What happens first to the {'number' if t else 'amount'} of {ch[t]}?", r, ["It falls" if s[t] > 0 else "It grows", "It does not change", "It becomes exactly ten times as great"], " ".join(f"{'More' if s[k] > 0 else 'Fewer'} {ch[k]} means {'less' if s[k] > 0 else 'more'} {ch[k - 1]}." if k - 1 == 0 else f"{'More' if s[k] > 0 else 'Fewer'} {ch[k]} means {'fewer' if s[k] > 0 else 'more'} {ch[k - 1]}." for k in range(i, t, -1))) 
errb1("l83_err", 2, """
Plants grew alone and next to a stronger competitor, and their dry mass was measured. | dry mass | g | alone ;; alone in a clay pot ;; alone in a plastic pot ;; next to a competitor- | 2, 18
Beans grew in soil with and without the bacteria that live in their roots. The soil contained little nitrogen. | dry mass | g | without bacteria ;; with killed bacteria ;; with bacteria of another plant ;; with bacteria from bean roots+ | 2, 15
The number of species was counted on four plots of a meadow. | number of species | - | plot 1 ;; plot 2 ;; plot 3 ;; plot 4 | 8, 40
""")
labs1("l83_lab", 2, """
Plots on a shore had 0, 2, 5, and 10 starfish each. After a year the number of species on each plot was counted. | the number of starfish | the number of species | the area of the plots ;; the height above the water | the plots without starfish | the plots with 2 starfish ;; the plots with 5 starfish ;; the plots with 10 starfish
""")
# ================= 8.4 biodiversity =================
@tpl("l84_even", 1)
def _(R):
    """Which community has the greater diversity: compare evenness and richness."""
    k = R.choice([3, 4, 5]); N = 20 * k; e = [20 + d for d in R.sample(range(-4, 5), k - 1)]; e.append(N - sum(e)); u = [R.randint(2, 6) for _ in range(k - 1)]; u.append(N - sum(u)); R.shuffle(u); w = R.randrange(2); v = [e, u]; o = [0, 1]; R.shuffle(o); nm = ["Plot 1", "Plot 2"]; pos = o.index(0); sp = ["A", "B", "C", "D", "E"][:k]
    if min(e) < 12: return None
    t = "The plants of each species were counted on two plots.\n\n| species | " + " | ".join(sp) + " |\n|" + "---|" * (k + 1) + "\n" + "\n".join(f"| {nm[j]} | " + " | ".join(map(str, v[o[j]])) + " |" for j in range(2)) + "\n\n"
    return mc(t + ("Which plot has the greater diversity, and why?" if w else "On which plot is Simpson's diversity index greater?"), nm[pos] + (", because its species are represented more evenly" if w else ""), [nm[1 - pos] + (", because one of its species is very common" if w else "")] + ([nm[pos] + ", because it has more species", nm[1 - pos] + ", because it has more plants"] if w else ["It is the same on both plots", "It cannot be compared without the mass of the plants"]), f"Both plots have {k} species and {N} plants. The index is {n_(F(round(simp(e) * 100), 100))} on {nm[pos].lower()} and {n_(F(round(simp(u) * 100), 100))} on {nm[1 - pos].lower()}, where one species has crowded the others.")
@tpl("l84_simp2", 2)
def _(R):
    N = 10; a = R.choice([[5, 5], [4, 6], [2, 8], [1, 9], [3, 7], [2, 3, 5], [1, 2, 7], [2, 4, 4], [1, 1, 8], [3, 3, 4], [1, 4, 5], [2, 2, 2, 4], [1, 2, 3, 4], [2, 2, 3, 3], [1, 1, 2, 6], [2, 2, 2, 2, 2]]); b = R.choice([[5, 5], [4, 6], [2, 8], [1, 9], [3, 7], [2, 3, 5], [1, 2, 7], [2, 4, 4], [1, 1, 8], [3, 3, 4], [1, 4, 5], [2, 2, 2, 4], [1, 2, 3, 4], [1, 1, 2, 6]]); x, y = simp(a), simp(b); m = R.choice([1, 2, 5, 10]); ev = R.choice(["a fire", "a new road", "the arrival of a foreign plant", "the draining of a swamp", "ten years of heavy grazing", "a year with an oil spill"])
    if x - y < F(1, 10): return None
    d = x - y; f = lambda v: ", ".join(str(z * m) for z in v); return an(R, f"Simpson's diversity index is $1 - \\sum \\left(\\frac{{n}}{{N}}\\right)^2$. Before {ev} the numbers of plants of different species on a plot were {f(a)}. After it they were {f(b)}. By how much did the index fall?", d, [x, y, 1 - d, d / 2], f"Before: ${n_(x)}$. After: ${n_(y)}$. The difference is ${n_(d)}$.")
deck1("l84_deck", 2, """
Why is a field with one kind of crop more at risk from a pest than a meadow? | All the plants are suitable for the same pest | A field has more kinds of plants ;; Pests cannot live in a field ;; A field gets less light | Diversity makes an ecosystem more stable.
A foreign fish was brought into a lake and quickly became very common. What is the most likely reason? | It has no natural enemies there | It has fewer genes than local fish ;; Local fish give it food ;; The lake has no food for it | Such species are called invasive.
How can an invasive plant lower the diversity of a meadow? | It takes light, water, and minerals from local plants | It makes soil richer for all local plants ;; It brings the local animals more kinds of food ;; It crosses with every plant | Local plants are not used to this competitor.
A forest is cut into small pieces by roads. Which animals suffer the most? | Large predators that need much space | Small insects that live on one leaf ;; Bacteria of the soil ;; Birds that nest in cities | A small piece cannot feed them, and their populations become isolated.
Strips of forest are left between separate reserves. What are they for? | Animals can move between them and exchange genes | People can build houses there ;; The reserves become smaller ;; Diseases of animals disappear | They are called wildlife corridors.
Plants grow on bare lava, where there was no soil. What is this process? | Primary succession | Secondary succession ;; Speciation ;; Eutrophication | Lichens often come first and help to form soil.
A forest grows back after a fire faster than on bare rock. Why? | Soil with seeds and roots remains | Fire creates new species ;; Ash contains no minerals ;; Lava covers the ground | This is secondary succession.
Much fertilizer is washed into a lake. Algae grow fast and then die, and fish die as well. Why do the fish die? | Bacteria that break down the dead algae use up the oxygen | The fish eat too many minerals ;; The algae turn into predators ;; The water becomes too clean | This is eutrophication.
Ocean water takes in more carbon dioxide and becomes more acidic. Which organisms suffer first? | Those that build shells and skeletons of calcium carbonate | Those that breathe with lungs ;; Those that have no cells ;; Those that live in rivers | In acidic water it is harder to build them.
Why do tropical forests have so many species? | It is warm and wet all year, and much energy enters the ecosystem | There are no predators there ;; The soil contains no bacteria ;; The seasons change more sharply than elsewhere | High productivity supports many niches.
A plant that people do not use dies out. Why can it still matter to people? | Other species may depend on it, and it may contain useful substances | Its place will stay empty forever ;; The number of chromosomes in crops will fall ;; The plant will appear again by itself | Many drugs were first found in wild plants.
A beaver dam turns a stream into a pond, and new species arrive. What is the beaver? | An ecosystem engineer | A producer ;; A parasite ;; An invasive plant | It changes the environment for others.
""")
facts1("l84_fact", 1, "biodiversity and changes in ecosystems", """
+ Diverse ecosystems usually recover better after a disturbance.
+ Invasive species often have no natural enemies in a new place.
+ Loss of habitat is one of the main causes of extinction.
+ Genetic diversity helps a population to survive a disease.
+ Human activity can speed up changes in ecosystems.
+ Removal of one key species can change a whole ecosystem.
+ Succession changes the set of species in a place with time.
- An ecosystem with one species is the most stable.
- Every new species brought by people is useful for an ecosystem.
- Extinction has never happened without people.
- Genetic diversity makes a population weaker.
- After a fire nothing will ever grow in that place again.
- Climate has no effect on where species live.
- Eutrophication adds oxygen to deep water.
""")
sets1("l84_cause", 1, """
loss of habitat : a swamp is drained for fields ; a forest is cut down for a plantation ; a river is blocked by a dam and its banks are flooded
invasive species : rats from ships eat the eggs of island birds ; a foreign vine covers local trees ; a foreign mussel takes the food of local ones
overuse by people : a fish is caught faster than it reproduces ; elephants are killed for ivory ; a medicinal root is dug up everywhere
pollution : fertilizers are washed into a bay ; oil spills on a shore ; plastic fills the stomachs of sea turtles
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Which threat to diversity is it: {}?")
pct1("l84_pct", 1, """
There were {a} kinds of birds in a forest before it was divided by roads and {b} kinds ten years later. | number of kinds of birds | -40, 60, 80, 100, 120
A bay had {a} t of fish before a fishing ban and {b} t five years after it. | mass of fish | +200, 400, 500, 800
A reef had {a} colonies of coral before a hot summer and {b} colonies after it. | number of colonies | -200, 400, 500, 1000
The area of a forest was {a} km² in 1990 and {b} km² in 2020. | area of the forest | 200, 500, 800, 1200
""")
@tpl("l84_area", 2)
def _(R):
    """Species-area reasoning with a table."""
    s0 = R.randint(8, 20); g = R.choice([F(3, 2), F(8, 5), F(7, 4), 2]); ar = [1, 10, 100, 1000, 10000]; v = [round(s0 * g ** j) for j in range(5)]; w = R.randrange(3); t = "The number of species of " + R.choice(["birds", "reptiles", "beetles", "plants", "land snails"]) + " was counted on islands that lie equally far from the mainland.\n\n| area, km² | " + " | ".join(map(str, ar)) + " |\n|" + "---|" * 6 + "\n| number of species | " + " | ".join(map(str, v)) + " |\n\n"
    if w == 0: i = R.randrange(3, 5); j = i - R.choice([1, 2]); return whole(R, t + f"A reserve was cut from {ar[i]} to {ar[j]} km². How many species may it lose, if it follows the same rule as the islands?", v[i] - v[j], [v[j], v[i], v[i] - v[j - 1] if j else v[j] // 2, v[i] + v[j]], f"${v[i]} - {v[j]} = {v[i] - v[j]}$.")
    if w == 1: return mc(t + "What do these data show?", "Larger islands have more species, but not in direct proportion to the area", ["The number of species is directly proportional to the area", "Smaller islands have more species", "The number of species does not depend on the area"], f"When the area becomes 10 times larger, the number of species becomes only about {n_(F(g))} times greater.")
    return mc(t + "Two islands have the same area, but one lies much farther from the mainland. What is expected?", "The distant island has fewer species", ["The distant island has more species", "Both have exactly the same number of species", "The distant island has no species at all"], "Fewer new species reach a distant island.")
errb1("l84_err", 2, """
Species of plants were counted on plots of a meadow five years after different events. | number of species | - | no change ;; mowed once a year ;; grazed a little ;; covered by a foreign grass- | 6, 40
Coral colonies were counted on four reefs of one bay. | number of colonies | - | reef 1 ;; reef 2 ;; reef 3 ;; reef 4 | 15, 90
""")
labs1("l84_lab", 2, """
Plots of a meadow were sown with 1, 4, 8, and 16 kinds of plants. After three years the dry mass on each plot was measured. Plots with one kind serve for comparison. | the number of kinds of plants | the dry mass of the plants | the area of the plots ;; the amount of water | the plots with 1 kind of plant | the plots with 4 kinds of plants ;; the plots with 8 kinds of plants ;; the plots with 16 kinds of plants
""")
