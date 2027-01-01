"""SAT Reading and Writing: words in context and transitions.

Every line is one question written by hand. People and studies in the texts are invented.
Words: word = meaning | text with _ | wrong choices | the clue in the text
"""
from .core import tpl, mc

WORDS = {1: """
abundant = present in large amounts | Water is so _ in this valley that farmers never need to irrigate: streams run down from the hills all year, and rain falls every week. | expensive, distant, harmful | farmers never need to irrigate
fragile = easily broken | The glass bowls in the collection are extremely _. Museum staff move them only in padded boxes and never stack one on top of another. | popular, ordinary, useful | only in padded boxes
reluctant = not willing | At first, villagers were _ to use the new bridge. Many kept crossing by boat for months, because they did not trust a structure without visible supports. | eager, able, grateful | did not trust
vanished = disappeared | By 1950 the small crabs had completely _ from the bay. Divers searched every rock along the shore and did not find a single one. | escaped, multiplied, benefited | did not find a single one
temporary = lasting a short time | The market hall was meant to be a _ building. It was put up for one summer fair and was supposed to be taken down in autumn, yet it is still in use. | luxurious, permanent, dangerous | for one summer fair
essential = absolutely necessary | Sunlight is _ for these algae. When researchers kept a sample in the dark, every cell in it died within four days. | harmful, optional, similar | every cell in it died
precise = exact | Older clocks lost several minutes a week. The new design was far more _: after a month at sea it was wrong by only two seconds. | decorative, portable, fragile | wrong by only two seconds
enormous = very large | The telescope's mirror is _. It is as wide as a tennis court is long, and it took eleven trucks to carry its parts up the mountain. | ancient, invisible, simple | as wide as a tennis court is long
hostile = unfriendly, hard to live in | Few plants can survive in such a _ environment. Temperatures fall below minus forty degrees, and the wind removes what little soil there is. | crowded, familiar, generous | Few plants can survive
expand = become larger | The library plans to _ its collection of maps. Over the next two years it will buy about three hundred new ones. | sell, repair, hide | buy about three hundred new ones
rarely = not often | The night parrot is _ seen by people. In the last twenty years it has been photographed only a handful of times. | commonly, loudly, safely | only a handful of times
accurate = correct | The old map turned out to be surprisingly _. When scientists compared it with satellite images, almost every river was in the right place. | colorful, incomplete, valuable | almost every river was in the right place
gradual = slow, step by step | The change in the color of the lake was _. No one noticed it from day to day, but photographs taken over ten years show the water turning from blue to green. | sudden, secret, artificial | No one noticed it from day to day
conceal = hide | The moth uses its gray wings to _ itself. Against the bark of an oak it is almost impossible to see, even from a few centimeters away. | feed, warm, reveal | almost impossible to see
identical = exactly the same | The two violins look _, and even experts cannot tell them apart by eye. Only their sound shows which one is the copy. | expensive, damaged, unfinished | cannot tell them apart
beneficial = helpful | Worms are _ to gardens. They loosen the soil, let air reach the roots, and turn dead leaves into food for plants. | harmful, unknown, equal | food for plants
artificial = made by people | The reef off the coast is _. Engineers built it from old ships and concrete blocks in order to give fish a place to live. | natural, endangered, shallow | Engineers built it
cautious = careful | The captain was known for being _. He checked the weather three times before each trip and turned back at the first sign of a storm. | careless, ambitious, talkative | checked the weather three times
scarce = hard to find, not enough | Wood was _ on the treeless island, so its first settlers built their houses of stone and burned dried grass for heat. | sacred, heavy, plentiful | treeless island
observe = watch carefully | To _ the foxes without disturbing them, the students sat in a small hut and looked through a narrow window for six hours each night. | feed, capture, train | looked through a narrow window
decline = become smaller | The number of visitors to the cave continued to _. It was 9,000 in 2010, 6,000 in 2015 and only 2,500 in 2020. | grow, vary, recover | only 2,500 in 2020
diverse = of many different kinds | The choir is remarkably _: its forty members come from nineteen countries and range in age from twelve to eighty. | quiet, small, traditional | from nineteen countries
frequent = happening often | Earthquakes are _ in this region. Instruments record about thirty of them in an average week, although most are too weak to feel. | impossible, silent, unusual | about thirty of them in an average week
transparent = clear, can be seen through | The skin of the glass frog's belly is almost _. A person can see the frog's heart beating without any special equipment. | poisonous, colorful, rough | can see the frog's heart beating
simplify = make easier | The engineers wanted to _ the controls. They replaced twelve buttons with a single lever that anyone could learn to use in a minute. | decorate, strengthen, conceal | replaced twelve buttons with a single lever
ancient = very old | The path is _: people were already walking along it four thousand years ago, when the first houses in the valley were built. | narrow, private, artificial | four thousand years ago
durable = lasting a long time | Bags made of this cloth are unusually _. One that was given to a mail carrier in 1988 is still used every day. | lightweight, fashionable, costly | still used every day
predict = say what will happen | The model can _ a flood two days before it happens, which gives people enough time to leave their homes. | prevent, cause, measure | two days before it happens
isolated = far from others | The village is so _ that letters arrive only twice a month, by boat, and the nearest doctor is a day's journey away. | wealthy, noisy, famous | the nearest doctor is a day's journey away
vast = extremely large | The desert is _. A traveler who walks thirty kilometers a day would need more than four months to cross it. | beautiful, empty, ancient | more than four months to cross it
supplement = add to | Many fishers in the town _ their income by renting rooms to tourists in summer, because fishing alone does not pay enough. | waste, hide, replace | fishing alone does not pay enough
reveal = show something hidden | When the painting was cleaned, experts removed a layer of dark varnish to _ a small boat that no one had seen for two centuries. | copy, protect, invent | no one had seen for two centuries
adapt = change to fit new conditions | City pigeons had to _ to life among buildings. They began to nest on window ledges in place of the sea cliffs that their ancestors used. | object, belong, return | in place of the sea cliffs
obvious = easy to see | The cause of the leak was _. Water was pouring from a hole as wide as a hand, right in the middle of the pipe. | mysterious, minor, distant | as wide as a hand
restore = bring back to an earlier state | A team of carpenters worked for three years to _ the old theater. Today it looks just as it did on its opening night in 1911. | demolish, rename, imitate | just as it did on its opening night
inexpensive = cheap | The filter is _. It is made of sand, charcoal and a plastic bottle, and a family can build one for less than the price of a sandwich. | attractive, complicated, modern | less than the price of a sandwich
generous = giving a lot | The baker was _ with his time: although he opened at five each morning, he taught free evening classes to anyone who asked. | strict, careless, impatient | free evening classes to anyone who asked
brief = short | Her career as a pilot was _. She received her license in March and stopped flying for good in October of the same year. | dangerous, successful, secret | in October of the same year
merge = join into one | In 1972 the two small schools decided to _. Since then they have shared one building, one director and one name. | compete, close, argue | one building, one director and one name
confirm = show that something is true | A second experiment seemed to _ the first result: once again, the plants that heard music grew no faster than the others. | contradict, hide, delay | once again
widespread = found in many places | The custom is _. Travelers have described it in villages from the northern coast to the southern border, more than a thousand kilometers apart. | forgotten, expensive, local | from the northern coast to the southern border
accelerate = make faster | Warm weather seems to _ the growth of the vines. In the hot summer of 2018 they reached the roof in five weeks and not in the usual nine. | prevent, slow, hide | in five weeks and not in the usual nine
collaborate = work together | The chemist and the painter decided to _. He prepared the colors, she tested them on canvas, and both names appear on the patent. | compete, separate, hesitate | both names appear on the patent
distinctive = easy to recognize | The bird has a _ call. Even a beginner who has heard it once can pick it out among dozens of other voices in the forest. | silent, common, pleasant | can pick it out among dozens of other voices
minimize = make as small as possible | To _ the weight of the backpack, the climber cut the handle off her toothbrush and took only two pages of the map. | increase, guess, balance | cut the handle off her toothbrush
elaborate = detailed and complicated | The wedding cake was _: it had nine levels, four hundred sugar flowers and a working fountain on the top. | plain, tasteless, tiny | nine levels, four hundred sugar flowers and a working fountain
neglect = fail to take care of | When owners _ a wooden boat, it does not last. Without fresh paint and dry storage, the boards begin to rot within two winters. | admire, rebuild, borrow | Without fresh paint and dry storage
exceed = be more than | This year's rainfall is likely to _ last year's. By August the station had already measured more water than in the whole of the previous twelve months. | match, explain, delay | had already measured more water
vivid = bright and clear | His memories of the flood are still _. Seventy years later he can describe the color of each neighbor's boat. | vague, false, private | can describe the color of each neighbor's boat
initial = first | The _ design had three wheels. Only after several riders fell did the inventor add a fourth. | final, perfect, secret | Only after several riders fell did the inventor add a fourth
compensate = make up for a loss | Blind cave fish _ for their lack of sight with a strong sense of touch: they feel the smallest movement of the water around them. | search, prepare, apologize | with a strong sense of touch
scattered = spread over a large area | Pieces of the meteorite were _ over the desert. Some lay forty kilometers from the others. | stacked, polished, worshiped | Some lay forty kilometers from the others
equivalent = equal in value | One cup of dried beans is roughly _ to three cups of cooked ones, so a recipe can use either if the amounts are changed. | opposed, superior, harmful | a recipe can use either
inspect = look at closely | Divers _ the bridge's supports twice a year. They swim around every pillar, searching for cracks. | paint, widen, replace | searching for cracks
dominant = strongest, most common | Birch is the _ tree in this forest. Of every hundred trees, eighty-six are birches. | rarest, tallest, youngest | Of every hundred trees, eighty-six are birches
postpone = move to a later time | Heavy fog forced the organizers to _ the race. It was held on the following Sunday, in bright sunshine. | begin, shorten, celebrate | It was held on the following Sunday
urgent = needing immediate attention | The message was _. It asked the doctor to come within the hour and had been underlined three times in red. | cheerful, secret, ordinary | within the hour
imitate = copy the behavior of | Young ravens _ the sounds around them. One bird near a railway learned to whistle exactly like a conductor. | ignore, fear, collect | exactly like a conductor
spacious = having a lot of room | The cabin looks small from outside, but it is surprisingly _: eleven people once slept there, and nobody's feet touched the wall. | dark, noisy, cramped | eleven people once slept there
flourish = grow well | Ferns _ in the damp shade of the gorge. Some of them are taller than a person and have covered even the handrails. | wither, struggle, hide | have covered even the handrails
""", 2: """
ambiguous = having more than one possible meaning | The last line of the poem is deliberately _. Some readers think that the sailor comes home, while others are sure that he drowns, and the text supports both views. | humorous, straightforward, irrelevant | the text supports both views
mitigate = make less severe | Planting trees along the road helped to _ the noise. Residents still heard the traffic, but it no longer kept them awake at night. | measure, ignore, intensify | no longer kept them awake
skeptical = doubting | Most geologists were _ of the claim when it was first published. They pointed out that it rested on a single rock sample and asked for more evidence. | supportive, unaware, envious | asked for more evidence
resilient = able to recover quickly | The grass is remarkably _. Within two weeks of a fire that leaves the field black, new green shoots cover it again. | decorative, flammable, scarce | Within two weeks of a fire
inevitable = certain to happen | With rivers on three sides and no sea wall, some flooding of the town was _. The planners therefore did not try to stop the water but built houses on tall posts. | preventable, desirable, illegal | did not try to stop the water
novel = new and original | The architect's solution was _. No one before her had cooled a building by copying the tunnels of a termite nest. | costly, familiar, temporary | No one before her
substantiate = support with evidence | The explorer claimed to have reached the island first, but he could not _ his claim. His diary had no dates, and none of his crew agreed with him. | remember, withdraw, repeat | His diary had no dates
meticulous = very careful about details | Her notes on the eclipse are _. She wrote down the temperature, the wind and the behavior of nearby birds every thirty seconds. | poetic, hasty, brief | every thirty seconds
obsolete = no longer used because something newer exists | Once every ship carried a satellite receiver, the coast's chain of signal lamps became _. Within ten years all but one had been switched off. | profitable, essential, brighter | all but one had been switched off
compelling = convincing | The evidence for an early settlement is _. Archaeologists found tools, hearths and seeds in the same layer, and three separate methods gave the same date. | weak, secret, puzzling | three separate methods gave the same date
deter = discourage | Farmers hang old CDs in their cherry trees to _ birds. The flashes of light make the animals uneasy, and most of them fly on. | feed, attract, count | most of them fly on
inherent = existing as a natural part of something | Some risk is _ in mountain climbing. Good equipment can make the sport safer, but nothing can remove the danger completely. | rare, forbidden, unnecessary | nothing can remove the danger completely
plausible = seeming reasonable or likely | The theory that the statue was moved on wooden rollers is _. Trees were common on the island at the time, and a test with modern volunteers worked well. | absurd, outdated, fashionable | a test with modern volunteers worked well
diminish = become smaller | The effect of the medicine seems to _ with time. Patients slept two hours longer in the first week but only twenty minutes longer in the sixth. | strengthen, repeat, spread | only twenty minutes longer in the sixth
advocate = publicly support | For thirty years the writer used her newspaper column to _ free public libraries. Hardly a month passed without an article that praised them. | criticize, describe, avoid | praised them
comprehensive = complete, covering everything | The guide is the most _ one available: it describes every one of the region's 412 species of butterfly, including those seen only once. | expensive, selective, entertaining | every one of the region's 412 species
intricate = having many small, complex parts | The lace is so _ that a single collar took a skilled worker four months. Under a lens, one can count more than two thousand tiny knots. | plain, colorful, heavy | two thousand tiny knots
prevalent = common | Myopia is now _ among the city's teenagers. Eight out of ten of them need glasses, compared with two out of ten in the 1970s. | curable, hidden, rare | Eight out of ten of them need glasses
undermine = weaken | The new measurements _ the theory. It predicts that the star should grow brighter, but the star has been fading for the last six years. | confirm, explain, simplify | but the star has been fading
arbitrary = not based on a reason | The choice of a 30-day limit was _. The officials who set it later admitted that they had simply picked a round number. | careful, secret, necessary | simply picked a round number
exacerbate = make worse | Straightening the river was supposed to reduce flooding, but it may _ the problem. Water now races downstream faster and reaches the town all at once. | solve, postpone, describe | reaches the town all at once
discern = notice with difficulty | In the foggy photograph it is hard to _ the outline of the ship. Only after the contrast was raised did historians see its two masts. | draw, forget, admire | Only after the contrast was raised
versatile = having many uses | Bamboo is a _ material. In one village alone it is used for houses, water pipes, paper, musical instruments and soup. | fragile, costly, traditional | houses, water pipes, paper, musical instruments and soup
tentative = not certain or final | The team's conclusion is still _. They studied only nine whales, and they say openly that a larger sample could change the picture. | final, unpopular, surprising | a larger sample could change the picture
coincide = happen at the same time | The birds' arrival seems to _ with the opening of the first almond flowers. In all eight years of the study the two events fell in the same week. | interfere, compete, disagree | fell in the same week
foster = help to develop | The school garden was created to _ cooperation. Each bed is given to a group of five students, who have to plan, plant and harvest it together. | replace, punish, prevent | plan, plant and harvest it together
conventional = usual, traditional | The bakery does not use _ ovens. In place of gas or electricity, it heats its bread with mirrors that collect sunlight. | efficient, broken, modern | In place of gas or electricity
redundant = not needed because it repeats something | The editor cut the second paragraph because it was _. Everything in it had already been said, in almost the same words, in the first. | controversial, essential, unclear | had already been said
elusive = hard to find or catch | The snow leopard is so _ that one biologist worked in its territory for eleven years before she saw it for the first time. | aggressive, sociable, slow | for eleven years before she saw it
catalyst = something that causes a change | The strike at the harbor was the _ for reform. Within a month of it, parliament began to discuss the first law on working hours. | obstacle, substitute, excuse | Within a month of it
attribute = say that something is caused by | Doctors _ the fall in infections to cleaner water. In districts where the old wells stayed in use, the number of cases did not change. | compare, limit, add | In districts where the old wells stayed in use
depict = show in a picture or words | The paintings on the cave wall _ a hunt. One can recognize six running deer and a line of people with raised spears. | prevent, celebrate, replace | One can recognize six running deer
negligible = too small to matter | The difference between the two fuels was _. Cars that used the new one went only forty meters farther on a full tank. | dramatic, disappointing, permanent | only forty meters farther on a full tank
profound = very great, deep | The invention of cheap paper had a _ effect on the town. Within a generation it had its first newspaper, its first school and its first bookshop. | slight, harmful, brief | its first newspaper, its first school and its first bookshop
retain = keep | Clay soils _ water much longer than sandy ones. A week after the same rain, the clay was still damp while the sand was completely dry. | lose, clean, attract | the clay was still damp
unprecedented = never having happened before | The size of the harvest was _. In the 140 years for which there are records, no other year had produced even half as much. | predictable, disappointing, typical | no other year had produced even half as much
viable = able to work or succeed | For years, wind power on the island was not economically _. Then the price of turbines fell by half, and the first wind farm made a profit within two years. | interesting, natural, risky | made a profit
emulate = copy because one admires | Young weavers tried to _ her style. They used the same five colors, the same broad stripes and even her habit of leaving one corner unfinished. | reject, hide, sell | They used the same five colors
constrain = limit | The size of the stage seemed to _ the director's plans. She had imagined a cast of forty, but no more than nine actors could stand on it at once. | inspire, reflect, support | no more than nine actors could stand on it at once
convey = communicate | With only a few lines the artist was able to _ the exhaustion of the runners: their shoulders droop and their feet barely leave the ground. | cure, exaggerate, conceal | their shoulders droop
succinct = short and clear | The instructions are admirably _. They explain how to build the shelter in eleven words and one drawing. | confusing, lengthy, polite | in eleven words and one drawing
impartial = not taking sides | To keep the contest _, the judges hear the musicians from behind a curtain and do not know their names. | exciting, local, profitable | do not know their names
dissuade = convince someone not to do something | Friends tried to _ her from sailing alone. They described the storms, the cold and the boredom, but she left the next morning. | prevent, warn, remind | but she left the next morning
fluctuate = go up and down | Prices at the fish market _ from hour to hour. Mackerel that costs four dollars at dawn may cost two at nine and five at noon. | vanish, rise, stabilize | four dollars at dawn may cost two at nine and five at noon
preserve = keep in its original state | The dry, salty air of the cave helped to _ the sandals. After nine thousand years, even the knots in their strings are intact. | ruin, imitate, color | even the knots in their strings are intact
adversary = opponent | In the debate club he was her most dangerous _. He found the weak point of every argument she made. | relative, admirer, student | He found the weak point of every argument she made
spontaneous = not planned | The applause in the middle of the scene was _. Nobody had asked for it, and the actors themselves were so surprised that they stopped speaking. | polite, scheduled, faint | Nobody had asked for it
complement = go well with and complete | The two plants _ each other in a field. Beans add nitrogen to the soil, and corn gives the beans a stalk to climb. | resemble, damage, outlive | corn gives the beans a stalk to climb
rigorous = very strict and careful | The training of the guide dogs is _. Each animal passes forty tests over two years, and seven in ten do not finish the program. | casual, pleasant, brief | seven in ten do not finish the program
allude = refer to indirectly | The poet does not name the war but seems to _ to it: the fields are “planted with iron”, and “no one's son comes in to supper”. | belong, adapt, object | does not name the war
dormant = not active now | The volcano has been _ for eight centuries. Sheep graze in its crater, and a small lake has formed there. | violent, invisible, unstable | Sheep graze in its crater
encompass = include | The term “folk music” is broad enough to _ lullabies, work songs, wedding dances and prayers for rain. | forbid, replace, translate | broad enough
squander = waste | The heir managed to _ the family's fortune in six years. He bought racehorses that never won and a castle that he never visited. | invest, inherit, conceal | racehorses that never won and a castle that he never visited
peripheral = not central, on the edge | Dates and battles are _ to her book. What interests her is how ordinary families cooked, slept and quarreled during the war. | crucial, familiar, harmful | What interests her is how ordinary families cooked, slept and quarreled
tangible = real, able to be touched or seen | The program brought _ results. Within a year the village had a well, a paved road and a bus stop. | imaginary, delayed, secret | a well, a paved road and a bus stop
convoluted = too complicated to follow | The plot is so _ that the theater hands out a family tree and a list of dates with every ticket. | predictable, moving, original | hands out a family tree and a list of dates
innovative = new and original | The design of the stove was truly _. No earlier stove had used its own smoke to heat the water. | traditional, clumsy, popular | No earlier stove had used its own smoke
alleviate = make less painful | Cold tea leaves can _ the itching of insect bites. In one test, the discomfort was gone within ten minutes. | cause, prolong, disguise | the discomfort was gone within ten minutes
oblivious = not noticing | The chess players were _ to the storm. The window had blown open and rain was falling on the board before either of them looked up. | accustomed, opposed, grateful | before either of them looked up
relinquish = give up | The old captain was asked to _ the command of his ship. He handed over the keys, the log and his hat, and walked down the gangway without turning around. | accept, share, postpone | handed over the keys
""", 3: """
ephemeral = lasting a very short time | Ice sculptures are by nature _. The artist photographs each one at once, since by noon nothing is left of it but a puddle. | monumental, derivative, lucrative | by noon nothing is left of it
ubiquitous = found everywhere | Plastic has become _ in the ocean. Samples taken at the poles, in the deepest trench and on empty beaches all contained pieces of it. | buoyant, obsolete, negligible | at the poles, in the deepest trench and on empty beaches
pragmatic = practical, not led by theory | The mayor took a _ approach to the housing shortage. She did not debate which political theory was right but asked which plan could be finished before winter. | idealistic, secretive, ceremonial | asked which plan could be finished before winter
corroborate = support with further evidence | Tree rings _ the account in the monastery's chronicle. The monks wrote of a great drought in 1540, and the rings for that year are extremely thin. | contradict, translate, predate | the rings for that year are extremely thin
anomalous = different from what is expected | One reading was clearly _. While the other forty-nine lay between 12 and 14 degrees, this one showed 61, so the team checked the sensor. | redundant, representative, preliminary | While the other forty-nine lay between 12 and 14
disparate = very different from each other | The composer draws on strikingly _ sources. In one short piece, a church hymn, a ringtone and the call of a street seller follow one another. | sacred, comparable, obscure | a church hymn, a ringtone and the call of a street seller
tenuous = weak, slight | The link between the two events is _ at best. It rests on one letter, written sixty years later by someone who was not present. | causal, celebrated, indisputable | written sixty years later by someone who was not present
exemplify = be a typical example of | The station seems to _ the style of its decade. Its curved walls, round windows and bright tiles can be found in almost every public building of those years. | precede, criticize, abandon | can be found in almost every public building
preclude = make impossible | The thickness of the ice did not _ life beneath it. On the contrary, cameras lowered through a borehole filmed shrimp, worms and sponges. | sustain, imitate, reveal | On the contrary
nuanced = showing small differences of meaning | Critics praised the biography for its _ portrait of the general. It presents him neither as a hero nor as a villain but shows how each of his choices had both motives. | flattering, hostile, superficial | neither as a hero nor as a villain
impede = slow down or block | Thick smoke continued to _ the rescue. Crews could see no farther than their own hands and needed an hour to cover two hundred meters. | inspire, document, hasten | needed an hour to cover two hundred meters
idiosyncratic = unusual and personal | The poet's punctuation is _. He puts two commas where others put one and starts each stanza with a dash, a habit found in no other writer of his time. | conventional, careless, anonymous | found in no other writer of his time
conjecture = a guess without proof | For now, the idea that the two languages are related remains a _. Linguists find it attractive, but nobody has yet shown regular matches between their sounds. | consensus, remedy, discovery | nobody has yet shown
scrutinize = examine very closely | Before the sale, experts were asked to _ the signature. They spent three days on it, using a microscope and samples of ink from the period. | forge, erase, celebrate | using a microscope
bolster = strengthen | The discovery of a second nest would _ the claim that the dinosaurs lived in groups. A single nest could be an accident, but two side by side are harder to explain away. | trivialize, complicate, retract | two side by side are harder to explain away
indifferent = not interested | The sea otters appeared _ to the boats. They went on eating and did not even turn their heads as the engines passed within a few meters. | vulnerable, hostile, attracted | did not even turn their heads
superficial = only on the surface | The similarity between the two insects is purely _. They share a color and a shape, but their skeletons, their eggs and their genes have little in common. | structural, deliberate, hereditary | their skeletons, their eggs and their genes have little in common
precarious = not safe or stable | The theater's finances were _. A single week of poor ticket sales would have been enough to close it. | transparent, orderly, enviable | would have been enough to close it
circumvent = find a way around | To _ the ban on printing, the group copied its magazine by hand. The law said nothing about pens and paper. | enforce, announce, tighten | The law said nothing about pens and paper
paradoxical = seeming to contradict itself | The result seems _. Adding a new road made the average journey longer, because it drew more drivers into the same few crossings. | trivial, predictable, fortunate | Adding a new road made the average journey longer
denounce = criticize publicly and strongly | In speech after speech the lawyer continued to _ the trade in wild birds. She called it “a theft from our grandchildren” and demanded that it be banned. | regulate, document, excuse | “a theft from our grandchildren”
proliferate = increase quickly in number | After the lake was closed to fishing, perch began to _. A net that caught ten of them in spring brought up nearly nine hundred the following year. | migrate, deteriorate, hibernate | nearly nine hundred the following year
candid = honest and direct | The chef's memoir is unusually _. She describes her two bankruptcies, names her mistakes one by one and makes no excuses. | evasive, scholarly, nostalgic | makes no excuses
innocuous = harmless | The mushroom looks dangerous but is _. People in the region have eaten it for centuries, and laboratory tests found no toxins. | potent, bitter, perishable | found no toxins
synthesize = combine into one whole | The book manages to _ three fields that rarely meet. Its final chapter joins results from medicine, music and mathematics into a single account of rhythm. | separate, popularize, evaluate | into a single account
subtle = not obvious, hard to notice | The difference between the two dialects is _. Most visitors do not hear it at all, and even native speakers often need a full sentence to be sure. | offensive, striking, recent | Most visitors do not hear it at all
spurious = false, though it seems real | The connection turned out to be _. Ice cream does not cause sunburn: both simply become more common when the sun shines. | robust, desirable, ancient | both simply become more common when the sun shines
exhaustive = complete, leaving nothing out | The search was _. Volunteers checked every cupboard, lifted each floorboard and even emptied the piano before they gave up. | reluctant, cursory, accidental | every cupboard
contentious = causing argument | The plan to close the main street to cars proved _. Two public meetings ended in shouting, and the council received four thousand letters for and against it. | popular, inexpensive, symbolic | ended in shouting
inadvertently = without meaning to | The gardener _ saved the species. He had planted the seeds as decoration, and only forty years later did a botanist realize that they grew nowhere else. | deliberately, repeatedly, proudly | as decoration
reconcile = make two different things agree | Historians have struggled to _ the two accounts. One says that the city was empty when the army arrived; the other describes three days of fighting in its streets. | publish, preserve, duplicate | the other describes three days of fighting
austere = plain, without decoration | The chapel is strikingly _. It has white walls, one window and a wooden bench, and its builders refused every offer of paintings or gold. | ornate, spacious, ruined | refused every offer of paintings or gold
provisional = for now, to be changed later | The dictionary's spelling rules were declared _. The editors would use them for five years and then rewrite them on the basis of letters from readers. | universal, obligatory, secret | then rewrite them
attenuate = make weaker | Thick walls of packed earth _ the sound of the highway. Inside the house it is no louder than a whisper. | transmit, analyze, amplify | no louder than a whisper
salient = most noticeable or important | The most _ feature of the report is its silence about cost. Every reviewer noticed at once that no figure is given anywhere in its ninety pages. | trivial, reassuring, technical | Every reviewer noticed at once
engender = cause, give rise to | The mayor's habit of answering every letter in person helped to _ trust. By the end of his term, nine out of ten residents said that they believed what he told them. | exploit, erode, demand | nine out of ten residents said that they believed
insular = not interested in outside ideas | The academy had become _. For decades it hired only its own graduates, read only its own journal and ignored what was done abroad. | prestigious, innovative, solvent | ignored what was done abroad
mundane = ordinary | The photographer finds beauty in _ subjects: a dripping tap, a bus ticket, a row of socks drying on a balcony. | exotic, tragic, historic | a dripping tap, a bus ticket, a row of socks
vindicate = prove right after doubt | Later discoveries would _ the young astronomer. Colleagues had laughed at her prediction of a ninth moon, and in 1989 a space probe photographed it exactly where she had said. | embarrass, distract, imitate | exactly where she had said
equivocal = unclear, open to more than one reading | The minister's answer was _. Supporters heard a promise in it, opponents heard a refusal, and reporters asked him to repeat it. | resounding, eloquent, punctual | Supporters heard a promise in it, opponents heard a refusal
supplant = take the place of | It took barely ten years for the steamboat to _ the sailing ship on the river. By 1860 only one sail could still be seen there, and it belonged to a painter. | precede, inspire, escort | only one sail could still be seen
delineate = show the exact borders of | The treaty failed to _ the frontier. It mentioned “the hills” without saying which ones, and both states soon built forts on the same ridge. | abolish, cross, defend | without saying which ones
ostensibly = as it seems or is claimed | The society met _ to discuss gardening. Its minutes, however, hardly mention plants and are full of plans to remove the governor. | reluctantly, annually, openly | hardly mention plants
enigmatic = mysterious | The statue's purpose remains _. It has no inscription, stands far from any road and looks like nothing else made in that period. | sacred, practical, evident | It has no inscription
dispel = make a belief or feeling disappear | The exhibition aims to _ the myth that the early settlers lived in poverty. Its rooms are filled with their silk, their silver and their imported glass. | popularize, illustrate, exploit | filled with their silk, their silver and their imported glass
surreptitiously = secretly | The clerk copied the documents _. He worked only at lunch, when the office was empty, and carried the pages out inside his umbrella. | proudly, hastily, legibly | carried the pages out inside his umbrella
innate = present from birth | The fear of heights seems to be _ in goats. Kids that are one day old and have never fallen refuse to step onto a sheet of glass above a drop. | learned, useful, temporary | one day old and have never fallen
perfunctory = done quickly and without care | The inspection was _. The official glanced at the front door, signed the form and was back in his car within two minutes. | thorough, unexpected, fruitful | within two minutes
ameliorate = make better | The new windows did much to _ conditions in the workshop. Accidents fell by half, and workers stopped complaining of headaches. | worsen, record, simulate | Accidents fell by half
discrete = separate | What looks like a continuous line of light is in fact made of _ points. Under magnification, hundreds of tiny lamps can be counted one by one. | endless, blurred, faint | can be counted one by one
prolific = producing a great deal | The composer was astonishingly _: in a life of thirty-five years he wrote more than six hundred works. | reclusive, influential, forgetful | more than six hundred works
unassuming = modest | For a Nobel laureate, she is remarkably _. She answers her own phone, introduces herself as “a teacher” and never mentions the prize. | arrogant, productive, absent-minded | never mentions the prize
ascribe = attribute | Scholars long tended to _ the symphony to a famous master. In 2003 a receipt was found that names his little-known sister as its author. | dedicate, compare, sell | names his little-known sister as its author
impervious = not affected by | The beetle's shell is _ to enormous pressure. A car can drive over the insect without leaving a mark. | attracted, accustomed, sensitive | without leaving a mark
dichotomy = a division into two opposite parts | The essay rejects the _ between reason and feeling. Every important decision, its author argues, involves both at once. | alliance, resemblance, harmony | involves both at once
capricious = changing suddenly and without reason | The river is _: it may be calm enough for a raft in the morning and sweep away a bridge the same afternoon, with no rain in between. | sluggish, predictable, shallow | with no rain in between
exonerate = free from blame | The discovery of the receipt was enough to _ the clerk. It proved that the money had been handed to the director on the very day on which it was said to have been stolen. | accuse, promote, embarrass | had been handed to the director
gregarious = fond of company | Unlike most cats of its size, the lion is _. It hunts, rests and raises its young in a group. | solitary, nocturnal, cautious | in a group
intractable = very hard to solve | The dispute over the well proved _. Four judges, two kings and a marriage failed to settle it. | trivial, profitable, brief | failed to settle it
""" }

MEANS = {1: """
The old bridge can [bear] the weight of a horse and cart, but not that of a truck. | support, show, give birth to, dislike
After two hours of talks, the two sides finally [struck] a deal that both could accept. | reached, hit, damaged, avoided
The story opens on a [still] evening: no wind moves the leaves, and the lake is like a mirror. | calm, continuing, silent film, late
Her first novel met with a [cool] reception. Few papers mentioned it, and those that did were not kind. | unfriendly, fashionable, slightly cold, relaxed
The guide spoke in such [plain] language that even the youngest visitors understood the history of the fort. | simple, flat, unattractive, obvious
The museum decided to [raise] the question of lighting at its next meeting. | bring up, lift, grow, increase
A [sharp] drop in temperature during the night killed most of the young plants. | sudden and large, pointed, clever, well focused
Scientists were able to [draw] an important lesson from the failed launch. | take, sketch, pull, attract
It was a [fair] decision: each of the three towns received the same sum. | just, light in color, fairly good, beautiful
The actor had to [carry] the whole play, since he was on stage alone for ninety minutes. | hold up by his own effort, lift, transport, sell
""", 2: """
The witness's account was [colored] by her friendship with the accused, and the judge treated it with care. | influenced, painted, brightened, illustrated
The company [faces] a difficult choice: it must either move its factory or close it. | has to deal with, looks toward, covers, resembles
Early critics [dismissed] the film as a children's story, and only later did they see its political side. | refused to take seriously, sent away, fired, ended
The essay offers a [measured] response to its opponents. It grants them two points and calmly rejects the third. | careful and balanced, calculated in units, rhythmic, slow
Her argument [rests on] the assumption that prices will not change. | depends on, relaxes on, lies above, stops at
He had a [command] of six languages and could joke in all of them. | mastery, order, army, request
The [body] of research on sleep has doubled in the last ten years. | whole collection, physical form, main part of a text, group of people
The treaty [checked] the growth of the two navies for almost a decade. | held back, examined, marked, agreed with
The painter's early works [anticipate] his later style: the same broad shadows are already there. | show in advance, expect with pleasure, delay, depend on
The captain's [grave] tone told the crew that the damage was serious. | solemn, buried, low in volume, angry
The author [employs] short sentences to create a feeling of speed. | uses, hires, pays, recommends
The new rule will [apply] only to ships built after 2030. | be in force, ask for a job, spread, work hard
""", 3: """
The committee's report [qualified] its praise, noting that the program had worked only in small towns. | limited, earned a right to, trained for, repeated
In this essay the critic [entertains] the idea that the two poems had the same author, but in the end he rejects it. | considers, amuses, invites as a guest, believes firmly
The [economy] of her prose is striking: not one sentence could be cut without loss. | careful use of few words, financial system, low price, wealth
The discovery [arrested] the decline of the fishing town, which had been losing people for thirty years. | stopped, captured, caused, described
His [pedestrian] style makes even an exciting voyage sound dull. | uninspired, walking, slow, modern
The law was passed to [address] a shortage of doctors in rural areas. | deal with, speak to, write a location on, hide
The composer [exploited] the echo of the cathedral, leaving long pauses in which the last chord could fade. | made good use of, treated unfairly, damaged, avoided
The theory has [currency] among younger historians, though their teachers still doubt it. | wide acceptance, money, electricity, newness
Two [conflicting] reports reached the king: one spoke of victory, the other of retreat. | contradictory, fighting, violent, late
The judge [sustained] the objection, and the lawyer had to change the question. | accepted as valid, kept alive, suffered, prolonged
"""}

def _words(level):
    out = []
    for line in WORDS[level].strip().splitlines():
        a, text, wrong, clue = [x.strip() for x in line.split(" | ")]; w, m = [x.strip() for x in a.split(" = ")]
        assert text.count("_") == 1 and clue in text, line
        wr = [x.strip() for x in wrong.split(",")]; assert len(set(wr + [w])) == 4, line
        out.append((w, m, text, wr, clue))
    return out
W_ = {k: _words(k) for k in WORDS}
ASK = "\n\nWhich choice completes the text with the most logical and precise word or phrase?"
def _w(level):
    def f(R):
        w, m, text, wr, clue = R.choice(W_[level])
        return mc(text.replace("_", "______") + ASK, w, wr, f"The clue is “{clue}”. The blank needs a word that means “{m}”, and that is “{w}”.", once=True)
    return f
for _k in (1, 2, 3): tpl(f"rw_word{_k}", _k)(_w(_k))

def _m(level):
    lines = [x.split(" | ") for x in MEANS[level].strip().splitlines()]
    def f(R):
        text, ch = R.choice(lines); c = [x.strip() for x in ch.split(",")]; assert len(c) == 4, text
        w = text[text.index("[") + 1:text.index("]")]
        return mc(text.replace("[", "").replace("]", "") + f"\n\nAs used in the text, what does “{w}” most nearly mean?", c[0], c[1:], f"Put each choice in place of “{w}”. Only “{c[0]}” keeps the meaning of the sentence. The other choices are other meanings of the word or do not fit the text.", once=True)
    return f
for _k in (1, 2, 3): tpl(f"rw_mean{_k}", _k)(_m(_k))

# ---- transitions -----------------------------------------------------------
# relation: (words that show it, relations whose words could also fit, how to say it)
REL = {
 "contrast": (["By contrast,", "In contrast,", "On the other hand,"], "but instead", "The second sentence shows the opposite side of a comparison"),
 "but": (["However,", "Nevertheless,", "Even so,", "Still,"], "contrast instead", "The second sentence goes against what the first one makes us expect"),
 "result": (["As a result,", "Therefore,", "Consequently,", "For this reason,"], "then final", "The second sentence is caused by the first"),
 "add": (["In addition,", "Moreover,", "Furthermore,"], "similar then example specific final", "The second sentence adds one more fact of the same kind"),
 "example": (["For example,", "For instance,"], "specific add", "The second sentence gives one case of the general statement"),
 "specific": (["Specifically,", "In particular,"], "example add restate", "The second sentence makes the first one more exact"),
 "similar": (["Similarly,", "Likewise,"], "add", "The second sentence describes something of the same kind"),
 "instead": (["Instead,"], "contrast but", "The first sentence says what was not done, and the second says what was done in its place"),
 "then": (["Subsequently,", "Later,", "Afterward,"], "add result final", "The second sentence tells what happened next"),
 "while": (["Meanwhile,", "At the same time,"], "contrast add but", "Two things happen during the same time"),
 "restate": (["In other words,", "That is,"], "specific", "The second sentence says the same thing in simpler words"),
 "final": (["Finally,", "Ultimately,"], "then result add", "The second sentence gives the last step or the end of the story"),
}
PAIRS = {1: """
result | The winter of that year was unusually warm. _ the lake did not freeze, and the skating races were canceled.
result | The factory used more water than the town could supply. _ it had to close for two months every summer.
result | The only road to the camp was washed away by rain. _ supplies had to be brought in by helicopter.
result | Honey contains very little water. _ bacteria cannot grow in it, and it can be kept for years.
result | The actor lost his voice on the morning of the show. _ his part was read from the wings by a stagehand.
result | The seeds are light and have tiny wings. _ the wind can carry them for several kilometers.
but | The hotel was built for three hundred guests. _ no more than forty people have ever stayed there at once.
but | The hikers had studied the map for weeks. _ they took a wrong turn within the first hour.
but | The new train is the fastest in the country. _ most travelers still prefer the slower and cheaper bus.
but | The bird weighs less than a coin. _ it flies across the whole Gulf of Mexico without a single stop.
but | The inventor never went to school. _ she held more than twenty patents by the end of her life.
but | The soup contains only three ingredients. _ it takes two full days to prepare.
contrast | Summers on the coast are cool and wet. _ summers in the inland valley are hot and dry.
contrast | The older brother loved crowds and noise. _ the younger one spent most of his days alone in the workshop.
contrast | Green tea is made from leaves that are heated soon after picking. _ black tea is made from leaves that are left to darken in the air.
contrast | In the north of the country, houses have steep roofs that shed snow. _ houses in the south have flat roofs on which people sleep in summer.
contrast | Crocodiles have a narrow snout shaped like a V. _ alligators have a broad snout shaped like a U.
example | Many English words come from Arabic. _ “algebra”, “cotton” and “sugar” all do.
example | Some animals use tools. _ sea otters break shells open with stones.
example | The city has given new life to several of its old factories. _ a former shoe factory is now a music school.
example | Some plants protect themselves with chemicals. _ tobacco makes nicotine, which is poisonous to most insects.
example | Several inventions were discovered by accident. _ the first microwave oven was built after an engineer noticed melted chocolate in his pocket.
add | The new lamps use half as much electricity as the old ones. _ they last five times longer.
add | The island has no natural harbor. _ strong currents make it dangerous to approach by boat.
add | Regular swimming strengthens the heart. _ it is easy on the knees and the back.
add | The apartment was far from the university. _ it had no heating.
add | The program gives every student a free laptop. _ it pays for two years of internet access.
instead | The architect did not cut down the old oak in the middle of the site. _ she designed the house around it.
instead | The students were not given a textbook. _ they wrote one themselves in the course of the year.
instead | The king did not punish the rebels. _ he invited their leaders to join his council.
instead | The cat ignored the expensive toy. _ it spent the whole evening in the box.
then | In 1961 the family opened a small bakery near the station. _ in 1970, they added a café with six tables.
then | The team first drilled a hole through two hundred meters of ice. _ they lowered a camera into the water below.
then | The film was shown at a small festival in spring. _ a large company bought it and brought it to cinemas in forty countries.
final | The crew tried to repair the engine, then the radio, then the sail. _ after nine days, they were found by a fishing boat.
final | The recipe starts with a dough of flour and water, which rests overnight and is folded six times. _ it is baked for ten minutes in a very hot oven.
similar | Bees tell one another where food is by dancing. _ ants lead one another to food by leaving a trail of scent.
similar | Painters in the town began to leave their studios and work outdoors. _ its musicians moved from concert halls to parks and squares.
while | One group of students measured the height of the trees. _ another group collected leaves for the laboratory.
while | Workers on the left bank were laying the first stones of the bridge. _ engineers on the right bank were still arguing about its height.
result | The theater's roof leaked badly. _ the audience brought umbrellas to every show.
result | Nobody had oiled the lock for years. _ the key would not turn.
but | The puzzle has only nine pieces. _ most adults need more than an hour to solve it.
but | The town is famous for its roses. _ not a single one grew there before 1950.
contrast | Cats usually hunt alone. _ wolves hunt in groups.
add | The new bridge is wider than the old one. _ it has a separate lane for bicycles.
example | Some foods were once used as money. _ blocks of tea served as coins in parts of Asia.
instead | The farmer did not spray the field with poison. _ he brought in ducks, which ate the insects.
result | The bakery ran out of flour on Friday. _ there was no bread on Saturday.
result | The path was covered with ice. _ we walked very slowly.
but | The box looked heavy. _ a child could lift it with one hand.
but | The singer had a bad cold. _ she gave one of her best concerts that evening.
contrast | Apples float in water. _ most kinds of pears sink.
add | The coat is light and warm. _ it can be washed at home.
example | Some plants eat animals. _ the Venus flytrap catches insects with its leaves.
instead | We did not take the train. _ we rented bicycles and followed the river.
""", 2: """
result | Copper kills many kinds of bacteria within hours. _ some hospitals have replaced steel door handles with copper ones.
result | The valley lies between two high ranges that block the rain clouds. _ it receives less than twenty centimeters of rain a year.
result | Early cameras needed several minutes of light for a single picture. _ people in old portraits rarely smile, since a smile is hard to hold.
result | The manuscript was copied by hand for six centuries. _ no two surviving versions of it are exactly the same.
result | The glue loses its strength above sixty degrees. _ engineers do not use it near engines.
result | The two islands were joined by land until the end of the last ice age. _ many of the same plants grow on both.
but | The vaccine was ready by the spring of that year. _ it did not reach the mountain villages until the following winter.
but | Most critics found the play too long and too dark. _ it ran for eleven years and was translated into thirty languages.
but | The fossil is missing its skull and both front legs. _ scientists were able to work out how the animal walked.
but | The island has no rivers and almost no rain. _ its people have grown wheat there for two thousand years.
but | The two studies used the same method and the same number of patients. _ they reached opposite conclusions.
but | The laws against the practice were strict. _ merchants found dozens of ways around them.
contrast | Most owls hunt at night and rely on their hearing. _ the burrowing owl is active by day and finds its prey by sight.
contrast | The first edition of the atlas was printed on thick paper in only ninety copies. _ the second was cheap, small and sold by the thousand.
contrast | Classical ballet tries to hide the effort behind each jump. _ the dances of this company let the audience hear every breath and every landing.
contrast | Solar panels produce the most power around noon. _ the demand for electricity is highest in the evening.
contrast | In the first half of the century, most immigrants came to the city from nearby villages. _ those who came after 1950 had often crossed an ocean.
example | Languages borrow words but change them to fit their own sounds. _ the English word “strike” became “sutoraiku” in Japanese.
example | The composer often built music out of everyday noises. _ one of his pieces is written for four typewriters and a doorbell.
example | Small changes in design can change how people behave. _ when one school made its stairs brighter, twice as many students stopped using the elevator.
example | Scientists sometimes name a species after a famous person. _ one beetle with golden legs carries the name of a tennis champion.
example | Not every mammal gives birth to live young. _ the platypus lays eggs.
specific | The new rules change how ships may enter the harbor. _ vessels longer than sixty meters must now wait for a pilot.
specific | The study found a difference between the two age groups. _ people over sixty remembered faces better but names worse.
specific | The dam changed the river below it. _ the water became colder, clearer and poorer in oxygen.
specific | The second version of the engine was more efficient. _ it used 18 percent less fuel over the same distance.
add | Cork is light and keeps out water. _ it can be harvested without cutting down the tree.
add | The archive contains the letters of three presidents. _ it holds the country's oldest collection of photographs.
add | The medicine must be kept cold, which is difficult in villages without electricity. _ it has to be given by a trained nurse.
add | Earthworm tunnels let air into the soil. _ they help rainwater to sink in before it can run off.
instead | Unlike most birds, the cuckoo does not build a nest. _ it lays its eggs in the nests of other species.
instead | The editors decided not to correct the spelling in the old letters. _ they added a short list of difficult words at the end.
instead | The council could have raised the price of parking. _ it made buses free on weekends.
instead | The new museum has no glass cases. _ visitors are allowed to hold copies of the objects in their hands.
then | The metal is heated until it glows. _ it is dropped into cold oil, which makes it hard.
then | In the first experiment the mice learned to find the exit of a maze. _ in the second, the researchers moved the exit and measured how fast the mice adjusted.
then | The writer worked as a ship's cook for seven years. _ she used her memories of the sea in her first two novels.
final | The committee read nine hundred poems in January and cut the list to fifty in February. _ in March, it chose a single winner.
final | Engineers tried steel, then glass fiber, then carbon. _ they settled on bamboo, which was both the lightest and the cheapest.
similar | The bark of the willow contains a substance that lowers fever. _ the leaves of the coastal meadowsweet were used against headaches.
similar | In the first city, free concerts drew people back to the empty center. _ in the second, an open-air cinema filled squares that had been deserted for years.
similar | A young violinist may practice a single bar for an hour. _ a young chess player may return to the same position again and again.
while | During the 1920s, painters in the capital argued about abstract art. _ weavers in the mountain villages had been making abstract patterns for centuries.
while | The first team was digging at the north gate of the ancient city. _ a second team was searching the harbor with sonar.
restate | The animal is nocturnal. _ it is active at night and sleeps during the day.
restate | The relation between the two quantities is inverse. _ when one of them grows, the other becomes smaller.
restate | The law was never repealed, only forgotten. _ it is still in force today.
result | Sharks have no bones, only soft cartilage that decays quickly. _ complete fossils of them are extremely rare.
result | The town's clock had been wrong for years. _ residents learned to subtract eleven minutes without thinking.
but | The language has fewer than two hundred speakers. _ it has its own newspaper, radio station and theater.
contrast | Roman roads ran straight over hills and valleys. _ the roads of the Inca followed the shape of the mountains.
example | A material can be strong in one direction and weak in another. _ wood splits easily along the grain but hardly at all across it.
instead | The detective in these stories never carries a gun. _ he relies on his sense of smell.
similar | A spider feels an insect through the trembling of its web. _ a scorpion senses its prey through vibrations in the sand.
add | The test is cheap and takes only ten minutes. _ it can be done by someone with no medical training.
result | The dye was made from a snail that is found on only one coast. _ purple cloth cost more than gold.
but | The bridge was planned to last for ten years. _ it has carried traffic for more than ninety.
contrast | The older brother wrote long letters about the weather. _ the younger one sent a single postcard with the word “alive”.
example | Words can lose their original meaning over time. _ “nice” once meant “foolish” in English.
instead | The prize committee did not choose the most famous candidate. _ it honored a village teacher who had printed her poems herself.
similar | A tree records a dry year in a narrow ring. _ a coral records a warm year in a pale band.
add | The new valve has no moving parts that could wear out. _ it costs less than half as much as the old one.
restate | The island has no rivers, no lakes and almost no rain. _ every drop of fresh water has to be brought from elsewhere.
""", 3: """
result | The star is so far away that its light needs nine hundred years to reach us. _ an astronomer who looks at it tonight sees it as it was in the Middle Ages.
result | The dye could be made only from the shell of a rare sea snail. _ purple cloth was for centuries a privilege of emperors.
result | Written records of the language stop in the tenth century, and no one wrote down how it was pronounced. _ every reconstruction of its sounds involves some guesswork.
result | The instrument measures changes smaller than the width of an atom. _ even a truck on a road ten kilometers away can disturb it.
result | The tax was calculated from the width of a house's front. _ merchants built homes that were only four meters wide but remarkably deep.
but | Historians long treated the diary as a reliable source. _ recent tests show that its ink was not produced before 1920.
but | In theory, the cheapest route between the two ports runs along the coast. _ captains who know these waters almost never choose it.
but | The translator admitted that she had never visited the country described in the novel. _ readers who grew up there praised the accuracy of every street and smell.
but | The effect of the fertilizer on a single plant is too small to see. _ over a whole region it adds thousands of tons of grain to the harvest.
but | The philosopher is remembered today for a single essay on friendship. _ in his own lifetime he was known mainly as a designer of fountains.
but | Each of the proposed explanations accounts for the color of the stones. _ none of them explains why the stones are arranged in a spiral.
contrast | For the older generation of critics, a building was a machine whose every part had to have a use. _ the younger critics saw it as a kind of theater.
contrast | Annual plants put nearly all their energy into seeds and die within a year. _ perennial plants store part of their energy in roots and live through many winters.
contrast | The novelist's early books move quickly from one event to the next. _ her last one spends three hundred pages on a single afternoon.
contrast | Sound travels through air at about 340 meters per second. _ in steel it covers more than five kilometers in the same time.
contrast | A reader of a printed encyclopedia can only accept or doubt what it says. _ a reader of an online one can correct it.
example | Evolution does not always make an animal more complex. _ some fish that live in dark caves have lost their eyes.
example | The value of an object may depend on a mistake. _ a stamp on which the airplane was printed upside down sold for more than a million dollars.
example | A rule that protects one species can harm another. _ when hunting seals was banned in one bay, the number of cod there fell by a third.
example | What counts as polite differs greatly between cultures. _ in some places an empty plate praises the cook, while in others it asks for more food.
specific | Recent work has complicated the picture of early trade in the region. _ chemical analysis shows that the amber came from two sources, not from one.
specific | The reform changed the meaning of citizenship. _ it replaced a right inherited from one's parents with one that could be earned by residence.
specific | The two manuscripts differ in tone. _ the later one removes every joke about the abbot.
add | The theory explains why the planet has no magnetic field. _ it accounts for the unusual thickness of its crust, which earlier models could not do.
add | The novel was ignored because its author was unknown outside her province. _ it appeared in the same week as the outbreak of a war.
add | Moss needs no soil and very little care. _ a wall covered with it can be several degrees cooler than a bare one.
instead | Contrary to legend, the astronomer was not struck by a sudden idea under the night sky. _ he reached his result after six years of dull calculation.
instead | The historian avoids asking who was to blame for the fire. _ she asks who profited from the rebuilding.
instead | The band refused to sign with any of the large record companies. _ it sold its songs directly to listeners at concerts.
instead | The octopus does not rely on a single central brain to control its arms. _ each arm has its own network of nerve cells and can act on its own.
then | The bacteria first attach themselves to the surface of the metal. _ they produce a sticky layer that protects them from cleaning agents.
then | At first the island's finches ate only soft seeds. _ during a long drought, birds with stronger beaks began to open the hard ones that others could not.
final | For decades mathematicians chipped away at the problem, proving it for one special case after another. _ in 1994, a proof appeared that covered every case at once.
final | The senate debated the bill for two sessions, rewrote it three times and sent it back to a committee. _ it was rejected by a single vote.
similar | A coral reef gives shelter to thousands of species that could not live on open sand. _ a single old oak can be home to hundreds of kinds of insects.
similar | In chemistry, a catalyst speeds up a reaction without being used up. _ a good moderator moves a debate forward without becoming part of it.
while | Throughout the 1950s, government planners were drawing up a network of highways for the region. _ its railways, on which most people still depended, were falling apart.
while | In public, the two ministers exchanged angry letters. _ their assistants were quietly working out an agreement.
restate | The poem's speaker is unreliable. _ we cannot take what he tells us at face value.
restate | The results were not statistically significant. _ differences of this size could easily have appeared by chance.
restate | The species is endemic to the archipelago. _ it is found there and nowhere else.
restate | The contract was made binding on the heirs of both parties. _ their children would have to honor it too.
result | The chronicler was paid by the very family whose deeds he recorded. _ his praise of them should be read with caution.
but | The equation is simple enough to fit on a postage stamp. _ solving it for three bodies defeated mathematicians for centuries.
contrast | In oral epics, a singer could change a scene to please the listeners of the day. _ a printed epic speaks to every reader in exactly the same words.
instead | The curators did not arrange the paintings by date or by artist. _ they hung together works that share a single color.
example | Technology can revive what it seemed to have destroyed. _ cheap digital printing has led to a new interest in handmade paper.
similar | A translator must decide which losses a poem can bear. _ a restorer of paintings must decide which scars to leave.
restate | The two variables are correlated, but neither causes the other. _ both depend on a third factor.
add | The glacier moves too slowly for the eye to notice. _ its surface gives no sign of the streams that run beneath it.
result | The dialect was never written down, and its last speaker died in 1891. _ linguists must reconstruct it from borrowed words in neighboring languages.
but | The mechanism contains more than thirty bronze gears of astonishing precision. _ nothing else of its kind is known for the next thousand years.
contrast | In a fair market, a high price is a signal to produce more. _ in a market with a single seller, it may be a signal to produce less.
instead | The historian does not ask who started the riot. _ she asks why nobody stopped it.
example | A law can achieve the opposite of what it intends. _ a reward for dead rats once led citizens to breed them.
similar | A good editor leaves no trace in a text. _ a good restorer leaves no trace on a violin.
add | The hypothesis explains the shape of the valley. _ it accounts for the boulders scattered along its floor.
restate | The machine can do only what it has been told to do, in exactly the order in which it was told. _ it follows instructions and does not make decisions.
"""}
def _pairs(level):
    out = []
    for line in PAIRS[level].strip().splitlines():
        r, t = line.split(" | "); assert r in REL and t.count("_ ") == 1, line; out.append((r, t))
    return out
P_ = {k: _pairs(k) for k in PAIRS}
def _t(level):
    def f(R):
        r, t = R.choice(P_[level]); words, near, why = REL[r]; near = near.split(); a = R.choice(words)
        if "_ in 1" in t or "_ after nine" in t or "_ during a" in t or "_ in March" in t: a = {"then": "Later,", "final": "Finally,"}[r]
        others = [x for x in REL if x != r and x not in near]; R.shuffle(others)
        return mc(t.replace("_ ", "______ ") + "\n\nWhich choice completes the text with the most logical transition?", a, [R.choice(REL[x][0]) for x in others[:3]], f"{why}. “{a.rstrip(',')}” shows this relation.", once=True)
    return f
for _k in (1, 2, 3): tpl(f"rw_link{_k}", _k)(_t(_k))
