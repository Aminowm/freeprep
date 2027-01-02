"""AP Biology, part 1: short helpers (facts in plain lines, experiments, data tables) and units 1-2. English only."""
from .core import *
from .phys import n_, ok, an, ratio
import math
up = lambda s: s if s[:2] in ("pH", "mR", "tR", "p5", "cA") else s[:1].upper() + s[1:]
def whole(R, stem, v, wrong, why, unit="", **kw):
    """A question about a number of things: only whole positive answers, and close ones are allowed."""
    out = []
    for x in [*wrong, 2 * v, v // 2, 3 * v, v + 2, v + 1]:
        if x != int(x) or x < 0 or x == 0 and v > 9 or x == v or x in out: continue
        out.append(int(x))
    return mc(stem, f"{v}{unit}", [f"{x}{unit}" for x in out[:4]], why, **kw)
def lines(text, n, sep="|"):
    out = [[y.strip() for y in x.split(sep)] for x in text.strip().splitlines() if x.strip()]
    for x in out: assert len(x) == n and all(x), x
    return out
def semi(s): return [x.strip() for x in s.split(";;")]
def deck1(name, level, text):
    """question | right | wrong ;; wrong ;; wrong | explanation"""
    items = [(q, r, semi(w), e) for q, r, w, e in lines(text, 4)]
    for q, r, w, e in items: assert len(w) >= 3 and len({r, *w}) == len(w) + 1, q
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(items)); q, r, w, e = items[i]; return mc(q, r, R.sample(w, 3), e, key=f"{name}{i}")
def facts1(name, level, about, text):
    """+ true statement, - false statement"""
    ts = [x.strip() for x in text.strip().splitlines() if x.strip()]; tr, fa = [[x[1:].strip() for x in ts if x[0] == c] for c in "+-"]; assert len(tr) + len(fa) == len(ts) and len(tr) > 4 and len(fa) > 4, name
    @tpl(name, level)
    def _(R):
        if R.random() < .4: return mc(f"Which statement about {about} is **false**?", R.choice(fa), R.sample(tr, 3), "The other three statements are true.")
        return mc(f"Which statement about {about} is **true**?", R.choice(tr), R.sample(fa, 3), "Each of the other three statements contains a mistake.")
def terms1(name, level, text, s1="Which term fits this description: {}?", s2="What does the term “{}” mean?"):
    rows = lines(text, 2, " = "); assert len(rows) > 5 and len({a for a, _ in rows}) == len({b for _, b in rows}) == len(rows), name
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(rows)); a, b = rows[i]; o = R.sample([r for r in rows if r[0] != a], 5); why = f"{up(a)}: {b}."
        if R.random() < .5: return mc(s1.replace("{}", b), up(a), [up(x[0]) for x in o], why, key=f"{name}{i}a")
        return mc(s2.replace("{}", a), up(b), [up(x[1]) for x in o], why, key=f"{name}{i}b")
def sets1(name, level, text, s_in="Which of these is an example of this: {}?", s_out="Which of these is **not** an example of this: {}?", s_of="What is this an example of: {}?"):
    """group : member ; member ; member"""
    gs = [(a, [y.strip() for y in b.split(";")]) for a, b in lines(text, 2, " : ")]; al = [m for _, ms in gs for m in ms]; assert len(set(al)) == len(al), name
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(gs)); g, ms = gs[i]; rest = [(x, h) for j, (h, xs) in enumerate(gs) if j != i for x in xs]; w = R.choice([0, 1, 2] if len(gs) > 3 and s_of else [0, 1])
        if w == 0: r = R.choice(ms); return mc(s_in.replace("{}", g), up(r), [up(x) for x, _ in R.sample(rest, min(5, len(rest)))], f"{up(r)}: {g}.")
        if w == 1:
            if len(ms) < 3: return None
            r, h = R.choice(rest); return mc(s_out.replace("{}", g), up(r), [up(x) for x in R.sample(ms, 3)], f"{up(r)}: {h}. All the others: {g}.")
        r = R.choice(ms); return mc(s_of.replace("{}", r), up(g), [up(h) for h, _ in R.sample([x for j, x in enumerate(gs) if j != i], min(5, len(gs) - 1))], f"{up(r)}: {g}.", key=f"{name}{r}")
def labs1(name, level, text):
    """story | independent variable | dependent variable | constant ;; constant | control group | other group ;; other ;; other"""
    rows = [(s, a, b, semi(c), g, semi(o)) for s, a, b, c, g, o in lines(text, 6)]
    for r in rows: assert len(r[3]) >= 2 and len(r[5]) == 3, r[0]
    @tpl(name, level)
    def _(R):
        i, w = R.randrange(len(rows)), R.randrange(5); s, a, b, c, g, o = rows[i]; k = f"{name}{i}{w}"; s += " "
        if w == 0: return mc(s + "What is the independent variable?", up(a), [up(b)] + [up(x) for x in c], f"It is what the scientists change on purpose: {a}. They measure the dependent variable: {b}.", key=k)
        if w == 1: return mc(s + "What is the dependent variable?", up(b), [up(a)] + [up(x) for x in c], f"It is what is measured as the result: {b}. The independent variable is what is changed: {a}.", key=k)
        if w == 2: return mc(s + "Which group is the control?", up(g), [up(x) for x in o], "The control shows what happens without the factor that is being tested, and the other groups are compared with it.", key=k)
        if w == 3: return mc(s + "Which statement is the null hypothesis?", f"{up(a)} has no effect on {b}", [f"{up(a)} affects {b}", f"{up(b)} has no effect on {a}", f"{up(a)} and {b} are both kept the same"], "The null hypothesis says that the factor that is changed has no effect on what is measured.", key=k)
        return mc(s + "Why must everything except one factor be the same in all groups?", f"So that a difference in {b} can be explained only by {a}", [f"So that {b} comes out the same in all groups", f"So that {a} does not have to be measured", "So that the experiment does not need a control group"], "If two factors change at once, it is not clear which of them caused the result.", key=k)
CI = " Take the mean ± 2 SE as the 95% confidence interval."
def errb1(name, level, text):
    """story | measured quantity | unit | control ;; group ;; group ;; group | low, high. A group with "+" or "-" at the end is the one that must differ, and the way it does."""
    rows = [(s, q, u, semi(g), *map(float, r.split(","))) for s, q, u, g, r in lines(text, 5)]
    for r in rows: assert len(r[3]) == 4 and r[5] > r[4] >= 0, r[0]
    @tpl(name, level)
    def _(R):
        s, q, u, gs, lo, hi = R.choice(rows); mk = [j for j, x in enumerate(gs) if x[-1] in "+-"]; sg = {"+": [1], "-": [-1]}[gs[mk[0]][-1]] if mk else [-1, 1]; gs = [x.rstrip("+-") for x in gs]; D = 10 if hi < 30 else 1; lo, hi = round(lo * D), round(hi * D); sp = hi - lo; e = [R.randint(max(1, sp // 40), max(2, sp // 18)) for _ in gs]; m = [R.randint(lo + sp // 4, hi - sp // 4)]; w = R.randrange(3); z = mk[0] if mk else R.choice([1, 2, 3, 0]) if w < 2 else R.choice([1, 1, 0]); y = z or 1
        for j in range(1, 4):
            b = 2 * (e[0] + e[j])
            d = (b + R.randint(max(1, sp // 20), max(2, sp // 5))) if j == z else R.randint(0, max(0, b - max(1, sp // 50))); m.append(m[0] + R.choice(sg if j == z else [-1, 1]) * d)
        if min(m) - 2 * max(e) < 0 or max(m) > hi * 1.2 or len(set(m)) < 4: return None
        f = lambda v: n_(F(v, D)); iv = lambda j: f"{f(m[j] - 2 * e[j])} to {f(m[j] + 2 * e[j])}"; un = "" if u == "-" else f", {u}"; k = range(4) if w < 2 else (0, y)
        t = f"{s}\n\n| group | mean {q}{un} | SE |\n|---|---|---|\n" + "\n".join(f"| {gs[j]} | {f(m[j])} | {f(e[j])} |" for j in k) + "\n\n"
        if w < 2: return fixed(t + f"Which group differs significantly from the group “{gs[0]}”?{CI}", [up(x) for x in gs[1:]] + ["None of them"], z - 1 if z else 3, f"The interval of the group “{gs[0]}” is {iv(0)}. " + (f"The interval of the group “{gs[z]}” is {iv(z)}, and only these two do not overlap." if z else "The intervals of all the other groups overlap with it."))
        o = [f"The mean {q} is significantly greater in the group “{gs[y]}”", f"The mean {q} is significantly smaller in the group “{gs[y]}”", "The difference is not significant, because the intervals overlap", "The difference is significant, because the two means are not equal"]; r = 2 if not z else 0 if m[y] > m[0] else 1
        return mc(t + f"Which conclusion do the data support?{CI}", o[r], [x for j, x in enumerate(o) if j != r], f"The intervals are {iv(0)} and {iv(y)}. They {'do not overlap, so the difference is significant' if z else 'overlap, so the difference is not significant'}.")
def rates1(name, level, text):
    """story | quantity | unit | unit of time | step of time | rates | start (0, or a number from which the quantity falls)"""
    rows = [(s, q, u, tu, int(h), [F(x) for x in k.split(",")], int(a)) for s, q, u, tu, h, k, a in lines(text, 7)]
    @tpl(name, level)
    def _(R):
        s, q, u, tu, h, ks, a = R.choice(rows); k = R.choice(ks); c = -1 if a else 1; v = [F(a)]
        for x in (1, 1, 1, F(1, 2), F(R.choice([0, 1]), 4)): v.append(v[-1] + c * k * h * x)
        if min(v) < 0 or not all(ok(x, 4) for x in v): return None
        t = [h * j for j in range(6)]; tb = f"{s}\n\n| time, {tu} | " + " | ".join(map(str, t)) + " |\n|" + "---|" * 7 + f"\n| {q}, {u} | " + " | ".join(n_(x) for x in v) + " |\n\n"; w = R.randrange(3); U_ = f" {u}/{tu}"; fall = "falls" if a else "grows"
        if w == 0: return an(R, tb + f"At what initial rate does the {q} {'fall' if a else 'grow'}?", k, [k * h, abs(v[5] - v[0]) / t[5], k / 2, 2 * k], f"In the first part of the table the change is even: ${n_(abs(v[1] - v[0]))}$ {u} in {h} {tu}. The rate is $\\frac{{{n_(abs(v[1] - v[0]))}}}{{{h}}} = {n_(k)}$.", U_)
        if w == 1: i, j = R.choice([(2, 4), (3, 5), (1, 4), (0, 5), (2, 5)]); d = abs(v[j] - v[i]); x = d / (t[j] - t[i]); return an(R, tb + f"What is the average rate of change of the {q} between {t[i]} and {t[j]} {tu}?", x, [d, v[j] / t[j], k, 2 * x], f"The {q} {fall} by ${n_(d)}$ {u} in {t[j] - t[i]} {tu}: $\\frac{{{n_(d)}}}{{{t[j] - t[i]}}} = {n_(x)}$.", U_) if ok(x) and x else None
        return mc(tb + "When does the process first become slower?", f"Between {t[3]} and {t[4]} {tu}", [f"Between {t[0]} and {t[1]} {tu}", f"Between {t[1]} and {t[2]} {tu}", f"Between {t[2]} and {t[3]} {tu}", f"Only after {t[5]} {tu}"], f"Up to {t[3]} {tu} the {q} changes by ${n_(k * h)}$ {u} in every {h} {tu}, and then by only ${n_(k * h / 2)}$ {u}.")
def pct1(name, level, text):
    """story with {a} and {b} | what changed | first values, after "+" or "-" if it can only grow or only fall"""
    rows = [(s, q, [int(x) for x in v.lstrip("+-").split(",")], v[0]) for s, q, v in lines(text, 3)]
    for r in rows: assert "{a}" in r[0] and "{b}" in r[0], r[0]
    @tpl(name, level)
    def _(R):
        s, q, v, g = R.choice(rows); a, p = R.choice(v), R.choice([-90, -80, -75, -60, -50, -40, -30, -25, -20, -15, -10, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80, 100, 120, 150]); b = F(a * (100 + p), 100)
        if b.denominator > 1 or g == "+" and p < 0 or g == "-" and p > 0: return None
        b = int(b); f = lambda x: f"It {'rose' if x > 0 else 'fell'} by {abs(x)}%"; o = {round(F(100 * (b - a), b)), -p, (b - a) if abs(b - a) < 100 else 2 * p, round(F(100 * b, a)), p // 2} - {p, 0}
        if any(abs(x - p) < 3 for x in o): return None
        return mc(s.replace("{a}", str(a)).replace("{b}", str(b)) + f" By what percent did the {q} change?", f(p), [f(x) for x in sorted(o)], f"$\\frac{{{b} - {a}}}{{{a}}} \\cdot 100\\% = {p}\\%$. The change is always compared with the first value.")
def fall_(d, a="greater", b="smaller"): return f"${10 ** d}$ times {a}" if d < 4 else f"$10^{{{d}}}$ times {a}"

# ================= 1.1 water =================
sets1("l11_prop", 1, """
cohesion of water molecules : water rises through the xylem as an unbroken column ; a drop of water on wax stays round ; an insect stands on the surface of a pond
adhesion of water : water clings to the polar cell walls of the xylem ; water spreads over clean glass ; a wet sheet of paper sticks to a window
the high specific heat of water : the sea keeps the climate of a coast mild ; a large lake warms up more slowly than the air above it ; the body does not overheat at once when muscles give off heat
the high heat of vaporization of water : sweat cools the skin ; transpiration cools a leaf in the sun ; a dog cools itself by panting
the lower density of ice than of liquid water : fish survive the winter under the ice of a lake ; ice cubes float in a glass ; a full bottle of water cracks in the freezer
water as a solvent of ions and polar substances : table salt comes apart into ions in the blood plasma ; phloem sap carries sugar ; roots take up mineral ions with soil water
""", "What is best explained by this property: {}?", "What is **not** explained by this property: {}?", "Which property of water explains this best: {}?")
deck1("l11_deck", 2, """
Why is a water molecule polar? | Oxygen attracts the shared electrons more strongly than hydrogen does | The molecule as a whole carries a negative charge ;; Its atoms are held together by ionic bonds ;; Hydrogen attracts the shared electrons more strongly than oxygen does | The oxygen end is slightly negative, and the hydrogen ends are slightly positive.
What holds the oxygen atom of one water molecule to a hydrogen atom of another? | A hydrogen bond | A polar covalent bond ;; An ionic bond ;; A peptide bond | It is the attraction between partial charges. The covalent bonds are inside each molecule.
Which bonds are broken when liquid water evaporates? | Hydrogen bonds between the molecules | Covalent bonds inside the molecules ;; Ionic bonds between the molecules ;; Covalent and hydrogen bonds alike | The vapor still consists of whole molecules of water.
A little detergent is added to a pond in a tank, and a water strider sinks. Why? | The detergent weakens the attraction between water molecules at the surface | The detergent makes the insect heavier ;; The detergent raises the density of the water ;; The detergent removes the oxygen from the water | The surface tension comes from cohesion.
Why does water spread on clean glass but form beads on a waxy leaf? | Water is attracted to polar glass but not to nonpolar wax | Water is attracted to nonpolar glass but not to polar wax ;; Wax is colder than glass ;; Wax dissolves in water | On wax the water molecules attract mostly each other.
How do water molecules turn around a chloride ion, which is negative? | With their hydrogen atoms toward the ion | With their oxygen atoms toward the ion ;; In random directions ;; With one hydrogen and the oxygen toward the ion | The hydrogen ends are slightly positive.
How do water molecules turn around a sodium ion, which is positive? | With their oxygen atoms toward the ion | With their hydrogen atoms toward the ion ;; In random directions ;; With one hydrogen and the oxygen toward the ion | The oxygen end is slightly negative.
Methane molecules have almost the same mass as water molecules, but methane boils at −161 °C. Why is its boiling point so low? | Its molecules do not form hydrogen bonds with each other | Its molecules are much larger than those of water ;; Its atoms are held together by weaker covalent bonds ;; Its molecules carry a full charge | C–H bonds are nonpolar, so the molecules attract each other only weakly.
A scientist imagines water whose molecules are not polar. What would change in a tree? | Water would not rise to the top leaves in an unbroken column | Water would rise faster and higher ;; The cell walls would turn into salts ;; The leaves would lose no water at all | Without polarity there is no hydrogen bonding, so there is no cohesion or adhesion.
Blood contains carbonic acid and hydrogen carbonate ions. What happens when a little acid gets into the blood? | Hydrogen carbonate ions bind the extra H⁺, and the pH hardly changes | Carbonic acid gives off more H⁺, and the pH falls sharply ;; Water turns all the extra H⁺ into oxygen ;; The pH rises sharply because of the hydrogen carbonate | This pair is a buffer.
Why is the water under the ice of a deep lake in winter about 4 °C and not 0 °C? | Water is the densest at about 4 °C and sinks to the bottom | Ice gives off cold upward only ;; Salt collects at the bottom of every lake ;; Fish warm the water with their bodies | Ice and the coldest water float above it.
Seeds soak up water and swell before they germinate. Which fact explains why starch and proteins hold so much water? | They have many polar groups that form hydrogen bonds with water | They have long nonpolar chains that repel water ;; They turn into lipids in water ;; They break the covalent bonds of water | Polar groups attract water molecules.
""")
facts1("l11_fact", 1, "water and hydrogen bonds", """
+ A single hydrogen bond is weaker than a covalent bond.
+ A water molecule has a slightly negative oxygen end.
+ Nonpolar substances such as oil dissolve poorly in water.
+ Much heat is needed to raise the temperature of water because hydrogen bonds must be broken first.
+ Hydrogen bonds in ice keep the molecules farther apart than in liquid water.
+ Cohesion is the attraction between molecules of the same substance.
+ The evaporation of water takes heat away from the surface.
+ A solution with pH 5 has more hydrogen ions than a solution with pH 6.
- Water molecules are joined to each other by covalent bonds.
- Ice sinks in liquid water because it is denser.
- A water molecule has a slightly negative hydrogen end.
- Oil dissolves in water because its molecules are polar.
- Water heats up faster than sand when both get the same amount of heat per gram.
- Adhesion is the attraction between two molecules of water.
- A solution with pH 9 is acidic.
- Hydrogen bonds in liquid water never break at room temperature.
""")
PHC = ["The pH of the water in a lake", "The pH in a culture of bacteria", "The pH of the soil water in a field", "The pH of the contents of a muscle cell", "The pH of milk with lactic acid bacteria", "The pH of a solution in a flask", "The pH of the water in an aquarium"]
@tpl("l11_ph", 2)
def _(R):
    a, b = R.choice([4, 5, 6, 7, 8, 9]), R.choice([2, 3, 4, 5, 6, 7, 8, 9]); d = abs(a - b)
    if not 1 <= d <= 4: return None
    dn = b < a; A, B = ("greater", "smaller") if dn else ("smaller", "greater"); ion = R.choice(["hydrogen", "hydrogen", "hydroxide"])
    if ion == "hydroxide": A, B = B, A
    return mc(f"{R.choice(PHC)} {'fell' if dn else 'rose'} from {a} to {b}. How did the concentration of {ion} ions change?", up("it became " + fall_(d, A)), ["It became " + x for x in (fall_(d, B), f"${d if d > 1 else 2}$ times {A}", fall_(d + 1, A), f"${10 * d if d > 1 else 5}$ times {A}")], f"One unit of pH is a factor of 10, so {d} unit{'s' if d > 1 else ''} {'are' if d > 1 else 'is'} a factor of $10^{{{d}}}$. " + ("The lower the pH, the more H⁺" if ion == "hydrogen" else "The lower the pH, the more H⁺ and the less OH⁻") + ".")
@tpl("l11_conc", 1)
def _(R):
    x = R.choice([2, 3, 4, 5, 6, 8, 9, 10, 11]); w = R.randrange(2); T_ = R.choice(["A solution", "Water from a pond", "A cleaning liquid", "A culture medium", "Juice from a plant", "A soil sample mixed with water"])
    if w: return mc(f"{T_} has an H⁺ concentration of $10^{{-{x}}}$ M. What is its pH, and is it acidic or basic?", f"pH {x}, {'acidic' if x < 7 else 'basic'}", [f"pH {x}, {'basic' if x < 7 else 'acidic'}", f"pH {14 - x}, {'acidic' if x > 7 else 'basic'}", f"pH {14 - x}, {'acidic' if x < 7 else 'basic'}"], f"The pH is the exponent without the minus sign. Below 7 is acidic, above 7 is basic.", key=f"{T_}{x}")
    return mc(f"{T_} has a pH of {x}. What is the concentration of H⁺ in it?", f"$10^{{-{x}}}$ M", [f"$10^{{-{14 - x}}}$ M", f"$10^{{{x}}}$ M", f"${x}$ M", f"$10^{{-{x + 1}}}$ M"], "$[\\mathrm{H^+}] = 10^{-\\mathrm{pH}}$.", key=f"{T_}{x}c")
SPH = {"water": 418, "ethanol": 244, "olive oil": 197, "dry sand": 84, "iron": 45, "glycerol": 243, "granite": 79, "acetone": 217}
@tpl("l11_heat", 2)
def _(R):
    s = R.sample(list(SPH), 4); w = R.randrange(3)
    if min(abs(SPH[a] - SPH[b]) for a in s for b in s if a != b) < 4: return None
    if w == 0 and "water" not in s: s[R.randrange(4)] = "water"
    r = max(s, key=SPH.get) if w < 2 else min(s, key=SPH.get); tb = "| substance | specific heat, J/(g·°C) |\n|---|---|\n" + "\n".join(f"| {x} | {n_(F(SPH[x], 100))} |" for x in s) + "\n\n"
    return mc(tb + ["Which liquid or solid would keep the temperature of a cell the most steady if the cell were filled with it?", "100 g of each substance at 20 °C gets the same amount of heat. Which one warms up the **least**?", "100 g of each substance at 20 °C gets the same amount of heat. Which one warms up the **most**?"][w], up(r), [up(x) for x in s if x != r], "The greater the specific heat, the more energy one gram needs to become 1 °C warmer, and the smaller the change of temperature.")
labs1("l11_lab", 2, """
Students put equal drops of water with 0, 1, 2, and 3% of soap on coins and counted how many drops a coin held before the water ran over. | the concentration of soap | the number of drops on a coin | the size of the drops ;; the kind of coin | the coins with water without soap | the coins with 1% of soap ;; the coins with 2% of soap ;; the coins with 3% of soap
Scientists dipped glass tubes 0.5, 1, 2, and 4 mm wide into the same water and measured how high it rose. They also dipped a wide dish with no tube. | the width of the tube | the height to which the water rises | the temperature of the water ;; the material of the tube | the wide dish without a tube | the tube 0.5 mm wide ;; the tube 2 mm wide ;; the tube 4 mm wide
Two equal plants stood in the sun. The leaves of one were covered with a film that stops transpiration, and the temperature of the leaves was measured. | the presence of the film on the leaves | the temperature of the leaves | the brightness of the light ;; the species of plant | the plant without the film | the plant with the film ;; a plant with the film in the dark ;; a plant of another species with the film
""")
# ================= 1.2 macromolecules =================
sets1("l12_class", 1, """
carbohydrates : glycogen ; cellulose ; starch ; chitin
lipids : cholesterol ; a triglyceride ; a phospholipid ; beeswax
proteins : hemoglobin ; keratin ; amylase ; insulin
nucleic acids : messenger RNA ; a plasmid ; transfer RNA ; the genome of HIV
""", "Which of these belongs to this class of molecules: {}?", "Which of these does **not** belong to this class of molecules: {}?", "To which class of molecules does this belong: {}?")
terms1("l12_term", 1, """
dehydration synthesis = a reaction that joins two monomers and releases a molecule of water
hydrolysis = a reaction that breaks a polymer apart and uses a molecule of water
peptide bond = a covalent bond that joins two amino acids
phosphodiester bond = a covalent bond that joins the nucleotides of one strand
ester bond = a covalent bond that joins a fatty acid to glycerol
glycosidic bond = a covalent bond that joins two simple sugars
disulfide bridge = a covalent bond between the R groups of two cysteines
saturated fatty acid = a chain with only single bonds between its carbon atoms
unsaturated fatty acid = a chain with at least one double bond between its carbon atoms
amphipathic molecule = a molecule with one hydrophilic part and one hydrophobic part
monosaccharide = a single sugar such as glucose or ribose
polypeptide = a chain of amino acids
nucleotide = a sugar, a phosphate group, and a nitrogenous base joined together
""")
deck1("l12_deck", 2, """
Bacteria grow in a medium with radioactive sulfur. Which molecules become radioactive? | Proteins | DNA ;; Glycogen ;; Triglycerides | Two amino acids, cysteine and methionine, contain sulfur.
Bacteria grow in a medium with radioactive phosphorus. Which molecules become radioactive? | Nucleic acids and phospholipids | Proteins and starch ;; Triglycerides and cellulose ;; Glycogen and amino acids | Phosphate groups are part of nucleotides and of phospholipids.
Which element is present in every amino acid but not in glucose? | Nitrogen | Oxygen ;; Hydrogen ;; Carbon | The amino group contains nitrogen.
A substance contains C, H, and O, with about twice as many H atoms as O atoms, and it dissolves well in water. What is it most likely to be? | A simple sugar | A triglyceride ;; A protein ;; A nucleic acid | Simple sugars have the formula (CH₂O)ₙ. A fat has far less oxygen, and it does not dissolve in water.
Why can people digest starch but not cellulose, though both are made of glucose? | The bonds between the glucose units have a different arrangement, and our enzymes fit only those of starch | Cellulose contains nitrogen, and starch does not ;; The glucose of cellulose has fewer carbon atoms ;; Cellulose is made of amino acids as well | Enzymes are specific to the shape of the bond.
Why does a gram of fat store more energy than a gram of starch? | Fat has more C–H bonds and less oxygen per gram | Fat has more nitrogen per gram ;; Starch has more C–H bonds per gram ;; Fat dissolves in water better | Fat is less oxidized, so more energy is released when it is oxidized.
Why do phospholipids form a bilayer in water? | Their heads attract water, and their tails avoid it | Their heads avoid water, and their tails attract it ;; They form covalent bonds with each other ;; They are joined to each other by peptide bonds | The tails hide from water in the middle of the layer.
Olive oil is a liquid at room temperature, and butter is solid. What explains it? | The double bonds of olive oil bend its chains, so they do not pack tightly | The chains of olive oil are straight and pack tightly ;; Butter contains more double bonds ;; Olive oil contains more protein | Unsaturated chains attract each other less.
What is the same in all 20 amino acids of proteins? | An amino group and a carboxyl group on the same carbon atom | The R group ;; A phosphate group ;; A ring with two nitrogen atoms | The amino acids differ only by the R group.
Which molecule carries information in the order of its monomers? | RNA | Glycogen ;; Cellulose ;; A triglyceride | The order of the four nucleotides can be different. In glycogen and cellulose every unit is the same.
Insects and fungi both build a strong polysaccharide that contains nitrogen. Which one? | Chitin | Cellulose ;; Starch ;; Glycogen | It forms the outer skeleton of insects and the cell walls of fungi.
What is produced when a triglyceride is fully hydrolyzed? | Glycerol and three fatty acids | Three glycerols and one fatty acid ;; Glucose and three amino acids ;; Glycerol and a phosphate group | Three molecules of water are used.
""")
facts1("l12_fact", 1, "biological macromolecules", """
+ Lipids are not made of a long chain of repeating monomers.
+ Each dehydration reaction releases one molecule of water.
+ DNA contains deoxyribose, and RNA contains ribose.
+ The R group gives an amino acid its chemical properties.
+ Animals store glucose as glycogen.
+ Steroids such as cholesterol have four joined carbon rings.
+ All proteins contain nitrogen.
+ Digestive enzymes carry out hydrolysis.
- Cellulose is a protein of plant cell walls.
- Hydrolysis joins monomers together.
- Triglycerides dissolve well in water.
- All amino acids have the same R group.
- RNA contains thymine in place of uracil.
- Saturated fatty acids have several double bonds.
- Starch is a polymer of amino acids.
- Enzymes are made of fatty acids.
""")
@tpl("l12_water", 1)
def _(R):
    w = R.randrange(4); n = R.choice([5, 8, 10, 12, 20, 25, 30, 40, 50, 60, 100, 120, 146, 153, 200, 250, 300, 500])
    if w == 0: m = R.choice(["amino acids", "glucose units", "nucleotides"]); return whole(R, f"One unbranched chain is built from {n} {m}. How many molecules of water are released?", n - 1, [n, n + 1, 2 * n], f"{n} monomers are joined by {n - 1} bonds, and each bond releases one molecule of water.")
    if w == 1: k = R.choice([2, 3, 4]); return whole(R, f"A protein consists of {k} separate chains with {n} amino acids each. How many peptide bonds does it contain?", k * (n - 1), [k * n - 1, k * n, n - 1], f"A chain of {n} amino acids has {n - 1} peptide bonds: $ {k} \\cdot {n - 1} = {k * (n - 1)}$.")
    if w == 2: m, t = R.choice([("polypeptide", "amino acids"), ("chain of starch without branches", "molecules of glucose")]); return whole(R, f"A {m} is fully hydrolyzed, and {n} {t} are formed. How many molecules of water are used?", n - 1, [n, n + 1, 1], f"{n - 1} bonds have to be broken, and each takes one molecule of water.")
    k = R.choice([2, 3, 4, 5, 6, 8, 10]); v = 180 * k - 18 * (k - 1); return whole(R, f"The molecular mass of glucose is 180, and that of water is 18. What is the molecular mass of an unbranched chain of {k} glucose units?", v, [180 * k, 180 * k - 18 * k, 180 * k + 18 * (k - 1)], f"$180 \\cdot {k} - 18 \\cdot {k - 1} = {v}$, because {k - 1} molecule{'s' if k > 2 else ''} of water left.")
@tpl("l12_test", 2)
def _(R):
    """Food tests: a table of colors."""
    ts = [("Benedict's solution, heated", "orange", "blue", "simple sugars"), ("iodine", "blue-black", "yellow-brown", "starch"), ("biuret reagent", "violet", "blue", "protein"), ("Sudan III", "a red layer", "no red layer", "lipids")]; b = R.randrange(1, 15); has = [x[3] for i, x in enumerate(ts) if b >> i & 1]; no = [x[3] for i, x in enumerate(ts) if not b >> i & 1]
    f = R.choice(["A student tests a sample of food", "An unknown liquid is tested", "An extract of seeds is tested", "A sample from a stomach is tested"]); nm = lambda x: up(x[0] if len(x) == 1 else " and ".join(x) if len(x) == 2 else ", ".join(x[:-1]) + ", and " + x[-1])
    al = [nm([t[3] for i, t in enumerate(ts) if c >> i & 1]) for c in range(1, 15) if bin(c ^ b).count("1") <= 2 and c != b]
    return mc(f"{f}. Simple sugars turn Benedict's solution from blue to orange, starch turns iodine blue-black, protein turns biuret reagent violet, and lipids give a red layer with Sudan III.\n\n| test | result |\n|---|---|\n" + "\n".join(f"| {t[0]} | {t[1] if b >> i & 1 else t[2]} |" for i, t in enumerate(ts)) + "\n\nWhat does the sample contain?", nm(has), R.sample(al, 4), "A test is positive only if the color has changed: " + "; ".join(f"{t[3]}, {'yes' if b >> i & 1 else 'no'}" for i, t in enumerate(ts)) + ".")
# ================= 1.3 structure and function =================
AA = {"nonpolar": "valine leucine isoleucine phenylalanine".split(), "polar without a charge": "serine threonine asparagine glutamine".split(), "negatively charged": "aspartate glutamate".split(), "positively charged": "lysine arginine".split()}
AK = {a: k for k, v in AA.items() for a in v}
@tpl("l13_rgroup", 2)
def _(R):
    w = R.randrange(2); a = R.choice(list(AK)); k = AK[a]; s = [x for x in AA[k] if x != a]; o = [x for x in AK if AK[x] != k]; d = lambda x: f"{up(x)} ({AK[x]})"
    if w: r = R.choice(s); return mc(f"{up(a)} has an R group that is {k}. A mutation puts another amino acid in its place. Which one is the **least** likely to change the shape of the protein?", d(r), [d(x) for x in R.sample(o, 4)], "An R group of the same kind keeps the same attractions inside the protein.")
    if len(s) < 3: return None
    r = R.choice(o); return mc(f"{up(a)} has an R group that is {k}. A mutation puts another amino acid in its place. Which one is the **most** likely to change the shape of the protein?", d(r), [d(x) for x in s], f"{up(r)} is {AK[r]}, so it attracts and repels other parts of the protein in another way.")
CMP = {"A": "T", "T": "A", "G": "C", "C": "G"}
P5, P3 = "5′-", "-3′"
@tpl("l13_strand", 1)
def _(R):
    s = "".join(R.choice("ACGT") for _ in range(R.choice([6, 7, 8]))); c = "".join(CMP[x] for x in s)
    if len(set(s)) < 3 or c == s[::-1]: return None
    return mc(f"One strand of DNA is {P5}{s}{P3}. Which strand pairs with it?", f"3′-{c}-5′", [f"5′-{c}-3′", f"3′-{s}-5′", f"5′-{s}-3′", f"3′-{c.replace('T', 'U')}-5′"], "A pairs with T, and G with C. The two strands run in opposite directions.")
@tpl("l13_chg", 2)
def _(R):
    a = R.randrange(12, 39); w = R.randrange(4); p, q = R.choice([("adenine", "guanine"), ("thymine", "cytosine"), ("guanine", "thymine"), ("cytosine", "adenine"), ("guanine", "adenine"), ("adenine", "cytosine")]); pr = {"adenine": "thymine", "thymine": "adenine", "guanine": "cytosine", "cytosine": "guanine"}; o = R.choice(["a wheat cell", "a bacterium", "a yeast cell", "a salmon", "a fruit fly", "a virus with double-stranded DNA"])
    if w < 2: return an(R, f"In the double-stranded DNA of {o} {a}% of the bases are {p}. What percent are {q}?", 50 - a, [a, 100 - 2 * a, 100 - a], f"{up(p)} and {pr[p]} make up {2 * a}%. The other {100 - 2 * a}% are divided equally: {50 - a}%.", "%")
    if w == 2: return an(R, f"In the double-stranded DNA of {o} {a}% of the bases are {p}. What percent of the base pairs are A–T pairs?", 2 * a if p in ("adenine", "thymine") else 100 - 2 * a, [a, 50 - a, 100 - 2 * a if p in ("adenine", "thymine") else 2 * a, 100 - a], "A pairs only with T and G only with C, so the two bases of a pair have equal shares." + f" {up(p)} with {pr[p]}: {2 * a}%.", "%")
    b = [a, R.randrange(10, 30), R.randrange(10, 30)]; b.append(100 - sum(b))
    if not 8 < b[3] < 45 or abs(b[0] - b[1]) < 3 or abs(b[2] - b[3]) < 3: return None
    return mc(f"The nucleic acid of a virus has {b[0]}% A, {b[1]}% T, {b[2]}% G, and {b[3]}% C. What is it?", "Single-stranded DNA", ["Double-stranded DNA", "Single-stranded RNA", "Double-stranded RNA"], "There is T and no U, so it is DNA. A is not equal to T, so the strands are not paired.")
sets1("l13_level", 1, """
the primary structure of a protein : the order of amino acids in the chain ; the number of amino acids in the chain ; the peptide bonds between neighbors
the secondary structure of a protein : an alpha helix ; a beta sheet ; hydrogen bonds between parts of the backbone
the tertiary structure of a protein : nonpolar R groups gathered inside one chain ; an ionic bond between R groups of one chain ; a disulfide bridge inside one chain
the quaternary structure of a protein : four chains joined in hemoglobin ; two chains that form one working enzyme ; three chains twisted together in collagen
""", "Which of these belongs to this level: {}?", "Which of these does **not** belong to this level: {}?", "To which level does this belong: {}?")
deck1("l13_deck", 2, """
An enzyme is heated to 80 °C, and it stops working. Its chain is still whole. What has changed? | Its three-dimensional shape | The order of its amino acids ;; The number of its amino acids ;; Its peptide bonds | Heat breaks weak bonds between R groups, and the active site loses its shape.
In sickle cell disease one polar amino acid of hemoglobin is replaced by a nonpolar one. Why do the molecules stick together? | Nonpolar patches on their surface attract each other in water | They form new peptide bonds with each other ;; They lose all their hydrogen bonds ;; Their genes join together | The change of one R group changes how the whole protein behaves.
Where are nonpolar R groups usually found in a protein that is dissolved in the cytosol? | In the core of the protein, away from water | On the surface, next to water ;; Only at the two ends of the chain ;; Bound to DNA | It is the hydrophobic effect.
Where are nonpolar R groups of a membrane protein most likely to be? | In the part that passes through the lipid bilayer | In the part that faces the cytosol ;; In the part that faces the blood ;; Only in the active site | There they touch the nonpolar tails of the lipids.
At which end does a growing strand of DNA get new nucleotides? | At the 3′ end, which has a free OH group | At the 5′ end, which has a phosphate group ;; At both ends at the same speed ;; In the middle of the strand | Synthesis goes in the 5′ to 3′ direction.
Why is a piece of DNA rich in G–C pairs harder to separate into strands by heat? | A G–C pair has three hydrogen bonds, and an A–T pair has two | A G–C pair is held by covalent bonds ;; G and C are heavier than A and T ;; A–T pairs have no hydrogen bonds | More bonds take more energy.
Why is glycogen, with its many branches, good as a quick source of glucose? | Enzymes can work at many ends at once | Its bonds are weaker than in starch ;; It dissolves cell membranes ;; It contains amino acids | More ends give a faster release.
Straight chains of cellulose lie next to each other in a plant cell wall. What makes the wall strong? | Hydrogen bonds between neighboring chains | Peptide bonds between neighboring chains ;; Lipids between the chains ;; Ionic bonds between glucose units | Each single bond is weak, but there are very many of them.
Which change can turn a protein off without any change in its gene? | A change of pH that alters the charges of R groups | A silent mutation ;; The copying of DNA ;; A change in the number of its exons | Ionic bonds between R groups break, and the shape changes.
Which feature of DNA lets a cell copy it exactly? | Each strand sets the order of bases in the other | Both strands have the same order of bases ;; The bases are on the outside of the helix ;; The sugar differs from one nucleotide to the next | A pairs with T, and G pairs with C.
A chemical breaks disulfide bridges. Which level of structure does it change directly? | Tertiary | Primary ;; Secondary ;; None of the levels | A disulfide bridge joins two R groups far apart in the chain. The order of amino acids stays the same.
How does RNA that is single-stranded, such as transfer RNA, take a definite shape? | Its own bases pair with each other where the chain folds | Its sugars form peptide bonds ;; It is always wound around proteins ;; Its bases turn into amino acids | Complementary parts of one chain form hydrogen bonds.
""")
facts1("l13_fact", 1, "structure and function of molecules", """
+ The two strands of DNA run in opposite directions.
+ A change of one amino acid can change the shape of a whole protein.
+ Adenine and guanine are purines, with two rings.
+ The shape of a protein depends on the order of its amino acids.
+ Hydrogen bonds hold the two strands of DNA together.
+ Denaturation destroys the shape of a protein but leaves its peptide bonds whole.
+ The backbone of DNA is made of sugars and phosphates.
+ An alpha helix is held by hydrogen bonds of the backbone.
- The two strands of DNA have the same order of bases.
- Every change of an amino acid destroys a protein.
- Guanine pairs with adenine in DNA.
- The bases of DNA are joined to each other by peptide bonds.
- A protein made of one chain has a quaternary structure.
- Uracil is found in DNA in place of thymine.
- Denaturation changes the order of the amino acids in a protein.
- Nonpolar R groups are attracted to water.
""")
# ================= 2.1 cell structure =================
deck1("l21_deck", 2, """
Cells of the pancreas make large amounts of enzymes and send them out. Which organelle is especially large in them? | Rough endoplasmic reticulum | Smooth endoplasmic reticulum ;; Central vacuole ;; Chloroplast | Its ribosomes make proteins for export.
Cells of the liver break down drugs and poisons. Which organelle is especially large in them? | Smooth endoplasmic reticulum | Rough endoplasmic reticulum ;; Central vacuole ;; Nucleolus | Its enzymes make lipids and neutralize poisons.
A muscle cell of the heart works without rest. Which organelle fills a large part of it? | Mitochondria | Lysosomes ;; Chloroplasts ;; Nucleoli | They make the ATP for its contractions.
Which path does a protein that leaves the cell follow? | Rough ER, Golgi apparatus, vesicle, cell membrane | Golgi apparatus, rough ER, nucleus, cell membrane ;; Nucleus, mitochondrion, vesicle, rough ER ;; Smooth ER, lysosome, chloroplast, cell membrane | The ER folds the protein, and the Golgi apparatus finishes, sorts, and packs it.
In one disease the lysosomes lack an enzyme. What happens in the cells? | Large molecules that are not broken down pile up | The cells stop making ribosomes ;; The cells make glucose from light ;; DNA leaves the nucleus | Tay–Sachs disease is an example.
Which structure is found in both bacteria and animal cells? | Ribosomes | Nucleus ;; Mitochondria ;; Golgi apparatus | All cells make proteins on ribosomes.
Why are most cells small? | A small cell has more surface for each unit of volume | A small cell has less surface for each unit of volume ;; A large cell cannot contain DNA ;; A small cell needs no nutrients | Substances enter through the surface, and the volume uses them.
The cells that line the small intestine have many tiny folds, microvilli. What do they give? | More surface for taking in nutrients | More volume with the same surface ;; More DNA for the cell ;; A place for photosynthesis | The volume hardly changes, and the surface grows many times.
A poison stops the movement of vesicles along microtubules. What is disturbed first? | The transport of proteins from the ER to the Golgi apparatus | The diffusion of oxygen into the cell ;; The pairing of bases in DNA ;; The osmosis of water | Vesicles are carried along the cytoskeleton.
Which part of a plant cell keeps it from bursting in pure water? | The cell wall | The cell membrane ;; The nucleus ;; The chloroplasts | The wall pushes back on the swelling cell.
Where are the proteins that work in the cytosol made? | On free ribosomes | On ribosomes of the rough ER ;; In the smooth ER ;; In the lysosomes | Ribosomes of the rough ER make proteins for membranes, lysosomes, and export.
A cell without which structure could not put ribosomes together? | Nucleolus | Central vacuole ;; Lysosome ;; Golgi apparatus | Ribosomal RNA is made there and joined with proteins.
""")
facts1("l21_fact", 1, "the structure of cells", """
+ Ribosomes are made of RNA and protein.
+ Bacteria have no nucleus.
+ The Golgi apparatus changes and sorts proteins.
+ Plant cells have mitochondria as well as chloroplasts.
+ The membrane of the nucleus has pores through which RNA leaves.
+ The smooth ER makes lipids.
+ Lysosomes work best in an acidic medium.
+ The rough ER has ribosomes on its surface.
- Ribosomes are surrounded by a double membrane.
- Plant cells have chloroplasts in place of mitochondria.
- Bacteria have no ribosomes.
- Lysosomes make ATP from sugars.
- The cell wall decides which substances enter the cell.
- The smooth ER makes proteins for export.
- The Golgi apparatus copies DNA.
- Animal cells have a wall of cellulose.
""")
@tpl("l21_sav", 2)
def _(R):
    w = R.randrange(4); a = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30])
    if w == 0: return an(R, f"A cell has the shape of a cube with a side of {a} µm. What is the ratio of its surface area (µm²) to its volume (µm³)?", F(6, a), [F(a, 6), 6 * a, F(6, a * a), F(1, a)], f"$\\frac{{6a^2}}{{a^3}} = \\frac{{6}}{{a}} = \\frac{{6}}{{{a}}} = {n_(F(6, a))}$.") if ok(F(6, a)) and a not in (1, 6) else None
    if w == 1: r = a; return an(R, f"A cell is a sphere with a radius of {r} µm. What is the ratio of its surface area (µm²) to its volume (µm³)? Use $S = 4\\pi r^2$ and $V = \\frac{{4}}{{3}}\\pi r^3$.", F(3, r), [F(r, 3), 3 * r, F(4, r), F(3, r * r)], f"$\\frac{{4\\pi r^2}}{{\\frac{{4}}{{3}}\\pi r^3}} = \\frac{{3}}{{r}} = {n_(F(3, r))}$.") if ok(F(3, r)) and r not in (1, 3) else None
    if w == 2:
        bs = R.sample([(x, y, z) for x in (1, 2, 3, 4) for y in (2, 3, 4, 5, 6) for z in (4, 5, 6, 8, 10, 12) if x <= y <= z], 4); q = lambda b: F(2 * (b[0] * b[1] + b[1] * b[2] + b[0] * b[2]), b[0] * b[1] * b[2]); v = sorted(map(q, bs))
        if v[3] - v[2] < F(1, 10): return None
        r = max(bs, key=q); nm = lambda b: f"{b[0]} × {b[1]} × {b[2]} µm"; return mc("Four cells have the shape of a box. Which one exchanges substances with its surroundings the fastest for its volume?", nm(r), [nm(b) for b in bs if b != r], "It has the greatest ratio of surface to volume: " + "; ".join(f"{nm(b)}: {n_(F(round(q(b) * 100), 100))}" for b in bs) + ".")
    k = R.choice([2, 3, 4, 5, 10]); return mc(f"A round cell grows until its radius is {k} times greater. How does the ratio of its surface to its volume change?", f"It becomes {k} times smaller", [f"It becomes {k} times greater", f"It becomes {k ** 2} times smaller", f"It becomes {k ** 3} times greater", "It stays the same"], f"The surface grows ${k}^2$ times and the volume ${k}^3$ times, so the ratio falls {k} times.")
labs1("l21_lab", 2, """
Cubes of agar with a pink dye and sides of 1, 2, 3, and 4 cm were put into acid, which removes the color. After 10 minutes the students measured what part of each cube had lost its color. | the size of the cube | the part of the cube that lost its color | the concentration of the acid ;; the time in the acid | a cube that lies in water without acid | the cube with a side of 1 cm ;; the cube with a side of 2 cm ;; the cube with a side of 4 cm
Cells of the pancreas got a drug that stops the work of the Golgi apparatus in doses of 0, 1, 5, and 10 µM. The amount of enzyme outside the cells was measured after an hour. | the dose of the drug | the amount of enzyme outside the cells | the number of cells ;; the temperature | the cells with 0 µM of the drug | the cells with 1 µM of the drug ;; the cells with 5 µM of the drug ;; the cells with 10 µM of the drug
""")
errb1("l21_err", 2, """
Scientists counted mitochondria in cells of different organs of a mouse. | number of mitochondria in a cell | - | skin ;; fat tissue ;; cartilage ;; heart+ | 200, 1800
The length of microvilli was measured in the intestine of rats on four diets. | length of microvilli | µm | usual diet ;; much fat ;; much fiber ;; much protein | 0.5, 3
""")
# ================= 2.2 membranes =================
sets1("l22_pass", 1, """
substances that cross the lipid bilayer without any protein : oxygen ; carbon dioxide ; nitrogen gas ; a steroid hormone
substances that need a membrane protein to cross quickly : sodium ions ; glucose ; chloride ions ; amino acids
""", "Which of these belongs to the {}?", "Which of these does **not** belong to the {}?", None)
terms1("l22_term", 1, """
fluid mosaic model = a picture of the membrane as a moving layer of lipids with proteins in it
integral protein = a protein that passes through the lipid bilayer
peripheral protein = a protein attached to one surface of the membrane
glycoprotein = a membrane protein with a chain of sugars, by which cells recognize each other
aquaporin = a channel for water molecules
selective permeability = the property of letting some substances through and stopping others
phospholipid = a molecule with a polar head and two nonpolar tails
cholesterol = a lipid that keeps an animal membrane from becoming too fluid or too stiff
receptor = a membrane protein that binds a signal molecule
""", "Which term or part of a membrane fits this description: {}?", "What is true about this term or part of a membrane: {}?")
deck1("l22_deck", 2, """
How do the cells of a reindeer's legs, which are close to the snow, differ from the cells of its body? | Their membranes have more unsaturated fatty acids | Their membranes have more saturated fatty acids ;; Their membranes have no proteins ;; Their membranes have one layer of lipids | Bent chains keep the membrane fluid in the cold.
What does cholesterol do in the membrane of an animal cell at a high temperature? | It limits the movement of phospholipids | It makes the membrane leak ions ;; It breaks phospholipids apart ;; It carries glucose across | At a low temperature it keeps the lipids from packing too tightly.
A small nonpolar molecule and a small ion meet a pure lipid bilayer. What happens? | The molecule passes through, and the ion does not | The ion passes through, and the molecule does not ;; Both pass through equally fast ;; Neither of them passes through | The inner part of the bilayer is nonpolar and repels charges.
The sugar chains of membrane glycoproteins are always on the same side. Which one? | On the outer surface of the cell | On the inner surface of the cell ;; In the middle of the bilayer ;; On both surfaces equally | There they serve to recognize other cells.
Membrane proteins of a human cell were marked with a red dye and those of a mouse cell with a green one. The cells were fused, and after 40 minutes the colors were mixed. What does this show? | Proteins can move sideways in the membrane | Proteins are fixed in place ;; The membrane has no lipids ;; Proteins leave the membrane and return | This is the “fluid” part of the fluid mosaic model.
The same experiment with fused cells was repeated at 2 °C, and the colors hardly mixed. Why? | The membrane is less fluid in the cold | Proteins lose their color in the cold ;; The cells do not have proteins in the cold ;; Diffusion is faster in the cold | Lipids move more slowly and pack more tightly.
Which amino acids are expected in the part of a protein that lies inside the bilayer? | Those with nonpolar R groups | Those with negative R groups ;; Those with positive R groups ;; Those with polar R groups | They touch the nonpolar tails of the lipids.
Why does a transplanted organ often get attacked by the body? | The glycoproteins on its cells are different from the body's own | Its cells have no membranes ;; Its cells have no DNA ;; Its phospholipids have no heads | Immune cells recognize foreign surface molecules.
A bacterium is moved from 37 °C to 15 °C. How will the lipids of its membrane change after a while? | The share of unsaturated fatty acids will grow | The share of saturated fatty acids will grow ;; The tails will become longer and straighter ;; The bilayer will turn into a single layer | It restores the fluidity of the membrane.
Which molecule crosses a pure lipid bilayer the **slowest**? | A potassium ion | Oxygen ;; Carbon dioxide ;; Ethanol | A full charge keeps it out of the nonpolar middle.
What do plant cells have outside the membrane that animal cells do not? | A wall of cellulose | A layer of cholesterol ;; A layer of DNA ;; A second nucleus | It gives support and limits how far the cell can swell.
""")
facts1("l22_fact", 1, "the cell membrane", """
+ The tails of phospholipids face each other in the middle of the membrane.
+ Small nonpolar molecules cross the membrane easily.
+ Membrane proteins can move sideways.
+ Double bonds in fatty acids make a membrane more fluid.
+ Water crosses the membrane faster through aquaporins.
+ The membranes of organelles are also made of phospholipid bilayers.
+ The two sides of a membrane carry different proteins and sugars.
- The heads of phospholipids are hydrophobic.
- Ions cross the lipid bilayer more easily than oxygen does.
- All membrane proteins are fixed in place.
- The membrane is made of one layer of phospholipids.
- Saturated fatty acids make a membrane more fluid.
- Cholesterol is found in the nucleus and not in membranes.
- Glucose passes freely between the phospholipids.
""")
@tpl("l22_fluid", 2)
def _(R):
    n = R.sample(range(12, 78, 4), 4); w = R.randrange(2); nm = ["Culture 1", "Culture 2", "Culture 3", "Culture 4"]; i = n.index(max(n) if w else min(n)); sp = R.choice(["a soil bacterium", "a yeast", "a green alga", "a sea bacterium"])
    return mc(f"Four cultures of {sp} grew for a long time at different temperatures: 10, 20, 30, and 40 °C. The fatty acids of their membranes were studied.\n\n| culture | unsaturated fatty acids, % |\n|---|---|\n" + "\n".join(f"| {k[-1]} | {v} |" for k, v in zip(nm, n)) + f"\n\nWhich culture most likely grew at {'10' if w else '40'} °C?", nm[i], [x for j, x in enumerate(nm) if j != i], "Unsaturated fatty acids keep a membrane fluid in the cold, so their share is the greatest at the lowest temperature." if w else "At a high temperature the membrane needs more saturated fatty acids, or it would become too fluid.")
@tpl("l22_layer", 2)
def _(R):
    a, n = R.choice([80, 90, 100, 110, 120, 130, 140, 150, 160]), R.choice([2, 3, 4, 5, 6, 8, 10]); w = R.randrange(2); S = a * n
    if w: return an(R, f"The lipids of {n} million red blood cells were spread on water in a layer one molecule thick. The surface of one cell is {a} µm². What area did the lipids cover if the membrane is a bilayer? The cells have no inner membranes.", 2 * S, [S, 4 * S, F(S, 2)], f"Two layers of lipids cover twice the surface of the cells: $2 \\cdot {n} \\cdot {a} = {2 * S}$.", " million µm²")
    k = R.choice([1, 2, 2]); return mc(f"The membranes of an unknown cell have a total surface of {S} µm². All their lipids were spread on water in a layer one molecule thick, and they covered {k * S} µm². What does this show?", ["The membrane has one layer of lipids", "The membrane has two layers of lipids"][k - 1], [["The membrane has two layers of lipids", "The membrane has one layer of lipids"][k - 1], "The membrane has no lipids", "The membrane has four layers of lipids"], f"$\\frac{{{k * S}}}{{{S}}} = {k}$.")
labs1("l22_lab", 2, """
Pieces of beet lay for 15 minutes in water at 5, 25, 45, and 65 °C. The red pigment leaves a cell only if its membranes are damaged. The amount of pigment in the water was measured. | the temperature of the water | the amount of pigment in the water | the size of the pieces ;; the time in the water | the pieces at 25 °C, the usual temperature of the plant | the pieces at 5 °C ;; the pieces at 45 °C ;; the pieces at 65 °C
Pieces of beet lay in 0, 10, 20, and 40% ethanol, and the amount of red pigment that left the cells was measured. | the concentration of ethanol | the amount of pigment outside the cells | the temperature ;; the size of the pieces | the pieces in water without ethanol | the pieces in 10% ethanol ;; the pieces in 20% ethanol ;; the pieces in 40% ethanol
""")
errb1("l22_err", 2, """
Pieces of beet lay in water with different substances. The more the membranes are damaged, the more pigment leaves the cells. | absorbance of the solution ×100 | - | water ;; 2% salt ;; 2% sugar ;; 2% detergent+ | 5, 90
Artificial membranes were made from different lipids, and the rate at which glucose leaks through them was measured. | leak of glucose | nmol/min | phospholipids only ;; with cholesterol ;; with a carrier of glucose+ ;; with a glycolipid | 2, 25
""")
# ================= 2.3 transport =================
sets1("l23_type", 1, """
simple diffusion : oxygen goes from the blood into a muscle cell ; carbon dioxide leaves a leaf cell in the dark ; a steroid hormone enters a cell
facilitated diffusion : glucose enters a red blood cell down its gradient through a carrier ; potassium ions leave a neuron through an open channel ; sodium ions enter a neuron through an open channel
active transport : a pump moves sodium ions out of the cell with ATP ; root cells take up nitrate from soil where it is scarcer than in the cell ; H⁺ is pumped into a lysosome
endocytosis : a white blood cell swallows a bacterium ; an amoeba surrounds its food ; a cell takes in cholesterol in a vesicle
exocytosis : a neuron releases a neurotransmitter from vesicles ; a gland cell sends out insulin ; a plant cell sends out material for its wall in vesicles
""")
deck1("l23_deck", 2, """
The rate of entry of a substance stops growing when its concentration outside becomes very high. What does this show? | It moves through carrier proteins, and all of them are busy | It moves by simple diffusion ;; The membrane has been destroyed ;; The substance is turned into water | Simple diffusion has no such limit.
A poison stops the making of ATP. Which process stops first? | The pumping of sodium ions out of the cell | The diffusion of oxygen into the cell ;; The flow of water through aquaporins ;; The flow of potassium through open channels | Only active transport needs ATP.
How does a cell use a gradient of H⁺ to bring in sucrose against its gradient? | H⁺ flows back in together with sucrose through one protein | Sucrose flows through an open ion channel ;; Sucrose dissolves in the lipid tails ;; H⁺ breaks sucrose into ions | It is cotransport. The gradient itself was made with ATP.
What is the same in simple and facilitated diffusion? | Substances move down their gradient without ATP | Both need a carrier protein ;; Both use ATP ;; Both move substances against their gradient | The difference is the protein.
The sodium–potassium pump moves 3 Na⁺ out and 2 K⁺ in. What does this do to the membrane? | The inside becomes more negative than the outside | The inside becomes more positive than the outside ;; The charges on both sides become equal ;; The membrane loses its proteins | Each turn takes one extra positive charge out.
Two solutions with different concentrations of a dye are separated by a membrane that lets the dye through. What happens in the end? | The concentrations are equal, and the molecules go on moving both ways | The molecules stop moving ;; All the dye gathers on one side ;; The dye moves only from left to right | At equilibrium there is no net movement.
In cystic fibrosis a channel for chloride ions does not work. Why is the mucus in the lungs thick? | Fewer ions leave the cells, so less water follows them by osmosis | More ions leave the cells, so more water follows them ;; The cells make no membranes ;; Water is pumped out with ATP | Water follows the solutes.
Which change makes the diffusion of oxygen through a membrane faster? | A greater difference in concentration | A thicker membrane ;; A smaller surface ;; A lower temperature | The steeper the gradient, the faster the net movement.
Why do cells of a kidney tubule that take back glucose have many mitochondria? | They use ATP to keep up the ion gradients that bring glucose in | They use ATP to let oxygen in ;; They store glucose in mitochondria ;; They make glucose from light | Glucose is taken up with sodium ions, and a pump sends the sodium back out.
A cell takes in a large protein from outside. Which way is possible? | In a vesicle made of the cell membrane | Between the phospholipids ;; Through an aquaporin ;; Through an ion channel | Large molecules enter by endocytosis.
A protein carries glucose but not fructose, though both have the formula C₆H₁₂O₆. Why? | The molecules have different shapes, and the carrier fits only one | Fructose is heavier than glucose ;; Fructose has a charge ;; Fructose is an ion | Carriers are specific, like enzymes.
""")
facts1("l23_fact", 1, "movement across the cell membrane", """
+ Active transport moves substances from a lower to a higher concentration.
+ Diffusion does not need the energy of ATP.
+ Channel proteins let ions through down their gradient.
+ During exocytosis a vesicle joins the cell membrane.
+ Facilitated diffusion needs a membrane protein.
+ A gradient of ions stores energy.
+ At equilibrium molecules cross the membrane in both directions at the same rate.
- Facilitated diffusion uses ATP.
- Active transport always moves substances down their gradient.
- Oxygen enters cells through ion pumps.
- During endocytosis the surface of the cell membrane grows.
- Molecules stop moving when the concentrations become equal.
- A channel protein can move ions against their gradient.
- The sodium–potassium pump works without ATP.
""")
IONS = [("sodium ions", 12, 145), ("potassium ions", 140, 4), ("chloride ions", 10, 110), ("glucose", 1, 5), ("nitrate ions", 30, 1), ("magnesium ions", 20, 2), ("phosphate ions", 15, 1), ("an amino acid", 8, 2), ("lactate ions", 12, 2), ("sucrose", 2, 20)]
@tpl("l23_dir", 2)
def _(R):
    s, i, o = R.choice(IONS); z = R.choice([F(1), F(1), F(3, 2), F(2)]); i, o = i * z, o * z; into = R.random() < .5; act = (i > o) == into; c = R.choice(["A cell", "A nerve cell", "A root cell", "A kidney cell", "A yeast cell"])
    if s in ("nitrate ions", "sucrose") and c in ("A nerve cell", "A kidney cell") or s == "lactate ions" and c == "A root cell": return None
    w = R.randrange(2); t = f"{c} contains {n_(i)} mM of {s}, and there are {n_(o)} mM outside. " + (f"The cell takes in more {s}." if into else f"The {s} leave the cell." if s.endswith("ions") else f"{up(s)} leaves the cell.")
    if w: return mc(t + " Which process is it?", "Active transport, against the gradient" if act else "Facilitated diffusion, down the gradient", ["Facilitated diffusion, down the gradient" if act else "Active transport, against the gradient", "Osmosis, toward the greater concentration of the solute", "Simple diffusion between the phospholipids"], f"The movement is from {n_(o if into else i)} mM to {n_(i if into else o)} mM, " + ("to the higher concentration, so it takes energy." if act else "to the lower concentration. Charged and polar particles need a protein."))
    return mc(t + " Does this movement need energy from the cell?", f"{'Yes' if act else 'No'}, it goes toward the {'higher' if act else 'lower'} concentration", [f"{'No' if act else 'Yes'}, it goes toward the {'higher' if act else 'lower'} concentration", f"{'No' if act else 'Yes'}, it goes toward the {'lower' if act else 'higher'} concentration", "Yes, because every movement across a membrane needs ATP"], "Movement down the gradient goes by itself, and movement against it needs energy.")
@tpl("l23_pump", 2)
def _(R):
    n = R.choice([10, 20, 30, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 1000]); w = R.randrange(4); s = "One turn of the sodium–potassium pump uses 1 ATP, moves 3 Na⁺ out of the cell, and brings 2 K⁺ in. "
    if w == 0: return whole(R, s + f"How many sodium ions leave the cell when {n} ATP are used?", 3 * n, [2 * n, n, 5 * n], f"$3 \\cdot {n} = {3 * n}$.")
    if w == 1: return whole(R, s + f"{6 * n} sodium ions left the cell. How many potassium ions came in?", 4 * n, [6 * n, 9 * n, 2 * n], f"That is $\\frac{{{6 * n}}}{{3}} = {2 * n}$ turns, and each brings 2 K⁺: {4 * n}.")
    if w == 2: return whole(R, s + f"How many more positive charges leave the cell than enter it when {n} ATP are used?", n, [3 * n, 5 * n, 2 * n], f"Each turn takes out $3 - 2 = 1$ charge more, so {n} turns take out {n}.")
    return whole(R, s + f"How many ATP does a cell need to move {6 * n} sodium ions?", 2 * n, [6 * n, 18 * n, 3 * n], f"$\\frac{{{6 * n}}}{{3}} = {2 * n}$.")
@tpl("l23_sat", 3)
def _(R):
    c = [1, 2, 4, 8, 16]; a = R.choice([3, 4, 5, 6, 8, 10]); k = R.choice([2, 4]); V = R.choice([40, 60, 80, 100, 120]); A = [a * x for x in c]; B = [round(V * x / (k + x)) for x in c]; w = R.randrange(3); tb = "The rate at which two substances enter a cell was measured at different concentrations outside.\n\n| concentration, mM | " + " | ".join(map(str, c)) + " |\n|" + "---|" * 6 + "\n| rate for X | " + " | ".join(map(str, A)) + " |\n| rate for Y | " + " | ".join(map(str, B)) + " |\n\n"
    e = f"The rate for X is always {a} times the concentration. The rate for Y grows more and more slowly, because its carrier proteins fill up."
    if w == 0: return mc(tb + "How do the substances most likely enter?", "X by simple diffusion, Y through a carrier protein", ["X through a carrier protein, Y by simple diffusion", "Both by simple diffusion", "Both through the same carrier protein"], e)
    if w == 1: return whole(R, tb + "Which rate is expected for X at 32 mM?", 32 * a, [16 * a, 20 * a, V], e + f" $32 \\cdot {a} = {32 * a}$.")
    return mc(tb + "What would make the greatest possible rate for Y higher?", "More carrier proteins in the membrane", ["A still higher concentration of Y only", "A thicker layer of phospholipids", "A lower temperature"], "When all the carriers are busy, only more carriers can raise the rate.")
labs1("l23_lab", 2, """
Yeast cells were kept in a solution of an amino acid with 0, 1, 2, and 4 mM of a poison that stops the making of ATP. The amount of the amino acid inside the cells was measured. | the concentration of the poison | the amount of the amino acid inside the cells | the number of cells ;; the concentration of the amino acid | the cells without the poison | the cells with 1 mM of the poison ;; the cells with 2 mM of the poison ;; the cells with 4 mM of the poison
Bags that let small molecules through were filled with the same dye and put into water at 10, 20, 30, and 40 °C. The amount of dye outside was measured after 20 minutes. Room temperature is 20 °C. | the temperature of the water | the amount of dye outside the bag | the volume of the bag ;; the concentration of the dye in the bag | the bag at room temperature | the bag at 10 °C ;; the bag at 30 °C ;; the bag at 40 °C
""")
# ================= 2.4 osmosis =================
RT = lambda t: F(831, 10000) * (273 + t)
r1 = lambda v: F(round(v * 10), 10)
PSI = "\\Psi"
@tpl("l24_solute", 2)
def _(R):
    c = F(R.randrange(5, 65, 5), 100); t = R.choice([17, 20, 22, 25, 27, 30]); s, i = R.choice([("sucrose", 1), ("sucrose", 1), ("glucose", 1), ("NaCl", 2)]); v = r1(-i * c * RT(t)); x = {r1(-c * RT(t) * (2 if i == 1 else 1)), -v, r1(-i * c * F(831, 10000) * t)}
    return an(R, f"What is the solute potential of a {n_(c)} M solution of {s} at {t} °C? Use ${PSI}_S = -iCRT$ with $R = 0.0831$ L·bar/(mol·K)" + (", and $i = 2$ for NaCl." if i == 2 else f", and $i = 1$ for {s}."), v, sorted(x), f"The temperature is ${273 + t}$ K. ${PSI}_S = -{i} \\cdot {n_(c)} \\cdot 0.0831 \\cdot {273 + t} \\approx {n_(v)}$ bar.", " bar")
@tpl("l24_sum", 1)
def _(R):
    p, s = F(R.randrange(0, 90, 5), 10), F(-R.randrange(10, 120, 5), 10); w = R.randrange(3); q = p + s
    if p == 0 and w != 2: return None
    if w == 0: return an(R, f"The pressure potential of a plant cell is {n_(p)} bar, and its solute potential is ${n_(s)}$ bar. What is its water potential?", q, [p - s, -q, s], f"${PSI} = {PSI}_P + {PSI}_S = {n_(p)} + ({n_(s)}) = {n_(q)}$.", " bar")
    if w == 1: return an(R, f"The water potential of a plant cell is ${n_(q)}$ bar, and its solute potential is ${n_(s)}$ bar. What is its pressure potential?", p, [q + s, -p, -s], f"${PSI}_P = {PSI} - {PSI}_S = {n_(q)} - ({n_(s)}) = {n_(p)}$.", " bar")
    return an(R, f"A plant cell with a solute potential of ${n_(s)}$ bar lies in pure water in an open dish until nothing changes any more. What is its pressure potential now?", -s, [0, s, -s / 2], f"The water potential of pure water in an open dish is 0. At equilibrium ${PSI}_P + {PSI}_S = 0$. We do not count the small dilution of the cell sap.", " bar")
@tpl("l24_dir", 2)
def _(R):
    a, b = [(F(R.randrange(0, 80, 5), 10), F(-R.randrange(20, 120, 5), 10)) for _ in "ab"]; x, y = sum(a), sum(b)
    if abs(x - y) < 1 or (a[1] < b[1]) == (x < y) and R.random() < .6: return None
    r = f"From cell {'1' if x > y else '2'} to cell {'2' if x > y else '1'}"; o = f"From cell {'2' if x > y else '1'} to cell {'1' if x > y else '2'}"
    return mc(f"Two plant cells lie side by side.\n\n| cell | pressure potential, bar | solute potential, bar |\n|---|---|---|\n| 1 | {n_(a[0])} | ${n_(a[1])}$ |\n| 2 | {n_(b[0])} | ${n_(b[1])}$ |\n\nWhere does the water move?", r, [o, "There is no net movement", "Out of both cells into each other's walls only"], f"${PSI}_1 = {n_(x)}$ bar and ${PSI}_2 = {n_(y)}$ bar. Water moves from the higher water potential to the lower one.")
@tpl("l24_core", 3)
def _(R):
    c0 = F(R.choice([15, 20, 25, 30, 35, 45, 50, 55]), 100); k = R.choice([40, 50, 60, 80]); cs = [F(x, 10) for x in (0, 2, 4, 6, 8)]; v = [k * (c0 - c) for c in cs]; f = R.choice(["potato", "carrot", "apple", "sweet potato", "turnip"]); w = R.randrange(3)
    if c0 in cs: return None
    t = f"Equal pieces of {f} lay in solutions of sucrose for a day.\n\n| concentration, M | " + " | ".join(n_(c) for c in cs) + " |\n|" + "---|" * 6 + "\n| change of mass, % | " + " | ".join(f"${'+' if x > 0 else ''}{n_(x)}$" for x in v) + " |\n\n"
    if w == 0: return an(R, t + f"The points lie on a straight line. At which concentration is there no net movement of water?", c0, [c0 + F(1, 10), c0 - F(1, 10), F(8, 10)], f"The change of mass is 0 at {n_(c0)} M. Each 0.2 M changes the mass by ${n_(F(k, 5))}\\%$.", " M")
    c = R.choice(cs); g = c < c0
    if w == 1: return mc(t + f"What is true about the {n_(c)} M solution?", f"Its water potential is {'higher' if g else 'lower'} than that of the cells", [f"Its water potential is {'lower' if g else 'higher'} than that of the cells", "Its water potential is equal to that of the cells", "Its water potential cannot be compared with that of the cells"], f"The pieces {'gained' if g else 'lost'} mass, so water moved {'into' if g else 'out of'} the cells.")
    d = r1(-c0 * RT(R.choice([27]))); return an(R, t + f"The temperature is 27 °C, and the points lie on a straight line. What is the water potential of the {f} cells? Use ${PSI}_S = -iCRT$ with $i = 1$ and $R = 0.0831$ L·bar/(mol·K).", d, [-d, r1(-F(8, 10) * RT(27)), r1(d / 2)], f"Nothing changes at {n_(c0)} M, so the cells have the same water potential as this solution: $-1 \\cdot {n_(c0)} \\cdot 0.0831 \\cdot 300 \\approx {n_(d)}$ bar.", " bar")
deck1("l24_deck", 2, """
A red blood cell is put into distilled water. What happens? | Water enters, and the cell bursts | Water leaves, and the cell shrinks ;; Water enters, and the cell wall stops it ;; Nothing happens, because the cell is isotonic | It has no cell wall.
A plant cell is put into distilled water. What happens? | Water enters until the pressure of the wall stops it | Water enters until the cell bursts ;; Water leaves, and the membrane comes off the wall ;; Nothing happens | The cell becomes firm, or turgid.
A plant cell is put into a strong solution of salt. What happens? | The membrane comes away from the cell wall | The cell wall bursts ;; The cell swells and becomes firm ;; Salt breaks the wall down | It is plasmolysis: water leaves the cell.
Why does a salted cucumber give off juice? | Water leaves its cells toward the lower water potential outside | Salt is pumped into the cells with ATP ;; Water leaves its cells toward the higher water potential outside ;; The cells burst because they take in water | Salt outside lowers the water potential.
A single-celled pond animal has a vacuole that pumps water out. What happens if the animal is moved to slightly salty water? | The vacuole works more slowly | The vacuole works faster ;; The animal bursts at once ;; The vacuole fills with salt crystals | Less water enters by osmosis.
Why do plants wilt when the soil is too salty? | The water potential of the soil is lower than that of the roots | The water potential of the soil is higher than that of the roots ;; Salt closes the xylem like a cork ;; Roots pump water out with ATP | Water does not enter the roots or even leaves them.
What keeps the leaves of a well-watered plant without wood upright? | The pressure of the cell contents against the walls | The weight of the chloroplasts ;; The salt crystals in the walls ;; The absence of water in the vacuoles | It is turgor pressure.
Which solution has the lowest water potential in an open beaker? | 0.5 M NaCl | Distilled water ;; 0.5 M sucrose ;; 0.1 M NaCl | NaCl gives two particles for each unit, so there are the most particles.
How do guard cells open a stoma? | They take in potassium ions, water follows, and they swell | They lose potassium ions, water follows, and they shrink ;; They pump water in directly with ATP ;; They dissolve their cell walls | Swollen guard cells bend away from each other.
Why is a patient given 0.9% salt solution and not pure water through a vein? | It is isotonic to blood cells | It is hypotonic to blood cells ;; It contains sugar for the brain ;; Pure water cannot cross membranes | Pure water would make the blood cells swell and burst.
A cell in an isotonic solution does not change its volume. What is true about the water? | It crosses the membrane equally fast in both directions | It does not cross the membrane ;; It only enters the cell ;; It only leaves the cell | There is movement but no net movement.
""")
facts1("l24_fact", 1, "osmosis and water potential", """
+ Water moves from a higher to a lower water potential.
+ Dissolved substances lower the water potential.
+ The water potential of pure water in an open dish is zero.
+ In a hypertonic solution an animal cell shrinks.
+ A cell wall lets a plant cell build up pressure.
+ Osmosis does not need ATP.
+ The solute potential of a solution is never positive.
- Adding sugar to water raises its water potential.
- Water moves from a lower to a higher water potential.
- A plant cell bursts in pure water.
- In a hypotonic solution an animal cell shrinks.
- Osmosis is active transport of water.
- The water potential of pure water in an open dish is 1 bar.
- A solution of salt has a greater solute potential than pure water.
""")
labs1("l24_lab", 2, """
Equal pieces of potato lay in 0, 0.2, 0.4, and 0.6 M sucrose for a day, and their mass was measured before and after. | the concentration of sucrose | the change in mass of the pieces | the temperature ;; the size of the pieces | the pieces in water without sucrose | the pieces in 0.2 M sucrose ;; the pieces in 0.4 M sucrose ;; the pieces in 0.6 M sucrose
Eggs without shells lay in water, syrup, salt solution, and 0.9% salt, and the change of their mass was measured. The contents of an egg have about the same water potential as 0.9% salt. | the kind of solution | the change in mass of the egg | the time in the solution ;; the temperature | the egg in 0.9% salt | the egg in water ;; the egg in syrup ;; the egg in the strong salt solution
""")
# ================= 2.5 compartments =================
@tpl("l25_ph", 2)
def _(R):
    o, a, c = R.choice([("a lysosome", 5, 7), ("the space inside the thylakoids of a chloroplast", 5, 8), ("the space between the membranes of a mitochondrion", 7, 8), ("the vacuole of a lemon cell", 2, 7), ("the vacuole of a plant cell", 5, 7), ("a food vacuole", 4, 7), ("a vesicle of a stomach cell", 3, 7)]); d = c - a; b = {"a lysosome": "the cytosol", "the space inside the thylakoids of a chloroplast": "the stroma around them", "the space between the membranes of a mitochondrion": "the matrix"}.get(o, "the cytosol"); w = R.randrange(3)
    if w == 0: return mc(f"The pH in {o} is {a}, and in {b} it is {c}. How do the concentrations of H⁺ compare?", f"In {o} it is {fall_(d)}", [f"In {o} it is {fall_(d, 'smaller')}", f"In {o} it is {fall_(d + 1)}", f"In {o} it is ${d if d > 1 else 2}$ times greater"], f"Each unit of pH is a factor of 10: $10^{{{d}}}$.")
    if w == 1: return mc(f"The pH in {o} is {a}, and in {b} it is {c}. How does the membrane keep this difference?", "Proteins in it pump H⁺ with the use of energy", ["H⁺ crosses it freely in both directions", "It lets water through but not oxygen", "It breaks H⁺ down into electrons"], "H⁺ is moved against its gradient, and this needs energy.")
    return mc(f"The pH in {o} is {a}, and in {b} it is {c}. The membrane suddenly becomes leaky for H⁺. What happens?", f"H⁺ flows out into {b}, and the difference in pH disappears", [f"H⁺ flows in from {b}, and the difference in pH grows", "Nothing, because H⁺ is not charged", "The pH becomes 14 on both sides"], "Substances move down their gradient as soon as they can cross.")
sets1("l25_why", 2, """
the folded inner membrane of a mitochondrion : gives a large surface for the electron transport chain ; lets H⁺ collect in the space between two membranes ; holds ATP synthase
the membrane of a lysosome : keeps digestive enzymes away from the rest of the cell ; holds the pH inside near 5 ; can join a vesicle with food
the envelope of the nucleus : separates transcription from translation ; lets finished messenger RNA out through pores ; keeps the chromosomes apart from the cytosol
the thylakoid membrane of a chloroplast : holds chlorophyll ; gives a large surface for catching light ; surrounds the space into which H⁺ is pumped in the light
""", "What does this structure do: {}?", "What does this structure **not** do: {}?", "Which structure does this: {}?")
deck1("l25_deck", 2, """
Which observation supports the idea that mitochondria were once free-living bacteria? | They have their own circular DNA | They have a nucleus ;; They contain cellulose ;; They cannot be seen in a light microscope | They also have their own ribosomes and double membranes, and they divide by themselves.
The ribosomes of chloroplasts are more like those of bacteria than those of the cytosol. What does this support? | Chloroplasts come from photosynthetic bacteria that lived inside other cells | Chloroplasts are made by the Golgi apparatus ;; Bacteria come from plants ;; Plants have no ribosomes of their own | It is the endosymbiotic theory.
Why does the membrane of a chloroplast have two layers of membrane? | The inner one came from a bacterium and the outer one from the cell that swallowed it | One layer is for water and the other for light ;; The two membranes were left after two divisions ;; Every organelle has two membranes | This is how the endosymbiotic theory explains it.
An antibiotic stops the ribosomes of bacteria. Which human organelle may it harm? | Mitochondria | Lysosomes ;; Golgi apparatus ;; Smooth ER | Their ribosomes are like those of bacteria.
What is the main advantage of organelles with membranes? | Reactions that need different conditions can go on in one cell at once | The cell needs no energy ;; The cell can live without DNA ;; All the reactions take place in the same conditions | Each compartment has its own pH, enzymes, and concentrations.
How do bacteria carry out cellular respiration without mitochondria? | On their cell membrane | In their nucleus ;; In their lysosomes ;; They cannot carry it out | Their electron transport chain lies in the cell membrane.
A lysosome bursts in the cytosol, where the pH is 7.2. Why is there usually little damage? | Its enzymes work poorly at this pH | Its enzymes cannot digest proteins ;; The cytosol has no proteins ;; Its enzymes turn into sugars | They need a pH of about 5.
Mitochondria of a trained muscle have more folds of the inner membrane. What does this give? | More ATP per minute | More DNA per cell ;; A lower use of oxygen ;; Faster digestion of proteins | More surface holds more electron carriers and more ATP synthase.
What happens first if the inner membrane of a mitochondrion lets H⁺ through freely? | The gradient disappears, and less ATP is made | Oxygen cannot enter the cell ;; Glucose cannot enter the cell ;; The DNA of the nucleus is destroyed | ATP synthase is driven by the flow of H⁺ from a higher concentration.
In eukaryotes a messenger RNA is processed before it is translated. Which feature makes this possible? | The nucleus separates transcription from translation | Ribosomes lie inside the nucleus ;; DNA lies in the cytosol ;; Messenger RNA never leaves the nucleus | In bacteria ribosomes begin to work on an RNA that is still being made.
Peroxisomes break down poisonous hydrogen peroxide. Why is it useful to do so in a separate organelle? | The poison is formed and destroyed without touching the rest of the cell | The poison gives energy to the cell ;; The enzyme works only in a vacuum ;; The cell can then store the poison | It is an example of compartmentalization.
""")
facts1("l25_fact", 1, "compartments of the cell", """
+ Membranes of organelles let different conditions exist in one cell.
+ Folds of a membrane give more surface for reactions.
+ Mitochondria and chloroplasts divide independently of the cell.
+ Mitochondria have their own ribosomes.
+ Bacteria lack membrane-bound organelles.
+ The space inside a thylakoid becomes acidic in the light.
+ Vesicles carry substances from one organelle to another.
- Mitochondria are made by the Golgi apparatus.
- All enzymes of a cell work in the same compartment.
- Chloroplasts have linear chromosomes like those of the nucleus.
- The pH inside a lysosome is higher than in the cytosol.
- Bacteria carry out respiration in mitochondria.
- The endosymbiotic theory says that the nucleus was once a mitochondrion.
- Folds of the inner membrane lower the amount of ATP a mitochondrion can make.
""")
@tpl("l25_fold", 2)
def _(R):
    a, k, e = R.choice([2, 3, 4, 5, 6]), R.choice([3, 4, 5, 6, 8]), R.choice([500, 1000, 2000, 3000, 4000]); w = R.randrange(2); S = a * k
    if w == 0: return whole(R, f"The outer membrane of a mitochondrion has an area of {a} µm². The folds make the inner membrane {k} times larger. There are {e} molecules of ATP synthase on each µm² of the inner membrane. How many are there in all?", S * e, [a * e, k * e, (S + a) * e], f"${a} \\cdot {k} \\cdot {e} = {S * e}$.")
    return whole(R, f"The inner membrane of a mitochondrion has {S * e} molecules of ATP synthase, {e} on each µm². The outer membrane has an area of {a} µm². How many times is the inner membrane larger than the outer one?", k, [S, k + 1, a], f"The inner membrane has an area of $\\frac{{{S * e}}}{{{e}}} = {S}$ µm², and $\\frac{{{S}}}{{{a}}} = {k}$.") if a != k else None
errb1("l25_err", 2, """
Scientists measured the area of the inner membrane of mitochondria in muscles of four groups of mice. | area of the inner membrane | µm² | no training ;; slow walking ;; daily running+ ;; standing | 10, 28
The activity of an enzyme from lysosomes was measured in four solutions. | activity | units/min | pH 7.2, as in the cytosol ;; pH 6.8 ;; pH 7.6 ;; pH 5.0+ | 5, 95
""")
pct1("l25_pct", 1, """
The number of mitochondria in a muscle cell was {a} before a month of training and {b} after it. | number of mitochondria | +200, 300, 400, 500, 600, 800
A leaf had {a} units of thylakoid membrane. After a month in the shade it had {b} units. | area of the thylakoid membrane | +100, 200, 300, 400, 500
""")
