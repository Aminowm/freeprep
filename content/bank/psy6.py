"""AP Psychology, part 6: science practices (kinds of research, sampling and ethics, statistics). English only. All numbers are calculated."""
from .core import *
from .bio_ap import deck1, facts1, terms1
from .env import trend1, order1, an, n_
from .csp import table
from .psy import case1, expt1, corr1
import math

# ================= 6.1 research methods =================
Y61 = """
hypothesis = a prediction that can be tested
falsifiable = stated in such a way that results could show it to be wrong
operational definition = the exact way in which a variable is measured or produced in a study
independent variable = what the researcher changes on purpose
dependent variable = what the researcher measures as the result
confounding variable = another difference between the groups that could explain the result
experiment = a study with a manipulated variable and random assignment, which can show cause and effect
correlational study = two variables are measured and compared without changing anything
case study = one person or a small group is studied in great depth
naturalistic observation = behavior is watched in its usual surroundings without interfering
meta-analysis = the results of many studies on one question are combined
survey = many people are asked about their opinions or behavior
structured interview = everyone is asked the same questions in the same order
placebo = a treatment without an active ingredient
placebo effect = people change only because they expect an effect
replication = repeating a study to see whether the result occurs again
peer review = other experts check a study before it is published
"""
terms1("y61_term", 1, Y61)
case1("y61_kind", 1, Y61, """
experiment : Students are assigned by a coin toss to learn with or without music, and their test scores are compared. ;; Half of the patients, chosen at random, get a medicine and the other half a placebo. ;; Researchers change the color of the walls in some rooms, place people in the rooms at random, and measure how well they work.
correlational study ^c : Researchers compare how many hours people sleep with how happy they say they are. ;; From school records a team finds out whether absence and grades are related. ;; Researchers check whether taller people earn more on average.
case study : For years a psychologist describes a woman who can remember every day of her life. ;; Doctors study a man whose personality changed after a brain injury, with tests, interviews, and family reports.
naturalistic observation : A researcher sits on a bench at a playground and notes how often children share toys. ;; Scientists watch a group of chimpanzees in the forest without being noticed. ;; In a cafeteria a team counts how many people sit alone.
meta-analysis : A team combines the results of 74 studies on meditation and calculates the average effect. ;; Before a new guideline is written, researchers put together the numbers of all published experiments on a therapy.
survey ^c : A thousand adults answer twenty questions about their trust in the news. ;; A school asks all students by an online form how stressed they feel.
""", "Which kind of research is this?", "Which example fits this kind of research: {}?")
case1("y61_part", 2, Y61, """
falsifiable : “People who sleep less than six hours remember fewer words” could turn out to be wrong, and this makes it a scientific statement.
operational definition : Aggression is counted as the number of times a child hits the doll in ten minutes. ;; “Happiness” means the score on a questionnaire with five questions. ;; Hunger is measured as the number of hours since the last meal.
confounding variable : The group with the new method also has the better teacher. ;; People who drink wine are healthier in a study, but they also have more money.
placebo : A group of patients gets tablets of sugar that look like the real medicine. ;; In a study of an energy drink some people get a drink with the same taste but without caffeine.
placebo effect : After swallowing tablets of starch many patients report less pain, because they believe in the medicine. ;; People who think that they have drunk alcohol become more talkative, although there was none in the drink.
replication : Another team repeats an experiment with new participants and gets the same result. ;; A famous finding becomes doubtful, because ten laboratories have tried the study again without success.
peer review : Before a journal prints an article, three experts examine the methods and ask for changes.
structured interview : An interviewer asks each of 80 people the same questions in the same order.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
case1("y61_bias", 2, """
hindsight bias = after an event people believe that they knew it all along
confirmation bias = people look for information that fits their belief
overconfidence = people are surer of their judgments than they should be
experimenter bias = the expectations of the researcher influence the results
social desirability bias = people give answers that make them look good
""", """
hindsight bias : After the election everyone says: “It was clear who would win.” ;; “I knew that this experiment would turn out like that,” says a student after reading the result. ;; After a divorce a neighbor claims that he had seen it coming from the start.
confirmation bias : A researcher reports only the cases that support his theory. ;; A man believes that left-handed people are creative, and he remembers only the left-handed artists.
overconfidence : Students estimate that they will finish an essay in two days and are sure of it. They need six. ;; A man is “absolutely certain” of ten answers in a quiz, and four of them are wrong.
experimenter bias : A researcher knows which rats are supposed to be clever and unconsciously handles them more gently. ;; An assistant who believes in the therapy rates the treated patients as more cheerful.
social desirability bias : Asked by an interviewer, almost everyone says that they wash their hands every time. ;; In a survey students say that they read more than they really do.
""", "Which bias is this?", "Which example fits this bias: {}?")
deck1("y61_deck", 2, """
Why can only an experiment show cause and effect? | A variable is changed on purpose, and the groups are alike otherwise | It has more participants than other studies, and it takes place in natural surroundings ;; It describes one person in more detail than any other method ;; It always uses brain scans | Manipulation and random assignment exclude other explanations.
Which hypothesis can be tested scientifically? | Students who eat breakfast solve more problems in an hour than students who do not | There are invisible forces that no one can ever notice ;; Good people are good ;; Dreams contain messages that no one can ever recognize, measure, or describe in any way | It is precise, and a result could show that it is wrong.
Researchers want to know whether smoking during pregnancy harms children. Why is an experiment not possible? | It would be unethical to make pregnant women smoke | Smoking cannot be measured ;; There are too few children ;; A hypothesis is impossible | In such cases researchers use correlational studies and experiments with animals.
What is an advantage of naturalistic observation? | People behave naturally, because nothing is changed | It controls all variables ;; It shows the cause of behavior, because nothing is changed ;; It needs no observers | Its disadvantage is that it cannot explain why people behave as they do.
What is the main disadvantage of a case study? | The results may not apply to other people | It contains too few details ;; It cannot be used for rare conditions ;; It needs thousands of participants | It is useful for rare conditions and for new ideas.
Why are common-sense explanations not enough in psychology? | They can contradict each other, and biases influence them | They are always wrong ;; They need statistics ;; They can be understood only by experts with special knowledge | “Birds of a feather flock together” and “opposites attract” cannot both be true in every case.
What does a double-blind study prevent? | The expectations of both participants and researchers from influencing the result | The hypothesis from being falsifiable ;; The sample from being too small ;; The participants from finding out how many people take part in the whole study | Neither side knows who belongs to which group.
A study is repeated in six countries with the same result. What does this mean? | The result can be trusted more and generalized more widely | The first study was wrong ;; The result is now proved for every single person in the world ;; The study was not an experiment | Replication is one of the most important tests in science.
Why do researchers write an exact operational definition? | So that others can measure in the same way and repeat the study | So that the participants know the hypothesis ;; So that the result becomes significant ;; So that the study can be carried out without the consent of the people | Words such as “happy” or “aggressive” mean different things to different people.
What is an advantage of a meta-analysis over a single study? | It is based on many more participants and studies, so chance plays a smaller role | It needs no earlier research ;; It can describe the life of a single person in great depth, with interviews and observations ;; It removes all mistakes of the single studies | If the single studies are bad, the combined result is not reliable either.
""")
facts1("y61_fact", 1, "research methods", """
+ An experiment can show cause and effect.
+ A correlational study describes a relationship between variables.
+ The independent variable is changed by the researcher.
+ The dependent variable is measured.
+ A good hypothesis can turn out to be wrong.
+ A case study describes one person or a small group in depth.
+ A placebo has no active ingredient.
+ Replication makes a result more trustworthy.
- A correlation proves that one variable causes the other.
- The dependent variable is changed by the researcher on purpose.
- A case study can be generalized to all people.
- In naturalistic observation researchers change the surroundings.
- A hypothesis must be true in order to be scientific.
- A confounding variable makes a result clearer.
- A meta-analysis is a study of a single participant.
- In a double-blind study only the participants know their group.
""")
expt1("y61_expt", 1, """
Researchers randomly assign 100 students to read a text on paper or on a screen. Then all students answer the same 20 questions. | the medium of the text | understanding of the text | the number of correct answers out of 20 | = the students who read on paper | the students who read on a screen | the students with the paper text may take notes | students
Researchers randomly assign 80 adults to chew gum or not to chew anything during a boring task. They count how many signals each adult misses. | chewing gum | attention | the number of signals that an adult misses | the adults who do not chew anything | the adults who chew gum | the adults with gum do the task in the morning and the others in the evening | adults
Researchers randomly assign 60 dogs from a shelter to hear classical music or no music in the evening. A camera records the dogs, and the barks are counted. | the music in the evening | restlessness | the number of barks per hour on the recording | the dogs that hear no music | the dogs that hear classical music | the dogs with music also have larger rooms | dogs
Researchers randomly assign 140 drivers to drive in a simulator with a talking passenger or alone. The simulator records the distance to the car in front. | the passenger in the car | safe driving | the average distance in meters to the car in front | the drivers who drive alone | the drivers with a talking passenger | the drivers with a passenger drive on a wider road | drivers
""")
corr1("y61_corr", 1, """
Researchers ask 500 teenagers how long they play sports each week and how well they sleep. They find {r}. | playing sports | the quality of sleep | 0.34..0.56 | good health | more sports ;; less sports | better sleep ;; worse sleep
Researchers compare the sales of ice cream with the number of swimming accidents on 90 days. They find {r}. | the sale of ice cream | the number of swimming accidents | 0.64..0.82 | hot weather | higher sales ;; lower sales | more accidents ;; fewer accidents
Researchers compare how often 300 students miss lessons with their scores on the final exam. They find {r}. | the number of missed lessons | the score on the final exam | -0.72..-0.63 | problems at home | more missed lessons ;; fewer missed lessons | a higher score ;; a lower score
Researchers ask 420 adults how much coffee they drink and how nervous they feel. They find {r}. | the amount of coffee | nervousness | 0.15..0.27 | pressure at work | more coffee ;; less coffee | more nervousness ;; less nervousness
""")
order1("y61_order", 1, """
the steps of a scientific study | read earlier research ; write a hypothesis ; collect data ; analyze the data ; publish the results | After that others can repeat the study.
the steps of a double-blind experiment on a medicine | choose a sample from the population ; assign the people to groups at random ; give the medicine or the placebo ; measure the symptoms ; reveal who got the medicine | The secret is revealed only at the end, so that expectations cannot influence the measurements.
""")

# ================= 6.2 sampling, bias, and ethics =================
Y62 = """
population = the whole group about which researchers want to draw a conclusion
sample = the people who actually take part in the study
random sample = every member of the population has the same chance of being chosen
convenience sample = the researchers take the people who are easiest to reach
representative sample = a small group that resembles the whole population in the important features
sampling bias = the way of choosing makes some groups too strong or too weak in the sample
random assignment = chance decides which participant gets into which group
single-blind study = the participants do not know which group they are in
double-blind study = neither the participants nor the researchers who meet them know who is in which group
informed consent = people agree to take part after they have learned what will happen
informed assent = a child agrees to take part, in addition to the permission of the parents
debriefing = after the study the participants learn about its real purpose
deception = the participants are not told the whole truth about the study at the beginning
confederate = a helper of the researchers who pretends to be a participant
confidentiality = personal data are not passed on
institutional review board = a committee that checks whether a study is ethical before it begins
Likert scale = a scale for answers, for example from “strongly disagree” to “strongly agree”
"""
terms1("y62_term", 1, Y62)
case1("y62_samp", 1, Y62, """
random sample ^s : A computer draws 300 names from the list of all students of a university. ;; Each resident of a town gets a number, and 500 numbers are drawn.
convenience sample ^s : A psychologist asks the students of her own course. ;; A reporter asks the first twenty people who come out of the station.
random assignment : A coin toss decides which of the volunteers get the new training. ;; Participants draw slips of paper that say “group A” or “group B”.
single-blind study ^b : The patients do not know whether they get the medicine, but the doctors do.
double-blind study ^b : The tablets have code numbers only. Neither the patients nor the nurses know which tablets contain the medicine.
sampling bias ^s : A survey on the internet about the use of computers reaches only people with a computer. ;; A study of stress at work asks only those who are not on sick leave.
Likert scale : “I enjoy meeting new people: 1 = strongly disagree … 5 = strongly agree.”
""" + "population ^p : Researchers ask 400 teenagers, but they want to know something about all the teenagers of the country.\n", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
case1("y62_eth", 2, Y62, """
informed consent : Before the study adults read what they will have to do and which risks there are, and then they sign. ;; A participant is told that she may stop at any time without giving a reason, and she agrees to take part.
informed assent : The parents have signed, and now the researcher asks a boy of nine in simple words whether he would like to take part.
debriefing : After the experiment the researchers explain that the other “participants” were actors, and they answer all questions. ;; At the end people learn that the score they were given was invented.
deception ^d : People are told that the study is about memory. In truth it is about helpfulness. ;; The researchers say that a drink contains vitamins, although it contains only water.
confederate ^d : In a waiting room an actor pretends to be a participant and drops his papers. ;; Seven of the eight people at the table work for the researcher and give wrong answers on purpose.
confidentiality : The answers are stored under code numbers, and no name is published. ;; A researcher refuses to tell a school which student has reported a depression.
institutional review board : Before the first participant is invited, a committee of the university examines the plan of the study. ;; A plan to frighten children is rejected by a committee.
protection from harm = participants must not be hurt physically or mentally : A researcher stops the experiment, because a participant has become very upset. ;; The planned noise is made quieter, so that nobody's hearing is damaged.
""", "Which ethical or practical concept is this?", "Which example fits this concept: {}?")
case1("y62_fix", 3, """
random sampling = makes the sample similar to the population
random assignment = makes the groups similar to each other
double-blind procedure = keeps the expectations of participants and researchers out of the result
placebo group = shows how large the effect of hope and attention is
anonymous answers = make it easier to tell the truth about unpleasant things
replication = shows whether the result occurs again
""", """
random sampling : A survey asked only visitors of a gym how healthy the residents of a city are. What was missing? ;; A poll about a new law was carried out only among the friends of the researcher. What would have helped?
random assignment : The most motivated students were allowed to choose the new course, and it turned out to be better. What was missing? ;; All the morning people got the training, and all the others did not. What would have helped?
double-blind procedure : The nurse who rated the pain knew who had got the medicine, and the patients knew it too. What was missing? ;; The observers knew which children had been praised, and they saw more progress in them. What would have helped?
placebo group : All patients got the medicine, and 40% felt better. The researchers could not tell how many would have felt better with a sugar pill. What was missing?
anonymous answers : Employees had to tell their boss how often they came late. Almost nobody admitted it. What would have helped?
replication : A single study with 20 people found an amazing effect, and all the newspapers reported it. What should come next?
""", "Choose the best answer.", "Which problem could be solved by this: {}?")
deck1("y62_deck", 2, """
What is the difference between random sampling and random assignment? | Sampling decides who takes part, and assignment decides who gets into which group | Sampling decides who gets into which group, and assignment decides who takes part ;; Both are used only in case studies ;; Assignment is needed for surveys, and sampling for experiments | Sampling allows generalization. Assignment allows conclusions about causes.
A study of 200 first-year psychology students finds an effect. How far can the result be generalized? | With certainty only to similar students | To all people in the world ;; To nobody, not even to other students ;; To all students and to animals | A convenience sample may differ from other people in age, education, and culture.
When is deception allowed in a study? | If it is necessary, does no harm, and is explained afterward | Always, because science is more important ;; If the participants would otherwise refuse to take part because of the danger ;; If the results are not published | An ethics committee has to approve it, and debriefing is obligatory.
What must happen if a participant wants to stop in the middle of a study? | The participant may leave at once without any disadvantage | The participant has to finish, because of the signature ;; The participant must pay for the study ;; The participant's parents decide | The right to stop is a part of informed consent.
What does a researcher need in order to study children? | The permission of the parents and, if possible, the agreement of the child | Only the permission of a friend ;; No permission, if the study is short ;; Only the signature of the child, because the parents do not take part in the study | The agreement of the child is called assent.
Why were famous experiments on obedience criticized? | Participants were deceived and put under great stress | They were observations without a hypothesis and without any control ;; The sample was too large ;; There was no dependent variable | Today an ethics committee would demand more protection.
A questionnaire asks: “Don't you agree that the excellent new rule should stay?” What is wrong? | The wording pushes people toward one answer | The question is too short ;; The question has no Likert scale ;; The sample is random | Wording can change the results of a survey, which is an effect of framing.
Why do animals need protection in research too? | They can suffer, so harm must be avoided and justified by the value of the study | They sign a consent form ;; They do not feel pain, but damaged animals would make the results of the study worthless ;; They must be told about the purpose | There are rules for housing, food, and pain relief.
Only 15% of the people who got a questionnaire sent it back. Why is this a problem? | Those who answered may differ from those who did not | The questionnaire was too short for so many people ;; The answers are not numbers ;; The independent variable is missing | The sample is then no longer representative.
Why are answers in interviews sometimes more positive than in anonymous questionnaires? | People want to make a good impression on the interviewer | Interviews have no questions ;; In interviews people are not asked about unpleasant topics ;; Interviews are double-blind | This is social desirability bias.
""")
facts1("y62_fact", 1, "samples and ethics", """
+ In a random sample everyone has the same chance of being chosen.
+ Random assignment makes groups similar on average.
+ Participants may leave a study at any time.
+ Debriefing takes place after the study.
+ A committee checks the ethics of a study before it begins.
+ Parents must give permission for children.
+ A convenience sample is easy to get but may be biased.
+ Personal data must be protected.
- A sample is always larger than the population.
- Random assignment means choosing people from a phone book.
- Participants who have signed may no longer stop.
- Deception never has to be explained.
- In a single-blind study nobody knows the hypothesis, not even the author.
- A large sample is always representative.
- Ethics committees check a study only after it has been published.
- Children do not have to be asked.
""")
expt1("y62_expt", 2, """
Researchers randomly assign 160 volunteers to take a tablet with a new substance against seasickness or a sugar tablet. Neither the volunteers nor the nurses know the groups. On a ship each volunteer rates the sickness from 0 to 10. | the content of the tablet | seasickness | the rating on a scale from 0 to 10 | the volunteers with the sugar tablet | the volunteers with the new substance | the volunteers with the new substance stand on deck in the fresh air | volunteers
Researchers randomly assign 50 pairs of strangers to sit at a small or at a large table. After a talk of ten minutes each person rates how likable the partner is. | the size of the table | liking | the average rating on a scale from 1 to 9 | = the pairs at the large table | the pairs at the small table | the pairs at the small table also get chocolate | strangers
""")

# ================= 6.3 statistics =================
Y63 = """
mean = the sum of all values divided by their number
median = the middle value when all values are put in order
mode = the value that occurs most often
range = the difference between the highest and the lowest value
standard deviation = a measure of how far the values lie from the mean on average
percentile rank = the percentage of scores that lie below a certain score
normal curve = a symmetrical, bell-shaped distribution
positive skew = a few very high values pull the tail of the distribution to the right
negative skew = a few very low values pull the tail of the distribution to the left
bimodal distribution = a distribution with two peaks
correlation coefficient = a number from −1 to +1 that shows the direction and the strength of a relationship
scatterplot = a graph in which each point shows two values of one person
regression toward the mean = after an extreme result the next one is usually closer to the average
statistical significance = a result is unlikely to be due to chance alone
effect size = a number that shows how large a difference or a relationship is
"""
terms1("y63_term", 1, Y63)
CTX = ["the number of words that {} people remembered", "the scores of {} students on a test of anxiety", "the number of hours that {} teenagers slept", "the number of errors that {} drivers made in a simulator", "the ratings that {} people gave to a cartoon", "the number of friends that {} students named"]
def sset(R, n, lo=2, hi=12):
    x = [R.randint(lo, hi) for _ in range(n)]; return x
def med(x): x = sorted(x); n = len(x); return F(x[n // 2]) if n % 2 else F(x[n // 2 - 1] + x[n // 2], 2)
def mode(x):
    c = sorted({a: x.count(a) for a in x}.items(), key=lambda t: -t[1]); return c[0][0] if c[0][1] > 1 and (len(c) == 1 or c[1][1] < c[0][1]) else None
@tpl("y63_mid", 1)
def _(R):
    n = R.choice([5, 7, 7, 9, 6, 8]); x = sset(R, n); m, md, mo = F(sum(x), n), med(x), mode(x); w = R.randrange(4); s = f"The list shows {R.choice(CTX).format(n)}: {', '.join(map(str, x))}. "
    if m.denominator > 1 and w == 0 or mo is None and w == 2: return None
    v, name, why = [(m, "mean", f"${' + '.join(map(str, x))} = {sum(x)}$, and $\\frac{{{sum(x)}}}{{{n}}} = {n_(m)}$."), (md, "median", f"In order: {', '.join(map(str, sorted(x)))}. " + ("The middle value is " if n % 2 else "The mean of the two middle values is ") + f"{n_(md)}."), (F(mo or 0), "mode", f"The value {mo} occurs most often."), (F(max(x) - min(x)), "range", f"${max(x)} - {min(x)} = {max(x) - min(x)}$.")][w]
    o = [a for a in (m if m.denominator in (1, 2, 5, 10) else None, md, F(mo) if mo else None, F(max(x) - min(x)), F(x[n // 2]), F(max(x))) if a is not None and a != v]
    return an(R, s + f"What is the {name}?", v, o, why)
@tpl("y63_out", 2)
def _(R):
    n = R.choice([5, 7]); x = [R.randint(20, 40) for _ in range(n)]; b = R.randint(160, 300); w = R.randrange(4); g = R.choice(["monthly incomes of some families, in thousands of tenge", "prices of some bicycles, in dollars", "reaction times of some people, in hundredths of a second"]); y = sorted(x)[:-1] + [b]
    s = f"The list shows the {g}: {', '.join(map(str, sorted(x)))}. By mistake the last value was entered as {b}. "
    if b % 2 or len(set(x)) < n: return None
    if w == 0: return mc(s + "Which number changes the most because of the mistake?", "The mean", ["The median", "The mode", "All three to the same degree"], f"The median stays at {n_(med(x))}, because the middle value is the same. The mean rises from about {round(sum(x) / n)} to about {round(sum(y) / n)}.", key=f"y63o0{b}{sum(x)}")
    if w == 1: return an(R, s + "What is the median of the list with the mistake?", med(y), [F(round(sum(y) / n)), F(round(sum(x) / n)) if round(sum(x) / n) != med(y) else None, F(b), med(y) + 20], f"The middle value of {', '.join(map(str, y))} is {n_(med(y))}. One extreme value does not change it.")
    if w == 2: return mc(s + "Which measure describes the typical value better now?", "The median, because one extreme value hardly affects it", ["The mean, because it uses all values", "The range, because it shows the extremes", "The mode, because it is always in the middle"], "An extreme value pulls the mean in its direction.", key=f"y63o2{b}{sum(x)}")
    return mc(s + "What happens to the standard deviation because of the mistake?", "It becomes much larger", ["It becomes much smaller", "It does not change", "It becomes negative"], "The standard deviation shows how far the values lie from the mean, and now one of them lies very far away.", key=f"y63o3{b}{sum(x)}")
@tpl("y63_norm", 2)
def _(R):
    mn, sd, what = R.choice([(100, 15, "a test of intelligence"), (50, 10, "a questionnaire on anxiety"), (500, 100, "an entrance test"), (20, 4, "a test of memory"), (70, 6, "a scale of well-being"), (30, 5, "a questionnaire on stress")]); k = R.choice([-2, -1, 1, 2]); z = R.choice([-2, -1, 0, 1, 2]); P = {-3: 0, -2: 2, -1: 16, 0: 50, 1: 84, 2: 98, 3: 100}; w = R.randrange(4); N = R.choice([200, 400, 1000, 2000, 5000])
    s = f"The scores on {what} are normally distributed. The mean is {mn} and the standard deviation is {sd}. "; f = "About 68% of the scores lie within one standard deviation of the mean and about 95% within two. "; x = mn + k * sd
    if w == 0: return an(R, s + f"What is the percentile rank of a score of {x}?", F(P[k]), [F(v) for v in (2, 16, 50, 84, 98, 68, 95, 34) if v != P[k]], f + f"The score lies {abs(k)} standard deviation{'s' if abs(k) > 1 else ''} {'above' if k > 0 else 'below'} the mean, so about {P[k]}% of the people scored lower.", key=f"y63n0{x}{sd}")
    if w == 1:
        a, b = sorted([k, z])
        if a == b: return None
        v = {(-2, -1): 14, (-2, 0): 48, (-2, 1): 82, (-2, 2): 95, (-1, 0): 34, (-1, 1): 68, (-1, 2): 82, (0, 1): 34, (0, 2): 48, (1, 2): 14}[a, b]
        return mc(s + f"About what percentage of the people score between {mn + a * sd} and {mn + b * sd}?", f"{v}%", [f"{q}%" for q in R.sample([q for q in (14, 34, 48, 68, 82, 95, 50) if q != v and abs(q - v) > 3], 3)], f + f"Between the mean and one standard deviation lie about 34%, and between one and two about 14%. Together: {v}%.", key=f"y63n1{a}{b}{sd}{mn}")
    if w == 2: return an(R, s + f"A group of {N} people takes the test. About how many of them score within one standard deviation of the mean?", F(68 * N, 100), [F(95 * N, 100), F(34 * N, 100), F(50 * N, 100), F(16 * N, 100)], f + f"${N} \\cdot 0.68 = {68 * N // 100}$.", key=f"y63n2{N}{sd}{mn}")
    return an(R, s + f"What score lies {['one', 'two'][abs(k) - 1]} standard deviation{'s' if abs(k) > 1 else ''} {'above' if k > 0 else 'below'} the mean?", F(x), [F(mn - k * sd), F(mn + k * sd * 2 if abs(k) == 1 else mn + k * sd // 2), F(mn + (3 if k > 0 else -3) * sd) if mn - 3 * sd > 0 else None, F(mn)], f"${mn} {'+' if k > 0 else '-'} {abs(k)} \\cdot {sd} = {x}$.", key=f"y63n3{k}{sd}{mn}")
@tpl("y63_scat", 2)
def _(R):
    t = R.choice(["p", "n", "0", "P", "N"]); m = {"p": .55, "n": -.55, "0": 0, "P": .96, "N": -.96}[t]; P = []
    for _ in range(18):
        a = R.uniform(.6, 9.4); u = (a - 5) / 4.4; b = 5 + 4.2 * (m * u + math.sqrt(1 - m * m) * R.uniform(-.95, .95)) if t in "pn0" else 5 + 4.2 * m * u + R.uniform(-.45, .45); P.append((round(a, 1), round(min(9.6, max(.4, b)), 1)))
    xs, ys = [p[0] for p in P], [p[1] for p in P]; mx, my = sum(xs) / 18, sum(ys) / 18; r = sum((a - mx) * (b - my) for a, b in P) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
    if t == "p" and not .42 < r < .72 or t == "n" and not -.72 < r < -.42 or t == "0" and abs(r) > .12 or t in "PN" and abs(r) < .9: return None
    N = R.choice([("hours of sleep", "mood"), ("hours of practice", "score"), ("stress", "errors"), ("screen time", "attention"), ("age", "speed"), ("noise", "memory")]); g = plot([0, 10], [0, 10], dots=P, xl=N[0], yl=N[1]); opt = {"p": "0.6", "n": "-0.6", "0": "0.0", "P": "0.95", "N": "-0.95"}; w = R.randrange(3); k = f"y63s{w}{P[0]}{P[1]}"
    d = {"p": "positive and moderate", "n": "negative and moderate", "0": "there is no linear relationship", "P": "positive and very strong", "N": "negative and very strong"}
    if w == 0: return mc("Each point shows two values of one person. Which correlation coefficient fits the graph best?", f"$r = {opt[t]}$", [f"$r = {opt[q]}$" for q in R.sample([q for q in opt if q != t], 3)], f"The direction of the cloud gives the sign, and its width the strength. Here: {d[t]}.", g=g, key=k)
    if w == 1: return mc("Each point shows two values of one person. How can the relationship be described?", d[t][0].upper() + d[t][1:], [d[q][0].upper() + d[q][1:] for q in R.sample([q for q in opt if q != t], 3)], "If the points rise from left to right, the correlation is positive. If they fall, it is negative. The closer they are to a line, the stronger it is.", g=g, key=k)
    a = f"People with more “{N[0]}” tend to have {'higher' if m > 0 else 'lower'} values of “{N[1]}”" if t != "0" else f"The value of “{N[0]}” tells nothing about “{N[1]}”"; o = [f"People with more “{N[0]}” tend to have {'lower' if m > 0 else 'higher'} values of “{N[1]}”", f"A higher value of “{N[0]}” is the proven cause of the values of “{N[1]}”", f"The value of “{N[0]}” tells nothing about “{N[1]}”" if t != "0" else f"People with more “{N[0]}” always have the same “{N[1]}”"]
    return mc("Each point shows two values of one person. Which conclusion is correct?", a, o, f"The correlation here is {d[t] if t != '0' else 'close to zero'}. A graph of this kind never shows a cause.", g=g, key=k)
@tpl("y63_r", 1)
def _(R):
    w = R.randrange(3); q = lambda v: f"$r = {'-' if v < 0 else ''}0.{abs(v):02d}$"; v = R.sample(range(5, 96), 4); v = [a * R.choice([1, -1]) for a in v]; L = ", ".join(q(a) for a in v)
    if min(abs(abs(a) - abs(b)) for i, a in enumerate(v) for b in v[:i]) < 6: return None
    if w == 0: b = max(v, key=abs); return mc("Which correlation is the strongest?", q(b), [q(a) for a in v if a != b], "The strength depends on the distance from zero. The sign shows only the direction.", key=f"y63r0{sorted(v)}")
    if w == 1: b = min(v, key=abs); return mc("Which correlation is the weakest?", q(b), [q(a) for a in v if a != b], "The closer the coefficient is to zero, the weaker the relationship is.", key=f"y63r1{sorted(v)}")
    b = v[0]; x, y = R.choice([("exercise", "stress"), ("hours of study", "the number of mistakes"), ("age", "reaction time"), ("the number of friends", "loneliness"), ("noise", "the quality of sleep"), ("income", "satisfaction")]); z = "moderate" if 30 <= abs(b) < 60 else "strong" if abs(b) >= 60 else "weak"
    if abs(b) in range(27, 34) or abs(b) in range(57, 64): return None
    return mc(f"The correlation between {x} and {y} is {q(b)}. What does this mean?", f"The relationship is {z}, and {'both variables rise together' if b > 0 else 'one variable falls as the other rises'}", [f"The relationship is {z}, and {'one variable falls as the other rises' if b > 0 else 'both variables rise together'}", f"The relationship is {'strong' if z == 'weak' else 'weak'}, and {'both variables rise together' if b > 0 else 'one variable falls as the other rises'}", f"{x[0].upper() + x[1:]} causes {abs(b)}% of {y}"], "The sign shows the direction, and the distance from zero shows the strength. A cause cannot be concluded.", key=f"y63r2{b}{x}")
@tpl("y63_eff", 2)
def _(R):
    sd = R.choice([2, 4, 5, 8, 10]); d = R.choice([F(1, 10), F(1, 5), F(1, 2), F(3, 5), F(4, 5), F(9, 10), F(6, 5)]); a = R.randint(20, 60); b = a + d * sd; w = R.randrange(3); t, m = R.choice([("a breathing exercise", "calmness"), ("a new reading program", "reading"), ("a course on sleep", "the quality of sleep"), ("a training of attention", "attention"), ("a music lesson every day", "memory")]); z = "small" if d <= F(1, 5) else "medium" if d < F(4, 5) else "large"
    if b.denominator not in (1, 2, 5): return None
    s = f"Researchers test {t}. The group with the program has a mean of {n_(b)} points in a test of {m}, and the control group has a mean of {a}. The standard deviation in both groups is {sd}. "; f = f"$\\frac{{{n_(b)} - {a}}}{{{sd}}} = {n_(d)}$. "
    if w == 0: return an(R, s + "What is the effect size (the difference of the means divided by the standard deviation)?", d, [b - a, (b - a) * sd, d * 2, 1 / d if (1 / d).denominator in (1, 2, 5) else None, d + 1], f + "An effect size has no unit.")
    if w == 1: return mc(s + "How large is the effect, if 0.2 counts as small, 0.5 as medium, and 0.8 as large?", z[0].upper() + z[1:], [x for x in ("Small", "Medium", "Large") if x.lower() != z] + ["There is no effect at all"], f + f"This is a {z} effect.", key=f"y63e1{d}{sd}{a}{t}")
    return mc(s + "What does the difference of the means show?", f"On average the group with the program scored {n_(b - a)} points more than the control group", [f"Each person in the group with the program scored {n_(b - a)} points more than before", f"The program helped {n_(b - a)}% of the participants", f"The control group lost {n_(b - a)} points during the study"], f"${n_(b)} - {a} = {n_(b - a)}$. A mean describes a group and not every single person.", key=f"y63e2{d}{sd}{a}{t}")
case1("y63_case", 2, Y63, """
positive skew ^k : Most people in a village earn little, and a few are very rich. ;; A test was so hard that nearly all the scores are low and only a few are high.
negative skew ^k : A test was very easy. Nearly all the scores are high, and a few are very low. ;; Most people live to be over 70, and a few die young.
bimodal distribution ^k : In a class half of the students already knew the topic and half did not. The scores form two hills. ;; The body heights of a group of men and women are shown in one graph, and it has two peaks.
normal curve ^k : The heights of 5000 women form a symmetrical hill: most are close to the average, and very short and very tall ones are equally rare.
regression toward the mean : After the best game of his life a player does only fairly well in the next one. ;; Parents punish a child after an especially bad day. The next day is better, as it would have been without punishment.
statistical significance : The probability that the difference arose by chance alone is 2%. ;; Researchers write “p < 0.05” next to a difference between two groups.
effect size : A medicine shortens a cold by only one hour. The difference is not due to chance, but researchers call it tiny. ;; Two studies use different scales, so a team compares how large their differences are in standard deviations.
percentile rank : Sanzhar did better than 91% of all who took the test.
standard deviation : Two classes have the same mean. In one of them the scores are close together, and in the other one far apart. ;; The average distance of the scores from the mean is about six points.
""", "Which statistical concept fits this best?", "Which example fits this concept best: {}?")
deck1("y63_deck", 2, """
A difference between two groups is statistically significant but very small. What does this mean? | It is probably not due to chance, but it hardly matters in practice | It is due to chance ;; It is important for everyone, because every significant result is large ;; The study has too few participants | In very large samples even tiny differences become significant.
Two classes have a mean of 75. The standard deviation is 4 in class A and 15 in class B. What follows? | The scores in class B are more spread out | Most of the students in class B have better scores ;; Class A has more students ;; In class A everybody has 75 points | The mean says nothing about how different the scores are.
Why do reports about income usually give the median? | A few very rich people pull the mean up | The median is always larger than the mean ;; The mean cannot be calculated for money ;; The median uses all values equally | With a positive skew the mean is higher than the median.
In which distribution are the mean, the median, and the mode the same? | In a normal curve | In a distribution with positive skew ;; In a distribution with negative skew ;; In a bimodal distribution | It is symmetrical and has one peak in the middle.
A newspaper graph begins its vertical axis at 95 and not at 0. What is the effect? | Small differences look large | Large differences look small ;; The data become wrong ;; The mean changes | Always look at the numbers on the axis.
A student has a percentile rank of 70 on a test. What does this mean? | 70% of the people who took the test scored lower | The student solved 70% of the tasks ;; 70% of the people scored higher ;; The student has an intelligence quotient of 70 | A percentile rank compares a person with others.
Students with the worst results on the first test get a special tea, and they do better on the second test. Which explanation must be considered? | Regression toward the mean | Hindsight bias ;; The bystander effect, because nobody else helped ;; A bimodal distribution | After extreme results the next ones are usually closer to the average, even without tea.
With a larger random sample the same difference becomes significant. Why? | Chance has less influence on the mean of a large sample | The difference between the groups becomes larger with each person ;; The standard deviation becomes zero ;; The hypothesis becomes more general | This is why small studies are less reliable.
The correlation between the size of shoes and reading ability in children is strong. What is the best explanation? | Age affects both | Large feet help with reading ;; Reading makes feet grow ;; Correlation is not possible with shoes | This is the third-variable problem.
What does a correlation of 0 in a scatterplot look like? | The points form a cloud without a direction | The points lie on a line that rises from left to right ;; The points lie on a falling line ;; There are no points | There is no linear relationship between the variables.
""")
facts1("y63_fact", 1, "statistics in psychology", """
+ The median is the middle value.
+ One extreme value changes the mean more than the median.
+ A correlation of −0.8 is stronger than one of 0.5.
+ In a normal curve about 68% of the values lie within one standard deviation of the mean.
+ A large standard deviation means that the values are spread out.
+ Statistical significance is about the role of chance.
+ The correlation coefficient lies between −1 and +1.
+ Effect size shows how large a difference is.
- The mode is the sum of all values divided by their number.
- A negative correlation means that there is no relationship.
- A correlation can be 1.7.
- A significant result is always important in everyday life.
- The range is the middle value of a list.
- In a positive skew most values are very high.
- The mean is never changed by extreme values.
- A percentile rank shows how many tasks a person has solved.
""")
