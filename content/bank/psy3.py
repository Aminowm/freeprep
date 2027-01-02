"""AP Psychology, part 3: development and learning. English only."""
from .core import *
from .bio_ap import deck1, facts1, terms1
from .env import trend1, order1
from .psy import case1, expt1, corr1, keep

# ================= 3.1 physical development, themes and methods =================
Y31 = """
developmental psychology = the study of how people change physically, mentally, and socially throughout life
cross-sectional study = people of different ages are compared at the same time
longitudinal study = the same people are studied again and again over a long time
teratogen = a harmful influence, such as alcohol or a virus, that can damage a child before birth
maturation = biological growth that unfolds in a fixed order, largely independent of experience
rooting reflex = a newborn turns the head toward a touch on the cheek and looks for food
fine motor skills = small, exact movements, such as holding a pencil
gross motor skills = large movements of the body, such as walking and jumping
visual cliff = a glass table with an apparent drop, which tests whether babies perceive depth
critical period = a limited time in which an ability must develop, or it will not develop normally
imprinting = a young animal follows the first moving thing that it sees soon after hatching
adolescence = the time between childhood and adulthood
puberty = the time of physical growth in which a person becomes able to have children
menarche = the first menstrual period
menopause = the end of menstruation and of the ability to have children
gender = the roles and expectations that a society connects with being a man or a woman
socialization = learning the rules and roles of a society from other people
"""
terms1("y31_term", 1, Y31)
case1("y31_case", 1, Y31, """
cross-sectional study ^m : In one week researchers test the memory of people who are 20, 40, 60, and 80 years old. ;; A team compares the friendships of first, fifth, and ninth graders in the same month.
longitudinal study ^m : Researchers test the same 500 children at the ages of 3, 10, 20, and 40. ;; For thirty years a team asks the same people every five years how satisfied they are.
teratogen : A mother drank a lot of alcohol during pregnancy, and her child has learning problems and unusual facial features. ;; A virus that a woman had in the third month of pregnancy damages the hearing of her child.
rooting reflex : A nurse strokes the cheek of a newborn, and the baby turns its head and opens its mouth.
maturation : Babies all over the world sit before they stand and stand before they walk. ;; Twins begin to walk at almost the same age, although only one of them has practiced.
visual cliff : A baby crawls to the edge of a glass plate, looks down, and does not go on, although the mother calls.
critical period : Ducklings follow a moving object only if they see it in the first hours of their life. ;; A kitten whose eye was covered in its first weeks never sees well with this eye.
imprinting : Young geese follow a scientist everywhere, because he was the first thing that they saw move.
fine motor skills ^k : A four-year-old learns to button a shirt. ;; A girl uses scissors to cut out a star.
gross motor skills ^k : A toddler climbs the stairs. ;; A boy learns to hop on one leg.
menopause : At the age of 51 a woman no longer has periods, and her body makes less estrogen.
puberty : Within a year a boy grows by ten centimeters, and his voice breaks.
socialization : A girl gets dolls and her brother toy cars, and both learn what people around them expect. ;; A boy is told that boys don't cry, and he begins to hide his tears.
""", "Which term fits this situation best?", "Which situation fits this term best: {}?")
case1("y31_theme", 2, """
stability = a trait stays much the same throughout life
change = a trait becomes different with age and experience
continuous development = growth is gradual, like a ramp
discontinuous development = growth takes place in distinct stages, like a staircase
nature = genes and biology shape the person
nurture = surroundings and experience shape the person
""", """
stability ^a : A shy toddler becomes a shy schoolchild and later a shy adult. ;; A study finds that calm babies are mostly calm at the age of thirty too.
change ^a : A wild teenager becomes a careful and patient father. ;; Many people become more conscientious between the ages of 20 and 40.
continuous development ^b : A researcher says that memory improves a little every month, without any jumps. ;; A child learns new words every day, and the vocabulary grows steadily.
discontinuous development ^b : A psychologist says that children of six think in a completely different way from children of eight, as if they had climbed a step. ;; A theory divides childhood into four stages with their own rules.
nature ^c : A scientist explains that babies walk at about one year because of the maturing of the brain. ;; A researcher traces a child's temperament back to the genes.
nurture ^c : A boy speaks two languages, because his grandparents speak to him in the second one. ;; A psychologist explains a girl's self-confidence by the way her parents raised her.
""", "Which idea of developmental psychology does this fit best?", "Which example fits this idea best: {}?")
deck1("y31_deck", 2, """
What is the main weakness of a cross-sectional study of memory in old age? | Differences may come from the generation and not from age | It takes forty years ;; Many participants leave the study in the course of the years ;; The same people are tested too often | People of 80 grew up with other schools and other food than people of 20.
What is the main weakness of a longitudinal study? | It takes long and costs much, and participants drop out | It compares people of different generations and not the same people at different ages ;; It cannot show how a person changes ;; It lasts only one day | Those who stay may differ from those who leave.
Nobody can say on which day a baby will take the first step, but the age range can be predicted. Why? | Maturation follows a similar order in all children, although the exact time differs | Every child walks on the same day of life ;; Walking depends only on the training by parents, and every family trains in its own way ;; Children walk before they can sit | The order is almost universal. The pace varies.
Why are babies laid down to sleep on their back, although they then crawl a little later? | It lowers the risk of sudden death, and the delay does not matter later | It speeds up the development of speech, and speech is more important than crawling ;; It prevents the rooting reflex ;; It makes the babies left-handed | Experience can shift motor development slightly, but the order stays.
What does the visual cliff show about babies who can crawl? | They perceive depth | They cannot see farther than 20 cm ;; They are afraid of glass in general ;; They recognize only their mother | Most of them refuse to crawl over the apparent drop.
How does vision usually change in middle and late adulthood? | The lens becomes stiff, and it is harder to see near objects | Near objects are seen better than in youth ;; The blind spot disappears ;; The cones turn into rods, and colors look brighter than before | Hearing of high tones, strength, and speed of reaction decline too.
Which change helps teenagers to reason better at the end of adolescence? | The prefrontal cortex matures | The medulla grows larger ;; The number of hair cells in the ear rises ;; The rooting reflex returns | This area develops until the middle of the twenties. This explains some of the risky behavior before.
A psychologist says: “A critical period for language means that it is best learned early.” Which finding supports this? | Children who hear no language in their first years never speak it completely | Adults who move to another country learn thousands of new words within a few years ;; Babies can sit before they can walk ;; Teenagers sleep longer than adults | Many psychologists speak of a sensitive period, because some learning remains possible later.
Which influence on a child before birth is a teratogen? | Nicotine that the mother takes in | The music that the mother hears ;; The genes of the father ;; The normal growth of the brain | Teratogens are harmful influences from outside.
How do children learn what their society expects of girls and boys? | By observing others and by praise and disapproval | Through the rooting reflex ;; Through maturation alone ;; Through imprinting in the first hours after birth | This is gender socialization. It differs from culture to culture.
""")
facts1("y31_fact", 1, "physical development", """
+ A longitudinal study follows the same people over time.
+ Babies usually sit before they walk.
+ Alcohol during pregnancy can harm the child.
+ Newborns have reflexes that help them to survive.
+ The prefrontal cortex is still developing during adolescence.
+ Reaction speed usually declines in late adulthood.
+ Gender roles differ between cultures.
+ Most babies who can crawl avoid an apparent drop.
- A cross-sectional study tests the same people for thirty years.
- The order of motor development is different in every child.
- Nothing that a mother drinks can reach the child before birth.
- The brain is fully developed at the age of ten.
- Imprinting has been shown in human babies in the same form as in geese.
- Menopause is the beginning of puberty.
- Hearing improves steadily until the age of 80.
- Gender roles are the same in all societies.
""")
corr1("y31_corr", 3, """
Researchers ask 300 mothers how much they smoked during pregnancy and weigh their newborns. They find {r}. | smoking during pregnancy | the birth weight | -0.48..-0.32 | poor nutrition of the mother | more smoking ;; less smoking | a higher birth weight ;; a lower birth weight
""")
trend1("y31_trend", 2, """
The same group of people took a test of reaction time at different ages. | age | years | 10, 20, 40, 60, 80 | reaction time | ms | 390, 260, 285, 340, 450 | Reactions were fastest at about 20 years of age and then became slower | Reactions became faster and faster throughout life ;; Reaction time did not depend on age ;; Children of ten had the fastest reactions | The nervous system matures until early adulthood and then slows down little by little | Older people no longer have motor neurons ;; The cerebellum develops only after the age of 60 ;; The people in the study changed from year to year | A smaller number means a faster reaction. The same people were tested, so this is a longitudinal study.
""")

# ================= 3.2 cognitive development =================
Y32 = """
sensorimotor stage = from birth to about two years: the child explores the world with the senses and with movements
preoperational stage = from about two to seven years: the child uses words and images but does not yet reason logically
concrete operational stage = from about seven to eleven years: the child reasons logically about concrete things
formal operational stage = from about twelve years: the person can think about abstract ideas and test hypotheses
object permanence = knowing that things exist even when they cannot be seen
conservation = knowing that the amount stays the same when only the shape changes
reversibility = knowing that an action can be undone in thought
animism = the belief that things such as the sun or a toy are alive and have feelings
egocentrism = the inability to see a situation from another person's point of view
theory of mind = the understanding that other people have their own thoughts and beliefs
mental symbol = a word or an image that stands for a thing
scaffolding = support by a more skilled person that is reduced step by step
zone of proximal development = tasks that a learner can do with help but not yet alone
crystallized intelligence = knowledge and vocabulary that grow with experience
fluid intelligence = quick and abstract reasoning, which declines with age
dementia = a severe loss of mental abilities caused by a disease of the brain
"""
terms1("y32_term", 1, Y32)
case1("y32_stage", 1, Y32, """
sensorimotor stage : Eight-month-old Mira shakes everything, puts it into her mouth, and listens to the sound. ;; A baby drops a spoon from the chair again and again to see what happens. ;; A baby cries when the mother leaves the room, as if she no longer existed.
preoperational stage : Three-year-old Ben covers his own eyes and believes that no one can see him. ;; A four-year-old thinks that a tall, narrow glass holds more juice than a wide one with the same amount. ;; A girl of five says that the table is mean, because she bumped into it. ;; A boy uses a banana as a phone, but he cannot explain why two rows of coins have the same number.
concrete operational stage : Eight-year-old Sara explains that the clay weighs the same after it has been rolled flat. ;; A boy of nine sorts his cards by year and by country, but he has trouble with the question “What if people had no thumbs?” ;; A child understands that if 7 + 5 = 12, then 12 − 5 = 7.
formal operational stage : A girl of fifteen discusses what justice would look like in an ideal state. ;; A teenager changes one factor after the other to find out what the speed of a pendulum depends on. ;; A boy answers the question “What would happen if nobody could lie?” with a chain of logical arguments.
""", "Which stage of Piaget's theory does this fit best?", "Which example fits this stage of Piaget's theory: {}?")
case1("y32_case", 2, Y32, """
object permanence : A baby pulls away a blanket, because it knows that the ball is under it. ;; For the first time a baby looks for a toy that has rolled under the sofa.
conservation : A child says that a broken cookie is still the same amount of cookie. ;; A girl knows that water does not become more when it is poured into a taller glass.
animism : “The moon is following us because it likes me,” says a boy of four. ;; A girl puts a blanket over her toy car so that it does not feel cold.
egocentrism ^e : A girl nods on the phone and does not understand that her grandmother cannot see it. ;; A boy gives his mother a toy truck for her birthday, because he would like one himself.
theory of mind ^e : A child knows that her brother will look for the chocolate in the old place, because he has not seen that it was moved. ;; A boy hides a surprise and is happy that his father does not know about it yet.
scaffolding ^v : A father holds the bicycle at first, then only the seat, and at last he lets go. ;; A teacher gives a complete example, then one with gaps, and then a task without help.
zone of proximal development ^v : A girl can solve a puzzle with hints from her aunt, but not alone. ;; A tutor picks tasks that are too hard for a student alone but not with a little help.
crystallized intelligence ^f : A woman of 75 solves crossword puzzles faster than her grandchildren. ;; An old judge knows more about the law than he ever did.
fluid intelligence ^f : A man of 70 needs longer than before to find the rule in a new kind of number puzzle. ;; A student finds the pattern in figures that she has never seen before.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
case1("y32_who", 3, """
Piaget = children build their thinking in stages, mainly by exploring the world themselves
Vygotsky = children learn through language and with the help of others, and culture shapes their thinking
fluid and crystallized intelligence = some abilities fall with age and others keep growing
theory of mind = a child understands that others can have a false belief
""", """
Piaget : A psychologist says that a child of five cannot learn conservation by explanation and has to reach the next stage. ;; A kindergarten lets children experiment alone with sand and water, so that they change their own schemas. ;; A researcher describes a child as a little scientist who makes discoveries alone.
Vygotsky : A teacher lets stronger and weaker students solve a task together. ;; A psychologist says that the words a child hears become the tools of the child's thinking. ;; A school gives each child tasks slightly above the present level, with an adult at the side.
fluid and crystallized intelligence : In a test, people of 65 are better at explaining words and worse at quick puzzles than people of 25. ;; A mathematician made his greatest discoveries at 25, and a historian wrote her best book at 70.
theory of mind : A child sees that a candy box holds pencils. Asked what a friend will expect in it, the child says “candy”. ;; A girl explains that her brother is sad because he believes that his dog is lost.
""", "Which theory or idea does this fit best?", "Which example fits this best: {}?")
deck1("y32_deck", 2, """
Later researchers found that babies look longer at “impossible” events at only a few months of age. What does this mean for Piaget's theory? | Children understand more at an earlier age than Piaget believed | Babies cannot see at all ;; The stages follow each other in the reverse order of the one that Piaget described ;; Object permanence appears only in school | His description of the order has held up well, but he often underestimated children.
What is the most important difference between Piaget and Vygotsky? | Vygotsky stressed the role of other people and culture | Vygotsky denied that children develop ;; Piaget believed that children learn only from rewards ;; Piaget studied only old people | Piaget saw the child mainly as an explorer.
Two rows have six coins each. The coins in one row are pushed apart. A boy says that this row now has more coins. What is he missing? | Conservation | Object permanence ;; Imprinting ;; Crystallized intelligence | He judges by the length of the row.
A teacher helps less and less as a student becomes better. Which term describes this? | Scaffolding | Animism ;; Assimilation ;; Egocentrism | The support is like the frame around a building. It is taken away when the building stands.
What is typical of the preoperational child's pretend play? | One thing stands for another, which shows mental symbols | The child understands only real things ;; The child tests hypotheses in a systematic way ;; The child no longer uses words | A box can be a ship. This is a great step in thinking.
Which ability usually stays stable or even grows until late adulthood? | Vocabulary and general knowledge | Speed of reaction ;; The speed of solving completely new puzzles ;; Hearing of high tones | This is crystallized intelligence.
How does dementia differ from normal aging? | It is a disease that destroys brain cells and makes everyday life impossible in the end | It concerns only physical strength ;; It happens to everybody at 60 ;; It means that people need a little longer to recall names and learn more slowly than before | Small lapses of memory are a normal part of aging.
A child thinks that it rains because the clouds are sad. Which concept is this? | Animism | Conservation ;; Reversibility ;; Theory of mind | Lifeless things are given feelings.
A teenager thinks about whether life would have meaning without death. Which stage does this fit? | Formal operational | Concrete operational ;; Preoperational ;; Sensorimotor | Abstract and hypothetical questions are typical of this stage.
Which child is in the zone of proximal development for reading a certain book? | The child can read it when someone explains the difficult words | The child reads it fluently and understands it without any help ;; The child does not know any letters ;; The child has read it five times | The zone lies between what one can do alone and what is still impossible.
""")
facts1("y32_fact", 1, "cognitive development", """
+ Object permanence develops in the sensorimotor stage.
+ Children in the concrete operational stage understand conservation.
+ Abstract reasoning is typical of the formal operational stage.
+ Vygotsky stressed the role of other people in learning.
+ Preoperational children can use one thing as a symbol for another.
+ Fluid intelligence usually declines with age.
+ Scaffolding is reduced as the learner improves.
+ Theory of mind lets a child understand that another person is mistaken.
- A newborn already understands conservation.
- Preoperational children easily see things from another person's point of view.
- Piaget believed that adults are in the sensorimotor stage.
- Crystallized intelligence falls sharply at the age of 30.
- The zone of proximal development contains only tasks that the learner can do alone.
- Vygotsky thought that language has no influence on thinking.
- Formal operations appear at about two years of age.
- Dementia is a normal part of growing up.
""")
order1("y32_order", 1, """
the stages of cognitive development according to Piaget | sensorimotor stage ; preoperational stage ; concrete operational stage ; formal operational stage | Each stage brings a new way of thinking.
""")
expt1("y32_expt", 3, """
Researchers randomly assign 96 four-year-olds to solve a puzzle with step-by-step hints or to try it alone. A week later each child gets a similar puzzle without help. | the kind of support | the ability to solve puzzles | the number of pieces placed correctly in five minutes | the children who try it alone | the children who get hints | the children with hints get a puzzle with larger pieces | four-year-olds
Researchers randomly assign 100 people over 65 to a course in a new language or to a course of light gymnastics. After six months they test the memory of all the participants. | the content of the course | memory | the number of words recalled from a list | the people in the gymnastics course | the people in the language course | the language course takes place twice as often | people over 65
""")
trend1("y32_trend", 2, """
Researchers asked children whether two balls of clay still have the same amount of clay after one of them has been rolled into a snake. | age | years | 4, 5, 6, 7, 8, 9 | correct answers | % | 9, 17, 36, 68, 88, 95 | Most children understood conservation from about seven years on | Most children of four understood conservation ;; Understanding became weaker with age ;; Age did not matter for the answers | At about this age children move to the concrete operational stage | Older children have larger hands for the clay ;; Younger children cannot see the clay ;; Children learn object permanence at seven | This fits Piaget's description of the change at about seven years.
People of different ages took a test of vocabulary. | age | years | 20, 35, 50, 65, 75 | score | points | 51, 58, 64, 67, 66 | Vocabulary grew until about 65 and then stayed nearly the same | Vocabulary was the largest at 20 ;; Vocabulary fell steadily with age ;; Vocabulary fell by half after 65 | Vocabulary belongs to crystallized intelligence | Vocabulary belongs to fluid intelligence ;; Older people have quicker reactions ;; The test contained only new puzzles | Knowledge that is used keeps growing with experience.
""")

# ================= 3.3 language =================
Y33 = """
language = a shared system of symbols with rules that can express an endless number of ideas
phoneme = the smallest sound that can change the meaning of a word
morpheme = the smallest part of a language that carries meaning, such as a prefix or a plural ending
semantics = the meaning of words and sentences
grammar = the whole system of rules of a language, for words as well as sentences
syntax = the rules for the order of words in a sentence
cooing = the vowel-like sounds that babies make at about two months
babbling = repeated syllables such as “ba-ba” at about six months, in which sounds of many languages occur
one-word stage = at about one year a single word stands for a whole idea
telegraphic speech = short sentences of two or three important words, without small grammatical words
overgeneralization = a rule is applied to words that are exceptions, as in “he goed”
nonverbal gesture = a movement, such as pointing, that expresses a meaning without words
"""
terms1("y33_term", 1, Y33)
case1("y33_case", 1, Y33, """
phoneme ^u : The words “bat” and “pat” differ in one sound only, and this changes the meaning. ;; A learner does not hear the difference between “light” and “right”.
morpheme ^u : The ending “-s” in “cats” shows that there is more than one. ;; The “un-” in “unhappy” turns the meaning into the opposite.
semantics ^g : A boy asks whether “bank” means a place for money or the side of a river. ;; The sentence “The stone ate a dream” is built correctly, but it makes no sense.
syntax ^g : “Ball the red is” sounds wrong, although every word is known. ;; A learner of English puts the adjective after the noun: “a car red”.
cooing : A baby of two months lies in bed and says “ooh” and “aah”.
babbling : A baby of seven months says “da-da-da” and means nothing by it. ;; The sounds of a Japanese and a French baby of six months are still almost alike.
one-word stage : A child says “Juice!” and means “I want some juice.” ;; A toddler points at the door and says “Out!”
telegraphic speech : “Daddy go car,” says a child of two. ;; A girl says “More milk” and leaves out “I would like some”.
overgeneralization : “I runned home,” says a four-year-old, although his parents never say it. ;; A girl speaks of two “foots” and three “mouses”.
nonverbal gesture : A baby of eleven months cannot speak yet, but it points at the banana.
""", "Which term fits this example best?", "Which example fits this term best: {}?")
@tpl("y33_morph", 2)
def _(R):
    W = [("unhappiness", 3, "un-, happy, -ness"), ("cats", 2, "cat, -s"), ("teachers", 3, "teach, -er, -s"), ("replayed", 3, "re-, play, -ed"), ("banana", 1, "banana"), ("river", 1, "river"), ("impossible", 2, "im-, possible"), ("walking", 2, "walk, -ing"), ("carelessly", 3, "care, -less, -ly"), ("dogs", 2, "dog, -s"), ("unbreakable", 3, "un-, break, -able"), ("window", 1, "window"), ("disagreements", 4, "dis-, agree, -ment, -s"), ("elephant", 1, "elephant"), ("quickly", 2, "quick, -ly"), ("unlocked", 3, "un-, lock, -ed"), ("friendliness", 3, "friend, -li- (from -ly), -ness"), ("table", 1, "table")]
    w = R.randrange(2); x, k, p = R.choice(W)
    if w == 0: return mc(f"How many morphemes does the word “{x}” have?", str(k), [str(i) for i in (1, 2, 3, 4, 5) if i != k][:3], f"A morpheme is the smallest part with a meaning: {p}. Syllables do not matter here.", key=f"y33m{x}" + ("~" if W.index((x, k, p)) % 3 == 2 else ""))
    o = R.sample([a for a in W if a[1] != k], 3); return mc(f"Which word has exactly {k} morpheme{'s' if k > 1 else ''}?", x, [a[0] for a in o], f"The parts with a meaning are: {p}.", key=f"y33n{x}")
@tpl("y33_phon", 2)
def _(R):
    W = [("ship", 3, "sh, i, p"), ("cat", 3, "c, a, t"), ("stop", 4, "s, t, o, p"), ("bee", 2, "b, ee"), ("chin", 3, "ch, i, n"), ("frog", 4, "f, r, o, g"), ("see", 2, "s, ee"), ("phone", 3, "ph, o, n"), ("lamp", 4, "l, a, m, p"), ("knee", 2, "n, ee"), ("fish", 3, "f, i, sh"), ("plant", 5, "p, l, a, n, t"), ("shoe", 2, "sh, oe"), ("desk", 4, "d, e, s, k"), ("think", 4, "th, i, ng, k"), ("spend", 5, "s, p, e, n, d")]
    x, k, p = R.choice(W); return mc(f"How many phonemes does the word “{x}” have?", str(k), [str(i) for i in (k - 1, k + 1, k + 2, k + 3) if i > 0][:3], f"Count the sounds and not the letters: {p}.", key=f"y33p{x}" + ("~" if W.index((x, k, p)) % 3 == 2 else ""))
case1("y33_fine", 3, """
critical period for language = language is learned completely only if a child hears or sees it early
inborn readiness for language = children are born with an ability to find the rules of a language
learning by imitation and reward = children copy what they hear and are praised for it
language shapes thought = the words of a language influence what people notice and remember
""", """
critical period for language : A girl who grew up without language until the age of thirteen learns many words, but never the grammar. ;; Deaf children who learn sign language early use it better than those who begin at twelve. ;; People who move to a new country at the age of five speak its language without an accent, and their parents do not.
inborn readiness for language : Deaf children who were never taught a sign language invent one with its own rules. ;; Children say “I goed”, although no adult has ever said it to them. ;; Children all over the world pass through cooing, babbling, and one-word speech in the same order.
learning by imitation and reward : A baby says “ma-ma”, the mother laughs and hugs it, and the baby says it more often. ;; A boy in Scotland speaks with the accent of his family. ;; A child repeats a swear word that the father has used.
language shapes thought : Speakers whose language has two words for blue tell the two shades apart a little faster. ;; People whose language always names north and south keep their sense of direction even inside buildings.
""", "Which idea about language does this finding support best?", "Which finding supports this idea best: {}?")
deck1("y33_deck", 2, """
“He goed to school.” Why is this mistake a good sign for the development of a child? | The child has discovered the rule for the past tense | The child repeats exactly what adults say ;; The child has stopped learning and repeats old words ;; The child is still in the babbling stage | Before that, children often say “went” correctly, because they have only copied it.
In which order do these appear in a child? | Cooing, babbling, one word, telegraphic speech | Babbling, cooing, telegraphic speech, one word ;; One word, cooing, babbling, telegraphic speech ;; Telegraphic speech, one word, babbling, cooing | The order is the same in all cultures, also for children who learn sign language.
“The old man the boat.” Readers are confused at first. Which part of language helps them to understand it? | Syntax, because the role of each word in the sentence has to be found | Phonemes, because the sounds are unusual ;; Morphemes, because the words in the sentence have too many different endings ;; Cooing, because the sentence is short | Here “man” is a verb: old people work on the boat.
By about ten months babbling begins to sound like the language of the home. What does this show? | Experience shapes which sounds the child keeps | Babies forget all sounds at this age ;; The child understands syntax ;; The environment has no influence on language | At first babies can distinguish the sounds of all languages.
How do babies communicate before they can speak? | They point, look, and change their voice | They use telegraphic speech with two words ;; They write simple signs ;; They do not communicate at all | Gestures are found in all cultures and prepare the child for speech.
A parrot says “Good morning” at any time of the day. Why do most psychologists not call this language? | It does not combine words by rules to express new ideas | It makes sounds ;; Its voice is too high, and it makes mistakes in pronunciation ;; It learned the words from people | Language is generative: it can produce sentences that no one has said before.
Which child uses telegraphic speech? | “Mommy eat apple” | “Ba-ba-ba” ;; “Milk!” ;; “I think that she has already eaten the apple” | Only the words with the most meaning are used.
A mother corrects “two mouses” ten times, and the child keeps saying it. What does this suggest? | Children do not learn grammar by correction alone | The child does not hear well ;; The child has not yet learned any rule of grammar ;; The child is punished too rarely | Overgeneralization disappears with time, when the child has heard the exceptions often enough.
""")
facts1("y33_fact", 1, "language", """
+ A phoneme is a unit of sound.
+ A morpheme is a unit of meaning.
+ Babbling comes before the first words.
+ Syntax concerns the order of words.
+ Children in all cultures pass through similar stages of language.
+ Language can express ideas that no one has expressed before.
+ Telegraphic speech leaves out small grammatical words.
- Semantics is the study of the sounds of a language.
- Cooing begins at the age of two years.
- Each letter of a word is always exactly one phoneme.
- Overgeneralization shows that a child knows no rules.
- Deaf children do not babble with their hands or learn a language.
- The first words appear before cooing.
- A word can never consist of a single morpheme.
""")
trend1("y33_trend", 2, """
Researchers tested the grammar of immigrants who had come to the country at different ages and had lived there equally long. | age on arrival | years | 5, 10, 15, 25, 35 | score on the grammar test | points | 268, 256, 237, 214, 210 | The earlier people had arrived, the better their grammar was | People who arrived as adults had the best grammar ;; The age on arrival did not matter ;; The score rose again after the age of 25 | Language is learned most easily during a sensitive period in childhood | Children had lived in the country longer than the adults ;; Adults do not have any phonemes ;; The test was given in another language | All had lived in the country equally long, so the difference comes from the age at the beginning.
A diary shows how many words a child could say. | age | months | 12, 15, 18, 21, 24 | words | - | 4, 18, 55, 130, 290 | The vocabulary grew faster and faster | The vocabulary grew by the same number each month ;; The vocabulary stopped growing at 18 months ;; The child forgot words in the second year | Children quickly connect new words with things in this phase | Children stop babbling because their hearing gets worse ;; The child reads most of the new words ;; The child learns only by being corrected | Compare the increase from step to step.
""")
expt1("y33_expt", 2, """
Researchers randomly assign 80 babies of nine months to play with a person who speaks Chinese to them or to hear the same sentences from a screen. Later they test whether the babies can tell two Chinese sounds apart. | the source of the language | the recognition of foreign sounds | the share of trials in which a baby turns its head at a change of sound | the babies with the screen | the babies with the live speaker | the babies with the live speaker get twice as many sessions | babies
""")

# ================= 3.4 social and emotional development =================
Y34 = """
ecological systems theory = a child develops within layers of surroundings, from the family to the whole culture
microsystem = the people with direct contact to the child, such as family, teachers, and friends
mesosystem = the connections between the groups around a child, such as between parents and school
exosystem = surroundings that affect the child indirectly, such as the workplace of the parents
macrosystem = the culture, laws, and values in which the child lives
chronosystem = the time in life and the historical events that affect the child
authoritarian parenting = strict rules and punishment, with little explanation and little warmth
authoritative parenting = clear rules together with warmth and explanations
permissive parenting = much warmth, but few rules and limits
secure attachment = the child explores near the parent, is upset at separation, and is easily comforted
avoidant attachment = the child hardly reacts when the parent leaves or comes back
anxious attachment = the child clings, is very upset at separation, and is hard to comfort
disorganized attachment = the child behaves in a contradictory way and seems afraid or confused
temperament = a person's inborn style of reacting, such as easy, slow to warm up, or difficult
parallel play = children play next to each other but not with each other
imaginary audience = the belief of teenagers that everybody is watching them
personal fable = the belief of teenagers that they are unique and that nothing can happen to them
social clock = the expectations of a culture about the right age for work, marriage, or children
emerging adulthood = the time from about 18 to 25, between adolescence and full independence
"""
terms1("y34_term", 1, Y34)
case1("y34_parent", 1, Y34, """
authoritarian parenting ^p : “You'll be home at eight. Why? Because I say so!” ;; A father punishes every mistake and does not allow any discussion. ;; Parents demand obedience and rarely show affection.
authoritative parenting ^p : “You'll be home at eight, because there is school tomorrow. If there is a special event, we can talk about it.” ;; A mother sets clear limits, explains them, and listens to her son. ;; Parents expect homework to be done, and they help when something is difficult.
permissive parenting ^p : “Stay out as long as you like, dear!” ;; A mother is loving, but she never insists on any rule. ;; Parents let their son of seven decide when to go to bed and what to eat.
secure attachment ^a : A girl cries when her father leaves, is happy when he returns, and soon plays on. ;; A toddler explores the room and looks back at the mother from time to time.
avoidant attachment ^a : A boy does not look up when his mother leaves the room, and he ignores her when she returns. ;; A child treats the parent and a stranger almost alike.
anxious attachment ^a : A girl clings to her mother, screams when she leaves, and pushes her away when she returns. ;; A toddler does not explore at all and can hardly be comforted after a separation.
disorganized attachment ^a : A child walks toward the father, stops, turns away, and freezes. ;; A toddler who has been mistreated shows fear and longing at the same time when the parent returns.
""", "Which style of parenting or attachment is this?", "Which example fits this best: {}?")
case1("y34_eco", 2, Y34, """
microsystem : A boy is often teased by the children in his class. ;; A grandmother reads to her grandson every evening.
mesosystem : The teacher calls the parents, and together they agree on how to help the girl. ;; A mother gets to know the parents of her son's best friend, and they plan a trip.
exosystem : A father's factory changes its shifts, and he no longer sees his daughter in the evening. ;; The town council closes a library, and children have no quiet place to read.
macrosystem : In a girl's country there is a law that all children must go to school. ;; A child grows up in a culture that values the family more than the individual.
chronosystem : Parents divorce when their son is five, and this affects him differently than if he were fifteen. ;; A generation of students spent a year at home because of a pandemic.
""", "Which system of the ecological theory does this fit best?", "Which example fits this system best: {}?")
ERIK = """
trust and mistrust = first year: does someone take care of me?
autonomy and shame = second and third year: may I do things on my own?
initiative and guilt = ages three to six: may I make plans and try things?
industry and inferiority = school age: can I do things well compared with others?
identity and role confusion = adolescence: who am I, and who do I want to be?
intimacy and isolation = early adulthood: can I share my life with someone?
generativity and stagnation = middle adulthood: am I doing something for the next generation?
integrity and despair = old age: was my life worthwhile?
"""
case1("y34_erik", 2, ERIK, """
trust and mistrust : A baby cries, and someone always comes and feeds it. ;; A baby who is often left alone becomes fearful and withdrawn.
autonomy and shame : “Me do it!” shouts a two-year-old and puts the shoes on the wrong feet. ;; A toddler wants to choose the cup herself and gets angry when her father does it.
initiative and guilt : A girl of four decides to build a castle and tells the other children what to do. ;; A boy of five is scolded for his many questions and begins to feel bad about asking.
industry and inferiority : A boy of nine is proud of his grade and compares it with those of his classmates. ;; A girl of eight is always the last to finish her exercises and begins to think that she is not good at anything.
identity and role confusion : A sixteen-year-old tries out different clothes, hobbies, and beliefs. ;; A girl of fifteen wonders whether she is the person that her parents see in her.
intimacy and isolation : A woman of 25 asks herself whether she can open up completely to her partner. ;; A man of 27 avoids close relationships and feels lonely.
generativity and stagnation : A woman of 50 trains young colleagues and feels that she passes something on. ;; A man of 48 feels that he goes in circles and does nothing useful for anyone.
integrity and despair : A woman of 82 looks back on her life and is at peace with it. ;; An old man thinks bitterly of everything that he has missed.
""", "Which psychosocial conflict does this fit best?", "Which example fits this psychosocial conflict: {}?", near=True)
case1("y34_ident", 3, """
achievement = the person has explored different possibilities and made a choice
moratorium = the person is exploring and has not made a choice yet
foreclosure = the person has made a choice without exploring, often that of the parents
diffusion = the person is not exploring and has made no choice
""" + "imaginary audience = a teenager believes that everybody is watching\npersonal fable = a teenager believes to be unique and safe from danger\n", """
achievement : After internships in three professions Amina decides to become a nurse. ;; A young man has read about several religions and talked with many people, and now he knows what he believes.
moratorium : Ilyas takes courses in art, biology, and law, because he does not know yet what suits him. ;; A girl joins one club after another to find out what is important to her.
foreclosure : “I'll be a doctor, because everyone in my family is one,” says a boy who has never thought about anything else. ;; A girl has always wanted exactly the life that her parents planned for her.
diffusion : Asked about his plans, a student shrugs his shoulders. He has none, and it does not bother him. ;; A young woman has no goals and is not looking for any.
imaginary audience ^e : A girl does not want to go to school because of a pimple. “Everyone will stare at it!” ;; A boy trips in the cafeteria and is sure that the whole school will talk about it for weeks.
personal fable ^e : “Nobody has ever loved as I do!” writes a boy in his diary. ;; A teenager rides a motorcycle without a helmet. “Accidents happen only to others.”
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y34_deck", 2, """
Young monkeys could choose between a wire figure with milk and a soft cloth figure without milk. They spent most of the time with the cloth figure. What does this show? | Comfort through contact is important for attachment, not only food | Food is the only basis of attachment, because all the monkeys needed milk ;; Monkeys do not need a mother ;; Cloth contains more calories than milk | The result contradicted the view that babies love those who feed them.
Which style of parenting is connected with the best results in many studies of Western countries? | Authoritative | Authoritarian ;; Permissive ;; None, because there are no differences | The effects can differ between cultures. These are correlations.
A mother says: “My baby is difficult, so I must have done something wrong.” Which fact should comfort her? | Temperament differs from birth | All babies have the same temperament ;; Temperament is decided by the food of the baby ;; Babies choose their temperament | Parents influence development, but babies already differ in their reactions in the first weeks.
Two children of two sit in the same sandbox. Each builds a castle of his own and does not pay attention to the other. What is this called? | Parallel play | Pretend play ;; Personal fable ;; Mesosystem | It is typical of toddlers. Playing together comes later.
How do adverse childhood experiences, such as violence or neglect, affect later life on average? | They raise the risk of physical and mental illness | They have no influence anymore after the age of ten ;; They always lead to a criminal career ;; They improve the attachment style | The risk rises with the number of such experiences. Many people nevertheless do well.
Why is a girl of ten months afraid of strangers, although she smiled at everyone before? | She now distinguishes familiar people from unfamiliar ones | Her eyesight has become worse ;; She has lost the trust in her parents that she had before ;; She has reached adolescence | Separation anxiety and fear of strangers appear in the second half of the first year.
Why do people in some countries marry at 20 and in others at 32 on average? | The social clock depends on culture and time | The biological clock runs at different speeds ;; The stages of Piaget differ between countries ;; Temperament is the same everywhere | The expectations about the right age are not the same everywhere.
How do friendships usually change in adolescence? | They become closer, and teenagers share personal thoughts with friends | They disappear, and only the family matters ;; They become less important, because teenagers prefer to play side by side ;; They depend only on who lives next door | Time with peers increases, although parents remain important.
A student thinks about the lawyer she hopes to become and the lonely person she is afraid of becoming. What are these images called? | Possible selves | Imaginary audience ;; Social clocks ;; Temperaments | They can motivate present behavior.
How does early attachment relate to love relationships of adults? | People with secure attachment tend to trust partners more easily | Attachment style disappears after childhood ;; Every child with insecure attachment becomes a lonely adult ;; Only adults have an attachment style | The style can change through later experience.
""")
facts1("y34_fact", 1, "social and emotional development", """
+ Securely attached children use the parent as a base for exploring.
+ Authoritative parents combine clear rules with warmth.
+ The search for identity is typical of adolescence.
+ The workplace of the parents belongs to the exosystem.
+ Temperament can be observed in the first weeks of life.
+ Parallel play is typical of toddlers.
+ The social clock differs between cultures.
+ Contact and comfort are important for attachment.
- Permissive parents set many strict rules.
- Attachment depends only on who feeds the child.
- The conflict of integrity and despair belongs to early childhood.
- The family belongs to the macrosystem.
- A securely attached child never cries when the parent leaves.
- Authoritarian parents discuss every rule with their children.
- Foreclosure means that a person has explored many possibilities.
- All cultures expect marriage at the same age.
""")
corr1("y34_corr", 2, """
Researchers ask 1200 adults how many adverse experiences they had in childhood and test for symptoms of depression. They find {r}. | the number of adverse experiences | the symptoms of depression | 0.33..0.52 | poverty of the family | more adverse experiences ;; fewer adverse experiences | more symptoms ;; fewer symptoms
Researchers observe how warmly 250 parents treat their children and ask teachers about the behavior of the children. They find {r}. | the warmth of the parents | the problems of the child at school | -0.5..-0.33 | stress in the neighborhood | more warmth ;; less warmth | more problems at school ;; fewer problems at school
""")
order1("y34_order", 2, """
the first four psychosocial conflicts | trust and mistrust ; autonomy and shame ; initiative and guilt ; industry and inferiority | They cover the time from birth to the end of elementary school.
the last four psychosocial conflicts | identity and role confusion ; intimacy and isolation ; generativity and stagnation ; integrity and despair | They cover the time from adolescence to old age.
""")

# ================= 3.5 classical conditioning =================
Y35 = """
classical conditioning = learning to connect two stimuli, so that one of them announces the other
unconditioned stimulus = something that causes a response without any learning
unconditioned response = a natural reaction that does not have to be learned
conditioned stimulus = something neutral at first that causes a response after learning
conditioned response = a learned reaction to a stimulus that used to be neutral
acquisition = the first phase of learning, in which the connection is formed
extinction = the learned response becomes weaker, because the signal is no longer followed by the original stimulus
spontaneous recovery = a response that had disappeared comes back after a pause
generalization = stimuli that are similar to the learned signal cause the same response
discrimination = the response occurs only to the learned signal and not to similar stimuli
higher-order conditioning = a learned signal is used to teach a second signal
counterconditioning = a new, pleasant response replaces an unwanted one
taste aversion = disgust at a food after one experience of sickness
biological preparedness = some connections are learned very easily because they helped survival
habituation = the response to a harmless stimulus that is repeated becomes weaker
"""
terms1("y35_term", 1, Y35)
case1("y35_case", 1, Y35, """
acquisition : On the third day a puppy begins to run to the door as soon as it sees the leash. ;; After four rides with the sound of a drill, a boy's heart begins to race when he sees the dentist's sign.
extinction : The bell rings again and again without food, and the dog stops drooling. ;; For months nothing bad has happened at the dentist's, and the sign no longer frightens the boy.
spontaneous recovery : A dog had stopped drooling at the bell. After two days of rest it drools again at the first sound. ;; A man's fear of elevators was gone. After a long vacation it suddenly returns for a moment.
generalization ^g : A boy who was bitten by a poodle is afraid of all dogs. ;; A dog has learned to drool at a tone and also drools at a slightly higher one. ;; A child who is afraid of a white rat also fears a white rabbit.
discrimination ^g : A dog gets excited at the sound of its owner's car, but not at the sound of other cars. ;; A girl is afraid of wasps but not of flies.
higher-order conditioning : A dog drools at a bell. Then a light is shown before the bell, and soon the dog drools at the light too. ;; A song makes a man happy because it was played on dates. Now the cover of the album alone makes him happy.
counterconditioning : A girl is afraid of rabbits. She gets her favorite ice cream while a rabbit comes a little closer each day. ;; A cat hates the carrier until it always finds fish in it.
taste aversion : Hours after eating shrimp Karim gets sick because of a virus. Since then he cannot stand the smell of shrimp. ;; After a stomach illness a woman feels sick when she sees the yogurt that she ate before it.
habituation : A cat jumps up at the sound of the new clock, and after a week it no longer reacts. ;; A baby looks at a new picture for a long time, and then for a shorter and shorter time.
""", "Which concept of learning does this show best?", "Which situation shows this best: {}?")
CC = [("A mother always puts on a blue coat before she leaves, and her son cries when she leaves. Soon he cries as soon as he sees the blue coat.", "the departure of the mother", "crying at the departure", "the blue coat", "crying at the sight of the coat"),
      ("A cat runs to the kitchen when it hears the can opener, because the sound was always followed by food.", "the food", "excitement at the food", "the sound of the can opener", "excitement at the sound"),
      ("A boy got a painful shot from a doctor in a white coat several times. Now his heart races when he sees any white coat.", "the painful shot", "fear caused by the shot", "the white coat", "fear at the sight of the coat"),
      ("Before each lunch a melody is played at school. After a few weeks the students' mouths water when they hear the melody.", "the lunch", "watering of the mouth at the food", "the melody", "watering of the mouth at the melody"),
      ("A woman was in a car accident while a certain song was on the radio. Now her hands tremble when she hears the song.", "the accident", "fear during the accident", "the song", "trembling at the song"),
      ("A patient feels sick after each treatment in a hospital. In the end the smell of the hospital alone makes the patient feel sick.", "the treatment", "sickness caused by the treatment", "the smell of the hospital", "sickness caused by the smell"),
      ("A company shows its car next to a beautiful sunset with music that people love. Later people feel good when they see the car alone.", "the music and the sunset", "pleasure at the music and the sunset", "the car", "pleasure at the sight of the car"),
      ("A light goes on, and a moment later a puff of air hits a rabbit's eye, so that it blinks. Later the rabbit blinks at the light.", "the puff of air", "blinking caused by the puff of air", "the light", "blinking at the light"),
      ("In the shower the water turns hot when a neighbor flushes the toilet, and Arman jumps back. Soon he jumps back at the sound of the flush.", "the hot water", "jumping back from the hot water", "the sound of the flush", "jumping back at the sound"),
      ("Each time a teacher slams a ruler on the desk, the students flinch. She always looks at the clock first. Soon the students flinch when she looks at the clock.", "the slam of the ruler", "flinching at the slam", "the look at the clock", "flinching at the look"),
      ("A dog barks loudly whenever a toddler touches the red gate, and the toddler cries. Later the child cries when it sees the red gate.", "the loud barking", "crying at the barking", "the red gate", "crying at the sight of the gate"),
      ("A girl ate a plum and then became seasick on a boat. Now the sight of plums makes her feel sick.", "the movement of the boat", "sickness caused by the boat", "the plum", "sickness at the sight of plums")]
@tpl("y35_parts", 2)
def _(R):
    i, w = R.randrange(len(CC)), R.randrange(4); s, *x = CC[i]; n4 = ["unconditioned stimulus", "unconditioned response", "conditioned stimulus", "conditioned response"]; D = ["It works without any learning.", "This reaction does not have to be learned.", "It was neutral at first and became a signal.", "This reaction was learned. It follows the signal."]
    return mc(f"{s}\n\nWhat is the {n4[w]}?", x[w][0].upper() + x[w][1:], [a[0].upper() + a[1:] for j, a in enumerate(x) if j != w], f"{D[w]} The other parts: " + "; ".join(f"{n4[j]}: {x[j]}" for j in range(4) if j != w) + ".", key=f"y35p{i}{w}" + ("~" if (i + w) % 3 == 2 else ""))
deck1("y35_deck", 2, """
A rat gets sugar water and hours later a mild radiation that makes it sick. It avoids sugar water from then on, but not a light that was on at the same time. What does this show? | Animals are prepared to connect taste with sickness | Any two events are connected equally easily if they occur together ;; Rats cannot see light ;; Conditioning always needs many repetitions | This is biological preparedness. It explains learning after a single experience too.
What must the conditioned stimulus do in order to become a good signal? | It must come before the unconditioned stimulus and announce it | It must come long after the unconditioned stimulus has ended ;; It must be stronger than the unconditioned stimulus ;; It must cause the response from the very beginning | Learning is fastest when the signal comes shortly before.
Why is extinction not the same as forgetting? | The response can come back after a pause | The response never existed ;; Extinction takes place without any stimulus ;; Extinction happens only in animals | Spontaneous recovery shows that the connection has only been suppressed.
An advertisement shows a popular athlete with a new drink. What is the conditioned stimulus in the long run? | The drink | The athlete ;; The good feeling about the athlete ;; The television | The athlete causes good feelings already. The drink is meant to cause them later.
How could a therapist use classical conditioning against fear of flying? | By pairing thoughts of flying with deep relaxation | By giving the patient a reward in money for every flight ;; By explaining the physics of flying ;; By forbidding the patient to fly | This is counterconditioning: a new response takes the place of the fear.
A dog drools at a tone of 500 Hz. At 520 Hz it drools almost as much, and at 900 Hz hardly at all. What does this show? | Generalization, which becomes weaker as the stimulus becomes less similar | Discrimination from the first moment ;; Discrimination, which becomes stronger as the stimulus becomes more similar ;; Higher-order conditioning | The more alike the stimuli are, the stronger the response is.
A little child was made to fear a white rat by a loud noise. Why would such an experiment not be allowed today? | It harms the child and was not followed by help | It had no dependent variable ;; Children cannot be conditioned ;; Loud noises do not frighten children | Protection from harm is a basic rule of research ethics.
What is the best example of an unconditioned response? | Pulling back from a loud bang | Feeling hungry at the sight of a logo ;; Fear of a dentist's sign ;; Joy at hearing an old school song | It occurs without learning. The other three have been learned.
In classical conditioning, how important is what the learner does? | The response is automatic, and the learner does not have to act to get something | The learner gets a reward only for the correct action ;; The learner must understand the experiment ;; The learner has to choose between two actions, and only the correct one is followed by food | In operant conditioning, in contrast, behavior leads to consequences.
People near an airport no longer notice the planes. Which process is this? | Habituation | Acquisition ;; Taste aversion ;; Higher-order conditioning | A harmless stimulus that is repeated loses its effect.
""")
facts1("y35_fact", 1, "classical conditioning", """
+ The conditioned stimulus is neutral before learning.
+ The unconditioned response does not have to be learned.
+ Extinction occurs when the signal is no longer followed by the original stimulus.
+ A response can return after extinction.
+ A taste aversion can arise after a single experience.
+ Emotions such as fear can be learned through association.
+ Generalization means responding to similar stimuli.
- The unconditioned stimulus is neutral before learning.
- After extinction a response can never return.
- Classical conditioning works by rewarding correct behavior.
- Discrimination means responding to all similar stimuli.
- A taste aversion always needs many repetitions.
- All connections are learned equally easily.
- In acquisition the response becomes weaker and weaker.
""")
@tpl("y35_curve", 3)
def _(R):
    a, b, c = R.randint(7, 9), R.randint(6, 9), R.uniform(.5, .7); A = [(t, 10 * (1 - 2.718 ** (-t / (a / 3)))) for t in [i * .5 for i in range(2 * a + 1)]]; top = A[-1][1]
    B = [(a + t, top * 2.718 ** (-t / (b / 3.2))) for t in [i * .5 for i in range(2 * b + 1)]]; x = a + b + 3; C = [(x + t, top * c * 2.718 ** (-t / 1.3)) for t in [i * .5 for i in range(9)]]; w = R.randrange(5)
    g = plot([0, x + 5], [0, 12], lines=[A, B, C], xl="trials", yl="drops of saliva"); s = f"The graph shows how a dog responds to a bell. From trial 0 to trial {a} the bell is followed by food, and after that it is not. At the gap in the graph the dog has a day of rest.\n\n"; k = f"y35c{w}{a}{b}{c:.2f}"
    if w == 0: return mc(s + f"What happens between trial 0 and trial {a}?", "Acquisition", ["Extinction", "Spontaneous recovery", "Discrimination"], "The response grows, because the bell is followed by food.", g=g, key=k)
    if w == 1: return mc(s + f"What happens between trial {a} and trial {a + b}?", "Extinction", ["Acquisition", "Spontaneous recovery", "Generalization"], "The bell rings without food, and the response becomes weaker.", g=g, key=k)
    if w == 2: return mc(s + "What does the part of the graph after the gap show?", "Spontaneous recovery", ["Higher-order conditioning", "Taste aversion", "A second acquisition with food"], "After a rest the response returns, but it is weaker than before and soon disappears again.", g=g, key=k)
    if w == 3: return mc(s + "What would happen after the gap if the bell were followed by food again?", "The dog would learn the connection faster than the first time", ["The dog would never respond to the bell again", "The dog would need much longer than the first time", "The response would fall even faster"], "The connection was not deleted by extinction, so relearning is quick.", g=g, key=k)
    return mc(s + "What is the conditioned response in this study?", "The saliva at the sound of the bell", ["The saliva when the dog eats", "The bell", "The food"], "The response to the bell was learned. Saliva at the food itself is the unconditioned response.", g=g, key=k)
expt1("y35_expt", 2, """
Researchers randomly assign 90 people to see pictures of an unknown brand together with pleasant photos or together with neutral photos. Later each person rates the brand from 1 to 9. | the kind of photos shown with the brand | the attitude toward the brand | the rating on a scale from 1 to 9 | the people who see neutral photos | the people who see pleasant photos | the pleasant photos are shown for a longer time | people
Researchers randomly assign 48 children who are afraid of dogs to eat candy while a dog comes closer, or to watch the dog without candy. After two weeks they measure how near each child goes to the dog. | the candy during the meeting with the dog | fear of dogs | the distance in centimeters between the child and the dog | the children without candy | the children with candy | the children with candy meet a much smaller dog | children
""")

# ================= 3.6 operant conditioning =================
Y36 = """
operant conditioning = behavior becomes more or less frequent because of its consequences
positive reinforcement = something pleasant is added, and the behavior becomes more frequent
negative reinforcement = something unpleasant is taken away, and the behavior becomes more frequent
positive punishment = something unpleasant is added, and the behavior becomes less frequent
negative punishment = something pleasant is taken away, and the behavior becomes less frequent
primary reinforcer = something that satisfies a biological need, such as food or water
secondary reinforcer = something that got its value through learning, such as money or praise
shaping = small steps toward a new behavior are rewarded one after another
instinctive drift = trained animals fall back into their natural behavior
superstitious behavior = an action is repeated because it was rewarded once by chance
learned helplessness = a person gives up after learning that nothing helps
continuous reinforcement = the behavior is rewarded every time
partial reinforcement = the behavior is rewarded only sometimes, which makes it last longer
"""
terms1("y36_term", 1, Y36)
SCH = """
fixed-ratio schedule = a reward after a set number of responses
variable-ratio schedule = a reward after a number of responses that changes and cannot be predicted
fixed-interval schedule = a reward for the first response after a set time
variable-interval schedule = a reward for a response after a time that changes and cannot be predicted
continuous reinforcement = a reward after every single response
"""
case1("y36_cons", 1, Y36, """
positive reinforcement : A girl gets a sticker for reading, and she reads more. ;; A dog gets a treat for sitting, and it sits more often. ;; A worker is praised for a good idea and brings new ones. ;; A boy's joke makes everyone laugh, and he tells more jokes.
negative reinforcement : A driver fastens the seat belt to stop the annoying beep, and does so every time from now on. ;; A headache disappears after a tablet, and the man takes one sooner the next time. ;; A mother gives her screaming son candy, and the screaming stops. She gives him candy more often. ;; A student finishes the work early to escape the nagging of his parents, and keeps doing so.
positive punishment : A boy touches a hot stove, burns himself, and never does it again. ;; A player has to run extra laps for being late and comes on time after that. ;; A driver gets a fine with an unpleasant lecture and drives more slowly.
negative punishment : A teenager comes home late and loses the phone for a week. He is on time after that. ;; A girl hits her brother and may not watch her show. She hits him less. ;; A player breaks the rules and must sit on the bench, and he plays more fairly after that.
""", "Which kind of consequence is this?", "Which situation is an example of this: {}?")
case1("y36_sched", 2, SCH, """
fixed-ratio schedule : A café gives a free drink after every ten drinks. ;; A tailor is paid for every five shirts. ;; A rat gets food after every twentieth press of the lever.
variable-ratio schedule : A man plays a slot machine for hours, because the next coin could bring the prize. ;; A seller calls one customer after another, and on average one in fifteen buys something. ;; Fans ask a singer for a photo again and again, and sometimes the singer agrees.
fixed-interval schedule : A class has a test every Friday, and students study mostly on Thursday. ;; A child looks into the oven more and more often as the forty minutes come to an end. ;; A bus comes every half hour, and people look down the street more often as the time comes near.
variable-interval schedule : A teacher gives surprise quizzes, so the students study a little every day. ;; A girl checks her phone for messages that can come at any time. ;; A fisherman looks at his net from time to time, because fish can swim into it at any moment.
continuous reinforcement : A candy machine gives a bar every time a coin is put in. ;; A puppy gets a treat each time it gives its paw.
""", "Which schedule of reinforcement is this?", "Which situation is an example of this schedule: {}?")
case1("y36_case", 3, Y36, """
shaping : A trainer first rewards a dolphin for coming near the ring, then for touching it, and then only for jumping through it. ;; A therapist praises a shy boy for looking at people, then for a greeting, and later for a short talk.
instinctive drift : A raccoon that was trained to put coins into a box begins to rub them together, as it does with food. ;; A pig that learned to carry a coin drops it and roots it along the ground.
superstitious behavior : A player scored three goals in green socks and never plays without them. ;; A pigeon that happened to turn around when the food came keeps turning in circles.
learned helplessness : After many bad grades in spite of hard work, a student does not even try an easy task. ;; A dog that could not escape from shocks lies down later, although the door is open.
primary reinforcer ^r : A thirsty rat presses a lever for water. ;; A trainer gives a hungry seal a fish.
secondary reinforcer ^r : Children collect points that they can exchange for toys. ;; A worker does extra hours for more money. ;; A dog has learned that a click means food, and now it works for the click.
partial reinforcement : A boy's tantrums were sometimes successful. They go on for months, although his parents now stay firm.
law of effect = behavior with pleasant consequences is repeated, and behavior with unpleasant ones is not : A cat in a box pulls many things. Only one string opens the door, and after some days the cat pulls it at once.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y36_deck", 2, """
What is the difference between negative reinforcement and punishment? | Negative reinforcement makes a behavior more frequent, and punishment makes it less frequent | Negative reinforcement makes a behavior less frequent, and punishment makes it more frequent ;; Negative reinforcement adds something unpleasant ;; Punishment always takes something away | “Negative” means that something is removed. It does not mean “bad”.
Which schedule produces the highest and steadiest rate of responses? | Variable ratio | Fixed interval ;; Variable interval ;; Fixed ratio with long pauses | The next response could always be the one that pays. Gambling works like this.
A graph shows that a rat hardly presses the lever after a reward and presses quickly before the next one. Which schedule is it? | Fixed interval | Variable ratio ;; Continuous ;; Variable interval | This pattern is called scalloped. Studying right before a weekly test looks the same.
A mother wants a new habit to last without rewards. What should she do after the habit has been learned? | Reward it only from time to time | Reward it every single time forever ;; Punish it from time to time ;; Stop all rewards at once | Partial reinforcement makes behavior resistant to extinction.
Why do psychologists advise against physical punishment? | It teaches fear and aggression and does not show what to do instead | It never changes behavior, not even for a short moment while it is given ;; It is a form of negative reinforcement ;; It works only for adults | Rewarding the desired behavior works better in the long run.
A teacher ignores a boy who calls out and praises him when he raises his hand. What is she doing? | Extinguishing one behavior and reinforcing another | Punishing one behavior and extinguishing the other ;; Using classical conditioning ;; Producing learned helplessness | Without attention, calling out is no longer rewarded.
In which way does operant conditioning differ from classical conditioning? | The learner's own behavior leads to the consequences | The learner connects two stimuli without acting ;; Only animals can learn in this way ;; It never includes rewards | In classical conditioning the response is automatic.
A green light shows a pigeon that pecking will now bring food. What is the light? | A discriminative stimulus | A secondary punishment ;; An unconditioned response ;; A taste aversion | It tells when a behavior will be rewarded.
A boy gets money for every drawing, although he loved to draw before. Later he draws only for money. What does this show? | A reward can weaken intrinsic motivation | Money is a primary reinforcer for children ;; Drawing is instinctive drift ;; Rewards always strengthen interest | Expected rewards can change why a person does something.
Students who cannot influence their grades stop trying. What helps the most? | Tasks in which their effort leads to visible success | Harder punishment for mistakes ;; Random grades ;; More tasks that they cannot solve | Learned helplessness becomes weaker when people find out that they have control.
""")
facts1("y36_fact", 1, "operant conditioning", """
+ Reinforcement makes a behavior more frequent.
+ Punishment makes a behavior less frequent.
+ In negative reinforcement something unpleasant is removed.
+ Money is a secondary reinforcer.
+ Food is a primary reinforcer.
+ Partial reinforcement makes a behavior last longer without rewards.
+ Shaping rewards small steps toward a goal.
+ A slot machine pays on a variable-ratio schedule.
- Negative reinforcement is another word for punishment.
- In positive punishment something pleasant is added.
- Praise is a primary reinforcer.
- A weekly test is an example of a variable-ratio schedule.
- Continuous reinforcement makes a behavior the most resistant to extinction.
- Shaping means punishing each mistake.
- Learned helplessness makes people try harder.
- Ratio schedules depend on how much time has passed.
""")
@tpl("y36_num", 2)
def _(R):
    w = R.randrange(4); k = R.choice([5, 8, 10, 12, 15, 20, 25]); m = R.choice([3, 4, 6, 7, 9])
    if w == 0: return mc(f"A pigeon gets food on a fixed-ratio schedule of {k}. How many rewards does it get for {k * m} pecks?", str(m), [str(k), str(k * m), str(m + k)], f"Every {k} pecks bring one reward: ${k * m} : {k} = {m}$.")
    if w == 1: return mc(f"A rat presses a lever {k * m} times in a row and gets {m} pellets, one after every {k}th press. Which schedule is this?", "Fixed ratio", ["Variable ratio", "Fixed interval", "Variable interval"], f"The number of presses per reward is always {k}, and time does not matter.", key=f"y36n1{k}{m}")
    q = [R.randint(2, 2 * k) for _ in range(4)]; t = R.choice([2, 3, 5]); q.append(k * 5 - sum(q)); u = R.choice(["presses", "seconds"])
    if q[-1] < 2 or q[-1] > 2 * k or len(set(q)) < 4: return None
    L = ", ".join(map(str, q)); ok = ["Variable ratio", "Variable interval"][u == "seconds"]
    if w == 2: return mc(f"An animal presses a lever. The " + (f"numbers of presses before each of five rewards are {L}." if u == "presses" else f"first press after a certain time is rewarded. The times before five rewards are {L} seconds.") + " Which schedule is this?", ok, [x for x in ("Fixed ratio", "Variable ratio", "Fixed interval", "Variable interval") if x != ok], f"The rewards depend on the {'number of responses' if u == 'presses' else 'time that has passed'}, and the {'number' if u == 'presses' else 'time'} changes.", key=f"y36n2{L}{u}")
    return mc(f"On a variable-ratio schedule the numbers of responses before five rewards are {L}. How many responses does one reward take on average?", str(k), [str(k + 2), str(max(q)), str(sorted(q)[2] if sorted(q)[2] != k else k + 5)], f"$({' + '.join(map(str, q))}) : 5 = {k}$.")
expt1("y36_expt", 2, """
Researchers randomly assign 60 second graders to get a small prize for every book they read or only praise from the teacher. After the prizes end, they count how many books each child reads in a month. | the kind of reward | reading without rewards | the number of books read in the month after the prizes end | the children who get only praise | the children who get prizes | the children with prizes may choose from more books | second graders
Researchers randomly assign 40 rats to get food after every press of a lever or after about every tenth press. Then no food is given, and the presses are counted. | the schedule of reinforcement | resistance to extinction | the number of presses after the food has stopped | = the rats that get food after every press | the rats that get food after about every tenth press | the rats with the tenth press are also younger | rats
""")
trend1("y36_trend", 2, """
A teacher began to give a point for each homework handed in on time. Ten points could be exchanged for a small prize. | week | - | 1, 2, 4, 6, 8 | homework on time | % | 54, 63, 77, 86, 91 | More and more homework was handed in on time | Less homework was handed in with every week ;; The points had an effect only in the first week ;; The share stayed at the same level | The points are secondary reinforcers that strengthen the behavior | The points are a punishment for late homework ;; The homework is an unconditioned stimulus ;; The students fell into learned helplessness | This is a token economy. The points have value because they can be exchanged.
Researchers trained four groups of pigeons with different schedules and then stopped the food. | presses needed per reward during training | - | 1, 5, 10, 20 | pecks before giving up | - | 62, 185, 340, 610 | The less often the pigeons had been rewarded, the longer they went on | The pigeons that were rewarded every time went on the longest ;; All pigeons gave up equally soon ;; Pigeons stopped at once when the food ended | Partial reinforcement makes behavior resistant to extinction | Pigeons that get food every time are hungrier ;; Rare rewards work as a punishment ;; The pigeons had developed a taste aversion | After rare rewards it takes longer to notice that nothing comes anymore.
""")

# ================= 3.7 social learning =================
Y37 = """
observational learning = learning by watching others
modeling = showing a behavior that others copy
vicarious reinforcement = we do something more often because we saw another person rewarded for it
vicarious punishment = we avoid something because we saw another person punished for it
insight learning = the solution to a problem comes suddenly, without trial and error
latent learning = learning that stays hidden until there is a reason to show it
cognitive map = a mental picture of a place
social learning theory = people learn from models, and thoughts are as important as rewards
"""
terms1("y37_term", 1, Y37)
case1("y37_case", 1, Y37, """
observational learning : A girl watches her father fry an egg and does it the next day in the same way. ;; A boy has never driven a car, but he knows where the key goes and how the wheel is turned. ;; A tourist watches how others buy a ticket from a machine and then does the same.
vicarious reinforcement ^v : Nurlan sees that his sister gets praise for setting the table, and he begins to set it too. ;; A student sees that a classmate gets a prize for an essay, and decides to write one. ;; A worker sees a colleague get a bonus for an idea, and hands in one too.
vicarious punishment ^v : A girl sees her brother get in trouble for lying and tells the truth about the vase. ;; A driver sees another car being stopped by the police and slows down. ;; A student puts away his phone after seeing that a neighbor had to hand hers in.
insight learning : A chimpanzee looks at a banana and at some boxes, sits still for a while, and suddenly piles up the boxes. ;; In the shower a student suddenly knows how to solve the problem that she had given up in the evening.
latent learning : A rat walks through a maze for days without food. When food is put there, it finds the way almost at once. ;; A girl is always driven to school. When the car breaks down, she finds the way on foot without trouble.
cognitive map : A road is closed, and a taxi driver finds another way without a map. ;; A woman can say with closed eyes where the windows, the door, and the lamp of her room are.
""", "Which concept of learning does this show best?", "Which situation shows this best: {}?")
case1("y37_kind", 2, """
classical conditioning = a signal announces an event and causes an automatic response
operant conditioning = the consequences of one's own behavior change the behavior
observational learning = behavior is learned by watching others
insight learning = the solution comes suddenly
latent learning = what was learned shows only when it is needed
habituation = the response to a repeated harmless stimulus becomes weaker
""", """
classical conditioning : A boy feels sick when he smells the perfume that his aunt wore on a stormy boat trip. ;; A cat hides when it sees its carrier, because this always meant a trip to the vet. ;; A man's stomach growls when he sees the sign of his favorite restaurant.
operant conditioning : A girl cleans her room every Saturday, because she gets pocket money for it. ;; A dog no longer jumps onto the sofa, because it is always sent away. ;; A student asks more questions after the teacher has praised her for one.
observational learning : A toddler holds a banana to the ear as her mother holds the phone. ;; A new player copies the throw of the team captain. ;; Young monkeys wash potatoes in the sea after older ones have done it.
insight learning : A man stares at a riddle for ten minutes and then shouts: “Of course!” ;; A crow drops stones into a glass at once, without trying anything else, so that the water rises.
latent learning : A passenger never drives himself, but when he has to, he knows the way to the airport. ;; After a week in a new school a girl finds the gym quickly when there is a game, although no one had shown it to her.
habituation : A student hears the hum of the fridge only on the first evening. ;; A snail pulls in its eyes at a light touch, but after twenty touches it no longer does.
""", "Which kind of learning is this?", "Which situation is an example of this kind of learning: {}?")
deck1("y37_deck", 2, """
Children watched an adult hit an inflatable doll. Later they hit the doll too, often with the same words. What does this show? | Aggressive behavior can be learned by observation | Aggression is only inherited ;; Children learn only when they get a reward themselves ;; Dolls make all children aggressive | The children had not been rewarded. Watching was enough.
In such a study some children saw that the adult was punished. They copied the aggression less. Later they were offered a prize for showing what they had seen, and they could do it. What does this show? | They had learned the behavior, although they did not show it | They had learned nothing from it, because they had not been rewarded ;; Punishment deletes memories ;; They were afraid of the doll | Learning and performance are different things.
Which model is copied the most? | One who is similar to us, admired, and successful | One who is unknown to us and has no success at all ;; One who is punished ;; One who does something we cannot see | This is why celebrities influence young people.
Parents smoke and tell their children not to. What does social learning theory predict? | The children learn more from what the parents do than from what they say | The children will do what they are told, because parents are always stronger models than friends ;; The parents' behavior has no influence ;; The children will learn only after they have smoked themselves | Models are powerful, also for bad habits.
Rats that were allowed to explore a maze without food later made hardly more errors than rats that had always been fed there. What did this prove? | Learning can take place without reinforcement | Rats do not need food ;; Mazes are always solved by insight ;; Only behavior that is followed by food can be learned | The rats had built a cognitive map.
Which part of the theory distinguishes social learning from pure behaviorism? | Attention, memory, and expectations play a role | Only reflexes can be learned ;; Rewards never have an effect ;; Learning is possible only for humans | Thoughts come between the stimulus and the behavior.
How can a school use observational learning against bullying? | Older students show how to help, and everyone sees that this is respected | By showing videos in which bullies win ;; By never talking about bullying ;; The teachers punish each student separately, and the others do not learn about it | Positive models teach helpful behavior.
How does insight learning differ from shaping? | The solution comes all at once and not in small rewarded steps | The solution is built up slowly with the help of many small rewards ;; It works only for simple reflexes ;; It is always wrong | Sudden solutions show that thinking is involved.
""")
facts1("y37_fact", 1, "learning by observation and thinking", """
+ People can learn a behavior without being rewarded for it themselves.
+ Seeing someone punished can make us avoid a behavior.
+ Insight comes suddenly.
+ Latent learning becomes visible when there is a reason to use it.
+ A cognitive map is a mental picture of a place.
+ Children copy helpful behavior as well as aggressive behavior.
+ We copy people whom we admire more often than others.
- Observational learning is possible only with direct rewards.
- Insight is a slow process of trial and error.
- Latent learning is forgotten at once.
- Only humans can form cognitive maps.
- What parents do has no influence on their children.
- Learning and performance are always the same.
- Vicarious punishment means being punished oneself.
""")
expt1("y37_expt", 2, """
Researchers randomly assign 72 preschool children to watch an adult who shares toys or an adult who plays quietly alone. Then each child gets ten stickers and may give some to another child. | the behavior of the adult | sharing | the number of stickers that the child gives away | the children who see the adult play alone | the children who see the adult share | the children who see the adult share get more stickers | preschool children
Researchers randomly assign 30 rats to explore a maze for a week without food or to stay in their cages. Then food is placed at the exit, and the wrong turns are counted. | the time in the maze before the test | learning of the maze | the number of wrong turns on the way to the food | the rats that stay in their cages | the rats that explore the maze | the rats that explore the maze are fed less before the test | rats
Researchers randomly assign 90 teenagers to watch a video game with violence or a game without violence for an hour. Then each teenager decides how loud a noise another player will hear. | the content of the game | aggressive behavior | the chosen loudness of the noise in decibels | the teenagers with the game without violence | the teenagers with the violent game | the violent game is also much faster | teenagers
""")
corr1("y37_corr", 2, """
Researchers ask 600 families how many hours a day the parents and their children look at screens. They find {r}. | the screen time of the parents | the screen time of the children | 0.35..0.56 | the lack of other activities in the area | more screen time of the parents ;; less screen time of the parents | more screen time of the children ;; less screen time of the children
Researchers ask 450 teenagers how many violent videos they watch and ask teachers how often these teenagers get into fights. They find {r}. | watching violent videos | fights at school | 0.16..0.38 | conflicts at home | more violent videos ;; fewer violent videos | more fights ;; fewer fights
""")
trend1("y37_trend", 2, """
Three groups of rats ran through a maze every day. One of the groups got food only from day 11 on. The table shows its errors. | day | - | 1, 5, 10, 11, 12, 13 | errors per run | - | 10.2, 8.4, 7.6, 7.3, 2.9, 2.4 | The errors fell sharply as soon as food was given | The errors fell evenly from the first to the last day ;; The errors rose after food was given ;; The rats made no errors before day 11 | The rats had learned the maze before, but had no reason to show it | The food taught the rats the whole maze within one run ;; The rats had been punished until day 10 ;; The maze became shorter on day 12 | This is latent learning.
Children watched a film in which an adult was aggressive toward a doll. The films ended differently. | what the children saw | - | adult rewarded, no consequence, adult punished, no film | aggressive acts toward the doll | - | 2.9, 2.6, 1.3, 0.4 | Of the children who saw a film, those who saw the adult punished copied the adult least | The children copied the adult most after a punishment ;; The end of the film made no difference ;; The children who saw no film were the most aggressive | The children learned from the consequences for another person | The children were punished themselves ;; The children had not understood the film ;; The children acted from instinct | This is vicarious punishment.
""")
