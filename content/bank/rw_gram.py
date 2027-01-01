"""SAT Reading and Writing: boundaries between sentences; form, structure and sense.

Sentences are written by hand, the four choices are made from the rule that the line tests.
"""
from .core import tpl, mc

ASK = "\n\nWhich choice completes the text so that it conforms to the conventions of Standard English?"
def lines(s, n):
    out = []
    for x in s.strip().splitlines():
        p = [y.strip() for y in x.split(" | ")]; assert len(p) == n, x; out.append(p)
    return out
cap = lambda s: s[0].upper() + s[1:]
def cut(a, b):
    """Last word of the first part, first word of the second."""
    a0, _, w1 = a.rpartition(" "); w2, _, b0 = b.partition(" "); return a0, w1, w2, b0
def q(stem, right, wrong, why): return mc(stem + ASK, right, wrong, why, once=True)

# ---- 3.1 Two sentences ------------------------------------------------------
# first sentence | second sentence | p: period or semicolon, and/but/so: that conjunction, x: the second explains the first
JOIN = {1: """
The lighthouse was built in 1874 | it still guides ships today | p
Penguins cannot fly | they are excellent swimmers | but
The soil in the garden was poor | the students added compost | so
Some frogs lay their eggs in water | others carry them on their backs | p
The train was two hours late | we missed the opening speech | so
The first map of the cave was drawn by hand | the second was made with lasers | p
The shop sells bread in the morning | it becomes a music club at night | and
Olive trees grow slowly | they can live for a thousand years | but
The bridge is closed in winter | drivers have to use the ferry | so
Nobody knows who painted the portrait | the name on the back is false | p
The wind was strong | the kites rose quickly | and
Snow fell all night | the schools stayed open | but
The river bends sharply near the town | boats often run aground there | p
Most spiders live alone | a few species build shared webs | but
The choir had no piano | the singers learned every song by ear | p
The museum is free on Sundays | long lines form outside its doors | so
""", 2: """
The baobab stores water in its trunk | it can survive months without rain | so
Early pilots had no radio | they followed roads and rivers on the ground | p
The violin maker used no nails | every joint was held by glue alone | p
The comet had been visible for a week | newspapers hardly mentioned it | but
The octopus has no bones | it can squeeze through a gap as small as a coin | p
The expedition had one clear goal | it wanted to reach the lake before the ice broke | x
The treaty ended the war | it did not settle the question of the islands | but
The sculptor works only with sand | her pieces disappear with the next tide | p
The building has an unusual feature | its staircase turns in both directions at once | x
Coffee plants need shade | farmers grow them under taller trees | so
The first edition sold only forty copies | the author never lost hope | but
The bacteria live near hot springs | they feed on sulfur instead of sugar | p
The researchers made a surprising discovery | the smallest fish were the oldest | x
The path climbs steeply for an hour | it then follows the ridge to the summit | and
Silk is thinner than a human hair | it is stronger than a steel thread of the same weight | but
The town had a simple rule | no house could be taller than the oldest tree | x
Bees see ultraviolet light | flowers use it to guide them to their nectar | and
The composer lost her hearing at forty | she wrote her best-known quartet at fifty | p
The desert seems empty by day | at night it is full of life | p
The villagers faced a difficult choice | they could move their homes or build a wall | x
""", 3: """
The theory has one great advantage | it explains both the color and the shape of the crystals | x
In 1906 the archive burned to the ground | copies of most letters had been kept in another city | but
The glass of medieval windows is thicker at the bottom | this is a result of how it was made and not of slow flow | p
The philosopher distrusted written language | everything we know about his ideas comes from his students' notes | so
The two dialects share most of their words | their speakers often fail to understand each other | but
The poem was long thought to be a translation | no original has ever been found | p
The experiment had a serious weakness | the participants knew which pill they had been given | x
Many of the city's canals were filled in during the nineteenth century | street names such as Water Lane are all that remains of them | p
The new alloy is light and does not rust | its price has kept it out of ordinary cars | but
What the critics disliked in the building was obvious | it turned its back on the street | x
The ants do not eat the leaves that they collect | they use them to grow a fungus underground | p
Glaciers carry rocks over great distances | boulders are found in places where no such stone exists | and
The orchestra rehearsed without a conductor | each player had to listen closely to the others | so
The data pointed to an uncomfortable conclusion | the famous experiment could not be repeated | x
"""}
def join(level):
    L_ = lines(JOIN[level], 3)
    def f(R):
        a, b, k = R.choice(L_); a0, w1, w2, b0 = cut(a, b); stem = f"{a0} ______ {b0}."
        splice, fused = f"{w1}, {w2}", f"{w1} {w2}"; two = f"Here “{a}” and “{b}” are both complete sentences."
        if k in ("and", "but", "so"):
            return q(stem, f"{w1}, {k} {w2}", [splice, fused, f"{w1} {k} {w2}"], f"{two} They can be joined by a comma together with “{k}”. A comma alone, “{k}” without a comma, or no mark at all is not enough.")
        if k == "x": return q(stem, f"{w1}: {w2}", [splice, fused, f"{w1} and {w2}"], f"{two} The second one explains the first, so a colon fits. A comma alone is not enough to join them.")
        r = R.choice([f"{w1}. {cap(w2)}", f"{w1}; {w2}"]); mark = "period" if ". " in r else "semicolon"
        return q(stem, r, [splice, fused, f"{w1} and {w2}"], f"{two} A {mark} separates them correctly. A comma alone makes a comma splice, and “and” would need a comma before it.")
    return f
for _k in (1, 2, 3): tpl(f"rg_join{_k}", _k)(join(_k))

# ---- extra information in the middle ----------------------------------------
# beginning | extra information | rest
SUPP = """
The quetzal | a green bird of the cloud forest | feeds mainly on wild avocados
Ada Brandt | the first woman to lead the observatory | discovered two comets
The Mohs scale | a list of ten minerals from softest to hardest | is still used by geologists
Lake Arvel | once a popular place for skating | no longer freezes in winter
The didgeridoo | a wind instrument made from a hollow branch | can be more than two meters long
Saffron | the most expensive spice in the world | comes from the center of a crocus flower
The old post office | now a restaurant with forty tables | was built by the grandfather of the present owner
Tomas Varga | a baker from a small mountain town | won the national prize for bread three times
The axolotl | a salamander that never leaves the water | can grow back a lost leg
Cob | a mixture of clay, sand and straw | keeps houses cool in summer
The novel's narrator | a retired sea captain | often contradicts himself
Kombu | a type of edible seaweed | gives Japanese soups their deep flavor
The northern gate | the only part of the wall that survived the war | is now the symbol of the city
Sodium | a metal soft enough to be cut with a knife | catches fire in water
The festival | held every year since 1952 | brings together storytellers from thirty countries
The tuatara | a reptile found only in New Zealand | has a third eye on the top of its head
Dr. Lin Okafor | a specialist in ancient glass | noticed a crack that others had missed
The Silver Line | the city's oldest tram route | passes through nine neighborhoods
Graphene | a sheet of carbon one atom thick | conducts heat better than copper
The harbor master | a quiet man with a long white beard | knew the name of every boat
Papyrus | a writing material made from a river plant | was used for more than three thousand years
The company's first product | a hand-operated washing machine | was sold in only two villages
Mount Selva | an inactive volcano | supplies the valley with fresh water
The sonnet | a poem of fourteen lines | came to England from Italy
"""
MARKS = [(", ", ", ", "commas"), ("—", "—", "dashes"), (" (", ") ", "parentheses")]
def supp(which):
    L_ = lines(SUPP, 3)
    def f(R):
        a, m, b = R.choice(L_); o, c, name = MARKS[which]; m0, w1, w2, b0 = cut(m, b)
        stem = f"{a}{o}{m0} ______ {b0}."; opts = {", ": f"{w1}, {w2}", "—": f"{w1}—{w2}", ") ": f"{w1}) {w2}", "": f"{w1} {w2}", ";": f"{w1}; {w2}", ":": f"{w1}: {w2}"}
        wrong = [opts[x] for x in {0: ("", ";", "—"), 1: ("", ", ", ";"), 2: ("", ", ", ";")}[which]]
        return q(stem, opts[c], wrong, f"The words “{m}” are extra information: the sentence is complete without them. Such a part needs the same mark on both sides. It opens with {'a comma' if which == 0 else 'a dash' if which == 1 else 'a bracket'}, so it must close with one.")
    return f
for _k, _l in ((0, 1), (1, 2), (2, 2)): tpl(f"rg_supp{_k}", _l)(supp(_k))

# ---- opening part of a sentence ----------------------------------------------
INTRO = """
When the glacier melted | it left behind a chain of small lakes
Although the recipe looks simple | it takes years to master
Because the walls are thick | the rooms stay cool all summer
If the temperature falls below zero | the sensors switch off
After the last guest had left | the musicians began to play for themselves
While the bread is baking | the baker prepares the dough for the next day
Before paper became cheap | students practiced writing on slates
Since the cave has no natural light | visitors are given lamps
Once the paint has dried | the artist scratches patterns into it
Although it weighs only two grams | the hummingbird eats twice its weight in a day
Until the railway arrived | the town could be reached only by river
As the moon rises | the crabs leave their burrows
Unless the seeds are kept dry | they lose the ability to sprout
Whenever a storm was near | the old sailor's knee began to hurt
Having crossed the desert | the traders rested for a month at the oasis
Built without a single nail | the temple has survived nine earthquakes
To protect the paintings from sunlight | the museum keeps its curtains closed
Even though the film had no dialogue | audiences understood every scene
"""
@tpl("rg_intro", 1)
def _(R):
    a, b = R.choice(lines(INTRO, 2)); a0, w1, w2, b0 = cut(a, b)
    return q(f"{a0} ______ {b0}.", f"{w1}, {w2}", [f"{w1}. {cap(w2)}", f"{w1}; {w2}", f"{w1} {w2}"], f"“{a}” cannot stand alone as a sentence, so a period or a semicolon after it is wrong. An opening part like this is separated from the main sentence by a comma.")

# ---- no mark is needed ---------------------------------------------------------
NONE = """
The idea that plants can react to touch | is older than most people think | subject and its verb
The only bridge across the northern part of the river | was built by students | subject and its verb
What surprised the engineers most | was the silence of the machine | subject and its verb
The students who had repaired the old telescope | were invited to the observatory | subject and its verb
The reason for the sudden change in the color of the water | remains unknown | subject and its verb
The archaeologist explained | that the bones belonged to a young horse | verb and what follows it
Recent measurements suggest | that the mountain is still growing | verb and what follows it
The paintings that hang in the upper hall | show scenes from village life | subject and its verb
Every house on the south side of the square | has a blue door | subject and its verb
The ability to hear very low sounds | helps elephants stay in contact | subject and its verb
The smell of freshly cut grass | is a signal of distress | subject and its verb
The committee was surprised to learn | that nobody had applied for the prize | verb and what follows it
The cost of moving the lighthouse away from the cliff | was shared by three towns | subject and its verb
Whoever designed the hidden staircase | understood how sound travels | subject and its verb
Most of the letters written during the voyage | never reached their readers | subject and its verb
The fact that the two songs share a melody | does not prove that one was copied | subject and its verb
Swimming against a strong current | tires even experienced divers | subject and its verb
The biologist noticed | that only the youngest birds sang at night | verb and what follows it
"""
@tpl("rg_none", 2)
def _(R):
    a, b, k = R.choice(lines(NONE, 3)); a0, w1, w2, b0 = cut(a, b)
    return q(f"{a0} ______ {b0}.", f"{w1} {w2}", [f"{w1}, {w2}", f"{w1}: {w2}", f"{w1}; {w2}"], f"The blank lies between a {k}. No mark may separate them, however long the first part is.")

# ---- lists -----------------------------------------------------------------------
COLON = """
The box contained three objects | a compass, a whistle and a folded map
The garden is divided into four parts | herbs, vegetables, flowers and an orchard
The new rule affects two groups | students under sixteen and visitors from abroad
Only one thing was missing from the plan | a date
The dye is made from two common plants | onion and madder
The team needed a rare mix of skills | diving, drawing and a knowledge of Greek
The choir sings in three languages | Basque, Welsh and Latvian
The kit holds everything a beginner needs | brushes, paper and six tubes of paint
The poem turns on a single image | an empty chair by the window
The island has two seasons | one of rain and one of wind
The prize is given for the quality that the founder valued most | patience
The cook added the last two ingredients | lemon juice and a pinch of salt
"""
@tpl("rg_colon", 2)
def _(R):
    a, b = R.choice(lines(COLON, 2)); a0, w1, w2, b0 = cut(a, b) if " " in b else (*cut(a, b + " ")[:3], "")
    return q(f"{a0} ______{' ' + b0 if b0 else ''}.", f"{w1}: {w2}", [f"{w1}; {w2}", f"{w1} {w2}", f"{w1}. {cap(w2)}"], f"“{a}” is a complete sentence, and the words after it name what was promised. That is the job of a colon. The part after the blank is not a sentence, so a semicolon or a period does not fit.")

CITY = [("Lyon", "France"), ("Turin", "Italy"), ("Graz", "Austria"), ("Porto", "Portugal"), ("Ghent", "Belgium"), ("Malmö", "Sweden"), ("Brno", "Czechia"), ("Kraków", "Poland"), ("Seville", "Spain"), ("Cork", "Ireland"), ("Bergen", "Norway"), ("Tartu", "Estonia"), ("Almaty", "Kazakhstan"), ("Busan", "South Korea"), ("Kyoto", "Japan"), ("Cusco", "Peru")]
TOUR = [("The exhibition will travel to three cities", "the exhibition"), ("The festival has been held in three cities", "the festival"), ("The orchestra will play in three cities", "the orchestra"), ("The company has workshops in three cities", "the company"), ("The conference has met in three cities", "the conference")]
@tpl("rg_series", 3)
def _(R):
    (a, A), (b, B), (c, C) = R.sample(CITY, 3); t, _ = R.choice(TOUR); k = R.randint(0, 1); pre, _, last = B.rpartition(" ") if k == 0 else A.rpartition(" ")
    if k == 0: stem = f"{t}: {a}, {A}; {b}, {pre + ' ' if pre else ''}______ {c}, {C}."; r, w = f"{last}; and", [f"{last}, and", f"{last} and", f"{last}: and"]
    else: stem = f"{t}: {a}, {pre + ' ' if pre else ''}______ {b}, {B}; and {c}, {C}."; r, w = f"{last};", [f"{last},", last, f"{last}:"]
    return q(stem, r, w, "Each item of the list already has a comma inside it (city, country). Therefore the items themselves are separated by semicolons, and every item gets the same mark.")

# ---- however, therefore, for example between two sentences ------------------------
ADV = """
The comet was expected in May | however | it appeared two weeks early
The play received poor reviews | nevertheless | every seat was sold for a year
The pipes were laid too close to the surface | as a result | they freeze every winter
Some birds imitate human speech | for example | a raven can learn dozens of words
The dye fades quickly in sunlight | therefore | the curtains are replaced each spring
The author wrote in a small language | however | her books reached readers on every continent
Copper is a good conductor | moreover | it is easy to shape into wire
The valley gets little rain | nevertheless | its orchards are famous
The harbor was too shallow for large ships | consequently | trade moved to the next bay
Many games teach arithmetic | for instance | dominoes trains quick addition
The sequel cost three times as much | however | it earned half as much
Whales breathe air | therefore | they must return to the surface
The marathon route is flat | moreover | it is shaded by trees almost all the way
The manuscript has no date | as a result | experts disagree about its age
"""
@tpl("rg_adv", 3)
def _(R):
    a, w, b = R.choice(lines(ADV, 3)); a0, w1, w2, b0 = cut(a, b)
    return q(f"{a0} ______ {w2} {b0}.", f"{w1}; {w},", [f"{w1}, {w},", f"{w1}, {w}", f"{w1} {w},"], f"There are two complete sentences here. A word such as “{w}” is not a conjunction and cannot join them, so a semicolon (or a period) is needed before it and a comma after it.")

ASKS = """
The engineers wondered | why the bridge was humming | they
Visitors often ask | how the stones were lifted so high | they
Nobody could explain | where the second boat had gone | they
The teacher asked her students | what they would save from a burning library | they
The report does not say | who paid for the voyage | they
Biologists are trying to find out | how the eels know the way home | they
The jury had to decide | which of the two songs was older | they
The child wanted to know | why the moon was following the car | they
"""
@tpl("rg_ask", 2)
def _(R):
    a, b, _ = R.choice(lines(ASKS, 3)); w = b.split(); first = w[0]; verb = {"why the bridge was humming": "why was the bridge humming?", "how the stones were lifted so high": "how were the stones lifted so high?", "where the second boat had gone": "where had the second boat gone?", "what they would save from a burning library": "what would they save from a burning library?", "who paid for the voyage": "who did pay for the voyage?", "how the eels know the way home": "how do the eels know the way home?", "which of the two songs was older": "which was older of the two songs?", "why the moon was following the car": "why was the moon following the car?"}[b]
    return q(f"{a} ______", b + ".", [b + "?", verb, verb[:-1] + "."], f"The whole sentence is a statement: “{a} …”. The question inside it is reported, so it keeps the order of a statement ({first} + subject + verb) and ends with a period.")

# ---- 3.2 Subject and verb ------------------------------------------------------------
# subject with words in between | s or p | rest | verb: singular, plural | real subject
AGREE = {1: """
The box of old letters | s | on the top shelf | sits, sit | box
The keys to the laboratory | p | on a hook behind the door | hang, hang- | keys
The flowers in the glass vase | p | water every two days | need, needs | flowers
The sound of the bells | s | across the whole valley | carries, carry | sound
The members of the team | p | every Tuesday at noon | meet, meets | members
The captain of the two ships | s | fluent Spanish | speaks, speak | captain
The leaves of this tree | p | red in early autumn | turn, turns | leaves
A bowl of cherries | s | on the kitchen table | stands, stand | bowl
The roofs of the village | p | in the morning sun | shine, shines | roofs
The price of the tickets | s | on the day of the week | depends, depend | price
The stones along the path | p | the way to the spring | show, shows | stones
The color of the walls | s | the room look larger | makes, make | color
""", 2: """
The collection of maps, letters and photographs | s | three floors of the building | fills, fill | collection
One of the paintings in the hallway | s | to the sixteenth century | belongs, belong | one
The effects of the drought on the region's only lake | p | visible from space | are, is | effects
Neither of the two explanations | s | the missing pages | accounts for, account for | neither
The bacteria in the sample | p | faster in warm water | grow, grows | bacteria
Each of the nine islands | s | its own flag | has, have | each
The research published by the two institutes | s | the older theory | supports, support | research
The criteria used by the jury | p | never been made public | have, has | criteria
The number of wolves in the mountains | s | slowly rising | is, are | number
Everyone in the three villages | s | the story of the lost bell | knows, know | everyone
The phenomena described in the report | p | still not fully understood | are, is | phenomena
The list of endangered plants | s | longer every year | grows, grow | list
The sound of the waves against the boats | s | the children to sleep | lulls, lull | sound
The letters in the blue folder | p | the signature of the queen | bear, bears | letters
Every one of the old windows | s | in strong wind | rattles, rattle | one
The roots of the oak in front of the school | p | under the whole street | spread, spreads | roots
The quality of the recordings | s | from one tape to the next | varies, vary | quality
Both of the explanations in the article | p | the same mistake | contain, contains | both
""", 3: """
The herd of elephants that crossed the two rivers last night | s | now near the salt lake | rests, rest | herd
Not only the walls but also the ceiling | s | covered with shells | is, are | ceiling (the noun nearer to the verb)
Among the ruins of the northern palace | p | two nearly complete statues | stand, stands | statues (it comes after the verb)
Beneath the floor of the chapel | s | a narrow tunnel | runs, run | tunnel (it comes after the verb)
The discovery of several new species in lakes long thought to be lifeless | s | how little we know | shows, show | discovery
The poet, along with two of her translators, | s | every question herself | answers, answer | poet
The results of the survey, which covered forty schools, | p | no clear pattern | reveal, reveals | results
What the three witnesses remember | s | hardly enough for an arrest | is, are | what (a whole clause counts as singular)
The use of mirrors to light the lower rooms | s | the architect's respect for simple solutions | reflects, reflect | use
A number of visitors | p | for the exit at the same moment | head, heads | visitors (“a number of” means “several”)
Either the twins or their older sister | s | the boat home each evening | rows, row | sister (the noun nearer to the verb)
On the opposite bank of the river | p | the first houses of the new town | rise, rises | houses (it comes after the verb)
Hidden behind the wooden panels | s | a staircase to the roof | was, were | staircase (it comes after the verb)
The reasons for the sudden silence of the birds | p | unclear to the scientists | remain, remains | reasons
The crew, whose members come from nine countries, | s | English on board | speaks, speak | crew
Neither the rain nor the cold winds | p | the fishermen from going out | keep, keeps | winds (the noun nearer to the verb)
The only thing that the survivors remember | s | the smell of smoke | is, are | thing
Between the two towers | s | a narrow wooden bridge | hangs, hang | bridge (it comes after the verb)
The effect of these small changes in temperature | s | larger every year | becomes, become | effect
The books that the professor recommends | p | hard to find today | are, is | books
"""}
PAST = {"is": "are", "are": "is", "has": "have", "have": "has"}
def agreeq(level):
    L_ = lines(AGREE[level], 5)
    def f(R):
        s, n, rest, v, real = R.choice(L_); good, bad = [x.strip().rstrip("-") for x in v.split(",")]
        sing = n == "s"; pl = good if not sing else bad
        if good in ("is", "are"): wrong = ["are", "were", "have been"] if sing else ["is", "was", "has been"]
        elif good in ("has", "have"): wrong = ["have", "were having", "have had"] if sing else ["has", "was having", "has had"]
        else:
            base = pl; ing = base.split()[0]; tail = base[len(ing):]; ing = {"sit": "sitting", "run": "running", "make": "making", "shine": "shining", "rise": "rising", "become": "becoming"}.get(ing, (ing[:-1] if ing.endswith("e") else ing) + "ing") + tail
            third = good if sing else (bad if bad != good else "hangs")
            wrong = [base, f"are {ing}", f"were {ing}"] if sing else [third, f"is {ing}", f"was {ing}"]
        noun = real.split(" (")[0]; extra = f" ({real.split(' (')[1]}" if "(" in real else ""
        return q(f"{s} ______ {rest}.", good, wrong, f"Find the real subject: “{noun}”{extra}. It is {'singular' if sing else 'plural'}, so the verb must be {'singular' if sing else 'plural'} too: “{good}”. The other choices have a {'plural' if sing else 'singular'} verb.")
    return f
for _k in (1, 2, 3): tpl(f"rf_agree{_k}", _k)(agreeq(_k))

# ---- verb forms, pronouns, possessives, modifiers ---------------------------------------
# text | right | wrong, wrong, wrong | why
FORM = {1: """
By the time the rescuers arrived, the climbers _ a shelter out of snow. | had built | build; will build; are building | Building was finished before another past action (arrived). That is the job of “had” + past participle.
Last summer the students _ six weeks on a farm in the hills. | spent | spend; will spend; have been spending | “Last summer” names a finished time in the past, so the simple past is needed.
When water freezes, it _ and can break a glass bottle. | expands | expanded; had expanded; was expanding | This is a general truth, and the first verb (freezes) is in the present.
Next year the museum _ a new wing for modern sculpture. | will open | opened; had opened; was opening | “Next year” points to the future.
Since 1995 the group _ more than two million trees. | has planted | plants; will plant; had been planting | “Since 1995” describes a period that began in the past and lasts until now: “has” + past participle.
The dog wagged _ tail and ran to the door. | its | it's; their; they're | “Its” means “belonging to it”. “It's” means “it is”, and “their” is for more than one.
The twins left _ bicycles behind the station. | their | there; they're; its | “Their” means “belonging to them”. “There” is a place, and “they're” means “they are”.
Each country sent _ best young chess players to the match. | its | their; it's; they're | “Each country” is singular, so the pronoun is “its”.
The chefs taste each sauce before _ sent to the tables. | it is | they are; its; their | The pronoun stands for “each sauce”, which is singular, and a verb is needed.
It is raining, so the children should take _ umbrellas. | their | there; they're; his or her's | The umbrellas belong to the children: “their”.
The river is at _ widest just before it reaches the sea. | its | it's; their; there | “Its” shows that the width belongs to the river.
If you look closely, you can see that _ two kinds of moss on the stone. | there are | their are; they're; there is | “There are” introduces things that exist. “Two kinds” is plural.
The museum's director said that _ planning a show about bridges. | she was | her was; hers was; herself was | A subject is needed before “was”, so the form is “she”.
Between you and _, the second version of the song is better. | me | I; myself; mine | After a preposition such as “between” the form is “me”.
The old clock, _ still keeps perfect time, hangs above the stairs. | which | who; whom; it | “Which” refers to things. “It” would begin a new sentence inside this one.
The woman _ repaired the organ refused to take any money. | who | which; whom; whose | “Who” refers to a person and is the subject of “repaired”.
""", 2: """
The comet, _ once every seventy-six years, was last seen in 1986. | returning | returns; returned; has returned | The sentence already has its main verb (was seen). The part between the commas needs a form that is not a full verb: “returning”.
The painter Lena Moss, known for her giant murals, _ her first wall at the age of nineteen. | covered | covering; having covered; to cover | Without the words between the commas the sentence has no verb. A full verb is needed: “covered”.
The engineer spent ten years _ a pump that needs no electricity. | designing | designed; designs; has designed | After “spend time” the verb takes the ending -ing.
In 1928, while _ a dish of bacteria, a scientist noticed a spot of mold. | examining | examined; he examines; was examined | After “while” without a subject the form is “examining”.
The villagers decided _ the old mill rather than tear it down. | to repair | repairing; repaired; having repaired | The verb “decide” is followed by “to” + verb.
If the seeds had been kept cold, they _ for another ten years. | would have lasted | will last; lasted; had lasted | “If … had been kept” describes an unreal past, and the result takes “would have” + past participle.
The author insists that every copy _ by hand. | be numbered | numbers; to number; numbering | After “insist that” English uses the base form: “be numbered”.
By 2040 the glacier _ half of its present length. | will have lost | had lost; has lost; lost | “By 2040” is a moment in the future, and the loss will be finished before it.
While the storm was raging outside, the crew calmly _ cards in the cabin. | played | plays; will play; has played | The background action is in the past, so this one must be in the past too.
The film follows a young violinist who _ to hide her talent from her family. | tries | trying; to try; having tried | After “who” a full verb is needed, and the plot is told in the present.
Scientists have long known that the moon _ the tides. | causes | causing; to cause; having caused | The part after “that” needs a full verb. A general truth stands in the present.
The bridge was so narrow that two carts _ pass each other. | could not | cannot; can not have; will not | The story is in the past (was), so the verb is “could not”.
Not until the lamp was lit _ the writing on the wall. | did they see | they saw; they did see; they have seen | When a sentence begins with “not until …”, the helping verb comes before the subject.
Neither the guide nor the tourists knew that _ being filmed. | they were | he was; it was; their was | The pronoun stands for all of them, so it is plural.
Anyone who wants to borrow a boat must leave _ name at the desk. | his or her | its; they're; there | “Anyone” is a person, so “its” does not fit, and a possessive form is needed.
The jury gave the prize to the poet _ work had surprised them most. | whose | who's; which; whom | “Whose” shows that the work belongs to the poet. “Who's” means “who is”.
Of the two rivers, the eastern one is the _. | longer | longest; most long; more longer | Two things are compared, so the form is “longer”. “Longest” is for three or more.
Anna, whom the students _ as their speaker, had never given a speech before. | had chosen | choosing; to choose; having chosen | “Whom the students …” needs a full verb, and the choice came before the speech.
The singer refused to perform until the piano _. | had been tuned | tuned; was tuning; has tuned | The piano does not tune anything: it receives the action, so a passive form is needed, and the tuning had to come first.
Rising early and _ slowly, the baker has kept the same habits for forty years. | eating | eats; to eat; ate | Two parts joined by “and” need the same form: “rising … and eating”.
The more carefully the seeds are sorted, the _ the plants will grow. | more evenly | most evenly; evenly; even more | The pattern “the more …, the more …” needs a comparative on both sides, and “grow” is described by an adverb.
The expedition had hoped _ the summit before noon, but a storm held it back. | to reach | reaching; reach; having reached | The verb “hope” is followed by “to” + verb.
Each of the sisters sent _ own drawing to the competition. | her | hers; its; she's | “Each” is singular and the sisters are women, so the form before “own” is “her”.
The ferry, which _ only twice a day, was already leaving the harbor. | runs | running; run; to run | “Which” stands for “the ferry”, a singular noun, and the part after it needs a full verb.
If the lake _ over, the villagers will walk across it to the market. | freezes | will freeze; froze; would freeze | In a real condition with “if”, English uses the present tense, while the result has “will”.
The manuscript was so badly damaged that only three pages _ be read. | could | can; may; will | The story is in the past (“was”), so the helping verb is in the past as well.
""", 3: """
The new lamp uses less energy than _. | the old one did | the old one's; did the old; that of old | Two lamps are compared, so the second part must also name a lamp: “the old one (did)”.
The climate of the coast is milder than _ the mountains. | that of | in; those of; the one's of | A climate must be compared with a climate. “That of” stands for “the climate of”.
Like _, the violins of this maker have a dark and heavy sound. | those of his teacher | his teacher; his teacher did; with his teacher | Violins must be compared with violins: “those of his teacher”.
The job requires patience, a steady hand and _. | the ability to work alone | to be able to work alone; working alone is needed; you must work alone | The items of a list must have the same form. Here they are nouns: patience, a hand, the ability.
The course teaches students to observe carefully, to take notes quickly and _ their results clearly. | to present | presenting; they present; presentation of | The items of the list have the same form: to observe, to take, to present.
The architect was praised both for the beauty of her buildings and _. | for their low cost | they cost little; because of costing little; their costing was low | “Both for … and …” needs the same form on each side: “for the beauty … and for their low cost”.
The number of people who speak the language _ since the school opened. | has doubled | have doubled; doubling; having doubled | The subject is “the number”, which is singular, and the sentence needs a full verb.
Among the objects found in the tomb _ a board game with ivory pieces. | was | were; being; have been | The subject comes after the verb: “a board game”, which is singular.
The manuscript, having survived two fires and a flood, _ in a salt mine. | is now kept | now being kept; now kept; to be kept now | The sentence has no main verb without the blank. Only “is kept” is a full verb.
Had the captain known about the reef, he _ a different course. | would have chosen | will choose; had chosen; chose | “Had the captain known” means “if he had known”, an unreal past. The result takes “would have” + past participle.
The committee recommended that the statue _ to its original place. | be returned | is returned; returns; has returned | After “recommend that” English uses the base form: “be returned”.
The philosopher, along with many of her students, _ that the question had been badly put. | believes | believe; believing; have believed | The subject is “the philosopher”. Words after “along with” do not change the number.
It was the smallest of the instruments, not the largest, that _ the loudest sound. | made | making; to make; having made | “That …” needs a full verb. The sentence is in the past.
The paint was mixed with egg, _ it a soft shine. | giving | gave; it gave; has given | Two full verbs cannot be joined by a comma alone. The form “giving” adds a result to the first part.
Few of the travelers who cross the desert in summer _ without a guide. | do so | does so; doing so; to do so | The subject is “few”, which is plural, and the sentence needs a full verb.
The theory is elegant, but what it predicts _ never been observed. | has | have; having; are | The subject is the clause “what it predicts”. It counts as singular.
Only after the dust had settled _ how large the cave really was. | did the miners see | the miners saw; the miners did see; the miners have seen | When a sentence begins with “only after …”, the helping verb comes before the subject.
The museum owns more letters by Keats than _ in the country. | any other museum | any museum; every museum; all museums | The museum cannot own more letters than itself. “Any other” leaves it out of the comparison.
The bridge is as old as, if not older _, the cathedral. | than | as; from; to | “As old as” and “older than” each need their own word. The blank belongs to “older”.
It is essential that every diver _ the equipment before entering the water. | check | checks; checking; checked | After “it is essential that” English uses the base form: “check”.
Neither the director nor the actors _ satisfied with the last scene. | were | was; has been; is | With “neither … nor” the verb agrees with the nearer noun, “actors”, which is plural.
The novel, whose first chapters _ in a prison cell, became a bestseller. | were written | was written; written; writing | The subject of this part is “chapters”, which is plural, and a full verb is needed.
The new method is cheaper, faster and _. | less harmful to the soil | it harms the soil less; does less harm to the soil; harming the soil less | The items of the list must have the same form. Here they are comparative adjectives: cheaper, faster, less harmful.
What matters to the critics is not how the actors look but _. | how they speak | their speaking; the way of speaking; they speak well | “Not … but …” needs the same form on each side: “how the actors look … how they speak”.
The orchid blooms once in ten years, _ it a rare sight. | making | it makes; makes; which make | A full sentence cannot be added with a comma alone. The form “making” attaches the result to the first part.
The archive, together with its catalogs, _ to a new building next month. | will be moved | will move them; are moved; were being moved | The archive receives the action and “next month” lies in the future, so the verb is “will be moved”.
The more distant a galaxy is, the faster it _ away from us. | moves | moving; to move; have moved | The second part needs a full verb in the present, and its subject, “it”, is singular.
Scarcely had the curtain risen _ the lights went out. | when | than; that; then | “Scarcely had … when …” is a fixed pair.
"""}
def form(level):
    L_ = lines(FORM[level], 4)
    def f(R):
        t, r, w, why = R.choice(L_); w = [x.strip() for x in w.split(";")]; assert len(w) == 3 and t.count("_") == 1, t
        return q(t.replace("_", "______"), r, w, why)
    return f
for _k in (1, 2, 3): tpl(f"rf_form{_k}", _k)(form(_k))

# noun: singular, plural | before the blank | after it | how many owners: s, p | n: the word is only plural, nobody owns anything
OWN = """
scientist, scientists | The two | notebooks were found in the same drawer. | p
author, authors | The novel's | name does not appear on the cover. | s
bird, birds | In spring, all of the | nests are built within a week. | p
city, cities | Three | mayors signed the agreement on clean rivers. | p
museum, museums | This | oldest painting is no larger than a postcard. | s
student, students | Forty | drawings cover the walls of the hall. | p
captain, captains | One | diary describes the storm hour by hour. | s
island, islands | Both | harbors freeze in January. | p
farmer, farmers | A single | idea changed how the whole valley was watered. | s
worker, workers | Several | helmets were missing after the shift. | p
planet, planets | Each | orbit was measured twice. | s
river, rivers | The two | waters do not mix for almost a kilometer. | p
building, buildings | Four | roofs were damaged by the hail. | p
singer, singers | Every | microphone is tested before the concert. | s
company, companies | The three | owners met for the first time in Geneva. | p
"""
@tpl("rf_own", 2)
def _(R):
    n, a, b, k = R.choice(lines(OWN, 4)); s, p = [x.strip() for x in n.split(",")]
    r, w = (p + "'", [s + "'s", p, s + "s'" if s + "s" != p else p + "'s"]) if k == "p" else (s + "'s", [p + "'", p, s + "s" if s + "s" != p else p + "'s"])
    return q(f"{a} ______ {b}", r, w, f"The next thing belongs to {'more than one ' + s if k == 'p' else 'one ' + s}. " + (f"The plural “{p}” already ends in s, so only an apostrophe is added: “{r}”." if k == "p" else f"For one owner we add ’s: “{r}”.") + f" “{p}” without an apostrophe shows no owner.")

# opening words | right continuation | three wrong ones
MOD = {2: """
Walking home through the park, | I saw a fox with a white tail | a fox with a white tail was seen; there was a fox with a white tail; a white tail of a fox appeared | who was walking
Painted in just three days, | the mural shows the history of the harbor | the artist showed the history of the harbor; we see the history of the harbor; visitors love the history in the mural | what was painted
Hungry after the long climb, | the hikers ate everything in their bags | everything in their bags was eaten; their bags were emptied at once; there was nothing left in their bags | who was hungry
Born in a village without a school, | Karim taught himself to read | reading was learned by Karim alone; Karim's reading was self-taught; it was hard for Karim to learn to read | who was born there
Made entirely of ice, | the hotel melts every April | guests watch the hotel melt every April; April is when the hotel melts; we know the hotel melts every April | what is made of ice
Looking through the microscope, | the student noticed a tiny moving hair | a tiny moving hair was noticed; there appeared a tiny moving hair; the student's eye was caught by a hair | who was looking
Exhausted by the heat, | the runners stopped at the fountain | the fountain was where the runners stopped; a stop was made at the fountain; water was drunk at the fountain | who was exhausted
Covered with thick moss, | the stones were hard to read | we could hardly read the stones; reading the stones was hard; it was hard to read the stones | what was covered
While cleaning the attic, | my grandmother found a box of letters | a box of letters was found; the attic held a box of letters; there was a box of letters | who was cleaning
Smaller than a grain of rice, | the sensor can be placed under the skin | doctors can place the sensor under the skin; placing the sensor under the skin is easy; it is easy to place the sensor | what is so small
Afraid of waking the baby, | the father turned off the radio | the radio was turned off; the radio's sound was turned off; turning off the radio seemed wise | who was afraid
Written in invisible ink, | the message appeared only over a flame | the spy held the message over a flame; we could read the message over a flame; a flame made the message appear | what was written
""", 3: """
First performed in 1911, | the ballet shocked audiences with its harsh rhythms | audiences were shocked by the ballet's harsh rhythms; its harsh rhythms shocked audiences; the composer of the ballet shocked audiences | what was performed
Known for her patience, | Dr. Reyes waited six years for the orchid to bloom | the orchid took six years to bloom for Dr. Reyes; it took Dr. Reyes six years to see the orchid bloom; six years passed before the orchid of Dr. Reyes bloomed | who was known
Like many painters of her time, | Ida Holm mixed her own colors | the colors of Ida Holm were mixed by hand; Ida Holm's colors were mixed by herself; mixing her own colors was usual for Ida Holm | who is like other painters
Unable to read the local script, | the traveler drew pictures in order to ask for food | pictures were drawn in order to ask for food; drawing pictures was the traveler's way to ask for food; the traveler's pictures helped him to ask for food | who was unable
Weighing more than forty tons, | the block was moved on a road of wet sand | workers moved the block on a road of wet sand; it took nine hundred workers to move the block; moving the block took nine hundred workers | what weighs so much
Having spent his youth at sea, | the novelist filled his books with storms | the novelist's books are filled with storms; storms fill the books of the novelist; there are many storms in the novelist's books | who spent his youth at sea
Designed to last only one summer, | the pavilion is still standing a century later | people still visit the pavilion a century later; a century later we still have the pavilion; the city's love for the pavilion has saved it | what was designed
Trained to recognize the smell of a single mushroom, | the dogs can search a forest in an hour | a forest can be searched by the dogs in an hour; searching a forest takes the dogs an hour; it takes the dogs an hour to search a forest | who was trained
Once used to store grain, | the towers now house a library | a library is now in the towers; readers now visit a library in the towers; the town has put a library in the towers | what was used
Rejected by eleven publishers, | the novel later sold nine million copies | the author later sold nine million copies of the novel; readers later bought nine million copies of the novel; nine million copies of the novel were later sold | what was rejected
Although written for children, | the book raises questions that trouble philosophers | philosophers are troubled by the questions in the book; questions that trouble philosophers are raised in the book; readers find questions that trouble philosophers in the book | what was written for children
Driven by curiosity rather than profit, | the brothers mapped the cave at their own expense | the cave was mapped at the brothers' own expense; the brothers' map of the cave was made at their own expense; mapping the cave was paid for by the brothers | who was driven
Seen from the air, | the field looks like a giant fingerprint | tourists think of a giant fingerprint; the pattern of the field reminds pilots of a fingerprint; you can discover a giant fingerprint in the field | what is seen from the air
Deaf since the age of four, | the dancer feels the music through the floor | the music reaches the dancer through the floor; the floor carries the music to the dancer; it is through the floor that the dancer feels the music | who is deaf
Praised by critics but ignored by readers, | the novel disappeared from the shops within a year | the publisher took the novel out of the shops within a year; readers could not find the novel in the shops after a year; within a year shops no longer had the novel | what was praised
Carved from a single piece of oak, | the boat weighs almost a ton | its builder found that the boat weighs almost a ton; its weight is almost a ton; six men are needed to lift the boat | what was carved
Eager to hear the verdict, | the crowd fell silent | silence fell over the crowd; the courtroom fell silent; no one could be heard in the crowd | who was eager
Having lost its leaves in the storm, | the tree looked dead until the spring | everyone thought that the tree was dead until the spring; no one expected the tree to live; its owner wanted to cut the tree down | what had lost its leaves
"""}
def mod(level):
    L_ = lines(MOD[level], 4)
    def f(R):
        a, r, w, who = R.choice(L_); w = [x.strip() for x in w.split(";")]; assert len(w) == 3, a
        subj = r.split(" ")
        return q(f"{a} ______", r + ".", [x + "." for x in w], f"The opening words describe the noun that comes right after the comma. Ask {who}: only this choice begins with that person or thing.")
    return f
for _k in (2, 3): tpl(f"rf_mod{_k}", _k)(mod(_k))

THING = [("label", "labels", "on", "bottle"), ("frame", "frames", "of", "painting"), ("lid", "lids", "of", "jar"), ("handle", "handles", "of", "door"), ("cover", "covers", "of", "book"), ("wheel", "wheels", "of", "cart"), ("photograph", "photographs", "of", "bridge"), ("map", "maps", "of", "island"), ("key", "keys", "to", "cabin"), ("drawing", "drawings", "of", "ship"), ("model", "models", "of", "temple"), ("copy", "copies", "of", "letter"), ("sketch", "sketches", "of", "costume"), ("recording", "recordings", "of", "song")]
DONE = ["checked twice before the exhibition", "moved to another room last week", "made in the same small workshop", "lost during the war", "described in the old catalog", "examined with great care", "shown to the public only once", "sold to a collector in 1987"]
@tpl("rf_thing", 1)
def _(R):
    s, p, of, n = R.choice(THING); sing = R.random() < .5; d = R.choice(DONE); what = s if sing else p; other = n + "s" if sing else n
    return q(f"The {what} {of} the {other} ______ {d}.", "was" if sing else "were", ["were", "have been", "are"] if sing else ["was", "has been", "is"], f"The subject is “{what}”, not “{other}”. It is {'singular' if sing else 'plural'}, so the verb is “{'was' if sing else 'were'}”. Cross out “{of} the {other}” and read the sentence again.")
