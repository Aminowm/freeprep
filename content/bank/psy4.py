"""AP Psychology, part 4: social psychology, personality, motivation, and emotion. English only."""
from .core import *
from .bio_ap import deck1, facts1, terms1
from .env import trend1
from .psy import case1, expt1, corr1

# ================= 4.1 attribution and person perception =================
Y41 = """
attribution = the way in which we explain the causes of behavior, our own or that of others
dispositional attribution = behavior is explained by the person's character or ability
situational attribution = behavior is explained by the circumstances
explanatory style = a person's habit of explaining good and bad events in an optimistic or a pessimistic way
actor-observer bias = we explain our own behavior by the situation and that of others by their character
fundamental attribution error = we overestimate the character and underestimate the situation when we judge others
self-serving bias = we explain our successes by our ability and our failures by the circumstances
internal locus of control = the belief that we control what happens to us
external locus of control = the belief that luck, fate, or other people control what happens to us
mere exposure effect = we like something better simply because we meet it often
self-fulfilling prophecy = an expectation leads to behavior that makes it come true
upward social comparison = we compare ourselves with someone who seems better off
downward social comparison = we compare ourselves with someone who seems worse off
relative deprivation = the feeling of being worse off, which comes from the comparison with others
"""
terms1("y41_term", 1, Y41)
case1("y41_case", 1, Y41, """
fundamental attribution error ^f : A man is cut off by a car and thinks: “What a selfish person!” He does not consider that the driver may be on the way to a hospital. ;; A cashier is short with a customer, and the customer thinks that she is rude by nature. Her shift had been going on for eleven hours. ;; A new student hardly speaks, and everybody thinks that he is arrogant. In fact he has just moved and knows no one.
self-serving bias ^f : After an A, Tanya says that she is smart. After a D, she says that the test was unfair. ;; A team wins “because we are strong” and loses “because of the referee”. ;; A driver explains a smooth trip by his skill and an accident by the bad road.
actor-observer bias ^f : “I am late because of the traffic. He is late because he is lazy.” ;; When Mia stumbles, the floor is uneven. When her brother stumbles, he is clumsy.
internal locus of control ^l : “My grade depends on how much I study,” says Arman and makes a plan. ;; A woman who has lost her job takes a course, because she believes that her own steps decide her future.
external locus of control ^l : “It makes no sense to study, the teacher gives grades as he likes,” says a student. ;; A man does not exercise, because he believes that his health is a matter of fate.
mere exposure effect : At first nobody liked the new song. After two weeks on the radio everyone hums it. ;; A student begins to like a stranger whom she sees on the same bus every morning.
self-fulfilling prophecy : A teacher expects much from a girl, gives her more attention and harder tasks, and she really becomes one of the best. ;; A boy believes that nobody will like him at the party. He stands in a corner, looks grim, and in fact nobody talks to him.
upward social comparison ^c : A girl looks at photos of a famous swimmer and decides to train harder. ;; A student sees only perfect vacations of others on the internet and feels that her own life is boring.
downward social comparison ^c : A patient thinks of others who are much sicker, and feels better. ;; After a bad game a player says: “At least I scored more than the substitutes did.”
relative deprivation ^c : A worker was happy with his pay until he found out that his colleagues earn more.
""", "Which concept explains this best?", "Which situation shows this best: {}?")
case1("y41_attr", 2, Y41 + """
optimistic explanatory style = bad events are seen as temporary and limited
pessimistic explanatory style = bad events are seen as permanent and as one's own fault
""", """
dispositional attribution ^a : “She gave money to the beggar because she is kind.” ;; “He failed the exam because he isn't bright.” ;; “My neighbor doesn't greet me because she is unfriendly.”
situational attribution ^a : “She gave money to the beggar because her friends were watching.” ;; “He failed the exam because there was noise from the street.” ;; “My neighbor didn't greet me because she had heavy bags and was in a hurry.”
optimistic explanatory style ^a : “This exam went badly, but the next one will be better, and in the other subjects I'm doing well.” ;; “They didn't take me this time. There were many applicants, and I'll try again.”
pessimistic explanatory style ^a : “I've failed again. I always fail, whatever I do.” ;; “They didn't take me, because I am good for nothing, and it will never change.”
mere exposure effect : “At first I found the painting ugly, but it hangs in our hall, and now I like it.”
relative deprivation : “I was content with my old phone until everyone around me got a new one.”
self-fulfilling prophecy : “I told everyone that the evening would be boring, so nobody made an effort, and it was boring.”
downward social comparison : “When I see how others struggle, my own problems look small.”
""", "Which idea does this statement fit best?", "Which statement fits this idea best: {}?")
deck1("y41_deck", 2, """
People in collectivist cultures explain behavior by the situation more often than people in individualist cultures. What does this suggest? | The fundamental attribution error depends partly on culture | The fundamental attribution error is inborn and equal everywhere ;; People in collectivist cultures do not explain behavior ;; Individualist cultures ignore character | Culture influences what people pay attention to.
Students read an essay that its author had been ordered to write. They still thought that the author believed in it. Which error is this? | The fundamental attribution error | The self-serving bias ;; The mere exposure effect ;; Downward comparison | They ignored the strong influence of the situation.
Which explanation of a bad grade helps a student the most to go on? | “I used the wrong method this time, and I can change that.” | “I'm just not smart enough.” ;; “I always fail at everything.” ;; “The teacher hates me, and nothing will change that.” | The cause is temporary and can be controlled.
Teachers were told that certain students, chosen at random, would soon make great progress. At the end of the year these students had improved more. Why? | The teachers' expectations changed their behavior toward the students | The students had been the best before ;; The students had known about the experiment ;; The tests at the end of the year were easier for these students than for the others | This is a self-fulfilling prophecy.
Which belief is linked with better health and better grades on average? | An internal locus of control | An external locus of control ;; A pessimistic explanatory style ;; Strong relative deprivation | People who believe in their own influence take more care of themselves and study more.
Why do companies show their logo everywhere, even without any information about the product? | People come to like what they see often | People remember only logos that they see once ;; Logos create an external locus of control ;; Logos prevent social comparison | This is the mere exposure effect.
A manager explains her own mistake by stress and that of an employee by carelessness. Why is the term “self-serving bias” not exact here? | She compares explanations for herself and for another person, which is the actor-observer bias | She explains a success by her character and a failure by chance, which is an optimistic style ;; She has an external locus of control ;; She has not made any attribution | The self-serving bias concerns one's own successes and failures.
How can we make the fundamental attribution error less often? | By asking which circumstances could explain the behavior | By judging people as fast as possible ;; By looking only at the character and the mood of the person ;; By avoiding people who behave badly | To imagine oneself in the other person's place helps.
After watching the lives of rich people on the internet for a week, many users are less satisfied with their own life. Which concept explains this? | Upward social comparison | Downward social comparison ;; Internal locus of control ;; Actor-observer bias | Comparison with people who seem better off can lead to relative deprivation.
A depressed man blames himself for every failure and believes that it will always be so. Which part of his thinking would a therapist want to change? | His pessimistic explanatory style | His mere exposure effect ;; His downward comparisons ;; His situational attributions | This style is connected with depression.
""")
facts1("y41_fact", 1, "how we explain behavior", """
+ A dispositional attribution sees the cause in the person.
+ A situational attribution sees the cause in the circumstances.
+ We often overestimate the role of character when we judge others.
+ People with an internal locus of control believe in their own influence.
+ Familiar things are often liked better.
+ Expectations can change how we treat others.
+ Comparing oneself with people who are worse off can raise one's mood.
- A situational attribution explains behavior by a person's character.
- The fundamental attribution error concerns our own behavior only.
- In the self-serving bias we blame ourselves for all failures.
- People with an external locus of control believe that they control everything.
- The more often we see a thing, the less we always like it.
- A prophecy can never influence what happens.
- Upward comparison means comparing oneself with people who are worse off.
""")
corr1("y41_corr", 2, """
Researchers give 500 students a questionnaire about the locus of control, in which high scores mean an internal one, and look up their grades. They find {r}. | the belief in one's own control | the grades of a student | 0.16..0.43 | support from the family | a more internal locus of control ;; a more external locus of control | better grades ;; worse grades
Researchers ask 800 teenagers how long they look at photos of others on social media each day and how satisfied they are with their own life. They find {r}. | the time spent on photos of others | the satisfaction with one's own life | -0.44..-0.17 | loneliness | more time on photos ;; less time on photos | more satisfaction ;; less satisfaction
""")
expt1("y41_expt", 2, """
Researchers randomly assign 100 students to see a set of unknown symbols once or ten times. Then each student rates how much he or she likes the symbols. | the number of times that a symbol is shown | liking | the rating on a scale from 1 to 7 | the students who see the symbols once | the students who see the symbols ten times | the students with ten views see larger symbols | students
Researchers randomly assign 64 tutors to hear that their student is gifted or to hear nothing about the student. After a month they test the progress of the students. | the information about the student | the progress of the student | the gain in points on a test from the first to the last day | the tutors who hear nothing | the tutors who hear that the student is gifted | the tutors of the “gifted” students have more lessons per week | tutors
""")

# ================= 4.2 attitudes =================
Y42 = """
attitude = a learned tendency to judge a thing, a person, or an idea positively or negatively
stereotype = a generalized belief about a group of people
prejudice = a negative attitude toward people only because they belong to a group
discrimination = unfair behavior toward people because they belong to a group
implicit attitude = an attitude that we are not aware of or do not admit
just-world phenomenon = the belief that people get what they deserve
out-group homogeneity bias = the belief that the members of another group are all alike
in-group bias = we favor the people of our own group
ethnocentrism = the belief that one's own culture is the standard or better than others
belief perseverance = we hold on to a belief although the evidence speaks against it
confirmation bias = we look for information that fits what we already believe
cognitive dissonance = the discomfort we feel when our actions and our attitudes do not fit together
"""
terms1("y42_term", 1, Y42)
case1("y42_case", 1, Y42, """
stereotype ^s : “Old people can't use computers.” ;; “Everybody who wears glasses reads a lot.”
prejudice ^s : A man dislikes all people from the neighboring town, although he has never spoken to one of them. ;; A woman feels distrust as soon as she hears a foreign accent.
discrimination ^s : The owner of a house does not rent a room to a family because of its origin. ;; A company pays women less than men for the same work.
implicit attitude : A man says honestly that he treats everyone alike, but in a test he connects pleasant words faster with faces of his own group. ;; A teacher does not notice that he calls on boys more often than on girls.
just-world phenomenon : “She was robbed? She must have done something careless.” ;; “The poor are poor because they don't make an effort. Everyone gets what he deserves.”
out-group homogeneity bias ^g : “We are all different, but the students of the other school are all the same.” ;; Fans of one club see their own fans as very mixed and those of the rival as one single type.
in-group bias ^g : A coach prefers players from his own village, although others are just as good. ;; Children in red shirts, which were handed out at random, give more sweets to other children in red shirts.
ethnocentrism ^g : A tourist finds it “wrong” that people in another country eat with their hands. ;; A textbook describes the customs of other peoples as backward in comparison with its own.
belief perseverance ^b : A study that seemed to link a vaccine to an illness is withdrawn as false. A man who believed in it goes on believing in it. ;; A woman is shown proof that her horoscope was written for everyone, but she still believes that it describes her.
confirmation bias ^b : A man believes that a diet works, and he reads only the stories of people who have lost weight with it. ;; A detective suspects the neighbor and looks only for clues against the neighbor.
cognitive dissonance : A smoker knows that smoking is harmful, feels uncomfortable, and tells himself that his grandfather smoked and lived to be ninety. ;; A student has lied for a dollar that a boring task was fun, and afterward she really finds it more interesting. ;; A man who is in favor of protecting the climate buys a large car and then begins to doubt the reports about the climate.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
case1("y42_fine", 3, Y42, """
cognitive dissonance : After a long and humiliating initiation, new members like their club more than members who got in easily. ;; A woman has paid a lot for a dull course and convinces herself that it was excellent. ;; Students who wrote an essay against their own opinion of their own free will later agree with it a little more.
belief perseverance : People read that risk-takers are better firefighters. Then they hear that the data were invented, but most of them keep the opinion. ;; A fan goes on believing that the coach is a genius, although the team has lost twenty games in a row.
confirmation bias : In a debate a student searches the web only for “reasons why school uniforms are good”. ;; A nurse believes that there are more accidents at full moon. She notices each accident on such nights and forgets the quiet ones.
in-group bias : Two groups are formed by tossing a coin. After ten minutes each group rates its own pictures higher.
just-world phenomenon : People who see an innocent person get electric shocks begin to think less of this person.
ethnocentrism : A company opens a store abroad and is surprised that nobody there wants to shop “in the normal way”.
implicit attitude : In a reaction test a manager needs longer to connect “leader” with female names, and she is shocked by the result.
discrimination : Two identical applications are sent out. The one with a foreign name gets fewer answers.
""", "Which concept explains this best?", "Which observation shows this best: {}?", near=True)
deck1("y42_deck", 2, """
What is the difference between prejudice and discrimination? | Prejudice is an attitude, and discrimination is an action | Prejudice is an action, and discrimination is an attitude ;; Prejudice is always conscious, and discrimination never is ;; They are two words for the same thing | A person can be prejudiced without acting on it.
What are two ways to reduce cognitive dissonance? | To change the behavior or to change the attitude | To forget the situation or to punish others ;; To compare oneself with others or to sleep ;; To repeat the behavior or to increase the conflict | Often the attitude is changed, because the action has already happened.
Students got either \\$1 or \\$20 for telling others that a boring task was interesting. Who later rated the task as more interesting? | Those who got \\$1, because the small sum did not justify the lie | Those who got \\$20, because a large reward always improves attitudes ;; Both groups alike, because the task was the same ;; Neither group, because attitudes never change | With \\$20 there was a good reason for the lie. With \\$1 the dissonance was reduced by a change of attitude.
Why are stereotypes used although they are often wrong? | They are mental shortcuts that save effort | They always describe individuals exactly ;; They are inborn and cannot be learned ;; They take more effort than getting to know a person | They simplify the world, but they lead to unfair judgments.
How can prejudice between two groups be reduced best? | By equal contact and work on a common goal | By keeping the groups apart ;; By a competition with a prize for one group ;; By repeating the differences between them | Goals that can be reached only together bring groups closer.
A scientist actively looks for data that could show that her own hypothesis is false. Which mistake does she avoid? | Confirmation bias | Ethnocentrism ;; The just-world phenomenon ;; Relative deprivation | We tend to look for what confirms our opinion.
Why do people blame victims although they did nothing wrong? | It protects the belief that the world is fair and that nothing will happen to oneself | It is based on a careful study of the facts ;; It increases empathy with the victim and makes it easier to help when it is necessary ;; It is a form of cultural relativism | This is the just-world phenomenon.
What does a test of implicit attitudes measure? | How quickly a person connects groups with pleasant or unpleasant words | How many friends a person has in other groups ;; How often a person has discriminated against members of other groups ;; What a person says about other groups in an interview | It is meant for attitudes that people do not know of or do not admit.
Which statement shows the opposite of ethnocentrism? | “I try to understand their custom from the point of view of their culture.” | “Their custom is strange compared with the normal way.” ;; “Our customs are the best in the world.” ;; “Everyone should live as we do.” | Understanding a culture by its own standards is called cultural relativism.
Two people with opposite opinions read the same mixed report, and both feel confirmed. How can this be explained? | Each accepts what fits his or her view and finds faults in the rest | The report contains no facts ;; People do not understand mixed reports ;; Their opinions have moved closer together, because both read the same facts | Confirmation bias and belief perseverance work together.
""")
facts1("y42_fact", 1, "attitudes and prejudice", """
+ A stereotype is a belief about a group.
+ Discrimination is a behavior.
+ People often favor the members of their own group.
+ Cognitive dissonance is unpleasant and motivates people to reduce it.
+ People can have attitudes that they are not aware of.
+ Members of another group often seem more alike than they are.
+ Common goals can reduce prejudice.
- Prejudice is always based on personal experience with each member of a group.
- A stereotype describes every member of a group correctly.
- In-group bias means that we prefer strangers.
- People always change their belief when they see evidence against it.
- Confirmation bias makes us look for evidence against our opinion.
- Cognitive dissonance arises when actions and attitudes fit together.
- Ethnocentrism means judging each culture by its own standards.
""")
expt1("y42_expt", 2, """
Researchers randomly assign 120 students to write an essay against their own opinion, either of their own free choice or on the order of the researchers. Then they measure the opinion again. | the freedom of choice | the change of attitude | the difference between two ratings on a scale from 1 to 10 | = the students who are ordered to write the essay | the students who choose to write the essay | the students with a free choice have more time for the essay | students
Researchers randomly assign 88 children to work on a common task in mixed groups or only with children from their own class. After two weeks they ask how much each child likes the children of the other class. | the composition of the groups | the attitude toward the other class | the average rating of the children of the other class | the children who work with their own class | the children who work in mixed groups | the mixed groups work with a more popular teacher | children
""")
trend1("y42_trend", 2, """
Two camps of boys first competed with each other and then had to solve problems together, such as repairing the water pipe. Each time the boys were asked how many boys of the other camp they regarded as friends. | phase | - | before the competition, competition, first common task, several common tasks | friends in the other camp | % | 15, 4, 12, 34 | After several common tasks there were the most friendships between the camps | The competition created the most friendships ;; The common tasks reduced the number of friendships ;; The number of friendships stayed the same in all phases | A goal that can be reached only together reduces hostility between groups | Competition strengthens the bond between rival groups ;; The boys had forgotten which camp they belonged to ;; The boys felt cognitive dissonance about the water | Such goals are called superordinate goals.
""")

# ================= 4.3 group behavior =================
Y43 = """
social norm = an expectation in a group about how its members should behave
normative social influence = we adapt because we want to be liked and accepted
informational social influence = we adapt because we believe that others know better
central route of persuasion = people are convinced by facts and arguments
peripheral route of persuasion = people are influenced by surface features, such as beauty or music
halo effect = one good quality of a person makes us expect other good qualities
foot-in-the-door technique = a small request is followed by a larger one
door-in-the-face technique = a very large request, which is refused, is followed by a smaller one
conformity = we adapt our behavior or opinion to that of a group
obedience = we follow the order of an authority
group polarization = discussion among people who think alike makes their opinion more extreme
groupthink = the wish for harmony prevents a group from looking critically at a decision
diffusion of responsibility = the more people are present, the less each one feels responsible
social loafing = people make less effort in a group than alone
deindividuation = in a crowd people feel anonymous and lose their self-control
social facilitation = the presence of others improves performance on easy or well-learned tasks
false consensus effect = we overestimate how many others think as we do
social trap = everyone follows his or her own interest, and in the end the whole group is harmed
bystander effect = a person is less likely to help when others are present
altruism = helping others without expecting anything in return
"""
terms1("y43_term", 1, Y43)
case1("y43_case", 1, Y43, """
conformity ^o : All the others say that line B is the longest. Dina sees that it is C, but she says “B” too. ;; A new student starts to wear the same kind of sneakers as the rest of the class.
obedience ^o : A man in a lab coat orders a participant to go on, and the participant does so, although he feels bad about it. ;; A passenger leaves the train at once, because a person in uniform tells him to.
group polarization ^g : Students who are slightly in favor of a strike discuss it among themselves, and afterward they are strongly in favor of it. ;; In an online group of cautious investors everyone becomes even more cautious.
groupthink ^g : In a meeting two engineers have doubts, but they say nothing in order not to spoil the good mood, and the plan is accepted. ;; A student council agrees on a plan without asking about its risks, because everyone wants to be of one mind.
social loafing ^d : In a tug-of-war each of ten men pulls less hard than he would alone. ;; In a group project Askar does little, because the grade is given to the whole group.
diffusion of responsibility ^d : An email asks all forty workers to report a broken lamp. Nobody does, because each thinks that someone else will.
bystander effect ^d : A man collapses in a crowded subway station, and for a long time nobody helps. ;; A woman alone on a street helps a fallen cyclist at once. In a full square she would probably have walked on.
deindividuation : In a masked crowd quiet people begin to break windows. ;; Under false names, users write insults that they would never say to someone's face.
social facilitation : A trained cyclist rides faster in a race than alone against the clock. ;; A pianist plays a piece that she knows perfectly even better in front of an audience.
foot-in-the-door technique ^r : A neighbor first asks for an egg, and a week later for help with moving. ;; People who have signed a petition are more willing to give money for the same cause two weeks later.
door-in-the-face technique ^r : “Could you work for us every weekend for a year?” “No!” “Then perhaps for two hours this Saturday?” “All right.” ;; A son asks for a car, and after the refusal he asks for a bicycle.
halo effect : A handsome candidate is regarded as more honest and intelligent, although nobody knows him. ;; A teacher likes a student's neat handwriting and expects good ideas too.
false consensus effect : A girl who loves horror movies thinks that nearly everybody loves them. ;; A man who throws trash on the street believes that most people do the same.
social trap : Every fisherman catches as many fish as he can, and after some years the lake is empty. ;; In a drought every family waters its garden, and the town runs out of water.
""", "Which concept explains this best?", "Which situation shows this best: {}?")
case1("y43_why", 2, """
normative social influence = we adapt in order to be accepted
informational social influence = we adapt because others seem to know better
central route of persuasion = facts and arguments convince us
peripheral route of persuasion = surface features influence us
social responsibility norm = we should help those who depend on us
social reciprocity norm = we should help those who have helped us
individualism = one's own goals and independence are valued the most
collectivism = the goals and harmony of the group are valued the most
""", """
normative social influence ^n : Lena laughs at a joke that she finds silly, because she does not want to be an outsider. ;; A boy knows that his answer is correct, but he says the same as the others in order not to be laughed at.
informational social influence ^n : In a foreign restaurant a guest watches the others to see which fork to use. ;; During an alarm nobody knows what to do, and everyone follows the person who seems to know the way.
central route of persuasion ^p : A man compares the tests, the prices, and the safety data of three cars before he buys one. ;; A speech convinces experts with numbers and careful arguments.
peripheral route of persuasion ^p : A girl buys a drink because a popular singer drinks it in the ad. ;; A tired voter chooses the candidate with the nicest smile.
social responsibility norm ^h : A student helps a lost child, although nobody will reward her. ;; People donate blood for strangers who need it.
social reciprocity norm ^h : Samat helps his neighbor paint the fence, because the neighbor helped him last year. ;; A store gives away free samples, and customers feel that they should buy something.
individualism ^c : “Find your own way,” parents tell their daughter when she chooses a career. ;; A bonus is given to the best salesperson and not to the team.
collectivism ^c : A man gives up a job abroad, because his family needs him. ;; A team apologizes together for the mistake of one member.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y43_deck", 2, """
In a study people had to compare lines, and everyone else gave the same wrong answer. When did people conform the least? | When one other person gave a different answer | When the group of the others became larger ;; When they had to answer aloud ;; When they admired the group | One ally is enough to weaken the pressure.
In experiments on obedience, when was obedience the lowest? | When two others refused to go on | When the authority stood next to the participant ;; When the victim was in another room ;; When the experiment took place at a famous university | Models of resistance, distance from the authority, and closeness to the victim lower obedience.
What could prevent groupthink? | One member is asked to argue against the plan | The leader says at the beginning what he wants ;; Doubts are forbidden ;; The group is isolated from outside experts | Open criticism makes decisions better.
A beginner plays billiards worse when people are watching. What explains this? | Others raise arousal, which disturbs performance on difficult tasks | The responsibility is shared with the audience, so the beginner makes less effort ;; The audience causes deindividuation ;; The beginner conforms to the audience | For easy, well-learned tasks the presence of others helps. For hard ones it harms.
How can a teacher reduce social loafing in group work? | By grading the contribution of each student | By making the groups larger ;; By giving one grade to the whole group ;; By not saying what each student has to do | If individual effort is visible, people make more effort.
You are hurt and need help in a crowd. What is the best thing to do? | Speak to one particular person and say what to do | Shout in general that something has happened ;; Wait until a group has formed ;; Say that you are fine | Then this person cannot pass the responsibility on to others.
What is the first step to helping, according to research on bystanders? | Noticing that something is happening | Deciding how to help ;; Feeling responsible for what is happening ;; Calling the police | After that the person must see it as an emergency, feel responsible, and know what to do.
Which kind of persuasion lasts longer as a rule? | Persuasion by the central route | Persuasion by the peripheral route ;; Persuasion by music ;; Persuasion by beauty | Those who have thought about the arguments change their attitude more firmly.
Two hostile classes get along better after they have to raise money for a common trip. What brought them together? | A superordinate goal | A social trap ;; Group polarization ;; Deindividuation | They could reach the goal only together.
What does an industrial-organizational psychologist study? | How people work, lead, and feel in companies | How animals live in groups ;; How the brain of a fetus develops ;; How patients with schizophrenia are treated | Burnout, leadership, and the choice of workers are typical topics.
A nurse has been overworked for months, feels empty, and has become indifferent to her patients. What is this called? | Burnout | Groupthink ;; The halo effect ;; Social facilitation | It is a state of exhaustion from long stress at work.
""")
facts1("y43_fact", 1, "groups and social influence", """
+ People conform more when the rest of the group is unanimous.
+ Obedience falls when others refuse.
+ A discussion among people who agree makes their opinion more extreme.
+ People often make less effort in a group than alone.
+ The more witnesses there are, the less likely one of them is to help.
+ An audience can improve performance on well-learned tasks.
+ Norms can be unspoken.
- A single ally makes people conform more.
- Obedience rises when the authority is far away.
- Groupthink leads to better decisions.
- Deindividuation strengthens self-control.
- The central route uses beauty and music instead of facts.
- In the door-in-the-face technique the small request comes first.
- People in collectivist cultures value only their own goals.
""")
expt1("y43_expt", 2, """
Researchers randomly assign 90 students to wait in a room alone or with four other people who do not react. Then smoke comes from under the door. The researchers measure how long it takes until the student reports it. | the number of other people in the room | the willingness to act | the time in seconds until the smoke is reported | the students who wait alone | the students who wait with others | the students who wait with others are in a larger room with less smoke | students
Researchers randomly assign 80 adults to clap as loudly as they can, either alone or in what they believe to be a group of six. A device measures the noise made by each person. | the belief in being part of a group | effort | the loudness in decibels produced by one person | the adults who clap alone | the adults who believe that they are in a group | the adults in the group are tested later in the evening | adults
Researchers randomly assign 200 residents to be asked for a large sign in their garden at once, or after they have put up a small sticker. They record who agrees. | a small request before the large one | agreement to the large request | the share of residents who accept the large sign | the residents who are asked at once | the residents who have put up a sticker | the residents with a sticker are asked by a friendlier person | residents
""")
trend1("y43_trend", 2, """
People had to say aloud which of three lines was as long as a fourth one. Before them, several helpers of the researchers gave a wrong answer. | number of helpers | - | 1, 2, 3, 8 | participants' wrong answers | % | 3, 13, 32, 34 | The pressure grew until there were three helpers and then hardly changed | The pressure fell with each additional helper ;; Eight helpers had twice the effect of three ;; The number of helpers made no difference | People adapt to a unanimous group, and a small one is enough | The lines became harder to see with more people ;; The participants obeyed an order ;; The participants made less effort in a group | This is conformity.
Researchers staged an emergency with different numbers of witnesses. | witnesses | - | 1, 2, 3, 5 | people who helped within a minute | % | 86, 64, 45, 31 | The more witnesses there were, the less often someone helped quickly | More witnesses led to faster help ;; Help came most often with three witnesses ;; The number of witnesses did not matter | Responsibility is spread over all the people present | Large groups have better hearing ;; Single witnesses do not notice emergencies ;; The people had been ordered not to help | This is the bystander effect.
""")

# ================= 4.4 personality =================
Y44 = """
denial = refusing to accept a painful reality
displacement = shifting a feeling to a safer target
projection = seeing one's own unacceptable feelings in others
rationalization = giving a good-sounding excuse in place of the real reason
reaction formation = behaving in the opposite way to one's real feeling
regression = falling back into childish behavior
repression = pushing painful thoughts out of consciousness
sublimation = turning an unacceptable impulse into something useful
projective test = a person describes unclear pictures, which is meant to reveal unconscious thoughts
unconditional positive regard = accepting a person completely, without conditions
self-actualizing tendency = the natural striving to develop one's full potential
reciprocal determinism = person, behavior, and environment influence each other
self-efficacy = the belief that one can master a certain task
self-esteem = the feeling of one's own worth
self-concept = the picture that a person has of himself or herself
personality inventory = a questionnaire with many statements that measures traits
factor analysis = a statistical method that finds groups of answers that belong together
"""
terms1("y44_term", 1, Y44)
case1("y44_def", 1, Y44, """
denial : A doctor tells a man that he is seriously ill. “That's a mistake, I'm perfectly healthy,” he says and goes home. ;; A woman lays the table for her husband, although he left her months ago, and says that he will be back soon.
displacement : Tim's boss shouts at him, and at home he kicks the trash can. ;; A girl is angry with her teacher and yells at her little brother.
projection : A man who often lies is convinced that everyone lies to him. ;; A girl cannot stand her cousin, but she says: “My cousin hates me.”
rationalization : A student is not accepted and says: “The university is overrated anyway.” ;; A man has cheated on his taxes and says: “The state wastes the money anyway.”
reaction formation : A woman dislikes her neighbor, but she greets her with exaggerated friendliness and brings her cakes. ;; A boy is in love with a girl and is ashamed of it, and he tells everyone how awful she is.
regression : After the birth of his sister a boy of seven starts to suck his thumb again. ;; Before an exam a student curls up in bed with her old teddy bear.
repression : A man cannot remember anything about the fire that he survived as a child, although his sister remembers it well.
sublimation : A boy with a lot of aggression takes up boxing and becomes a champion. ;; A woman turns her grief into songs.
""", "Which defense mechanism is this, according to psychodynamic theory?", "Which situation is an example of this defense mechanism: {}?")
THEO = """
psychodynamic theory = unconscious conflicts and early childhood shape the personality
humanistic theory = people strive to develop their potential and need acceptance
social-cognitive theory = thoughts, behavior, and surroundings influence each other
trait theory = personality consists of lasting characteristics that can be measured
"""
case1("y44_theo", 2, THEO, """
psychodynamic theory : A psychologist explains a man's extreme neatness by a conflict in his childhood that he does not remember. ;; A patient tells what he sees in an inkblot, and the psychologist looks for hidden wishes. ;; A therapist believes that a forgotten appointment shows an unconscious dislike.
humanistic theory : A counselor says that every client has the strength to grow if he or she is accepted as a person. ;; A psychologist explains unhappiness by the gap between the real and the ideal self. ;; A therapist says that a boy will flourish when he no longer has to earn the love of his parents.
social-cognitive theory : A shy student avoids parties, therefore gets to know few people, and so becomes even shyer. ;; A psychologist finds that students who believe that they can solve a task choose harder ones. ;; A lively girl looks for lively friends, and they make her even livelier.
trait theory : A questionnaire shows that a woman is very conscientious and rather introverted. ;; A company looks for a salesperson who scores high on extraversion. ;; A researcher reduces thousands of adjectives to five dimensions by factor analysis.
""", "Which theory of personality does this fit best?", "Which example fits this theory best: {}?")
BIG = """
openness to experience = curiosity, imagination, and interest in new things
conscientiousness = order, discipline, and reliability
extraversion = sociability, energy, and the search for company
agreeableness = kindness, trust, and willingness to help
emotional stability = calm and balance, the opposite of anxiety and frequent changes of mood
"""
case1("y44_big", 1, BIG, """
openness to experience : Sofia travels to unknown places, learns to play an unusual instrument, and loves modern art. ;; Erlan likes to discuss strange ideas and cooks something new every week.
conscientiousness : Aliya makes a list for each day, hands in everything on time, and keeps her desk tidy. ;; Viktor checks his work twice and always keeps his promises.
extraversion : Maks gets to know five new people at every party and comes home full of energy. ;; Jana talks a lot, laughs loudly, and cannot stand being alone for long.
agreeableness : Timur gives up his seat, trusts people, and avoids quarrels. ;; Neighbors say that Olga is warm and always ready to help.
emotional stability : Bad news hardly upsets Kamila, and before exams she sleeps well. ;; In the middle of a crisis the pilot stays calm and in a good mood.
""", "Which of the Big Five traits is high in this person?", "Who scores high on this trait: {}?")
deck1("y44_deck", 2, """
Why are projective tests criticized? | Different psychologists interpret the same answers differently, so reliability is low | They contain too many numbers ;; The answers are counted by a computer, so the person does not get any explanation ;; They measure only intelligence | Their validity is doubtful too.
What is an advantage of a personality inventory over an interview without rules? | Everyone answers the same questions, and the scores can be compared | It shows unconscious conflicts that the person does not know about ;; People can never answer dishonestly ;; It needs no validity | Some inventories contain questions that show whether a person wants to look better than he or she is.
What is the difference between self-efficacy and self-esteem? | Self-efficacy concerns a certain task, and self-esteem one's worth in general | Self-efficacy concerns one's worth in general, and self-esteem a certain task ;; Self-efficacy is a trait of the Big Five ;; They mean the same | A person can like himself and still be sure that he cannot sing.
What raises self-efficacy the most? | The experience of having mastered a task | Being told that the task is impossible ;; Avoiding difficult tasks ;; Comparing oneself with world champions | Success with one's own effort is the best source. Models and encouragement help too.
How do the Big Five traits change in adult life, according to many studies? | They are fairly stable, with slow changes such as rising conscientiousness | They change completely every few years, above all after moving to a new place ;; They appear only after 60 ;; They are fixed on the day of birth and never change | Stability is high, but it is not perfect.
Parents love their daughter only when she gets good grades. What would a humanistic psychologist say? | She lacks unconditional positive regard | She shows too much sublimation ;; Her extraversion is too low ;; She should get a projective test | Children need acceptance that does not depend on success.
A critic says that psychodynamic ideas can explain any result afterward. Which rule of science does this concern? | A hypothesis must be falsifiable | A sample must be random ;; A test must be standardized ;; A participant must be debriefed | A theory that fits every result cannot be tested.
A student is quiet in class and lively with friends. What does this show about traits? | The situation influences behavior as well | The student has no personality ;; The student has two personalities ;; Traits do not exist, so behavior depends on chance | Traits describe average behavior over many situations.
Which defense mechanism is seen as the most useful for society? | Sublimation | Denial ;; Projection ;; Regression | The impulse is turned into work, sports, or art.
What does factor analysis do in research on traits? | It finds groups of questions that are answered in a similar way | It shows the cause of a trait ;; It compares an experimental group with a control group ;; It reveals unconscious wishes | In this way many characteristics were reduced to five.
""")
facts1("y44_fact", 1, "personality", """
+ Psychodynamic theory stresses unconscious processes.
+ Humanistic psychologists stress growth and acceptance.
+ In reciprocal determinism person, behavior, and environment influence each other.
+ Conscientious people are organized and reliable.
+ Projective tests use unclear pictures.
+ Self-efficacy is the belief that one can master a task.
+ Sublimation turns an impulse into something useful.
+ Traits are usually measured with questionnaires.
- Humanistic psychologists believe that people are ruled by unconscious drives.
- Extraverted people prefer to be alone.
- Projective tests have a very high reliability.
- In displacement a person turns an impulse into art.
- The Big Five contain intelligence as one of the traits.
- Repression means remembering a painful event very clearly.
- Trait theory explains personality only by rewards.
- Regression means behaving in a more adult way than usual.
""")
corr1("y44_corr", 2, """
Researchers give 700 employees a personality questionnaire and ask their bosses how well they work. They find {r}. | conscientiousness | the quality of the work | 0.17..0.29 | experience on the job | higher conscientiousness ;; lower conscientiousness | better work ;; worse work
Researchers ask 300 students how sure they are that they can master mathematics, and look up their grades. They find {r}. | self-efficacy in mathematics | the grade in mathematics | 0.38..0.57 | good teaching in earlier years | higher self-efficacy ;; lower self-efficacy | better grades ;; worse grades
""")

# ================= 4.5 motivation =================
Y45 = """
drive-reduction theory = a need creates tension, and we act to remove it
homeostasis = the tendency of the body to keep its inner state stable
arousal theory = people look for the level of arousal that is best for them
Yerkes-Dodson law = a medium level of arousal leads to the best performance
self-determination theory = people are moved by intrinsic or extrinsic motives
intrinsic motivation = the kind of motivation that comes from interest in the activity itself
extrinsic motivation = the kind of motivation that comes from a reward or from avoiding a punishment
incentive theory = the view that behavior is explained by the pull of rewards from outside
instinct = a complex behavior that is inborn and the same in all members of a species
approach-approach conflict = a choice between two attractive things
avoidance-avoidance conflict = a choice between two unpleasant things
approach-avoidance conflict = one and the same thing is both attractive and unpleasant
sensation-seeking theory = people differ in their need for new and intense experiences
"""
terms1("y45_term", 1, Y45)
case1("y45_case", 1, Y45, """
drive-reduction theory : After a long run Daria is thirsty, drinks two glasses of water, and no longer thinks about it. ;; A man feels cold and puts on a sweater to get rid of the unpleasant feeling.
arousal theory : Nothing has happened for hours, and Kirill is so bored that he starts to climb the wall. ;; After a hectic day a woman wants nothing but quiet, and on a dull Sunday she goes dancing.
intrinsic motivation ^m : A girl plays the guitar for hours, because she loves the sound. ;; A man solves math puzzles on vacation, just for fun.
extrinsic motivation ^m : A boy washes the car, because he gets five dollars for it. ;; A student learns vocabulary only in order not to fail the exam.
incentive theory ^m : A store promises a gift for purchases over \\$50, and people buy more than they need.
instinct : Without ever having seen it, a young bird builds a nest like all the birds of its species. ;; A newly hatched sea turtle crawls straight to the water.
approach-approach conflict ^c : Ayan can go to a concert or to a party on Saturday, and he would love to do both. ;; A girl is accepted by two universities of her dreams.
avoidance-avoidance conflict ^c : A boy must either clean the bathroom or wash the dishes, and he hates both. ;; A patient can choose between a painful operation and a medicine with bad side effects.
approach-avoidance conflict ^c : A woman would like to have the new job, because it is well paid, but she would have to leave her friends. ;; A boy wants to ask a girl out, but he is afraid of a refusal.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
SEEK = """
thrill or adventure seeking = looking for physical risk, such as climbing or fast driving
experience seeking = looking for new impressions through travel, art, or unusual people
disinhibition = letting go of self-control at wild parties
boredom susceptibility = being unable to stand repetition and routine
"""
case1("y45_seek", 2, SEEK, """
thrill or adventure seeking : Alina jumps with a parachute every month. ;; A man surfs the highest waves that he can find.
experience seeking : Ruslan moves to a foreign country for a year to get to know its music and food. ;; A student visits a silent monastery, an opera, and a village without electricity in one summer.
disinhibition : At parties Oskar drinks a lot and does things that he would never do otherwise. ;; A woman looks for wild nights in which she can forget all rules.
boredom susceptibility : Zhanna has changed her job five times, because she cannot stand doing the same thing every day. ;; A boy never watches a movie twice and becomes restless when a lesson is predictable.
""", "Which kind of sensation seeking is this?", "Which person fits this kind of sensation seeking: {}?")
case1("y45_eat", 3, """
ghrelin = the hormone of an empty stomach, which makes us hungry
leptin = the hormone of fat cells, which signals that there is enough energy
hypothalamus = the structure in the brain that controls hunger and fullness
external cue = a sign from the surroundings, such as the time or the smell of food, that makes us eat
social influence on eating = we eat more or less because of other people
""", """
ghrelin : Before lunch the level of one hormone rises, and a worker can think only of food.
leptin : After weeks of eating a lot, fat cells send out more of a hormone, and the appetite becomes smaller. ;; A mouse cannot make the hormone that reports stored energy, and it never stops eating.
hypothalamus : A tumor near the center of the brain makes a patient eat without ever feeling full. ;; After a tiny lesion in the brain a rat stops eating.
external cue : Marat has just had lunch, but the smell of fresh bread makes him buy a roll. ;; A woman eats at seven because the clock says so, and not because she is hungry. ;; From a large package people eat more popcorn than from a small one.
social influence on eating : With friends a girl eats twice as much as alone. ;; At a first date a man orders only a salad in order to make a good impression.
""", "What influences hunger or eating here?", "Which example fits this influence best: {}?")
deck1("y45_deck", 2, """
A runner is completely calm before a race and runs badly. Another one is in a panic and also runs badly. Which law explains this? | The Yerkes-Dodson law | The law of effect ;; Weber's law ;; The all-or-none principle | Both too little and too much arousal lower performance.
For which task is a low level of arousal the best? | A difficult task, such as a hard math problem | A well-trained sprint ;; A simple task, such as putting cards into two boxes ;; Carrying boxes | The harder the task is, the lower the best level of arousal is.
Why does drive-reduction theory not explain why people ride roller coasters? | They look for arousal and do not reduce a biological need | The ride satisfies hunger ;; The ride restores homeostasis ;; People ride only when they want to reduce their hunger or thirst | Arousal theory explains such behavior better.
A company pays its workers for ideas that they used to have for fun. Afterward they have fewer ideas without pay. What happened? | The reward weakened their intrinsic motivation | Their drive to think was reduced, because they slept less ;; They lost the instinct to have ideas ;; Their homeostasis was disturbed | People begin to believe that they act only for the money.
Which needs does self-determination theory see as the basis of intrinsic motivation? | Autonomy, competence, and close relations with others | Money, fame, and the admiration of other people ;; Food, water, and sleep ;; Risk, speed, and noise | People are more motivated when they can choose, can do something well, and belong to others.
Why is human behavior only rarely called an instinct? | It is learned to a large extent and differs between cultures | Nothing in human behavior is influenced by genes ;; Humans have no reflexes, and only reflexes can become instincts ;; Instincts exist only in plants | An instinct is complex, inborn, and the same in all members of a species.
What keeps an approach-avoidance conflict going? | The nearer the goal comes, the stronger the unpleasant side is felt | The goal is so attractive that the person no longer sees its unpleasant side ;; Both goals are equally unpleasant ;; The goal loses all its value | People therefore often hesitate just before a decision.
After a large meal dessert still looks attractive. What does this show? | Hunger is not the only reason for eating | The hypothalamus does not work ;; Leptin makes people hungry ;; The stomach reports hunger only after the meal has ended | Taste, variety, and the company of others influence eating.
A body temperature of about 37 °C is kept by sweating and shivering. Which principle is this? | Homeostasis | Incentive ;; Disinhibition ;; Self-determination | The body corrects every deviation from the normal value.
Which student is motivated intrinsically? | The one who reads about stars at night because the topic fascinates her | The one who reads for a prize ;; The one who reads to impress his friends ;; The one who reads about stars because the teacher checks it every Monday | The reason lies in the activity itself.
""")
facts1("y45_fact", 1, "motivation", """
+ Thirst is an example of a biological drive.
+ Intrinsic motivation comes from interest in the activity itself.
+ Money is an extrinsic motive.
+ A medium level of arousal is usually the best for performance.
+ Rewards can weaken intrinsic motivation.
+ Ghrelin makes us hungry.
+ In an avoidance-avoidance conflict both choices are unpleasant.
+ People differ in their need for intense experiences.
- The higher the arousal is, the better every performance is.
- Leptin is released by an empty stomach and causes hunger.
- Praise is an example of intrinsic motivation.
- An instinct is a behavior that is learned at school.
- In an approach-approach conflict both choices are unpleasant.
- Homeostasis means that the inner state changes all the time.
- All people look for the same level of excitement.
- Drive-reduction theory explains best why people look for danger.
""")
trend1("y45_trend", 2, """
Students solved a task of medium difficulty after drinks with different amounts of caffeine. | arousal | points | 10, 30, 50, 70, 90 | tasks solved | - | 9, 15, 21, 16, 8 | Performance was best at a medium level of arousal | Performance rose steadily with arousal ;; Performance fell steadily with arousal ;; Arousal had no effect on performance | Too little arousal makes people inattentive, and too much disturbs thinking | High arousal always improves attention ;; The students with low arousal had the hardest tasks ;; Caffeine lowers arousal in large amounts | The values form an upside-down U, as the Yerkes-Dodson law predicts.
Researchers measured a hormone in the blood of volunteers who had breakfast at 8:00 and lunch at 12:30. | time | - | 7:45, 8:45, 10:30, 12:15, 13:15 | ghrelin | pg/mL | 640, 380, 470, 650, 390 | The hormone was high before the meals and low after them | The hormone was high after the meals and low before them ;; The hormone fell all day ;; The hormone did not change with the meals | Ghrelin is a signal of hunger | Ghrelin is a signal of fullness ;; Ghrelin makes a person sleepy in the dark ;; Ghrelin is released by fat cells after eating | An empty stomach releases ghrelin.
""")
expt1("y45_expt", 2, """
Researchers randomly assign 75 children who love to draw to get a promised medal for a drawing or to draw without any promise. Two weeks later they measure how long each child draws in the free time. | the promise of a reward | intrinsic motivation | the number of minutes spent drawing in the free time | the children without a promise | the children with a promised medal | the children with the medal get better pencils | children
Researchers randomly assign 110 adults to get popcorn in a large or in a small container during a movie. After the movie they weigh what is left. | the size of the container | the amount eaten | the number of grams missing from the container | = the adults with a small container | the adults with a large container | the adults with a large container see a longer movie | adults
""")

# ================= 4.6 emotion =================
Y46 = """
emotion = a complex state with changes in the body, in thinking, and in behavior
facial-feedback hypothesis = the expression of the face influences what we feel
broaden-and-build theory = positive emotions widen our thinking and help us to build lasting resources
display rules = the rules of a culture about when and how emotions may be shown
elicitor = an event that sets off an emotion
cognitive label = the meaning that we give to our arousal, which decides what we feel
universal expression = an expression of the face that seems to be understood in many cultures
arousal = a state of activation with a fast heartbeat, quick breathing, and high attention
negative emotion = a feeling such as fear or anger, which narrows attention to what is important at the moment
positive emotion = a feeling such as joy or interest, which invites us to explore and to play
"""
terms1("y46_term", 1, Y46)
VIEW46 = """
body first, then feeling = the change in the body comes first, and we feel the emotion because of it
body and feeling at once = the change in the body and the feeling occur at the same time and independently
arousal and a label = we feel arousal and look for an explanation, and the explanation decides the emotion
emotion without thinking = some reactions occur before we have thought about the situation
"""
case1("y46_view", 2, VIEW46, """
body first, then feeling : “I see the bear, I tremble, and because I tremble, I am afraid.” ;; A researcher says that we are sad because we cry. ;; A scientist expects that people who cannot feel their heartbeat have weaker emotions.
body and feeling at once : “I see the bear, and my heart races in the same moment in which I am afraid.” ;; A researcher says that the brain sends a message to the body and to consciousness at once.
arousal and a label : A man's heart beats fast after the stairs. He sees an attractive woman and thinks that he is in love. ;; People who got a stimulating shot without knowing it became cheerful next to a cheerful person and angry next to an angry one. ;; A girl notices her trembling hands and thinks: “I have an exam, so I must be nervous.”
internal influence = a thought or a memory changes the feeling : Before going to sleep Nazym thinks of her lost dog, and she becomes sad, although nothing has happened. ;; A man reminds himself how much he has practiced, and his fear becomes weaker.
external influence = an event or another person changes the feeling : The laughter of a friend spreads to everyone in the room. ;; A letter with good news makes a tired woman happy.
emotion without thinking : You jump back from a stick, and only then do you see that it is not a snake. ;; A message runs from the senses straight to the amygdala, before the cortex has judged the situation.
""", "Which view of emotion does this fit best?", "Which example fits this view of emotion: {}?")
case1("y46_case", 1, Y46, """
facial-feedback hypothesis : An actor plays an angry man with a grim face all evening and is in a worse mood after the show. ;; People hold a pen between their teeth, which makes them smile, and find a comic a little funnier. ;; A girl forces herself to smile in the mirror and really feels slightly better. ;; A man frowns in the bright sun and becomes more irritable.
broaden-and-build theory : In a good mood Aida sees more possibilities and comes up with more ideas. ;; After a happy week a team tries out new ways of working, and the skills that it has gained remain. ;; A cheerful child explores, plays, and makes friends, who help her later.
display rules ^x : In one country people smile politely at a boss although they are angry. ;; A boy is told that men do not cry, and at the funeral he hides his tears. ;; At a wedding in one culture guests shout for joy, and in another they stay quiet.
elicitor ^x : The smell of smoke makes a woman afraid, because her house once burned down. ;; Losing face in public causes strong shame in one culture and hardly any in another.
universal expression ^x : People from a remote village recognize happiness and fear in photos of strangers from another continent. ;; Athletes who have been blind since birth smile after a victory as others do. ;; A traveler does not know a word of the language, but from the face of the host he understands at once that the host is disgusted.
fight-flight-freeze response = the body gets ready to fight, to run away, or to stay still in danger : At the sound of a shot a deer stands completely still, and then it runs. ;; A dog growls, and a boy's muscles become tense and his breathing fast.
lie detection by arousal = a machine records changes in the body that may also have other causes : An honest witness is so nervous that the machine shows strong sweating at every question. ;; A calm thief lies, and the curves of the machine stay flat.
cognitive label : After a horror movie a man holds his racing heart for excitement about his date. ;; Two students have a dry mouth before a speech. One calls it “fear” and the other “joyful excitement”, and they feel accordingly.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y46_deck", 2, """
Which six emotions are often named as candidates for universal ones? | Anger, disgust, sadness, happiness, surprise, and fear | Love, pride, envy, guilt, hope, and boredom ;; Shame, trust, doubt, calm, pride, and greed ;; Hunger, thirst, cold, pain, sleepiness, and heat | Studies have given mixed results, so it is still debated whether they are really universal.
What do studies on the recognition of faces in different cultures show on the whole? | Much is recognized across cultures, but the accuracy is higher within one's own culture | No expression is understood in another culture ;; Every expression is understood equally well everywhere, and context plays no role ;; Only adults can recognize expressions | This is why psychologists speak of mixed results.
Why can a lie detector be wrong? | It measures arousal, which can have other causes than lying | It measures the thoughts of a person directly ;; It measures intelligence, which has nothing to do with lying ;; It works only with children | An honest person can be nervous, and a liar can be calm.
A man drank strong coffee without knowing it. He argues with a colleague and becomes unusually angry. What explains this? | He takes the arousal from the coffee for anger | Coffee contains a hormone of anger ;; The coffee has weakened the part of the brain for anger ;; Display rules demand anger | The label comes from the situation, and the arousal from the caffeine.
Which part of the brain is the most closely connected with fear? | The amygdala | The cerebellum ;; The occipital lobes ;; The corpus callosum | Without it people hardly recognize danger.
How do positive emotions help in the long run, according to the broaden-and-build theory? | They lead to new experiences, skills, and relationships that remain | They keep the body in constant readiness to flee ;; They replace sleep ;; They narrow attention to one single danger so that a person can flee faster | Negative emotions narrow attention to what is important for survival.
Two cultures teach different rules about showing anger in public. What can differ, although the feeling may be the same? | The expression of the emotion | The existence of an amygdala ;; The heartbeat during anger ;; The ability to feel anger | This is the meaning of display rules.
In an experiment people with paralyzed facial muscles around the forehead felt less sad when they thought of sad things. Which idea does this support? | The facial-feedback hypothesis | The bystander effect ;; The drive-reduction theory ;; The gate control theory | If the face cannot express sadness, the feeling becomes a little weaker.
Which reaction belongs to fear in the body? | A faster heartbeat and wider pupils | More saliva and active digestion ;; A slower pulse and small pupils ;; Relaxed muscles and deep sleep | The sympathetic nervous system is active.
Why do psychologists say that thinking influences emotion? | The same event leads to different feelings if it is interpreted differently | Feelings never change the body ;; The body reacts in the same way to every event, and only numbers change what we feel ;; People without language have no emotions | A failed exam can be a catastrophe or a hint about what to learn.
""")
facts1("y46_fact", 1, "emotion", """
+ Emotions include changes in the body.
+ Display rules differ between cultures.
+ The expression of the face can influence the feeling.
+ Fear activates the sympathetic nervous system.
+ Positive emotions can widen our thinking.
+ The same arousal can be interpreted in different ways.
+ Research on universal expressions has given mixed results.
- Emotions take place only in the heart and not in the brain.
- All cultures have the same rules for showing emotions.
- Arousal always means that a person is angry.
- A lie detector reads a person's thoughts.
- Positive emotions narrow attention to a single danger.
- Thoughts have no influence on emotions.
- Every culture recognizes every expression without mistakes.
""")
expt1("y46_expt", 2, """
Researchers randomly assign 84 adults to hold a pencil with the teeth, which looks like a smile, or with the lips. Meanwhile each adult rates how funny a cartoon is from 0 to 9. | the way of holding the pencil | amusement | the rating on a scale from 0 to 9 | = the adults who hold the pencil with the lips | the adults who hold the pencil with the teeth | the adults with the pencil in the teeth see funnier cartoons | adults
Researchers randomly assign 100 students to watch a cheerful film or a neutral film. Then each student writes down everything he or she would like to do right now. | the mood of the film | the range of ideas | the number of different activities on the list | the students who watch the neutral film | the students who watch the cheerful film | the cheerful film is shown in the students' free time | students
""")
trend1("y46_trend", 3, """
People from two countries named the emotion in photos of faces. All photos came from country A. | emotion in the photo | - | happiness, surprise, sadness, fear | correct answers in country B | % | 91, 78, 72, 54 | All four emotions were recognized far more often than by chance, happiness most often | Fear was recognized best ;; No emotion was recognized in the other country ;; All emotions were recognized equally well | Some expressions are shared by many cultures, but experience with one's own culture matters too | The people of country B do not feel fear ;; Expressions are completely different in every culture ;; The photos showed display rules for happiness only | By chance only a small share of the answers would have been correct. The differences show why psychologists speak of mixed results.
Students rated how angry and how happy an arousing situation made them. Some had been told that a drink would make their heart beat faster, and some had not. | information about the drink | - | told the truth, told nothing, told something wrong, no active substance | strength of the emotion | points | 2.1, 6.4, 7.2, 3.6 | The emotion was weaker when people knew why their heart was beating faster | The emotion was strongest when people knew the reason ;; The information made no difference ;; People without the active substance had the strongest emotion | People look for an explanation of their arousal, and the situation gives them one | The drink contained a hormone of happiness ;; The face controls the heartbeat ;; The people had been told which emotion to feel | Those who knew the true cause had no need to look for another one.
""")
