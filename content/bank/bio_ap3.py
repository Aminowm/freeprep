"""AP Biology, part 3: units 5-6 (heredity, genes). English only."""
from .core import *
from .phys import n_, ok, an, ratio
from .bio_ap import *
from .bio_ap2 import ORGN
art = lambda o: ("an " if o[0] in "aeiou" else "a ") + o
pc = lambda v: n_(F(v) * 100) + "%"
# ================= 5.1 meiosis =================
sets1("l51_when", 1, """
meiosis I : homologous chromosomes pair up ; homologous chromosomes exchange parts ; homologous chromosomes go to opposite poles
meiosis II : sister chromatids separate ; two haploid cells become four ; chromosomes of haploid cells line up one by one
fertilization : two haploid nuclei join ; the diploid number is restored ; genes of two parents come together in one cell
""", "What takes place in {}?", "What does **not** take place in {}?", None)
deck1("l51_deck", 2, """
Why must the number of chromosomes be halved before fertilization? | Otherwise it would double in each generation | Otherwise the egg cell would have no DNA ;; Otherwise the child would be identical to its mother ;; Otherwise the cells would not grow | Two haploid cells give one diploid cell.
Which event puts genes of a person's mother and father on one and the same chromosome? | Crossing over | Independent assortment ;; Fertilization ;; The copying of DNA | Homologous chromosomes exchange parts in prophase I.
Homologous chromosomes line up in metaphase I with either side toward either pole. What does this give? | Different combinations of whole chromosomes in gametes | New alleles of genes ;; Gametes with two full sets of chromosomes ;; The same combination in every gamete | This is independent assortment.
How do homologous chromosomes differ from sister chromatids? | They may carry different alleles of the same genes | They are exact copies of each other ;; They carry different genes ;; They are found only in haploid cells | One comes from the mother and the other from the father.
Why are the children of one couple so different from each other? | Meiosis and random fertilization mix the genes in a new way each time | The body cells of the parents change their genes with age ;; Each child gets all the genes of only one parent ;; The DNA of the parents is not copied before meiosis | Crossing over adds even more combinations.
What is the same in mitosis and meiosis II? | Sister chromatids separate | Homologous chromosomes pair up ;; The number of chromosomes is halved ;; Crossing over takes place | The difference is that meiosis II begins with haploid cells.
A cell after meiosis I has one chromosome of each pair, and each chromosome has two chromatids. What is this cell? | Haploid | Diploid ;; Triploid ;; Identical to the first cell | The set is single, though the DNA is already copied.
Two genes lie on different chromosomes. How are their alleles passed on? | Independently of each other | Always together ;; Only to the daughters ;; Only through the mother | This follows from the arrangement of chromosomes in metaphase I.
Aphids reproduce without fertilization in summer and with it in autumn. What is the use of the second way? | The offspring differ, and some may survive new conditions | The offspring are all identical to the mother ;; The offspring appear faster ;; The offspring need no food | Variety is useful when conditions change.
Meiosis is found in plants, fungi, and animals. What does this support? | They have a common ancestor that reproduced sexually | They got this process by chance many times ;; They all have the same number of chromosomes ;; They all reproduce only sexually | Shared basic processes are evidence of common ancestry.
In which organ of a human does meiosis take place? | In the ovaries and testes | In the liver ;; In the bone marrow ;; In the skin | There sex cells are formed.
""")
facts1("l51_fact", 1, "meiosis", """
+ Meiosis includes two divisions after one copying of DNA.
+ Crossing over takes place between homologous chromosomes.
+ Meiosis gives haploid cells.
+ Homologous chromosomes separate in the first division.
+ The four cells after meiosis usually differ from each other.
+ A zygote is diploid because it comes from two haploid cells.
+ Independent assortment gives variety without any mutation.
- DNA is copied again between the two divisions of meiosis.
- Meiosis gives two identical cells.
- Sister chromatids separate in the first division of meiosis.
- Crossing over takes place between sister chromatids in metaphase II.
- Body cells are replaced by meiosis.
- Each gamete gets both chromosomes of every pair.
- Meiosis doubles the number of chromosomes.
""")
@tpl("l51_combo", 2)
def _(R):
    n = R.choice([2, 3, 4, 5, 6, 7, 8, 9, 10]); w = R.randrange(3)
    if w == 0: return whole(R, f"An organism has {2 * n} chromosomes in its body cells. In how many ways can the chromosomes of its mother and father be combined in a gamete? Do not count crossing over.", 2 ** n, [2 * n, 4 ** n if n < 6 else 2 ** (n + 1), n ** 2, 2 ** (n - 1)], f"{2 * n} chromosomes are {n} pairs, and each pair gives 2 choices: $2^{{{n}}} = {2 ** n}$.")
    if w == 1: return whole(R, f"The gametes of an animal can have {2 ** n} different combinations of chromosomes without crossing over. How many chromosomes are there in its body cells?", 2 * n, [n, 2 ** n, 4 * n, n + 1], f"${2 ** n} = 2^{{{n}}}$, so there are {n} pairs, or {2 * n} chromosomes.")
    return whole(R, f"Both parents have {2 * n} chromosomes in their body cells. How many combinations of chromosomes are possible in their children? Do not count crossing over.", 4 ** n, [2 ** n, 4 * n, 2 ** (n + 1), 4 ** (n - 1)], f"Each parent gives one of $2^{{{n}}} = {2 ** n}$ combinations: ${2 ** n} \\cdot {2 ** n} = {4 ** n}$.") if n < 7 else None
@tpl("l51_num", 2)
def _(R):
    o, n = R.choice(ORGN); a = art(o); h = n // 2; q = [("How many chromosomes are there in its gametes?", h, "a gamete has one chromosome of each pair"), ("How many pairs of homologous chromosomes form in prophase I?", h, "each chromosome finds its partner"), ("How many chromatids are there in a cell in metaphase I?", 2 * n, "the DNA has been copied, and each chromosome has two chromatids"), ("How many chromosomes are there in one cell right after meiosis I?", h, "the homologous chromosomes have gone to different cells"), ("How many DNA molecules are there in the nucleus of one cell right after meiosis I?", n, "the cell has half of the chromosomes, but each still has two chromatids"), ("How many DNA molecules are there in the nucleus of one cell after meiosis II?", h, "the chromatids have separated"), ("How many chromosomes does a cell in metaphase II have?", h, "cells in meiosis II are haploid")]
    s, v, e = R.choice(q); return whole(R, f"The body cells of {a} have {n} chromosomes. " + s, v, [h, n, 2 * n, 4 * n, n // 4], f"The number is {v}, because {e}.")
@tpl("l51_nond", 3)
def _(R):
    o, n = R.choice(ORGN); h = n // 2; w = R.randrange(3); I = R.random() < .5; ord_ = "first" if I else "second"; r = f"{h + 1}, {h + 1}, {h - 1}, {h - 1}" if I else f"{h}, {h}, {h + 1}, {h - 1}"
    if w < 2: return mc(f"The body cells of {art(o)} have {n} chromosomes. In one cell one pair of {'homologous chromosomes' if I else 'sister chromatids'} did not separate in the {ord_} division of meiosis" + ("" if I else ", and everything else was normal") + ". How many chromosomes do the four gametes have?", r, [f"{h}, {h}, {h + 1}, {h - 1}" if I else f"{h + 1}, {h + 1}, {h - 1}, {h - 1}", f"{h}, {h}, {h}, {h}", f"{n}, {n}, 0, 0", f"{h + 1}, {h + 1}, {h + 1}, {h + 1}"], "Both cells of the second division are wrong, one with an extra chromosome and one without it." if I else "Only one of the two cells divides wrongly, and the other one gives two normal gametes.")
    d = R.choice([1, -1]); return whole(R, f"The body cells of {art(o)} have {n} chromosomes. A gamete with {'an extra' if d > 0 else 'one missing'} chromosome joins a normal one. How many chromosomes does the zygote have?", n + d, [n - d, n, h + d, 2 * n + d], f"${h + d} + {h} = {n + d}$. It is {'trisomy' if d > 0 else 'monosomy'}.")
@tpl("l51_cross", 2)
def _(R):
    x = R.randrange(4, 98, 2); w = R.randrange(2); a, b = R.sample(list("ABDEFGHKMR"), 2)
    if w: return an(R, f"Genes {a} and {b} lie on one chromosome. In {x}% of the cells that enter meiosis there is one crossing over between them, and in the others none. What percent of the gametes carry a new combination of alleles?", F(x, 2), [x, 2 * x if x < 50 else F(x, 4), 100 - x, F(100 - x, 2)], "One crossing over touches only two of the four chromatids, so half of the gametes of such a cell are new combinations.", "%")
    return an(R, f"Genes {a} and {b} lie on one chromosome. {n_(F(x, 2))}% of the gametes carry a new combination of alleles. In what percent of the cells was there one crossing over between the genes? No cell had more than one.", x, [F(x, 2), F(x, 4), 100 - x, 50 - F(x, 2)], f"Each such cell gives half new and half old combinations: $2 \\cdot {n_(F(x, 2))}\\% = {x}\\%$.", "%")
errb1("l51_err", 2, """
A fungus was kept at different temperatures during meiosis, and the share of spores with a new combination of alleles was counted. | share of new combinations | % | 20 °C ;; 23 °C ;; 26 °C ;; 30 °C | 10, 29
""")
labs1("l51_lab", 2, """
Flies developed at 18, 22, 25, and 30 °C. Flies are usually kept at 25 °C. The share of offspring with a new combination of two linked genes was counted. | the temperature during development | the share of offspring with a new combination | the strain of flies ;; the kind of food | the flies kept at 25 °C | the flies kept at 18 °C ;; the flies kept at 22 °C ;; the flies kept at 30 °C
""")
# ================= 5.2 Mendelian =================
deck1("l52_deck", 2, """
How can one find out if a plant with a dominant trait is AA or Aa? | Cross it with a plant aa | Cross it with a plant AA ;; Look at its color once more ;; Grow it in the dark | It is a test cross. If any of the offspring is aa, the plant is Aa.
Two healthy parents have a daughter with a rare disorder. Which inheritance fits? | Autosomal recessive | Autosomal dominant ;; X-linked dominant ;; Mitochondrial from a healthy mother | Both parents carry the allele. With an X-linked recessive allele the father would be ill too.
A disorder appears in every generation, and each ill child has an ill parent. Sons and daughters are ill equally often, and ill fathers have ill sons. Which inheritance fits? | Autosomal dominant | X-linked recessive ;; X-linked dominant ;; Mitochondrial | A father passes his X chromosome only to daughters, so the gene is not X-linked.
Two parents who are both ill have a healthy child. What is true about the allele of the disorder, if it lies on an autosome? | It is dominant | It is recessive ;; It lies in the mitochondria ;; It appeared in both parents as a new mutation | Both parents are Aa, and the child is aa.
What does Mendel's law of segregation say? | The two alleles of a gene go to different gametes | Alleles of different genes always stay together ;; Each gamete gets two alleles of each gene ;; Dominant alleles push out recessive ones | It happens when homologous chromosomes separate.
Which genes follow the law of independent assortment? | Genes on different chromosomes | Genes close together on one chromosome ;; Genes of mitochondria ;; All genes without exception | Linked genes tend to be passed on together.
A test cross of a plant with a dominant trait gives 52 plants with the dominant and 48 with the recessive trait. What is its genotype? | Heterozygous | Homozygous dominant ;; Homozygous recessive ;; It cannot be found | The ratio is close to 1 : 1.
What does it mean if the value of chi-square is greater than the critical value? | The data do not fit the hypothesis, and it is rejected | The data fit the hypothesis perfectly ;; The experiment was carried out wrongly ;; The hypothesis has been proven | Such a difference is unlikely to come from chance alone.
Why does a recessive disorder appear more often in children of close relatives? | Both parents may have the same rare allele from a common ancestor | Relatives have more mutations than other people ;; Recessive alleles become dominant in them ;; Relatives have fewer chromosomes | The child can get two copies.
Polydactyly is caused by a dominant allele, but a parent of an ill child has five fingers on each hand, though they carry the allele. What is this called? | Incomplete penetrance | Independent assortment ;; Complete dominance ;; Linkage | Not everyone with the genotype shows the trait.
""")
facts1("l52_fact", 1, "Mendelian inheritance", """
+ A person with a recessive trait has two recessive alleles.
+ A test cross uses a parent that is homozygous recessive.
+ Each child of two carriers has a 25% chance to have the recessive disorder.
+ The probabilities of independent events are multiplied.
+ Alleles are different versions of one gene.
+ Each gamete carries one allele of each gene.
+ Two heterozygous parents can have a child with the recessive trait.
- If two carriers have an ill child, the next three children will be healthy.
- A dominant allele is always more common than a recessive one.
- A heterozygote has two identical alleles.
- The phenotype always shows the whole genotype.
- Two parents with a recessive trait usually have children with the dominant trait.
- A test cross uses two heterozygous parents.
- The probabilities of independent events are added.
""")
GP = {("A", "A"): "AA", ("A", "a"): "Aa", ("a", "A"): "Aa", ("a", "a"): "aa"}
def gdist(p, q):
    d = {}
    for x in p:
        for y in q: k = "".join(sorted(x + y)); d[k] = d.get(k, 0) + F(1, 4)
    return d
@tpl("l52_prod", 3)
def _(R):
    n = R.choice([3, 3, 4]); ls = "ABCDE"[:n]; gs = lambda c: R.choice([c + c.lower()] * 3 + [c + c, c.lower() * 2]); P, Q_ = [gs(c) for c in ls], [gs(c) for c in ls]; w = R.randrange(2); ds = [gdist(p, q) for p, q in zip(P, Q_)]; t, v, e = [], F(1), []
    for c, d in zip(ls, ds):
        if w: g = R.choice(list(d)); x = d[g]; t.append(g)
        else: dom = R.random() < .6; x = sum(y for g, y in d.items() if (c in g) == dom); t.append(f"{c}{'' if dom else ' recessive'}"); g = ("dominant " if dom else "recessive ") + c
        v *= x; e.append(f"{x}" if x.denominator == 1 else f"\\frac{{{x.numerator}}}{{{x.denominator}}}")
    if v in (0, 1) or v.denominator < 8 or sum(len(d) > 1 for d in ds) < 2: return None
    target = "the genotype " + "".join(t) if w else "this phenotype: " + ", ".join((f"recessive for {c}" if "rec" in y else f"dominant for {c}") for c, y in zip(ls, t))
    o = {v * 2, v / 2, 1 - v, v / 3, v * 3, v * F(3, 2)} - {v}; f = lambda x: f"$\\frac{{{x.numerator}}}{{{x.denominator}}}$"; o = sorted(x for x in o if 0 < x < 1)
    return mc(f"All the genes lie on different chromosomes, and capital letters are dominant alleles. Parents with the genotypes {''.join(P)} and {''.join(Q_)} are crossed. What is the probability of a child with {target}?", f(v), [f(x) for x in R.sample(o, min(4, len(o)))], f"Find the probability for each gene and multiply: ${' \\cdot '.join(e)} = {f(v)[1:-1]}$.")
@tpl("l52_chi", 3)
def _(R):
    k = R.choice(["3 : 1", "3 : 1", "1 : 1"]); N = R.choice([80, 100, 120, 160, 200, 240, 300, 400]); d = R.randint(2, 30); E1 = N * 3 // 4 if k[0] == "3" else N // 2; E2 = N - E1; s = R.choice([1, -1]); o = [E1 + s * d, E2 - s * d]; x = F(d * d, E1) + F(d * d, E2); w = R.randrange(3)
    if o[1] <= 0 or abs(x - F(384, 100)) < F(1, 4) or x < F(1, 10) or not ok(x, 4) and w == 0 or x > 30: return None
    a, b = R.choice([("red flowers", "white flowers"), ("gray bodies", "black bodies"), ("long wings", "short wings"), ("smooth seeds", "wrinkled seeds"), ("tall stems", "short stems"), ("purple grains", "yellow grains")]); t = f"A scientist expects offspring in the ratio {k}. There are {o[0]} offspring with {a} and {o[1]} with {b}. "; calc = f"Expected: {E1} and {E2}. $\\chi^2 = \\frac{{{d}^2}}{{{E1}}} + \\frac{{{d}^2}}{{{E2}}} {'= ' + n_(x) if ok(x, 4) else chr(92) + 'approx ' + n_(F(round(x * 100), 100))}$."; rj = x > F(384, 100)
    if w == 0: return an(R, t + "What is the value of $\\chi^2$?", x, [F(d * d, E1), F(d * d, E2), F(d * d, N), F(2 * d * d, N)], calc)
    if w == 1: return mc(t + "The critical value for one degree of freedom and $p = 0.05$ is 3.84. What follows?", f"$\\chi^2$ is {'greater' if rj else 'less'} than 3.84, so the hypothesis is {'rejected' if rj else 'not rejected'}", [f"$\\chi^2$ is {'less' if rj else 'greater'} than 3.84, so the hypothesis is {'not rejected' if rj else 'rejected'}", f"$\\chi^2$ is {'greater' if rj else 'less'} than 3.84, so the hypothesis is {'not rejected' if rj else 'rejected'}", "The hypothesis is proven, because the numbers are close"], calc)
    return whole(R, t + f"How many offspring with {b} were expected?", E2, [E1, o[1], N // 3, o[0]], f"The total is {N}, and the share of {b} is {'a quarter' if k[0] == '3' else 'a half'}: {E2}.")
@tpl("l52_kids", 2)
def _(R):
    """Probabilities in a family: the product rule and 'at least one'."""
    n = R.choice([2, 3, 4]); par, p = R.choice([("Both parents are healthy carriers of a recessive disorder", F(1, 4)), ("One parent is ill with a recessive disorder, and the other is a healthy carrier", F(1, 2)), ("One parent is heterozygous for a dominant disorder, and the other is healthy", F(1, 2))]); w = R.randrange(4); f = lambda x: f"$\\frac{{{x.numerator}}}{{{x.denominator}}}$" if x.denominator > 1 else str(x)
    v, q, e = [(p ** n, f"all {n} of their children are ill", f"$({f(p)[1:-1]})^{n}$"), ((1 - p) ** n, f"all {n} of their children are healthy", f"$({f(1 - p)[1:-1]})^{n}$"), (1 - (1 - p) ** n, f"at least one of their {n} children is ill", f"$1 - ({f(1 - p)[1:-1]})^{n}$"), (p * F(1, 2), "their next child is an ill daughter", f"{f(p)[:-1]} \\cdot \\frac{{1}}{{2}}$")][w]; o = {p, 1 - p, p ** n, (1 - p) ** n, 1 - p ** n, 1 - (1 - p) ** n, p * n if p * n < 1 else p / 2} - {v}
    return mc(f"{par}. What is the probability that {q}? The gene is not on a sex chromosome.", f(v), [f(x) for x in R.sample(sorted(o), min(4, len(o)))], f"Each child is {'ill' if w != 1 else 'healthy'} with a probability of {f(p if w != 1 else 1 - p)}, and the children are independent of each other: {e} = {f(v)}.") if len(o) > 2 else None
# ================= 5.3 non-Mendelian =================
sets1("l53_type", 1, """
incomplete dominance : red and white snapdragons have pink offspring ; a horse with one cream allele has a coat of an intermediate shade ; long and round radishes have oval offspring
codominance : a person with alleles Iᴬ and Iᴮ has blood group AB ; a red cow and a white bull have a calf with red hairs and white hairs ; a hen has both black and white feathers
X-linked inheritance : an ill father never passes his disorder to his sons ; a color-blind mother has only color-blind sons ; hemophilia appears mostly in men
polygenic inheritance : height in humans changes smoothly from short to tall ; skin color depends on many genes ; kernels of wheat have many shades of red
mitochondrial inheritance : all the children of an ill mother are ill, and none of the children of an ill father ; a trait is passed on only with the egg cell ; leaves have a mitochondrial disorder only if the mother plant has it
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "Which kind of inheritance is it: {}?")
deck1("l53_deck", 2, """
Two genes give 50% new combinations in a test cross. What can be said about them? | They lie on different chromosomes or far apart on one | They lie next to each other ;; They lie in the mitochondria ;; They are alleles of one gene | 50% is the greatest possible value.
Why do men have X-linked recessive disorders more often than women? | They have only one X chromosome | They have two X chromosomes ;; Their Y chromosome carries the same alleles ;; Their cells divide more often | One recessive allele is enough.
In a cat one allele of an X-linked gene gives orange fur and the other black fur. Why are cats with both colors almost always female? | Only females have two X chromosomes | Only females have a Y chromosome ;; Males lose their fur color with age ;; The gene works only in females | In each cell one X chromosome is switched off, so patches of two colors appear.
One gene controls the making of any pigment, and another its color. A dog with two recessive alleles of the first gene is yellow whatever the second gene is. What is this called? | Epistasis | Codominance ;; Linkage ;; Polygenic inheritance | One gene hides the effect of another.
One gene changes the shape of red blood cells, and the person also has pain, weakness, and damaged organs. What is this called? | Pleiotropy | Epistasis ;; Polygenic inheritance ;; Codominance | One gene affects many traits.
A woman with a mitochondrial disorder has three children with a healthy man. Which of them get her mitochondria? | All three | Only the daughters ;; Only the sons ;; Half of them on average | Mitochondria come from the egg cell.
Genes A and B are 5 map units apart, and B and C are 20 map units apart. Between which pair is crossing over the rarest? | A and B | B and C ;; A and C ;; It is equally frequent | The closer the genes, the less often a crossing over falls between them.
Two parents with blood groups A and B have a child with blood group O. What are the genotypes of the parents? | Iᴬi and Iᴮi | IᴬIᴬ and IᴮIᴮ ;; Iᴬi and IᴮIᴮ ;; IᴬIᴮ and ii | The child got i from each of them.
In a cross of two dihybrids the ratio is 9 : 7 and not 9 : 3 : 3 : 1. What does it mean? | Both dominant alleles are needed for the trait | The genes are linked completely ;; The trait is X-linked ;; One of the parents was haploid | The three other groups look the same: $3 + 3 + 1 = 7$.
A cross of AaBb with aabb gave 45% AaBb, 45% aabb, 5% Aabb, and 5% aaBb. What does this show? | The genes are linked, and A came together with B | The genes are on different chromosomes ;; The genes are linked, and A came together with b ;; The genes are not passed on at all | The frequent groups are the parental combinations.
""")
facts1("l53_fact", 1, "inheritance that does not follow simple Mendelian ratios", """
+ Genes that are close together on a chromosome are usually passed on together.
+ One map unit is 1% of new combinations.
+ A father passes his X chromosome to all of his daughters.
+ Mitochondrial genes come from the mother.
+ In codominance both alleles are seen in the phenotype.
+ Many genes together can control one trait.
+ A gene can have more than two alleles in a population.
- A father passes an X-linked allele to all of his sons.
- In incomplete dominance the hybrid looks exactly like one of the parents.
- New combinations of two genes can reach 100%.
- Each person can have three alleles of one gene for blood group.
- Mitochondrial disorders are passed on by fathers only.
- The farther apart two genes are, the more seldom a crossing over separates them.
- A woman cannot carry a recessive X-linked allele.
""")
@tpl("l53_link", 2)
def _(R):
    N = R.choice([200, 400, 500, 800, 1000, 1200, 2000]); r = R.choice([4, 5, 6, 8, 10, 12, 15, 16, 18, 20, 22, 24, 25, 30]); k = N * r // 100
    if N * r % 100 or k < 8: return None
    a = k // 2 + R.randint(-k // 24 - 1, k // 24 + 1); b = k - a; p = (N - k) // 2 + R.randint(-9, 9); q = N - k - p; cis = R.random() < .5; w = R.randrange(3); par, rec = (["AaBb", "aabb"], ["Aabb", "aaBb"]) if cis else (["Aabb", "aaBb"], ["AaBb", "aabb"]); d = dict(zip(par + rec, [p, q, a, b])); t = "A plant AaBb was crossed with a plant aabb.\n\n| genotype of the offspring | number |\n|---|---|\n" + "\n".join(f"| {g} | {d[g]} |" for g in ("AaBb", "Aabb", "aaBb", "aabb")) + "\n\n"
    if w < 2: return an(R, t + ("What is the distance between the genes in map units?" if w else "What percent of the offspring have a new combination of alleles?"), r, [F(100 * a, N), 100 - r, 2 * r, F(r, 2)], f"The two rare groups are the new combinations: $\\frac{{{a} + {b}}}{{{N}}} \\cdot 100\\% = {r}\\%$." + (" One percent is one map unit." if w else ""), " map units" if w else "%")
    return mc(t + "How are the alleles arranged on the chromosomes of the plant AaBb?", "A with B, and a with b" if cis else "A with b, and a with B", ["A with b, and a with B" if cis else "A with B, and a with b", "A with a, and B with b", "Each of the four alleles on its own chromosome"], f"The frequent groups, {par[0]} and {par[1]}, got the old combinations of the plant AaBb.")
@tpl("l53_map", 3)
def _(R):
    g = R.sample(list("ABCDEFGHKMR"), 3); x, y = R.sample(range(3, 24), 2); pr = [(g[0], g[1], x), (g[1], g[2], y), (g[0], g[2], x + y)]; w = R.randrange(3); s = pr[:]; R.shuffle(s); nm = lambda p: "–".join(p)
    if w < 2: return mc("The distances between three genes on one chromosome are given in map units.\n\n| genes | distance |\n|---|---|\n" + "\n".join(f"| {a} and {b} | {d} |" for a, b, d in s) + "\n\nWhat is the order of the genes?", nm(min(g, g[::-1])), [nm(min(z, z[::-1])) for z in ([g[1], g[0], g[2]], [g[0], g[2], g[1]])] + ["It cannot be found from these numbers"], f"The greatest distance is between the outer genes, {g[0]} and {g[2]}: ${x} + {y} = {x + y}$.")
    return mc(f"Genes {g[0]} and {g[1]} are {x} map units apart, and genes {g[1]} and {g[2]} are {y} map units apart. Gene {g[1]} lies between the other two. What percent of new combinations of {g[0]} and {g[2]} is expected? Do not count double crossing over.", f"{x + y}%", [f"{abs(x - y)}%", f"{max(x, y)}%", f"{F(x + y, 2) if (x + y) % 2 == 0 else (x + y) * 2}%"], f"The distances are added: ${x} + {y} = {x + y}$ map units.")
EPI = [("9 : 3 : 4", (9, 3, 4), ("black", "brown", "yellow"), "Two recessive alleles of one gene hide the effect of the other gene", "mice"), ("9 : 7", (9, 7), ("purple", "white"), "The color needs at least one dominant allele of **each** gene", "sweet peas"), ("12 : 3 : 1", (12, 3, 1), ("white", "yellow", "green"), "One dominant allele of one gene hides the effect of the other gene", "squashes"), ("15 : 1", (15, 1), ("red", "white"), "One dominant allele of **either** gene is enough for the color", "wheat")]
@tpl("l53_epi", 3)
def _(R):
    i = R.randrange(4); r, t, c, e, o = EPI[i]; k = R.choice([5, 6, 8, 10, 12, 15, 20, 25, 30]); w = R.randrange(3); N = 16 * k
    if w == 0: j = R.randrange(len(t)); return whole(R, f"Two genes on different chromosomes control color in {o}. A cross of AaBb with AaBb gives {', '.join(c)} offspring in the ratio {r}. How many of {N} offspring are expected to be {c[j]}?", t[j] * k, [x * k for x in (9, 3, 1, 7, 4, 12) if x != t[j]][:4], f"There are 16 parts, and $\\frac{{{N}}}{{16}} = {k}$: ${t[j]} \\cdot {k} = {t[j] * k}$.")
    v = [max(1, x * k + R.randint(-k // 3, k // 3)) for x in t]; return mc(f"A cross of AaBb with AaBb in {o} gave these offspring: " + ", ".join(f"{b} {a}" for a, b in zip(c, v)) + ". The genes lie on different chromosomes. " + ("Which explanation fits?" if w == 1 else "Which ratio is this the closest to?"), e if w == 1 else r, [x[3] if w == 1 else x[0] for q, x in enumerate(EPI) if q != i], f"One part is about {k}, so the ratio is close to {r}. {e}.")
# ================= 5.4 chromosomes =================
terms1("l54_kary", 1, """
47 chromosomes, three copies of chromosome 21 = Down syndrome
45 chromosomes, a single X and no Y = Turner syndrome
47 chromosomes, XXY = Klinefelter syndrome
69 chromosomes = a triploid cell
46 chromosomes, XX = a usual female karyotype
46 chromosomes, XY = a usual male karyotype
23 chromosomes, with a Y = a normal sperm
24 chromosomes, two copies of chromosome 21 = a gamete after nondisjunction
""", "Which karyotype belongs to this: {}?", "What does this karyotype belong to: {}?")
@tpl("l54_str", 2)
def _(R):
    s = list("ABCDEFGH"); i = R.randrange(0, 5); k = R.choice([2, 3]); seg = s[i:i + k]; w = R.randrange(4); j = lambda x: "–".join(x); nm = ["Deletion", "Duplication", "Inversion", "Translocation"]
    r = [s[:i] + s[i + k:], s[:i + k] + seg + s[i + k:], s[:i] + seg[::-1] + s[i + k:], s[:i] + list("STUV")[:k] + s[i + k:]][w]; return mc(f"A chromosome carries the genes {j(s)}. After a mutation it carries {j(r)}. " + ("Genes S, T, U, and V belong to another chromosome. " if w == 3 else "") + "Which change took place?", nm[w], [x for q, x in enumerate(nm) if q != w], ["The part " + j(seg) + " is lost.", "The part " + j(seg) + " appears twice.", "The part " + j(seg) + " is turned around.", "The part " + j(seg) + " was replaced by a part of another chromosome."][w])
@tpl("l54_num", 2)
def _(R):
    o, n = R.choice(ORGN); h = n // 2; q = [("trisomy of one chromosome", n + 1), ("monosomy of one chromosome", n - 1), ("three full sets of chromosomes", 3 * h), ("four full sets of chromosomes", 2 * n)]; i = R.randrange(4); w = R.randrange(2)
    if w: return whole(R, f"The body cells of {art(o)} normally have {n} chromosomes. How many chromosomes does a cell with {q[i][0]} have?", q[i][1], [x for _, x in q if x != q[i][1]] + [h + 1], [f"One chromosome has an extra copy: ${n} + 1$.", f"One chromosome has only one copy: ${n} - 1$.", f"One set is {h}: $3 \\cdot {h} = {3 * h}$.", f"One set is {h}: $4 \\cdot {h} = {2 * n}$."][i])
    return mc(f"The body cells of {art(o)} normally have {n} chromosomes. A cell with {q[i][1]} chromosomes is found. What is it most likely to have?", up(q[i][0]), [up(x) for k, (x, _) in enumerate(q) if k != i], f"The usual number is {n}, and one set is {h}.")
deck1("l54_deck", 2, """
What most often causes an extra chromosome 21 in a child? | Chromosomes that did not separate in meiosis of a parent | A mistake of one nucleotide in the egg cell ;; Too many divisions of the zygote ;; A virus that brings a chromosome | It is nondisjunction, and it becomes more frequent with the age of the mother.
The fur of a Himalayan rabbit is dark only on the cool parts of its body. An ice pack is put on its shaved back. What color will the new fur be? | Dark, because the enzyme for the pigment works in the cold | White, because the genes of the back are different ;; White, because the cold destroys the gene ;; Dark, because the cold changes the DNA | The same genotype gives a different phenotype in another environment.
The flowers of one hydrangea bush are blue in acidic soil and pink in basic soil. What does this show? | The environment can change the phenotype | The soil changes the genes of the plant ;; The bush consists of two species ;; The color is not connected with any genes | The genotype of the cuttings is the same.
A trait is caused by a gene on the Y chromosome. Who gets it from a father with the trait? | All of his sons | All of his daughters ;; Half of his sons ;; Half of all his children | Each son gets the Y chromosome of his father.
Identical twins raised apart differ in height by several centimeters. What is the most likely reason? | Different food and conditions in childhood | Different sets of genes ;; Different numbers of chromosomes ;; Different sex chromosomes | Their genotypes are the same.
Why does a whole extra chromosome 1 never occur in newborns, though an extra 21 does? | Chromosome 1 has so many genes that the embryo dies early | Chromosome 1 never takes part in meiosis ;; Chromosome 21 has no genes ;; Chromosome 1 is found only in men | The more genes have a wrong number of copies, the greater the harm.
A translocation moves a gene for growth next to a very active promoter. What may happen? | The gene works too much, and the cells divide without control | The gene disappears from the cell ;; The cell becomes haploid ;; The promoter turns into a ribosome | This is how one kind of leukemia begins.
Many crop plants, such as bread wheat, have six sets of chromosomes. What is this called? | Polyploidy | Monosomy ;; Inversion ;; Aneuploidy | Polyploid plants are often larger.
Genes are located on chromosomes. Which observation of Morgan supported this idea? | White eyes in flies appeared together with the X chromosome | All flies had red eyes ;; Flies had no chromosomes ;; White eyes were found only in old flies | The trait followed the sex chromosome from parents to offspring.
A woman is a carrier of an X-linked disorder, and some of her cells show it while others do not. Why? | In each cell one of the two X chromosomes is switched off | She has lost one X chromosome in all cells ;; Half of her cells are haploid ;; Her cells have a Y chromosome | Which one is switched off is a matter of chance.
In a plant all seedlings of one generation grown in the dark are white, and those in the light are green. Their genes are the same. What is needed for the green color? | Both the genes and light | Only light ;; Only the genes ;; Neither genes nor light | The phenotype comes from the genotype and the environment together.
""")
facts1("l54_fact", 1, "chromosomes, genes, and the environment", """
+ Genes are located on chromosomes.
+ Nondisjunction can take place in meiosis I or in meiosis II.
+ A person with Turner syndrome has one sex chromosome.
+ The same genotype can give different phenotypes in different conditions.
+ Inversion changes the order of genes on a chromosome.
+ Polyploid plants can be healthy and fertile.
+ A karyotype shows the number and shape of chromosomes.
- Down syndrome is caused by a missing chromosome 21.
- The environment never affects a phenotype.
- A karyotype shows every mutation of a single nucleotide.
- Nondisjunction takes place only in men.
- A deletion adds genes to a chromosome.
- A person with the karyotype XXY has two Y chromosomes.
- All living things have 46 chromosomes.
""")
@tpl("l54_sexn", 3)
def _(R):
    """Where did the wrong number of sex chromosomes come from? D normal, d color blindness, X-linked."""
    cs = [("XᴰXᵈ", "XᴰY", "a color-blind son with the karyotype XXY", "In the mother, in meiosis II", "The son has XᵈXᵈY. Both Xᵈ are copies of one chromosome of the mother, so her sister chromatids did not separate."), ("XᵈXᵈ", "XᴰY", "a son with the karyotype XXY and normal color vision", "In the father, in meiosis I", "The son has XᴰXᵈY. He got both X with D and Y from the father, and they separate only in meiosis I."), ("XᴰXᴰ", "XᵈY", "a color-blind daughter with the karyotype X0", "In the mother, in either division", "The daughter has only Xᵈ from the father, so the egg cell had no X chromosome."), ("XᵈXᵈ", "XᴰY", "a color-blind daughter with the karyotype X0", "In the father, in either division", "The daughter has only Xᵈ from the mother, so the sperm had no sex chromosome."), ("XᴰXᴰ", "XᴰY", "a son with the karyotype XYY", "In the father, in meiosis II", "The son got two Y chromosomes. They are sister chromatids that did not separate.")]
    i = R.randrange(5); m, f, c, r, e = cs[i]; al = ["In the mother, in meiosis I only", "In the mother, in meiosis II", "In the father, in meiosis I", "In the father, in meiosis II", "In the mother, in either division", "In the father, in either division"]; bad = {1: ["In the father, in either division"], 2: ["In the mother, in meiosis I only", "In the mother, in meiosis II"], 3: ["In the father, in meiosis I", "In the father, in meiosis II"], 4: ["In the father, in either division"], 0: ["In the mother, in either division"]}[i]
    ty = R.choice(["A couple has", "In a family there is", "Doctors examine"]); return mc(f"The allele of red-green color blindness (d) is recessive and lies on the X chromosome. The mother is {m}, and the father is {f}. {ty} {c}. Where did the chromosomes fail to separate?", r, [x for x in al if x != r and x not in bad], e)
errb1("l54_err", 2, """
Egg cells of women of different ages were examined. | share of egg cells with a wrong number of chromosomes | % | 20–24 years ;; 25–29 years ;; 30–32 years ;; 41–45 years+ | 8, 60
Cuttings of one bush grew in different soils. | share of blue color in the petals | % | pH 7.0 ;; pH 7.2 ;; pH 6.8 ;; pH 5.0+ | 5, 80
Plants from cuttings of one plant grew at different heights in the mountains. | height of the plants | cm | 300 m ;; 500 m ;; 700 m ;; 3000 m- | 20, 90
""")
labs1("l54_lab", 2, """
Rabbits of one litter were kept at 5, 15, 25, and 30 °C, and the area of dark fur was measured. Their usual temperature is 15 °C. | the temperature | the area of dark fur | the breed of the rabbits ;; the food | the rabbits at 15 °C | the rabbits at 5 °C ;; the rabbits at 25 °C ;; the rabbits at 30 °C
""")
# ================= 6.1 replication =================
terms1("l61_term", 1, """
helicase = separates the two strands of DNA
topoisomerase = relaxes the twisted DNA ahead of the fork
primase = makes a short piece of RNA from which the copying starts
DNA polymerase = adds nucleotides to the 3′ end of a new strand
ligase = joins pieces of DNA into one strand
single-strand binding protein = keeps the separated strands from joining again
telomerase = makes the ends of chromosomes longer
leading strand = is copied without breaks toward the fork
lagging strand = is copied in short pieces away from the fork
Okazaki fragment = is a short piece of a new strand
origin of replication = is a place where the copying begins
""", "Which enzyme or part of replication is it: it {}?", "What is true about it: {}?")
deck1("l61_deck", 2, """
Why is one of the new strands made in short pieces? | DNA polymerase adds nucleotides only to the 3′ end | DNA polymerase adds nucleotides only to the 5′ end ;; One of the strands is always shorter ;; Ligase cuts the strand into pieces | The two strands run in opposite directions, so one must be copied away from the fork.
Cells lack ligase. What will be found after replication? | Many short pieces of new DNA that are not joined | Two strands that did not separate ;; New DNA without any bases ;; RNA in place of both strands | Ligase joins the Okazaki fragments.
Why is replication called semiconservative? | Each new molecule has one old and one new strand | Each new molecule has two new strands ;; Half of the genes are copied ;; One molecule stays old, and the other is all new | The old strand is the template.
Where does the energy for joining a new nucleotide come from? | From the nucleotide itself, which comes with three phosphate groups | From light ;; From the breaking of the old strand ;; From helicase | Two phosphate groups are split off.
What checks that the right nucleotide has been added? | DNA polymerase, which can remove a wrong one | Helicase, which cuts both strands ;; The ribosome, which reads the codon ;; The nuclear envelope, which lets only right ones in | This is proofreading. It makes errors very rare.
Human chromosomes have many origins of replication, and a bacterial chromosome has one. Why are many needed? | The chromosomes are very long | Human DNA has other bases ;; Human cells have no polymerase ;; The chromosomes are circular | With one origin the copying would take weeks.
Why do chromosomes of most body cells become a little shorter with each division? | The end of the lagging strand cannot be copied fully | Helicase eats the ends of DNA ;; Genes are used up as they work ;; Ligase cuts off the middle | Telomeres protect the genes at the ends.
Cancer cells often have active telomerase. What does it give them? | They can divide without a limit | They stop copying DNA ;; They lose all their chromosomes ;; They repair every mutation | Their telomeres do not become shorter.
A new strand of DNA begins with a few nucleotides of RNA. What happens to them later? | They are replaced with DNA | They stay in the chromosome for good ;; They turn into a protein ;; They leave through the nuclear pores and are translated | After that ligase closes the gaps.
A drug has the shape of a nucleotide but no OH group at its 3′ end. How does it stop the copying of a virus? | Nothing can be added after it | It breaks the hydrogen bonds of the template ;; It switches off all the genes of the cell ;; It destroys ribosomes | The new chain cannot grow any further.
Which strand is a template in replication? | Both strands | Only the strand that runs 5′ to 3′ ;; Only the strand with genes ;; Neither of them | In transcription only one strand is a template.
""")
facts1("l61_fact", 1, "DNA replication", """
+ New nucleotides are added to the 3′ end.
+ Both strands of DNA serve as templates.
+ Helicase separates the strands.
+ The lagging strand is made of Okazaki fragments.
+ Each new DNA molecule keeps one old strand.
+ DNA polymerase needs a primer to begin.
+ Replication in eukaryotes starts at many places at once.
- New nucleotides are added to the 5′ end.
- Replication takes place in mitosis.
- Ligase separates the strands of DNA.
- After replication one molecule consists of two old strands.
- The leading strand is made of Okazaki fragments.
- RNA polymerase copies the whole chromosome before a division.
- DNA polymerase can begin a new strand without a primer.
""")
@tpl("l61_ms", 3)
def _(R):
    n = R.choice([1, 2, 3, 4, 5]); N = R.choice([1, 4, 10, 50, 100]); w = R.randrange(4); g = f"{n} division{'s' if n > 1 else ''}"; s = f"Bacteria grew for a long time in a medium with heavy nitrogen, ¹⁵N, and all their DNA was heavy. They were moved to a medium with ordinary nitrogen, ¹⁴N, and went through {g}. "; h = F(2, 2 ** n)
    if w == 0: return an(R, s + "What percent of the DNA molecules contain heavy nitrogen?", 100 * h, [100 * h / 2, 100 - 100 * h, 100 * h * 2, F(100, n + 1)], f"The 2 old strands of each molecule stay in 2 of the ${2 ** n}$ new molecules: $\\frac{{2}}{{{2 ** n}}}$.", "%", ) if n > 1 and ok(100 * h) else None
    if w == 1: return whole(R, s + f"There {'were' if N > 1 else 'was'} {N} DNA molecule{'s' if N > 1 else ''} at the beginning. How many molecules contain only ordinary nitrogen now?", N * (2 ** n - 2), [N * 2 ** n, N * 2, N * (2 ** n - 1), N * 2 ** (n - 1)], f"In all there are ${N} \\cdot {2 ** n} = {N * 2 ** n}$ molecules, and {2 * N} of them keep an old strand.") if n > 1 else None
    if w == 2: return mc(s + "Which bands are seen after the DNA is spun in a centrifuge?", "Only a middle band" if n == 1 else "A middle band and a light band", ["Only a heavy band", "A heavy band and a light band", "A middle band and a light band" if n == 1 else "Only a middle band", "A heavy band and a middle band"], "Each new molecule has one heavy and one light strand." if n == 1 else f"2 of each {2 ** n} molecules have one heavy strand, and the others are light.")
    return an(R, s + "What percent of all single strands of DNA are heavy?", F(100, 2 ** n), [100 * h, 100 - F(100, 2 ** n), F(100, 2 ** (n + 1)), F(100, n + 1)], f"The 2 old strands are among ${2 * 2 ** n}$ strands: $\\frac{{2}}{{{2 * 2 ** n}}}$.", "%") if ok(F(100, 2 ** n)) else None
@tpl("l61_time", 2)
def _(R):
    w = R.randrange(3); v = R.choice([500, 800, 1000]); t = R.choice([20, 30, 40, 50, 60]); L_ = 2 * v * t * 60
    if w == 0: return an(R, f"A circular bacterial chromosome has {L_ // 1000} thousand base pairs and one origin. Each of its two forks copies {v} base pairs a second. How many minutes does the replication take?", t, [2 * t, F(t, 2), 4 * t, F(3 * t, 2)], f"Each fork copies half of the chromosome: $\\frac{{{L_ // 2000} \\cdot 1000}}{{{v}}} = {t * 60}$ s $= {t}$ min.", " min")
    k = R.choice([5, 10, 20, 50, 100]); u = R.choice([50, 100]); h = R.choice([2, 4, 5, 8]); B = 2 * u * k * h * 3600
    if w == 1: return an(R, f"A chromosome of an animal has {n_(F(B, 10 ** 6))} million base pairs and {k} origins at equal distances. Each fork copies {u} base pairs a second, and each origin gives two forks. How many hours does the replication take?", h, [2 * h, k * h, F(h, 2), 4 * h], f"There are {2 * k} forks: $\\frac{{{n_(F(B, 10 ** 6))} \\cdot 10^6}}{{{2 * k} \\cdot {u}}} = {h * 3600}$ s $= {h}$ h.", " h") if ok(F(B, 10 ** 6), 4) else None
    f = R.choice([150, 200, 1000, 2000]); m = R.choice([20, 30, 40, 60, 80, 100, 150]); return whole(R, f"The lagging strand of a piece of DNA is {f * m} nucleotides long, and its Okazaki fragments have {f} nucleotides each. How many primers are needed for this strand?", m, [1, m // 2, 2 * m, f], f"Each fragment needs its own primer: $\\frac{{{f * m}}}{{{f}}} = {m}$. The leading strand needs only one.")
RC = {"A": "U", "T": "A", "G": "C", "C": "G"}
@tpl("l61_primer", 2)
def _(R):
    s = "".join(R.choice("ACGT") for _ in range(R.choice([6, 7, 8]))); c = "".join(RC[x] for x in s); d = "".join(CMP[x] for x in s)
    if len(set(s)) < 3 or c == d: return None
    w = R.randrange(2); return mc(f"A piece of the template strand of DNA is 3′-{s}-5′. Which {'primer' if w else 'piece of new DNA'} is made on it in replication?", f"5′-{c if w else d}-3′", [f"5′-{d if w else c}-3′", f"3′-{c if w else d}-5′", f"5′-{s}-3′", f"5′-{s.replace('T', 'U')}-3′"], ("The primer is RNA, so A pairs with U. " if w else "In DNA A pairs with T. ") + "The new strand runs in the opposite direction and grows from 5′ to 3′.")
# ================= 6.2 transcription =================
terms1("l62_term", 1, """
promoter = a place on DNA where RNA polymerase binds
RNA polymerase = an enzyme that makes RNA on a template of DNA
template strand = the strand of DNA that is read in transcription
intron = a part of the first RNA that is cut out
exon = a part of the first RNA that stays in the finished RNA
spliceosome = a complex that cuts out introns and joins exons
5′ cap = a changed guanine at the beginning of messenger RNA
poly-A tail = a chain of adenines at the end of messenger RNA
transcription factor = a protein that helps RNA polymerase begin or stops it
alternative splicing = joining exons in different ways to get different proteins from one gene
terminator = a place on DNA where the making of RNA ends
""")
deck1("l62_deck", 2, """
The gene for a human protein was put into bacteria directly from the chromosome, and the protein came out wrong. Why? | Bacteria do not cut out introns | Bacteria use other amino acids ;; Bacteria have no ribosomes ;; The genetic code of bacteria is completely different | Scientists use a copy made from finished messenger RNA.
In which direction does RNA polymerase build RNA? | From 5′ to 3′ | From 3′ to 5′ ;; In both directions at once ;; In a direction chosen by chance | It reads the template from 3′ to 5′.
How does an mRNA differ from the coding strand of its gene, if there are no introns? | It has U in place of T | It has T in place of U ;; It runs in the opposite direction ;; It is complementary to it | Both are complementary to the template strand.
The promoter of a gene is deleted. What happens? | The gene is hardly transcribed | The gene is transcribed faster ;; The protein becomes longer ;; The DNA cannot be copied | RNA polymerase has no place to bind.
What does the poly-A tail do? | It protects the RNA from enzymes and helps it leave the nucleus | It codes for the first amino acids ;; It cuts out introns ;; It stops the copying of DNA | The longer the tail, the longer the RNA usually lives.
In bacteria ribosomes work on an RNA that is still being made. Why is this impossible in the nucleus of a plant cell? | Ribosomes work outside the nucleus | Plants have no messenger RNA ;; Plant RNA has no codons ;; Plant ribosomes make DNA | The RNA must first be processed and leave the nucleus.
Humans have about 20 thousand genes but many more kinds of proteins. What helps to explain it? | Alternative splicing | Independent assortment ;; The loss of introns from DNA ;; Crossing over in body cells | Different exons are joined in different cells.
Which RNA carries information about the order of amino acids? | Messenger RNA | Transfer RNA ;; Ribosomal RNA ;; MicroRNA | Its codons are read in the ribosome.
What is the main difference between replication and transcription? | Transcription copies only some genes, and only one strand of them | Transcription copies the whole chromosome ;; Replication makes RNA ;; Transcription needs a primer of DNA | Replication copies both strands of all the DNA.
A mutation in an intron, far from its ends, usually has no effect on a protein. Why? | Introns are cut out of the RNA | Introns are not copied in replication ;; Introns are made of protein ;; Introns are found only in bacteria | The sequence does not reach the ribosome.
A mutation at the very end of an intron changes the protein strongly. Why can it happen? | The spliceosome does not find the border and leaves the intron in | The intron turns into a promoter ;; The ribosome leaves the nucleus ;; DNA polymerase stops at this place | Extra nucleotides in the RNA change the order of codons.
""")
facts1("l62_fact", 1, "transcription and the processing of RNA", """
+ RNA polymerase reads the template strand from 3′ to 5′.
+ RNA contains uracil in place of thymine.
+ Introns are removed in the nucleus.
+ One gene can give several proteins through alternative splicing.
+ Messenger RNA of eukaryotes has a cap and a tail.
+ Transcription begins at a promoter.
+ In bacteria transcription and translation can go on at the same time.
- RNA polymerase needs a primer to begin.
- Exons are removed from the RNA.
- Transcription takes place on ribosomes.
- All the genes of a cell are transcribed all the time.
- Introns are joined together to form messenger RNA.
- Both strands of a gene are used as a template for one mRNA.
- Transcription in animals takes place in the cytosol.
""")
@tpl("l62_rna", 1)
def _(R):
    s = "".join(R.choice("ACGT") for _ in range(R.choice([6, 7, 8, 9]))); c = "".join(RC[x] for x in s); w = R.randrange(2); u = s.replace("T", "U")
    if len(set(s)) < 4: return None
    if w: return mc(f"The template strand of a gene is 3′-{s}-5′. Which RNA is made on it?", f"5′-{c}-3′", [f"3′-{c}-5′", f"5′-{u}-3′", f"5′-{c.replace('U', 'T')}-3′", f"3′-{u}-5′"], "RNA is complementary to the template, runs in the opposite direction, and has U in place of T.")
    return mc(f"The coding strand of a gene is 5′-{s}-3′. Which RNA is made from this gene?", f"5′-{u}-3′", [f"5′-{c}-3′", f"3′-{u}-5′", f"5′-{s}-3′", f"3′-{c}-5′"], "The coding strand is not the template. The RNA has the same order of bases, with U in place of T.")
@tpl("l62_exon", 2)
def _(R):
    n = R.choice([2, 3, 4]); ex = [R.randrange(60, 400, 30) for _ in range(n)]; it = [R.randrange(100, 2000, 50) for _ in range(n - 1)]; w = R.randrange(3); p = ", ".join(f"exon {i + 1}, {ex[i]}" + (f"; intron {i + 1}, {it[i]}" if i < n - 1 else "") for i in range(n)); E_ = sum(ex); t = f"The first RNA of a gene consists of these parts (lengths in nucleotides): {p.replace(', exon', '; exon')}. "
    if w == 0: return whole(R, t + "How long is the RNA after splicing? Do not count the cap and the tail.", E_, [E_ + sum(it), sum(it), E_ - ex[-1], E_ + it[0]], f"Only exons remain: ${' + '.join(map(str, ex))} = {E_}$.")
    if w == 1: return whole(R, t + "All the exons are translated, and the last codon is a stop codon. How many amino acids does the protein have?", E_ // 3 - 1, [E_ // 3, E_, (E_ + sum(it)) // 3 - 1, E_ // 3 + 1], f"$\\frac{{{E_}}}{{3}} = {E_ // 3}$ codons, and the last one is not for an amino acid.")
    return an(R, t + "What percent of the first RNA is removed?", F(100 * sum(it), sum(it) + E_), [F(100 * E_, sum(it) + E_), F(100 * it[0], sum(it) + E_) if n > 2 else None, F(50 * sum(it), sum(it) + E_)], f"$\\frac{{{sum(it)}}}{{{sum(it) + E_}}} \\cdot 100\\%$.", "%") if ok(F(100 * sum(it), sum(it) + E_)) else None
@tpl("l62_alt", 2)
def _(R):
    n = R.choice([4, 5, 6, 7]); k = R.choice([1, 2, 3, 4]); w = R.randrange(3)
    if k > n - 2: return None
    o = sorted(R.sample(range(2, n), k)); ls = [str(x) for x in o]; t = ls[0] if k == 1 else ", ".join(ls[:-1]) + " and " + ls[-1]
    if w == 0: return whole(R, f"A gene has {n} exons. {'Exon' if k == 1 else 'Each of exons'} {t} can be kept or left out{'' if k == 1 else ' independently of the others'}, and the rest are always kept in the same order. How many different messenger RNAs can this gene give?", 2 ** k, [k, 2 * k + 1, n, 2 ** k - 1, 2 ** n], f"There are 2 choices for {'this exon' if k == 1 else f'each of the {k} exons'}: $2^{k} = {2 ** k}$.")
    tis = R.sample(["muscle", "brain", "liver", "skin", "heart"], 2); full = list(range(1, n + 1)); cut = R.choice(o); rest = [x for x in full if x != cut]; f = lambda v: "–".join(map(str, v)); return mc(f"A gene has {n} exons. In {tis[0]} cells exon {cut} is left out of the messenger RNA, and in {tis[1]} cells all the exons are kept. Which order of exons is found in the messenger RNA of {tis[0]} cells?", f(rest), [f(full), f([x for x in full if x != (cut + 1 if cut < n else 1)]), f(rest[::-1]), f([cut])], "The other exons keep their order.")
errb1("l62_err", 2, """
The amount of messenger RNA of one gene was measured in four kinds of cells. | amount of messenger RNA | units | skin ;; muscle ;; brain ;; lung | 10, 95
The time in which half of an RNA disappears was measured for RNAs with tails of different length. | half-life | min | tail of 30 A ;; tail of 35 A ;; tail of 40 A ;; tail of 200 A+ | 5, 60
""")
labs1("l62_lab", 2, """
RNAs with tails of 0, 30, 100, and 200 adenines were put into cells, and after two hours the amount of each RNA that was left was measured. | the length of the tail | the amount of RNA that is left | the kind of cells ;; the amount of RNA at the beginning | the RNA without a tail | the RNA with a tail of 30 adenines ;; the RNA with a tail of 100 adenines ;; the RNA with a tail of 200 adenines
""")
# ================= 6.3 translation =================
A1 = dict(zip("FLSYCWPHQRIMTNKVADEG", "Phe Leu Ser Tyr Cys Trp Pro His Gln Arg Ile Met Thr Asn Lys Val Ala Asp Glu Gly".split())); A1["*"] = "stop"
COD = {a + b + c: A1["FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"[16 * i + 4 * j + k]] for i, a in enumerate("UCAG") for j, b in enumerate("UCAG") for k, c in enumerate("UCAG")}
SENSE = [c for c, a in COD.items() if a != "stop"]
def ctab(cs, R):
    cs = sorted(set(cs)); R.shuffle(cs); return "| codon | " + " | ".join(cs) + " |\n|" + "---|" * (len(cs) + 1) + "\n| meaning | " + " | ".join(COD[c] for c in cs) + " |\n\n"
@tpl("l63_trans", 2)
def _(R):
    n = R.choice([2, 3]); cs = [R.choice(SENSE) for _ in range(n)]; st = R.choice(["UAA", "UAG", "UGA"]); pre = "".join(R.choice("ACGU") for _ in range(R.choice([0, 0, 1, 2]))); seq = pre + "AUG" + "".join(cs) + st; ex = R.sample(SENSE, 2)
    if (pre + "AUG").index("AUG") != len(pre) or len({COD[c] for c in cs}) < n or "Met" in [COD[c] for c in cs]: return None
    j = lambda v: "–".join(v); p = ["Met"] + [COD[c] for c in cs]; o = [j(p[1:] + [COD[ex[0]]]), j(p[:-1]), j([p[0]] + p[1:][::-1]), j(p[:-1] + [COD[ex[1]]])]
    if len({j(p), *o}) < 4: return None
    return mc(f"A messenger RNA begins with 5′-{seq}-3′. Translation starts at the first AUG.\n\n" + ctab(["AUG", st] + cs + ex, R) + "Which peptide is made?", j(p), [x for x in dict.fromkeys(o) if x != j(p)], f"Read three letters at a time from AUG: {' '.join(['AUG'] + cs + [st])}. {st} is a stop codon.")
@tpl("l63_len", 1)
def _(R):
    n = R.choice([20, 30, 40, 50, 80, 100, 120, 150, 200, 250, 300, 400, 500]); w = R.randrange(4)
    if w == 0: u = R.choice([30, 45, 60, 90, 120]); return whole(R, f"A messenger RNA has {3 * (n + 1) + 2 * u} nucleotides. {u} of them lie before the start codon and {u} after the stop codon. How many amino acids are there in the chain that is made?", n, [n + 1, n + 1 + 2 * u // 3, 3 * (n + 1), n - 1], f"${3 * (n + 1) + 2 * u} - {2 * u} = {3 * n + 3}$ nucleotides are {n + 1} codons, and the last one is a stop.")
    if w == 1: return whole(R, f"A protein has {n} amino acids. How many nucleotides are there from the start codon to the stop codon, both included?", 3 * (n + 1), [3 * n, n + 1, 3 * n - 3, 6 * n], f"${n} + 1 = {n + 1}$ codons with 3 nucleotides each.")
    if w == 2: return whole(R, f"A chain of {n} amino acids is made. How many peptide bonds form in the ribosome?", n - 1, [n, n + 1, 3 * n, n // 3], f"{n} amino acids are joined by {n - 1} bonds.")
    r, v = R.choice([5, 10, 15, 20]), n; return an(R, f"A ribosome adds {r} amino acids a second. How long does it take to make a chain of {v} amino acids?", F(v, r), [F(3 * v, r), v * r, F(v, 3 * r), F(2 * v, r)], f"$\\frac{{{v}}}{{{r}}} = {n_(F(v, r))}$.", " s") if ok(F(v, r)) else None
@tpl("l63_anti", 2)
def _(R):
    c = R.choice([x for x in SENSE if x != "AUG"]); an_ = "".join({"A": "U", "U": "A", "G": "C", "C": "G"}[x] for x in c); w = R.randrange(2); pool = [x for x in SENSE if COD[x] != COD[c]]; ex = R.sample(pool, 4); rev = c[::-1]
    if w: return mc(f"Which anticodon pairs with the codon 5′-{c}-3′?", f"3′-{an_}-5′", [f"5′-{an_}-3′", f"3′-{c}-5′", f"3′-{an_.replace('U', 'T')}-5′", f"5′-{c}-3′"], "The anticodon is complementary to the codon and runs in the opposite direction.") if "U" in an_ and an_ != an_[::-1] and an_ != c[::-1] else None
    if rev not in ex and COD[rev] not in ("stop", COD[c]): ex[0] = rev
    if an_ not in ex and COD[an_] not in ("stop", COD[c]): ex[1] = an_
    if len({COD[x] for x in ex}) < 3: return None
    return mc(f"A transfer RNA has the anticodon 3′-{an_}-5′.\n\n" + ctab([c] + ex, R) + "Which amino acid does it carry?", COD[c], list(dict.fromkeys(COD[x] for x in ex)), f"It pairs with the codon 5′-{c}-3′, and this is {COD[c]}.")
terms1("l63_term", 1, """
codon = three nucleotides of messenger RNA that stand for one amino acid
anticodon = three nucleotides of transfer RNA that pair with a codon
start codon = the three nucleotides AUG, where translation begins
stop codon = three nucleotides to which no amino acid corresponds
ribosome = a complex of RNA and proteins in which translation takes place
transfer RNA = a molecule that brings an amino acid to the ribosome
polysome = several ribosomes that work on one messenger RNA
reading frame = the way the nucleotides are divided into groups of three
reverse transcriptase = an enzyme that makes DNA on a template of RNA
release factor = a protein that ends translation at a stop codon
""")
deck1("l63_deck", 2, """
Several codons stand for the same amino acid. What is the use of this? | Some mutations do not change the protein | Each codon gives several amino acids ;; The ribosome works without transfer RNA ;; The protein becomes longer | This property is called redundancy of the code.
The genetic code is almost the same in bacteria, plants, and animals. What does this show? | All of them have a common ancestor | All of them have the same genes ;; All of them make the same proteins ;; The code was invented by scientists | It also lets bacteria make human insulin.
A mutation turns a stop codon into a codon for an amino acid. What happens to the protein? | It becomes longer | It becomes shorter ;; It is not made at all ;; It stays exactly the same | Translation goes on until the next stop codon.
A poison keeps transfer RNA from entering the ribosome. What stops first? | The growth of polypeptide chains | The making of RNA ;; The copying of DNA ;; The splitting of glucose | New amino acids do not arrive.
Which molecule forms the peptide bond in the ribosome? | RNA of the ribosome | Messenger RNA ;; DNA polymerase ;; The amino acid itself without help | The ribosome is an enzyme made of RNA, a ribozyme.
How do retroviruses such as HIV use their RNA? | They make DNA on it, and the DNA enters a chromosome of the cell | They turn it into a protein of the membrane directly ;; They use it only as food ;; They send it to the mitochondria | The enzyme is reverse transcriptase.
A protein has a signal sequence at its beginning. Where does its ribosome go? | To the rough ER | To the nucleus ;; To the mitochondrial matrix ;; Out of the cell | The protein will go to a membrane, a lysosome, or out of the cell.
Why does the loss of one nucleotide near the beginning of a gene harm a protein more than the loss of three in a row? | All the codons after it are changed | Three nucleotides weigh more than one ;; The ribosome adds the lost nucleotide ;; One nucleotide stands for three amino acids | The loss of three removes one amino acid and keeps the reading frame.
Many ribosomes move along one messenger RNA at the same time. What does this give? | Many copies of the protein in a short time | Many different proteins from one RNA ;; A longer protein ;; More copies of the gene | Each ribosome makes a whole chain.
Which part of transfer RNA decides to which codon it binds? | The anticodon | The amino acid ;; The cap ;; The poly-A tail | The amino acid is attached at the other end.
In which order does information usually flow in a cell? | DNA, RNA, protein | Protein, RNA, DNA ;; RNA, protein, DNA ;; DNA, protein, RNA | Transcription comes first, and translation follows.
""")
facts1("l63_fact", 1, "translation", """
+ A codon consists of three nucleotides.
+ Translation begins at the codon AUG.
+ Transfer RNA carries amino acids.
+ Ribosomes read messenger RNA from 5′ to 3′.
+ A stop codon does not stand for any amino acid.
+ One messenger RNA can be used many times.
+ Most amino acids have more than one codon.
- A codon is found in transfer RNA and an anticodon in DNA.
- One codon can stand for several amino acids.
- Translation takes place in the nucleus of animal cells.
- Each amino acid has exactly one codon.
- Ribosomes read DNA directly.
- A stop codon stands for the amino acid methionine.
- Messenger RNA brings amino acids to the ribosome.
""")
labs1("l63_lab", 2, """
Cells got 0, 1, 5, and 20 µM of an antibiotic together with a labeled amino acid. The amount of the label in new proteins was measured. | the concentration of the antibiotic | the amount of the label in new proteins | the number of cells ;; the amount of the labeled amino acid | the cells without the antibiotic | the cells with 1 µM of the antibiotic ;; the cells with 5 µM of the antibiotic ;; the cells with 20 µM of the antibiotic
""")
# ================= 6.4 regulation =================
@tpl("l64_lac", 3)
def _(R):
    """The lac operon as a small logic model."""
    I, O, Z = R.choice([1, 1, 0, 2]), R.choice([1, 1, 0]), R.choice([1, 1, 1, 0]); L_, G = R.choice([0, 1]), R.choice([0, 1])
    if I != 1 and O == 0 or Z == 0 and (I != 1 or O == 0): return None
    bound = O == 1 and (I == 2 or I == 1 and not L_); lv = 0 if not Z else 0 if bound else 1 if G else 2
    s = "In *E. coli* the repressor sits on the operator of the lac operon and lets go of it when lactose is present. The activator CAP makes transcription strong only when there is no glucose. "
    m = "The bacteria are normal. " if I == O == Z == 1 else {0: "In a mutant the repressor is not made. ", 2: "In a mutant the repressor cannot bind lactose. "}[I] if I != 1 else "In a mutant the repressor cannot bind to the operator, because the operator is changed. " if O == 0 else "In a mutant the gene of the enzyme that breaks lactose down is destroyed. "
    med = f"The medium contains {'lactose' if L_ else 'no lactose'} and {'glucose' if G else 'no glucose'}. "; a = ["Almost none", "A little", "Much"]
    why = ("The gene gives no working enzyme, whatever the medium is." if not Z else ("The repressor " + ("stays on the operator, because it cannot bind lactose" if I == 2 else "sits on the operator, because there is no lactose") + ".") if bound else (("There is no repressor on the operator" if I == 0 or O == 0 else "Lactose has taken the repressor off the operator") + (", but CAP does not work, because there is glucose." if G else ", and CAP works, because there is no glucose.")))
    return mc(s + m + med + "How much of the enzyme that breaks lactose down will the cells make?", a[lv], [x for k, x in enumerate(a) if k != lv] + ["It cannot be predicted from these facts"], why)
@tpl("l64_trp", 2)
def _(R):
    """Repressible operon."""
    am, am2 = R.choice([("tryptophan", "tryptophan"), ("an amino acid", "this amino acid"), ("a vitamin", "this vitamin"), ("a building block of DNA", "this building block")]); hi = R.choice([0, 1]); mu = R.choice([0, 0, 1, 2]); on = mu == 1 or mu == 0 and not hi; f = f"Enzymes that make {am} are coded in one operon. Its repressor binds to the operator only together with {am2}. "
    t = {0: "The bacteria are normal. ", 1: f"In a mutant the repressor cannot bind {am2}. ", 2: "In a mutant the repressor sits on the operator all the time. "}[mu]; w = R.randrange(2)
    return mc(f + t + f"There is {'much' if hi else 'almost no'} {am2} in the medium. Are the enzymes made?", f"{'Yes' if on else 'No'}, because {'the operator is free' if on else 'the repressor is on the operator'}", [f"{'No' if on else 'Yes'}, because {'the repressor is on the operator' if on else 'the operator is free'}", f"{'Yes' if on else 'No'}, because {am2} is {'a part of the ribosome' if w else 'a promoter'}", f"{'No' if on else 'Yes'}, because the genes are {'copied' if w else 'lost'}"], {0: f"Without {am2} the repressor does not bind, and the cell makes it. When there is enough of it, the operon is switched off.", 1: "The repressor can never bind, so the operon works all the time.", 2: "The operator is always occupied, so the operon does not work."}[mu])
sets1("l64_level", 2, """
control at the level of chromatin : methyl groups are added to DNA ; acetyl groups are added to histones ; DNA is wound tightly and cannot be reached
control of the start of transcription : an activator binds to an enhancer ; a repressor closes the way to RNA polymerase ; transcription factors gather at a promoter
control of finished RNA : a microRNA binds to messenger RNA and it is destroyed ; exons are joined in another way ; the tail of messenger RNA becomes shorter
control of finished proteins : a kinase adds a phosphate group to an enzyme ; a protein is marked and broken down ; a long chain is cut and becomes active insulin
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "What is it an example of: {}?")
terms1("l64_term", 1, """
operon = a group of bacterial genes with one promoter
operator = a part of DNA to which a repressor binds
repressor = a protein that stops transcription
inducer = a substance that takes the repressor off DNA
enhancer = a part of DNA far from a gene to which activators bind
histones = proteins around which DNA is wound
epigenetic change = a change in the work of genes without a change in the order of nucleotides
microRNA = a short RNA that stops the translation of certain messenger RNAs
differentiation = the process in which cells become different and specialized
stem cell = a cell that can divide and give other kinds of cells
""")
@tpl("l64_del", 3)
def _(R):
    """Deletions before a gene: which part works as an activator site, which as a repressor site?"""
    roles = R.choice([["act", "none", "rep"], ["rep", "none", "act"], ["none", "act", "rep"], ["act", "rep", "none"], ["rep", "act", "none"], ["none", "rep", "act"]]); b = R.choice([50, 80, 100, 120]); v = {"act": b * R.choice([5, 10, 15, 20]) // 100, "rep": b * R.choice([3, 4, 5]), "none": b + R.choice([-3, -2, 2, 3])}; pa = ["1", "2", "3"]; w = R.randrange(3); r = ["act", "rep", "none"][w]; i = roles.index(r)
    tb = "Three parts of DNA lie before a gene. In each strain one of them was deleted, and the amount of messenger RNA was measured.\n\n| deleted part | amount of messenger RNA |\n|---|---|\n| nothing | " + str(b) + " |\n" + "\n".join(f"| part {p} | {v[x]} |" for p, x in zip(pa, roles)) + "\n\n"
    return mc(tb + ["To which part does an activator bind?", "To which part does a repressor bind?", "Which part has no role in the work of the gene under these conditions?"][w], f"Part {pa[i]}", [f"Part {p}" for p in pa if p != pa[i]] + ["None of them"], ["Without this part there is much less RNA, so it makes the gene work harder.", "Without this part there is much more RNA, so it holds the gene back.", "The amount of RNA stays almost the same without this part."][w])
deck1("l64_deck", 2, """
A nerve cell and a liver cell of one person look different. Why? | Different genes work in them | They have different genes ;; They have different numbers of chromosomes ;; Only one of them has DNA | All body cells come from one zygote.
Why does *E. coli* make the enzymes for lactose only when there is lactose? | It saves energy and materials | Lactose is made of these enzymes ;; The genes appear in the cell together with lactose ;; Lactose turns into RNA | The operon is switched on by its own substrate.
Many methyl groups are added to the promoter of a gene. What usually happens? | The gene is switched off | The gene is switched on ;; The gene is lost ;; The gene mutates into another one | Methylation closes the DNA for transcription factors.
Acetyl groups are added to histones. What usually happens to the genes there? | They become easier to transcribe | They become harder to transcribe ;; They are removed from the chromosome ;; They are copied many times | The DNA is held less tightly.
An enhancer is moved several thousand base pairs farther from its gene, but it still works. How is this possible? | The DNA bends and brings the enhancer to the promoter | The enhancer turns into a protein ;; RNA polymerase carries it back ;; The gene moves to another chromosome | Proteins on the enhancer touch those on the promoter.
The same enhancer is found before five genes, and all of them work only in muscle. What does a muscle cell have that others lack? | An activator that binds to this enhancer | These five genes ;; A promoter of each gene ;; Ribosomes for these RNAs | Cells differ in their sets of transcription factors.
Scientists put a short RNA that is complementary to a messenger RNA into a cell. What happens? | Less of the protein is made | More of the protein is made ;; The gene is copied ;; The protein becomes longer | The messenger RNA is destroyed or cannot be translated.
Mice with the same genes have different fur, because their mothers ate different food. Which explanation fits? | The pattern of methyl groups on DNA is different | The order of nucleotides is different ;; The number of chromosomes is different ;; The mice have different mothers' mitochondria | It is an epigenetic change.
Genes called *Hox* set the plan of the body in flies and in mice, and they are very similar. What does this show? | These genes were present in a common ancestor | Flies come from mice ;; The genes appeared in both by chance ;; Flies and mice have the same body plan | Mutations in them can put a leg in the wrong place.
What makes one cell of an early embryo become different from another? | Different proteins and RNAs in their parts of the egg and signals from neighbors | The loss of the genes that they do not need ;; Different numbers of chromosomes ;; Crossing over in each division | These signals switch different genes on.
""")
facts1("l64_fact", 1, "the regulation of genes", """
+ Cells of one body differ in the genes that they use.
+ A repressor can stop transcription.
+ Enhancers can lie far from the gene.
+ Tightly packed DNA is transcribed less.
+ Genes of one operon are transcribed together.
+ MicroRNA can lower the amount of a protein.
+ Epigenetic changes do not change the order of nucleotides.
- Nerve cells have lost the genes of the liver.
- Lactose binds to the promoter and blocks it.
- All the genes of a cell work all the time.
- Operons are the main way of regulation in humans.
- Methylation of DNA changes A into G.
- A repressor is a sugar that stops ribosomes.
- An enhancer is a protein of the membrane.
""")
errb1("l64_err", 2, """
Bacteria grew in four media, and the activity of the enzyme that breaks down lactose was measured. | activity of the enzyme | units | glucose ;; glycerol ;; glucose and glycerol ;; lactose+ | 2, 28
A gene for a glowing protein was placed after promoters of four strains. | brightness | units | normal promoter ;; mutant 1 ;; mutant 2 ;; mutant 3 | 10, 90
""")
labs1("l64_lab", 2, """
Bacteria grew in a medium with 0, 1, 5, and 10 mM of lactose and no glucose. The amount of the enzyme that breaks lactose down was measured. | the concentration of lactose | the amount of the enzyme | the temperature ;; the strain of bacteria | the bacteria without lactose | the bacteria with 1 mM of lactose ;; the bacteria with 5 mM of lactose ;; the bacteria with 10 mM of lactose
""")
# ================= 6.5 mutations =================
@tpl("l65_class", 2)
def _(R):
    c = R.choice(SENSE); i = R.randrange(3); b = R.choice([x for x in "ACGU" if x != c[i]]); d = c[:i] + b + c[i + 1:]; k = 0 if COD[c] == COD[d] else 2 if COD[d] == "stop" else 1
    if c == "AUG" or k == 1 and R.random() < .6: return None
    nm = ["Silent", "Missense", "Nonsense", "Frameshift"]; ex = R.sample([x for x in COD if x not in (c, d)], 3); w = R.randrange(2); t = ctab([c, d] + ex, R)
    if w: return mc(f"In the middle of a messenger RNA the codon {c} has changed to {d}.\n\n" + t + "Which kind of mutation is it?", nm[k], [x for q, x in enumerate(nm) if q != k], f"{c} is {COD[c]}, and {d} is {COD[d]}. " + ["The protein does not change.", "One amino acid is replaced by another.", "The chain ends too early."][k])
    o = ["It stays the same", "One of its amino acids is replaced", "It becomes shorter", "All its amino acids after this place change"]; return mc(f"In the middle of a messenger RNA the codon {c} has changed to {d}.\n\n" + t + "What happens to the protein?", o[k], [x for q, x in enumerate(o) if q != k], f"{c} is {COD[c]}, and {d} is {COD[d]}. The mutation is {nm[k].lower()}.")
@tpl("l65_frame", 2)
def _(R):
    k = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]); ins = R.random() < .5; f = k % 3 != 0; pos = R.choice(["near the beginning", "in the middle", "close to the start codon"]); w = R.randrange(2); g = R.choice(["a gene of an enzyme", "a gene of a membrane protein", "a gene of a hormone", "a gene of hemoglobin"]); s = f"{k} nucleotide{'s' if k > 1 else ''} in a row {'were' if k > 1 else 'was'} {'added to' if ins else 'lost from'} {g}, {pos} of the coding part. "
    if pos == "close to the start codon": s = s.replace("of the coding part", "but after it")
    if w: return mc(s + "Is it a frameshift mutation?", f"{'Yes' if f else 'No'}, because {k} is {'not ' if f else ''}divisible by 3", [f"{'No' if f else 'Yes'}, because {k} is {'not ' if f else ''}divisible by 3", "Yes, because every added or lost nucleotide shifts the frame" if not f else "No, because only replaced nucleotides matter", "It depends on the length of the intron only"], "The ribosome reads groups of three. Only a number that is a multiple of 3 keeps the other groups the same.")
    return mc(s + "What happens to the order of amino acids after this place?", "It changes completely" if f else "It stays the same", ["It stays the same" if f else "It changes completely", "It is read from the end to the beginning", "Every second amino acid is lost"], f"{k} is {'not ' if f else ''}a multiple of 3, so the reading frame {'is shifted' if f else 'is kept'}." + ("" if f else f" Only the part with {k // 3} extra or lost amino acid{'s' if k > 3 else ''} is different." if k >= 3 else ""))
@tpl("l65_seq", 1)
def _(R):
    s = "".join(R.choice("ACGT") for _ in range(12)); i = R.randrange(3, 9); w = R.randrange(4); b = R.choice([x for x in "ACGT" if x != s[i] and x != s[i - 1] and x != s[i + 1]] or ["A"]); nm = ["Substitution of one nucleotide", "Insertion of one nucleotide", "Deletion of one nucleotide", "Inversion of a part"]
    if s[i] in (s[i - 1], s[i + 1]): return None
    seg = s[i:i + 3][::-1]; r = [s[:i] + b + s[i + 1:], s[:i] + b + s[i:], s[:i] + s[i + 1:], s[:i] + seg + s[i + 3:]][w]
    if w == 3 and (sum(a != c for a, c in zip(r, s)) < 2): return None
    g = lambda x: " ".join(x[j:j + 3] for j in range(0, len(x), 3)); return mc(f"One strand of a gene is shown before and after a mutation.\n\n| before | {g(s)} |\n|---|---|\n| after | {g(r)} |\n\nWhat happened?", nm[w], [x for k, x in enumerate(nm) if k != w], [f"The nucleotide at place {i + 1} changed from {s[i]} to {b}, and the length is the same.", f"{b} was added after place {i}, and the strand became longer by 1.", f"{s[i]} at place {i + 1} is missing, and the strand became shorter by 1.", f"The part {s[i:i + 3]} is turned around: {seg}."][w])
sets1("l65_hgt", 2, """
transformation : a bacterium takes in DNA of dead cells from its surroundings ; bacteria get a plasmid in a laboratory after a heat shock ; harmless bacteria become deadly after contact with dead deadly ones
transduction : a virus carries genes from one bacterium to another ; a phage packs a piece of bacterial DNA by mistake ; DNA of a host arrives in a new cell inside a virus
conjugation : two bacteria are joined by a tube and a plasmid passes through it ; resistance to an antibiotic is passed on through direct contact of cells ; one bacterium gives a copy of its plasmid to its neighbor
transposition : a piece of DNA jumps to another place of the chromosome ; spots on corn kernels appear when a jumping gene leaves a pigment gene ; a part of a chromosome copies itself into a new place
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "What is it an example of: {}?")
deck1("l65_deck", 2, """
Which mutations can be passed on to children in animals? | Those in cells that give eggs or sperm | Those in cells of the skin ;; Those in cells of the liver ;; All mutations of the body | Mutations in body cells stay in that body.
A mutation in the gene of hemoglobin harms people with two copies, but one copy protects against malaria. What follows? | The effect of a mutation depends on the environment | All mutations are useful ;; The mutation will soon disappear everywhere ;; Malaria causes this mutation on purpose | Where malaria is common, natural selection keeps the allele.
An antibiotic is used, and resistant bacteria become common. What did the antibiotic do? | It killed those without resistance, and the resistant ones multiplied | It taught the bacteria to resist ;; It caused the exact mutation that they needed ;; It turned bacteria into viruses | The mutations appeared by chance.
Ultraviolet light makes neighboring thymines in DNA join. What can happen next? | A mistake appears when the DNA is copied | The DNA turns into RNA ;; The cell makes more chlorophyll ;; The thymines turn into amino acids | Enzymes cut such places out. People without these enzymes often get skin cancer.
A mutation changes the third letter of a codon, and the protein stays the same. Why? | The new codon stands for the same amino acid | The third letter is not read by the ribosome ;; The ribosome repairs the codon ;; The mutation is in an intron | The code is redundant, mostly in the third letter.
Two viruses infect one cell, and a new virus appears with parts of both. What does this explain? | How new kinds of flu can appear quickly | Why viruses have no genes ;; Why viruses need no cells ;; How bacteria carry out photosynthesis | The genes of related viruses are mixed in one cell.
A gene was copied by mistake, and the chromosome carries it twice. Why can this be useful in evolution? | One copy can change while the other does its old work | Two copies are always lost ;; The cell stops dividing ;; Both copies must change in the same way | Families of similar genes appeared this way.
Why are most mutations in the human genome neither useful nor harmful? | Most of the DNA does not code for proteins | Mutations never change DNA ;; All mutations are repaired at once ;; The cell destroys every mutated gene | And some changes in genes are silent.
Which mutation of a gene is the most likely to destroy its protein? | The loss of one nucleotide near the beginning | The replacement of the third letter of a codon ;; The loss of one nucleotide inside an intron ;; The replacement of the last amino acid | Almost the whole chain after it changes.
""")
facts1("l65_fact", 1, "mutations", """
+ A mutation is a change in the order of nucleotides.
+ Mutations arise by chance.
+ A silent mutation does not change the protein.
+ A nonsense mutation creates a stop codon.
+ Radiation and some chemicals raise the number of mutations.
+ Mutations are the source of new alleles.
+ Bacteria can get new genes from other bacteria.
- Every mutation is harmful.
- Mutations appear because an organism needs them.
- A missense mutation never changes the protein.
- A mutation in a skin cell is passed on to children.
- The loss of three nucleotides in a row always shifts the reading frame.
- Mutations can take place only in genes.
- Bacteria get new genes only from their parent cell.
""")
errb1("l65_err", 2, """
Bacteria that cannot make one amino acid grow only after a mutation. They were treated with different substances, and the colonies were counted. | number of colonies | - | water ;; substance A ;; substance B ;; substance C | 5, 90
Yeast got different doses of ultraviolet light, and the mutants in a sample were counted. | number of mutants | - | no light ;; lamp behind glass ;; lamp behind a black screen ;; open lamp for 30 s+ | 5, 80
""")
labs1("l65_lab", 2, """
Bacteria got 0, 10, 20, and 40 µg of a dye for textiles. The colonies of mutants were counted after two days. | the dose of the dye | the number of colonies of mutants | the number of bacteria ;; the temperature | the bacteria without the dye | the bacteria with 10 µg of the dye ;; the bacteria with 20 µg of the dye ;; the bacteria with 40 µg of the dye
""")
# ================= 6.6 biotechnology =================
@tpl("l66_cut", 2)
def _(R):
    L_ = R.choice([3000, 4000, 5000, 6000, 8000, 10000]); k = R.choice([1, 2, 2, 3]); cut = sorted(R.sample(range(300, L_ - 200, 100), k)); circ = R.random() < .5; b = [0] + cut + [L_]; lin = [b[i + 1] - b[i] for i in range(k + 1)]; cir = [cut[i + 1] - cut[i] for i in range(k - 1)] + [L_ - cut[-1] + cut[0]]; v = cir if circ else lin; w = R.randrange(3); f = lambda x: ", ".join(map(str, sorted(x, reverse=True)))
    s = f"{'A circular plasmid' if circ else 'A linear piece of DNA'} has {L_} base pairs. A restriction enzyme cuts it at {'this place' if k == 1 else 'these places'}: {', '.join(map(str, cut))}. "
    if len(set(v)) < len(v) or len(set(lin)) < len(lin): return None
    if w == 0: return mc(s + "How many pieces are formed, and how long are they?", f"{len(v)}: {f(v)}", [f"{len(lin if circ else cir)}: {f(lin if circ else cir)}", f"{k}: {', '.join(map(str, cut[::-1]))}" if f(cut) != f(v) and f(cut) != f(lin if circ else cir) else f"{k + 2}: {f(lin + [cut[0] // 2])}", f"{len(v) + 1}: {f(v + [L_])}"], f"In a {'circle' if circ else 'line'} {k} cut{'s' if k > 1 else ''} give{'s' if k == 1 else ''} {len(v)} piece{'s' if len(v) > 1 else ''}. The lengths add up to {L_}.")
    if len(v) < 2: return None
    return whole(R, s + ("Which piece moves the farthest in a gel? Give its length." if w == 1 else "How long is the piece that stays closest to the wells of the gel?"), min(v) if w == 1 else max(v), [x for x in v + lin + cir + cut if x != (min(v) if w == 1 else max(v))], f"The pieces are {f(v)}. Short pieces move faster through the gel.")
@tpl("l66_pcr", 1)
def _(R):
    n = R.choice([3, 4, 5, 6, 8, 10, 20]); a = R.choice([1, 2, 5, 10, 50]); w = R.randrange(3)
    if w == 0 and n < 20: return whole(R, f"There {'are' if a > 1 else 'is'} {a} double-stranded molecule{'s' if a > 1 else ''} of DNA in a tube. How many will there be after {n} full cycles of PCR?", a * 2 ** n, [a * 2 * n, a * n ** 2, a * 2 ** (n - 1), a * 2 ** (n + 1)], f"The number doubles in each cycle: ${a} \\cdot 2^{{{n}}} = {a * 2 ** n}$.")
    if w == 1 and n < 20: return whole(R, f"How many cycles of PCR are needed to get {a * 2 ** n} molecules from {a}?", n, [n - 1, n + 1, 2 * n, 2 ** n], f"$\\frac{{{a * 2 ** n}}}{{{a}}} = {2 ** n} = 2^{{{n}}}$.")
    q = [("95 °C", "The two strands separate"), ("55 °C", "Primers bind to the DNA"), ("72 °C", "New strands are built")]; i = R.randrange(3); t = R.choice(["a gene of a virus", "a piece of human DNA", "an old sample of DNA", "a gene of a plant"]); return mc(f"PCR makes copies of {t}. The tube is heated to {q[0][0]}, cooled to {q[1][0]}, and warmed to {q[2][0]} in each cycle. What happens at {q[i][0]}?", q[i][1], [x for j, (_, x) in enumerate(q) if j != i] + ["Restriction enzymes cut the DNA"], "High heat breaks hydrogen bonds, primers bind in the cooler step, and the polymerase of a heat-loving bacterium works at 72 °C.")
@tpl("l66_who", 2)
def _(R):
    """DNA profiles: each child has one allele from the mother and one from the father at each place."""
    n = 3; pool = list(range(6, 22)); M = [R.sample(pool, 2) for _ in range(n)]; Fa = [[R.sample(pool, 2) for _ in range(n)] for _ in range(3)]; i = R.randrange(3); C = [[R.choice(M[k]), R.choice(Fa[i][k])] for k in range(n)]
    fits = lambda f: all((c[0] in M[k] and c[1] in f[k]) or (c[1] in M[k] and c[0] in f[k]) for k, c in enumerate(C))
    if [j for j in range(3) if fits(Fa[j])] != [i]: return None
    g = lambda p: f"{min(p)}, {max(p)}"; rows = [("mother", M), ("child", C)] + [(f"man {j + 1}", Fa[j]) for j in range(3)]; k = next(k for k in range(n) for j in range(3) if j != i)
    return mc("The lengths of repeats at three places of DNA were found for a child, the mother, and three men.\n\n| person | place 1 | place 2 | place 3 |\n|---|---|---|---|\n" + "\n".join(f"| {a} | " + " | ".join(g(p) for p in v) + " |" for a, v in rows) + "\n\nWho can be the father?", f"Man {i + 1}", [f"Man {j + 1}" for j in range(3) if j != i] + ["None of them"], "At each place the child has one number from the mother, and the other must come from the father: " + "; ".join(f"place {k + 1}, {C[k][1] if C[k][0] in M[k] else C[k][0]}" for k in range(n)) + ".")
@tpl("l66_plate", 3)
def _(R):
    """Transformation with a plasmid that carries resistance to ampicillin and a glowing protein switched on by a sugar."""
    p, a, s = R.choice([0, 1, 1]), R.choice([0, 1]), R.choice([0, 1]); r = 0 if a and not p else 1 if not a else 2 if s else 3; o = ["Nothing grows", "A solid layer of bacteria grows", "Separate colonies grow, and they glow", "Separate colonies grow, and they do not glow"]; g, sg_ = R.choice([("a gene for resistance to ampicillin and a gene for a green glowing protein", "arabinose"), ("a gene for resistance to ampicillin and a gene for a red glowing protein", "sugar S")]); amp = "ampicillin"
    return mc(f"A plasmid carries {g}. The glowing protein is made only when {sg_} is present. Bacteria {'were mixed with the plasmid and given a heat shock' if p else 'got no plasmid'}. Only a few cells in a million take a plasmid in. The bacteria were put on a plate with food, {'with' if a else 'without'} {amp}, and {'with' if s else 'without'} {sg_}. What is seen the next day?", o[r], [x for k, x in enumerate(o) if k != r], ["Without the plasmid all the bacteria die from ampicillin.", "Without ampicillin all the bacteria grow, with or without the plasmid, and they cover the plate.", f"Only cells with the plasmid survive, and {sg_} switches the glowing protein on.", f"Only cells with the plasmid survive, but without {sg_} the glowing protein is not made."][r])
terms1("l66_term", 1, """
restriction enzyme = a protein that cuts DNA at a certain sequence
DNA ligase = an enzyme that joins two pieces of DNA
plasmid = a small ring of DNA that carries genes into bacteria
gel electrophoresis = a method that separates pieces of DNA by their length
PCR = a method that makes many copies of a piece of DNA
CRISPR–Cas9 = a tool that cuts DNA at a place chosen by a guide RNA
DNA sequencing = a method that finds the order of nucleotides
transgenic organism = a living thing with a gene from another species
complementary DNA = DNA that was made on a template of messenger RNA
primer = a short strand from which the copying of DNA begins
""")
deck1("l66_deck", 2, """
Why does DNA move toward the positive electrode in a gel? | Its phosphate groups are negative | Its bases are positive ;; Its sugars are magnetic ;; It is pushed by water only | All pieces have the same charge for each unit of length, so they are sorted by length.
Why are the plasmid and the human gene cut with the same restriction enzyme? | Their ends then fit each other | Their lengths then become equal ;; Their genes then turn into RNA ;; Their strands then separate completely | Complementary sticky ends join, and ligase closes them.
Why can bacteria make human insulin? | The genetic code is the same in both | Bacteria have a pancreas ;; Human insulin is a bacterial protein ;; Bacteria have the human gene from birth | Their ribosomes read the human gene in the same way.
Why is the polymerase for PCR taken from a bacterium of hot springs? | It is not destroyed at 95 °C | It works only in salty water ;; It needs no nucleotides ;; It cuts DNA at the right place | An ordinary polymerase would have to be added in every cycle.
Why does a plasmid for work with genes usually carry resistance to an antibiotic? | To find the cells that took the plasmid in | To make the bacteria larger ;; To protect people from the bacteria ;; To cut the DNA of the bacteria | On a plate with the antibiotic only these cells grow.
In CRISPR–Cas9, what decides where the DNA is cut? | The guide RNA | The ribosome ;; The length of the chromosome ;; The antibiotic | It is complementary to the chosen place.
A gene is cut with Cas9, and the cell joins the ends with the loss of two nucleotides. What is the likely result? | A frameshift that destroys the gene | A longer and stronger protein ;; A copy of the gene on another chromosome ;; No change, because two nucleotides are not read | Genes are switched off this way.
Two people have the same gene, but one of them has lost the site of a restriction enzyme. What is seen in a gel for a linear piece with one such site? | One long piece in place of two short ones | Two long pieces in place of one short ;; No DNA at all ;; Three pieces in place of two | The enzyme does not cut the changed site.
Why is complementary DNA used when a human gene is put into bacteria? | It has no introns | It has more introns ;; It is made of protein ;; It contains all the genes of the person | It is made from finished messenger RNA.
What is the risk when plants with a gene for resistance to a weed killer grow near wild relatives? | The gene may pass to the weeds with pollen | The weeds may turn into bacteria ;; The plants may lose all their genes ;; The soil may become resistant | Close relatives can cross.
""")
facts1("l66_fact", 1, "biotechnology", """
+ Restriction enzymes cut DNA at certain sequences.
+ Short pieces of DNA move farther in a gel.
+ PCR doubles the amount of DNA in each cycle.
+ Plasmids can carry foreign genes into bacteria.
+ Ligase joins pieces of DNA.
+ Cas9 cuts DNA at the place shown by a guide RNA.
+ DNA of a crime scene can be compared by the lengths of its repeats.
- Long pieces of DNA move farther in a gel.
- Ligase cuts DNA at certain sequences.
- PCR makes proteins from amino acids.
- All bacteria take in a plasmid after a heat shock.
- DNA moves toward the negative electrode.
- Identical twins have different DNA profiles at every place.
- A restriction enzyme cuts DNA at random places.
""")
