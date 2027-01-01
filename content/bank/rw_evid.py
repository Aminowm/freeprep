"""SAT Reading and Writing: cross-text connections, evidence from texts and tables, inferences, synthesis of notes.

Texts are original; named people, towns and studies are invented. Tables are generated and the claims are computed from them.
"""
from .core import tpl, mc
def q(stem, right, wrong, why, **k): return mc(stem, right, wrong, why, once=True, **k)
def blocks(s, n):
    out = []
    for b in s.strip().split("\n\n"):
        x = [y.strip() for y in b.strip().splitlines()]; assert len(x) == n, (len(x), x[0][:80]); out.append(x)
    return out
def parts(s, n=4):
    p = [y.strip() for y in s.split(" ; ")]; assert len(p) == n, s; return p
low = lambda s: s[0].lower() + s[1:]

# ---- 2.2 evidence from words -------------------------------------------------
# level claim | supports | weakens | three findings that do neither
CLAIM = """
1 Biologist Rosa Lindqvist claims that wood frogs in the region begin to sing earlier because spring has become warmer.
In years when March was cold, the frogs began to sing as late as they had fifty years ago.
In the three warmest springs on record, the frogs began to sing later than in any other year.
Wood frogs sing most loudly shortly after sunset. ; The region has more ponds than any other in the country. ; Visitors say that the singing helps them to fall asleep.

1 A teacher claims that students concentrate better on days when they have walked to school.
On days when heavy rain forced the same students to come by bus, they made more mistakes in a concentration test.
The same students did equally well in a concentration test on days when they walked and days when they came by bus.
Most of the students live less than two kilometers from the school. ; Students who walk often talk to one another on the way. ; The school has recently built a shelter for bicycles.

1 The owner of a bakery claims that the smell of fresh bread brings in customers.
In a week when the oven was moved to another building and the smell disappeared, a quarter fewer people came in.
Sales stayed exactly the same in a week when the fan that blows the smell into the street was broken.
The bakery uses flour from a local mill. ; Customers often praise the friendly staff. ; Bread is cheaper on Mondays than on other days.

1 Gardener Luis Prado claims that marigolds protect tomatoes from insects.
In two neighboring beds with the same soil, tomatoes that grew next to marigolds had far fewer insects on them.
Insects damaged the tomatoes equally in beds with marigolds and in beds without them.
Marigolds flower from June until the first frost. ; Tomatoes need more water than marigolds do. ; Prado has grown tomatoes for thirty years.

1 A doctor claims that the new chairs in the office have reduced back pain among the staff.
Workers who kept their old chairs reported as much back pain as before, while those with new chairs reported much less.
Back pain became less common at the same rate among workers who kept their old chairs.
The new chairs are available in three colors. ; Some workers stand for part of the day. ; The office moved to a brighter floor two years ago.

1 Historian Jan Novak claims that the old tower was used as a lighthouse.
Thick layers of soot and the remains of a large lamp were found on its top floor.
Letters from the time show that the sea was not visible from the tower because of a forest in front of it.
The tower is built of gray stone. ; The stairs of the tower have 212 steps. ; Tourists climb the tower mostly in summer.

1 A zookeeper claims that the penguins recognize their keeper by voice.
When a recording of the keeper's voice was played in the dark, the penguins gathered at the door, but they ignored the voices of strangers.
The penguins gathered at the door in the same way when a stranger spoke to them in the dark.
The penguins are fed three times a day. ; The keeper has worked at the zoo for ten years. ; Visitors often take photographs of the penguins.

1 A music teacher claims that children learn a song faster when they move to it.
Of two similar classes, the one that clapped and stepped to a new song could sing it from memory after two lessons, and the other after five.
Two similar classes needed the same number of lessons to learn a new song, though only one of them moved while singing.
Many children know at least ten songs by heart. ; Songs with short verses are popular in schools. ; The teacher plays the guitar during lessons.

1 A park ranger claims that the signs asking people to stay on the path have protected the rare orchids.
Orchids increased along the paths with signs but continued to disappear along similar paths without them.
The number of orchids grew at the same rate along paths without signs.
The orchids flower for only two weeks in May. ; The signs are printed in four languages. ; The park is open from sunrise to sunset.

1 A librarian claims that the evening hours have attracted people who could not use the library before.
Seven out of ten evening visitors said that they work during the day and had never had a library card.
Nearly all evening visitors turned out to be regular daytime visitors who simply changed the hour.
The library has a large collection of films. ; The lights in the library were replaced last year. ; Some visitors stay until the library closes.

2 Ecologist Nadia Farouk hypothesizes that the decline of the lake's trout was caused by a new species of perch that eats trout eggs.
In a bay from which the perch were removed, the number of young trout tripled within two years, while it kept falling in the rest of the lake.
In a neighboring lake that the perch never reached, trout declined at the same speed in the same years.
Perch grow more slowly in cold water than in warm water. ; Trout are more popular with fishers than perch are. ; The lake is fed by three small rivers.

2 Linguist Peter Aldana argues that the villagers' unusual word for “bread” was borrowed from traders who came from the south.
The word appears in the village records only after the first southern market opened there, and it is nearly identical to the southern word.
The word is found in a village document written two centuries before any contact with the south.
Southern traders also sold salt and cloth. ; The villagers bake bread in outdoor ovens. ; Older villagers pronounce the word more slowly than younger ones do.

2 Psychologist Dana Roth claims that people judge a task as easier when its instructions are printed in a clear typeface.
Two groups read the same recipe, and the group whose copy was printed in clear letters expected the cooking to take half as long.
Readers of a recipe gave the same estimate of its difficulty whether it was printed in clear or in hard-to-read letters.
Clear typefaces are more expensive to license than others. ; Most people prefer recipes with photographs. ; Participants cooked at home about four times a week.

2 Economist Ivo Brandt argues that the new bridge, and not the national recovery, was responsible for the growth of trade in the town of Sell.
Trade in towns of the same size without a bridge grew by only 2 percent in the years in which it grew by 30 percent in Sell.
Similar towns far from the bridge saw their trade grow just as quickly in the same years.
The bridge was designed by an engineer from Sell. ; The bridge is painted every four years. ; Sell was founded before its neighbors.

2 Archaeologist Helen Mwangi suggests that the small clay animals found in the houses were toys.
Most of them lay in the corners where children slept, and many carry tooth marks the size of a child's teeth.
Nearly all of them were found in graves of old people and never in rooms where children lived.
The clay came from a riverbank nearby. ; The animals include sheep, dogs and birds. ; The houses were built of wood and mud.

2 Astronomer Felix Ohm proposes that the star's regular dimming is caused by a planet passing in front of it.
Precise measurements show that the star wobbles slightly with the same period as the dimming, as it would if a planet were pulling it.
Later observations show that the dimming comes at irregular times and lasts longer on each occasion.
The star was first listed in a catalog of 1890. ; The star is somewhat cooler than the sun. ; Ohm's telescope is located in a desert.

2 Nutritionist Clara Weiss claims that people eat less when food is served on smaller plates.
Guests at the same buffet took a fifth less food on evenings when only small plates were available, and they left just as satisfied.
Guests who were given small plates went back to the buffet more often and ate as much as guests with large plates.
Small plates take up less room in a dishwasher. ; The buffet offered more vegetables than meat. ; Many restaurants buy new plates every year.

2 A city planner argues that painting crosswalks in three dimensions makes drivers slow down.
Average speed fell by 12 kilometers per hour at crossings that were repainted and did not change at the others.
Average speed fell by the same amount at crossings in the city that had not been repainted.
The paint was donated by a local factory. ; Pedestrians often photograph the new crossings. ; The crossings are repainted each spring.

2 Musicologist Aya Mori claims that the composer wrote the last movement in a hurry.
The manuscript of the last movement is full of abbreviations and was written with a single pen in one sitting, unlike the careful earlier movements.
Sketches show that he worked on the last movement for three years, longer than on all the others together.
The last movement is the shortest of the four. ; The first performance took place in Vienna. ; The composer also wrote songs for children.

2 Marine biologist Tom Adeyemi claims that the whales use the underwater canyon as a path to their feeding grounds.
Tags on fourteen whales show that all of them followed the canyon on their way north, even when a straight course would have been shorter.
Tags show that only one of fourteen whales ever swam above the canyon on the way north.
The canyon is more than two thousand meters deep. ; The whales feed mainly on krill. ; Whale-watching tours leave from a nearby harbor.

3 Sociologist Ines Duarte argues that the market's location, rather than the goods on sale, made it a meeting place.
When the market moved to the edge of town with the same stalls and the same prices, people bought as much as before but no longer stayed to talk.
After the market moved to the edge of town, people stayed to talk there just as long as they had in the center.
The number of stalls doubled between 1950 and 1980. ; Many of the sellers were related to one another. ; Customers complained about the price of fish.

3 Biologist Erik Strand contends that the cuckoo's hosts recognize a foreign egg by its pattern and not by its size.
Hosts threw out eggs of the right size painted with a foreign pattern but accepted oversized eggs painted with their own pattern.
Hosts threw out oversized eggs even when these had been painted with the hosts' own pattern, and accepted small eggs with any pattern.
Cuckoos usually lay a single egg in each nest. ; Host birds build their nests in reeds. ; Cuckoo chicks grow faster than the hosts' own chicks.

3 Critic Lea Sommer argues that the novelist's short sentences were a deliberate choice and not the result of haste.
Three drafts survive, and in each later one long sentences have been broken into shorter ones by hand.
The only surviving draft, written in a week, has the same short sentences as the printed text, and letters show that she wished for time to rework them.
Her later novels were translated into nine languages. ; Reviewers compared her style to that of a newspaper. ; The novel has forty-one chapters.

3 Physician Kofi Mensah maintains that patients recover faster in rooms with a view of trees because the view itself lowers stress.
Patients in windowless rooms who watched a live film of the same trees recovered as fast as those with a real view, and faster than those who watched a blank wall.
Rooms with a view of trees turned out to be quieter than the others, and when noise was made equal, recovery times no longer differed.
Most patients preferred rooms on higher floors. ; The trees in the garden were planted in 1970. ; Nurses visited all rooms equally often.

3 Historian Olga Petrenko claims that the decree against beards was enforced only among the nobility.
Tax records list hundreds of fines paid by nobles for their beards, while portraits and travel notes show bearded merchants and peasants walking freely in the capital.
Court files contain thousands of fines for beards that were paid by peasants and merchants.
The decree was signed on the first day of the year. ; Barbers in the capital formed their own guild. ; The tsar himself wore a mustache.

3 Ecologist Mina Sato argues that the forest recovered from the fire mainly because of seeds already in the soil, not seeds blown in from outside.
In plots covered with a fine net that kept out all seeds from the air, young plants were as numerous as in open plots.
In plots covered with a fine net that kept out all seeds from the air, hardly any young plants appeared.
The fire burned for eleven days. ; Some trees in the forest are four hundred years old. ; Birds returned to the forest in the second year.

3 Designer Paul Iversen claims that the old typeface survives in road signs because it is easy to read at high speed, and not merely out of habit.
In tests with drivers who had never seen the typeface, they could read it from farther away than any of five modern ones.
Drivers from countries where the typeface is not used read it more slowly than modern typefaces, while drivers used to it read it faster.
The typeface was drawn in 1936. ; The signs are made of aluminum. ; Several films have used the typeface in their titles.

3 Primatologist Ruth Okoye argues that the chimpanzees learned to crack nuts from one another and did not each discover it alone.
In groups separated by a wide river, where the same nuts and stones are found, no chimpanzee has ever been seen cracking a nut.
Young chimpanzees raised without contact with others began to crack nuts with stones in the same way at the same age.
The nuts are rich in fat and protein. ; The stones used as hammers weigh up to nine kilograms. ; Chimpanzees crack nuts mainly in the dry season.

3 Engineer Sara Blom maintains that the medieval bridge stood for so long because of its flexible joints and not because of the quality of its stone.
A neighboring bridge built of the same stone but with rigid joints collapsed in the first strong earthquake.
A neighboring bridge with the same flexible joints but softer stone collapsed within thirty years.
The bridge has been drawn by many artists. ; The stone was carried down the river on rafts. ; The bridge is wide enough for two carts.

3 Psychologist Noor Rahman suggests that people overestimate how much others notice their mistakes.
Actors who forgot a line guessed that most of the audience had noticed, but only one viewer in ten could say that anything had gone wrong.
Actors who forgot a line guessed that few viewers had noticed, while almost the whole audience remembered the moment.
Actors rehearse a play for about six weeks. ; The audience was asked not to use phones. ; Comedies are performed more often than tragedies.

1 A gardener claims that the birds come to the yard because of the new fountain.
In the two weeks when the fountain was dry, hardly any birds were seen in the yard.
In the two weeks when the fountain was dry, as many birds were seen in the yard as before.
The fountain is made of white marble. ; The gardener waters the roses in the evening. ; Some of the birds have yellow feathers.

1 A coach claims that the new shoes have made the team faster.
When the same players ran the same distance in their old shoes, they were slower by almost a second.
When the same players ran the same distance in their old shoes, their times were exactly the same.
The new shoes are lighter in color than the old ones. ; The team trains four times a week. ; The coach once played for the national team.

1 A café owner claims that customers stay longer when there is no music.
On evenings without music, the average visit lasted fifteen minutes longer than on evenings with music.
On evenings without music, the average visit was ten minutes shorter than on evenings with music.
The café sells eleven kinds of tea. ; Many customers come from the offices nearby. ; The café closes at ten o'clock.

1 A vet claims that the dogs became ill because of a new kind of food.
Only dogs that had eaten the new food became ill, and they recovered when they were given the old one.
Most of the dogs that became ill had never been given the new food.
The new food is sold in paper bags. ; The dogs belong to several breeds. ; The vet's office is open on Saturdays.

2 Geographer Lin Zhao argues that the village moved uphill because of floods.
Beneath the oldest houses at the foot of the hill lie several layers of river mud, the last of them from the decade in which the new houses were built.
Studies of the soil show that the river has not left its bed at any time in the last thousand years.
The houses on the hill have red roofs. ; A road connects the village with the nearest town. ; The hill is visible from a great distance.

2 Psychologist Emil Kovac claims that people are more generous when they believe that they are being watched.
Visitors left nearly three times as much money in a box for coffee when a picture of eyes hung above it as when a picture of flowers did.
Visitors left the same amount of money in a box for coffee whether a picture of eyes or a picture of flowers hung above it.
The price of the coffee was not written on the box. ; Most visitors preferred coffee to tea. ; The pictures were printed on the same printer.

2 Engineer Farah Haddad claims that the noise of the pump is caused by air in the pipes.
As soon as the air had been let out of the pipes, the noise stopped, although nothing else had been changed.
The noise continued without any change after all the air had been let out of the pipes.
The pump was installed by a firm from another city. ; The pipes are painted gray. ; The pump uses less electricity than older ones.

2 Historian Mark Ellery argues that the merchants' letters were written to be read aloud.
Many of the letters contain marks that show the reader where to pause and which words to stress.
Several letters begin with a request that their contents should not be spoken in anyone's presence.
The letters were written on both sides of the paper. ; Most of the letters deal with the price of wool. ; The merchants often traveled in winter.

2 Ecologist Jun Ito claims that the fireflies are disappearing because of artificial light.
On the one farm where the lamps were switched off for three summers, the number of fireflies doubled, while it fell on all the farms around it.
Fireflies have declined just as quickly in a nature reserve that has no lamps within twenty kilometers.
Fireflies produce light with almost no heat. ; The farms in the area grow rice and tea. ; Children in the area like to catch fireflies.

3 Economist Petra Nagy argues that the strike succeeded because of its timing and not because of the number of workers who took part.
A strike by twice as many workers of the same company in the quiet season, a year earlier, had achieved nothing.
A strike by a quarter as many workers in the same busy season, a year earlier, had achieved nothing.
The strike was reported in newspapers abroad. ; The company was founded by two brothers. ; Many of the workers lived near the factory.

3 Linguist Amy Osborne claims that children correct their own grammar by listening to others and not because parents correct them.
Recordings show that parents almost never comment on their children's grammar, yet the errors disappear at the usual age.
Errors disappeared much earlier in families in which parents regularly corrected them than in families that only talked a lot with their children.
The recordings were made over six years. ; Children learn the names of animals early. ; Some of the families spoke two languages.

3 Art historian Carlo Neri argues that the two portraits were painted from the same drawing and not from a living person.
When the portraits are placed on top of each other, the outlines of the faces match to the millimeter, though the paintings were made ten years apart.
The sitter's face is visibly older in the second portrait, and the head is turned at a slightly different angle.
Both portraits hang in the same museum. ; The frames were made in the nineteenth century. ; The painter also worked as an architect.

3 Biologist Sana Malik contends that the seabirds find their way home by smell and not by sight.
Birds that could not smell for a few days got lost over the open sea, while birds whose eyes were covered with cloudy lenses returned as usual.
Birds whose eyes were covered with cloudy lenses got lost over the open sea, while birds that could not smell returned as usual.
The birds lay one egg a year. ; The island has steep cliffs on its western side. ; Some of the birds fly more than a thousand kilometers in search of food.

3 Psychologist Greg Tamm maintains that the pupils did better because their teachers expected more of them.
Pupils whose names had been chosen by lot and given to teachers as “especially gifted” improved more than their classmates.
Pupils whose names had been chosen by lot and given to teachers as “especially gifted” improved no more than their classmates.
The teachers had worked at the school for many years. ; The pupils were between seven and nine years old. ; The school has two gyms.
"""
CL = []
for b in CLAIM.strip().split("\n\n"):
    x = [y.strip() for y in b.strip().splitlines()]; assert len(x) == 4, x[0]; CL.append((int(x[0][0]), x[0][2:], x[1], x[2], parts(x[3], 3)))
def claim(level):
    cs = [c for c in CL if c[0] == level]
    def f(R):
        _, c, s, w, n = R.choice(cs); up = R.random() < .5; good, bad = (s, w) if up else (w, s); third = R.sample(n, 2)
        return q(c + f"\n\nWhich finding, if true, would most directly {'support' if up else 'weaken'} this claim?", good, [bad] + third, f"The finding must touch the cause or the fact named in the claim. This one shows what we would expect if the claim were {'true' if up else 'false'}. One of the other choices does the opposite, and two are about the same topic but do not test the claim.")
    return f
for _k in (1, 2, 3): tpl(f"rv_claim{_k}", _k)(claim(_k))

# claim about a story; the quotation that shows it; three quotations that do not
QUOTE = """
1 In the story, the narrator presents the lighthouse keeper as a generous man.
“He had two blankets, and on cold nights the shipwrecked sailors had both.”
“He climbed the stairs at dusk and came down at dawn.” ; “His beard was the color of the rocks.” ; “He had not read a newspaper for eleven years.”

1 In the poem, the speaker feels at home in the noise of the city.
“The trams sing me to sleep, and when they stop, I wake.”
“The city has nine bridges and one river.” ; “At noon the market smells of oranges.” ; “I have a window, and the window has a street.”

1 In the novel, Marta hides her fear from her children.
“Her hands shook until the door opened; then she was laughing and asking who wanted soup.”
“The children were asleep before the storm began.” ; “Marta had grown up near the sea.” ; “She locked the door each evening at nine.”

1 In the story, the old teacher is still curious in spite of his age.
“At eighty-four he bought a microscope and was late for dinner every day that week.”
“At eighty-four he walked with a stick.” ; “His former students sent him cards at New Year.” ; “He sat in the same chair each afternoon.”

1 In the novel, the two friends understand each other without words.
“He held out his hand, and she put the hammer in it before he had looked up.”
“They had met at a dance in the spring of that year.” ; “She was taller than he was by a head.” ; “They argued about the color of the boat.”

2 In the novel, the author shows that Viktor is proud of his poverty.
“He turned his coat so that the patch was in front, and straightened his back.”
“He had three coins left and counted them twice.” ; “The room was so cold that the ink froze.” ; “He wrote to his uncle and asked for money.”

2 In the poem, the speaker suggests that memory changes what it keeps.
“Each time I take your letter from the drawer, it says something kinder.”
“I keep your letter in the drawer beside my bed.” ; “You wrote to me from a town by the sea.” ; “The postman has forgotten our street.”

2 In the story, the mayor cares more about appearances than about the people of the town.
“He had the houses along the parade route painted; only the walls that faced the street.”
“He opened the new school on the first of September.” ; “He had been mayor for longer than anyone could remember.” ; “He shook hands with four hundred people that day.”

2 In the novel, Elif realizes that she has outgrown her childhood home.
“She sat down at the kitchen table, and her knees no longer fitted under it.”
“The kitchen table had been made by her grandfather.” ; “Her mother had painted the door green.” ; “She arrived on the evening train with one bag.”

2 In the essay, the writer finds dignity in repetitive work.
“She folded the nine-hundredth sheet as carefully as the first, and there was a kind of music in it.”
“The laundry opened at six and closed at eight.” ; “Nine hundred sheets arrived each day from the hotels.” ; “The steam made it hard to see the far wall.”

2 In the story, the narrator distrusts his own account of the event.
“I have told it so often that I can no longer say which rain was real.”
“It happened on a Tuesday, a little before noon.” ; “Three other people were on the bridge.” ; “I was nine years old at the time.”

3 In the novel, the narrator suggests that the general's courage was really a fear of ridicule.
“He would have run, had he been certain that nobody would ever mention it.”
“He rode at the head of his men and never once looked back.” ; “His medals covered the left side of his coat.” ; “He slept badly on the night before a battle.”

3 In the poem, the speaker presents grief as something that becomes useful with time.
“I have worn my sorrow so long that it has pockets now.”
“My sorrow came in winter and did not leave in spring.” ; “They told me that the grass would cover everything.” ; “I count the days since you went, and then I count again.”

3 In the story, the author mocks the professor's belief in his own modesty.
“‘I am the humblest man in this university,’ he told the reporter, ‘and you may print that on the front page.’”
“He left his title off the card on his door.” ; “His lectures began on time and ended on time.” ; “Students filled the hall to the last seat.”

3 In the novel, the heroine understands that her freedom will cost her the affection of her family.
“She signed her name, and heard, as clearly as if she were there, chairs being moved away from her at the table.”
“She signed her name in blue ink at the bottom of the page.” ; “Her family had lived in the same house for a century.” ; “She had always wanted to see the north.”

3 In the essay, the writer implies that progress in the village was uneven.
“We had electric light in the church before we had a doctor.”
“The road was paved in the year in which I was born.” ; “Our village has two bakeries and a mill.” ; “The old people still meet at the well.”

1 In the story, the grandmother trusts her own memory more than the calendar.
“‘The calendar says that spring begins on Tuesday,’ she said, ‘but my knees say that it began last week.’”
“The calendar hung between the stove and the window.” ; “She bought a new calendar every December.” ; “Spring came late to the mountains that year.”

1 In the novel, the boy is ashamed of his old coat.
“He folded the coat with the torn lining inside and carried it on his arm through the snow.”
“The coat had belonged to his cousin.” ; “It snowed for the third day in a row.” ; “He had two pairs of gloves and no hat.”

1 In the poem, the speaker thinks of the sea as a friend.
“I told the sea my news this morning; it has always been a good listener.”
“The sea was gray that morning, and the boats were late.” ; “I live two streets away from the harbor.” ; “Shells lay along the sand in a crooked line.”

1 In the story, the two neighbors are secretly competing with each other.
“On Monday she planted a row of tulips; on Tuesday there were two rows behind his fence.”
“Their gardens lay on either side of a low fence.” ; “She had lived there for nine years, he for eight.” ; “They both bought their seeds at the market.”

2 In the novel, the author suggests that the silence of the house is a kind of reproach.
“Every clock in the house had been stopped, and it seemed to Peter that he was the one who was expected to explain it.”
“The house stood at the end of a long avenue of lime trees.” ; “Peter had inherited the house from an aunt.” ; “There were eleven clocks in the house, all of them made in Geneva.”

2 In the story, the young doctor pretends to be more certain than she is.
“She wrote the prescription in a firm hand and went next door to look the word up.”
“She had opened her practice in the autumn.” ; “The patients sat on a bench along the wall.” ; “Her handwriting was small and round.”

2 In the poem, the speaker feels that the town has changed while he himself has not.
“They have moved the river two streets to the left, and I still fall into it.”
“The town has a new station with a roof of glass.” ; “I came back on the last day of summer.” ; “There is a river, and there are seven bridges.”

2 In the novel, Ines values her independence above comfort.
“She gave back the key to the warm room and kept the one to the street.”
“Her room was warm and looked out on the garden.” ; “She worked in the kitchen of a large hotel.” ; “She owned a lamp, a chair and eleven books.”

3 In the story, the narrator shows that the two sisters' politeness hides an old quarrel.
“They passed each other the salt with such care that one might have thought it would explode.”
“They ate at seven, as they had for forty years.” ; “The elder sister sat with her back to the window.” ; “There was always too much salt in the soup.”

3 In the novel, the author presents the judge's fairness as a form of indifference.
“He listened to the widow and to the thief with the same pleasant attention that he gave to the rain.”
“He had been a judge for twenty-six years and had never been late.” ; “The courtroom was heated by a single stove.” ; “The widow spoke first, and then the thief.”

3 In the essay, the writer argues that maps reveal the wishes of those who draw them.
“On my grandfather's map, our village is the size of the capital.”
“My grandfather's map was drawn in ink on linen.” ; “Our village lies between two hills.” ; “It takes four hours to walk from our village to the sea.”

3 In the poem, the speaker admits that she enjoys her own sadness a little.
“I keep a chair for my sorrow and am annoyed when it is late.”
“My sorrow came with the first cold wind.” ; “There are two chairs by the window and one by the door.” ; “I have not sung since the apple harvest.”
"""
QU = [(int(b[0][0]), b[0][2:], b[1], parts(b[2], 3)) for b in blocks(QUOTE, 3)]
def quote(level):
    cs = [c for c in QU if c[0] == level]
    def f(R):
        _, c, r, w = R.choice(cs); return q(c + "\n\nWhich quotation most effectively illustrates the claim?", r, w, "Ask of each quotation: does it show exactly what the claim says? The other quotations come from the same world but show only a fact about the person or the place.")
    return f
for _k in (1, 2, 3): tpl(f"rv_quote{_k}", _k)(quote(_k))

# ---- 2.4 inferences ------------------------------------------------------------
# level text that ends before the conclusion; the conclusion; three that go too far or contradict
INFER = """
1 The bakery sells its fresh rolls at full price until noon and at half price afterward. Yesterday Sam paid half price for his rolls. It can be concluded that Sam most likely
bought his rolls after noon.
arrived at the bakery when it opened. ; always buys his bread on sale. ; paid more than other customers did.

1 Cave fish of this kind are blind and find food only by smell. When researchers placed food behind a glass wall, where it could be seen but not smelled, the fish would therefore most likely
fail to find the food.
swim straight to the food. ; break the glass wall. ; learn to see the food.

1 The ferry to the island does not sail when waves are higher than three meters. Waves of five meters were recorded all day on Friday. This means that on Friday travelers
could not reach the island by ferry.
had to pay more for their tickets. ; reached the island faster than usual. ; were not allowed to leave their hotels.

1 Honey from the village is dark when bees visit chestnut trees and pale when they visit clover. This year's honey is unusually pale, which suggests that the bees
spent more time than usual on clover.
produced less honey than last year. ; avoided all flowers this year. ; preferred chestnut trees to clover.

1 The museum is open to groups only in the morning and to single visitors only in the afternoon. Mr. Ito visited the museum alone. He must therefore have been there
in the afternoon.
with a school group. ; on a weekend. ; before the museum was cleaned.

1 Plants of this species close their leaves when the air is dry. On Monday the leaves were open at seven o'clock and closed at noon, which suggests that between these hours the air
became drier.
became colder. ; was full of insects. ; did not move.

1 Every member of the chess club has played in at least one tournament. Lina has never played in a tournament. It follows that Lina
is not a member of the chess club.
does not know how to play chess. ; will join the chess club soon. ; has watched many tournaments.

1 The old road passes eleven villages, while the new one passes none. Buses that stop in the villages therefore most likely still use
the old road.
the new road. ; both roads in turn. ; neither of the roads.

1 In the experiment, mice chose the door with the smell of cheese even when the cheese itself was behind the other door. This suggests that the mice were guided by
smell rather than by sight.
sight rather than by smell. ; the color of the doors. ; the sounds of other mice.

1 The letter mentions the opening of the railway, which took place in 1869. The letter must therefore have been written
in 1869 or later.
before 1869. ; by a railway worker. ; during a train journey.

1 Of the forty houses on the street, only the three built of stone survived the fire. The rest were made of wood. This suggests that the stone houses
resisted the fire better because of their material.
were farther from the fire than the others. ; were built by richer families. ; had been built after the fire.

2 Ancient seeds found in the cave belong to a kind of wheat that cannot spread without human help, because its grains do not fall from the stalk. The presence of these seeds suggests that the people who used the cave
grew crops or traded with people who did.
lived in the cave for only one season. ; did not know how to make fire. ; ate nothing but wheat.

2 Students in the morning class did better on the test than students in the evening class. However, students chose their class themselves, and those who were already strong in the subject often chose the morning. The difference in results therefore
may not be caused by the time of day.
proves that people think best in the morning. ; shows that the test was too easy. ; will disappear in the following year.

2 Researchers asked people at a gym how important exercise was to them, and 95 percent answered “very important”. Since people who never exercise are unlikely to be found at a gym, the result
cannot be taken to describe the population as a whole.
shows that almost everyone exercises. ; proves that gyms are too crowded. ; means that the other 5 percent never exercise.

2 The pigment on the vase was not manufactured until 1704, yet the vase had been sold as a work of the sixteenth century. Unless the vase was repainted later, it
cannot be as old as the seller claimed.
must be worth more than was thought. ; was painted by a famous artist. ; was made in the sixteenth century.

2 The island's lizards have no natural enemies and do not run away from people. On the mainland, where snakes and hawks hunt them, lizards of the same species flee at the smallest movement. This suggests that the habit of fleeing
depends on whether there are predators.
is the same in all lizards. ; is learned from people. ; makes lizards grow faster.

2 After the town lowered bus fares, the number of passengers rose by a third. In the same month, however, the main road for cars was closed for repairs. It would therefore be a mistake to
credit the growth entirely to the lower fares.
expect any passengers in the future. ; repair the main road. ; believe that the number of passengers rose.

2 The two paintings have often been attributed to the same artist. But the brushstrokes in one slant to the left, as they do in the work of left-handed painters, while those in the other slant to the right. This makes it more likely that the paintings
were made by two different people.
were made in the same year. ; show the same place. ; are both copies.

2 The bridge was designed to carry loads ten times as heavy as the traffic of its day. Although traffic is now four times as heavy as it was then, the engineers conclude that the bridge
is still strong enough for the traffic it carries.
will collapse within a few years. ; was badly designed. ; carries less traffic than before.

2 Babies who were only four days old turned their heads more often toward a recording of their mother's language than toward a foreign one. Since they had had almost no time to learn after birth, the finding suggests that babies
begin to become familiar with a language before they are born.
understand the meaning of words at birth. ; prefer music to speech. ; cannot hear foreign languages.

2 Whale songs recorded in the 1960s are higher than those recorded in the same waters today. Microphones of both periods were tested and give the same readings. The change is therefore most likely
a real change in the songs of the whales.
an error of the older microphones. ; a result of recording other species. ; too small to be measured.

2 The manuscript describes the eclipse in detail, including the minute at which birds fell silent. Records show that on that day the sky was covered with clouds in the author's own town. The author must therefore have
seen the eclipse elsewhere or relied on another person's report.
invented the eclipse. ; lived in a town without birds. ; observed the eclipse from home.

2 Trees on the windy side of the hill are short and thick, while those of the same species on the sheltered side are tall and thin. Seeds from both sides, planted together in a greenhouse, grew into trees of the same shape. The difference on the hill is therefore caused
by the wind and not by the seeds.
by the seeds and not by the wind. ; by the age of the trees. ; by the greenhouse.

3 Critics of the new fertilizer point out that fields treated with it lost more soil than others. Yet farmers tended to use it on their steepest fields, where soil is lost most easily. Before blaming the fertilizer, one would have to
compare treated and untreated fields of the same steepness.
stop using fertilizer on all fields. ; show that steep fields are more productive. ; ask the critics to apologize.

3 The historian Livia Conti never cites the two documents that contradict her thesis, although her letters show that she knew both of them. Her readers can therefore
not rely on her book alone for a balanced account.
be certain that her thesis is false. ; assume that the documents are forged. ; ignore her letters as unimportant.

3 If the crater had been formed by a volcano, the rocks around it would contain gas bubbles; if it had been formed by an impact, they would contain quartz with parallel cracks. The rocks contain such quartz and no bubbles. The evidence thus
points to an impact and away from a volcano.
shows that both events took place. ; is consistent with either explanation. ; rules out an impact.

3 Songbirds raised in silence still sing, but their songs are simple and lack the local pattern. Birds that hear recordings of adults develop the full song. It seems that in these birds
the ability to sing is inborn, while the details of the song are learned.
both the ability to sing and the song are entirely learned. ; songs cannot be influenced by experience. ; silence makes birds unable to sing.

3 The economist found that countries with more storks per square kilometer have higher birth rates. Both numbers, however, are higher in countries with a large rural population. The link between storks and births is therefore probably
a by-product of a third factor.
evidence that storks raise the birth rate. ; the result of a counting error. ; stronger in cities than in villages.

3 In the play's first edition the king dies in the fourth act; in the second he survives until the fifth. The playwright was no longer alive when the second edition was printed. Unless he left instructions that have been lost, the change was probably
made by someone else.
requested by the playwright. ; present in the original manuscript. ; an error in the first edition.

3 A test for the disease gives a false alarm in 5 percent of healthy people. If the disease itself is found in only one person in ten thousand, then among those who test positive
the great majority will in fact be healthy.
nearly everyone will have the disease. ; exactly 5 percent will be healthy. ; no one will be healthy.

3 The settlers' diaries complain of hunger every winter, but the animal bones found in their trash pits show that they ate meat in all seasons. The two sources can be reconciled if one assumes that the settlers
had meat but lacked other foods that they considered a proper meal.
wrote their diaries many years later for fun. ; never ate meat in winter. ; did not know how to hunt.

3 The philosopher held that no general rule of conduct is without exceptions. Her opponents replied that this claim is itself a general rule. If they are right that it falls under its own judgment, then her claim
must admit of exceptions as well.
is the only rule without exceptions. ; has nothing to do with conduct. ; was borrowed from her opponents.

3 For a century, ships in the strait reported a strange bell-like sound in fog. The reports stopped in 1931, the year in which a wreck with its bell still hanging was raised from the rocks. The timing suggests that the sound
came from the bell of the wreck, moved by the water.
was invented by the sailors. ; was caused by the fog itself. ; continued after 1931 but was not reported.

3 Two teams dated the same bone. The first used a sample from its surface, which had been in contact with younger soil; the second drilled into its core. Where their results differ, the second team's date
deserves more trust.
should be added to the first one. ; must be wrong by the same amount. ; tells us only the age of the soil.

1 The library sends a reminder only to readers whose books are late. Omar has just received a reminder from the library. It follows that Omar
has at least one book that is late.
has never borrowed a book before. ; has lost his library card. ; returned all his books last week.

1 The red berries on this bush are ripe, while the green ones are not. Birds eat only ripe berries. In July, when all the berries were green, the birds therefore most likely
left the berries alone.
ate most of the berries. ; built nests in the bush. ; turned the berries red.

1 In winter the lake is covered with ice, and the fishing boats stay in the harbor. In January all the boats but one were in the harbor; that one was being repaired in town. This suggests that in January
nobody was fishing from a boat on the lake.
one boat was fishing on the lake. ; the lake had no ice. ; all the boats needed repairs.

1 Anna's watch runs five minutes fast, and she knows it. When her watch shows 8:05, Anna therefore assumes that the time is
8:00.
8:05. ; 8:10. ; five minutes later than it really is.

1 Bread made with this yeast rises only in a warm kitchen. The baker used the yeast on Monday, and the bread did not rise. One likely explanation is that the kitchen
was too cold.
was too warm. ; was too clean. ; was larger than usual.

2 A survey found that people who have moved to the city describe village life more warmly than people who still live in a village. Since the movers chose to leave, their warm words most likely
reflect memory as much as real experience.
prove that village life is better than city life. ; show that nobody wanted to leave. ; were copied from people in the villages.

2 Two clocks were set to the same time. After a week, the clock on the mountain was ahead of the clock in the valley by a tiny but measurable amount. When the clocks were exchanged, it was again the one on the mountain that ran ahead. The difference is therefore due to
the place and not to the clocks.
a fault in one of the clocks. ; the person who set the clocks. ; the length of the week.

2 The old recipe asks for “as much flour as the eggs will take.” A modern reader needs an exact amount, but eggs at that time were smaller and differed greatly in size. The writer of the recipe probably avoided a number because
a fixed amount would often have been wrong.
flour was too expensive to measure. ; the writer did not know how to count. ; the recipe does not really need flour.

2 In the first year, only the strongest swimmers joined the club, and the average time was excellent. In the second year, the club opened its doors to beginners, and the average time became worse. It would be wrong to conclude from this that
the original members had become slower.
beginners had joined the club. ; the average time had changed. ; the club had become larger.

2 The inscription thanks the emperor by name, yet it calls him “divine,” a title that was given to emperors only after their death. The inscription was therefore most likely carved
after the emperor had died.
on the day on which he came to power. ; by the emperor himself. ; before the emperor was born.

3 A newspaper asked readers to report whether they had ever seen a ghost; 72 percent of those who wrote in said yes. People with nothing to report had little reason to write. The true percentage among all readers is thus likely to be
considerably lower.
exactly the same. ; considerably higher. ; impossible, because ghosts cannot be counted.

3 The company announced that complaints about its trains had fallen by half. In the same year it had replaced its free complaint line with a form of eleven pages. The fall in complaints may therefore show only that
complaining had become more difficult.
the trains had become more punctual. ; passengers preferred the long form. ; the company had fewer trains.

3 If the letters had been forged in the twentieth century, the forger would have needed to know a spelling rule that scholars discovered only in 1987. But the letters have been in the archive since 1921. It follows that the spelling in the letters
speaks for their being genuine.
was corrected by scholars in 1987. ; proves that they were forged after 1987. ; was unusual for its time.

3 Every species of finch on the islands has a beak suited to the food of its own island. Yet the finches' genes show that they all descend from a single species that arrived from the mainland. The differences between their beaks must therefore have developed
after the birds had reached the islands.
before the birds left the mainland. ; because several species arrived together. ; without any connection with food.

3 The mayor says that the new lamps have made the park safer, since no crime was reported there last year. But none was reported in the two years before the lamps were installed either. The mayor's figures therefore
do not show that the lamps made any difference.
prove that the lamps were useless in every respect. ; show that crime has increased. ; must have been invented.
"""
IN = [(int(b[0][0]), b[0][2:], b[1], parts(b[2], 3)) for b in blocks(INFER, 3)]
def infer(level):
    cs = [c for c in IN if c[0] == level]
    def f(R):
        _, t, r, w = R.choice(cs); return q(t + " ______\n\nWhich choice most logically completes the text?", r, w, f"State the facts one by one and ask what must follow from all of them: {r} The other choices contradict a fact or add something that the text does not say.")
    return f
for _k in (1, 2, 3): tpl(f"rv_infer{_k}", _k)(infer(_k))

# Patterns of reasoning that return in many texts, with new facts each time.
OBJ = [("coin", "coins", "was first made in", "minted"), ("type of glass bead", "beads", "was first produced in", "produced"), ("kind of paper", "sheets", "was first manufactured in", "manufactured"), ("type of nail", "nails", "was first made by machine in", "made"), ("blue pigment", "traces of the pigment", "was first sold in", "sold"), ("type of brick", "bricks", "was first fired in", "fired")]
PLACE = ["the floor of the chapel", "the foundation of the watchtower", "the oldest wall of the inn", "the lowest step of the harbor stairs", "the floor of the mill", "the base of the fountain", "the wall of the granary", "the cellar of the town hall"]
@tpl("rv_date", 2)
def _(R):
    o, os, v, p = R.choice(OBJ); pl = R.choice(PLACE); y = R.randint(1420, 1890); thing = pl.split(" of ", 1)[1]; old = y - R.randint(40, 150)
    return q(f"Local tradition says that {thing} was built in {old}. During repairs, however, workers found several {os} sealed inside {pl}, where they could have been placed only during construction. This {o} {v} {y}. The find therefore suggests that {thing} ______\n\nWhich choice most logically completes the text?", f"was built no earlier than {y}.", [f"was built exactly in {old}.", f"was built before {old}.", f"was repaired for the first time in {old}."], f"Something sealed inside during construction cannot be younger than the building. The {os} did not exist before {y}, so the building is from {y} or later. We do not know the exact year, only the limit.")
GROUPS = [("Students who eat breakfast", "students who skip it", "get better grades", "come from families with more free time in the morning", "breakfast"), ("Employees who cycle to work", "those who drive", "take fewer sick days", "are on average ten years younger", "cycling"), ("Children who own many books", "children who own few", "read more easily", "have parents who read to them more often", "owning books"), ("Towns with more parks", "towns with fewer parks", "have healthier residents", "are richer and have more doctors", "parks"), ("People who own dogs", "people without dogs", "walk more", "live more often in houses near open fields", "owning a dog"), ("Drivers of red cars", "drivers of white cars", "have more accidents", "are on average much younger", "the color of the car"), ("Patients who chose the new treatment", "patients who chose the old one", "recovered faster", "had milder symptoms at the start", "the new treatment"), ("Schools with a music program", "schools without one", "have higher test scores", "receive far more money per student", "the music program"), ("People who drink green tea", "people who do not", "live longer", "smoke less and exercise more", "green tea"), ("Gardeners who talk to their plants", "gardeners who do not", "grow taller tomatoes", "water their plants more regularly", "talking to plants"), ("Singers who warm up for an hour", "singers who warm up for ten minutes", "perform better", "have had longer training", "the long warm-up"), ("Cities with bicycle lanes", "cities without them", "have cleaner air", "have less heavy industry", "bicycle lanes")]
@tpl("rv_third", 3)
def _(R):
    a, b, e, c, x = R.choice(GROUPS); n = R.choice([400, 650, 900, 1200, 2000]); verb = "do" if not x.startswith(("the", "owning", "talking", "cycling", "breakfast", "green")) else "does"
    return q(f"{a} {e} than {b}, according to a survey of {n} cases. The same survey shows that {low(a) if not a.startswith('Drivers') else low(a)} also {c}. On the basis of the survey alone, it is therefore ______\n\nWhich choice most logically completes the text?", f"impossible to say how much of the difference is due to {x}.", [f"certain that {x} explains the whole difference.", f"clear that {x} has no effect of any kind.", "reasonable to conclude that the survey asked the wrong people."], f"The two groups differ in two ways at once. Either difference could be the cause, so the survey cannot separate them. It also does not prove that {x} has no effect.")

# ---- 2.3 evidence from tables ------------------------------------------------------
TAB = [
 ("Botanist {n} grew {r} under lamps of different colors and measured their average height after four weeks.", "Color of the lamp", ["Red", "Blue", "Green", "White"], "Average height (cm)", ["beans", "basil plants", "sunflowers", "tomato plants"], (12, 48), "plants under the {x} lamp", "grew", "cm", "height"),
 ("A city measured the average temperature of streets with different surfaces at noon on {r}.", "Surface", ["Asphalt", "Light stone", "Grass", "Gravel"], "Temperature (°C)", ["a July day", "the hottest day of August", "a sunny day in June"], (24, 58), "the street with {x}", "reached", "°C", "temperature"),
 ("Researcher {n} counted how many birds visited feeders with different foods during {r}.", "Food", ["Sunflower seeds", "Oats", "Peanuts", "Corn"], "Number of visits", ["one morning", "one week in January", "a single snowy day"], (14, 96), "the feeder with {x}", "had", "visits", "number of visits"),
 ("A swimming club compared how far its members could swim in ten minutes {r}.", "Group", ["Beginners", "Juniors", "Seniors", "Trainers"], "Average distance (m)", ["before the summer course", "in the first week of May", "at the end of the season"], (180, 690), "the group of {x}", "swam", "m", "distance"),
 ("Engineer {n} tested how long batteries of four brands lasted in {r}.", "Brand", ["Alto", "Brio", "Cima", "Duro"], "Time (hours)", ["a flashlight", "a small radio", "a toy train"], (11, 64), "the {x} battery", "lasted", "hours", "time"),
 ("A library recorded how many books were borrowed from four sections in {r}.", "Section", ["History", "Science", "Travel", "Poetry"], "Books borrowed", ["March", "one week of October", "the first half of May"], (35, 420), "the {x} section", "lent out", "books", "number of books"),
 ("Geologist {n} measured how fast water passes through four kinds of soil taken from {r}.", "Soil", ["Sand", "Clay", "Loam", "Peat"], "Water passed in one hour (mL)", ["a riverbank", "an old field", "a forest"], (20, 380), "{x}", "let through", "mL", "amount of water"),
 ("Students asked {r} how they get to school.", "Way of travel", ["On foot", "Bicycle", "Bus", "Car"], "Number of students", ["two hundred classmates", "everyone in the ninth grade", "the students of three schools"], (12, 94), "the answer “{x}”", "was given by", "students", "number of students"),
]
NAMES = ["Maya Torres", "Ivo Lindt", "Aisha Karimova", "Ben Osei", "Lucia Ferro", "Daniel Park", "Zhanna Ermek", "Paulo Reis", "Edith Crane", "Yusuf Demir", "Hye-jin Seo", "Marta Kowal"]
def table(h1, h2, rows): return f"\n\n| {h1} | {h2} |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows)
def setup(R):
    intro, h1, xs, h2, rs, (lo, hi), who, verb, unit, what = R.choice(TAB); name = R.choice(NAMES); vs = R.sample(range(lo, hi + 1), 4)
    def W(i): x = xs[i]; return who.format(x=low(x) if not who.startswith("the {x} battery") and not who.startswith("the {x} section") and "“" not in who else x)
    return intro.format(n=name, r=R.choice(rs)) + table(h1, h2, list(zip(xs, vs))), W, verb, unit, what, vs, xs
cap = lambda s: s[0].upper() + s[1:]
more = lambda u: f" {u}" if u in ("cm", "°C", "m", "hours", "mL") else ""
@tpl("rt_most", 1)
def _(R):
    t, W, verb, unit, what, v, xs = setup(R); o = sorted(range(4), key=lambda i: v[i]); top = R.random() < .5; i = o[-1] if top else o[0]; j, k = o[-2] if top else o[1], o[1] if top else o[2]
    if abs(v[i] - v[j]) < 3: return None
    word = "highest" if top else "lowest"
    return q(t + f"\n\nWhich statement about the {word} value is supported by the table?", f"{cap(W(i))} {verb} {v[i]} {unit}, the {word} value of the four.", [f"{cap(W(j))} {verb} {v[j]} {unit}, the {word} value of the four.", f"{cap(W(i))} {verb} {v[j]} {unit}, the {word} value of the four.", f"{cap(W(k))} {verb} {v[i]} {unit}, the {word} value of the four."], f"Find the {word} number in the second column: {v[i]}. It stands in the row “{xs[i]}”. The other choices take a wrong row or join a row with the number of another one.")
@tpl("rt_diff", 2)
def _(R):
    t, W, verb, unit, what, v, xs = setup(R); a, b, c, d = R.sample(range(4), 4)
    if v[a] < v[b]: a, b = b, a
    D = v[a] - v[b]
    if D < 4 or len({v[a] - v[b], v[a] + v[b], D + 2}) < 3: return None
    return q(t + f"\n\nThe author of a report wants to compare “{xs[a]}” with “{xs[b]}”. Which choice uses data from the table correctly to make this comparison?", f"{cap(W(a))} {verb} {v[a]} {unit}, which is {D}{more(unit)} more than {W(b)}.", [f"{cap(W(b))} {verb} {v[b]} {unit}, which is {D}{more(unit)} more than {W(a)}.", f"{cap(W(a))} {verb} {v[a]} {unit}, which is {v[a] + v[b]}{more(unit)} more than {W(b)}.", f"{cap(W(a))} {verb} {v[a]} {unit}, which is more than {W(c)} and {W(d)} together." if v[a] <= v[c] + v[d] else f"{cap(W(a))} {verb} {v[b]} {unit}, which is {D}{more(unit)} more than {W(b)}."], f"Read both rows: {v[a]} and {v[b]}. The difference is ${v[a]} - {v[b]} = {D}$, and “{xs[a]}” is the larger one.")
YEARS = [("the number of storks nesting in {p}", "storks"), ("the number of visitors a day to the museum in {p}", "visitors"), ("the number of bicycles counted each day in {p}", "bicycles"), ("the number of students learning Latin in {p}", "students"), ("the number of wells in use in {p}", "wells"), ("the number of bookshops in {p}", "bookshops")]
TOWNS = ["Ardel", "Borun", "Cresk", "Dovra", "Elmet", "Farro", "Gisk", "Hovel Bay", "Istra", "Jarne"]
@tpl("rt_trend", 3)
def _(R):
    what, u = R.choice(YEARS); p = R.choice(TOWNS); y0 = R.choice([1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995]); a = R.randint(40, 90); b = a + R.randint(25, 70); c = b + R.randint(20, 60); d = c - R.randint(15, c - a - 5) if c - a > 22 else None
    if d is None or d in (a, b): return None
    ys = [y0, y0 + 10, y0 + 20, y0 + 30]; t = table("Year", u.capitalize(), list(zip(ys, (a, b, c, d))))
    w = what.format(p=p)
    return q(f"The table shows {w}." + t + f"\n\nA historian claims that {w} grew for two decades but that part of this growth was later lost. Which choice most effectively uses data from the table to support the claim?", f"The number rose from {a} in {ys[0]} to {c} in {ys[2]} and then fell to {d} in {ys[3]}.", [f"The number rose from {a} in {ys[0]} to {b} in {ys[1]} and to {c} in {ys[2]}.", f"The number was higher in {ys[3]}, at {d}, than in {ys[0]}, at {a}.", f"The number fell from {c} in {ys[2]} to {d} in {ys[3]}."], "The claim has two parts: growth for two decades, then a partial loss. Only this choice gives numbers for both parts. The other choices are true but cover only one part.")
EFFECT = [("plants", "a new fertilizer", "average height in cm", "the fertilizer made the plants grow taller", "were taller"), ("students", "a memory course", "average score in points", "the course improved the students' memory", "scored higher"), ("runners", "a new training plan", "average distance in km", "the plan helped the runners to run farther", "ran farther"), ("hens", "extra light in winter", "eggs per week", "the light made the hens lay more eggs", "laid more eggs"), ("apprentices", "practice with a model", "average score in points", "the model helped the apprentices to learn", "scored higher"), ("patients", "a daily walk", "hours of sleep in one week", "the walk helped the patients to sleep longer", "slept longer"), ("cows", "calm music", "milk in liters per day", "the music increased the amount of milk", "gave more milk"), ("drivers", "a warning lamp", "average points for careful driving", "the lamp made the drivers more careful", "drove more carefully")]
@tpl("rt_control", 3)
def _(R):
    who, x, m, cl, got = R.choice(EFFECT); b = R.randint(20, 60); g1, g2 = R.randint(14, 30), R.randint(0, 4); b2 = b + R.randint(-3, 3); n = R.choice([20, 24, 30, 40, 50])
    t = f"\n\n| Group of {who} | Before | After |\n|---|---|---|\n| With {x} | {b} | {b + g1} |\n| Without it | {b2} | {b2 + g2} |"
    if b2 == b: return None
    return q(f"To test {x}, researchers divided {2 * n} {who} into two groups of {n}. The table shows the results ({m})." + t + f"\n\nThe researchers conclude that {cl}. Which choice most effectively uses data from the table to support this conclusion?", f"The result of the group with {x} rose by {g1}, while that of the other group rose by only {g2}." if g2 else f"The result of the group with {x} rose by {g1}, while that of the other group did not change.", [f"The result of the group with {x} was {b} before the test and {b + g1} after it.", f"Before the test the results of the two groups, {b} and {b2}, were not exactly the same.", f"The group without {x} had a result of {b2 + g2} at the end of the test."], f"To show that {x} was the cause, we need a comparison: the change with it (+{g1}) and the change without it (+{g2}). A rise in one group alone could have another reason, such as time.")
@tpl("rt_except", 2)
def _(R):
    t, W, verb, unit, what, v, xs = setup(R); s = sorted(v); cutv = R.randrange((s[0] + 4) // 5 * 5, s[1] + 1, 5) if (s[0] + 4) // 5 * 5 <= s[1] else None
    if cutv is None or cutv in v or s[1] - s[0] < 6: return None
    i = v.index(s[0]); oth = [j for j in range(4) if j != i]; R.shuffle(oth)
    return q(t + f"\n\nA student writes: “All the values except one are above {cutv}.” Which choice uses data from the table to complete the student's point?", f"The exception is “{xs[i]}”, with a value of {v[i]}.", [f"The exception is “{xs[oth[0]]}”, with a value of {v[oth[0]]}.", f"The exception is “{xs[i]}”, with a value of {v[oth[1]]}.", f"The exception is “{xs[oth[2]]}”, with a value of {v[i]}."], f"Compare each number with {cutv}. Only {v[i]} is below it, and it stands in the row “{xs[i]}”.")

# ---- 1.3 two texts ---------------------------------------------------------------------
# level claim of text 1 in short | text 1 | text 2 | answer of author 2 | three wrong ones | on what both agree | three wrong ones
CROSS = """
1 | the value of homework
Homework in the first years of school is useful because it teaches children to plan their time. Even ten minutes a day builds a habit that will serve them later.
Young children who are given homework do not plan their time; their parents plan it for them. Children do learn to manage time, but they learn it by choosing how to fill a free afternoon.
By arguing that homework in these years does not really train the skill that Text 1 names ; By agreeing that ten minutes of homework a day are enough ; By suggesting that children should be given more homework ; By claiming that planning one's time is not an important skill
Learning to manage time is good for children. ; Parents should help with homework. ; Free afternoons are harmful. ; Homework should be longer.

1 | the cause of the bees' death
The bees in the valley are dying because of a new mite. The mite was first seen in 2015, and the first hives were lost in the same year.
Mites are certainly present in the valley. But the strongest losses are on farms that use a certain spray, and hives with mites on farms without the spray usually survive.
By suggesting that the mite alone does not explain the losses ; By denying that there are any mites in the valley ; By agreeing that the mite is the only cause ; By arguing that the number of bees is growing
There are mites in the valley. ; The spray kills mites. ; The losses began before 2015. ; Farms should buy new hives.

1 | reading on paper
Reading on paper is better than reading on a screen. Students who read a chapter on paper remembered more of it in every study that I have seen.
The studies usually compare people who read fast on screens with people who read slowly on paper. When both groups are told to take the same time, the difference disappears.
By pointing out that the speed of reading may explain the result ; By agreeing that screens harm the memory ; By claiming that students never read on screens ; By arguing that paper is too expensive
In many studies, students who read on paper remembered more. ; People read faster on paper. ; Screens should be banned in schools. ; Reading slowly is a waste of time.

1 | the best way to save an old theater
The old theater should be kept exactly as it was built. Every change, even a new chair, takes away a piece of its history.
A building that nobody can use is soon forgotten. The theater has survived for a century only because each generation changed it a little: first electric light, then heating, then a lift.
By arguing that changes have helped the theater to survive ; By agreeing that no new chairs should be bought ; By suggesting that the theater should be pulled down ; By claiming that the theater has never been changed
The survival of the old theater matters. ; The theater should have no heating. ; The theater is less than fifty years old. ; A new theater should be built.

1 | why cats purr
Cats purr because they are content. Anyone who has held a cat on a winter evening knows this.
Cats do purr when they are content, but they also purr when they are injured or frightened. Some researchers think that the sound helps them to calm themselves.
By saying that contentment is only one of the reasons ; By denying that content cats purr ; By agreeing that purring has a single cause ; By arguing that cats do not purr in winter
Content cats purr. ; Frightened cats are silent. ; Purring is harmful to cats. ; Cats purr only when they are held.

2 | why the Norse left the island
The Norse settlers abandoned the island because the climate became colder. Ice cores show a clear drop in temperature in the century before they left.
The Inuit lived through the same cold on the same island and stayed. What the Norse failed to do was to change: they went on raising cattle where others hunted seals.
By arguing that the way the settlers responded to the cold mattered as well as the cold itself ; By denying that the climate became colder ; By claiming that the Inuit left the island first ; By suggesting that the ice cores were dated incorrectly
The climate of the island became colder. ; The Norse hunted seals. ; The Inuit raised cattle. ; The Norse returned to the island later.

2 | whether machines can be creative
A program that composes music is not creative. It only recombines pieces of what people have written before.
If recombining what came before were enough to disqualify an artist, we would have to take the title from most composers. What programs lack is not originality but a reason to prefer one result to another.
By questioning whether recombination is a good reason for denying creativity ; By claiming that programs never use earlier music ; By agreeing that composers never borrow from others ; By arguing that programs choose their results for good reasons
Programs that compose music use what people have written before, and something is missing in them. ; Composers should not use computers. ; Music written by programs is always unpleasant. ; Most composers are not creative.

2 | the purpose of the cave paintings
The animals on the cave walls were painted for hunting magic. People painted the game they hoped to kill.
The bones found in the cave come almost entirely from reindeer, yet reindeer are almost absent from its walls, which are covered with horses and lions. People did not paint what they ate.
By presenting evidence that does not fit the idea of hunting magic ; By agreeing that the painters hoped to kill lions ; By arguing that no animals were eaten in the cave ; By claiming that the paintings are modern
The walls of the cave show animals. ; The people of the cave ate mostly horses. ; The paintings show reindeer above all. ; The painters did not hunt.

2 | the success of the small schools
Small schools produce better results. When the region's schools were ranked, eight of the top ten had fewer than a hundred students.
Small schools also fill the bottom of the same ranking. In a small school a few strong or weak students are enough to move the average, so small schools are found at both ends.
By showing that the ranking can be explained by chance in small groups ; By agreeing that small schools are always better ; By claiming that large schools were left out of the ranking ; By arguing that rankings should include more students from small schools
Many of the schools at the top of the ranking are small. ; Large schools have weaker teachers. ; The ranking is a forgery. ; Small schools should be closed.

2 | how the stones were moved
The great stones must have been carried to the site by glaciers. No community of farmers could have dragged them over two hundred kilometers.
No trace of a glacier has been found between the quarry and the site. On the other hand, a group of forty volunteers recently moved a stone of the same weight on a wooden sled at a speed of more than a kilometer a day.
By arguing that people could have moved the stones after all ; By agreeing that farmers were too weak to move the stones ; By suggesting that the stones were never moved ; By claiming that glaciers destroyed the quarry
The stones come from a place other than the site. ; Glaciers once covered the site. ; The stones weigh less than was thought. ; Volunteers built the monument.

2 | what a translation should be
A translation should read as if the book had been written in the new language. The reader should never be reminded that there is a translator.
A translation that hides its origin also hides a whole way of thinking. Let some sentences stay strange: the strangeness is what the reader came for.
By arguing that something valuable is lost when a translation sounds completely natural ; By agreeing that the translator should be invisible ; By suggesting that books should not be translated ; By claiming that strange sentences are usually errors
How natural a translation sounds affects what its reader experiences. ; Translators should be paid more. ; Foreign books are difficult to understand. ; The best translations are made by machines.

2 | the effect of the new road
The new road has been good for the villages. Since it opened, the average income in the valley has risen by a fifth.
Averages can hide as much as they show. Most of the gain went to three hotels near the junction, while shops in the villages along the old road have closed.
By pointing out that the benefits are not shared equally ; By denying that the average income has risen ; By arguing that the road should have been built earlier ; By claiming that the hotels have lost money
The average income in the valley has increased. ; The old road should be closed. ; All villages have profited. ; Hotels are bad for the valley.

3 | the origin of writing
Writing was invented by accountants. The oldest tablets are lists of sheep, grain and debts, and no one would have needed signs for poetry before they needed them for taxes.
That the oldest surviving tablets are lists tells us what was kept in the clay of palace archives. Signs on wood, leather or leaves, whatever they recorded, had no chance of reaching us.
By warning that the surviving evidence may not represent the earliest writing ; By agreeing that poetry was written down first ; By arguing that the tablets have been misread ; By denying that any of the tablets contain lists
The oldest surviving tablets contain lists. ; Taxes were invented before writing. ; Wood lasts longer than clay. ; Accountants wrote the first poems.

3 | the value of forgetting
Forgetting is a failure of the brain, and every step toward a perfect memory would be a step forward.
The mnemonist whom psychologists studied in the 1920s could forget nothing, and he could hardly follow a simple story: each word brought back a hundred others. To understand is to leave things out.
By using a case to suggest that forgetting plays a useful part in understanding ; By agreeing that a perfect memory would help people to understand stories ; By arguing that no one has ever had an unusually good memory ; By claiming that the brain never forgets anything
People normally forget part of what they experience. ; A perfect memory makes reading easier. ; Psychologists should stop studying memory. ; Stories are harder to remember than words.

3 | the decline of the empire
The empire fell because its army was defeated. In the last decade it lost four battles, and after the fourth there was no one left to defend the capital.
A century earlier the same empire had lost six battles in five years and had raised new armies each time. By the end, provinces that were no longer paid in silver had no reason to send soldiers.
By suggesting that the defeats became fatal only because of a deeper economic weakness ; By denying that the empire lost battles in its last decade ; By arguing that the army was stronger than ever before ; By claiming that the provinces had never sent soldiers
The empire suffered military defeats. ; The empire grew richer at the end. ; The capital was never taken. ; The army was paid too much.

3 | emotion in scientific writing
Scientific writing should be free of emotion. A reader who notices that the author is moved will begin to doubt the data.
The great naturalists of the nineteenth century wrote with open delight, and nobody has found their measurements less exact for it. What should make a reader doubt the data is missing data.
By arguing that visible emotion and exact data can go together ; By agreeing that delight makes measurements less exact ; By claiming that the naturalists hid their feelings ; By suggesting that scientific texts need no data
Readers should be able to trust the data in a scientific text. ; Scientists of the nineteenth century were careless. ; Emotion is necessary in every scientific text. ; Readers prefer texts without numbers.

3 | the painter's late style
In her last years the painter turned to broad, blurred shapes. Critics have rightly seen in them a new freedom, a decision to leave detail behind.
Her doctor's records, opened in 2016, show that her sight was failing from 1962 on, which is when the edges in her pictures begin to soften. One may still call the result freedom, but one should not call it a decision.
By agreeing about the quality of the late works while disputing that the change was chosen ; By denying that the shapes in the late works are blurred ; By arguing that the late works are of no artistic value ; By claiming that the painter's sight improved with age
The painter's late pictures contain softer shapes than before. ; The painter regretted her late style. ; Critics have ignored the late pictures. ; The doctor's records are false.

3 | why cities grow beside rivers
Cities stand on rivers because people need water to drink. Without it, no large settlement could last a week.
Villages need water to drink, and wells can supply it. What a village on a river has, and a village with a well has not, is a road that carries a ton of grain for the cost of carrying a sack on land.
By arguing that transport, more than drinking water, explains why towns on rivers became large ; By agreeing that wells cannot supply a village ; By claiming that cities do not need drinking water ; By suggesting that grain was cheaper on land
People in a settlement need drinking water. ; Large cities have always had wells. ; Roads are cheaper than rivers. ; Villages on rivers never grow.

1 | the way to learn vocabulary
The best way to learn new words is to study long lists. A student who learns fifty words a day will know a whole dictionary in a few years.
Most words learned from lists are gone within a month. Words stay when we meet them again and again in stories and conversations.
By arguing that words learned from lists are soon forgotten ; By agreeing that fifty words a day are enough ; By suggesting that students should learn longer lists ; By claiming that stories contain no new words
It is useful to learn new words. ; Dictionaries are too long. ; Conversations are a waste of time. ; Lists should contain exactly fifty words.

1 | whether zoos are useful
Zoos are useful because they save rare animals. Without zoos, several species would no longer exist.
A few species have indeed been saved in zoos. But most animals in zoos are not rare at all; they are there because visitors like to look at them.
By saying that the reason given in Text 1 applies only to a small part of the animals ; By denying that any species has been saved in a zoo ; By agreeing that all animals in zoos are rare ; By arguing that visitors do not like animals
Zoos have helped some species to survive. ; Zoos should have no visitors. ; Rare animals are the most popular ones. ; All zoos should be closed.

3 | the meaning of a silent ending
The film ends with a full minute of silence. It is the director's way of telling us that nothing more can be said about the war.
The director's notes show that a song was planned for the last minute and that the rights could not be bought in time. The silence is powerful, but it was first of all a bill that nobody paid.
By agreeing that the silence has an effect while denying that it was planned as a message ; By denying that the film ends in silence ; By arguing that the silence weakens the film ; By claiming that the director wanted no music in the film
The last minute of the film is silent. ; The song would have improved the film. ; The film is not about the war. ; The director's notes have been lost.
"""
CR = []
for b in CROSS.strip().split("\n\n"):
    x = [y.strip() for y in b.strip().splitlines()]; assert len(x) == 5, x[0]; lv, t = x[0].split(" | "); CR.append((int(lv), t, x[1], x[2], parts(x[3]), parts(x[4])))
two = lambda c: f"**Text 1**\n{c[2]}\n\n**Text 2**\n{c[3]}"
def resp(level):
    cs = [c for c in CR if c[0] == level]
    def f(R):
        c = R.choice(cs); return q(two(c) + f"\n\nBased on the texts, how would the author of Text 2 most likely respond to the view of {c[1]} presented in Text 1?" if not c[1].startswith(("why", "how", "what", "whether")) else two(c) + f"\n\nText 1 takes a position on {c[1]}. Based on the texts, how would the author of Text 2 most likely respond to it?", c[4][0], c[4][1:], "First put each text into one sentence. Then see whether the second author agrees, disagrees or agrees in part. Here the second author does this: " + low(c[4][0]) + ".")
    return f
def both(level):
    cs = [c for c in CR if c[0] == level]
    def f(R):
        c = R.choice(cs); return q(two(c) + "\n\nBased on the texts, with which statement would both authors most likely agree?", c[5][0], c[5][1:], "Look for a statement that each text says or takes for granted. The authors disagree about the explanation or the conclusion, but not about this.")
    return f
# What the second text does, in general words.
DOES = {"the value of homework": 0, "the cause of the bees' death": 1, "reading on paper": 1, "the best way to save an old theater": 0, "why cats purr": 2, "why the Norse left the island": 1, "whether machines can be creative": 0, "the purpose of the cave paintings": 3, "the success of the small schools": 1, "how the stones were moved": 3, "what a translation should be": 0, "the effect of the new road": 2, "the origin of writing": 4, "the value of forgetting": 3, "the decline of the empire": 1, "emotion in scientific writing": 3, "the painter's late style": 1, "why cities grow beside rivers": 1, "the way to learn vocabulary": 0, "whether zoos are useful": 2, "the meaning of a silent ending": 1}
WHAT = ["It rejects the reason given in Text 1 and offers a different view.", "It accepts a fact from Text 1 but explains it in another way.", "It accepts the statement in Text 1 but shows that it is incomplete.", "It brings in evidence that does not fit the claim in Text 1.", "It points out that the evidence used in Text 1 may be one-sided."]
FAR = ["It repeats the claim of Text 1 in simpler words.", "It adds a further example that supports the claim of Text 1.", "It tells the life story of the author of Text 1.", "It changes the subject to a question that Text 1 does not touch.", "It describes how the idea in Text 1 was first discovered."]
def does(level):
    cs = [c for c in CR if c[0] == level]
    def f(R):
        c = R.choice(cs); return q(two(c) + "\n\nWhich choice best describes the relationship of Text 2 to Text 1?", WHAT[DOES[c[1]]], R.sample(FAR, 3), "Text 1 makes a claim. Text 2 is about the same question and does not simply repeat or support the claim. " + WHAT[DOES[c[1]]])
    return f
for _k in (1, 2, 3): tpl(f"rx_resp{_k}", _k)(resp(_k)); tpl(f"rx_both{_k}", _k)(both(_k)); tpl(f"rx_does{_k}", _k)(does(_k))
# Short texts about the same result: agree, condition, doubt.
SHORT = [("drinking water before a meal", "people eat less", "in adults over forty", "younger people"), ("working in a room with plants", "people make fewer mistakes", "when the task is dull", "interesting tasks"), ("learning a second language early", "children switch faster between tasks", "if they use both languages every day", "children who rarely use the second language"), ("listening to slow music", "shoppers stay longer in a store", "when the store is almost empty", "crowded stores"), ("taking notes by hand", "students understand a lecture better", "if they have time to rephrase what they hear", "students who copy every word"), ("walking after lunch", "office workers feel more awake", "when they walk outdoors", "walks inside the building"), ("explaining a problem to a friend", "students find their own mistakes", "if the friend asks questions", "friends who only listen"), ("painting a classroom blue", "pupils are calmer", "in rooms with large windows", "dark rooms"), ("playing chess", "children plan their work better", "if they play at least twice a week", "children who play now and then"), ("keeping a diary", "patients sleep better", "when they write about plans and not about worries", "patients who write about their worries"), ("sharing a meal", "teams work together better", "if everyone helps to cook", "meals that are simply delivered"), ("lowering the lights", "guests speak more quietly", "in small rooms", "large halls"), ("teaching younger pupils", "older students learn the material better", "if they prepare the lesson themselves", "students who read from a prepared text"), ("growing vegetables at school", "children eat more vegetables", "when they cook what they have grown", "schools where the harvest is sold"), ("reading aloud", "listeners remember a story longer", "if the reader changes their voice for each character", "stories read in a flat voice")]
@tpl("rx_cond", 2)
def _(R):
    a, e, c, no = R.choice(SHORT); n1, n2 = R.sample(NAMES, 2); k = R.choice([0, 1])
    t = f"**Text 1**\nAfter a study of several hundred people, {n1} reports that {a} has a clear effect: {e}. {n1.split()[-1]} recommends it to everyone.\n\n**Text 2**\n{n2} repeated the study with more groups and found the same effect, but only {c}. For {no}, there was no difference at all."
    if k == 0: return q(t + f"\n\nBased on the texts, what would {n2.split()[-1]} most likely say about {n1.split()[-1]}'s recommendation?", "It is too general, because the effect appears only under a certain condition.", ["It is correct for everyone, because both studies found the effect.", "It is useless, because the effect does not exist.", "It is dangerous, because the opposite effect was found."], f"{n2.split()[-1]} confirms the effect but limits it: “only {c}”. So the advice is right for some and not for everyone.")
    return q(t + "\n\nOn which point do the two researchers agree?", f"In some cases, {a} has the effect that {e}.", [f"In all cases, {a} has the effect that {e}.", f"The effect is strongest for {no}.", "The first study was carried out incorrectly."], f"Both found the effect. They differ on how far it reaches: the first speaks of everyone, the second says that it holds only {c}.")

# ---- 4.2 notes ----------------------------------------------------------------------------
# level | subject ; notes ; then goal | answer, four goals
NOTES = """
1 | the baobab
The baobab is a tree that grows in Africa, Madagascar and Australia. ; Its trunk can hold thousands of liters of water. ; The stored water helps it to live through dry seasons. ; Its fruit contains a lot of vitamin C. ; Its bark is used to make rope.
explain how the baobab survives dry seasons | The baobab lives through dry seasons thanks to thousands of liters of water stored in its trunk.
say where the baobab grows | The baobab can be found in Africa, Madagascar and Australia.
show that people use different parts of the baobab | People eat the baobab's fruit, which is rich in vitamin C, and make rope from its bark.
describe the baobab's value as food | The fruit of the baobab contains a lot of vitamin C.

1 | the first subway in Almer
Almer's subway opened in 1932. ; The first line had five stations. ; Today the system has 84 stations. ; Each station was decorated by a different artist. ; More than a million people use the subway every day.
show how much the subway has grown | Almer's subway had five stations at first and has 84 today.
emphasize what makes the stations unusual | Each station of Almer's subway was decorated by a different artist.
say how many people use the subway | Almer's subway carries more than a million people a day.
tell when the subway began to work | The subway of Almer opened in 1932.

1 | two kinds of elephants
African elephants have large ears shaped like a fan. ; Asian elephants have smaller, rounded ears. ; African elephants weigh up to six tons. ; Asian elephants weigh up to five tons. ; Both kinds live in family groups led by females.
emphasize a similarity between the two kinds | Both African and Asian elephants live in family groups led by females.
contrast the ears of the two kinds | African elephants have large, fan-shaped ears, while the ears of Asian elephants are smaller and rounder.
compare the weight of the two kinds | African elephants can weigh up to six tons, about a ton more than Asian elephants.
describe the appearance of the African elephant | The African elephant has large ears shaped like a fan and weighs up to six tons.

1 | the inventor Ada Quill
Ada Quill was born in 1871 in a fishing town. ; As a girl she repaired nets. ; In 1903 she invented a machine that ties knots. ; Her machine made nets ten times faster than a person could. ; She gave the patent to her town for free.
show that Quill was generous | Ada Quill gave the patent for her knot-tying machine to her town for free.
explain why the invention was important | Quill's machine of 1903 made nets ten times faster than a person could.
connect the invention with Quill's childhood | Ada Quill, who repaired nets as a girl, later invented a machine that ties knots.
say when and where Quill was born | Ada Quill was born in a fishing town in 1871.

1 | bamboo
Bamboo is a kind of grass. ; Some species grow almost a meter in a day. ; Bamboo can be cut without killing the plant. ; It is used for houses, paper and furniture. ; A bamboo forest takes up more carbon than many other forests.
correct the belief that bamboo is a tree | Although it can look like a tree, bamboo is a kind of grass.
stress how fast bamboo grows | Some species of bamboo grow almost a meter in a single day.
show that bamboo is useful to builders and manufacturers | Bamboo is used to make houses, paper and furniture.
argue that bamboo is good for the environment | A bamboo forest takes up a lot of carbon, and the plants survive when they are cut.

1 | the festival of kites in Sorel
The festival takes place every year in October. ; It began in 1958 with eleven kites. ; In 2023 more than two thousand kites were flown. ; The largest kite was as long as a bus. ; The winner receives a wooden bird.
show how the festival has grown | The festival began with eleven kites in 1958, and more than two thousand were flown in 2023.
tell readers when they can visit the festival | The festival of kites in Sorel takes place every October.
describe the prize | The winner of the festival in Sorel receives a wooden bird.
give readers an idea of the size of the largest kite | The largest kite at the festival was as long as a bus.

1 | the sea otter
Sea otters live along the coasts of the North Pacific. ; They have the thickest fur of any animal. ; They have no layer of fat under the skin. ; They eat sea urchins, which destroy kelp. ; They sleep holding one another's paws.
explain how sea otters keep warm | Sea otters have no layer of fat, but the thickest fur of any animal keeps them warm.
show that sea otters help kelp forests | By eating sea urchins, which destroy kelp, sea otters help kelp forests to survive.
mention an amusing habit of sea otters | Sea otters hold one another's paws while they sleep.
say where sea otters live | Sea otters are found along the coasts of the North Pacific.

1 | two bridges in Varn
The Old Bridge was built of stone in 1620. ; The New Bridge was built of steel in 1985. ; The Old Bridge is open only to people on foot. ; The New Bridge carries cars and trains. ; Both bridges cross the river Lenn.
contrast the materials of the two bridges | The Old Bridge is made of stone, whereas the New Bridge is made of steel.
name something that the bridges have in common | Both the Old Bridge and the New Bridge cross the river Lenn.
explain which bridge a driver should use | A driver should take the New Bridge, because the Old Bridge is open only to people on foot.
say how much older one bridge is than the other | The Old Bridge, built in 1620, is 365 years older than the New Bridge.

2 | the painter Leon Abara
Leon Abara (1921–1999) painted large pictures of city streets. ; He worked as a bus driver for thirty years. ; He painted from memory after his shifts. ; The painting Night Route shows a street seen through a wet windshield. ; Critics discovered his work only in 1988.
explain how Abara's job influenced his art | Abara, who drove a bus for thirty years, painted streets from memory, and in Night Route he shows one through a wet windshield.
emphasize how late Abara became known | Leon Abara, who was born in 1921, was not discovered by critics until 1988.
introduce the painting Night Route to readers who do not know Abara | Night Route, by the bus driver and painter Leon Abara, shows a street seen through a wet windshield.
describe how Abara worked | After his shifts as a bus driver, Abara painted city streets from memory.

2 | desert ants
Desert ants leave their nest to search for food. ; They cannot use smell, because the heat destroys scent trails. ; Researchers lengthened the legs of some ants with tiny stilts. ; These ants walked too far on the way home and missed the nest. ; The researchers concluded that the ants count their steps.
present the conclusion of the study | Researchers concluded that desert ants find their way home by counting their steps.
explain how the researchers tested the ants | The researchers put some ants on tiny stilts and saw that these ants walked too far and missed their nest.
explain why desert ants cannot follow scent trails | Desert ants cannot use smell to find the nest because the heat destroys scent trails.
state the result without interpreting it | Ants whose legs were lengthened with stilts walked too far on the way home and missed the nest.

2 | two novels about the sea
The Long Tide (1954) is told by a captain. ; Salt (1961) is told by a cook on the same ship. ; Both novels were written by Irena Voss. ; In The Long Tide the storm is a test of courage. ; In Salt the storm is a day without hot soup.
emphasize the difference in how the storm is presented | The storm is a test of courage in The Long Tide but only a day without hot soup in Salt.
emphasize what the two novels share | Irena Voss wrote both The Long Tide and Salt, which are set on the same ship.
identify the narrator of the later novel | Salt, published in 1961, is told by the ship's cook.
contrast the narrators of the novels | The Long Tide is told by a captain, whereas Salt is told by a cook on the same ship.

2 | concrete made by the Romans
Modern concrete in seawater begins to crumble within about fifty years. ; Roman harbors have stood in the sea for two thousand years. ; Roman builders mixed volcanic ash with lime. ; Seawater makes new crystals grow in this mixture. ; The crystals fill small cracks.
explain why Roman concrete lasts in seawater | In the Roman mixture of volcanic ash and lime, seawater makes crystals grow that fill small cracks.
contrast how long the two kinds of concrete last in the sea | Modern concrete crumbles in seawater within about fifty years, while Roman harbors have stood for two thousand.
name the ingredients used by the Romans | Roman builders mixed volcanic ash with lime.
describe what the crystals do | Crystals that grow in Roman concrete fill its small cracks.

2 | the language Silvo
Silvo is a whistled language used on the island of La Gomera. ; It turns the sounds of Spanish into whistles. ; A whistle can be heard up to five kilometers away. ; The island has deep valleys that are hard to cross. ; Since 1999 all schoolchildren on the island have learned it.
explain why Silvo is useful on La Gomera | Silvo can be heard up to five kilometers away, which helps people to talk across the island's deep valleys.
define Silvo for readers who have never heard of it | Silvo is a language of La Gomera that turns the sounds of Spanish into whistles.
show what is being done to keep Silvo alive | Since 1999 all schoolchildren on La Gomera have learned Silvo.
state how far Silvo can be heard | A message in Silvo can be heard up to five kilometers away.

2 | two studies of sleep
In a 2014 study, students slept six hours a night for two weeks. ; Their reaction time became as slow as after a full night without sleep. ; The students said that they did not feel tired. ; In a 2018 study, drivers slept five hours a night for one week. ; The drivers also said that they felt fine, but they made twice as many mistakes.
emphasize a similarity between the results of the two studies | In both studies people who slept too little performed worse, although they said that they did not feel tired.
emphasize a difference between the methods of the two studies | The 2014 study followed students who slept six hours for two weeks, while the 2018 study followed drivers who slept five hours for one week.
present the result of the later study | In the 2018 study, drivers who slept five hours a night made twice as many mistakes.
describe how strongly the students were affected | After two weeks of six-hour nights, the students reacted as slowly as people who had not slept for a full night.

2 | the chemist Rana Sadek
Rana Sadek studies old perfumes. ; In 2012 she found a sealed bottle in a shipwreck from 1864. ; She analyzed a drop of its contents. ; She identified orange, rose and amber. ; A company now sells a copy of the perfume.
explain how an old perfume came to be sold again | After Sadek analyzed a perfume found in a shipwreck from 1864, a company began to sell a copy of it.
describe the smell of the perfume | The perfume from the shipwreck contained orange, rose and amber.
introduce Sadek to an audience that does not know her | Rana Sadek is a chemist who studies old perfumes, including one found in a shipwreck from 1864.
say how the perfume was preserved | The perfume had been lying in a sealed bottle in a ship that sank in 1864.

3 | the map of Ana Belmonte
In 1573 Ana Belmonte drew a map of the coast of Ceral. ; She never traveled there. ; She questioned 214 sailors in the harbor of her town. ; The map has an average error of only eleven kilometers. ; An official map of 1580, made by an expedition, has an average error of thirty kilometers.
emphasize how remarkable the accuracy of Belmonte's map is | Although she never saw the coast, Belmonte drew a map whose average error was about a third of that of an official expedition's map.
explain Belmonte's method | To draw her map of a coast that she had never visited, Belmonte questioned 214 sailors in the harbor of her town.
contrast how the two maps were made | The map of 1580 was made by an expedition, whereas Belmonte's map of 1573 was based on conversations with sailors.
state the accuracy of Belmonte's map without a comparison | Belmonte's map of the coast of Ceral has an average error of eleven kilometers.

3 | two theories of the moon's origin
The capture theory says that the moon was formed elsewhere and caught by Earth's gravity. ; The impact theory says that the moon was formed from pieces after a large body hit Earth. ; Moon rocks were brought to Earth between 1969 and 1972. ; They contain the same kinds of oxygen as rocks on Earth. ; Bodies formed elsewhere in the solar system usually contain different kinds.
use evidence to argue against the capture theory | Moon rocks contain the same kinds of oxygen as rocks on Earth, which would be unexpected if the moon had been formed elsewhere.
explain the impact theory | According to the impact theory, the moon was formed from pieces left after a large body hit Earth.
contrast the two theories | The capture theory holds that the moon was formed elsewhere, while the impact theory holds that it was formed from pieces after a collision with Earth.
say how scientists obtained moon rocks | Rocks from the moon were brought to Earth between 1969 and 1972.

3 | the composer Hedda Strom
Hedda Strom wrote the opera The Mill in 1911. ; It was rejected by nine theaters. ; The letters of rejection praise the music and doubt that “a lady” wrote it. ; In 1934 it was performed under the name H. Strom. ; It ran for two hundred evenings.
suggest that prejudice delayed the success of the opera | Theaters that praised the music doubted that “a lady” had written it, and the opera succeeded only when it was performed under the name H. Strom.
show that the opera was popular once it was performed | When The Mill was finally performed in 1934, it ran for two hundred evenings.
state how long Strom waited for the first performance | Strom wrote The Mill in 1911, but it was not performed until 1934, twenty-three years later.
describe how theaters first reacted to the opera | Nine theaters rejected The Mill, though their letters praised its music.

3 | fungus in the forest
Trees in a forest are connected by threads of fungus. ; Researcher Ilan Peretz marked carbon in one birch. ; Two days later he found some of it in a fir nearby. ; The fir stood in deep shade. ; When the fir was not in shade, it received much less.
support the idea that trees with little light receive more from their neighbors | A fir in deep shade received marked carbon from a birch, and it received much less when it was not in shade.
describe the method of the study | Peretz marked carbon in one birch and looked for it in a fir nearby two days later.
explain how carbon can move from one tree to another | Trees in a forest are connected by threads of fungus, through which carbon can pass.
report the first finding only | Two days after marking carbon in a birch, Peretz found some of it in a fir nearby.

3 | the city of Ouro
Ouro was the capital of the province until 1897. ; Its streets are too steep for large vehicles. ; The government moved to a new, flat city. ; Ouro lost half of its people in ten years. ; Because nobody built anything new, its old center is complete, and today it attracts a million tourists a year.
show that a loss can turn into an advantage | Ouro lost its rank and half of its people, but because nothing new was built, its old center survived and now attracts a million tourists a year.
explain why the government left Ouro | The government left Ouro for a flat city because its streets are too steep for large vehicles.
describe the immediate effect of the move | In the ten years after the government moved, Ouro lost half of its people.
explain why Ouro's old center is so well preserved | Ouro's old center is complete because nobody built anything new after the government had left.

3 | two ways of teaching reading
In the sound method children learn to join letters and sounds. ; In the whole-word method they learn to recognize words by sight. ; In a trial with 600 children, the sound method led to better reading after one year. ; After four years the two groups read equally well. ; The children taught by sight borrowed more books from the library.
present a result that favors the whole-word method | Children who were taught to recognize whole words borrowed more books from the library.
present a result that favors the sound method | After one year, children who had learned to join letters and sounds read better.
show that the early difference did not last | The sound method led to better reading after one year, but after four years both groups read equally well.
explain the difference between the two methods | In the sound method children join letters and sounds, whereas in the whole-word method they recognize words by sight.

3 | the glass of Murell
Glassmakers in Murell produced a red glass that nobody could copy. ; The recipe was lost in 1810. ; In 1990 physicists found tiny particles of gold in the glass. ; The particles are fifty times smaller than the width of a hair's hundredth part. ; The color depends on the size of the particles.
explain what gives the glass its color | The red color of the glass from Murell comes from tiny particles of gold and depends on their size.
emphasize that modern science solved an old mystery | The recipe for Murell's red glass was lost in 1810, and only in 1990 did physicists discover that it contained tiny particles of gold.
state what was special about the glass in its time | Glassmakers in Murell produced a red glass that nobody could copy.
say when the knowledge disappeared | The recipe for the red glass of Murell was lost in 1810.

1 | the lighthouse of Norr
The lighthouse of Norr was built in 1848. ; It is 41 meters high. ; Its light can be seen from 35 kilometers away. ; The last keeper left in 1979. ; Today visitors can spend the night in the keeper's room.
say how far the light reaches | The light of the lighthouse of Norr can be seen from 35 kilometers away.
attract travelers who want an unusual place to sleep | In the lighthouse of Norr, visitors can spend the night in the keeper's room.
tell how old the building is | The lighthouse of Norr was built in 1848.
say until when people worked in the lighthouse | The last keeper left the lighthouse of Norr in 1979.

1 | the hummingbird
Hummingbirds are the smallest birds in the world. ; They can fly backward. ; Their heart beats more than a thousand times a minute in flight. ; They drink nectar from flowers. ; They carry pollen from one flower to the next.
explain how hummingbirds help plants | While they drink nectar, hummingbirds carry pollen from one flower to the next.
mention an unusual skill of hummingbirds | Hummingbirds are able to fly backward.
show how hard a hummingbird's body works in flight | In flight, the heart of a hummingbird beats more than a thousand times a minute.
compare the size of hummingbirds with that of other birds | Hummingbirds are smaller than any other birds in the world.

3 | the village school of Tarn
The school of Tarn had nine pupils in 2010 and was going to be closed. ; The teachers began to hold lessons in the forest. ; Families from the city heard of it and moved to Tarn. ; In 2020 the school had 64 pupils. ; The village shop has opened again.
show that the idea saved the school | The school of Tarn was going to be closed in 2010, when it had nine pupils; after lessons had moved to the forest, the number rose to 64 by 2020.
suggest that the whole village profited from the school's idea | Families moved to Tarn because of the school in the forest, and the village shop has opened again.
state how small the school once was | In 2010 the school of Tarn had only nine pupils.
describe what was new about the teaching | The teachers of Tarn began to hold lessons in the forest.

3 | sleep in dolphins
Dolphins must come to the surface to breathe. ; A dolphin that slept as deeply as a person would drown. ; In dolphins, one half of the brain sleeps while the other stays awake. ; The halves change places about every two hours. ; The eye opposite the sleeping half is closed.
explain how dolphins avoid drowning in their sleep | Because one half of its brain is always awake, a dolphin can come to the surface to breathe even while it sleeps.
explain the problem that dolphins have to solve | Dolphins must come to the surface to breathe, so a dolphin that slept as deeply as a person would drown.
tell how an observer can see which half of the brain is asleep | The closed eye of a dolphin shows that the opposite half of its brain is asleep.
say how often the two halves change places | The sleeping and the waking half of a dolphin's brain change places about every two hours.

3 | two measurements of Mount Arun
In 1852 surveyors measured Mount Arun from a distance of 160 kilometers. ; Their result was 6,214 meters. ; In 2019 a team carried a satellite receiver to the top. ; Their result was 6,221 meters. ; The mountain itself grows about two millimeters a year.
emphasize how accurate the early measurement was | Working from a distance of 160 kilometers, the surveyors of 1852 came within seven meters of the result of 2019.
contrast the methods of the two measurements | The surveyors of 1852 worked from a distance of 160 kilometers, whereas the team of 2019 carried a satellite receiver to the top.
argue that the growth of the mountain does not explain the difference | At about two millimeters a year, Mount Arun grew only some 33 centimeters between 1852 and 2019, far less than the seven meters between the two results.
give the most recent height of the mountain | According to the measurement of 2019, Mount Arun is 6,221 meters high.
"""
NT = []
for b in blocks(NOTES, 6):
    lv, s = b[0].split(" | "); g = [x.split(" | ") for x in b[2:]]; assert all(len(x) == 2 for x in g), s; NT.append((int(lv), s, parts(b[1], 5), g))
def note(level):
    cs = [c for c in NT if c[0] == level]
    def f(R):
        _, s, n, g = R.choice(cs); i = R.randrange(4); goal, r = g[i]
        return q("While researching a topic, a student has taken the following notes:\n\n" + "\n".join("- " + x for x in n) + f"\n\nThe student wants to {goal}. Which choice most effectively uses relevant information from the notes to accomplish this goal?", r, [x[1] for j, x in enumerate(g) if j != i], f"All four choices are true according to the notes. Only one does what the student wants: to {goal}. Read the goal first and check every choice against it.")
    return f
for _k in (1, 2, 3): tpl(f"rn_note{_k}", _k)(note(_k))
# Comparison of two towns, rivers, animals: facts change, the goal decides.
PAIR = [("lake", ["Lake Torno", "Lake Ivel", "Lake Sarn", "Lake Brume"], [("depth", "is {} meters deep", (40, 320)), ("age", "is about {},000 years old", (8, 90)), ("area", "covers {} square kilometers", (25, 480))], ["lies in the mountains", "freezes every winter", "is home to a rare kind of trout", "is fed by melting snow"]), ("bridge", ["the Arden Bridge", "the Lowen Bridge", "the Marsh Bridge", "the Quay Bridge"], [("length", "is {} meters long", (120, 900)), ("height", "is {} meters high", (18, 95)), ("traffic", "carries {},000 cars a day", (4, 70))], ["was designed by a team of students", "is lit at night", "is open to people on foot", "has won a prize for its design"]), ("museum", ["the Clock Museum", "the Map Museum", "the Salt Museum", "the Glass Museum"], [("number of objects", "has {}00 objects", (12, 90)), ("number of visitors", "has {},000 visitors a year", (15, 260)), ("age", "was founded {} years ago", (14, 130))], ["is free on Sundays", "stands beside the river", "has a workshop for children", "was once a private house"]), ("train", ["the Northern Star", "the Valley Express", "the Coast Line", "the Night Arrow"], [("speed", "travels at {} kilometers an hour", (90, 310)), ("number of seats", "has {} seats", (180, 720)), ("distance", "covers {} kilometers", (140, 980))], ["has a restaurant car", "leaves every morning", "runs on electricity", "crosses two borders"])]
CMP = {"depth": ("deeper", "less deep"), "age": ("older", "younger"), "area": ("larger", "smaller"), "length": ("longer", "shorter"), "height": ("higher", "lower"), "traffic": ("busier", "less busy"), "number of objects": ("richer in objects", "poorer in objects"), "number of visitors": ("more popular", "less popular"), "speed": ("faster", "slower"), "number of seats": ("larger", "smaller"), "distance": ("longer", "shorter")}
@tpl("rn_pair", 2)
def _(R):
    kind, names, facts, common = R.choice(PAIR); A, B = R.sample(names, 2); (f1, t1, r1), (f2, t2, r2) = R.sample(facts, 2); c = R.choice(common); a1, b1 = R.sample(range(*r1), 2); a2, b2 = R.sample(range(*r2), 2)
    n = [f"{cap(A)} {t1.format(a1)}.", f"{cap(A)} {t2.format(a2)}.", f"{cap(B)} {t1.format(b1)}.", f"{cap(B)} {t2.format(b2)}.", f"Each of them {c}."]
    ch = {"emphasize a similarity between the two": f"Both {A} and {B} {'are' if c.startswith('is ') else 'have' if c.startswith('has ') else 'were' if c.startswith('was ') else ''}".rstrip() + " " + (c.split(" ", 1)[1] if c.split()[0] in ("is", "has", "was") else {"lies": "lie", "freezes": "freeze", "stands": "stand", "leaves": "leave", "runs": "run", "crosses": "cross"}[c.split()[0]] + " " + c.split(" ", 1)[1]) + ".",
          f"compare the {f1} of the two": f"{cap(A)} {t1.format(a1)}, while {B} {t1.format(b1)}.", f"compare the {f2} of the two": f"{cap(A)} {t2.format(a2)}, while {B} {t2.format(b2)}.", f"describe {A} only": f"{cap(A)} {t1.format(a1)} and {t2.format(a2)}."}
    ch = {k: v.replace("were once a private house", "were once private houses") for k, v in ch.items()}; goal = R.choice(list(ch))
    return q("While researching a topic, a student has taken the following notes:\n\n" + "\n".join("- " + x for x in n) + f"\n\nThe student wants to {goal}. Which choice most effectively uses relevant information from the notes to accomplish this goal?", ch[goal], [v for k, v in ch.items() if k != goal], f"All four choices repeat facts from the notes. Only one does what the student wants: to {goal}.")

# ---- more kinds of questions made from the banks above -------------------------------------
def unquote(level):
    cs = [c for c in QU if c[0] == level]
    def f(R):
        c = R.choice(cs); w = R.sample([x for x in cs if x is not c and not (('sorrow' in x[2]) and ('sorrow' in c[2]))], 3); tail = lambda t: t.split(", ", 1)[1][:1].upper() + t.split(", ", 1)[1][1:]
        return q(f"A student is writing about a work of literature and quotes this line:\n\n{c[2]}\n\nWhich claim does the quotation support best?", tail(c[1]), [tail(x[1]) for x in w], "Say in your own words what the line shows about the person or the speaker. Only this claim says the same. The other claims need a different quotation.")
    return f
for _k in (1, 2, 3): tpl(f"rv_unquote{_k}", _k)(unquote(_k))
WHEN = [("swimming pool", "swam there"), ("library", "borrowed a book there"), ("post office", "sent a parcel there"), ("climbing hall", "trained there"), ("museum", "saw the new exhibition"), ("market hall", "bought cheese there"), ("ice rink", "skated there"), ("music school", "had a lesson there")]
WHO = ["Lena", "Timur", "Ivy", "Marco", "Aigul", "Jonas", "Sofia", "Kenji", "Dana", "Felix"]
@tpl("rv_hours", 1)
def _(R):
    pl, did = R.choice(WHEN); n = R.choice(WHO); a = R.randint(7, 9); b = R.randint(a + 2, 12); t = R.randint(a, b - 1); k = R.random() < .5
    d1, d2 = ("on weekdays", "on weekends"); early, late = (d1, d2) if k else (d2, d1)
    return q(f"The {pl} opens at {a} o'clock {early} and at {b} o'clock {late}. Nobody is let in before it opens. {n} was inside the {pl} at {t}:30 in the morning and {did}. This must therefore have happened ______\n\nWhich choice most logically completes the text?", f"{early}.".replace("on weekdays", "on a weekday").replace("on weekends", "on a weekend"), [f"{late}.".replace("on weekdays", "on a weekday").replace("on weekends", "on a weekend"), "in the afternoon.", "on a day when the building was closed."], f"At {t}:30 the {pl} is open only if it opened at {a}. That is the case {early}. {late.capitalize()} it is still closed at that time.")
@tpl("rv_lot", 2)
def _(R):
    a, e, c, no = R.choice(SHORT); n = R.choice(NAMES); k = R.choice([40, 60, 80, 120, 200]); up = R.random() < .5
    good = f"When {k} participants were divided into two groups by lot, the change appeared only in the group that was given this condition."
    bad = f"When {k} participants were divided into two groups by lot, the same change appeared in both groups, although only one of them was given this condition."
    return q(f"{n} claims that {a} has a direct effect: {e}." + f"\n\nWhich finding, if true, would most directly {'support' if up else 'weaken'} this claim?", good if up else bad, [bad if up else good, f"Most of the {k} participants said that they had enjoyed the study.", f"The {k} participants lived in several different towns."], "Two groups chosen by lot are alike in everything except the condition that is tested. " + ("If only one group changes, the condition is the likely cause." if up else "If both groups change in the same way, the condition cannot be the cause."))
@tpl("rx_more", 1)
def _(R):
    a, e, c, no = R.choice(SHORT); n1, n2 = R.sample(NAMES, 2); pl = R.choice(["in another country", "with twice as many people", "ten years later", "in a small town", "with people of all ages"]); k = R.random() < .5; s2 = n2.split()[-1]; s1 = n1.split()[-1]
    t = f"**Text 1**\n{n1} has studied the effect of {a}. The result is clear: {e}.\n\n**Text 2**\n{n2} repeated the study {pl}. The result was the same, and {s2} now gives the same advice as {s1}."
    if k: return q(t + "\n\nWhich choice best describes the relationship of Text 2 to Text 1?", "It gives further support for the finding in Text 1.", ["It questions the finding in Text 1.", "It limits the finding in Text 1 to a few cases.", "It offers another explanation for the finding in Text 1."], f"{s2} got the same result {pl}. A second study with the same result makes the first one stronger.")
    return q(t + f"\n\nBased on the texts, what would {s2} most likely say about the finding of {s1}?", "It is correct and has been confirmed.", ["It is correct only under a special condition.", "It is the result of an error.", "It cannot be tested again."], f"{s2} got the same result and gives the same advice, so the two agree completely.")
@tpl("rx_third", 3)
def _(R):
    a, b, e, c, x = R.choice(GROUPS); n1, n2 = R.sample(NAMES, 2); s1, s2 = n1.split()[-1], n2.split()[-1]; k = R.randint(0, 1)
    t = f"**Text 1**\n{n1} has compared two groups. {a} {e} than {b}. {s1} concludes that {x} is the cause.\n\n**Text 2**\n{n2} does not dispute the numbers but points out that {low(a)} also {c}. The comparison, {s2} adds, would have to be made between people or places that are alike in this respect."
    if k: return q(t + f"\n\nBased on the texts, how would {s2} most likely respond to the conclusion of {s1}?", f"By saying that another difference between the groups may explain the result", ["By saying that the numbers in the comparison are wrong", f"By saying that {x} has been proved to have no effect", "By saying that the two groups should not have been compared at all"], f"{s2} accepts the numbers. The objection is that the groups differ in a second way, and this second difference may be the real cause.")
    return q(t + "\n\nOn which point do the two authors agree?", f"{a} {e} than {b}.", [f"{x[0].upper() + x[1:]} is the only cause of the difference.", "The two groups are alike in every other respect.", "The numbers in the comparison cannot be trusted."], f"{s2} “does not dispute the numbers”, so both accept the difference itself. They disagree about its cause.")
