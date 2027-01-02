"""AP Psychology, part 1: helpers (situations, experiments, correlations) and unit 1. English only. The scope follows the 2024 course description with its corrections."""
from .core import *
from .bio_ap import lines, semi, up, deck1, facts1, terms1
from .env import trend1, order1
import zlib
def keep(k, j, h=None): return f"{k}{j}" + ("~" if (j if h is None else h) % 3 == 2 else "")   # every third card is kept for the mocks, see core.held
def case1(name, level, terms, text, q="Which concept does this situation show best?", ask="Which situation is the best example of this: {}?", near=False):
    """group : situation ;; situation. The meaning of the group comes from the terms, or stands after it: group = meaning : ...
    Groups with the same mark (group ^a) never meet in one question. near: the wrong choices are the neighbors in the list."""
    D = dict(lines(terms, 2, " = ")); gs = []
    for ln in text.strip().splitlines():
        a, b = ln.split(" : ", 1); a, _, m = a.partition(" ^"); a, _, d = a.partition(" = "); a = a.strip(); gs.append((a, d.strip() or D[a], set(m.split()), semi(b)))
    items = [(i, s) for i, g in enumerate(gs) for s in g[3]]; assert len({s for _, s in items}) == len(items) and len(gs) > 3, name
    for s in (x for _, x in items): assert s[-1] in ".?!”" and len(s) < 420, s
    @tpl(name, level)
    def _(R):
        j, w = R.randrange(len(items)), R.randrange(2); i, s = items[j]; g, d, m, _s = gs[i]; o = [k for k in range(len(gs)) if k != i and not gs[k][2] & m]
        if near: o = sorted(o, key=lambda k: (abs(k - i), k))[:5]
        if len(o) < 3: return None
        o = R.sample(o, 3); why = f"{up(g)}: {d}" + ("" if d[-1] in ".?!" else "."); k = keep(f"{name}{'ab'[w]}", j)
        if w == 0: return mc(f"{s}\n\n{q}", up(g), [up(gs[x][0]) for x in o], why, key=k)
        return mc(ask.replace("{}", g), s, [R.choice(gs[x][3]) for x in o], why, key=k)
def expt1(name, level, text):
    """story | independent variable | dependent variable | how it is measured | comparison group (“= ” in front: not a real control) | experimental group | a flaw: “Suppose that …” | who took part"""
    rows = lines(text, 8)
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(rows)); s, a, b, op, c, e, flaw, who = rows[i]; h = zlib.crc32(f"{name}{i}".encode()); w = R.choice([0, 1, 2, 3, 4, 5, 6, 7 + h % 4, 7 + (h // 7 + 1) % 4]); s += "\n\n"; k = keep(f"{name}{'abcdefghijk'[w]}", 3 * i + w, w + h)
        if w == 5 and c.startswith("= "): return None   # two equal versions: neither of them is a control
        if w == 0: return mc(s + "What is the independent variable?", up(a), [up(b), up(op), f"The choice of {who} as participants"], f"The independent variable is what the researchers change on purpose: {a}. The dependent variable is what they measure: {b}.", key=k)
        if w == 1: return mc(s + "What is the dependent variable?", up(b), [up(a), "The random assignment to the groups", f"The choice of {who} as participants"], f"The dependent variable is the result that is measured: {b}. The independent variable is {a}.", key=k)
        if w == 2: return mc(s + f"Which is the operational definition of {b} in this study?", up(op), [f"The belief of the researchers that {a} matters", f"What people usually mean when they speak about {b}", "The way in which the participants were divided into groups"], f"An operational definition says exactly how a variable is measured, so that others can repeat the study. Here it is {op}.", key=k)
        if w == 3: return mc(s + "What makes this study an experiment?", f"The researchers manipulate {a} and assign the participants to the groups at random", [f"The researchers measure {b} with numbers", f"The researchers chose {who} as participants", f"The researchers had a hypothesis about {a} and {b} before they began to collect data"], "Only an experiment has a manipulated variable and random assignment. Measurements, hypotheses, and chosen participants occur in other kinds of research too.", key=k)
        if w == 4: return mc(s + f"Suppose that {flaw}. Why is this a problem?", f"It is a confounding variable that could explain a difference in {b}", [f"It changes the operational definition of {b}", "It turns the experiment into a case study", "It makes the sample too large for the analysis"], f"If the groups differ in anything besides {a}, no one can tell which of the two differences caused the result.", key=k)
        if w == 5: return mc(s + "Which group is the comparison (control) group?", up(c), [up(e), "Both groups together", "Animals that were not used in the study" if who in ("mice", "rats", "dogs", "pigeons", "chicks") else f"The {who} who refused to take part"], f"The comparison group shows what happens without the change that is being tested. The experimental group is this one: {e}.", key=k)
        if w == 6: return mc(s + "Which hypothesis does this study test?", f"{up(a)} has an effect on {b}", [f"{up(b)} has an effect on {a}", f"{up(a)} cannot be measured", f"All {who} are alike in {b}"], "A hypothesis names the cause that is manipulated and the effect that is measured, and the results can show that it is false.", key=k)
        if w == 7: return mc(s + "Why are the participants assigned to the groups at random?", "So that the groups are alike on average before the study begins", ["So that the results can be generalized to all people", "So that the participants do not find out the hypothesis of the researchers", f"So that {b} can be measured without mistakes"], "Random assignment spreads the differences between people evenly over the groups. Random sampling is something else: it makes the sample similar to the population.", key=k)
        if w == 8: return mc(s + "The difference between the groups is statistically significant. What may the researchers conclude?", "A difference this large is unlikely to be due to chance alone", [f"{up(a)} changes {b} in every single person", "The difference is large and important in everyday life", "The study does not have to be repeated by others"], "Statistical significance is about chance. It does not say how large the effect is, and it does not promise the same result for everyone.", key=k)
        if w == 9: return mc(s + "Why should the researchers be careful when they apply the result to all people?", f"Only {who} took part, and other people may differ from them", ["The participants were assigned to the groups at random", f"The researchers measured {b} in all groups in the same way", "The study compared groups instead of describing one person"], "Generalization depends on who was in the sample. The other three points are strengths of the study.", key=k)
        return mc(s + f"The assistants who measure the results do not know who is in which group. What does this prevent?", f"Experimenter bias: their expectations could change how they record {b}", ["Sampling bias: some people had no chance to take part", "Hindsight bias: after the study everyone believes that the result was obvious", "Attrition: participants leave the study before the end"], "If the participants do not know their group either, the study is double-blind.", key=k)
def corr1(name, level, text):
    """story with {r} | first variable | second variable | lowest and highest r | a third variable | more of the first ;; less of the first | more of the second ;; less of the second"""
    rows = [(s, a, b, [round(float(x) * 100) for x in r.split("..")], c, semi(x), semi(y)) for s, a, b, r, c, x, y in lines(text, 7)]
    for r in rows: assert "{r}" in r[0] and len(r[5]) == len(r[6]) == 2, r[0]
    @tpl(name, level)
    def _(R):
        i, w = R.randrange(len(rows)), R.randrange(6); s, a, b, (lo, hi), c, x, y = rows[i]; v = R.randint(lo, hi); k = keep(f"{name}{'abcdef'[w]}", 2 * i + w, w + zlib.crc32(s.encode())); m = abs(v)
        if m in range(28, 33) or m in range(58, 63): return None
        t = s.replace("{r}", f"$r = {'-' if v < 0 else ''}0.{m:02d}$") + "\n\n"; st = "weak" if m < 30 else "moderate" if m < 60 else "strong"; good, bad = (y[0], y[1]) if v > 0 else (y[1], y[0])
        if w == 0: return mc(t + "What kind of research is this?", "Correlational research: two variables are measured, and nothing is manipulated", ["An experiment: two variables are compared, and the more important one is found", "A case study: people are described as individuals", "A meta-analysis: the data of many participants are combined"], "The researchers did not change anything and did not assign anyone to groups. They measured two variables and looked at how they are related.", key=k)
        if w == 1: return mc(t + "What does the correlation coefficient show?", f"{up(x[0])} goes with {good}, and the relationship is {st}", [f"{up(x[0])} goes with {bad}, and the relationship is {st}", f"{up(x[0])} is the proven cause of {good}, and the relationship is {st}", f"{m}% of the participants show {good}"], f"The sign shows the direction: a {'negative' if v < 0 else 'positive'} number means that {'one variable falls as the other rises' if v < 0 else 'both variables rise together'}. The distance from zero shows the strength. A correlation never shows a cause.", key=k)
        if w == 2: return mc(t + f"A newspaper writes that {a} changes {b}. What is wrong with the headline?", "A correlation alone does not show which variable is the cause, or whether either of them is", ["The correlation is not equal to 1, so it shows that the two variables have nothing to do with each other", "The researchers should have calculated the mean instead", "The result would be correct only if the coefficient were positive"], "Correlation does not show causation. The cause may lie in the other direction or in a third variable.", key=k)
        if w == 3: return mc(t + f"How could {c} explain this result, even if {a} has no effect on {b}?", "It could affect both variables, so that they change together", ["It could be the result of the correlation between the two variables", "It could make the sample representative of all people", "It could turn the correlation into an experiment"], f"This is the third-variable problem: {c} may be connected with {a} and with {b} at once.", key=k)
        if w == 4: return mc(t + f"Which study would show best whether {a} affects {b}?", f"An experiment that changes {a} for some participants chosen at random", ["The same survey with ten times as many participants", "A detailed description of one person with an unusual result", "A second and more exact calculation of the coefficient from the same data"], "Only manipulation with random assignment shows cause and effect. Whether such an experiment is possible and ethical is a separate question.", key=k)
        return mc(t + "What is the directionality problem in this study?", f"It is possible that {b} affects {a}, and not the other way around", ["It is not clear whether the coefficient is positive or negative", "The participants may have been tested in the wrong order", f"It is not clear how many participants gave an honest answer about {a} and {b}"], "A correlation is the same in both directions, so it cannot tell the cause from the effect.", key=k)

# ================= 1.1 heredity and environment =================
Y11 = """
heredity = traits and tendencies that are passed on through genes
environment = everything outside the genes that affects a person, such as family, school, and food
natural selection = inherited traits that help survival and reproduction become more common over generations
evolutionary perspective = behavior is explained by the advantage it gave for survival and reproduction
eugenics = the discredited idea of improving humanity by controlling who may have children
twin study = researchers compare how alike identical twins and fraternal twins are
family study = researchers check how often a trait occurs among close and distant relatives
adoption study = researchers compare children with the parents who gave them their genes and with the parents who raised them
identical twins = siblings who come from one fertilized egg and share all their genes
fraternal twins = siblings who are born together but are genetically no closer than other brothers and sisters
heritability = the share of the differences within a group that is linked to differences in genes
genetic predisposition = a higher chance of developing a trait because of one's genes, but not a certainty
gene-environment interaction = the effect of the genes depends on the conditions in which a person lives
"""
terms1("y11_term", 1, Y11)
case1("y11_case", 2, Y11, """
twin study : Researchers find that if one identical twin is very shy, the other usually is too, and that this is less common among fraternal twins. ;; A team asks 300 pairs of siblings born on the same day to solve puzzles, and compares the pairs who share all their genes with the pairs who share half. ;; Scientists measure how similar the anxiety scores are in pairs of identical and in pairs of fraternal siblings.
adoption study : Children who were raised from birth by another family take a vocabulary test, and their scores are compared with those of their biological and their legal parents. ;; Researchers want to know whether the moods of children who grew up away from their birth parents are more like those of their birth parents or of the parents who raised them. ;; A psychologist compares the risk-taking of people with that of the couples who raised them but are not related to them by blood.
family study : Researchers check whether depression is more common among the brothers, parents, and cousins of a patient than among other people. ;; A scientist draws up a tree of relatives and marks everyone who has had panic attacks. ;; Researchers ask how many close and how many distant relatives of people with schizophrenia have the same disorder.
gene-environment interaction = the effect of the genes depends on the conditions in which a person lives : A child with a high genetic risk for depression stays healthy in a calm home, while a child with the same risk falls ill after years of neglect. ;; A boy has inherited the potential to be tall, but he grows up hungry and stays short. ;; A girl with a genetic tendency to be outgoing becomes very sociable after her parents take her to many clubs.
evolutionary perspective : A psychologist explains that people fear snakes more easily than cars because this fear helped our ancestors to survive. ;; A scientist argues that people like sweet food because finding calories was once a matter of life and death. ;; A researcher suggests that babies cry when they are left alone because this kept them close to adults who protected them.
environment ^e : A child who grows up in a home with two languages speaks both of them. ;; Students at a school with a new reading program improve much more than students at the old school nearby. ;; A boy who had never liked books begins to read after he gets a teacher whom he admires.
eugenics : In the early twentieth century some officials forced people with disabilities to be sterilized so that they could not have children. ;; A politician of the 1920s demanded that only “superior” families be allowed to have many children.
""", "Which idea or kind of research does this describe best?", "Which description fits this best: {}?")
VIEW = """
biological = the approach that looks at genes, the brain, and chemical processes in the body
behavioral = the approach that explains actions by learned associations, rewards, and punishments
cognitive = the approach that looks at thoughts, beliefs, and the way people process information
humanistic = the approach that stresses free choice, personal growth, and the need to be accepted
psychodynamic = the approach that looks for unconscious conflicts and the influence of early childhood
sociocultural = the approach that looks at the influence of culture, norms, and other people
evolutionary = the approach that asks how a behavior helped survival and reproduction
"""
case1("y11_view", 2, VIEW, """
biological : A doctor explains a patient's low mood by the levels of serotonin in the brain. ;; A researcher looks for genes that make people more likely to be anxious. ;; A psychologist says that a teenager is aggressive because of an overactive amygdala.
behavioral : A therapist says that a girl is afraid of dogs because a loud bark was once paired with pain. ;; A teacher explains that a boy jokes in class because everyone rewards him with laughter. ;; A psychologist says that a student studies hard because good grades have always been followed by praise.
cognitive : A therapist says that a woman is sad because she interprets every small mistake as proof that she is worthless. ;; A psychologist explains anger by the belief that others insult us on purpose. ;; A researcher asks how the way people remember an exam affects their plans for the next one.
humanistic : A counselor says that a student is unhappy because the student is not living up to his or her own potential. ;; A psychologist explains that people grow when they are accepted without conditions. ;; A therapist stresses that each client is free to choose a path and is able to change.
psychodynamic : A therapist says that a man's fear of closeness comes from a conflict in early childhood that he is not aware of. ;; A psychologist thinks that a slip of the tongue shows a hidden wish. ;; A therapist explains a woman's anger at her boss by feelings toward her father that she has pushed out of awareness.
sociocultural : A researcher explains that people in one country avoid eye contact because there it is seen as rude. ;; A psychologist says that teenagers dress alike because of the norms of their group. ;; A scientist compares how grief is shown in three different cultures.
evolutionary : A psychologist says that we like sweet food because calories were once rare and vital. ;; A researcher explains the fear of heights by its value for the survival of our ancestors. ;; A scientist says that parents protect their children because this passes on their genes.
""", "Which perspective in psychology does this explanation fit best?", "Which explanation fits this perspective best: {}?")
deck1("y11_deck", 3, """
Identical twins raised apart turn out to be very similar in their temperament. What does this suggest? | Genes have a strong influence on temperament | Temperament is learned only from parents ;; The twins must have met in secret ;; The environment has no influence on any trait | The twins share genes but not a home, so the similarity points to heredity. It does not show that the environment never matters.
Adopted children are more like their adoptive parents in religious beliefs than like their birth parents. What does this suggest? | The home in which a child grows up shapes religious beliefs | Nobody can influence what a child believes ;; Adoption changes the genes of a child ;; The religious beliefs of children come from the genes of their birth parents | Adoptive parents share the environment with the child, but not the genes.
In a twin study the similarity of identical twins is 0.50 and that of fraternal twins is 0.48. What does this suggest about the trait? | Genes explain little of the differences, because both kinds of twins are equally alike | Genes explain nearly all of the differences between people ;; The environment plays no part in this trait, because the twins shared their parents ;; The fraternal twins were in fact identical | If genes were important, identical twins would be much more alike than fraternal twins.
Why do twin studies compare identical with fraternal twins, and not only look at identical ones? | Both kinds grow up together, but they differ in how many genes they share | Identical twins share only half of their genes, so they need to be compared with others ;; Fraternal twins share all their genes ;; Fraternal twins are raised in different homes | The family is similar for both kinds of pairs, so a greater likeness of identical twins points to genes.
A critic says that identical twins are also treated more alike by others than fraternal twins. Why is this a problem for twin studies? | The greater similarity of identical twins may partly come from their environment | It shows that identical twins do not share more genes than fraternal twins do ;; It means that fraternal twins are not siblings ;; It proves that heredity has no effect | The method assumes that both kinds of twins have equally similar surroundings.
The heritability of height in a group is 80%. What does this mean? | About 80% of the differences in height within this group are linked to genetic differences | About 80% of the height of each person in the group comes from genes and 20% from food ;; 80% of the people in the group are tall ;; A child will have 80% of the height of the parents | Heritability describes differences within a group. It says nothing about one person.
All children of a village eat and live in the same way. What happens to the heritability of height there? | It is high, because the environment hardly differs | It is zero, because all live in the same way ;; It is low, because food is important ;; It cannot be higher than 50% | If the environment is the same for all, the differences that remain come mostly from genes.
A reporter writes: “Scientists have found the gene for aggression, so violent people cannot change.” Which reply is best? | Genes raise or lower the chance of a behavior, and the environment matters as well | Genes never have any influence on behavior ;; Behavior that is influenced by genes stays the same in every environment ;; Only the evolutionary perspective can answer this | A predisposition is not a destiny.
Why did psychologists reject eugenics? | It misused ideas about heredity to discriminate against people and ignored the environment | It claimed that the environment explains everything about people and that heredity has no effect ;; It was based on twin studies with too few twins ;; It denied that natural selection exists | Eugenics led to forced sterilization and other violations of human rights.
How would an evolutionary psychologist explain why disgust at rotten food is found everywhere in the world? | People who avoided spoiled food were more likely to survive and have children | Parents everywhere punish children who eat spoiled food ;; Every culture has invented the same rule by chance, and nature has nothing to do with it ;; Each person decides freely what is disgusting | This approach looks for an advantage for survival or reproduction.
""")
facts1("y11_fact", 1, "heredity and environment", """
+ Identical twins share all their genes.
+ Most psychological traits are influenced by many genes and by the environment.
+ Adoption studies help to separate the effects of genes from the effects of the home.
+ A genetic predisposition raises the chance of a disorder but does not make it certain.
+ Nurture includes food, family, school, and culture.
+ Traits that help survival and reproduction become more common through natural selection.
+ Fraternal twins can be of different sexes.
+ The same gene can have different effects in different surroundings.
- Fraternal twins share all their genes.
- Each trait is caused either only by genes or only by the environment.
- Adopted children share their genes with the parents who raise them.
- A genetic predisposition means that a disorder will certainly develop.
- Nature means the influence of family and school.
- Natural selection favors traits that make reproduction less likely.
- Heritability tells how much of one person's trait comes from genes.
- The evolutionary perspective studies only how children learn from rewards.
""")
corr1("y11_corr", 2, """
Researchers measure the anxiety of 400 mothers and of their teenage children with the same questionnaire. They find {r}. | the anxiety of a mother | the anxiety of her child | 0.34..0.56 | a stressful home | higher anxiety of the mother ;; lower anxiety of the mother | higher anxiety of the child ;; lower anxiety of the child
Researchers ask 600 parents how often they read to their children, and test the vocabulary of the children. They find {r}. | reading aloud | the vocabulary of a child | 0.34..0.57 | the education of the parents | more reading aloud ;; less reading aloud | a larger vocabulary ;; a smaller vocabulary
Researchers measure how crowded the homes of 500 children are and how well the children can concentrate. They find {r}. | crowding at home | the concentration of a child | -0.56..-0.34 | the income of the family | more crowding ;; less crowding | better concentration ;; worse concentration
""")
trend1("y11_trend", 3, """
Researchers measured how similar people are in extraversion. The table shows the correlation within pairs. | pair | - | identical twins, fraternal twins, siblings, strangers | correlation | - | 0.51, 0.20, 0.18, 0.01 | The more genes two people share, the more alike they are in this trait | Brothers and sisters are as alike as identical twins ;; People who share no genes are the most alike ;; The similarity is the same in all pairs | Genes influence extraversion, because identical twins share all of them | Extraversion is learned only at school ;; Fraternal twins are raised in separate homes ;; Extraversion does not differ between people | The correlation is greatest for the pairs with the greatest genetic similarity. It is below 1, so the environment matters too.
Researchers compared adopted teenagers with their two sets of parents. The table shows the correlation of the test scores for vocabulary at different ages. | age | years | 4, 7, 12, 16 | correlation with the adoptive parents | - | 0.28, 0.20, 0.11, 0.05 | The similarity with the adoptive parents becomes smaller with age | The similarity with the adoptive parents grows with age ;; The similarity does not depend on age ;; Teenagers are the most like their adoptive parents | The influence of the shared home becomes weaker when children grow older and choose their own surroundings | Children lose their genes as they grow up ;; Adoptive parents share their genes with young children ;; Older children no longer have a vocabulary | Adoptive parents and children share a home, but not genes. This similarity therefore shows the effect of the shared environment.
""")

# ================= 1.2 nervous system =================
Y12 = """
central nervous system = the brain and the spinal cord
peripheral nervous system = all the nerves that connect the brain and the spinal cord with the rest of the body
somatic nervous system = the part that controls voluntary movements of the skeletal muscles and brings information from the senses
autonomic nervous system = the part that controls the inner organs without our will
sympathetic nervous system = the part that prepares the body for action in danger or stress
parasympathetic nervous system = the part that calms the body and saves energy after stress
spinal cord = the bundle of nerves in the backbone that links the brain with the body
reflex arc = the short path of a simple automatic response, which does not wait for the brain
sensory neuron = a cell that carries information from the senses toward the spinal cord and the brain
motor neuron = a cell that carries commands from the spinal cord or the brain to the muscles
interneuron = a cell within the brain or the spinal cord that links other neurons
fight-flight-freeze response = the automatic reaction to a threat, in which the heart beats faster and digestion slows down
"""
terms1("y12_term", 1, Y12)
case1("y12_case", 1, Y12, """
sympathetic nervous system ^a : A dog suddenly jumps at Ana, and her heart begins to race. ;; Just before a speech Omar's mouth becomes dry and his pupils widen. ;; A driver almost has an accident, and his hands begin to sweat. ;; A runner hears the starting gun, and her breathing speeds up before she moves.
parasympathetic nervous system ^a : An hour after an exam Li's heartbeat slows down, and she begins to feel hungry. ;; After a scary movie a boy's breathing becomes calm again, and digestion goes on. ;; A woman rests after dinner, and her pulse becomes slower. ;; The danger is over, and the pupils of a hiker become small again.
somatic nervous system : Maya decides to raise her hand in class. ;; A pianist moves his fingers over the keys. ;; A boy kicks a ball toward the goal. ;; Nerves bring the feeling of a soft blanket from the skin toward the spinal cord.
central nervous system : After an accident a man has an injury of the spinal cord. ;; A scan shows a small tumor in the left half of the brain. ;; A disease damages nerve cells in the brain itself.
reflex arc ^r : Sam pulls his hand away from a hot pan before he feels the pain. ;; A doctor taps a knee, and the lower leg moves by itself. ;; A girl steps on a nail, and her foot jerks up at once.
""", "Which part of the nervous system or process is this about?", "Which situation shows the work of this best: {}?")
case1("y12_kind", 2, Y12, """
sensory neuron : A cell in the finger reports to the spinal cord that the pan is hot. ;; A cell brings the message about a loud sound from the ear toward the brain. ;; A patient can move his arm, but he does not feel touch on it, because one type of cell is damaged.
motor neuron : A cell tells the muscles of the arm to pull the hand away. ;; A patient feels a touch on the leg but cannot move it, because one type of cell is damaged. ;; A cell carries the command of the brain to the muscles of the face.
interneuron : In the spinal cord a cell takes the message from one neuron and hands it over to another one. ;; A cell lies entirely within the brain and connects two other cells. ;; In a knee-jerk reflex with a link in the middle, a cell of the spinal cord joins the incoming and the outgoing path.
glial cell = a cell that supports, feeds, and insulates neurons and removes waste : A cell wraps a neuron in an insulating layer and does not send commands to muscles. ;; A cell cleans up waste between the nerve cells of the brain. ;; A cell brings nutrients to nerve cells and holds them in place.
""", "Which type of cell is this about?", "Which description fits this type of cell: {}?")
case1("y12_fine", 3, Y12, """
sympathetic nervous system : A medicine has the side effects of a fast heartbeat, wide pupils, and poor digestion. It increases the activity of one branch of the nervous system. ;; A lie detector records sweating and a faster pulse when a person is nervous. ;; A hormone of stress makes the liver release sugar for the muscles, and the stomach almost stops working.
parasympathetic nervous system : A drug slows the heart and makes the mouth water. It increases the activity of one branch of the nervous system. ;; Slow breathing helps a patient with panic attacks, because it strengthens one branch of the nervous system. ;; A cat purrs in the sun, and its stomach and intestines are working at full speed.
somatic nervous system : A disease makes it impossible to walk or write on purpose, but the heart and the stomach work well. ;; After an injury of a nerve in the arm a man cannot grip a pen, although his brain and spinal cord are healthy.
interneuron : A poison blocks only the cells that lie between the incoming and the outgoing neurons of the spinal cord, and the withdrawal reflex disappears. ;; A researcher looks for the cells of a reflex that never leave the spinal cord.
reflex arc : A patient's brain is cut off from the lower part of the spinal cord, but the leg still pulls back from a pinprick. ;; A hand leaves the flame first, and the person says “ouch” a moment later.
""", "Which answer fits this description best?", "Which description fits this best: {}?", near=True)
deck1("y12_deck", 2, """
Why does a hand move away from a hot stove before the person feels pain? | The spinal cord sends the command to the muscles before the message reaches the brain | The brain sends the command first, and the spinal cord only reports what has already happened ;; The brain decides faster than the spinal cord ;; The autonomic nervous system moves the arm | In a reflex arc the path through the spinal cord is shorter than the path to the brain.
Which change is caused by the sympathetic nervous system? | The heart beats faster | The pupils become smaller ;; Digestion speeds up ;; Breathing slows down | It prepares the body for fight or flight. The other three changes belong to rest.
Which change is caused by the parasympathetic nervous system? | Digestion becomes more active | The pupils widen ;; The heart beats faster and harder ;; The palms sweat | It restores a calm state and saves energy.
What is the correct path of a message in the withdrawal reflex? | Sensory neuron, interneuron, motor neuron | Motor neuron, interneuron, sensory neuron ;; Interneuron, sensory neuron, motor neuron ;; Sensory neuron, motor neuron, interneuron | The message comes in from the skin, is passed on in the spinal cord, and goes out to the muscle.
Which pair belongs to the autonomic nervous system? | The sympathetic and the parasympathetic nervous systems | The brain and the spinal cord ;; The somatic and the central nervous systems together ;; The sensory and the motor cortex | Both of them control inner organs, and they have opposite effects.
Which action is controlled mainly by the somatic nervous system? | Writing a letter | Digesting lunch ;; The beating of the heart ;; The widening of the pupils | Writing is a voluntary movement of skeletal muscles.
A man's spinal cord is cut in the middle of the back. Which change is the most likely? | He cannot feel or move his legs | He cannot understand speech ;; He loses his long-term memory ;; He no longer hears high tones | The path between the brain and the legs is broken. The brain itself is not damaged.
A student says: “The autonomic nervous system moves my fingers when I type.” What is the mistake? | Typing is voluntary, so the somatic nervous system controls it | Typing is a reflex, so the brain takes no part in it ;; Fingers are moved only by hormones ;; Typing is controlled by the parasympathetic nervous system | The autonomic nervous system works without our will.
Why is long-lasting stress harmful for digestion? | The sympathetic nervous system slows digestion down while it is active | The parasympathetic nervous system stops the heart while the stress lasts ;; The somatic nervous system moves the stomach ;; The spinal cord no longer sends signals | The body uses its energy for muscles and the heart, and not for digestion.
Which part belongs to the peripheral nervous system? | A nerve between the spinal cord and the foot | The cerebellum ;; The lower part of the spinal cord in the back ;; The frontal lobes | Everything outside of the brain and the spinal cord is peripheral.
""")
facts1("y12_fact", 1, "the nervous system", """
+ The central nervous system consists of the brain and the spinal cord.
+ The somatic nervous system controls voluntary movements.
+ The sympathetic nervous system speeds up the heart.
+ The parasympathetic nervous system calms the body after stress.
+ Motor neurons carry commands to muscles.
+ Some reflexes pass through the spinal cord without waiting for the brain.
+ The autonomic nervous system works without conscious control.
- The central nervous system consists of all the nerves in the arms and legs.
- The somatic nervous system controls the heartbeat.
- The sympathetic nervous system makes digestion faster.
- The parasympathetic nervous system prepares the body for a fight.
- Sensory neurons carry commands to muscles.
- Every reflex needs a decision of the brain.
- The spinal cord belongs to the peripheral nervous system.
""")
expt1("y12_expt", 2, """
Researchers randomly assign 90 adults to breathe slowly or to breathe as usual for ten minutes before a stressful speech. During the speech a sensor records the heart rate of each person. | the way of breathing | the stress response | the heart rate in beats per minute during the speech | the adults who breathe as usual | the adults who breathe slowly | the group with slow breathing gives the speech in a cooler room | adults
Researchers randomly assign 60 students to drink coffee with or without caffeine. Then a machine measures how fast each student presses a button after a light goes on. | the caffeine in the coffee | reaction speed | the time in milliseconds between the light and the press of the button | the students who drink coffee without caffeine | the students who drink coffee with caffeine | the students with caffeine are tested in the morning and the others at night | students
Researchers randomly assign 100 office workers to take a walk or to sit in the break after a hard task. After the break they measure the sweat on the palms. | the activity in the break | the activity of the sympathetic nervous system | the amount of sweat on the palms shown by a sensor | the workers who sit in the break | the workers who take a walk in the break | the workers who walk also get a free lunch | office workers
""")
trend1("y12_trend", 2, """
A student wore a sensor during the day of an important speech. The speech took place at 11:00. | time | - | 9:00, 10:30, 11:00, 11:30, 13:00 | heart rate | beats per minute | 72, 94, 128, 97, 70 | The heart rate was highest during the speech and then returned to its usual level | The heart rate rose during the whole day ;; The heart rate fell during the speech ;; The heart rate was the same before and during the speech | The sympathetic nervous system was active during the speech, and the parasympathetic one calmed the body afterward | The somatic nervous system moved the heart on purpose ;; The parasympathetic nervous system raised the heart rate at 11:00 ;; The spinal cord stopped working during the speech | Danger and stress turn on the sympathetic branch. When the stress is over, the other branch brings the body back to rest.
A doctor measured the production of saliva before, during, and after an oral exam. | time | - | day before, just before, during, hour after | saliva | mL per minute | 0.50, 0.28, 0.16, 0.49 | The mouth produced the least saliva during the exam | The mouth produced the most saliva during the exam ;; Saliva fell steadily from the first to the last measurement ;; The exam did not change the production of saliva | The sympathetic nervous system slows down digestion during stress, and saliva belongs to digestion | The parasympathetic nervous system is the most active during stress ;; The somatic nervous system produces saliva ;; Saliva is controlled by voluntary movements | In stress the body saves energy on digestion, and this is why the mouth feels dry.
""")

# ================= 1.3 neurons =================
Y13 = """
neuron = a cell that receives and sends messages in the nervous system
glial cell = a cell that supports, insulates, and feeds neurons and removes their waste
dendrite = the branched part of a neuron that receives messages
axon = the long fiber that carries the message away from the cell body
myelin sheath = the fatty layer around the axon that makes the message travel faster
synapse = the place where one neuron passes its message on to another
action potential = the brief electrical signal that travels down the axon
resting potential = the state of a neuron that is ready to fire but is not firing
threshold = the lowest level of stimulation that makes a neuron fire
all-or-none principle = a neuron fires with its full strength or does not fire at all
depolarization = the change of charge inside the neuron that starts the firing
refractory period = the short pause after firing in which a neuron cannot fire again
reuptake = the sending neuron takes the leftover neurotransmitter back
agonist = a substance that strengthens the effect of a neurotransmitter
antagonist = a substance that blocks or weakens the effect of a neurotransmitter
reuptake inhibitor = a substance that keeps a neurotransmitter in the synapse longer, because it cannot be taken back
tolerance = the same dose has a weaker effect after repeated use
withdrawal = unpleasant symptoms that appear when a person stops taking an addictive substance
"""
terms1("y13_term", 1, Y13)
CHEM = """
dopamine = the neurotransmitter of reward, attention, and movement
serotonin = the neurotransmitter that regulates mood, sleep, and hunger
norepinephrine = the neurotransmitter of alertness and arousal
glutamate = the main excitatory neurotransmitter, important for learning and memory
GABA = the main inhibitory neurotransmitter, which calms the activity of neurons
endorphins = the body's own painkillers, which also bring pleasure
substance P = the neurotransmitter that passes on signals of pain
acetylcholine = the neurotransmitter of muscle movement, learning, and memory
adrenaline = the hormone that prepares the body for an emergency
leptin = the hormone that signals that the body is full
ghrelin = the hormone that signals hunger
melatonin = the hormone that makes us sleepy in the dark
oxytocin = the hormone of bonding and trust
"""
terms1("y13_chem", 1, CHEM, "Which neurotransmitter or hormone fits this description: {}?", "What is the role of {} in the body?")
case1("y13_body", 2, CHEM, """
dopamine : A man's hands shake, and he moves slowly, because the cells that make one neurotransmitter are dying. He has Parkinson's disease. ;; A gambler feels a rush of pleasure after each win, and wants to play again. ;; A theory explains the hallucinations in schizophrenia by too much activity of one neurotransmitter.
serotonin : A doctor prescribes a medicine against depression that keeps one neurotransmitter in the synapse longer and improves mood, sleep, and appetite. ;; A patient with low levels of one neurotransmitter is sad, sleeps badly, and has lost the desire to eat.
GABA : A medicine against anxiety strengthens the neurotransmitter that quiets other neurons. ;; In epilepsy neurons fire without control, because the main inhibitory neurotransmitter is too weak. ;; Alcohol slows down thinking and movement, because it strengthens the main calming neurotransmitter.
endorphins : A marathon runner feels little pain and is almost happy after 35 km. ;; A soldier is wounded but notices the pain only later. ;; After a hard workout a girl feels a natural “high”.
substance P : Nerves from a cut finger release the substance that carries the message of pain. ;; A cream blocks the neurotransmitter that reports pain, and a sore knee hurts less.
acetylcholine : A poison blocks the messages from neurons to muscles, and the animal cannot move. ;; A patient with Alzheimer's disease has lost many of the neurons that use the neurotransmitter of memory and movement. ;; In myasthenia gravis the muscles get tired quickly, because their receptors for one neurotransmitter are blocked.
adrenaline : A mother sees her child near a busy road, and strength shoots through her body. ;; A climber slips, and a hormone speeds up the heart and sends blood to the muscles.
leptin : After a large meal a hormone tells the brain that there is enough energy stored. ;; Mice that cannot make one hormone never feel full and become very heavy.
ghrelin : An empty stomach releases a hormone, and a student cannot stop thinking about lunch. ;; Before dinner one hormone rises in the blood and makes a person hungry.
melatonin : The bright screen of a phone at night lowers one hormone, and a girl cannot fall asleep. ;; When it gets dark, a hormone rises and makes a person sleepy.
oxytocin : A mother holds her newborn baby, and a hormone strengthens their bond. ;; A hug from a close friend releases a hormone that raises trust.
glutamate : During learning one neurotransmitter excites neurons and strengthens the connections between them. ;; Too much of the main excitatory neurotransmitter can overstimulate the brain and even damage cells.
""", "Which neurotransmitter or hormone is most closely involved?", "Which situation is connected with this substance: {}?")
DRUG = """
stimulant = a drug that increases neural activity
depressant = a drug that decreases neural activity
hallucinogen = a drug that distorts perception and thinking
opioid = a drug that relieves pain and acts like the body's own painkillers
"""
case1("y13_drug", 1, DRUG, """
stimulant : Caffeine keeps a student awake before an exam. ;; After taking cocaine a person's heart races, and the person talks without stopping. ;; A substance makes neurons fire more often and lowers the need for sleep.
depressant : Alcohol slows a driver's reactions. ;; A substance makes breathing slower and speech unclear, because neurons fire less. ;; After a few drinks a man becomes sleepy and loses his balance.
hallucinogen : After smoking marijuana a person feels that time passes more slowly and that colors are different. ;; A substance makes a person see patterns that are not there.
opioid : After an operation a patient gets morphine, and the strong pain disappears. ;; Heroin acts on the same receptors as endorphins and brings relief from pain.
""", "Which type of psychoactive drug is this?", "Which description fits this type of drug: {}?")
case1("y13_case", 3, Y13, """
all-or-none principle : A stronger touch does not make a single neuron fire more strongly. It only makes it fire more often. ;; A neuron gets just enough stimulation, and its signal is exactly as strong as after a much stronger stimulus. ;; A teacher compares the firing of a neuron with the flush of a toilet: pressing the handle harder does not change it.
refractory period : Right after firing a neuron does not react to a new stimulus for a few milliseconds. ;; A teacher compares a neuron with a toilet whose tank has to fill up before it can be flushed again.
threshold : A very light touch stimulates a neuron, but the stimulation is too weak to make it fire. ;; A neuron receives several excitatory messages that together are just enough to start an action potential.
reuptake : After the message has been passed on, the leftover serotonin returns to the neuron that released it. ;; The synapse is cleared, because the sending neuron collects the molecules that were not used.
reuptake inhibitor : A medicine blocks the way back into the sending neuron, so serotonin stays in the synapse longer. ;; Cocaine keeps dopamine in the synapse, because it cannot return to the cell that released it.
agonist ^g : A drug fits into the receptors for endorphins and has the same effect as they do. ;; Nicotine acts on the receptors for acetylcholine and makes the neurons fire. ;; A medicine against anxiety makes the effect of GABA stronger.
antagonist ^g : A drug sits in the receptors for dopamine and keeps dopamine out. ;; The poison curare takes the places of acetylcholine at the muscles, and the animal is paralyzed. ;; A medicine blocks the receptors of an excitatory neurotransmitter, and the neurons fire less.
tolerance : A man needs three cups of coffee for the effect that one cup used to have. ;; A patient's painkiller no longer helps at the old dose.
withdrawal : A woman stops drinking coffee and has a headache for two days. ;; A person who has given up an opioid sweats, shakes, and cannot sleep.
myelin sheath : In multiple sclerosis the insulation of the axons is destroyed, and the messages become slow or get lost. ;; A baby's movements become faster and more exact as its axons get a fatty cover.
""", "Which term fits this best?", "Which description fits this term: {}?", near=True)
order1("y13_order", 2, """
the steps of neural transmission | the dendrites receive a message ; the threshold is reached ; an action potential travels down the axon ; neurotransmitters are released into the synapse ; the neurotransmitters bind to receptors of the next neuron ; the leftover neurotransmitters are taken back | The message is electrical within a neuron and chemical between neurons.
the states of one neuron during firing | resting potential ; stimulation reaches the threshold ; depolarization ; refractory period | After the refractory period the neuron returns to its resting potential and can fire again.
""")
deck1("y13_deck", 2, """
How does a neuron tell the brain that a stimulus is strong? | It fires more often, and more neurons fire | Each action potential becomes larger and lasts longer ;; The message travels faster along the axon ;; The axon becomes thicker | By the all-or-none principle the size of one action potential never changes.
In multiple sclerosis the myelin sheath is damaged. What is the result? | Messages travel slowly or do not arrive, and movement becomes difficult | Neurons release too many endorphins, and the person no longer feels any pain ;; The brain produces too many endorphins ;; The synapses become wider | Myelin insulates the axon and makes the signal fast.
What does an inhibitory neurotransmitter do? | It makes the next neuron less likely to fire | It destroys the next neuron ;; It makes the next neuron more likely to fire ;; It turns into a hormone | GABA is the main example. Excitatory neurotransmitters have the opposite effect.
How do most medicines of the SSRI type act against depression? | They block the reuptake of serotonin | They destroy the receptors for serotonin ;; They turn serotonin into dopamine ;; They stop the action potential | More serotonin stays in the synapse and can bind to the receptors.
How do hormones differ from neurotransmitters? | They travel through the blood and usually act more slowly | They work only inside of the brain ;; They act only on the nearest neuron and disappear at once ;; They never influence behavior | Neurotransmitters cross a tiny gap between neurons, and hormones can reach distant organs.
Why can an overdose of an opioid together with alcohol be deadly? | Both slow down neural activity, and breathing can stop | Both are stimulants and make the heart race ;; They cancel each other, and the person feels pain ;; Together they turn into a hallucinogen | Each of them lowers the activity of the centers that keep us breathing.
What is the difference between tolerance and withdrawal? | Tolerance is a weaker effect of the same dose, and withdrawal is the symptoms after stopping | Tolerance is the symptoms after stopping, and withdrawal is a weaker effect of the same dose ;; Tolerance occurs with coffee only, and withdrawal with alcohol only ;; They are two names for the same thing | Both can be signs of addiction.
The receptors of a muscle are blocked by the body's own antibodies, and the muscle gets weak. Which disorder is it, and which neurotransmitter is concerned? | Myasthenia gravis, acetylcholine | Multiple sclerosis, GABA ;; Parkinson's disease, substance P ;; Schizophrenia, glutamate | Acetylcholine carries the commands from motor neurons to muscles.
What is the work of glial cells? | They support, feed, and insulate neurons and remove waste | They carry messages from the sense organs to the brain ;; They store long-term memories ;; They release hormones into the blood | They are as important as neurons, although they do not send the main messages.
A drug makes it harder for a neuron to reach its threshold. What is the most likely effect? | The neuron fires less often | The neuron fires with weaker action potentials ;; The neuron fires all the time ;; The neuron turns into a glial cell | The signal is always of full size, but it starts less often.
""")
facts1("y13_fact", 1, "neurons and neurotransmitters", """
+ Dendrites receive messages from other neurons.
+ An action potential always has the same strength in one neuron.
+ Neurotransmitters cross the gap between two neurons.
+ GABA makes neurons less likely to fire.
+ Myelin makes the signal in the axon faster.
+ Caffeine is a stimulant.
+ Alcohol is a depressant.
+ Endorphins reduce pain.
- The axon receives messages and the dendrites send them.
- A stronger stimulus makes an action potential larger.
- Messages between neurons are always electrical.
- Glutamate is the main inhibitory neurotransmitter.
- Myelin stops the signal in the axon.
- Caffeine is a depressant.
- Alcohol increases the activity of all neurons.
- Ghrelin is released when the stomach is full.
""")
expt1("y13_expt", 2, """
Researchers randomly assign 120 adults to sniff a spray with oxytocin or a spray with salt water. Then each adult plays a game and decides how much money to give to a stranger. | the content of the spray | trust | the amount of money given to the stranger | the adults who sniff salt water | the adults who sniff oxytocin | the adults with oxytocin meet the stranger before the game and the others do not | adults
Researchers randomly assign 80 mice to get a substance that blocks dopamine or an injection of water. Then they count how often each mouse presses a lever for sugar. | the substance that the mice get | the motivation to get a reward | the number of times a mouse presses the lever | the mice that get water | the mice that get the substance | the mice with the substance were fed just before the test and the others were not | mice
""")
trend1("y13_trend", 2, """
Volunteers drank the same amount of coffee every morning. On several days researchers measured how much the coffee raised their alertness. | day | - | 1, 7, 14, 28 | rise in alertness | points | 30, 21, 14, 9 | The same amount of coffee had a weaker and weaker effect | The coffee had a stronger effect with every week ;; The effect was the same on all days ;; Alertness fell below its level without coffee | Tolerance developed: the brain adapted to the substance | Withdrawal set in, because the volunteers had stopped drinking coffee ;; The coffee contained less caffeine every day ;; Caffeine turned from a stimulant into a depressant | The dose stayed the same and the effect became smaller. This is tolerance.
Blood samples were taken from a volunteer in a quiet, dim room. | time | - | 18:00, 21:00, 0:00, 3:00, 7:00 | melatonin in the blood | pg/mL | 6, 28, 61, 72, 15 | Melatonin is high at night and low in the morning and early evening | Melatonin is the highest in the early evening ;; Melatonin stays the same for 24 hours ;; Melatonin falls during the night and rises in the morning | Darkness raises melatonin, which makes a person sleepy | Hunger raises melatonin, which makes a person eat ;; Melatonin is released when a person wakes up and moves ;; Light raises melatonin, which keeps a person awake | The hormone follows the rhythm of day and night.
""")

# ================= 1.4 the brain =================
Y14 = """
medulla = the part of the brain stem that controls breathing and the heartbeat
reticular activating system = a network in the brain stem that keeps us alert and awake
cerebellum = the part at the back of the brain that coordinates movement and balance
thalamus = the relay station that sends messages of the senses to the cortex
hypothalamus = the small structure that regulates hunger, thirst, and body temperature and directs the pituitary gland
pituitary gland = the gland in the brain that releases hormones and directs other glands
hippocampus = the structure that forms new conscious memories
amygdala = the structure that deals with fear and aggression
corpus callosum = the thick band of fibers that connects the two hemispheres
occipital lobes = the lobes at the back of the brain that process vision
temporal lobes = the lobes at the sides of the brain that process hearing and language
parietal lobes = the lobes near the top and back that process touch and combine information
frontal lobes = the lobes behind the forehead that plan, judge, and control movement
motor cortex = the strip at the rear of the frontal lobes that controls voluntary movement
somatosensory cortex = the strip at the front of the parietal lobes that receives touch from the body
Broca's area = the area, usually in the left frontal lobe, that produces speech
Wernicke's area = the area, usually in the left temporal lobe, that understands speech
plasticity = the ability of the brain to change, to build new connections, and to make up for damage
"""
terms1("y14_term", 1, Y14, "Which part or feature of the brain fits this description: {}?", "What is this: {}?")
case1("y14_case", 2, Y14, """
medulla : After an injury at the base of the skull a man can no longer breathe without a machine. ;; An overdose of a drug slows down the part of the brain that keeps the heart beating.
cerebellum : A gymnast suddenly cannot keep her balance on the beam. ;; A man walks as if he were drunk, although he has had no alcohol, and he cannot touch his nose with his finger. ;; After a stroke a typist's fingers no longer work together smoothly.
hypothalamus : A rat with a tiny lesion never stops eating. ;; A patient's body temperature goes up and down without an infection. ;; After an injury a woman is never thirsty, even on hot days.
hippocampus : After an operation a man remembers his childhood but forgets every new person within minutes. ;; A taxi driver who learns thousands of streets shows growth in one structure of the brain. ;; A patient cannot say what she had for breakfast, but her old memories are complete.
amygdala : A woman with rare brain damage feels no fear of snakes, robbers, or horror movies. ;; A scan shows strong activity in one structure when people look at frightened faces. ;; After a lesion a wild monkey becomes calm and no longer attacks.
thalamus : A patient's eyes and ears are healthy, but the messages are not passed on to the cortex. ;; A small stroke in the middle of the brain disturbs touch, sight, and hearing at once, but not smell.
reticular activating system : A cat falls into a deep coma after a network in its brain stem is damaged. ;; A network in the brain stem wakes a mother when her baby begins to cry.
occipital lobes : A boy falls on the back of his head and sees flashes of light. ;; A woman's eyes are healthy, but after a stroke she cannot see.
frontal lobes : After an accident a careful and polite man becomes impulsive and cannot plan his day. ;; A teenager takes a risk without thinking, because the part of the brain that weighs consequences is still developing.
somatosensory cortex : A surgeon stimulates one strip of the brain, and the patient feels a touch on the hand. ;; After a stroke a man can move his fingers but does not feel a coin in his hand.
motor cortex : A surgeon stimulates one strip of the brain, and the patient's finger moves. ;; After a stroke on the left side a woman cannot move her right arm, although she feels every touch.
""", "Which part of the brain is most likely involved?", "Which case fits this part of the brain best: {}?")
case1("y14_lang", 3, Y14, """
Broca's area : After a stroke a man understands everything, but he can say only single words, and with great effort. ;; A patient knows what she wants to say but cannot form the sentence: “Walk … dog … park.”
Wernicke's area : After a stroke a woman speaks fluently, but her sentences make no sense, and she does not understand questions. ;; A patient hears well, but spoken words sound to him like a foreign language.
corpus callosum : A surgeon cuts a band of fibers so that epileptic seizures can no longer spread from one half of the brain to the other. ;; The word KEY is shown on the left side of the visual field. The patient says that he saw nothing, but his left hand picks out a key.
plasticity : A girl loses a part of her left hemisphere at the age of four, and other areas take over her speech. ;; In people who have been blind since birth, areas that usually process vision react to the touch of Braille. ;; After weeks of practice a stroke patient moves his hand again, because healthy areas have taken over the task.
temporal lobes ^t : A patient with damage at the side of the head has trouble recognizing sounds. ;; A surgeon stimulates an area near the ear, and the patient hears music.
parietal lobes : A woman cannot tell by touch what is in her pocket and gets lost in familiar places. ;; A stroke patient does not notice the left half of the space around him and shaves only the right half of his face.
pituitary gland : A tumor at a small gland below the hypothalamus disturbs several hormones at once. ;; A boy grows much too fast because a gland in the brain releases too much of a hormone.
""", "Which answer fits this case best?", "Which case fits this best: {}?")
TOOL = """
EEG = electrodes on the scalp record the electrical waves of the brain
fMRI = a scan shows which areas use more oxygen during a task
case study = one person or a small group is described in great detail
lesioning = a part of the brain is destroyed on purpose, usually in animals or as a treatment, to see the effect
"""
case1("y14_tool", 2, TOOL, """
EEG : Researchers put a cap with electrodes on sleeping volunteers and watch the waves change from stage to stage. ;; A doctor records the electrical activity of the brain to find out whether a patient has epilepsy. ;; Researchers want to know to the millisecond when the brain reacts to a sound.
fMRI : People lie in a scanner and do math, and a picture shows which areas use more oxygen. ;; Researchers want to see exactly where in the brain the activity grows when people look at faces.
case study : For many years researchers describe one man who lost his memory after an operation. ;; A doctor writes about the changed personality of a railroad worker after an iron rod went through his head.
lesioning : Researchers destroy a tiny area in the brain of rats and watch how their eating changes. ;; A surgeon removes a small piece of tissue that causes seizures, and the changes in behavior are recorded.
""", "Which method of brain research is this?", "Which example fits this method: {}?")
SPLIT = [("right", "left"), ("left", "right")]
@tpl("y14_split", 3)
def _(R):
    o = R.choice(["spoon", "key", "ball", "ring", "pen", "apple", "cup", "comb", "coin", "brush"]); p = R.choice([x for x in ["fork", "hat", "nail", "egg", "book", "shoe", "leaf", "bell"]]); w = R.randrange(4); s = f"A patient has had the corpus callosum cut. The patient looks at a point in the middle of a screen. The word {p.upper()} appears for a moment on the left and the word {o.upper()} on the right. Speech is in the left hemisphere.\n\n"
    if w == 0: return mc(s + "Which word will the patient say?", o.upper(), [p.upper(), f"{p.upper()} and {o.upper()}", "No word at all"], f"The right side of the visual field is sent to the left hemisphere, and the left hemisphere speaks. It knows only the word {o.upper()}.", key=f"y14s{o}{p}0")
    if w == 1: return mc(s + "Which object will the patient pick out with the left hand without looking?", f"The {p}", [f"The {o}", f"The {p} and the {o}", "An object chosen at random"], f"The left hand is controlled by the right hemisphere. It has seen the left side of the screen, with the word {p.upper()}.", key=f"y14s{o}{p}1")
    if w == 2: return mc(s + "Which object will the patient pick out with the right hand without looking?", f"The {o}", [f"The {p}", f"The {p} and the {o}", "An object chosen at random"], f"The right hand is controlled by the left hemisphere, which has seen the word {o.upper()}.", key=f"y14s{o}{p}2")
    return mc(s + f"The left hand picks out a {p}. Why can the patient not explain this choice?", "The speaking left hemisphere did not receive the word from the left side", ["The left hand is not connected with the brain at all", "The patient's eyes cannot see the left side of the screen", "The right hemisphere has forgotten the word"], "The hemispheres no longer exchange information, so the half that speaks does not know what the other half has seen.", key=f"y14s{o}{p}3")
deck1("y14_deck", 2, """
Which hemisphere controls the right hand? | The left hemisphere, because the control is crossed | The right hemisphere, because it lies on the same side ;; Both hemispheres to the same degree ;; Neither, because the spinal cord controls it | This is called contralateral organization.
The lips and the fingers take up a large part of the somatosensory cortex. Why? | They are very sensitive, and more sensitive parts of the body get more space | They are the largest parts of the body, and larger parts always get more space ;; They move more often than the legs ;; They lie closest to the brain | The space depends on sensitivity, and not on size.
A tumor must be removed near the left temporal lobe. Why does the surgeon keep the patient awake and ask questions? | To avoid damage to the areas of speech | To keep the heart beating ;; To measure the intelligence of the patient ;; To make the brain produce endorphins | In most people the areas of speech are in the left hemisphere, and their exact position differs.
Why does a young child usually recover better from brain damage than an old person? | The young brain is more plastic | A child's brain is already fully developed ;; A child does not use the cortex ;; Old people have no neurons left | Plasticity is greatest early in life, although it never disappears completely.
What can an fMRI show better than an EEG? | The exact place of the activity | The exact millisecond of the activity ;; The thoughts of the person in words ;; The number of neurons that have died | The EEG is fast but shows the place only roughly.
What can an EEG show better than an fMRI? | When exactly the activity changes | Which deep structure is active ;; What a person is thinking about ;; How much oxygen an area uses | It records electrical waves directly, with an accuracy of milliseconds.
Why can't a single case of brain damage prove what an area does in all people? | One person may differ from others, and the damage may concern several areas | Case studies always use invented patients ;; Brain damage never changes behavior ;; The brain has no areas with special functions | Case studies give deep information, but they generalize poorly.
Which part would be damaged if a person could no longer plan, decide, or control impulses? | The prefrontal cortex | The cerebellum ;; The occipital lobes ;; The medulla | It is the front part of the frontal lobes and is responsible for executive functions.
Which parts belong to the limbic system? | The hippocampus, the amygdala, and the hypothalamus | The cerebellum, the medulla, and the spinal cord ;; The occipital, parietal, and temporal lobes ;; Broca's area and Wernicke's area | This system deals with emotion, memory, and basic needs.
A student says: “We use only 10% of our brain.” Which finding speaks against this? | Scans show activity in all areas, and damage to almost any area has effects | Scans show that the two halves are equally heavy ;; The brain makes up only about 2% of the weight of the body of an adult person ;; Neurons fire by the all-or-none principle | The claim is a myth. Different areas are active in different tasks.
""")
facts1("y14_fact", 1, "the brain", """
+ The left hemisphere controls the right side of the body.
+ The occipital lobes process vision.
+ The hippocampus helps to form new memories.
+ The cerebellum coordinates movement and balance.
+ The corpus callosum connects the two hemispheres.
+ The hypothalamus regulates hunger and thirst.
+ The brain can change its connections through experience.
+ In most people speech is produced by an area in the left hemisphere.
- The left hemisphere controls the left side of the body.
- The occipital lobes lie behind the forehead.
- The amygdala controls breathing.
- The cerebellum stores the meaning of words.
- The corpus callosum connects the brain with the spinal cord.
- The medulla plans our future actions.
- After childhood the brain can no longer change.
- The frontal lobes process only sounds.
""")
expt1("y14_expt", 2, """
Researchers randomly assign 70 older adults to learn to juggle or to watch movies for three months. Then they measure the size of one area of the brain with a scan. | the activity of the three months | the change in the brain | the volume of the area on the scan in cubic millimeters | the adults who watch movies | the adults who learn to juggle | the jugglers also begin to run every morning | older adults
Researchers randomly assign 40 rats to grow up in a cage with toys or in an empty cage. Later they count the connections between the neurons. | the cage in which the rats grow up | the development of the cortex | the number of connections per neuron under the microscope | the rats in the empty cage | the rats in the cage with toys | the rats with toys also get better food | rats
""")
trend1("y14_trend", 3, """
Researchers scanned the brains of people who train to become taxi drivers in a large city and learn thousands of streets. | months of training | months | 0, 12, 24, 36 | volume of the rear hippocampus | mm³ | 1180, 1215, 1262, 1301 | The longer people trained, the larger this part of the hippocampus was | The hippocampus became smaller during the training ;; The training changed nothing in the brain ;; The change took place only in the first year | The brain is plastic: learning places changes the structure that forms memories | The hippocampus controls the movements of the steering wheel ;; Only people with a large hippocampus are born in cities ;; The adult brain cannot change, so the scan must be wrong | The same people were measured several times, and the structure grew with practice.
Stroke patients practiced with the weak hand every day. | week | - | 1, 4, 8, 12 | objects picked up in one minute | - | 4, 9, 15, 19 | The patients could use the weak hand better and better | The patients became weaker with every week ;; The training had an effect only in the first week ;; The patients improved without using the hand | Healthy areas of the brain took over functions of the damaged area | The dead neurons came back to life ;; The spinal cord learned to think ;; The stroke had not damaged the brain | This is plasticity. Training helps the brain to build new connections.
""")

# ================= 1.5 sleep =================
Y15 = """
consciousness = awareness of ourselves and of the world around us
circadian rhythm = the inner clock with a cycle of about 24 hours
NREM sleep = stages 1 to 3, in which the waves become slower and sleep becomes deeper
REM sleep = the stage with rapid eye movements, vivid dreams, and relaxed muscles
REM rebound = more REM sleep than usual after a person has been deprived of it
hypnagogic sensations = brief images or the feeling of falling while one is falling asleep
activation-synthesis theory = dreams are the attempt of the brain to make sense of random neural activity
consolidation theory = dreams and sleep help to sort and store memories
restoration theory = sleep repairs the body and refills its resources
insomnia = lasting trouble falling asleep or staying asleep
narcolepsy = sudden attacks of sleep during the day
sleep apnea = breathing stops again and again during sleep
somnambulism = walking or acting during deep sleep
REM sleep behavior disorder = people act out their dreams, because their muscles are not relaxed
jet lag = tiredness after a flight across time zones, because the inner clock does not fit the local time
"""
terms1("y15_term", 1, Y15)
case1("y15_case", 1, Y15, """
insomnia : For three months Nora has been lying awake for hours every night, although she is tired. ;; A man wakes up at three every night and cannot fall asleep again. ;; A student is so worried about sleeping badly that he cannot fall asleep at all.
narcolepsy : In the middle of a cheerful conversation a man suddenly falls asleep. ;; A girl sleeps enough at night, but she drops straight into REM sleep during lessons. ;; A woman must not drive, because sleep can overcome her at any moment.
sleep apnea : A man snores loudly, stops breathing for seconds, gasps, and is tired all day. ;; A doctor gives a patient a mask that blows air into the nose at night. ;; A sleep lab finds that a patient wakes up 200 times a night to breathe, without remembering it.
somnambulism : A boy gets up at night, walks to the kitchen, and remembers nothing in the morning. ;; During deep sleep a woman opens the front door and goes into the garden. ;; Parents lock the windows because their daughter walks around in her sleep.
REM sleep behavior disorder : A man dreams of a fight and hits the lamp next to his bed. ;; An old man jumps out of bed, because in his dream he is catching a ball. ;; A sleeper kicks and shouts while his eyes move rapidly and he dreams.
circadian rhythm : A nurse on the night shift cannot sleep well during the day, although she is tired. ;; A volunteer lives in a cave without a clock and still sleeps and wakes in a cycle of about a day. ;; A traveler from Almaty to New York is wide awake at three in the morning.
REM rebound : A student slept four hours a night for a week. On Saturday he has many long and vivid dreams. ;; Volunteers who were woken at each rapid eye movement dream much more than usual the next night.
hypnagogic sensations : Just as Tim is drifting off, he feels that he is falling, and his leg jerks. ;; While falling asleep a girl sees bright patterns for a moment.
""", "Which term fits this situation best?", "Which situation fits this term best: {}?")
case1("y15_theory", 3, Y15, """
activation-synthesis theory : A scientist says that the brain stem fires at random at night, and the cortex makes up a story around these signals. ;; A man dreams of a flying fish that gives a lecture. A researcher says that the dream has no hidden meaning and that the brain has only joined random signals together.
consolidation theory : Students who sleep after learning remember more words than students who stay awake. ;; A researcher finds that the hippocampus replays the events of the day during sleep. ;; After learning a maze rats show the same neural pattern in their sleep.
restoration theory : After a marathon a runner sleeps deeper and longer, and his muscles recover. ;; A scientist finds that waste products are washed out of the brain during sleep. ;; Growth hormone is released in deep sleep, and tissue is repaired.
REM sleep ^s : The waves look almost like those of a waking person, but the body is limp. ;; A sleeper is woken and tells a long and strange story that she has just dreamed. ;; A record shows a stage that becomes longer toward the morning.
NREM sleep ^s : A record shows slow, high waves, and it is hard to wake the sleeper. ;; A record shows a sleeper in stage 3 in the first hours of the night.
""", "Which theory or stage fits this best?", "Which finding or description fits this best: {}?")
deck1("y15_deck", 2, """
Why is REM sleep called paradoxical? | The brain is active as in waking, but the muscles are relaxed | The sleeper's eyes are open, but the person does not see ;; The body moves, but the brain is not active ;; It occurs only in people who do not sleep | The waves on the EEG resemble those of a waking person.
How does REM sleep change in the course of a night? | Its periods become longer toward the morning | It occurs only in the first hour ;; Its periods become shorter toward the morning ;; It occurs only once, in the middle of the night | Deep NREM sleep is the longest in the first part of the night.
In which part of the night does stage 3 take up the most time? | At the beginning | In the last hour ;; It is equally long in all cycles ;; It occurs only after REM sleep has ended for the night | Deep sleep becomes shorter with every cycle.
A student learns all night before an exam. Why is this a bad plan according to the consolidation theory? | Without sleep the brain stores what was learned less well | Without sleep the eyes can no longer read ;; During sleep the brain deletes all new information ;; Sleep is needed only for the muscles | Memories are strengthened during sleep.
Why does bright light from a screen late at night make it harder to fall asleep? | It lowers melatonin and shifts the inner clock | It raises melatonin and tires the eyes ;; It starts REM sleep too early ;; It stops the work of the occipital lobes | The brain takes the light as a sign of day.
Which advice helps the most against jet lag? | Spend time in daylight according to the new local time | Stay in a dark room for the first three days ;; Take a stimulant before going to bed ;; Keep the meals and bedtime of the old time zone | Light sets the inner clock.
How do researchers know which stage of sleep a person is in? | They look at the patterns of brain waves on an EEG | They ask the person during sleep ;; They measure how much weight the person loses each hour ;; They count how often the person snores | Each stage has a typical pattern.
In which way does REM sleep behavior disorder differ from somnambulism? | The person acts out a dream in REM sleep, and a sleepwalker is in deep NREM sleep | The person is awake, and a sleepwalker is asleep ;; It occurs only in children, and sleepwalking only in adults ;; The person stops breathing, and a sleepwalker does not | In normal REM sleep the muscles are relaxed. In this disorder they are not.
Why are shift workers at a higher risk of accidents and illness? | Their work does not fit their circadian rhythm | They have more REM sleep than other people ;; They have no inner clock ;; They dream only during the day | Sleep during the day is shorter and lighter, and attention is low at night.
Volunteers are woken each time REM sleep begins, for three nights. What is expected on the fourth night, when they sleep undisturbed? | They spend more time than usual in REM sleep | They have no REM sleep at all, because they have unlearned it ;; They fall ill with narcolepsy ;; They sleep only in stage 3 | This is REM rebound. It suggests that the body needs this stage.
""")
facts1("y15_fact", 1, "sleep and dreams", """
+ A night consists of several cycles of NREM and REM sleep.
+ Most vivid dreams occur in REM sleep.
+ In REM sleep the muscles are very relaxed.
+ The circadian rhythm lasts about 24 hours.
+ Light influences the inner clock.
+ Lack of sleep makes attention and memory worse.
+ Sleep apnea interrupts breathing.
+ Deep sleep is longest in the first part of the night.
- A person goes through each stage of sleep only once in a night.
- Dreams occur only in stage 1.
- In REM sleep the brain is not active.
- The circadian rhythm lasts about a week.
- People with narcolepsy can never fall asleep.
- REM periods become shorter toward the morning.
- Lack of sleep improves the immune system.
- Sleepwalking occurs when a person is fully awake.
""")
@tpl("y15_hypno", 3)
def _(R):
    # a made-up night: cycles of about 90 minutes, deep sleep shrinks and REM grows
    c = R.choice([4, 5]); t = 0; P = [(0, 5)]; rem = []; deep = []
    for i in range(c):
        for s, d in [(3, R.uniform(.12, .2)), (2, R.uniform(.3, .45)), (1, max(0, .75 - .3 * i + R.uniform(-.05, .05))), (2, R.uniform(.15, .25)), (4, .15 + .14 * i + R.uniform(0, .05))]:
            if d < .08: continue
            P += [(t, s), (t + d, s)]; (rem if s == 4 else deep if s == 1 else []).append(d); t += d
    P += [(t, 5), (t + .3, 5)]; g = plot([0, 9], [0, 6], lines=[P], xl="hours of sleep", yl="stage"); w = R.randrange(4); s = "The graph shows the sleep of one person during a night: 5 is waking, 4 is REM sleep, 3, 2, and 1 on the vertical axis are NREM stages 1, 2, and 3.\n\n"
    if w == 0: return mc(s + "How many periods of REM sleep did the person have?", str(len(rem)), [str(len(rem) + 1), str(len(rem) - 1), str(len(rem) + 3)], f"The line reaches level 4 exactly {len(rem)} times.", g=g, key=f"y15h0{t:.3f}", keep=True)
    if w == 1: return mc(s + "How do the periods of REM sleep change during the night?", "They become longer", ["They become shorter", "They stay equally long", "They disappear after the first half of the night"], "The flat parts at level 4 grow from cycle to cycle. This is typical of a healthy night.", g=g, key=f"y15h1{t:.3f}")
    if w == 2: return mc(s + "When does most of the deepest sleep occur?", "In the first hours of the night", ["In the last hours of the night", "Evenly in all cycles", "Only during REM sleep"], "NREM stage 3 is the lowest level in the graph, and it is the longest in the first cycles.", g=g, key=f"y15h2{t:.3f}")
    return mc(s + "The person is woken shortly before the end of the last period at level 4. What will the person most likely report?", "A vivid dream", ["That he or she was not asleep", "A feeling of falling and nothing else", "That he or she had just walked around the house"], "Level 4 is REM sleep, in which most vivid dreams occur.", g=g, key=f"y15h3{t:.3f}")
expt1("y15_expt", 2, """
Researchers randomly assign 80 students to sleep eight hours or four hours after learning a list of 40 words. In the morning all of them write down the words they remember. | the length of sleep | memory | the number of words that a student writes down | the students who sleep eight hours | the students who sleep four hours | the students with short sleep are tested in a noisy room | students
Researchers randomly assign 60 teenagers to read on a bright tablet or in a paper book before going to bed. A device on the wrist records when each teenager falls asleep. | the kind of reading material | the time needed to fall asleep | the number of minutes between lights out and sleep shown by the device | the teenagers who read a paper book | the teenagers who read on a tablet | the tablet readers also drink cola in the evening | teenagers
Researchers randomly assign 50 drivers to take a short nap or to rest awake before a test in a driving simulator. The simulator counts mistakes. | taking a nap | driving performance | the number of mistakes in the simulator | the drivers who rest awake | the drivers who take a nap | the drivers with a nap get an easier route in the simulator | drivers
""")
corr1("y15_corr", 2, """
Researchers ask 900 students how many hours they sleep and look up their average grades. They find {r}. | the length of sleep | the grades of a student | 0.15..0.45 | stress at home | longer sleep ;; shorter sleep | better grades ;; worse grades
Researchers record how long 500 teenagers use their phones after 10 p.m. and how rested they feel in the morning. They find {r}. | the use of the phone at night | the feeling of being rested | -0.55..-0.33 | worries about school | more use of the phone ;; less use of the phone | a more rested feeling ;; a less rested feeling
""")

# ================= 1.6 sensation =================
Y16 = """
sensation = the senses detect a stimulus and turn it into neural messages
transduction = a stimulus such as light or sound is turned into signals of the nervous system
absolute threshold = the weakest stimulus that a person notices at least half of the time
just-noticeable difference = the smallest change of a stimulus that a person can notice
Weber's law = to be noticed, a change must be a constant proportion of the stimulus
sensory adaptation = a constant stimulus is noticed less and less
sensory interaction = one sense influences another, as smell influences taste
synesthesia = one sense sets off an experience in another, such as seeing colors when hearing music
retina = the layer at the back of the eye that is sensitive to light
blind spot = the place where the optic nerve leaves the eye and there are no receptors
accommodation = the lens changes its shape to bring an object into focus
rods = receptors that work in dim light and do not see color
cones = receptors in the center of the retina that see color and fine detail
trichromatic theory = color vision rests on three kinds of cones, for red, green, and blue
opponent-process theory = color vision rests on pairs of opposite colors, such as red and green
place theory = the pitch depends on the place on the basilar membrane that vibrates the most
frequency theory = the pitch depends on how often the auditory nerve fires, in step with the sound wave
volley theory = groups of neurons take turns firing, and together they follow a high frequency
conduction deafness = sound does not reach the inner ear, because the eardrum or the small bones are damaged
sensorineural deafness = the hair cells of the inner ear or the auditory nerve are damaged
gate control theory = the spinal cord can let signals of pain through or stop them
vestibular sense = the sense of balance and of the position of the head, based on the semicircular canals
kinesthesis = the sense of the position and movement of the parts of the body
"""
terms1("y16_term", 1, Y16)
case1("y16_case", 1, Y16, """
sensory adaptation : After a few minutes Ken no longer notices the smell of fish in the shop. ;; The water in the lake feels icy at first and pleasant later. ;; A girl forgets that she is wearing a watch.
absolute threshold ^h : In a hearing test a boy reports the faintest tone that he can hear in half of the trials. ;; Researchers look for the smallest amount of sugar in water that people taste half of the time.
just-noticeable difference ^h ^w : A cook adds salt little by little until the guests notice that the soup has changed. ;; A woman turns down the volume step by step until her brother notices the change.
synesthesia : For Lena each letter of the alphabet has its own color. ;; A musician sees blue circles whenever he hears a violin. ;; A man tastes chocolate when he hears a certain name.
kinesthesis : With closed eyes Ravi can touch his nose with his finger. ;; A drummer plays without looking at her hands. ;; A climber knows where his foot is without seeing it.
vestibular sense : After a ride on a merry-go-round a boy feels dizzy and sways. ;; With closed eyes a passenger notices that the plane is tilting. ;; An infection of the inner ear makes a woman lose her balance.
sensory interaction : With a cold and a blocked nose the pizza has almost no flavor. ;; People understand speech in a noisy room better when they see the speaker's lips. ;; The same drink seems sweeter when it is red.
blind spot : At a certain distance from the eye a dot on the paper disappears completely. ;; A driver does not see a small light with one eye, because its image falls where the optic nerve begins.
accommodation : Ella looks up from her book to the mountains, and the lens of her eye becomes flatter. ;; An old man has to hold the newspaper far away, because his lens has become stiff.
""", "Which term fits this situation best?", "Which situation fits this term best: {}?")
case1("y16_fine", 3, Y16, """
trichromatic theory : A screen produces every color by mixing red, green, and blue light, just as the eye does. ;; A man confuses red and green, because one kind of receptor in his retina does not work.
opponent-process theory : Mia stares at a green square for a minute, looks at a white wall, and sees a red square. ;; A scientist points out that no one can imagine a reddish green. ;; After looking at a yellow circle people see a blue one on white paper.
rods : On a dark night you can see the shapes of trees, but not their colors. ;; A faint star can be seen better if you look slightly past it. ;; After ten minutes in a dark cinema you begin to see the empty seats.
cones : To read small print you have to look straight at it. ;; In bright daylight a painter tells apart fifty shades of green.
place theory : A very high tone makes the hair cells near the entrance of the cochlea move the most. ;; A patient with damage in one part of the cochlea no longer hears tones of one pitch only.
frequency theory : A low tone of 100 waves per second makes the auditory nerve send 100 signals per second. ;; For low tones the nerve fires in step with the wave.
volley theory : A single neuron cannot fire 4000 times a second, so neurons take turns. ;; Groups of neurons fire one after the other, like soldiers who shoot while others reload.
conduction deafness : A torn eardrum makes all sounds quieter, and a hearing aid helps. ;; The tiny bones of the middle ear have grown together and no longer pass on vibrations.
sensorineural deafness : After years of loud concerts the hair cells of a guitarist are destroyed, and he cannot hear high tones. ;; A child with a damaged cochlea gets an implant that stimulates the auditory nerve directly.
gate control theory : Ben bumps his elbow and rubs it, and the pain becomes weaker. ;; A wounded player feels the pain only after the match, because the brain had closed the way for it.
Weber's law : You notice one more candle next to two candles, but not next to two hundred. ;; A gram added to ten grams is felt, but a gram added to a kilogram is not.
""", "Which theory, law, or structure explains this best?", "Which observation fits this best: {}?", near=True)
@tpl("y16_weber", 2)
def _(R):
    k, a = R.choice([(F(1, 50), "weight"), (F(1, 10), "weight"), (F(1, 20), "weight"), (F(1, 10), "brightness"), (F(1, 20), "length"), (F(1, 5), "loudness")]); u = {"weight": "g", "brightness": "candles", "length": "cm", "loudness": "units"}[a]; x = R.choice([100, 200, 300, 400, 500, 600, 800]); y = x * R.choice([2, 3, 4, 5]); d, e = k * x, k * y
    if d.denominator > 1 or e.denominator > 1: return None
    w = R.randrange(2); s = f"A person just notices a change in {a} from {x} {u} to {x + d} {u}. "
    if w == 0: return mc(s + f"According to Weber's law, what is the smallest change that the person will notice at {y} {u}?", int(e), [int(d), int(e * 2), int(e + d), int(y - x)], f"The proportion stays the same: ${fr(F(d, x))}$ of {x} {u} is {d} {u}, so for {y} {u} it is ${fr(F(d, x))} \\cdot {y} = {e}$ {u}.", f" {u}")
    return mc(s + f"The person compares {y} {u} with {y + d} {u}. What does Weber's law predict?", f"The person will not notice the difference, because {d} {u} is now a smaller proportion", [f"The person will notice the difference, because it is again {d} {u}", f"The person will notice any difference, because {y} {u} is above the threshold", "The law says nothing about differences, only about the weakest stimulus"], f"At {y} {u} the smallest change that is noticed is {e} {u}.", key=f"y16w{k}{x}{y}{a}")
ORD16 = order1("y16_order", 2, """
the path of light through the eye | cornea ; pupil ; lens ; retina ; optic nerve | The light becomes a neural message in the retina.
the path of sound through the ear | eardrum ; small bones of the middle ear ; cochlea ; hair cells ; auditory nerve | The vibration becomes a neural message in the hair cells of the cochlea.
""")
deck1("y16_deck", 2, """
What is the difference between sensation and perception? | Sensation is detecting a stimulus, and perception is interpreting it | Sensation takes place in the brain, and perception in the eye ;; Sensation is conscious, and perception never is ;; Sensation concerns sight only, and perception all senses | The senses deliver signals, and the brain gives them a meaning.
A hearing test finds the sound that a person hears in 50% of the trials. What has been measured? | The absolute threshold | The just-noticeable difference ;; Sensory adaptation ;; The blind spot | The threshold is set at half of the trials, because a person's attention changes from trial to trial.
Which sense does not pass through the thalamus first? | Smell | Hearing ;; Sight ;; Touch | Its messages go straight to areas connected with memory and emotion. This may be why smells bring back strong memories.
Why do we not notice the blind spot in everyday life? | The brain fills in the gap from the surroundings | The blind spot is only in the eyes of the blind ;; The lens closes it ;; The pupil moves over it | The other eye and small eye movements help as well.
Which physical property of a sound wave do we hear as pitch? | The frequency, which depends on the wavelength | The amplitude, which shows the height of the wave ;; The number of waves in total ;; The distance to the source | Short waves give a high tone. The amplitude is heard as loudness.
How do we know that a sound comes from the left? | It reaches the left ear a little earlier and is louder there | It reaches both ears at the same time ;; It has a higher pitch in the left ear than in the right one ;; It is heard with the left ear only | This is called sound localization.
Why does food taste of little when the nose is blocked? | Flavor comes from taste together with smell | The tongue stops working during a cold ;; The blind spot covers the food ;; The taste buds turn into smell receptors | This is an example of sensory interaction.
What makes a person a supertaster? | A very large number of taste receptors on the tongue | A better memory for the taste of meals in childhood ;; A missing sense of smell ;; Training as a cook | Supertasters find many bitter foods unpleasant.
A woman after a stroke sees faces clearly but cannot tell whose face it is, not even her own. What is this called? | Prosopagnosia | Blindsight ;; Monochromatism ;; Synesthesia | Her eyes are healthy. An area of the brain that recognizes faces is damaged.
A man says that he sees nothing, but he avoids a chair in his way. His eyes are healthy, and his visual cortex is damaged. What is this called? | Blindsight | Prosopagnosia ;; The blind spot ;; Nearsightedness | A part of the visual information is processed without awareness.
A man feels an itch in the hand that he lost in an accident. What does this show? | Sensations arise in the brain, and not only in the skin | The hand has grown back ;; The man is making it up ;; The nerves of the other hand have been damaged too | This is a phantom limb sensation.
How does the skin report “hot”? | Receptors for warmth and for cold are activated at the same time | There is one special receptor in the skin that reacts only to hot things ;; Only receptors for pain are activated ;; Receptors for pressure are activated | This is why a grid of warm and cold tubes can feel burning hot.
""")
facts1("y16_fact", 1, "the senses", """
+ Cones are responsible for color vision.
+ Rods work better than cones in dim light.
+ Loudness depends on the amplitude of the sound wave.
+ Hair cells in the cochlea turn vibrations into neural messages.
+ The semicircular canals help us to keep our balance.
+ Smell and taste together produce flavor.
+ There are no receptors in the blind spot.
+ Umami is one of the basic tastes.
- Rods are responsible for color vision.
- The lens turns light into neural messages.
- Pitch depends on the amplitude of the sound wave.
- The eardrum is a part of the inner ear.
- The cochlea controls our balance.
- Sensory adaptation makes a constant smell stronger and stronger.
- Cones work best in the dark.
- Kinesthesis is the sense of smell.
""")
expt1("y16_expt", 2, """
Researchers randomly assign 90 adults to drink the same juice from a red glass or from a clear glass. Then each adult rates how sweet the juice is from 1 to 10. | the color of the glass | the sweetness that people taste | the rating on a scale from 1 to 10 | the adults with a clear glass | the adults with a red glass | the juice in the red glasses is warmer | adults
Researchers randomly assign 60 volunteers to rub the skin near a mild heat stimulus or to keep their hands still. Each volunteer then rates the pain from 0 to 100. | rubbing the skin | pain | the rating on a scale from 0 to 100 | the volunteers who keep their hands still | the volunteers who rub the skin | the volunteers who rub the skin also listen to music | volunteers
""")
trend1("y16_trend", 2, """
People stepped from bright sunlight into a dark room. Researchers measured the weakest light that they could see. | minutes in the dark | min | 0, 5, 10, 20, 30 | weakest light that is seen | units | 5000, 400, 90, 8, 2 | The eyes become more and more sensitive to light in the dark | The eyes become less sensitive in the dark ;; The eyes reach their full sensitivity at once ;; The eyes need more and more light with time | The rods recover slowly and take over in dim light | The cones switch off the rods for half an hour ;; The blind spot becomes larger ;; The lens lets more light through with every minute | A lower number means that a weaker light is enough. Dark adaptation takes about half an hour.
Researchers tested which tones people of different ages can hear. | age | years | 20, 40, 60, 80 | highest tone that is heard | kHz | 17.5, 14.2, 11.0, 7.6 | The older people are, the worse they hear high tones | Older people hear high tones better ;; Hearing does not change with age ;; Only people over 80 have trouble with high tones | Hair cells in the cochlea are lost in the course of life and do not grow back | The eardrum becomes more sensitive with age ;; Older people have more cones ;; The semicircular canals dry up | This is a form of sensorineural hearing loss.
""")
