"""AP Psychology, part 2: cognition (perception, thinking, two topics on memory, intelligence). English only."""
from .core import *
from .bio_ap import deck1, facts1, terms1
from .env import trend1, an, n_
from .csp import table as md
from .psy import case1, expt1, corr1, keep

# ================= 2.1 perception =================
Y21 = """
perception = the brain organizes and interprets the information of the senses
bottom-up processing = perception that starts with the details of the stimulus itself
top-down processing = perception that is guided by experience and expectations
schema = a mental framework that organizes what we know and shapes what we expect
perceptual set = a readiness to perceive one thing and not another
closure = the tendency to fill in gaps and see a complete figure
figure-ground = the tendency to see an object as separate from its background
proximity = the tendency to group things that are close to each other
similarity = the tendency to group things that look alike
selective attention = focusing on one thing and ignoring the rest
cocktail party effect = hearing one voice, or one's own name, in the noise of many others
inattentional blindness = failing to see something visible because attention is elsewhere
change blindness = failing to notice that something in the scene has changed
binocular cue = the general name for a sign of depth that needs both eyes, such as convergence
retinal disparity = the difference between the images of the two eyes, which shows how near an object is
convergence = the eyes turn inward more strongly when an object is nearer
perceptual constancy = an object seems to keep its size, shape, and color, although its image on the retina changes
apparent movement = we see movement although nothing really moves
"""
terms1("y21_term", 1, Y21)
case1("y21_case", 1, Y21, """
inattentional blindness ^b : A lifeguard counts the children in the pool and does not notice a dog that runs past her. ;; A driver looks for a street sign and does not see a cyclist in front of the car. ;; While counting passes in a ball game, viewers miss a person in a bear costume.
change blindness ^b : In the next shot of a movie the actor's scarf has another color, and no one in the audience notices. ;; While a stranger asks for directions, another person takes the stranger's place, and the pedestrian does not notice. ;; A teacher comes back from a break with different glasses, and the class does not see the difference.
cocktail party effect : In a loud cafeteria Aigerim suddenly hears her name from another table. ;; At a noisy wedding a man follows only the voice of his friend.
perceptual set : After a talk about ghosts a boy takes a curtain for a ghost. ;; A fan who expects a foul sees one, and the fan of the other team does not. ;; A man waits for a phone call and hears his phone ring in the noise of the shower.
perceptual constancy : A door that is being opened still looks like a rectangle, although its image has become a different shape. ;; A friend who walks away does not seem to shrink. ;; A white shirt looks white in the shade as well as in the sun.
apparent movement : Lamps around a sign light up one after another, and the light seems to run. ;; A flip book shows a horse that gallops, although each page is a still picture.
closure : A circle is drawn with a few gaps, and everybody still sees a circle. ;; A logo consists of separate black spots, and people see a panda.
proximity ^p : Twelve dots stand in three close groups of four, and people see three groups and not twelve dots. ;; The names on a poster stand near the pictures, so everyone knows which name belongs to which picture.
similarity ^p : On a field people see two teams because of the color of the shirts. ;; In a grid of crosses and circles at equal distances people see columns of crosses and columns of circles.
figure-ground : In one picture some people see a white vase and others two black faces. ;; A reader sees the black letters and not the white spaces between them.
""", "Which concept explains this best?", "Which situation shows this best: {}?")
DEPTH = """
relative clarity = objects that look hazy seem to be farther away
relative size = of two objects of the same kind, the one with the smaller image seems farther away
texture gradient = a surface looks finer and denser the farther away it is
linear perspective = parallel lines seem to meet in the distance
interposition = an object that covers a part of another one seems nearer
retinal disparity = the two eyes get slightly different images, and the brain compares them
convergence = the eyes turn inward when an object comes close
"""
case1("y21_depth", 2, DEPTH, """
relative clarity : On a misty morning the sharp hill seems near and the blurred one far away. ;; A painter makes the distant mountains pale and blurred.
relative size : A photographer sees two buses of the same model, and the one that looks smaller seems farther away. ;; In a drawing two identical trees have different heights, and the smaller one seems to be in the distance.
texture gradient : In the front of a field single stones can be seen, and toward the horizon they melt into a smooth surface. ;; Near the viewer each flower in the meadow is visible, and farther away there is only a carpet of color.
linear perspective : The rails of a track seem to meet at the horizon. ;; An artist draws the two sides of a road so that they come together at one point.
interposition : A tree hides a part of a house, so the tree must be in front. ;; In a card game one card covers the corner of another and seems to lie on top of it.
retinal disparity : In a 3D cinema each eye gets a slightly different picture. ;; You hold up a finger and close one eye and then the other, and the finger seems to jump.
convergence : A girl follows a pen that is moved toward her nose and becomes cross-eyed. ;; The muscles of the eyes feel tense when you look at the tip of your nose.
""", "Which depth cue is this?", "Which example fits this depth cue: {}?")
case1("y21_way", 3, """
bottom-up processing = perception is built from the details of the stimulus
top-down processing = perception is guided by knowledge and expectations
selective attention = attention is given to one source only
schema = a framework of knowledge shapes what we notice and expect
""", """
bottom-up processing : A child puts together a puzzle without having seen the picture on the box. ;; A woman hears a language for the first time and notices only single sounds. ;; A man tastes an unknown fruit and describes it as sour, soft, and a little salty. ;; A camera program finds edges first, then shapes, and only then a face.
top-down processing : You can read a word in which two letters are missing. ;; A doctor reads the messy handwriting of a colleague, because she knows what the note must be about. ;; A listener understands a song on a bad radio, because he knows the words. ;; After reading the title of an abstract painting, visitors suddenly see a horse in it.
selective attention : A student reads in a loud bus and does not hear the other passengers. ;; A goalkeeper sees only the ball and not the crowd behind the goal.
schema : A man remembers books on the shelves of an office in which there were none, because offices usually have books. ;; A child who knows only house pets calls a fox on the street a dog. ;; A visitor of a restaurant sits down and waits for a menu, because that is how restaurants work.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y21_deck", 2, """
Which cue for depth can be used with one eye closed? | Interposition | Retinal disparity ;; Convergence ;; The comparison of the images of both eyes | Cues that work with one eye are called monocular.
A boy has lost the sight of one eye. Which task becomes harder for him at once? | Judging how near a ball is that flies toward him | Telling red from green ;; Reading large letters ;; Recognizing faces in a photo | He can no longer use retinal disparity and convergence. Monocular cues remain.
Two people see the same unclear picture. One sees a rat and the other a man. Before, the first had looked at animals and the second at faces. What explains the difference? | A perceptual set | Retinal disparity ;; Apparent movement ;; Sensory adaptation | Experience just before the picture created an expectation.
Why is talking on the phone while driving dangerous even when both hands are free? | Attention is limited, and the driver may not see what is right in front of the car | The voice on the phone weakens the eyesight, and the driver sees everything blurred ;; The hands move more slowly when one talks ;; The ears and the eyes share the same nerve | This is inattentional blindness.
What do studies of change blindness show about perception? | We do not notice everything that our eyes see | Our eyes stop working during changes ;; We always notice changes at once if they concern people ;; Only old people miss changes | Without attention a change is not noticed, even if it is large.
The Gestalt psychologists said that the whole is different from the sum of its parts. What does this mean for perception? | We organize separate elements into meaningful groups | We see each element of a picture separately and only later its place ;; We can only see things that are complete ;; We perceive only what we can touch | Closure, proximity, similarity, and figure-ground are examples.
The image of a car on the retina becomes twice as large. What do we perceive? | The car is coming closer | The car is growing ;; The car has changed its color ;; The car stands still | Size constancy keeps the size of the car the same, and we perceive a change in distance.
How can culture influence perception? | People learn through experience what to pay attention to and how to interpret it | The eyes of people in different countries are built differently and react to different light ;; Culture changes the absolute threshold for light ;; Culture has no effect on perception | Expectations and schemas come partly from culture.
Which pair shows the difference between bottom-up and top-down processing correctly? | Data of the senses first; expectations first | Expectations first; data of the senses first ;; One eye; two eyes ;; Hearing; seeing | In everyday life both work together.
A proofreader overlooks the mistake in “the the house”. Why? | Expectations about the sentence guide the reading | The word is below the absolute threshold ;; The letters fall on the blind spot ;; The eyes are not converging | Top-down processing makes us see what should be there.
""")
facts1("y21_fact", 1, "perception", """
+ Perception depends on experience as well as on the senses.
+ Convergence needs both eyes.
+ Linear perspective can be seen with one eye.
+ People can miss large objects when their attention is elsewhere.
+ Expectations can change what a person perceives.
+ The brain groups things that are close to each other.
+ A movie consists of still pictures that seem to move.
+ Nearer objects cause a greater difference between the images of the two eyes.
- Perception is the same for everyone who sees the same picture.
- Interposition works only with two eyes.
- Top-down processing begins with the details of the stimulus.
- We notice every change in front of our eyes.
- A friend who walks away seems to become shorter.
- Selective attention lets us follow all conversations at once.
- Schemas have no influence on what we notice.
- Retinal disparity is a cue that works with one eye.
""")
expt1("y21_expt", 2, """
Researchers randomly assign 120 adults to count the passes in a video of a ball game or just to watch it. In the video a person with an umbrella walks through the scene. Afterward the adults are asked whether they saw anything unusual. | the task during the video | noticing an unexpected event | whether a person reports the umbrella when asked | the adults who just watch | the adults who count the passes | the adults who count see the video on a smaller screen | adults
Researchers randomly assign 80 students to read a story about the sea or a story about a city. Then they show an unclear drawing that can be seen as a fish or as a shoe. | the story that is read first | the perception of the drawing | the word that a student writes under the drawing | = the students who read about the city | the students who read about the sea | the students with the sea story look at the drawing for a longer time | students
""")
trend1("y21_trend", 2, """
In a driving simulator people had to brake when a ball rolled onto the road. Some of them were busy with a second task. | second task | - | none, radio, phone call, text message | drivers who missed the ball | % | 4, 6, 19, 34 | The more attention the second task took, the more often the ball was missed | The drivers missed the ball only without a second task ;; The second task made no difference ;; Listening to the radio was the most dangerous task | Attention is limited, so a visible object may not be perceived | The eyes close when a person speaks ;; The second task makes the image on the retina blurred ;; Drivers lose retinal disparity when they listen | This is inattentional blindness. The image of the ball falls on the retina, but it is not noticed.
Students saw words with missing letters, either alone or within a sentence, and had to read them. | missing letters | - | 0, 1, 2, 3 | words read correctly within a sentence | % | 99, 97, 93, 86 | Even with three missing letters most of the words were read correctly | With one missing letter no word could be read ;; The more letters were missing, the better the words were read ;; The number of missing letters did not matter at all | The meaning of the sentence creates expectations that help perception | The students had seen the words before they were printed ;; The eyes replace the missing letters on the retina ;; Bottom-up processing alone gives the missing letters | This is top-down processing. Knowledge fills in what the senses do not deliver.
""")

# ================= 2.2 thinking =================
Y22 = """
concept = a mental group of similar things, people, or ideas
prototype = the best or most typical example of a category
assimilation = new information is fitted into an existing schema
accommodation = a schema is changed because new information does not fit
algorithm = a step-by-step procedure that guarantees the correct solution
heuristic = the general name for a mental shortcut, which is fast but can be wrong
representativeness heuristic = judging by how well something matches a prototype
availability heuristic = judging how likely something is by how easily examples come to mind
mental set = the tendency to solve a problem in the way that worked before
priming = an earlier experience influences a later response without our noticing it
framing = the way in which information is presented changes the decision
gambler's fallacy = the belief that past random events change the chance of the next one
sunk-cost fallacy = continuing with something only because much has already been invested in it
executive functions = the processes that plan, organize, and control behavior to reach a goal
creativity = producing new and valuable ideas
divergent thinking = thinking that looks for many different answers
convergent thinking = thinking that looks for the one best answer
functional fixedness = seeing an object only in its usual use
"""
terms1("y22_term", 1, Y22)
case1("y22_case", 1, Y22, """
algorithm ^h : To open a lock with three digits, a girl tries all combinations from 000 to 999. ;; A cook follows a recipe exactly, step by step. ;; A student solves an equation with a formula that always works.
representativeness heuristic ^h : A quiet man with glasses loves poetry. People guess that he is a librarian and not a driver, although there are far more drivers. ;; A patient looks young and athletic, so the nurse thinks that he cannot have a heart problem. ;; A tall girl joins the class, and everyone assumes that she plays basketball.
availability heuristic ^h : After news about a plane crash Zarina thinks that flying is more dangerous than driving. ;; After a movie about sharks a family is afraid to swim, although attacks are extremely rare. ;; A man knows three lottery winners from the news and thinks that winning is common.
mental set : A student solves every problem with the same formula, even when there is a much shorter way. ;; A technician always restarts the computer first, because this has always helped, and does not see that the cable is loose.
functional fixedness : A boy needs a screwdriver and does not think of using a coin. ;; Campers have no bottle opener, and nobody notices that the edge of a belt buckle would do.
framing : Meat that is “80% lean” sells better than meat with “20% fat”. ;; More patients agree to an operation when they hear that 95% survive than when they hear that 5% die.
gambler's fallacy : A coin has shown heads five times, and Max is sure that tails must come now. ;; A couple with four sons believes that the next child will almost certainly be a girl.
sunk-cost fallacy : The movie is terrible, but Dana stays to the end because she has paid for the ticket. ;; A company keeps spending money on a failed app, because it has already cost two million.
priming : After a talk about the beach people complete the word S_N_ as SAND and not as SEND. ;; After seeing the color yellow people recognize the word “banana” faster.
""", "Which concept explains this best?", "Which situation shows this best: {}?")
case1("y22_fine", 3, Y22, """
prototype : Asked to name a bird, almost everyone says “sparrow” and hardly anyone “penguin”. ;; People take longer to agree that an olive is a fruit than that an apple is one.
assimilation ^c : A toddler knows cows and calls a horse a cow. ;; A man who knows only cars with engines calls an electric scooter a car.
accommodation ^c : A child learns that not all big animals with four legs are cows, and forms a new idea of “horse”. ;; After meeting a friendly athlete who loves physics, a girl changes her idea of what athletes are like.
divergent thinking ^d : A teacher asks for as many uses for a brick as possible. ;; A team collects fifty ideas for a school party without judging any of them.
convergent thinking ^d : A test question has four choices, and only one is correct. ;; A detective combines all clues to find the single person who could have done it.
executive functions : A student makes a plan for the exam week, puts away the phone, and keeps to the plan. ;; A cook keeps three dishes in mind, sets the order of the steps, and does not let a phone call distract him.
functional fixedness : Shipwrecked people sit on a wooden door and complain that they have no raft. ;; A girl looks for a hammer for an hour, although a heavy stone is lying next to her.
mental set : A chess player always opens in the same way and overlooks an easy win. ;; After ten tasks with addition, a class adds the numbers in the eleventh task too, although it asks for a product.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y22_deck", 2, """
Why do people use heuristics although they can be wrong? | They save time and effort, and they are often good enough | They always give the correct answer ;; They check every possible solution, and so they never miss the best one ;; They work only for mathematical problems | An algorithm is more certain, but often too slow for everyday life.
A fair coin has shown tails seven times in a row. What is the chance of tails on the next toss? | 50% | Less than 50%, because heads are due ;; More than 50%, because tails are in a run ;; It cannot be known without more tosses | The tosses are independent. The opposite belief is the gambler's fallacy.
A woman has spent four years on a degree that she hates. Which reason for going on would be a sunk-cost fallacy? | “I have already invested four years.” | “I need this degree for the job that I want.” ;; “I have begun to like the last courses.” ;; “The last year costs nothing and brings a higher salary.” | Time that has been spent cannot be recovered. Only future costs and benefits should count.
Which question measures divergent thinking? | How many uses can you find for a paper clip? | What is the capital of Brazil? ;; What is 17 times 4? ;; Which of the four words does not fit? | There are many possible answers.
What helps the most against functional fixedness? | Thinking about the properties of an object and not about its name or usual use | Working faster ;; Repeating the solution that worked last time until it works again in the new situation ;; Asking how likely the problem is | A box is not only a container. It can also be a shelf.
Which example shows a mistake caused by the availability heuristic? | People overestimate deaths from accidents that are often in the news | People try every key until one fits ;; People stay in a bad movie because they have paid for the ticket ;; People judge a stranger by how typical he looks for his profession | What comes to mind easily seems to be common.
What is the difference between assimilation and accommodation? | In assimilation the schema stays the same, and in accommodation it changes | In assimilation the schema changes, and in accommodation it stays the same ;; Assimilation occurs only in adults ;; Accommodation means forgetting a schema | Both are ways of dealing with new information.
Which of these supports creativity? | Intrinsic motivation and time to let an idea rest | A strict rule that only one answer is allowed ;; Strong pressure and constant control ;; A strong mental set | Creativity needs divergent thinking, which is easier without pressure.
A doctor says: “This treatment fails in 10 of 100 cases.” Another says: “It helps 90 of 100 patients.” Patients prefer the second doctor's treatment. What does this show? | The framing effect | The gambler's fallacy ;; Functional fixedness ;; A prototype | The facts are the same, and only the wording differs.
Damage to which area would harm executive functions the most? | The prefrontal cortex | The occipital lobes ;; The cerebellum ;; The medulla | Planning, control of impulses, and goal-directed behavior depend on it.
""")
facts1("y22_fact", 1, "thinking and problem solving", """
+ An algorithm guarantees a correct solution if it is followed.
+ A heuristic is faster than an algorithm but can be wrong.
+ A prototype is the most typical example of a category.
+ The same facts can lead to different decisions if they are worded differently.
+ Divergent thinking looks for many answers.
+ Each toss of a fair coin is independent of the earlier tosses.
+ Priming can influence us without our noticing it.
+ Accommodation changes a schema.
- A heuristic always gives the correct solution.
- An algorithm is a guess based on how typical something is.
- After five losses the chance of winning in the next round is higher.
- Money that has been spent is a good reason for going on with a bad plan.
- Convergent thinking looks for as many answers as possible.
- Functional fixedness helps people to find new uses for objects.
- Framing changes the facts and not the wording.
- A mental set always makes problem solving faster.
""")
expt1("y22_expt", 2, """
Researchers randomly assign 160 shoppers to see a yogurt with the label “95% fat-free” or the label “5% fat”. Each shopper rates how healthy the yogurt is from 1 to 10. | the wording of the label | the judgment about how healthy the yogurt is | the rating on a scale from 1 to 10 | = the shoppers who see “5% fat” | the shoppers who see “95% fat-free” | the shoppers with “95% fat-free” also taste the yogurt | shoppers
Researchers randomly assign 60 students to get a candle and a box full of pins or a candle with the pins next to the empty box. They must fix the candle to the wall. The time is measured. | the way in which the box is presented | problem solving | the number of minutes until the candle is fixed to the wall | = the students who get the box full of pins | the students who get an empty box | the students with the empty box work in pairs | students
""")
trend1("y22_trend", 2, """
People estimated how many of 1000 deaths are caused by different events. The table shows how many times too high the estimates were. | cause of death | - | heart disease, diabetes, tornado, plane crash | estimate divided by the true number | - | 0.5, 0.6, 21, 34 | Rare and dramatic causes were strongly overestimated | Common diseases were overestimated the most ;; All causes were estimated correctly ;; The estimates were too low for every cause | Dramatic events are in the news, and examples of them come to mind easily | People know exactly how often each cause occurs ;; Diseases are less dangerous than people think ;; People used an algorithm for their estimates | This is the availability heuristic. A value below 1 means that the cause was underestimated.
Students had to find a use for a tool that is not the usual one. Before that, some of them had used the tool several times in the usual way. | number of usual uses before | - | 0, 2, 4, 8 | students who found a new use in five minutes | % | 62, 48, 35, 24 | The more often the students had used the tool in the usual way, the less often they found a new use | The students with the most experience found the most new uses ;; The number of earlier uses had no effect ;; Only students without experience failed | Experience with the usual use makes people see only this use | The tool becomes weaker every time it is used ;; The students forget how the tool looks ;; Experience always makes problem solving faster | This is functional fixedness.
""")

# ================= 2.3 kinds of memory and encoding =================
Y23 = """
explicit memory = memory of facts and events that we recall consciously
episodic memory = memory of events from one's own life
semantic memory = memory of general facts and knowledge
implicit memory = all memory that influences us without conscious recall, including skills
procedural memory = memory of skills, such as riding a bicycle
prospective memory = remembering to do something in the future
long-term potentiation = a connection between neurons becomes stronger through frequent use
sensory memory = the very brief storage of everything that the senses take in
iconic memory = a visual image that lasts for a fraction of a second
echoic memory = the sound of something just heard, which lasts for a few seconds
working memory = the active processing of a small amount of information that we need right now
phonological loop = the part of working memory that repeats sounds and words
visuospatial sketchpad = the part of working memory that holds pictures and places
central executive = the part of working memory that directs attention
automatic processing = encoding without effort or intention
effortful processing = encoding that needs attention and practice
structural encoding = attention to how a word looks, the shallowest level of processing
phonemic encoding = attention to how a word sounds
semantic encoding = attention to the meaning of a word, the deepest level of processing
"""
terms1("y23_term", 1, Y23)
case1("y23_kind", 1, Y23, """
episodic memory : Asel remembers the smell of the cake at her seventh birthday party. ;; A man recalls how he met his wife at a bus stop. ;; A witness tells the police what he saw on Monday evening.
semantic memory : A student knows that Paris is the capital of France, but not when she learned it. ;; A man knows that whales are mammals. ;; A girl can say what the word “triangle” means.
procedural memory : After ten years without practice Anton can still ride a bicycle. ;; A pianist's fingers find the keys, although she cannot explain how. ;; A patient with amnesia gets better at a puzzle every day, although he does not remember having done it.
prospective memory : Lena remembers that she has to call the dentist at four. ;; On the way home a father thinks of buying milk, as he had planned in the morning. ;; A patient does not forget to take a pill before going to bed.
iconic memory : After a flash of lightning you see the landscape for a moment although it is dark again. ;; A child writes a name in the dark with a sparkler, and for an instant the whole word can be seen.
echoic memory : “What did you say?” asks Tim, and before his sister repeats it he knows the answer. ;; A student was not listening, but he can still repeat the last three words of the teacher.
""", "Which kind of memory is this?", "Which situation fits this kind of memory best: {}?")
case1("y23_encode", 2, """
method of loci = items are linked with places along a familiar route
chunking = single pieces are combined into larger meaningful units
spacing effect = learning in several short sessions works better than in one long session
structural encoding = attention to how a word looks
phonemic encoding = attention to how a word sounds
semantic encoding = attention to what a word means
primacy effect = the first items of a list are remembered well
recency effect = the last items of a list are remembered well
""", """
method of loci : To learn a speech, Ruslan imagines each point in a different room of his house. ;; A girl remembers a shopping list by placing each thing in her mind on the way to school.
chunking : A girl remembers 149217761945 as three famous years: 1492, 1776, 1945. ;; An experienced chess player sees groups of pieces, and not thirty single ones. ;; A phone number is written in groups of three digits.
spacing effect : Kate learns vocabulary for 20 minutes on six days and remembers more than her friend, who studied for two hours on one day. ;; A teacher repeats the topic after a day, after a week, and after a month.
structural encoding ^l : A student checks whether a word is printed in capital letters. ;; A person counts how many letters with a round shape a word has.
phonemic encoding ^l : A student checks whether a word rhymes with “train”. ;; A learner says a foreign word aloud and listens to its sound.
semantic encoding ^l : A student asks whether a word fits into a sentence. ;; A student explains a new term with an example from her own life.
primacy effect ^s : Of twenty new names a teacher remembers best the ones that she heard first. ;; A week after reading a long list, a boy knows only the first words.
recency effect ^s : Right after hearing a list, a girl begins by naming the last three words. ;; A judge remembers the last singer of the evening best, just after the show.
""", "Which concept does this show?", "Which example fits this concept: {}?")
case1("y23_fine", 3, Y23, """
phonological loop : A man repeats a phone number in his mind until he has dialed it. ;; While a student reads a sentence, she keeps its beginning in her “inner ear”.
visuospatial sketchpad : A driver imagines the map while looking for the right street. ;; A girl turns a piece of furniture in her mind to see whether it will fit through the door.
central executive : A student switches between listening to the teacher and writing notes, and decides what deserves attention. ;; While cooking, a man stops thinking about the soup for a moment in order to answer a question, and then goes back to it.
automatic processing ^p : A woman knows what she had for breakfast, although she never tried to remember it. ;; While reading, a student notices without effort that the picture was at the top of the left page.
effortful processing ^p : A boy repeats twenty irregular verbs with flash cards. ;; An actor works on his lines for hours.
long-term potentiation : After many lessons the connections between certain neurons become stronger and fire more easily. ;; A drug blocks the strengthening of synapses in rats, and the rats no longer learn the maze.
implicit memory ^i : A man feels uneasy in a dentist's office and cannot say why. He has forgotten the painful treatment of his childhood.
semantic memory ^i : After an accident a woman no longer knows who came to her wedding, but she can still explain what a wedding is.
""", "Which concept fits this best?", "Which situation fits this concept best: {}?")
deck1("y23_deck", 2, """
According to the multi-store model, what happens to most information in sensory memory? | It is lost within a moment, because we pay no attention to it | It moves to long-term memory without any effort on our part ;; It is stored for about a week ;; It becomes procedural memory | Only what we attend to gets into short-term or working memory.
Which of these tasks leads to the best memory for a word? | Deciding whether the word describes you | Counting the vowels in the word ;; Checking whether the word rhymes with “tree” ;; Noticing the color of the print | Deep processing, which uses meaning and one's own life, works best.
What does research on the spacing effect advise before an exam? | Several short sessions over many days | One long session the night before ;; Reading the same page ten times in a row ;; Learning only in the last hour | Massed practice feels good but is forgotten sooner.
A patient cannot form new memories of events, but he learns to draw while looking in a mirror. What does this show? | Explicit and implicit memory rely on different parts of the brain | He only pretends to forget ;; Skills are stored in the eyes ;; All kinds of memory depend on the hippocampus in the same way | The hippocampus is needed for explicit memory. Skills depend on other areas, such as the cerebellum.
Why is it hard to listen to a talk and read a different text at the same time? | Both need the phonological loop, which has a limited capacity | Sounds and pictures share one sensory receptor ;; Long-term memory has room for one topic only, and it is full very quickly ;; Reading is an implicit memory | Two tasks with words disturb each other more than a task with words and one with pictures.
Which statement about the capacity of short-term memory is correct? | It holds only a few items at a time, unless they are grouped | It is unlimited ;; It holds all impressions of a day, unless they are unpleasant ;; It holds exactly one item | Chunking makes each item larger and so increases the amount.
What does the serial position effect predict for a list of 15 words that must be recalled right away? | The words in the middle are remembered worst | The words in the middle are remembered best ;; All words are remembered equally well ;; Only the longest words are remembered | The beginning profits from rehearsal, and the end is still in working memory.
After the list the participants count backward for 30 seconds before they recall it. Which part of the serial position curve suffers the most? | The recency effect | The primacy effect ;; The words in the middle ;; None, because the words are in long-term memory | The last words were still in working memory, and counting pushes them out.
Which example shows a mnemonic device? | Remembering the order of the planets with the first letters of a funny sentence | Reading a text about the planets twice on the evening before the exam ;; Forgetting a name at a party ;; Recognizing a friend in a crowd | Mnemonics link new information with something that is easy to remember.
What is the biological basis of learning, according to research on long-term potentiation? | Synapses that are used together often become stronger | New information is stored in the blood ;; Each memory creates a new lobe of the brain ;; Neurons that have learned something stop firing afterward | Stronger connections make it easier for a neuron to activate the next one.
""")
facts1("y23_fact", 1, "memory and encoding", """
+ Procedural memory is a kind of implicit memory.
+ Episodic memory stores events from a person's own life.
+ Deep processing leads to better memory than shallow processing.
+ Several short sessions work better than one long session.
+ Working memory can hold only a small amount of information.
+ Iconic memory lasts less than a second.
+ Chunking increases the amount that can be kept in mind.
+ The hippocampus is important for new explicit memories.
- Semantic memory stores skills such as swimming.
- Sensory memory lasts for several days.
- Looking at the shape of the letters is the deepest level of processing.
- Cramming in one night gives the best memory after a month.
- Short-term memory has no limit.
- Echoic memory stores pictures.
- The middle of a list is remembered best.
- Implicit memory needs conscious recall.
""")
expt1("y23_expt", 2, """
Researchers randomly assign 90 students to study 30 words in one session of an hour or in four sessions of 15 minutes. A week later all of them take the same test. | the schedule of study | memory for the words | the number of words recalled after a week | the students who study in one session | the students who study in four sessions | the students with four sessions get easier words | students
Researchers randomly assign 72 adults to count the letters of each word or to rate how pleasant each word is. Then they ask for as many words as possible, without a warning. | the task with the words | recall | the number of words that a person writes down | the adults who count letters | the adults who rate the meaning | the adults who rate the meaning see each word for twice as long | adults
Researchers randomly assign 64 students to learn a list with the method of loci or by repeating it aloud. The next day they count the words that each student remembers. | the learning strategy | memory | the number of words remembered the next day | the students who repeat the list aloud | the students who use the method of loci | the students with the method of loci have more sleep that night | students
""")
@tpl("y23_serial", 2)
def _(R):
    p = [R.randint(84, 95), R.randint(74, 82), R.randint(60, 68), R.randint(42, 48), R.randint(34, 40), R.randint(28, 33), R.randint(27, 32), R.randint(34, 41), R.randint(52, 60), R.randint(74, 82), R.randint(88, 97)]; w = R.randrange(5); d = R.random() < .5
    if d: p[7:] = [R.randint(26, 32) for _ in range(4)]
    x = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 20]; i = R.choice([0, 3, 5, 9 if not d else 1])
    s = "People heard a list of 20 words and then recalled as many as they could" + (", after counting backward for 30 seconds" if d else " right away") + ".\n\n" + md(["position in the list"] + [str(a) for a in x], [["recalled by, %"] + [str(a) for a in p]]) + "\n\n"; k = f"y23s{w}{p[0]}{p[3]}{d}"
    if w == 0: return mc(s + "Which effect do the first positions show?", "The primacy effect", ["The recency effect", "The spacing effect", "The testing effect"], "The first words are rehearsed the most and get into long-term memory.", key=k)
    if w == 1 and not d: return mc(s + "Which effect do the last positions show?", "The recency effect", ["The primacy effect", "The spacing effect", "The method of loci"], "The last words are still in working memory when recall begins.", key=k)
    if w == 1: return mc(s + "The last words are not remembered better than the middle ones. Why?", "Counting pushed them out of working memory", ["They were pronounced too quietly", "They had already entered long-term memory", "The list was too short for a serial position effect"], "Without the delay the last words would still be in working memory. This is why the recency effect disappears.", key=k)
    if w == 2: return mc(s + "What would happen to the results if the words were read much more slowly?", "The first and middle words would be recalled better, because there is more time for rehearsal", ["The last words would be forgotten completely", "All words would be recalled equally badly", "Only the words in the middle would be lost"], "More time means more rehearsal, and so more words get into long-term memory.", key=k)
    if w == 3: return mc(s + f"How much better was the word in position {x[i]} recalled than the word in position 13?", f"By {p[i] - p[6]} percentage points" if p[i] > p[6] else None, [f"By {abs(p[i] - p[6]) + 10} percentage points", f"By {p[i]} percentage points", f"By {p[i] + p[6]} percentage points"], f"${p[i]} - {p[6]} = {p[i] - p[6]}$.", key=k + str(i)) if p[i] > p[6] else None
    return mc(s + "Which advice for students follows from these data?", "Repeat the middle of a list separately", ["Learn only the last part of a list", "Put the most important things in the middle", "Never learn more than one thing a day"], "The words in the middle are recalled worst, so they need additional practice.", key=k)

# ================= 2.4 storage, retrieval, forgetting =================
Y24 = """
maintenance rehearsal = repeating information again and again to keep it in mind
elaborative rehearsal = linking new information with its meaning and with what we already know
autobiographical memory = the memory of one's own life
retrograde amnesia = loss of memories from before an injury
anterograde amnesia = inability to form new memories after an injury
infantile amnesia = adults cannot remember the first years of their life
recall = retrieving information without hints
recognition = identifying the correct information among several possibilities
context-dependent memory = retrieval is easier in the place where we learned
state-dependent memory = retrieval is easier in the same physical state as during learning
mood-congruent memory = in a certain mood we remember things that fit this mood
testing effect = trying to retrieve information strengthens memory more than reading it again
metacognition = thinking about one's own thinking and learning
encoding failure = we cannot remember something because it never got into long-term memory
proactive interference = old information disturbs the memory of new information
retroactive interference = new information disturbs the memory of old information
tip-of-the-tongue phenomenon = we are sure that we know a word, but we cannot retrieve it at the moment
misinformation effect = wrong information after an event changes the memory of it
source amnesia = we remember something but not where it comes from
"""
terms1("y24_term", 1, Y24)
case1("y24_case", 1, Y24, """
retrograde amnesia ^a : After an accident Oleg does not know what happened in the year before it, but he learns new things without trouble. ;; After a blow to the head a player cannot remember the first half of the game.
anterograde amnesia ^a : After a brain infection a woman remembers her youth, but she introduces herself to her doctor anew every day. ;; Since an operation a man can read the same magazine again and again, as if it were new.
proactive interference ^i : Mia has a new phone number, but she keeps giving people the old one. ;; A man who learned Spanish first keeps using Spanish words when he speaks Italian. ;; In January people write the old year on their letters.
retroactive interference ^i : After learning the names of her new class, a teacher no longer remembers the names of last year's students. ;; Since Ivan learned Italian, he has had trouble remembering the Spanish he learned at school. ;; A boy learned a new password and can no longer think of the old one.
context-dependent memory ^c : In the kitchen Omar forgets what he wanted. Back in his room he remembers it. ;; Divers who learned words under water recall them better under water.
state-dependent memory ^c : A student who drank coffee while learning recalls more after drinking coffee again. ;; People who learned something while tired recall it better when they are tired.
mood-congruent memory ^c : In a sad mood Alia thinks mostly of unhappy events. ;; On a happy day a man remembers all the good moments with his brother.
tip-of-the-tongue phenomenon : “His name begins with an M, and it is short, but I can't think of it!” ;; A woman knows that she knows the title of a song, and it comes to her an hour later.
encoding failure : Nobody in the class can draw the back of a coin, although everybody has used it hundreds of times. ;; A man does not know where he put his keys, because he was on the phone when he put them down.
misinformation effect : Witnesses are asked how fast the cars “smashed” into each other. Later some of them remember broken glass that was not there. ;; After a friend's false story about a party, a girl remembers a cake that never existed.
source amnesia : Kamil tells a joke to the very friend who told it to him. ;; A woman believes that she read a piece of news in a newspaper, but in fact she dreamed it.
""", "Which concept explains this best?", "Which situation fits this concept best: {}?")
case1("y24_study", 2, """
maintenance rehearsal = information is repeated without thinking about its meaning
elaborative rehearsal = information is linked with meaning and with what one already knows
testing effect = retrieving information strengthens memory
metacognition = a person watches and judges his or her own learning
recall = information is retrieved without hints
recognition = the correct information is identified among others
""", """
maintenance rehearsal ^r : Until he finds a pen, a man says an address to himself again and again. ;; A student reads the same definition aloud twenty times without thinking about it.
elaborative rehearsal ^r : To remember that Mount Fuji is 3776 meters high, a girl links the number with her own birthday and the age of her aunt. ;; A student explains natural selection with examples from her grandmother's garden. ;; A learner connects the new word “aquatic” with “aquarium”.
testing effect : A group that answers questions after reading knows more a week later than a group that reads the text twice. ;; A student covers the page and tries to say what was on it, and remembers it better afterward.
metacognition : Before the exam Samal notices that she understands Chapter 2 but not Chapter 3, and changes her plan. ;; A boy asks himself after each page: “Could I explain this to a friend?”
recall ^t : A question on a test reads: “Name the lobes of the brain.” ;; A witness is asked to describe a thief from memory.
recognition ^t : A witness picks a person out of a row of photos. ;; A question on a test has four choices, and the student finds the familiar one.
""", "Which concept does this show?", "Which example fits this concept: {}?")
case1("y24_fine", 3, Y24 + """
repression = in psychodynamic theory, painful memories are pushed out of consciousness
imagination inflation = imagining an event makes people more certain that it really happened
constructive memory = a memory is rebuilt each time and can change
forgetting curve = most is forgotten soon after learning, and then the loss slows down
""", """
repression : A therapist believes that a patient cannot remember a terrible event because the mind protects itself from it. ;; According to a psychodynamic explanation, a man has pushed a painful memory of childhood out of awareness.
imagination inflation : People picture breaking a window as a child, and later they are more certain that it happened. ;; A girl has imagined so often that she met a famous singer that she begins to remember it as a fact.
constructive memory : Two sisters remember the same vacation differently, and each is sure that she is right. ;; Each time a grandfather tells a story, some details change, and he does not notice it.
forgetting curve : A student forgets half of the new words on the first day, and only a few more in the weeks that follow. ;; A graph of memory falls steeply at first and then becomes almost flat.
infantile amnesia : Nobody remembers his or her first birthday. ;; A man knows from photos that he lived by the sea until he was two, but he has no memory of it.
proactive interference : A tennis player who takes up badminton keeps moving the arm as in tennis.
retroactive interference : After a month of badminton, a tennis player has trouble with the old tennis serve.
""", "Which concept fits this best?", "Which situation fits this concept best: {}?")
deck1("y24_deck", 2, """
Why are multiple-choice questions often easier than questions without choices? | Recognition needs less than recall, because the answer itself is a hint | Recall works only for pictures ;; Recognition uses procedural memory ;; Multiple-choice questions are always about newer material, which is remembered better | The choices serve as retrieval cues.
Two students read a text. One reads it again, and the other writes down what he remembers. A week later the second one knows more. What explains this? | The testing effect | Proactive interference ;; Infantile amnesia ;; The misinformation effect | Retrieval is itself a way of learning.
A witness is completely certain about what she saw. What does research say about her memory? | It can still be wrong, because certainty and accuracy are not the same | It must be correct, because people who are certain have encoded every detail ;; It must be wrong, because witnesses lie ;; It is correct if she tells it many times | Memory is constructive. Questions and talks after the event can change it.
How should the police question a witness in order to avoid the misinformation effect? | With open questions that do not contain details | With questions that suggest the color of the car ;; After the witness has read the newspaper ;; In a group, so that the witnesses agree with each other | Details in the question can become a part of the memory.
A patient with Alzheimer's disease forgets more and more. What is the cause? | Nerve cells die, among them many that use acetylcholine | The ears and the eyes no longer work ;; Too many memories are stored ;; The patient does not sleep enough | The disease destroys brain tissue and disturbs memory first.
A student learns psychology and then sociology on the same evening. Which advice reduces interference? | Sleep or take a longer break between the two subjects | Learn both subjects twice as fast ;; Learn the two subjects at the same time and mix the notes ;; Read both books without a break | Similar material learned close together gets mixed up. Sleep helps to consolidate it.
You cannot think of a name, but when someone says the first letter, it comes back. What does this show? | The memory was stored, and the problem was retrieval | The name had never been encoded into long-term memory ;; The name was deleted from memory ;; The name was in sensory memory | A cue helped. If something was never encoded, no cue can help.
What does the forgetting curve suggest for the time of the first review? | Review soon after learning | Wait a month before reviewing ;; Review is useless, because everything is lost ;; Review only what you have not forgotten | Most is lost in the first hours and days.
Why do psychologists doubt many memories that are “recovered” under hypnosis? | Suggestions can create memories of events that never took place | Hypnosis deletes real memories ;; People in hypnosis are asleep and only dream what they tell ;; Memories cannot be expressed in words | Hypnosis increases certainty, and not accuracy.
A student writes the exam in the same room in which she studied. Which effect can help her? | Context-dependent memory | Retroactive interference ;; Source amnesia ;; Encoding failure | The surroundings act as retrieval cues.
""")
facts1("y24_fact", 1, "storing, retrieving, and forgetting", """
+ Retrieving information strengthens the memory of it.
+ Recognition is usually easier than recall.
+ Retrograde amnesia concerns memories from before the injury.
+ Most forgetting takes place soon after learning.
+ A memory can change each time it is recalled.
+ The same surroundings can help us to remember.
+ Old habits can disturb new learning.
+ Elaborative rehearsal is better for long-term memory than simple repetition.
- A person who is sure about a memory is always right.
- Anterograde amnesia concerns only memories of childhood.
- Recall offers a choice of answers.
- Forgetting is slow at first and then becomes faster and faster.
- Memory works like a video camera.
- Questions after an event cannot change the memory of it.
- In retroactive interference old information disturbs new information.
- Most adults remember the first year of their life.
""")
expt1("y24_expt", 2, """
Researchers show 150 adults a video of a car accident. Then they randomly assign them to questions with the word “hit” or with the word “smashed”. Each adult estimates the speed of the cars. | the verb in the question | the memory of the accident | the estimated speed in kilometers per hour | = the adults who get the word “hit” | the adults who get the word “smashed” | the adults with the word “smashed” saw the video twice | adults
Researchers randomly assign 88 students to read a chapter twice or to read it once and then answer questions without the book. A week later all of them take the same test. | the way of studying | memory for the chapter | the score on the test a week later | the students who read twice | the students who answer questions | the students with questions have already had a course on the topic | students
Researchers randomly assign 60 divers to learn words on land or under water. Later all of them recall the words on land. | the place of learning | recall | the number of words recalled on land | = the divers who learn on land | the divers who learn under water | the divers under water get longer words | divers
""")
trend1("y24_trend", 2, """
Students learned a list of syllables without meaning. At different times later they had to recall them. | time after learning | - | 20 min, 1 h, 1 day, 6 days, 31 days | syllables remembered | % | 58, 44, 34, 26, 22 | Forgetting was fast at first and then slowed down | Forgetting was slow at first and then became faster ;; The same share was lost every day ;; Nothing was forgotten after the first hour | New information is lost quickly unless it is reviewed | The students had never encoded any of the syllables ;; Memories become stronger by themselves ;; The students learned a new list every day | This is the forgetting curve.
Students read a text and then used the same time in different ways. The test took place a week later. | activity after reading | - | nothing, reading again, notes, practice questions | score on the test | % | 38, 47, 55, 68 | The students who answered practice questions remembered the most | The students who read again remembered the most ;; All activities had the same effect ;; Doing nothing was better than taking notes | Retrieving information strengthens memory | Reading again takes more time than answering questions ;; Questions change the content of the text ;; Students who do nothing forget how to read | This is the testing effect.
""")

# ================= 2.5 intelligence =================
Y25 = """
intelligence = the ability to learn from experience, solve problems, and adapt to new situations
general intelligence (g) = one factor that underlies performance on very different mental tasks
multiple abilities = the view that there are several kinds of intelligence that are independent of each other
intelligence quotient = in the original formula, mental age divided by chronological age, times 100
mental age = the age at which an average person reaches the same performance
standardization = the same rules for giving and scoring a test for everybody, with norms from a large group
construct validity = a test really measures the idea, such as intelligence, that it claims to measure
predictive validity = the results of a test forecast later performance
test-retest reliability = the same people get similar scores when they take the test again
split-half reliability = the two halves of a test give similar scores
stereotype threat = the fear of confirming a negative stereotype lowers performance
stereotype lift = awareness that another group is seen negatively raises performance
Flynn effect = average scores on intelligence tests rose over the generations
achievement test = a test of what a person has already learned
aptitude test = a test that predicts what a person will be able to learn
fixed mindset = the belief that abilities cannot be changed
growth mindset = the belief that abilities can develop through effort and good strategies
"""
terms1("y25_term", 1, Y25)
case1("y25_case", 1, Y25, """
predictive validity ^v : Students with high scores on an entrance test also get high grades in their first year. ;; A company checks whether its test for new workers forecasts how well they work a year later.
construct validity ^v : Experts check whether the tasks of a new intelligence test really require intelligence and not only good eyesight. ;; A critic says that a test of creativity measures only knowledge of vocabulary.
test-retest reliability ^r : The same people take a test in March and in May and get almost the same scores. ;; A scale for shyness gives each person a similar result after three weeks.
split-half reliability ^r : Researchers compare the scores on the odd-numbered questions with the scores on the even-numbered ones. ;; The first half of a test gives the same picture of each student as the second half.
standardization : All students get the same instructions and the same time, and their scores are compared with those of a large sample. ;; Before a test is used, it is given to thousands of people, so that everyone knows what an average score is.
stereotype threat : A girl reads before a math test that girls are bad at math, becomes nervous, and does worse than usual. ;; Older people do worse on a memory test after they are reminded of the forgetfulness of the old.
Flynn effect : With the same test young people today would score higher on average than their great-grandparents did. ;; A test from 1950 has to get new norms, because today's average would be too high.
achievement test ^t : At the end of the course a teacher checks what the class has learned about the brain. ;; A final exam in history asks about the topics of the year.
aptitude test ^t : Before a course for pilots a test shows who is likely to learn flying well. ;; A university uses a test to predict how well applicants will do in their studies.
growth mindset ^m : After a bad grade Dias says: “I haven't understood it yet. I'll try another method.” ;; A teacher praises the strategy of a student, and the student takes on harder tasks.
fixed mindset ^m : After a bad grade a boy says: “I'm just not a math person,” and stops studying. ;; A girl avoids hard tasks, because mistakes would show that she is not smart.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
case1("y25_view", 3, """
general intelligence (g) = one factor lies behind all mental abilities
multiple abilities = there are several abilities that are independent of each other
within-group difference = people in the same group differ from each other
between-group difference = the averages of two groups differ
sociocultural influence = poverty, schools, and discrimination influence test scores
""", """
general intelligence (g) : A researcher finds that people who are good with words are usually also good with numbers and figures. ;; A psychologist argues that one number can describe a person's mental ability. ;; The scores on eight very different tests are all correlated with each other.
multiple abilities : A psychologist says that a dancer, a composer, and a mathematician are intelligent in different ways. ;; A man can barely count, but he draws whole cities from memory. ;; A researcher demands that schools test practical and creative skills too, because each of them is an ability of its own.
within-group difference ^g : Among the students of one class the scores range from 80 to 135. ;; Two brothers from the same family have very different scores.
between-group difference ^g : The average of the students in city schools is three points higher than that of students in village schools. ;; A newspaper compares the average scores of two countries.
sociocultural influence : The scores of children rise after their families get enough food and a good school. ;; A question about sailing is easier for children who have been to the sea. ;; Children who were not allowed to go to school get low scores on a test that requires reading.
""", "Which idea does this describe best?", "Which example fits this idea best: {}?")
@tpl("y25_iq", 2)
def _(R):
    c = R.choice([5, 6, 8, 10, 12, 15, 16]); q = R.choice([75, 80, 90, 100, 110, 120, 125, 130, 140, 150]); m = F(q * c, 100); w = R.randrange(3)
    if m.denominator not in (1, 2, 5): return None
    f = "The original formula is $\\text{IQ} = \\frac{\\text{mental age}}{\\text{chronological age}} \\cdot 100$. "; t = f"A child is {c} years old and "
    if w == 0: return an(R, t + f"has a mental age of {n_(m)} years. What is the IQ by the original formula?", q, [F(round(F(c) / m * 100)), q + 10, q - 10, 100 + int(m - c), q + 15], f + f"$\\frac{{{n_(m)}}}{{{c}}} \\cdot 100 = {q}$.")
    if w == 1: return an(R, t + f"has an IQ of {q} by the original formula. What is the mental age?", m, [m + 2, m - 1, m + 1, c, m + 3], f + f"So the mental age is $\\frac{{{q} \\cdot {c}}}{{100}} = {n_(m)}$.", " years")
    if m == c: return None
    return mc(t + f"has a mental age of {n_(m)} years. What does this mean?", f"The child performs like an average child of {n_(m)} years", [f"The child knows {n_(m)} times as much as others", f"The child solved {n_(m)} tasks correctly", f"The child will stop learning at the age of {n_(m)}"], f"The mental age compares the performance with age groups. This child performs like an average {'older' if m > c else 'younger'} child.", key=f"y25m{c}{q}")
@tpl("y25_norm", 2)
def _(R):
    mn, sd = R.choice([(100, 15), (100, 15), (500, 100), (50, 10), (70, 5)]); w = R.randrange(4); k = R.choice([-2, -1, 1, 2]); nm = {(100, 15): "an intelligence test", (500, 100): "an entrance test", (50, 10): "a test of memory", (70, 5): "a test of vocabulary"}[mn, sd]; x = mn + k * sd
    s = f"The scores on {nm} are normally distributed with a mean of {mn} and a standard deviation of {sd}. "; f = "In a normal distribution about 68% of the scores lie within one standard deviation of the mean and about 95% within two. "; pr = {-2: "2", -1: "16", 1: "84", 2: "98"}
    if w == 0: return mc(s + f"What percentage of the people score below {x}?", f"About {pr[k]}%", [f"About {v}%" for v in dict.fromkeys(list(pr.values()) + ["50", "34"]) if v != pr[k]][:4], f + f"The score {x} is {abs(k)} standard deviation{'s' if abs(k) > 1 else ''} {'above' if k > 0 else 'below'} the mean.", key=f"y25n0{x}{sd}")
    if w == 1: return mc(s + f"What percentage of the people score between {mn - abs(k) * sd} and {mn + abs(k) * sd}?", "About 68%" if abs(k) == 1 else "About 95%", ["About 95%" if abs(k) == 1 else "About 68%", "About 34%", "About 50%"], f + f"The interval reaches {abs(k)} standard deviation{'s' if abs(k) > 1 else ''} to each side.", key=f"y25n1{abs(k)}{sd}{mn}")
    if w == 2: return mc(s + f"A person scores {x}. Where does this score lie?", f"{'Two standard deviations' if abs(k) == 2 else 'One standard deviation'} {'above' if k > 0 else 'below'} the mean", [f"{'Two standard deviations' if abs(k) == 2 else 'One standard deviation'} {'below' if k > 0 else 'above'} the mean", f"{'One standard deviation' if abs(k) == 2 else 'Two standard deviations'} {'above' if k > 0 else 'below'} the mean", "Exactly at the mean"], f"$\\frac{{{x} - {mn}}}{{{sd}}} = {k}$.", key=f"y25n2{x}{sd}")
    return mc(s + f"What percentage of the people score above {x}?", f"About {100 - int(pr[k])}%", [f"About {v}%" for v in dict.fromkeys([pr[k], "50", "34", "68", "95"]) if int(v) != 100 - int(pr[k])][:4], f + f"The score {x} is {abs(k)} standard deviation{'s' if abs(k) > 1 else ''} {'above' if k > 0 else 'below'} the mean.", key=f"y25n3{x}{sd}")
deck1("y25_deck", 2, """
A bathroom scale shows 3 kg too much every time. How can this be described in the language of testing? | It is reliable but not valid | It is valid but not reliable ;; It is both reliable and valid ;; It is neither reliable nor valid | The results are consistent, but they do not show the true weight.
Why must a test be standardized? | So that the scores of different people can be compared fairly | So that all people get the same score ;; So that all the questions become equally easy for everyone ;; So that the test needs no norms | Everyone needs the same conditions, and the norms show what is average.
A test on Kazakh history is given to students in Brazil in order to measure their intelligence. What is the main problem? | It lacks construct validity, because it measures knowledge of a certain culture | It cannot be reliable, because students who take it twice will get the same score ;; It is too short for an intelligence test ;; It has too many questions with one answer | A fair test does not depend on experience that only one group has.
Studies find that the differences within a group are larger than the differences between the averages of groups. What follows? | The group tells us little about the ability of one person | Everyone in one group has the same ability ;; The test is not valid ;; The group explains most of the differences between single people | The ranges overlap almost completely.
Average scores rose by many points within a few generations. Why can genes not explain this? | The gene pool does not change so fast, but schools, nutrition, and health do | Genes have no influence on intelligence at all, as studies of twins have shown ;; People used to have a different brain ;; The tests became longer every year | This is the Flynn effect.
How can schools reduce stereotype threat? | By showing that the test is fair and that abilities can grow | By reminding students of the stereotypes before the test ;; By publishing the results of each group ;; By giving each group a different test | The threat appears when a person is reminded of a negative image of the group.
What can intelligence tests in the past teach us? | Their results were misused to discriminate against groups and to limit immigration | They were free of cultural influence and were used only to help weak students ;; Their results were never used outside of schools ;; They measured all abilities of a person | Scores were treated as inborn, although language and schooling influenced them strongly.
What do supporters of a general factor of intelligence point to? | The scores on different mental tests are positively correlated | Some people have one outstanding talent only ;; Every test measures a separate ability that has nothing to do with the others ;; Scores change from day to day | The correlation suggests that something common lies behind the tests.
Which statement fits a growth mindset? | The brain develops when I work on difficult tasks | Talent is all that counts ;; If I have to try hard, it shows that I am not smart ;; Mistakes show that I should stop | This belief helps people to go on after a failure.
A new test gives a person a score of 90 on Monday and 130 on Thursday. What is missing? | Reliability | Predictive validity only ;; The Flynn effect ;; Standard deviation | Without consistent results a test cannot be valid either.
""")
facts1("y25_fact", 1, "intelligence and testing", """
+ A test can be reliable without being valid.
+ Standardized tests are given under the same conditions to everyone.
+ The average score on most intelligence tests is set at 100.
+ Poverty and poor schools can lower test scores.
+ Differences within groups are larger than differences between the averages of groups.
+ An achievement test measures what has been learned.
+ The Flynn effect describes rising average scores.
+ Stereotype threat can lower performance.
- A valid test measures something different from what it claims to measure.
- Reliability means that a test is difficult.
- Group averages show exactly how intelligent each person is.
- Intelligence tests have never been misused.
- The Flynn effect describes falling scores caused by genes.
- An aptitude test checks only what was taught last week.
- People with a growth mindset believe that ability cannot change.
- Split-half reliability compares two different persons.
""")
expt1("y25_expt", 3, """
Researchers randomly assign 200 women to read a text that says that women do worse on a math test, or a text that says that there is no difference. Then all of them take the same test. | the text before the test | performance in math | the number of problems solved correctly | the women who read that there is no difference | the women who read about a difference | the women who read about a difference have less time for the test | women
Researchers randomly assign 140 seventh graders to a course on how the brain grows with practice or to a course on study skills only. They compare the math grades at the end of the year. | the content of the course | progress in math | the grade in math at the end of the year | the students in the course on study skills only | the students in the course on the growing brain | the students in the course on the brain have smaller classes | seventh graders
""")
corr1("y25_corr", 2, """
Researchers compare the intelligence scores of 700 people at the age of 11 with the scores of the same people at the age of 70. They find {r}. | the score at the age of 11 | the score at the age of 70 | 0.64..0.74 | good health throughout life | a higher score in childhood ;; a lower score in childhood | a higher score in old age ;; a lower score in old age
Researchers compare how many books there are in the homes of 800 children with the scores of the children on a reading test. They find {r}. | the number of books at home | the reading score | 0.34..0.52 | the income of the parents | more books at home ;; fewer books at home | a higher reading score ;; a lower reading score
""")
