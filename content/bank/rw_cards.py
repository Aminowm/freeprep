"""SAT Reading and Writing: short texts with questions on structure, purpose, main idea and details.

All texts are original. Named people, towns and studies are invented.
First line: kind, level, topic. Then four sentences, = main idea, three wrong main ideas, two questions on details.
Kinds: B belief and a result against it, P problem and solution, G general statement and example,
M question with two explanations, C comparison, S a person's story, F fiction.
"""
from .core import tpl, mc

TEXTS = """
B 1 how octopuses behave toward one another
Octopuses have long been described as animals that live and hunt alone.
In 2019 divers led by Irene Costa placed cameras around a pile of shells where about a dozen octopuses had been seen.
Over four months the cameras filmed the animals chasing, touching and even throwing shells at one another every day.
Costa now believes that octopuses may be social wherever good shelter is scarce.
= Observations of one group suggest that octopuses can be more social than people thought.
- Octopuses throw shells in order to hunt for food.
- Cameras are the best tool for studying all sea animals.
- Octopuses prefer to live alone when shelter is scarce.
? what did the cameras record? | Daily contact between the octopuses | Octopuses leaving the shells for good ; Divers feeding the octopuses ; Octopuses hunting together for fish
? why might octopuses gather, according to Costa? | Because there are few good places to hide | Because they teach their young ; Because the water is warmer there ; Because they fear cameras

B 1 what makes people remember a lesson
Many students believe that reading a chapter again and again is the best way to learn it.
Teacher Omar Haddad asked half of his classes to reread a chapter and the other half to close the book and write down what they remembered.
One week later the second group answered almost twice as many questions correctly.
Since then, each of Haddad's lessons has ended with five minutes of writing from memory.
= Trying to recall a text may help students learn it better than rereading it.
- Students should never read a chapter more than once.
- Writing by hand is faster than reading.
- Haddad's students dislike reading at home.
? what did the second group do? | Wrote down what they remembered without looking | Read the chapter aloud ; Copied the chapter from the book ; Discussed the chapter in pairs
? how did the test results differ? | The group that wrote from memory did much better | Both groups did equally well ; The group that reread did slightly better ; Neither group could answer the questions

B 2 how moss affects stone walls
Gardeners often remove moss from old walls because they assume that it slowly destroys the stone.
Engineer Pavel Dorn compared forty walls of the same age, half of them covered with moss and half kept clean.
The bare stones had lost about twice as much material, apparently because the moss had softened the blows of rain and frost.
Two historic towns have already stopped cleaning their walls.
= Moss may protect old walls instead of damaging them.
- Moss grows only on walls that are already damaged.
- Rain harms walls more than frost does.
- Historic towns should be cleaned more often.
? how did Dorn test the gardeners' belief? | He compared walls with and without moss | He planted moss on new walls ; He asked gardeners about their work ; He washed forty walls with water
? what is the probable reason for the result? | The moss weakened the effect of weather on the stone | The mossy walls were younger ; The clean walls were built of softer stone ; The moss killed insects in the stone

B 2 whether old maps were careless
Sea monsters on early maps are usually explained as decoration by artists who knew little about the ocean.
Historian Greta Lund compared the monsters on sixty maps with reports written by sailors of the same years.
In most cases the creatures stood exactly where crews had described whales, giant squid or dangerous currents.
The drawings, Lund concludes, worked as warnings.
= The monsters on early maps probably gave sailors real information.
- Early mapmakers had seen sea monsters themselves.
- Sailors refused to use maps that had no pictures.
- Most early maps were drawn by sailors.
? with what did Lund compare the maps? | Written reports by sailors | Modern satellite images ; Paintings of whales ; Maps of rivers
? what did the position of the creatures usually match? | Places where sailors had reported dangers or large animals | The empty corners of the map ; The harbors of large cities ; The borders between countries

B 3 how ravens judge a fair exchange
It was long assumed that only primates can hold back from a small reward in order to receive a larger one later.
Zoologist Hana Petrov taught nine ravens to trade a bottle cap for food and then offered the cap a full day before any trade was possible.
Most of the birds ignored the small treats lying beside the cap, picked up the cap and kept it until the next morning.
The finding does not prove that ravens plan as people do, but it does show that patience is not limited to our closest relatives.
= Some ravens can give up an immediate reward for a better one, an ability once linked only with primates.
- Ravens plan for the future in the same way as people do.
- Ravens value bottle caps more than food.
- Primates are less patient than ravens.
? what did most of the ravens do? | They kept the cap and left the small treats | They hid the treats for the next day ; They traded the cap at once with other ravens ; They ate the treats and lost the cap
? what does the author warn against? | Concluding that ravens plan exactly as humans do | Using ravens in experiments ; Comparing ravens with other birds ; Giving ravens human food

B 3 what silence does to conversation
Guides to good manners advise a host to fill every pause, on the assumption that silence makes guests uneasy.
Linguist Mei Tanaka recorded ninety dinner conversations and later asked the speakers to rate how close they felt to one another.
Among strangers, pauses longer than two seconds did lower the rating, but among friends they raised it.
A pause, Tanaka suggests, has no meaning of its own; it takes its meaning from the relationship.
= The effect of silence in a conversation depends on how well the speakers know each other.
- Silence makes every conversation less pleasant.
- Friends speak more slowly than strangers do.
- Hosts should avoid inviting strangers to dinner.
? among whom did long pauses go together with a lower rating? | Strangers | Friends ; Hosts and their families ; All the speakers in the study
? what were the speakers asked to do? | Say how close they felt to one another | Count their own pauses ; Fill every silence ; Repeat the conversation with other people

P 1 how a village stopped bears from stealing food
Every autumn, bears came down to the village of Orsa and opened its garbage cans.
Loud alarms and bright lamps worked for a week, and then the animals got used to them.
Finally the baker suggested a lid that opens only when a handle is pulled and turned at the same time.
No bear has solved it in six years.
= A simple change in the design of a lid solved a problem that alarms and lamps could not.
- Bears are afraid of loud noises and light.
- Villages should not keep garbage in cans.
- Bears learn more slowly than people think.
? why did the alarms stop working? | The bears became used to them | They broke after a week ; They kept the villagers awake ; They were too quiet
? what is special about the new lid? | Two movements are needed at once to open it | It is too heavy for a bear ; It makes a loud noise ; It can be opened only by the baker

P 1 how nurses kept vaccines cold
Vaccines lose their strength when they become warm, and many villages in the region have no electricity.
Nurse Ana Ferreira noticed that local farmers cooled their milk in clay pots placed inside larger pots filled with wet sand.
She tested the same pots with vaccines and found that they stayed below eight degrees for three days.
Nurses now carry the double pots to forty villages that no refrigerated truck can reach.
= A traditional way of cooling milk helped nurses bring vaccines to remote villages.
- Farmers in the region no longer need to cool their milk.
- Clay pots work better than electric refrigerators.
- Warm vaccines are dangerous to patients.
? where did Ferreira get her idea? | From the way farmers kept milk cool | From a medical journal ; From the driver of a truck ; From a factory that makes pots
? for how long did the pots keep the vaccines cold enough? | Three days | Eight hours ; One week ; Forty days

P 2 how engineers quieted a fast train
When the first fast trains left a tunnel, the air in front of them was pushed out with a boom that woke people four hundred meters away.
Making the trains slower would have defeated their purpose, so engineers looked for a different shape.
One of them, a bird-watcher, recalled how a kingfisher dives into water with almost no splash, and the team copied the form of its beak.
The new nose removed the boom and, unexpectedly, cut the use of electricity as well.
= Copying the shape of a bird's beak solved a noise problem and brought an additional benefit.
- Trains should slow down before they leave a tunnel.
- Bird-watchers make better engineers than others do.
- Kingfishers build their nests near railways.
? why was it not acceptable to slow the trains down? | Speed was the reason for building them | Passengers complained about the noise ; The tunnels were too short ; Slow trains use more electricity
? what was the unexpected result? | The trains used less electricity | The trains became louder ; Birds stopped living near the tunnels ; The trains had to be shortened

P 2 how a library got its books back
By 2015 the town library of Marn was missing almost a third of its books, and raising the fines had only made people afraid to come in.
The new librarian canceled all fines for one month and put a large wooden box at the door.
More than nine hundred books appeared in the box, some of them borrowed in the 1970s.
The library has charged no fines since, and fewer books disappear each year than before.
= Removing fines brought back more books than raising them did.
- People in Marn do not enjoy reading.
- Libraries should buy fewer old books.
- Higher fines are the only way to protect a library.
? what was the effect of higher fines? | People stayed away from the library | Books were returned faster ; The library became richer ; People borrowed fewer but newer books
? what happened after the month without fines ended? | The library decided not to bring the fines back | The fines were doubled ; The wooden box was stolen ; The librarian left the town

P 3 how surgeons learned to hand over a patient
In one children's hospital, the minutes after an operation were more dangerous than the operation itself, because information was lost while the patient was moved from one team to another.
Written checklists helped little: in the rush, staff skipped lines or read them too late.
The hospital then invited a car-racing crew, whose members change four wheels in seconds and never speak unless they have to, to watch the handover.
On their advice each person received one fixed task and one place to stand, and errors fell by nearly half.
= Ideas from car racing helped a hospital reduce mistakes in moving patients between teams.
- Operations on children are safer than operations on adults.
- Checklists should be used in racing as well as in hospitals.
- Racing crews make fewer mistakes than surgeons do.
? why were checklists not enough? | They were not followed properly in the hurry | They were written by a racing crew ; They were too short ; They described the wrong patients
? what did the racing crew recommend? | A fixed task and position for each person | Faster operations ; More conversation between the teams ; Longer checklists

P 3 how a desert town drinks fog
Chama receives less than two centimeters of rain a year, and for decades its water arrived by truck at a price most families could hardly pay.
Wells were dug twice, but the water in them was too salty to drink.
In the 1990s residents hung fine nets on the ridge above the town, where sea fog drifts past almost every night, and led the drops that formed on them into a tank.
The nets now supply about a third of the town's water, which is not enough to dismiss the trucks but enough to halve the bill.
= Nets that catch fog have eased, though not ended, a town's shortage of water.
- Fog can replace all other sources of water in a desert.
- Wells are always useless near the sea.
- Chama has become richer than its neighbors.
? what was wrong with the wells? | Their water was salty | They dried up within a year ; They were too expensive to dig ; They were too far from the town
? why are trucks still needed? | The nets provide only part of the water | The nets break every winter ; The fog has stopped coming ; The water from the nets is salty

G 1 how animals use light
Many animals that live in the dark make their own light.
The anglerfish, for example, carries a glowing bulb in front of its mouth.
Small fish swim toward the light and are eaten.
In the deep sea, light can be a trap as well as a help.
= Some animals in the dark produce light, and the anglerfish uses it to catch food.
- Small fish are afraid of light.
- The anglerfish lives near the surface of the sea.
- Most animals avoid dark places.
? how does the anglerfish use its light? | To attract its prey | To find its way home ; To frighten enemies ; To warm the water
? where is the glowing bulb? | In front of the fish's mouth | On its tail ; Inside its stomach ; Under its fins

G 1 how words travel between languages
When people trade goods, they often trade words as well.
The word “tea” is a good example.
Countries that bought the plant by sea, through the port of Amoy, call it something like “te”, while those that received it by land use a word like “cha”.
A single drink has thus left a map of old trade routes in the languages of the world.
= The names for tea show by which route the drink reached different countries.
- Tea was first grown near the port of Amoy.
- Most languages have two different words for tea.
- Land routes were safer than sea routes.
? what do countries that received tea by land usually call it? | A word similar to “cha” | A word similar to “te” ; An English word ; The name of a port
? what does the text say about trade? | Words are passed on together with goods | It harms small languages ; It began with tea ; It is easier by land than by sea

G 2 how cities change the behavior of birds
City life can change not only where an animal lives but also how it behaves.
Blackbirds in the center of Brandau, for instance, begin to sing almost three hours before blackbirds in the forest nearby.
Biologist Samir Nassar believes that they are avoiding the morning traffic, because on holidays, when the streets are quiet, city birds start later.
What looks like a small shift may decide which males are heard and therefore which ones find a mate.
= City noise appears to have changed the time at which blackbirds sing.
- Blackbirds sing better in the forest than in the city.
- Traffic in Brandau begins earlier on holidays.
- Forest birds find mates more easily than city birds.
? what supports Nassar's explanation? | City birds begin later on days with little traffic | Forest birds sing at night ; City birds sing louder than forest birds ; Birds leave the city on holidays
? why might the shift matter? | It may influence which males find a mate | It may cause birds to leave the city ; It may wake people too early ; It may make traffic worse

G 2 how scarcity can lead to invention
A shortage is sometimes a better teacher than plenty.
In wartime Lisbon, where metal was hard to get, the furniture maker Rui Alves learned to bend thin layers of glued wood into chairs.
His chairs turned out to be lighter than metal ones, and customers continued to order them long after the war had ended.
What had begun as a substitute became a style.
= A lack of metal led one furniture maker to a new and lasting kind of chair.
- Metal chairs went out of fashion because they were ugly.
- Wartime furniture was usually of poor quality.
- Alves stopped making chairs when the war ended.
? why did Alves begin to work with bent wood? | Metal was difficult to obtain | Wood was more fashionable ; His customers asked for it ; Metal chairs were too heavy
? what happened after the war? | People still wanted his wooden chairs | He returned to metal chairs ; Wood became scarce ; His workshop was closed

G 3 how measuring something can change it
To measure a thing is often to alter it.
When the town of Felden began to publish the number of tickets each police officer wrote, it hoped to learn how busy the officers were.
Within a year the number of tickets had doubled, though the number of accidents had not changed: officers were now writing tickets for offenses that they had once settled with a word.
The figure had stopped describing their work and begun to direct it.
= Publishing a measure of police work in Felden changed the work that it was meant to describe.
- Police officers in Felden were lazy before the figures were published.
- The roads of Felden became safer within a year.
- Towns should publish more figures about their work.
? what did the town want to find out? | How much work its officers had | Why accidents were increasing ; Which drivers were the most dangerous ; Whether tickets were too expensive
? what suggests that driving itself had not become worse? | The number of accidents stayed the same | The number of tickets doubled ; Officers spoke to drivers more often ; The town stopped counting

G 3 how a mistake can outlive its correction
An error that is pleasant to repeat may survive any number of corrections.
In 1926 a newspaper in Torvik printed, as a joke, that the town's stone bear turns its head whenever an honest mayor walks by.
The editor withdrew the story two days later, yet guidebooks still quote it, and visitors still wait in front of the bear with cameras.
The correction was true, but the joke was useful: it gave people something to do with an otherwise ordinary statue.
= A false story can last because people enjoy it, even after it has been corrected.
- Guidebooks are less reliable than newspapers.
- The mayors of Torvik are known for their honesty.
- The stone bear is an unusually fine work of art.
? what did the editor do? | He took the story back soon after printing it | He repeated the story every year ; He asked for the statue to be moved ; He denied that he had written it
? why does the author call the joke “useful”? | It makes an ordinary statue interesting to visitors | It helped to choose a better mayor ; It sold many newspapers ; It taught people about bears

M 1 why flamingos stand on one leg
Why do flamingos stand on one leg for hours?
It was once suggested that the birds were simply resting one tired leg at a time.
But measurements show that a flamingo uses less muscle power on one leg than on two, because its joints lock into place.
For this bird, one leg is the easier way to stand.
= Flamingos stand on one leg because it costs them less effort.
- Flamingos have one leg that is stronger than the other.
- Flamingos cannot stand on two legs for long.
- Scientists do not know how flamingos sleep.
? what makes standing on one leg easy for flamingos? | Their joints lock | Their legs are short ; They hold on to plants ; The water supports them
? what did the measurements show? | Less muscle power is needed on one leg | Both legs become tired equally fast ; The birds change legs every minute ; The birds stand on two legs at night

M 1 why an old bell sounds different
Visitors to Hallen often ask why the town's old bell sounds deeper in winter.
Some residents say that cold metal rings at a lower note.
Physicist Jonas Weil recorded the bell for a year and found that its note never changes.
What changes is the snow on the roofs around it: it swallows the high sounds and leaves the low ones.
= Snow, and not a change in the bell itself, makes the bell sound deeper in winter.
- Cold weather damages old bells.
- The bell of Hallen is rung more often in winter.
- Residents of Hallen cannot hear high sounds.
? what did the recordings show? | The bell's note is the same all year | The bell is louder in summer ; The metal becomes harder in the cold ; The bell rings lower in winter
? what does the snow do? | It absorbs the high sounds | It cools the metal ; It makes the bell heavier ; It carries the sound farther

M 2 why a lake turned pink
In the summer of 2018 Lake Oreb turned bright pink within a week.
Suspicion first fell on a paint factory upstream, but tests of the river found no trace of dye.
The real cause was a tiny alga that produces a red pigment when the water becomes very salty, and that summer had been the driest in fifty years.
When the autumn rains came, the color disappeared as quickly as it had arrived.
= A salt-loving alga, not pollution, colored the lake during an unusually dry summer.
- The paint factory was closed because of the pink lake.
- Lake Oreb turns pink every summer.
- Autumn rain brought the alga into the lake.
? why was the factory not to blame? | No dye was found in the river | The factory was closed that summer ; The factory was downstream of the lake ; The factory made only white paint
? what made the alga produce the pigment? | The high level of salt in the water | The heat of the sun ; Dye from the river ; The arrival of rain

M 2 why an ancient city was abandoned
Around 1150 the people of Kesh walked out of their city and never came back.
For many years archaeologists blamed an invasion, yet no weapons, burned houses or hurried burials have been found.
In 2012 a drill core from the nearby swamp showed that the river had moved nearly three kilometers to the east in the same decades.
Without water at their gates, farmers and boatmen had little reason to stay.
= The city of Kesh was probably left because its river changed course.
- Kesh was destroyed by an enemy around 1150.
- The people of Kesh moved to the swamp.
- Farmers in Kesh used more water than boatmen did.
? what speaks against an invasion? | There are no signs of fighting | The city had strong walls ; The river protected the city ; The people left slowly
? where did the evidence about the river come from? | A sample drilled from a swamp | A map made in 1150 ; Burned houses in the city ; The letters of a boatman

M 3 why some melodies stay in the mind
Why does one melody stay in the mind for days while another is gone by evening?
Repetition on the radio is the usual answer, but psychologist Ilse Brandt found that people caught “sticky” tunes equally often from songs they had heard only once.
What those songs shared was a shape: a familiar rise and fall, interrupted at one point by a jump that the ear does not expect.
The mind, Brandt argues, returns to the tune as the tongue returns to a chipped tooth.
= Melodies tend to stay in the mind when a familiar pattern contains one surprise.
- A song must be heard many times before it is remembered.
- Radio stations play too many similar songs.
- Unfamiliar songs are harder to forget than familiar ones.
? what finding weakens the usual answer? | Songs heard a single time stayed in the mind just as often | People forget songs from the radio by evening ; Most people do not listen to the radio ; Sad songs are remembered longest
? what does the comparison with a chipped tooth show? | The mind keeps going back to something irregular | Listening to music can be painful ; Melodies are damaged by repetition ; People remember music from childhood

M 3 why a painting was left unfinished
Ida Holm's largest canvas, which shows a market at dawn, has an empty patch in the middle the size of a door.
Her first biographer blamed an illness, but the letters published in 2009 show that she was healthy and painted eleven other pictures in the same months.
In one of them she writes that the stall in the middle belonged to her brother, “and he is not a thing I can finish”.
Seen in this light, the empty patch is less an absence than a portrait.
= The empty part of Holm's painting was probably left on purpose, out of feeling for her brother.
- Holm was too ill to complete her largest painting.
- Holm preferred to paint portraits rather than markets.
- Holm's brother asked her not to paint him.
? what does the publication of the letters show? | Holm was able to work at that time | Holm sold the painting to her brother ; Holm disliked her biographer ; Holm painted only one picture that year
? what stood in the middle of the real market? | The brother's stall | A large door ; An empty space ; The painter's own house

C 1 two ways in which birds build nests
The tailorbird and the sociable weaver both build remarkable nests, but in opposite ways.
The tailorbird works alone and sews two leaves together with threads of spider silk.
Sociable weavers work in crowds and add straw to a shared nest that may shelter a hundred families.
The first nest lasts for a season, while the second can be used for a century.
= Two birds build impressive nests, one alone and for a short time, the other together and for a long time.
- The tailorbird's nest is stronger than the weaver's.
- Sociable weavers learned to build from tailorbirds.
- Most birds use spider silk in their nests.
? what does the tailorbird use as thread? | Spider silk | Straw ; Human hair ; Thin roots
? how long can a weavers' nest be used? | About a hundred years | One season ; Two or three years ; A single winter

C 1 how two sisters prepared for the same exam
Lena and Maya prepared for the same exam in very different ways.
Lena studied for nine hours on each of the last two days.
Maya studied for half an hour a day during the whole month before.
Both passed, but when they were tested again in summer, only Maya still remembered most of the material.
= Studying a little every day helped one sister remember the material longer.
- Studying for many hours leads to a better result in an exam.
- Maya is more intelligent than Lena.
- The sisters disliked the exam.
? what was the result of the exam itself? | Both sisters passed | Only Maya passed ; Only Lena passed ; Neither of them passed
? what was different in summer? | Maya remembered more than Lena | Lena remembered more than Maya ; Both had forgotten everything ; They took a different exam

C 2 two kinds of volcanoes
Not all volcanoes erupt in the same manner.
Where the melted rock is thin and hot, as in Hawaii, it flows out calmly, and people can often walk away from it.
Where it is thick, gas cannot escape and pressure grows until the mountain bursts, as Mount St. Helens did in 1980.
The quiet kind destroys roads and houses; the other kind can flatten a forest in minutes.
= The thickness of melted rock helps to explain why some volcanoes flow and others explode.
- Volcanoes in Hawaii are more dangerous than all others.
- Mount St. Helens will erupt again soon.
- Gas makes melted rock hotter and thinner.
? what happens when melted rock is thick? | Gas is trapped and the pressure rises | The rock flows calmly ; The rock cools before it comes out ; The volcano becomes inactive
? what does the text say about the calm kind? | It can still damage buildings | It is harmless to people and roads ; It is found only on islands ; It flattens forests

C 2 how two museums show the same history
Two museums in the same city tell the story of the great flood of 1953.
The older one, run by engineers, displays pumps, maps and a model of the broken dam, and explains minute by minute how the water spread.
The newer one, founded by survivors, has no map at all: visitors sit in a dark kitchen and hear recorded voices.
One answers the question of how it happened, the other the question of what it was like.
= Two museums about one flood have different aims: one explains the event, the other conveys the experience.
- The newer museum contains mistakes about the flood.
- Engineers were responsible for the flood of 1953.
- Visitors prefer the newer museum to the older one.
? who created the newer museum? | People who lived through the flood | Engineers ; The city government ; Filmmakers
? what can a visitor learn only in the older museum? | How the water moved through the city | What the survivors felt ; How a kitchen looked in 1953 ; What the voices of survivors sounded like

C 3 two views of a city street
To the planner Edgar Roth, writing in the 1930s, a street was a pipe: its job was to carry cars, and anything that slowed the flow was a fault.
Three decades later Judith Amsel described the same streets as rooms without a ceiling, in which the grocer, the children and the neighbor at the window kept an eye on one another.
Roth's diagrams show arrows but no people; Amsel's notebooks count greetings.
Most of what the two disagree about follows from what each of them chose to draw.
= Roth and Amsel disagreed about streets because they paid attention to different things in them.
- Amsel's observations prove that Roth's diagrams were inaccurate.
- Streets were safer in the 1930s than they were later.
- Roth and Amsel worked together on a plan for the city.
? how did Roth see a street? | As a channel for traffic | As a place for meeting neighbors ; As a room without a ceiling ; As a danger for children
? what did Amsel record? | How often people greeted each other | The number of cars ; The width of the streets ; The opening hours of shops

C 3 two methods of dating a boat
The age of a wooden boat can be read from its timber or from its tar, and the two do not always agree.
Tree rings give the year in which the oak was cut, sometimes to the exact season, but shipbuilders often stored planks or took them from older vessels.
The tar between the planks was fresh when it was applied, so it dates the building itself, though only to within about fifty years.
The first clock is precise about the wrong event, the second vague about the right one.
= Tree rings and tar each have a strength and a weakness as ways of dating a boat.
- Tar is a more accurate clock than tree rings in every respect.
- Shipbuilders preferred old wood because it was stronger.
- The age of wooden boats cannot be determined.
? why can tree rings be misleading? | The wood may be much older than the boat | Oak has no clear rings ; Tar destroys the rings ; The rings show only the season
? what is the disadvantage of tar? | It gives only a rough date | It was applied many years after the building ; It is found only in new boats ; It shows when the tree was cut

S 1 a woman who photographed snow
As a child, Nora Bell was told that no two snowflakes are alike, and she wanted to see for herself.
At fifteen she joined a camera to a microscope in a cold barn and, after a year of failures, photographed her first crystal.
Over the next forty winters she took more than five thousand pictures.
Scientists later used them to show how temperature shapes a snowflake.
= Bell's curiosity as a child led to photographs that later helped science.
- Bell proved that some snowflakes are exactly alike.
- Bell became a scientist at the age of fifteen.
- Photographs of snow are difficult to sell.
? where did Bell work? | In a cold barn | In a university laboratory ; On a mountain ; In a photographer's studio
? how did scientists use her pictures? | To study how temperature affects the form of crystals | To predict heavy snow ; To improve microscopes ; To teach children about winter

S 1 a runner who became an inventor
Davi Moreira ran marathons until a knee injury ended his career at twenty-six.
In the hospital he noticed that his crutches slipped on wet floors, and he glued pieces of an old running shoe to their tips.
Other patients soon asked him for the same.
Today his small factory makes half a million crutch tips a year.
= An injury that ended one career led Moreira to start another.
- Moreira returned to running after he left the hospital.
- Running shoes are dangerous on wet floors.
- Most hospitals have slippery floors.
? what problem did Moreira notice? | His crutches slipped | His shoes were too old ; His knee did not heal ; The hospital had no crutches
? what did he use for his first improved crutches? | Parts of a running shoe | A bicycle tire ; A piece of carpet ; Glue and sand

S 2 a mathematician who wrote for children
Sofia Lindgren published forty papers on the geometry of curved surfaces, which perhaps two hundred people in the world could follow.
In 1981 her niece asked her what she did all day, and Lindgren found that she could not answer.
She spent the next year writing a picture book about an ant who tries to walk straight on a ball.
It has been translated into twenty-six languages, and Lindgren used to say that it was the hardest proof she ever wrote.
= A child's question led a mathematician to explain her field in a picture book.
- Lindgren regretted having become a mathematician.
- Lindgren's papers were less important than her book.
- Picture books are more difficult to translate than papers.
? what made Lindgren write the book? | She could not explain her work to her niece | Her papers were rejected ; A publisher asked her for it ; She wanted to earn money
? what did Lindgren mean by “the hardest proof”? | Explaining an idea simply was very difficult | The book contains a long calculation ; The book took forty years to write ; The ant's path cannot be calculated

S 2 a cook who changed hospital food
When Benoît Carel left a famous restaurant in 1998 to cook for a hospital, colleagues thought that he had lost his mind.
In his first week he walked through the wards at the end of dinner and counted what came back: almost half of the food was untouched.
He threw out the fixed menu, asked patients each morning what they felt like eating, and cooked in small portions.
Waste fell by two thirds, and doctors reported that patients were going home sooner.
= By listening to patients, Carel reduced waste and may have helped them recover.
- Carel was dismissed from a famous restaurant.
- Hospital food is cheaper than restaurant food.
- Patients should be given larger portions.
? how did Carel find out that there was a problem? | He counted the food that was not eaten | He read letters from patients ; Doctors complained to him ; He ate in the hospital himself
? what did he do each morning? | Asked the patients what they wanted to eat | Counted the patients ; Wrote a fixed menu ; Visited a restaurant

S 3 a translator who refused to sign
For thirty years the translator known only as “M.” sent her publisher faultless versions of the most difficult novels of her time, and never once allowed her name on a cover.
Readers imagined modesty; rivals suspected a trick to make herself interesting.
The truth appears in a letter found after her death: her first translation, which she had signed, contained an error that made a gentle character seem cruel, and it had been quoted in schools ever since.
She went on working, the letter says, “in order to owe the dead a little less”.
= The translator stayed anonymous because of guilt over an early mistake.
- The translator wanted to make herself more famous.
- The translator's later work contained many errors.
- The publisher did not allow the translator to sign her work.
? what was wrong with the first translation? | It changed the impression of one character | It was never printed ; It was signed with a false name ; It was copied from a rival
? how did rivals explain her anonymity? | As a way of attracting attention | As a sign of modesty ; As the publisher's decision ; As a result of illness

S 3 a geologist who trusted a shepherd
Young Amara Diallo arrived in the highlands in 1964 with a map, a hammer and a theory that the valley had been carved by a river.
A shepherd who rented her a mule remarked that rivers do not leave scratches on the top of a ridge, and took her to see them.
Diallo looked for a whole day, threw away the theory, and spent the next nine years showing that the valley had been filled with ice.
In the acknowledgments of her book the shepherd's name comes first, before those of her professors.
= A local man's observation led Diallo to give up her theory and find a better one.
- Diallo's professors disagreed with her conclusions about the ice.
- Shepherds know more about geology than scientists do.
- The valley in the highlands was carved by a river.
? what did the shepherd show Diallo? | Scratches high on a ridge | An old river bed ; A piece of ice ; A map of the valley
? what does the order of names in the book suggest? | Diallo valued the shepherd's help highly | The names are in alphabetical order ; The shepherd paid for the book ; The professors refused to be named

F 1 a boy waiting at a station
Timur had counted the tiles of the platform twice by the time the clock showed six.
Every time a train slowed down, he stood up, pulled his jacket straight, and then sat down again.
In his pocket was the letter in which his father had written “Friday”, and he touched it now and then, as if the word could have changed.
When the lamps were lit, the station master brought him a cup of tea and said nothing.
= Timur waits anxiously for his father, who has not arrived.
- Timur is bored because he travels by train every day.
- Timur is afraid of the station master.
- Timur wants to leave home without telling anyone.
? what does Timur do whenever a train slows down? | He gets up and tidies his jacket | He runs along the platform ; He reads the letter aloud ; He counts the tiles
? what does the station master's action suggest? | He feels sorry for the boy | He wants the boy to leave ; He knows when the train will come ; He is angry with the boy

F 1 a girl's first day at a bakery
At five in the morning the bakery was already warm, and flour hung in the air like fog.
Aru burned the first tray, dropped the second, and waited for someone to shout.
Mrs. Osei only picked up a black roll, broke it open, and looked inside with interest.
“Well,” she said, “now you know what too long looks like.”
= An experienced baker treats a beginner's mistakes calmly.
- Aru decides to give up her job.
- Mrs. Osei blames Aru for wasting flour.
- The bakery sells burned rolls.
? what did Aru expect after her mistakes? | To be shouted at | To be praised ; To be sent home with bread ; To be helped by other workers
? what does Mrs. Osei's remark mean? | The mistake has taught Aru something | The rolls are good enough to sell ; Aru should buy a clock ; Aru has worked too long

F 2 an old pianist and her piano
The movers asked Mrs. Varga where she wanted the piano, and she pointed to the wall without looking at it.
For a week it stood there with its lid closed, and she dusted it every morning as one dusts a cupboard.
On the eighth day the girl upstairs began to practice, stumbling again and again over the same four notes.
Mrs. Varga put down her cloth, opened the lid, and played the four notes slowly, once, toward the ceiling.
= Hearing a girl practice moves a woman to touch the piano she has been avoiding.
- Mrs. Varga is annoyed by the noise from upstairs.
- Mrs. Varga bought the piano for the girl upstairs.
- Mrs. Varga does not know how to play the piano.
? how does Mrs. Varga treat the piano in the first week? | Like an ordinary piece of furniture | Like a precious treasure ; Like a toy for guests ; Like something she wants to sell
? why does she play the four notes? | To show the girl how they should sound | To ask for silence ; To test whether the piano is broken ; To impress the movers

F 2 two brothers and a field
My brother and I had not spoken since the funeral, though our fields lay side by side and we saw each other every day.
In April I found that somebody had plowed the wet corner of my land, the one my tractor always sinks into.
The lines were straight and deep, the way our father used to make them, and only one other man alive had learned it from him.
That evening I left a jar of honey on the fence and went indoors before I could change my mind.
= Without a word, two brothers take the first steps toward making peace.
- The narrator is angry that someone has used his land.
- The narrator does not know who plowed his field.
- The brothers quarrel over a jar of honey.
? how does the narrator know who did the plowing? | By the way it was done | He saw his brother at work ; A neighbor told him ; His brother left a note
? what does “before I could change my mind” suggest? | The gesture is not easy for the narrator | The narrator is in a hurry to have dinner ; The narrator needs the honey himself ; The narrator is afraid of the dark

F 3 a clerk who receives a promotion
When the director announced his promotion, Anton Lisov thanked him, shook the hands that were held out to him, and returned to his desk by the window.
He noticed, as he had every day for nineteen years, the crack in the pane that ran from corner to corner like a river on a map.
The new office, they had told him, had no window, but it did have a door.
He sat for some time with his hand on the cold glass, following the river to the sea.
= Anton's promotion makes him feel the loss of something he has grown fond of.
- Anton is delighted to receive an office with a door.
- Anton is afraid that the broken window will be blamed on him.
- Anton plans to leave the company and travel by river.
? what does the crack in the glass remind Anton of? | A river on a map | A door ; A spider's web ; A signature
? what does his behavior after the announcement suggest? | He is polite but inwardly unmoved by the honor | He is angry with the director ; He did not understand the news ; He had asked for the promotion many times

F 3 a guest at a family dinner
Everyone at the table agreed that the soup was excellent, and Clara, who had found a small stone in hers, agreed too.
She slid the stone under her tongue and listened to her future mother-in-law describe how the beans were sorted by hand, one by one, as they had been in her own mother's kitchen.
“You must find it old-fashioned,” said the old woman.
“Not at all,” said Clara carefully, and it was the truest thing she could manage with a stone in her mouth.
= Clara hides a small fault in the meal so as not to hurt her hostess.
- Clara dislikes old-fashioned cooking and says so.
- Clara wants to learn how to cook the soup.
- Clara's hostess put the stone into the soup on purpose.
? why does Clara say nothing about the stone? | She wants to spare the old woman's feelings | She does not notice it ; She thinks it is part of the recipe ; She is too angry to speak
? why is the description of the beans ironic? | The careful sorting has missed a stone | Clara sorted the beans herself ; The soup contains no beans ; The old woman dislikes her mother's kitchen

B 1 whether goldfish can learn
People often say that a goldfish forgets everything after three seconds.
Student Tariq Aziz rang a small bell each time he fed his goldfish.
After two weeks the fish swam to the surface as soon as they heard the bell, even when there was no food, and they still did so a month later.
Whatever a goldfish forgets, it does not seem to forget dinner.
= A simple experiment suggests that goldfish can remember things for weeks.
- Goldfish should be fed twice a day.
- Goldfish can hear better than other fish.
- A goldfish forgets everything after three seconds.
? what did the fish do after two weeks? | They came to the surface when the bell rang | They stopped eating ; They hid when they heard the bell ; They rang the bell themselves
? how long did the memory last at least? | A month | Three seconds ; One day ; A year

P 1 how a town saved its old trees
The lime trees on the main street of Velden were dying, because salt used on icy roads in winter was getting into their roots.
Washing the soil helped for a few weeks only.
Then a schoolgirl suggested using coarse sand in place of salt.
Three winters later the trees are green again, and no more people slip than before.
= Replacing salt with sand saved the trees of a town.
- Trees should not be planted along streets.
- Sand is more expensive than salt.
- Winters in Velden have become warmer.
? what was harming the trees? | Road salt | A lack of water ; Insects ; The traffic
? what does the text say about safety? | The number of people who slip has not grown | More people slip than before ; Nobody walks there in winter ; The street is closed when there is ice

G 1 how plants defend themselves
Plants cannot run away, but they are not helpless.
When a caterpillar bites a tobacco leaf, for instance, the plant gives off a smell that attracts wasps.
The wasps attack the caterpillar, and the rest of the plant is saved.
A plant under attack can, in a way, call for help.
= Plants can protect themselves, as tobacco does by attracting the enemies of its attackers.
- Wasps are dangerous for tobacco plants.
- Caterpillars prefer tobacco to other plants.
- Plants can move faster than people think.
? what does the smell do? | It brings wasps to the plant | It kills the caterpillar ; It warns people ; It makes the leaf bitter
? what happens to the caterpillar? | It is attacked by wasps | It turns into a wasp ; It moves to another leaf ; It eats the whole plant

M 1 why sea stones are round
Why are the stones on a beach round, while those on a mountain have sharp edges?
Many children guess that round stones come from a different kind of rock.
Yet the same rock is found in both places, and only on the beach is it rolled back and forth by the waves.
Each time the stones hit one another, they lose a little of their edges.
= Waves make beach stones round by rolling them against one another.
- Beach stones are made of softer rock than mountain stones.
- Mountain stones are younger than beach stones.
- Children know little about geology.
? what is the same for both kinds of stones? | The kind of rock | The shape ; The size ; The age
? what removes the edges? | The stones hitting one another | The salt in the water ; The heat of the sun ; The wind

C 1 two ways to cook rice
In the north of the country rice is cooked in a lot of water, which is then poured away.
In the south it is cooked in just as much water as it can take up.
The northern way is quick and hard to get wrong; the southern way needs attention but keeps more of the vitamins.
Cooks on both sides agree on one point only: the other method is a waste.
= The two regions cook rice in different ways, each with its own advantage.
- The southern way of cooking rice is easier than the northern way.
- Rice grown in the north contains more vitamins.
- Cooks in the south do not like rice.
? what is an advantage of the northern method? | It is fast and simple | It saves water ; It keeps more vitamins ; It makes the rice sweet
? about what do the cooks agree? | That the other method is a waste | That both methods are good ; That rice needs salt ; That vitamins are not important

F 1 an old man and a phone
For his seventieth birthday Dastan received a phone that could do everything, and he put it in the drawer with the spoons.
“It rang yesterday,” his wife said after a week.
“I know,” said Dastan. “I was eating soup.”
On Sunday, when his granddaughter called from the city for the third time, he dried the phone carefully with a kitchen towel and sat down with it by the window.
= Dastan has no interest in his new phone until his granddaughter calls on it.
- Dastan is angry that he has received a phone.
- Dastan wants to sell the phone.
- Dastan does not recognize his granddaughter's voice.
? where does Dastan keep the phone at first? | In a drawer with spoons | By the window ; In his pocket ; In a box with other presents
? what does Dastan do before he sits down with the phone? | He dries it with a towel | He eats his soup ; He calls his wife ; He reads the instructions

B 2 whether chewing gum harms concentration
Most teachers forbid chewing gum in class because they believe that it distracts pupils.
Psychologist Lea Hartmann gave gum to half of a group of 120 pupils before a dull listening task of thirty minutes.
In the first ten minutes there was no difference, but toward the end the pupils with gum missed fewer signals than those without.
Hartmann does not recommend gum for every lesson, but she no longer calls it a distraction.
= Chewing gum may help pupils to stay attentive during a long and dull task.
- Chewing gum makes lessons more interesting.
- Pupils without gum heard nothing during the task.
- Teachers should give gum to all pupils.
? when did the groups begin to differ? | Toward the end of the task | In the first minutes ; Before the task began ; On the following day
? what is Hartmann careful not to do? | Recommend gum for every lesson | Describe the result ; Test many pupils ; Use a dull task

P 2 how a museum moved a whale
When the museum of Kelm had to move the skeleton of a blue whale to a new hall, it turned out that the doors were eighty centimeters too narrow.
Taking the skeleton apart had damaged similar ones in other cities, and the director refused to do it.
A carpenter who had built ships then suggested turning the skeleton on its side, as he used to turn hulls, and carrying it out through the roof.
The move took one morning; the preparations had taken seven months.
= Experience from shipbuilding helped a museum to move a skeleton in one piece.
- Museums should have wider doors.
- The skeleton was damaged during the move.
- Carpenters know more about whales than directors do.
? why did the director refuse to take the skeleton apart? | Other skeletons had been damaged in that way | It would have taken too long ; The bones were too heavy ; The carpenter had advised against it
? what does the text say about the time that was needed? | The preparations took far longer than the move | The move took seven months ; The move was delayed by rain ; Nobody knew how long it would take

G 2 how a useful thing can be found by accident
Some of the most useful inventions were answers to questions that nobody had asked.
In 1968 a chemist who was looking for a very strong glue produced a very weak one, which stuck to paper but could be peeled off again.
For years he could not find a use for it, until a colleague who sang in a choir got tired of losing the slips of paper that marked the pages of his songbook.
The glue that did not hold became the small yellow notes found in almost every office.
= A failed glue became a success once somebody found the right use for it.
- Strong glue is less useful than weak glue.
- The chemist wanted to help singers.
- Most inventions are made by accident.
? what was the chemist trying to make? | A very strong glue | A bookmark ; A glue for paper only ; A yellow dye
? what problem did the colleague have? | His bookmarks kept falling out | He had forgotten the songs ; His songbook was too heavy ; He had run out of glue

M 2 why the statues face inland
On a small island in the north, forty wooden figures stand along the shore, and all of them look away from the sea.
Visitors are often told that they were set up to guard the village from enemies, but guards would be expected to look at the water.
Old sailors give a simpler reason: each figure marks a boat that did not return, and it looks the way its crew had wanted to go.
The parish register supports them, for it lists exactly forty lost boats.
= The figures probably stand for lost boats and look toward home.
- The figures were meant to frighten enemies.
- The islanders turned the figures around after a war.
- The parish register contains many mistakes.
? what makes the first explanation doubtful? | Guards would face the sea | The figures are made of wood ; There were no enemies in the north ; The figures are too small
? what does the parish register show? | The number of lost boats equals the number of figures | The figures were carved by sailors ; The village was attacked forty times ; The boats were built on the island

B 3 how readers judge a familiar story
Publishers assume that knowing the end of a story spoils it, and reviewers who reveal an ending are treated almost as criminals.
Psychologist Nils Aker gave 800 readers twelve short stories, half of them introduced by a paragraph that gave away the ending.
For eleven of the twelve, readers who knew the ending rated the story higher than readers who did not.
Freed from the question of what will happen, Aker suggests, a reader can attend to how it happens.
= Knowing how a story ends may increase the pleasure of reading it.
- Reviewers should be punished for revealing endings.
- Readers usually guess the ending of a story.
- Short stories are better than novels.
? how did the two groups of readers differ? | Only one of them had been told the ending | They read different stories ; One group read much faster ; One group consisted of reviewers
? how does Aker explain the result? | Readers can pay attention to the way the story is told | Readers like paragraphs that are easy ; Readers forget the ending at once ; Readers trust reviewers

G 3 how a border can outlive a country
A line that has vanished from the map may go on working in people's heads.
The border between the two halves of Brenn was removed more than thirty years ago, and the deer that once stopped at its fence have been free to cross ever since.
Yet biologists who followed them with collars found that the deer still turn back where the fence used to be, including animals born long after it was gone.
Each generation, it appears, learns from its mother where the world ends.
= A border can continue to shape behavior after it has disappeared, as the deer of Brenn show.
- The fence in Brenn should be built again.
- Deer are afraid of collars.
- Young deer are more curious than their mothers.
? what is surprising about some of the deer? | They avoid a fence that they have never seen | They cross the border every day ; They live without their mothers ; They have learned to open fences
? how did the biologists collect their data? | They followed deer that wore collars | They asked hunters ; They watched an old fence ; They counted deer on maps

C 3 two biographies of one queen
Two biographies of Queen Ysolde appeared in the same spring, and a reader of both might doubt that they describe the same woman.
Harald Finn works from the treaties she signed and finds a cold mind that never gave anything without a price.
Maud Ellery works from her household accounts and finds a person who paid the debts of her servants and bought medicine for a gardener's child.
Neither book is false; each is a portrait of the drawer that its author opened first.
= The biographies differ because their authors relied on different kinds of sources.
- Finn's biography contains more errors than Ellery's.
- Queen Ysolde changed greatly in the course of her life.
- Household accounts are more reliable than treaties.
? what does Ellery find in the accounts? | Signs of the queen's kindness | Proof that the treaties were forged ; The price of the treaties ; Letters to other rulers
? what does the image of the “drawer” refer to? | The sources that each author chose | The furniture of the palace ; A secret that nobody has found ; The queen's private letters

S 2 a pilot who began to paint
For twenty years Helena Ruiz flew cargo across the desert, mostly at night, and she used to say that she had seen nothing but her own instruments.
When a broken radio forced her to land in 1987, she waited two days beside the airplane and watched the color of the sand change from hour to hour.
On her next free day she bought a box of paints.
Her forty pictures of the same dune now fill a whole floor of the museum in her hometown.
= A forced wait in the desert led a pilot to discover the landscape and begin to paint.
- Ruiz became a painter because she was afraid of flying.
- Ruiz painted many different landscapes.
- Broken radios are a serious danger for pilots.
? what did Ruiz see during most of her flights? | Only her instruments | The colors of the sand ; Other airplanes ; The lights of her hometown
? what do her pictures show? | One and the same dune | Airplanes at night ; Forty different deserts ; The museum in her hometown

F 2 a mother and a letter from the army
The letter had come at noon, and by evening everyone in the street knew that it was lying on Zeynep's table unopened.
Neighbors brought bread, and a dish of beans, and looked at the envelope, and did not ask.
“It will say the same thing tomorrow,” Zeynep told them, and she went out to close the chickens in.
Only when the last of them had gone did she wash her hands, as she did before prayer, and sit down.
= Zeynep puts off reading a letter whose contents she fears.
- Zeynep does not know how to read.
- Zeynep is annoyed by her neighbors' questions.
- Zeynep has forgotten about the letter.
? how do the neighbors behave? | They come with food but do not ask about the letter | They open the letter for her ; They stay until morning ; They ask her to read it aloud
? what does the washing of her hands suggest? | The moment is a solemn one for her | Her hands are dirty from cooking ; She wants to go to sleep ; She is not interested in the letter

F 3 a young man at an auction
Ruben had come to the auction to buy back his grandmother's mirror, and he had counted his money four times on the train.
The first bid was already twice what he had.
He found that he had raised his hand all the same, and he kept it up, smiling a little, while the price climbed past him like a staircase in a house where he had once lived.
When the hammer fell, he was the only one in the room who applauded.
= Ruben says goodbye to an object that he cannot afford to buy back.
- Ruben succeeds in buying the mirror.
- Ruben wants to drive up the price for the other buyers.
- Ruben has lost his money on the train.
? when does it become clear that Ruben cannot buy the mirror? | At the very first bid | When he counts his money on the train ; When the hammer falls ; After the auction
? what does the comparison with a staircase suggest? | The mirror is connected with a home that he has lost | The auction takes place in his old house ; The mirror is very tall ; He is tired of climbing stairs
"""
# ---- what each kind of text does ---------------------------------------------
STRUCT = {
 "B": "It states a common belief, describes a study of it, and reports a result that goes against the belief.",
 "P": "It describes a problem, mentions an attempt or idea for dealing with it, and explains the solution that worked.",
 "G": "It makes a general statement and then develops it with one specific example.",
 "M": "It points out something puzzling, rejects one explanation, and presents a better one.",
 "C": "It presents two cases side by side and shows how they differ.",
 "S": "It introduces a person, describes an event that changed the direction of that person's work, and tells what came of it."}
AVOID = {"B": "M", "M": "BP", "P": "MS", "S": "P", "G": "", "C": ""}
MORE = ["It lists several events in order and then predicts what will happen next.", "It makes a recommendation and answers possible objections to it.", "It defines a scientific term and explains how its meaning has changed."]
AIM = {"B": "To present a finding that challenges a common view of {t}", "P": "To explain {t}", "G": "To use an example to make a point about {t}", "M": "To offer an answer to the question of {t}", "C": "To compare {t}", "S": "To tell the story of {t}"}
AIMW = ["To argue that more money should be spent on research into {t}", "To correct a mistake in the author's earlier work on {t}", "To give practical instructions concerning {t}", "To predict how {t} will be seen in the future", "To criticize the people who have written about {t}"]
ROLE = {
 "B": [("It states a belief that the study goes on to question.", ["It sums up the results of the study.", "It gives an example of the study's method.", "It offers the author's own recommendation."]),
       ("It explains how the belief was tested.", ["It gives a reason for accepting the belief.", "It reports the final conclusion of the text.", "It introduces a second, unrelated belief."]),
       ("It reports the result that speaks against the belief.", ["It repeats the belief in different words.", "It describes a mistake made in the study.", "It explains why the study was never finished."]),
       ("It tells what the result led to or may mean.", ["It introduces the belief that is being studied.", "It describes how the observations were made.", "It rejects the result as unreliable."])],
 "P": [("It introduces the problem that the text is about.", ["It presents the solution to the problem.", "It gives an example of a successful idea.", "It compares two solutions."]), None, None,
       ("It describes the effect of the solution.", ["It introduces a new and bigger problem.", "It explains where the idea came from.", "It describes an attempt that failed."])],
 "G": [("It makes a general statement that the rest of the text illustrates.", ["It gives an example of a statement made later.", "It raises an objection to the main idea.", "It describes the result of an experiment."]),
       ("It introduces the specific case that illustrates the general statement.", ["It draws the final conclusion of the text.", "It rejects the general statement.", "It defines a technical term."]), None,
       ("It draws a broader conclusion from the example.", ["It introduces a second example.", "It questions whether the example is true.", "It describes how the example was discovered."])],
 "M": [("It introduces the puzzle that the text tries to solve.", ["It states the answer that the text supports.", "It describes the evidence for an explanation.", "It rejects an older theory."]),
       ("It mentions an explanation that the text does not accept.", ["It gives the explanation that the text supports.", "It restates the puzzle in simpler words.", "It describes the practical use of a discovery."]),
       ("It presents evidence that points to a better explanation.", ["It introduces the puzzle for the first time.", "It lists reasons for accepting the first explanation.", "It changes the subject to a different puzzle."]), None],
 "C": [("It introduces the two cases that will be compared.", ["It describes only the second case.", "It explains which case is better and why.", "It gives the result of a survey."]),
       ("It describes the first of the two cases.", ["It sums up the difference between the cases.", "It describes what both cases have in common.", "It argues against making a comparison."]),
       ("It describes the second case, which differs from the first.", ["It adds a further detail about the first case.", "It explains why the first case is a mistake.", "It introduces a third case."]),
       ("It sums up how the two cases differ.", ["It introduces a new case.", "It shows that the two cases are the same.", "It describes the origin of the first case."])],
 "S": [("It presents the person and the situation before the change.", ["It describes the final result of the person's work.", "It explains why other people disagreed with the person.", "It compares the person with a rival."]), None, None,
       ("It shows the later result of the event.", ["It describes the situation before the change.", "It introduces another person with the same problem.", "It explains what caused the event."])]}
# Sentences whose role differs from the pattern of their kind are left out of the questions about roles.
SKIP = {("how two sisters prepared for the same exam", 2), ("two views of a city street", 0), ("two views of a city street", 1), ("two views of a city street", 2), ("two methods of dating a boat", 1), ("why some melodies stay in the mind", 1), ("what silence does to conversation", 2), ("why an old bell sounds different", 2), ("a translator who refused to sign", 0), ("a woman who photographed snow", 0), ("how animals use light", 3), ("two biographies of one queen", 0), ("why sea stones are round", 2), ("two ways to cook rice", 0), ("two ways to cook rice", 1), ("how a useful thing can be found by accident", 2), ("a pilot who began to paint", 0)}

CARDS = []
for block in TEXTS.strip().split("\n\n"):
    x = block.strip().splitlines(); k, lv, topic = x[0].split(" ", 2); assert len(x) == 11, x[0]
    c = dict(k=k, lv=int(lv), t=topic, s=x[1:5], main=x[5][2:], wrong=[y[2:] for y in x[6:9]], q=[])
    assert x[5][0] == "=" and all(y[0] == "-" for y in x[6:9]) and all(y[0] == "?" for y in x[9:]), x[0]
    for y in x[9:]:
        a, r, w = y[2:].split(" | "); w = [z.strip() for z in w.split(" ; ")]; assert len(w) == 3, y; c["q"].append((a, r.strip(), w))
    CARDS.append(c)
up = lambda s: s[0].upper() + s[1:]
body = lambda c: " ".join(c["s"])
def q(stem, right, wrong, why): return mc(stem, right, wrong, why, once=True)

def main(level):
    cs = [c for c in CARDS if c["lv"] == level]
    def f(R):
        c = R.choice(cs); return q(body(c) + "\n\nWhich choice best states the main idea of the text?", c["main"], c["wrong"], f"The main idea covers the whole text: {c['main'][0].lower() + c['main'][1:] if c['main'].split()[0] in ('A', 'An', 'The', 'Some', 'Trying', 'Two', 'Without', 'Hearing', 'By', 'In', 'Moss') else c['main']} The other choices are not supported by the text or contradict it.")
    return f
def detail(level):
    cs = [c for c in CARDS if c["lv"] == level]
    def f(R):
        c = R.choice(cs); a, r, w = R.choice(c["q"]); hit = {"?": ""}
        return q(body(c) + f"\n\nBased on the text, {a}", r, w, f"The text supports only this choice: {r[0].lower() + r[1:] if not r[:2].isupper() and r.split()[0] not in ('Lena', 'Maya', 'Moreira', 'Holm', 'Lindgren', 'Diallo', 'Mrs.', 'Aru', 'Clara', 'Bell') else r}. Find the sentence that says or shows this. Nothing in the text backs the other choices.")
    return f
def structure(level):
    cs = [c for c in CARDS if c["lv"] == level and c["k"] != "F"]
    def f(R):
        c = R.choice(cs); k = c["k"]; others = [STRUCT[z] for z in STRUCT if z != k and z not in AVOID[k]] + MORE; R.shuffle(others)
        return q(body(c) + "\n\nWhich choice best describes the overall structure of the text?", STRUCT[k], others[:3], f"Give every sentence a short label and compare the labels with the choices. Here they match only this one: {STRUCT[k][0].lower() + STRUCT[k][1:]}")
    return f
def aim(level):
    cs = [c for c in CARDS if c["lv"] == level and c["k"] != "F"]
    def f(R):
        c = R.choice(cs); w = R.sample(AIMW, 3); good = AIM[c["k"]].format(t=c["t"]); far = ("the question of " if c["t"].split()[0] in ("how", "why", "what", "whether") else "") + c["t"]
        return q(body(c) + "\n\nWhich choice best states the main purpose of the text?", good, [x.format(t=far) for x in w], f"Ask what the author does in the whole text. It leads to this idea: “{c['main']}” Only this purpose fits that. Nothing in the text does what the other choices say.")
    return f
def role(level):
    cs = [(c, i) for c in CARDS if c["lv"] == level and c["k"] != "F" for i in range(4) if ROLE[c["k"]][i] and (c["t"], i) not in SKIP]
    def f(R):
        c, i = R.choice(cs); r, w = ROLE[c["k"]][i]; s = list(c["s"]); s[i] = f"<u>{s[i]}</u>"
        return q(" ".join(s) + "\n\nWhich choice best states the function of the underlined sentence in the text as a whole?", r, w, f"Look at what comes before and after the sentence. The plan of the text: {STRUCT[c['k']][0].lower() + STRUCT[c['k']][1:]} The underlined sentence is number {i + 1} of 4 in this plan.")
    return f
for _k in (1, 2, 3):
    tpl(f"rc_main{_k}", _k)(main(_k)); tpl(f"rc_detail{_k}", _k)(detail(_k)); tpl(f"rc_struct{_k}", _k)(structure(_k)); tpl(f"rc_aim{_k}", _k)(aim(_k)); tpl(f"rc_role{_k}", _k)(role(_k))
