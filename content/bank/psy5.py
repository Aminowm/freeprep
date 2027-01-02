"""AP Psychology, part 5: mental and physical health. English only. Situations describe people in a few neutral sentences."""
from .core import *
from .bio_ap import deck1, facts1, terms1
from .env import trend1, order1
from .psy import case1, expt1, corr1

# ================= 5.1 health psychology =================
Y51 = """
health psychology = the study of how behavior and mental processes influence physical health and illness
stress = the response to events that we judge as threatening or challenging
stressor = an event or a condition that causes stress
eustress = stress that motivates and helps us to grow
distress = stress that weakens us and makes us ill
daily hassles = small annoyances that add up over time
adverse childhood experiences = stressful or traumatic events in childhood, such as violence, neglect, or addiction in the family
general adaptation syndrome = the three phases in which the body reacts to lasting stress
alarm reaction = the first phase, in which the body is mobilized for action
resistance phase = the second phase, in which the body copes with the stress at a high level of energy
exhaustion phase = the third phase, in which the resources are used up and the risk of illness is the highest
problem-focused coping = we deal with stress by changing the situation that causes it
emotion-focused coping = we deal with stress by calming our feelings about it
tend-and-befriend theory = some people react to stress by caring for others and seeking company
hypertension = high blood pressure, which lasting stress can promote
immune suppression = the defense of the body against illness is weakened
"""
terms1("y51_term", 1, Y51)
case1("y51_case", 1, Y51, """
eustress ^s : Before a performance Alua feels tense, practices with full concentration, and enjoys the challenge. ;; A new and interesting task keeps a woman awake at night with ideas, and she feels alive.
distress ^s : For months Igor has been worried about his debts, he sleeps badly, and his stomach hurts. ;; A nurse is so worn out by the pressure of her work that she cannot do simple things anymore.
daily hassles ^s : The bus was late, the printer was broken, and the line in the store was long. In the evening Saule is exhausted. ;; Noise from the neighbors, lost keys, and endless emails wear a man down.
adverse childhood experiences ^s : As a child a man saw violence in his family, and as an adult he has heart trouble more often than others. ;; A girl grows up with a father who is addicted to alcohol and a mother in prison.
alarm reaction ^g : A hiker sees a snake, and his heart starts to pound. ;; A student hears that the exam is today and not tomorrow, and adrenaline rushes through her body.
resistance phase ^g : For three weeks a student has been studying at full power for his exams. He is tense but healthy. ;; In the second month of a difficult project a team still works with great energy, and the level of stress hormones stays high.
exhaustion phase ^g : The exams are over, and on the first day of vacation the student falls ill with the flu. ;; After a year of caring for a sick parent without help a woman has no strength left and gets one infection after another.
problem-focused coping ^c : Dina is afraid of a test. She makes a plan and asks the teacher about the parts that she does not understand. ;; A man has trouble with a colleague. He talks to him and finds a new way to divide the work. ;; A family has too little money, and together they write down what they can save on.
emotion-focused coping ^c : Before an operation Anton breathes slowly and listens to music, because he cannot change the date. ;; After a breakup a girl writes down her feelings and goes for long walks. ;; A woman meditates in the evening in order to worry less about her work.
tend-and-befriend theory ^c : After an earthquake a woman looks after the children of her street and calls her friends together. ;; Under pressure at work Lena brings tea for everyone and spends more time with her colleagues.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
case1("y51_cope", 2, """
problem-focused coping = the person tries to change the cause of the stress
emotion-focused coping = the person tries to change his or her feelings about the stress
avoidance = the person turns away from the problem and does nothing about it
social support = other people give help and comfort
""", """
problem-focused coping : A student who does not understand fractions signs up for a tutor. ;; A tenant with a noisy neighbor speaks with the neighbor about quiet hours. ;; A cook who is always short of time prepares half of the dishes the day before. ;; A man with a long way to work looks for an apartment closer to his office.
emotion-focused coping : A patient waits for a result that he cannot influence, and he does breathing exercises. ;; A girl who has lost a final tells herself that second place is also something to be proud of. ;; During a storm that delays her flight a woman listens to calm music.
avoidance : A student has got a letter about his debts and puts it into a drawer without opening it. ;; Instead of preparing for an exam, a boy plays games all night in order not to think of it.
social support : Friends bring food to a family whose house has burned down. ;; A grandmother holds the hand of a frightened patient and stays with him.
""", "Which way of dealing with stress is this?", "Which example fits this way of dealing with stress: {}?")
deck1("y51_deck", 2, """
In which phase of the general adaptation syndrome is the risk of illness the highest? | Exhaustion | Alarm ;; Resistance ;; It is the same in all phases | The resources of the body are used up.
When is emotion-focused coping more useful than problem-focused coping? | When the situation cannot be changed | When a simple action would solve the problem ;; When the exam is still weeks away ;; When a mistake can still be corrected | If something can be changed, working on the cause usually helps more.
Two people lose the same job. One sees a catastrophe and the other an opportunity. Why do they feel different stress? | Stress depends on how a person judges the event | The second person has no nervous system ;; The event was objectively different ;; Only the first person has stress hormones | The interpretation decides whether an event is a threat or a challenge.
Why do people catch colds more easily during long periods of stress? | Stress hormones weaken the immune system | Stress brings viruses into the body by itself ;; Stress lowers the blood pressure to zero ;; Stress improves the immune system too much | This has been shown in experiments with cold viruses too.
Which of these is an example of the work of a health psychologist? | A program that helps people to take their medicine regularly | An operation on the heart ;; A test that measures the intelligence of a class ;; The development of a new vaccine against the flu in a laboratory | Health psychologists study how behavior influences health.
What do studies show about people with many adverse childhood experiences? | On average they have more physical and mental illnesses as adults | They all become ill ;; Their health is better on average, because difficulties make people strong ;; The effects end at the age of eighteen | The risk rises, but support and resilience can protect a person.
How do close relationships influence health on average? | They protect it, because social support reduces stress | They harm it, because other people bring viruses ;; They have no influence at all ;; They help only in childhood | Loneliness is connected with a higher risk of illness.
What does the tend-and-befriend theory add to the idea of fight or flight? | Some people look for others under stress and take care of them | Under stress all people either run away from a danger or fight against it ;; Stress never changes behavior ;; Only animals react to stress | This reaction has been found mostly in women.
Which student uses problem-focused coping before an exam? | The one who divides the topics over the days that are left | The one who eats chocolate to feel better ;; The one who says that grades are not important ;; The one who listens to music in order not to think of it | He changes the situation that causes the stress.
Why is regular exercise recommended to people under stress? | It lowers the stress level and improves mood and sleep | It keeps the alarm reaction going all day ;; It makes the stressors disappear ;; It replaces all social contacts | It is one of the best-studied ways of dealing with stress.
""")
facts1("y51_fact", 1, "stress and health", """
+ Stress can be helpful when it motivates.
+ Lasting stress can weaken the immune system.
+ Lasting stress is connected with high blood pressure.
+ Small daily annoyances can add up.
+ The first phase of the general adaptation syndrome is the alarm reaction.
+ Problem-focused coping works on the cause of stress.
+ Meditation is an example of emotion-focused coping.
+ Social support reduces the effects of stress.
- All stress is harmful.
- Stress has no influence on the body.
- The general adaptation syndrome begins with exhaustion.
- The body is the most resistant to illness in the exhaustion phase.
- Problem-focused coping means ignoring the problem.
- Two people always experience the same event as equally stressful.
- Eustress is stress that makes people ill.
- Experiences in childhood have no effect on the health of adults.
""")
corr1("y51_corr", 2, """
Researchers ask 400 adults how many daily hassles they had in the last month and how often they had a headache. They find {r}. | the number of daily hassles | the number of headaches | 0.34..0.55 | lack of sleep | more hassles ;; fewer hassles | more headaches ;; fewer headaches
Researchers ask 900 older people how much support they get from friends and measure their blood pressure. They find {r}. | support from friends | blood pressure | -0.44..-0.17 | physical activity | more support ;; less support | higher blood pressure ;; lower blood pressure
""")
expt1("y51_expt", 2, """
Researchers randomly assign 120 workers to a course in meditation or to a waiting list. After eight weeks they measure a stress hormone in the saliva of each worker. | the course in meditation | the stress of the workers | the amount of the hormone in the saliva | the workers on the waiting list | the workers in the course | the workers in the course also get shorter working hours | workers
Researchers randomly assign 90 students to write about their worries or about their breakfast for ten minutes before a difficult test. Then they compare the scores. | the topic of the writing | performance under stress | the score on the test | the students who write about their breakfast | the students who write about their worries | the students who write about their worries take the test in a quieter room | students
""")
trend1("y51_trend", 2, """
Healthy volunteers got nose drops with a cold virus. Before that they had been asked how long they had been under strong stress. | duration of the stress | months | 0, 1, 6, 24 | volunteers who fell ill | % | 27, 35, 52, 63 | The longer the stress had lasted, the more often the volunteers fell ill | Volunteers without stress fell ill most often ;; Short stress was more dangerous than long stress ;; The duration of the stress did not matter | Lasting stress weakens the immune system | Stress creates viruses in the blood ;; Volunteers under stress got more virus ;; The volunteers with stress had been vaccinated | All of them got the same virus, so the difference lies in the defense of the body.
A sensor recorded a stress hormone during an exam period. The last exam took place in week 6. | week | - | 1, 2, 4, 6, 7 | stress hormone | nmol/L | 310, 460, 470, 480, 250 | The level was high and steady during the exam weeks and fell after the last exam | The level fell during the exam weeks ;; The level was highest after the last exam ;; The level rose evenly in all weeks | The student was in the resistance phase until the exams were over | The student had no stress during the exams ;; The alarm reaction began only after the last exam ;; The student was asleep during the exam weeks | After the resistance phase, when resources are used up, people often fall ill.
""")
order1("y51_order", 2, """
a long period of stress | the person meets the stressor ; alarm reaction ; resistance phase ; exhaustion phase | These are the phases of the general adaptation syndrome, after the stressor appears.
""")

# ================= 5.2 positive psychology =================
Y52 = """
positive psychology = the study of what makes people happy, strong, and healthy
subjective well-being = how satisfied a person is with his or her own life
gratitude = awareness of the good things in one's life and thankfulness for them
resilience = the ability to recover after hard times
posttraumatic growth = a positive change that follows the struggle with a terrible experience
signature strengths = the good qualities that are the most typical of a person
wisdom = the virtue of curiosity, love of learning, and good judgment
courage = the virtue of bravery, honesty, and perseverance in the face of difficulties
humanity = the virtue of love, kindness, and understanding for others
justice = the virtue of fairness, teamwork, and good leadership
temperance = the virtue of self-control, modesty, and forgiveness
transcendence = the virtue of hope, humor, gratitude, and a sense of beauty and meaning
"""
terms1("y52_term", 1, Y52)
case1("y52_virtue", 1, Y52, """
wisdom : Ilya reads about everything, asks many questions, and thinks before he gives advice. ;; A woman looks at a problem from several sides before she judges, and she loves to learn new things.
courage : Although everyone is silent, Dana tells the class that the joke about a classmate was mean. ;; After three failures a boy tries again, and he admits his mistakes openly.
humanity : Aigul notices when someone is sad, and she listens for hours. ;; A man cooks for his sick neighbor and is always warm to others.
justice : As captain of the team Alem makes sure that everyone may play, including the weaker players. ;; A girl divides the prize money fairly and does her share of the work.
temperance : Although he is furious, Mark stays calm and later forgives his friend. ;; A woman does not boast about her medals, and she stops eating when she has had enough.
transcendence : On a mountain Sara is moved by the beauty of the sunrise and feels that she is a part of something larger. ;; Even in the hospital a man keeps his hope and his sense of humor.
""", "Which of the six virtues does this show best?", "Which person shows this virtue best: {}?")
case1("y52_case", 1, Y52, """
gratitude : Every evening Nurai writes down three things that went well, and after some weeks she is more satisfied with her life. ;; A man writes a letter of thanks to his old teacher and reads it to her.
resilience : After the loss of his job Pavel is sad for some weeks. Then he looks for new work and is soon his old self again. ;; A girl changes schools four times, and each time she soon makes friends and learns well.
posttraumatic growth ^r : After surviving a serious accident a woman values each day more than before, and her friendships have become deeper. ;; A man who was a prisoner of war says that the terrible time has shown him what is really important, and he now helps others.
signature strengths : Creativity and kindness are Timur's most typical qualities. He uses them every day and is happy with his work. ;; A psychologist advises a student to find out what she is naturally good at and to use it in a new way each week.
subjective well-being : Researchers ask: “How satisfied are you with your life, from 0 to 10?” ;; A man with a small house and a low income says that he is very happy with his life.
positive psychology : A researcher does not ask what makes people ill but what makes life worth living. ;; A project studies why some schools have especially cheerful students.
""" + "problem-focused coping = a person deals with stress by changing its cause : Instead of complaining about the cold classroom, a student talks to the principal about the heating.\n", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y52_deck", 2, """
How does positive psychology differ from most of earlier psychology? | It studies strengths and well-being and not only disorders | It denies that disorders exist ;; It uses no scientific methods ;; It uses no data and relies on the experience of wise people | It complements the study of illness.
What is the difference between resilience and posttraumatic growth? | Resilience is a return to the earlier state, and growth goes beyond it | Resilience goes beyond the earlier state, and growth is only a return to it ;; Growth means that the trauma was not bad ;; They are two names for the same thing | After growth a person feels changed for the better in some ways. The suffering is real nevertheless.
Which exercise has raised well-being in several experiments? | Writing down each week what one is grateful for | Writing down each week who has hurt one ;; Comparing oneself with the richest people ;; Avoiding all difficult tasks | Gratitude directs attention to the good sides of life.
More money makes people happier, but the effect becomes smaller as the income rises. What explains this? | People get used to what they have and compare themselves with others | Rich people no longer have feelings ;; People with a high income are ill more often than people with a low income ;; Money lowers intelligence | This is why new purchases make people happy for a short time only.
A person uses his signature strengths in a new way each day for a week. What do studies lead us to expect? | His well-being rises | His well-being falls sharply ;; His personality changes completely ;; His intelligence doubles | The effect is stronger when he goes on after the week.
Why must researchers be careful with the sentence “grateful people are healthier, so gratitude makes healthy”? | The data may be correlational, and health could also lead to gratitude | Gratitude cannot be measured at all ;; Healthy people are never grateful ;; A correlation always shows the cause, but not the direction of the effect | Only an experiment can show that gratitude is the cause.
Which question would a positive psychologist ask about a class that had to live through a flood? | What helped many of the students to recover so well? | Who is to blame for the flood? ;; Which student has the lowest score? ;; How deep was the water? | The interest lies in resilience and in resources.
Which pair of virtue and example is correct? | Temperance: forgiving someone and keeping one's temper | Justice: admiring a sunset ;; Humanity: learning a new language out of curiosity ;; Wisdom: helping to carry a neighbor's bags | Beauty belongs to transcendence, learning to wisdom, and kindness to humanity.
""")
facts1("y52_fact", 1, "positive psychology", """
+ Positive psychology studies well-being and strengths.
+ Writing down what one is grateful for can raise well-being.
+ Resilient people recover after difficult events.
+ Some people report positive changes after a trauma.
+ Using one's signature strengths is linked with greater happiness.
+ Courage and justice belong to the six categories of virtues.
+ Well-being is often measured by asking people about it.
- Positive psychology studies only mental disorders.
- Every trauma leads to growth.
- Gratitude lowers well-being.
- Resilience means never feeling sad.
- Intelligence is one of the six categories of virtues.
- Happiness depends only on income.
- Posttraumatic growth means that the trauma was pleasant.
""")
corr1("y52_corr", 2, """
Researchers ask 1000 adults how grateful they are and how satisfied they are with their life. They find {r}. | gratitude | satisfaction with life | 0.34..0.57 | good health | more gratitude ;; less gratitude | more satisfaction ;; less satisfaction
Researchers ask 350 students how often they help others as volunteers and how lonely they feel. They find {r}. | volunteer work | loneliness | -0.45..-0.17 | an outgoing personality | more volunteer work ;; less volunteer work | more loneliness ;; less loneliness
""")
expt1("y52_expt", 2, """
Researchers randomly assign 180 adults to write down every evening three good things or three random events of the day. After a month they measure the well-being of each adult. | the kind of diary | well-being | the score on a questionnaire about satisfaction with life | the adults who write down random events | the adults who write down good things | the adults with good things also get a phone call every week | adults
Researchers randomly assign 96 teachers to use one of their signature strengths in a new way each week or to keep to their usual routine. At the end of the term they measure the satisfaction of the teachers. | the use of signature strengths | satisfaction at work | the rating on a scale from 1 to 10 at the end of the term | the teachers who keep to their routine | the teachers who use their strengths in new ways | the teachers with the new task have smaller classes | teachers
Researchers randomly assign 70 students to do a kind act for another person every day or to keep a diary about the weather. After ten days each student rates his or her happiness. | doing kind acts | happiness | the rating on a scale from 0 to 100 | the students who write about the weather | the students who do kind acts | the students with the kind acts are on vacation | students
""")
trend1("y52_trend", 2, """
Adults wrote down every evening for a week what had gone well. Their well-being was measured before and after. | time | - | before, after one week, after one month, after six months | well-being | points | 58, 61, 66, 69 | Well-being rose and was the highest after six months | Well-being fell after the first week ;; Well-being was the highest before the exercise ;; Well-being did not change | Many went on with the exercise, and it directed their attention to good events | The exercise took their sleep away ;; The adults forgot how to use the scale ;; Good events occur only after writing | Without a comparison group other explanations remain possible. A good study needs one.
Researchers asked people how happy they were before and after a great event in their life. | time | - | month before, week of the event, half a year later, two years later | happiness | points | 6.9, 8.6, 7.3, 6.9 | Happiness rose for a short time and then returned to the earlier level | Happiness stayed at its highest level for two years ;; Happiness fell in the week of the event ;; Happiness never changed | People get used to good things | The event was forgotten after a week ;; The scale was different each time ;; Happiness depends only on the day of the week | Getting used to good things is called adaptation. The same often happens after bad events.
""")

# ================= 5.3 explaining disorders =================
Y53 = """
dysfunction = a person can no longer cope with everyday life, school, or work
distress = a person suffers from his or her own state
deviation = behavior differs strongly from the norms of the society
stigma = a negative attitude toward people because of their disorder
DSM = the manual of the American Psychiatric Association for classifying mental disorders
ICD = the classification of diseases by the World Health Organization, which includes mental disorders
eclectic approach = a therapist combines ideas from several perspectives
behavioral perspective = disorders come from harmful learned associations and habits
psychodynamic perspective = disorders come from unconscious conflicts, often from childhood
humanistic perspective = disorders come from a lack of support and from unused potential
cognitive perspective = disorders come from harmful thoughts and beliefs
biological perspective = disorders come from genes, the brain, and chemical processes in the body
sociocultural perspective = disorders come from harmful conditions in society, relationships, and culture
biopsychosocial model = biological, psychological, and social factors work together
diathesis-stress model = a disorder develops when a vulnerability meets stress
"""
terms1("y53_term", 1, Y53)
case1("y53_view", 2, Y53, """
behavioral perspective : A man avoids elevators. Each time he avoids one, his fear drops, and this rewards the avoidance. ;; A girl is afraid of water, because she learned to connect it with an accident.
psychodynamic perspective : A therapist explains a woman's depression by anger at her mother that she is not aware of. ;; A psychologist looks for the root of an anxiety in a forgotten conflict of early childhood.
humanistic perspective : A counselor says that a student is depressed because he has always lived by the expectations of others and not by his own goals. ;; A therapist explains a crisis by the feeling of never having been accepted as a person.
cognitive perspective : A psychologist sees the cause of a depression in the belief “I ruin everything”. ;; A man has panic attacks because he takes every fast heartbeat for a heart attack.
biological perspective : A doctor explains schizophrenia by too much activity of dopamine. ;; Researchers look for genes that are more common among people with bipolar disorder.
sociocultural perspective : A researcher connects the rise of eating disorders with the ideal of beauty in the media. ;; A psychologist explains high rates of depression in a town by unemployment and discrimination.
biopsychosocial model ^m : A therapist says that a depression has come from a family tendency, hopeless thoughts, and loneliness after a move, all together.
diathesis-stress model ^m : Two sisters have the same genetic risk. Only the one who lost her home in a war falls ill. ;; A young man with a family risk for schizophrenia falls ill after months of great pressure at the university.
""", "Which perspective or model does this explanation fit best?", "Which explanation fits this best: {}?")
case1("y53_crit", 1, Y53, """
dysfunction ^d : Since last spring Sabina has not been able to go to school or to meet friends. ;; A man washes his hands so often that he loses his job.
distress ^d : Vadim does his work well, and no one notices anything, but inside he suffers every day. ;; A woman is tortured by thoughts that she does not want to have.
deviation ^d : A man walks through the city in winter without clothes and speaks loudly with trees. ;; A person's behavior seems strange to everyone in his own culture.
stigma : A company does not invite an applicant, because he was once treated for depression. ;; A student hides her therapy, because she is afraid of jokes.
eclectic approach : A psychologist uses exercises for changing thoughts, talks about childhood, and works together with a doctor. ;; A therapist says that no single theory explains every client, and chooses what helps.
DSM : Before making a diagnosis, a psychologist in the United States compares the symptoms with the criteria in a manual of psychiatrists.
ICD : A hospital in Europe reports its diagnoses with the codes of the World Health Organization.
""", "Which concept fits this situation best?", "Which situation fits this concept best: {}?")
deck1("y53_deck", 2, """
Why is deviation from the norm alone not enough for a diagnosis? | Unusual behavior can be harmless, and norms differ between cultures and times | Norms are the same in all cultures, so nobody can deviate from them for a long time ;; All disorders are invisible ;; Only doctors may behave unusually | A person who collects umbrellas is unusual and not ill. Distress and dysfunction matter too.
Which advantage does a diagnosis have? | It helps to choose a treatment and makes communication between experts easier | It explains the whole personality of a person and shows how the person will always behave ;; It protects everyone from stigma ;; It makes research unnecessary | A possible disadvantage is that people see only the label.
In a famous study healthy people were admitted to hospitals after saying that they heard voices. Then they behaved normally, but the staff saw many things as symptoms. What does this show? | A label can influence how behavior is interpreted | Healthy people do not exist ;; Hospitals never make mistakes ;; Hearing voices is always invented | Later the study was criticized too, but the danger of labels is real.
Why do the DSM and the ICD appear in new editions? | Research and society change, and with them the criteria | The publishers want a new cover ;; The old disorders have all been cured ;; The number of disorders must be the same as the number of countries | The classifications are adapted to new knowledge.
Identical twins share all their genes. If one of them has schizophrenia, the other has it in about half of the cases. What does this suggest? | Genes are important, but other factors are needed too | Genes do not matter ;; Genes alone decide ;; The twins must have been raised apart in different homes | This fits the diathesis-stress model.
Why should a psychologist know the culture of a client? | What counts as normal and how suffering is expressed differ between cultures | Disorders exist only in some cultures ;; The genes of each culture are so different that each culture has its own disorders ;; Culture replaces the diagnosis | Otherwise a normal custom could be taken for a symptom.
How can the stigma of mental disorders be reduced? | By contact with people who have a disorder and by correct information | By not speaking about disorders ;; By jokes in movies ;; By treating all patients in hospitals far away from the other people | Many people do not look for help because of stigma.
What does a therapist with an eclectic approach do? | Chooses methods from several perspectives to suit the client | Uses only medicine ;; Refuses every diagnosis ;; Follows one theory for all clients | Most psychologists work in this way.
How would the evolutionary perspective look at disorders? | It asks whether the behavior lowers the chances of survival | It looks for unconscious wishes ;; It counts rewards and punishments ;; It asks which rewards have made the behavior more frequent | Some fears may have been useful once and are too strong today.
Which statement agrees with the biopsychosocial model? | Sleep, genes, thoughts, and family should be considered together | The brain alone causes all disorders ;; A disorder always has exactly one cause ;; Only society has to change | The model combines several levels.
""")
facts1("y53_fact", 1, "defining and explaining disorders", """
+ Dysfunction, distress, and deviation are considered in a diagnosis.
+ The DSM is published by the American Psychiatric Association.
+ The ICD is published by the World Health Organization.
+ A diagnosis can lead to stigma.
+ The cognitive perspective looks at harmful thoughts.
+ A genetic risk does not always lead to a disorder.
+ Most psychologists combine several perspectives.
- Every unusual behavior is a mental disorder.
- The DSM has never been changed.
- A diagnosis can be made by anyone after a short talk.
- The behavioral perspective looks for unconscious conflicts.
- In the diathesis-stress model stress alone causes every disorder.
- Culture has no influence on what is regarded as a disorder.
- The biological perspective explains disorders by the lack of acceptance.
""")
trend1("y53_trend", 2, """
The table shows how often relatives of people with schizophrenia develop the disorder in the course of their life. | relative | - | nobody in the family, cousin, brother or sister, identical twin | people who fall ill | % | 1, 2, 9, 48 | The closer the relationship is, the higher the risk is | Cousins have the highest risk ;; The risk is the same for all relatives ;; Identical twins always fall ill together | Genes contribute to the disorder, but they do not decide alone | The disorder is passed on by infection within a family ;; Only the surroundings matter ;; Genes alone cause the disorder in every case | If genes alone decided, the value for identical twins would be 100%.
Researchers followed people with and without a genetic risk for depression and counted stressful events. The table is for people with the risk. | stressful events | - | 0, 1, 2, 4 | people with a depression | % | 10, 14, 28, 43 | With more stressful events more people fell ill | Without stress most of the people fell ill ;; The number of events did not matter ;; People with four events fell ill the least | A vulnerability and stress work together | Stress changes the genes that people inherit from their parents ;; The genetic risk protects people from stress ;; Depression comes from genes alone | This is the diathesis-stress model.
""")
expt1("y53_expt", 2, """
Researchers randomly assign 130 students to meet a person who tells about his or her own depression or to read a leaflet about depression. Then they measure how willing each student is to sit next to a person with the disorder. | the form of information | stigma | the score on a scale of social distance | = the students who read the leaflet | the students who meet the person | the meeting takes place during a pleasant class trip | students
Researchers randomly assign 90 doctors to read a description of a patient with the word “schizophrenia” or without it. Each doctor rates how dangerous the patient is from 1 to 10. The rest of the text is the same. | the label in the description | the judgment about the patient | the rating on a scale from 1 to 10 | the doctors who read the text without the label | the doctors who read the text with the label | the doctors with the label have less time for reading | doctors
""")

# ================= 5.4 neurodevelopmental, schizophrenic, and mood disorders =================
Y54 = """
attention-deficit/hyperactivity disorder = lasting inattention, restlessness, and impulsive behavior that do not fit the age
autism spectrum disorder = difficulties in social communication together with repetitive behavior and narrow interests
schizophrenia = a severe disorder with delusions, hallucinations, and disorganized thinking, speech, or movement
delusion = a false belief that a person holds on to against all evidence
hallucination = a perception without a real stimulus, such as hearing voices
word salad = words are joined together without any meaning
catatonia = the person stays motionless in one position for a long time or makes pointless movements
flat affect = the person shows hardly any emotion
positive symptom = something is added to normal experience, such as a hallucination
negative symptom = something normal is missing, such as the expression of feelings
dopamine hypothesis = schizophrenia is connected with too much activity of a certain neurotransmitter
major depressive disorder = at least two weeks of deep sadness or loss of interest, with changes in sleep, appetite, and energy
persistent depressive disorder = a milder depression that lasts for at least two years
bipolar I disorder = a full manic episode of at least a week, which may alternate with depression
bipolar II disorder = a milder, shorter high phase (hypomania) alternates with major depression
mania = a period of extreme energy, little sleep, and risky decisions
"""
terms1("y54_term", 1, Y54)
case1("y54_case", 1, Y54, """
attention-deficit/hyperactivity disorder : Since first grade Artem has not been able to sit still, calls out answers, and loses his things every day, at school and at home. ;; A girl starts ten tasks, finishes none, and misses what people say to her, although she hears well.
autism spectrum disorder : A boy of four hardly looks at anyone, lines up his toy cars for hours, and is very upset when his daily routine changes. ;; A girl knows everything about trains, speaks about nothing else, and does not notice when others are bored.
schizophrenia ^s : For months Rustam has been hearing voices that comment on what he does. He believes that the television sends him secret messages, and his speech jumps from one topic to another.
major depressive disorder ^m : For a month Zhanar has felt empty. She no longer enjoys anything, hardly eats, and wakes up at four every morning. ;; For five weeks a man has hardly been able to get out of bed, feels worthless, and has lost interest in his hobbies.
persistent depressive disorder ^m : For three years Nikolai has been in low spirits almost every day. He goes to work, but nothing gives him real pleasure.
bipolar I disorder ^m : For ten days Erik has hardly slept, he has spent all his savings on twelve bicycles, and he is convinced that he will soon be president. Last winter he was deeply depressed. ;; A woman talks without a break, starts five companies in a week, and has to be taken to a hospital. Months later she can hardly get up for sadness.
bipolar II disorder ^m : For four days Lina was unusually energetic and full of ideas, but she could work normally. Several times before she had been severely depressed for weeks.
""", "Which disorder does this description fit best?", "Which description fits this disorder best: {}?")
case1("y54_symp", 2, Y54, """
delusion : A man is sure that his neighbors control his thoughts through the electric socket. ;; A woman believes that she is the lost queen of an ancient country and that everybody knows it.
hallucination : A student hears a voice that insults her, although no one is in the room. ;; A man sees insects on the wall that nobody else can see.
word salad : “Chair the green of because Tuesday walking sky,” a patient answers to the question about his name.
catatonia : A patient holds her arm in the air for hours and does not react when someone speaks to her. ;; For a whole afternoon a man sits completely still in the same unusual position.
flat affect : A man speaks about the death of his dog and about the weather in the same voice and with the same face. ;; At her own birthday party a patient shows neither joy nor annoyance, and her face does not move.
mania : A man sleeps two hours a night, talks without pause, and gives away his car. ;; Full of energy, a woman paints her whole apartment at three in the morning and books four trips around the world.
""", "Which symptom is this?", "Which description fits this symptom: {}?")
case1("y54_cause", 3, """
genetic cause = the disorder runs in families or is linked with certain genes
neurotransmitter = the activity of a chemical messenger in the brain is unusual
influence before birth = an infection or another harm to the mother during pregnancy
cognitive cause = a way of thinking keeps the disorder going
social or cultural cause = poverty, loneliness, or discrimination contributes
behavioral cause = rewards, or the lack of them, shape the behavior
""", """
genetic cause : If one identical twin has bipolar disorder, the other one has it much more often than a fraternal twin does. ;; The biological relatives of adopted children with schizophrenia have the disorder more often than the adoptive relatives.
neurotransmitter : Medicines that block receptors for dopamine reduce hallucinations. ;; Many medicines against depression raise the amount of serotonin in the synapse.
influence before birth : After a flu epidemic more of the children who were in the womb at the time later develop schizophrenia.
cognitive cause : A man with depression turns a small mistake over in his mind for days and concludes that he is a failure. ;; A woman explains every failure by her own worthlessness and every success by luck, and her mood sinks.
social or cultural cause : In a town with high unemployment the number of people with depression rises. ;; An old man has lost all his friends and becomes depressed in his loneliness.
behavioral cause : After a move a girl no longer does the things that used to bring her praise and joy. She does less and less, and becomes depressed.
""", "Which kind of possible cause does this point to?", "Which finding points to this kind of cause: {}?")
deck1("y54_deck", 2, """
What is the difference between a delusion and a hallucination? | A delusion is a false belief, and a hallucination is a false perception | A delusion is a false perception, and a hallucination is a false belief ;; A delusion occurs only in dreams ;; A hallucination can always be corrected by an argument | “The secret service is following me” is a delusion. Hearing footsteps that do not exist is a hallucination.
Which of these is a negative symptom of schizophrenia? | Flat affect | Hearing voices ;; A delusion of grandeur ;; Word salad | “Negative” means that something normal is missing. It does not mean “bad”.
How does bipolar II disorder differ from bipolar I disorder? | The high phases are milder and shorter, and there is no full mania | There are no depressive phases ;; It occurs only in children ;; The depressive phases are milder, and the manic phases are more severe | The depressive phases can be just as severe.
A movie shows a person with “two personalities” and calls it schizophrenia. What is wrong? | Schizophrenia is not a split into several persons | People with schizophrenia have no symptoms ;; Schizophrenia is a mood disorder that begins in childhood ;; Schizophrenia occurs only in movies | Several identities belong to dissociative identity disorder.
For a diagnosis of ADHD, why must the symptoms appear in more than one place, such as at home and at school? | Otherwise the cause could lie in one particular situation | Children behave the same everywhere ;; A diagnosis is valid only if two institutions have made it ;; ADHD occurs only at school | A boring lesson alone does not make a disorder.
Why do psychologists speak of a “spectrum” in autism? | The strength and the combination of the features differ very much from person to person | Autism passes through a number of colors, from mild in childhood to severe in old age ;; Autism passes after some years ;; Autism is a type of schizophrenia | Some people need help all day, and others live and work independently.
What does the dopamine hypothesis rest on? | Medicines that block dopamine reduce hallucinations and delusions | People with schizophrenia have no dopamine ;; Dopamine is found only in sick people ;; Medicines that raise the amount of dopamine cure schizophrenia within days | The hypothesis explains the positive symptoms better than the negative ones.
After the death of his wife a man is very sad for some days, but he can still laugh with his grandchildren. Why is this not a major depressive disorder? | It is normal grief, and the criteria of time and severity are not met | Men cannot become depressed ;; Sadness is never a symptom ;; A depression begins only if sadness has lasted for more than two years | A major depression lasts at least two weeks with several symptoms.
What is typical of acute schizophrenia in comparison with the chronic form? | It begins suddenly, and the chances of recovery are better | It begins in childhood and becomes a little worse every year ;; It has only negative symptoms ;; It occurs without delusions | The chronic form develops slowly and lasts longer.
Why is a person in a manic phase often not a willing patient? | The person feels excellent and does not see a problem | The person sleeps too much ;; The person is too sad to speak ;; The person has no energy | The consequences, such as debts, often become visible only later.
""")
facts1("y54_fact", 1, "these disorders of development, thinking, and mood", """
+ Hearing voices that are not there is a hallucination.
+ A delusion is a false belief.
+ Mania can include little sleep and risky decisions.
+ Major depressive disorder lasts at least two weeks.
+ ADHD begins in childhood.
+ Autism spectrum disorder concerns social communication and repetitive behavior.
+ Genes influence the risk of schizophrenia and bipolar disorder.
+ Flat affect is a negative symptom.
- Schizophrenia means having several personalities.
- Bipolar disorder means changing one's opinion often.
- Persistent depressive disorder lasts only a few days.
- Autism is caused by cold mothers.
- ADHD is only bad manners.
- A hallucination is a perception of something real.
- Depression is simply a lack of will.
- Positive symptoms are pleasant for the patient.
""")
trend1("y54_trend", 2, """
A mood chart shows how a patient felt, from 0 (deeply depressed) to 10 (extremely high). In weeks 9 and 10 the patient hardly slept and spent a great deal of money. | week | - | 1, 3, 5, 7, 9, 10 | mood | points | 2.0, 1.6, 2.4, 5.0, 9.4, 9.7 | A depressed phase was followed by an extremely high one | The mood was even the whole time ;; The mood fell from week to week ;; The mood was high at first and then low | The pattern fits a bipolar disorder | The pattern fits a persistent depressive disorder ;; The pattern fits a specific phobia ;; The pattern fits autism spectrum disorder | Depression with a manic episode points to bipolar I disorder. A diagnosis needs a specialist.
Patients with schizophrenia got a medicine that blocks receptors for dopamine. | week | - | 0, 2, 4, 8 | hallucinations per week | - | 21, 14, 8, 4 | The hallucinations became rarer during the treatment | The hallucinations became more frequent ;; The medicine had no effect ;; The hallucinations stopped on the first day | The positive symptoms are connected with the activity of dopamine | The medicine raises the amount of dopamine ;; The patients had never had hallucinations ;; The hallucinations are caused by too much sleep | This supports the dopamine hypothesis. A study also needs a group with a placebo.
""")

# ================= 5.5 anxiety, trauma, eating, personality =================
Y55 = """
specific phobia = an intense fear of one thing or situation, such as spiders or flying
agoraphobia = fear of places from which escape or help would be difficult, such as crowds or buses
panic disorder = repeated sudden attacks of intense fear with a racing heart and shortness of breath
social anxiety disorder = a strong fear of being watched and judged by others
generalized anxiety disorder = constant worry about many things for at least six months
obsessive-compulsive disorder = intrusive thoughts and repeated actions that are meant to calm them
hoarding disorder = great difficulty in throwing things away, whatever their value
dissociative amnesia = a person cannot remember important things about himself or herself after a shock
dissociative identity disorder = two or more distinct identities appear in one person
posttraumatic stress disorder = after a terrible event a person relives it, avoids reminders, and is always on guard
anorexia nervosa = a person eats far too little, has a very low weight, and is afraid of gaining weight
bulimia nervosa = attacks of overeating followed by attempts to undo them, such as vomiting
obsession = an unwanted thought that returns again and again
compulsion = an action that a person feels forced to repeat
fugue = a person suddenly travels away and does not remember his or her past
"""
terms1("y55_term", 1, Y55)
case1("y55_case", 1, Y55, """
specific phobia ^a : Karina never goes into the cellar, because there could be spiders. Even a photo of one makes her tremble. ;; A man turned down a good job abroad, because he cannot board a plane.
agoraphobia ^a : Sergey does not take the bus or go to the market anymore, because he is afraid that he could not get out or get help. ;; A woman has hardly left her house for a year, for fear of open squares and crowds.
panic disorder ^a : In the supermarket Alma's heart suddenly raced, and she thought that she was dying. It has happened six times since, without a visible reason, and she lives in fear of the next attack. ;; Doctors find nothing wrong with the heart of a man who has had sudden attacks of terror, with sweating and shortness of breath, for months.
social anxiety disorder ^a : Ivan eats alone, because he is afraid that others will watch him and laugh at him. ;; A girl knows the answer but never raises her hand. The thought of everyone looking at her makes her feel sick.
generalized anxiety disorder ^a : For a year Gulnar has been worrying every day about money, health, school, and the weather, although there is no particular reason. She is tired and tense. ;; A man worries about everything from morning till night and cannot say what exactly he is afraid of.
obsessive-compulsive disorder ^o : Before leaving, Denis has to check the stove exactly twelve times, or he is tortured by the thought of a fire. ;; A woman cannot stop thinking about germs, and she washes her hands until they bleed.
hoarding disorder ^o : Only a narrow path leads through the apartment of a man who cannot part with old newspapers and empty bottles.
dissociative amnesia ^d : After a terrible fire a man no longer knows his name or where he lives, although his brain is not injured. ;; A woman is found in another city. She does not know who she is or how she got there.
dissociative identity disorder ^d : At times Vera speaks like a small boy called Tim and later remembers nothing of it. As a child she was badly mistreated.
posttraumatic stress disorder : Since the earthquake Aizada has had nightmares about it, avoids high buildings, and starts at every noise. ;; A former soldier throws himself to the ground when a door slams, and at night he sees the battle again.
anorexia nervosa ^e : Milena weighs far too little, but she sees herself as fat and counts every calorie.
bulimia nervosa ^e : Several times a week a student eats huge amounts in secret and then makes herself vomit. Her weight is normal.
""", "Which disorder does this description fit best?", "Which description fits this disorder best: {}?")
PERS = """
paranoid personality disorder = deep distrust of others without good reason (cluster A)
schizoid personality disorder = no interest in close relationships and little show of feelings (cluster A)
schizotypal personality disorder = odd beliefs and behavior and discomfort in close relationships (cluster A)
antisocial personality disorder = disregard for the rights of others, without guilt (cluster B)
histrionic personality disorder = constant search for attention with dramatic behavior (cluster B)
narcissistic personality disorder = an exaggerated sense of one's own importance and little empathy (cluster B)
borderline personality disorder = unstable relationships, moods, and self-image, and fear of being left (cluster B)
avoidant personality disorder = withdrawal from others out of fear of rejection, although contact is wanted (cluster C)
dependent personality disorder = a strong need to be cared for and trouble making decisions alone (cluster C)
obsessive-compulsive personality disorder = rigid perfection, order, and control in everything (cluster C)
"""
case1("y55_pers", 2, PERS, """
paranoid personality disorder : Gleb believes that his colleagues plot against him, and he reads hidden insults into friendly words. ;; A woman secretly checks the phone of every friend, because she trusts no one.
schizoid personality disorder : Marat lives alone, works alone, and wants it so. Neither praise nor criticism touches him.
schizotypal personality disorder : Inga wears strange clothes, believes that she can read minds, and feels uneasy with people who come close.
antisocial personality disorder : Since his youth Roman has been lying, stealing, and hurting others, and he feels no guilt. ;; A man cheats old people out of their savings and says that it is their own fault.
histrionic personality disorder : When Bella is not the center of attention, she cries loudly or tells an invented, dramatic story.
narcissistic personality disorder : Viktor thinks that he is a genius, demands admiration, and is not interested in the feelings of others. ;; A woman is insulted if she has to stand in line, because she regards herself as someone special.
borderline personality disorder : Today Rita adores her friend, and tomorrow she hates her. She is terrified of being left, and her moods change within hours.
avoidant personality disorder : Timofey would love to have friends, but he stays away from everyone, because he is sure that he would be rejected.
dependent personality disorder : Lada cannot buy a pair of shoes without advice, and she stays with a partner who treats her badly for fear of being alone.
obsessive-compulsive personality disorder : Oleg rewrites every list until it is perfect, never finishes on time, and lets no one help, because no one does it right. He sees nothing wrong with that.
""", "Which personality disorder does this description fit best?", "Which description fits this best: {}?")
case1("y55_cause", 3, """
learned association = a fear was learned by connecting two events
reinforcement = the behavior is kept up by relief or reward
harmful thinking = the person overestimates danger or sees the body in a distorted way
genes and the brain = an inborn vulnerability or activity in the brain
trauma = a terrible event or long mistreatment
culture = ideals and norms of the society
""", """
learned association ^x : Since a dog bit her, Saltanat has been afraid of all dogs. ;; A man had his first panic attack in a tunnel, and now every tunnel makes him afraid.
reinforcement : Each time a man washes his hands, his fear of germs drops for a while, so he washes them more and more often. ;; A woman avoids parties and feels relieved each time, and her fear of people grows.
harmful thinking : A man takes his racing heart for a sign of death, which makes his heart race even more. ;; A girl with a very low weight is convinced that she is fat.
genes and the brain : Identical twins share phobias more often than fraternal twins, even if they grew up apart. ;; Scans show an overactive amygdala in many anxious people.
trauma ^x : A soldier relives an explosion night after night. ;; A woman with several identities was mistreated for years as a child.
culture : Bulimia is more common where magazines show only very thin people. ;; In one country people are mostly afraid of embarrassing others by their own body or gaze.
""", "Which possible cause does this point to?", "Which example points to this cause: {}?")
@tpl("y55_cluster", 2)
def _(R):
    C = {"A": ["paranoid", "schizoid", "schizotypal"], "B": ["antisocial", "histrionic", "narcissistic", "borderline"], "C": ["avoidant", "dependent", "obsessive-compulsive"]}; D = {"A": "odd or eccentric", "B": "dramatic, emotional, or erratic", "C": "anxious or fearful"}
    c = R.choice("ABC"); w = R.randrange(3); x = R.choice(C[c]); o = [y for k in "ABC" if k != c for y in C[k]]; why = f"Cluster {c} ({D[c]}) contains these personality disorders: {', '.join(C[c])}."
    if w == 0: return mc(f"Which personality disorder belongs to cluster {c}, the {D[c]} cluster?", x[0].upper() + x[1:], [y[0].upper() + y[1:] for y in R.sample(o, 3)], why, key=f"y55cl{x}0")
    if w == 1: return mc(f"How can the cluster of the {x} personality disorder be described?", D[c][0].upper() + D[c][1:], [D[k][0].upper() + D[k][1:] for k in "ABC" if k != c] + ["Sudden and short, caused by an infection"], why, key=f"y55cl{x}1")
    return mc(f"Which personality disorder does **not** belong to the same cluster as the {x} personality disorder?", (y := R.choice(o))[0].upper() + y[1:], [z[0].upper() + z[1:] for z in C[c] if z != x], why, key=f"y55cl{x}2") if len(C[c]) > 3 else None
deck1("y55_deck", 2, """
What is the difference between an obsession and a compulsion? | An obsession is a thought, and a compulsion is an action | An obsession is an action, and a compulsion is a thought ;; An obsession is pleasant, and a compulsion is not ;; They are two words for the same thing | The action lowers the anxiety that the thought causes, but only for a short time.
What is the difference between obsessive-compulsive disorder and obsessive-compulsive personality disorder? | In the first a person suffers from unwanted thoughts, and in the second a person regards perfection as right | In the first a person regards perfection as right, and in the second a person suffers from unwanted thoughts ;; The second includes hallucinations ;; In the first a person is proud of the symptoms | The personality disorder is a lasting style of living.
Ataque de nervios is known in Latin America and taijin kyofusho in Japan. What do they show? | Culture influences how anxiety is expressed | Anxiety exists only in two countries ;; Anxiety is always expressed in the same way ;; Culture causes brain injuries | The first resembles panic. In the second people fear that their body or look will offend others.
How do anorexia and bulimia differ? | In anorexia the weight is very low, and in bulimia it is often normal | In anorexia the weight is often normal, and in bulimia it is always very low ;; Bulimia occurs only in old age ;; Anorexia is not dangerous | Both are dangerous. Anorexia has one of the highest death rates of all mental disorders.
Why does avoidance keep a phobia alive? | The relief rewards avoidance, and the person never finds out that nothing happens | Avoidance makes the fear disappear forever ;; Avoidance is a punishment ;; Avoidance creates new memories of danger each time, because something bad really happens | This is negative reinforcement. Therapy therefore works with slow contact.
Who is at the highest risk of posttraumatic stress disorder? | A person who was in great danger and got no support afterward | A person who watched a comedy ;; A person who was slightly late for work ;; A person who lost a board game | Most people recover after a trauma. Support protects them.
Fears of snakes and heights are much more common than fears of cars, although cars are more dangerous. What may explain this? | People are biologically prepared to learn some fears easily | Cars cannot frighten anyone ;; Snakes live in every house ;; People judge every danger by exact statistics from the news | These dangers existed in the time of our ancestors.
Why is dissociative identity disorder debated? | Some researchers believe that suggestions in therapy can contribute to the symptoms | It is the most common disorder of all, and nearly every patient reports it in the first talk ;; It is another name for schizophrenia ;; It occurs without any change in behavior | Others see it as a reaction to severe trauma in childhood.
A woman has a panic attack and then avoids every place in which she could have another one. Which disorder may develop in addition? | Agoraphobia | Anorexia nervosa ;; Hoarding disorder ;; Persistent depressive disorder | The fear of an attack in public often leads to avoiding public places.
What do all personality disorders have in common? | A rigid and lasting pattern of behavior that causes problems and begins by early adulthood | A sudden beginning after an accident or an illness, with full recovery after some weeks ;; A duration of two weeks ;; Hallucinations | They are divided into three clusters.
""")
facts1("y55_fact", 1, "anxiety, trauma, eating, and personality disorders", """
+ A phobia is an intense fear of a certain thing or situation.
+ Panic attacks come suddenly.
+ A compulsion is a repeated action.
+ Posttraumatic stress disorder follows a terrible event.
+ People with bulimia often have a normal weight.
+ Personality disorders are divided into three clusters.
+ Avoidance can keep an anxiety disorder alive.
+ People with social anxiety disorder fear being judged by others.
- Generalized anxiety disorder concerns only one object, such as spiders.
- An obsession is an action that is repeated.
- Dissociative amnesia is caused by an injury of the hippocampus.
- Anorexia nervosa is harmless.
- Everyone who experiences a trauma develops posttraumatic stress disorder.
- The antisocial personality disorder means being shy.
- Agoraphobia is the fear of spiders.
- Hoarding disorder means having a tidy collection of stamps.
""")
trend1("y55_trend", 3, """
A woman with a fear of spiders stayed in a room with a spider in a glass. She rated her fear every few minutes. | time in the room | min | 0, 10, 20, 30, 40 | fear | points | 9.0, 9.4, 6.8, 4.5, 2.9 | The fear rose a little at first and then fell while she stayed | The fear rose the whole time ;; The fear fell to zero at once ;; The fear did not change | If nothing bad happens, the fear response becomes weaker | The spider became smaller ;; Avoidance made the fear disappear ;; The glass rewarded her fear | If she had left after ten minutes, the relief would have strengthened the avoidance.
""")

# ================= 5.6 treatment =================
Y56 = """
psychotherapy = treatment with talks and exercises by a trained professional
evidence-based treatment = a treatment whose effect has been shown in good studies
therapeutic alliance = the trust and cooperation between therapist and client
cultural humility = the therapist respects the culture of the client and is ready to learn
deinstitutionalization = people with disorders are treated in the community and no longer in large hospitals
free association = the client says everything that comes to mind, without choosing
dream interpretation = the therapist looks for hidden meanings in dreams
cognitive restructuring = the client learns to recognize harmful thoughts and to replace them
fear hierarchy = a list of frightening situations from the weakest to the strongest
systematic desensitization = the client relaxes while meeting the feared thing in small steps
aversion therapy = an unwanted behavior is connected with something unpleasant
token economy = desired behavior earns points that can be exchanged for rewards
biofeedback = a device shows body signals, and the client learns to control them
active listening = the therapist repeats in other words what the client has said and how the client feels
group therapy = several people with similar problems meet with a therapist
antidepressant = a medicine that often works by keeping serotonin in the synapse longer
lithium = a medicine against the extreme changes of mood in bipolar disorder
antipsychotic medication = a medicine that blocks receptors for dopamine and reduces hallucinations
tardive dyskinesia = uncontrolled movements, a side effect of some medicines against schizophrenia
transcranial magnetic stimulation = magnetic pulses change the activity of a part of the brain, without surgery
electroconvulsive therapy = an electric current under anesthesia, used for severe depression when nothing else helps
"""
terms1("y56_term", 1, Y56)
case1("y56_case", 1, Y56, """
free association ^p : A client lies on a couch and says whatever comes to mind, even if it seems silly. ;; “Just talk, without sorting your thoughts,” says the therapist and listens for what the client avoids.
dream interpretation ^p : A client tells of a dream about a locked door, and the therapist asks what the door could stand for.
cognitive restructuring : A therapist asks: “What speaks for the thought that everyone hates you, and what speaks against it?” ;; A client writes down “I always fail” and learns to replace it with “This exam went badly, and I can prepare better.”
systematic desensitization ^b : A girl who is afraid of dogs learns to relax. Then she looks at a drawing of a dog, later at a video, and at last she pets a real one. ;; A man with a fear of flying relaxes while he first imagines an airport, then visits one, and finally takes a short flight.
aversion therapy ^b : A man who wants to stop drinking takes a medicine that makes him sick when he drinks alcohol. ;; A girl puts a bitter polish on her nails, so that she stops biting them.
token economy ^b : In a clinic patients get stars for making their beds, and they can exchange them for walks in town. ;; A class collects points for quiet work and gets a film for a hundred of them.
biofeedback ^b : A man with headaches sees the tension of his muscles on a screen and learns to lower it. ;; A woman watches her heart rate on a display while she practices breathing more slowly.
active listening : “It sounds as if you were disappointed because nobody asked you,” says the therapist, and the client nods. ;; A therapist gives no advice, but reflects in warm words what the client feels.
group therapy : Eight people who have lost a partner meet every week with a psychologist and support each other.
lithium ^m : A woman with bipolar disorder takes a medicine every day, and her moods no longer swing between extremes.
antidepressant ^m : A medicine blocks the reuptake of serotonin, and after some weeks a patient feels less hopeless.
antipsychotic medication ^m : A medicine blocks dopamine, and the voices that a patient has been hearing become quieter.
electroconvulsive therapy ^e : A man with a severe depression whom no medicine has helped gets a short current under anesthesia. Afterward he has small gaps in his memory.
transcranial magnetic stimulation ^e : A coil is held against the head of a patient with depression, and magnetic pulses stimulate the cortex. The patient is awake.
""", "Which treatment or technique is this?", "Which example fits this best: {}?")
case1("y56_ther", 2, """
psychodynamic therapy = unconscious conflicts are made conscious
cognitive therapy = harmful thoughts are examined and changed
behavioral therapy = harmful habits and fears are changed through conditioning
humanistic therapy = the client grows through empathy and acceptance
biological treatment = medicines or procedures change the activity of the brain
""", """
psychodynamic therapy : A therapist points out that the client is as angry with her as he once was with his mother. ;; A therapist believes that long silence about a topic shows resistance from the unconscious. ;; A client talks freely about dreams, and the therapist looks for conflicts from childhood.
cognitive therapy : A client keeps a diary of thoughts such as “I am worthless” and checks each of them. ;; A therapist argues energetically against the belief “I must be perfect, or else I am nothing.” ;; A therapist works on a client's negative view of himself, the world, and the future.
behavioral therapy : A boy with autism gets praise and a small reward for each step toward asking for help. ;; A woman with a fear of elevators rides one floor, then three, and then ten. ;; A man connects the smell of cigarettes with a disgusting taste and stops smoking.
humanistic therapy : The therapist accepts the client without conditions and trusts that she will find her own way. ;; A counselor listens, reflects feelings, and gives no advice. ;; A therapist is honest and warm and does not judge what the client tells.
biological treatment : A patient takes a medicine that raises the effect of GABA in order to have less anxiety. ;; A surgeon destroys a tiny area of the brain in a patient whom nothing else has helped. ;; Magnetic pulses are directed at the front part of the brain.
""", "Which kind of treatment is this?", "Which example fits this kind of treatment: {}?")
case1("y56_eth", 3, """
nonmaleficence = the therapist does no harm
fidelity = the therapist is reliable and responsible and keeps the trust of the client
integrity = the therapist is honest and does not promise what is not true
respect for rights and dignity = the therapist respects privacy and the right to decide
cultural humility = the therapist is ready to learn about the culture of the client
evidence-based treatment = the therapist chooses a method that has been shown to work
""", """
nonmaleficence : A therapist ends an exercise, because it would harm the client at this moment. ;; A doctor lowers the dose, because the side effects are dangerous.
fidelity : A therapist does not start a love affair with a client and keeps every appointment. ;; A psychologist hands her clients over to a colleague before she moves away, so that nobody is left without help.
integrity : A therapist says honestly that his method helps only about half of the clients. ;; A psychologist corrects a false report about the success of her treatment.
respect for rights and dignity : A therapist does not tell a neighbor that her client is in treatment. ;; A psychologist explains the treatment and lets the client decide whether to begin it.
cultural humility : A therapist asks what grief means in the family and the religion of her client. ;; A psychologist notices that he knows little about the traditions of a client and asks about them instead of guessing.
evidence-based treatment : Before choosing a method against phobias, a therapist reads a meta-analysis of 60 studies. ;; A clinic stops using a popular exercise, because good studies have found no effect.
""", "Which principle of treatment is this?", "Which example fits this principle: {}?")
deck1("y56_deck", 2, """
What have meta-analyses shown about psychotherapy? | On average it helps more than no treatment | It never helps ;; Only one of its forms helps ;; It helps only children and has no effect on adults | A good relationship between therapist and client is important in all forms.
Why must a study of a new antidepressant have a group with a placebo? | Hope and time alone also make people feel better | The placebo contains a small dose of the medicine ;; Without it the medicine would be dangerous ;; The placebo makes the sample random | The effect of the medicine must be greater than that of the placebo.
Which order is correct for systematic desensitization? | Learn to relax, make a list of fears, meet them step by step | Meet the strongest fear, learn to relax, make a list ;; Make a list, be punished for fear, relax ;; Interpret dreams, make a list, take a medicine | The next step is taken only when the client can relax at the present one.
What can hypnosis be used for, according to research? | Against pain and anxiety | To recover exact memories of childhood ;; To return to an earlier life ;; To raise intelligence | Memories under hypnosis are unreliable, because people are open to suggestion.
Why are lobotomies no longer performed? | They caused great and permanent harm, and better treatments exist | They were too cheap ;; They helped every patient, so there is no one left who needs such an operation ;; They were replaced by free association | Psychosurgery is rare today and very exact.
What is a disadvantage of benzodiazepines, which are used against anxiety? | They can lead to dependence | They raise the activity of all neurons ;; They work only after a year ;; They cause hallucinations in everybody | They strengthen GABA. Therapy is usually the better choice in the long run.
What made deinstitutionalization possible in the 1950s and later? | New medicines against psychosis | The invention of the fMRI ;; A new edition of the ICD ;; The end of all mental disorders | Many people could live at home. Because help in the community was often missing, some became homeless.
What does the cognitive triad consist of? | Negative thoughts about oneself, the world, and the future | Negative thoughts about parents, teachers, and friends ;; Alarm, resistance, and exhaustion ;; The unconscious, dreams, and childhood | Cognitive therapy for depression works on these three.
A therapy combines changing thoughts with practicing new behavior. What is it called? | Cognitive-behavioral therapy | Person-centered therapy ;; Psychosurgery ;; Free association | Dialectical behavior therapy and rational-emotive behavior therapy are special forms of it.
What is an advantage of group therapy over individual therapy? | People see that others have similar problems, and it costs less | The therapist does not need any training ;; Everything remains completely private ;; Each person gets more time alone with the therapist than in individual therapy | In individual therapy there is more time for one person.
A patient has taken a medicine against schizophrenia for years. His mouth and tongue move without his will. What is this? | Tardive dyskinesia | Catatonia ;; A new phobia ;; A sign of recovery | It is a side effect of medicines that block dopamine. Newer ones cause it less often.
For which patients is electroconvulsive therapy considered? | People with severe depression whom other treatments have not helped | People who feel sad for a few days after a disappointment ;; Children with reading problems ;; Everyone with a sleep problem | It is done under anesthesia. Gaps in memory are a possible side effect.
""")
facts1("y56_fact", 1, "treatment", """
+ Psychotherapy helps most people more than no treatment.
+ Trust between therapist and client improves the results.
+ Lithium is used in bipolar disorder.
+ Many antidepressants act on serotonin.
+ Antipsychotic medicines often block dopamine.
+ Person-centered therapists use active listening.
+ Cognitive therapy works on harmful thoughts.
+ Therapists must keep what clients tell them private, with few exceptions.
- Hypnosis recovers exact memories of childhood.
- Psychodynamic therapy works with points and rewards.
- Lobotomy is a common treatment today.
- Systematic desensitization begins with the strongest fear.
- In person-centered therapy the therapist gives strict orders.
- Medicines cure every mental disorder completely.
- Lithium is a medicine against phobias.
- A therapist may begin a love affair with a client.
""")
expt1("y56_expt", 2, """
Researchers randomly assign 200 patients with depression to get a new medicine or a tablet without an active substance. Neither the patients nor the doctors know who gets what. After eight weeks they compare the symptoms. | the substance in the tablet | depression | the score on a questionnaire about symptoms | the patients with the inactive tablet | the patients with the new medicine | the patients with the new medicine also see a therapist every week | patients
Researchers randomly assign 64 adults with a fear of spiders to meet spiders step by step or to talk about their week. Then each adult walks toward a spider. | the kind of treatment | fear of spiders | the distance in centimeters at which the adult stops | the adults who talk about their week | the adults who meet spiders step by step | the adults in the treatment with spiders have a milder fear at the beginning | adults
Researchers randomly assign 150 people who sleep badly to an online course on sleep habits or to a waiting list. A device on the wrist measures their sleep two months later. | the course on sleep habits | insomnia | the number of hours of sleep shown by the device | the people on the waiting list | the people in the course | the people in the course also stop working at night | people
""")
trend1("y56_trend", 2, """
Patients with depression were divided into groups at random. After twelve weeks the researchers counted how many were clearly better. | treatment | - | waiting list, placebo, medicine, therapy, medicine and therapy | patients who are clearly better | % | 20, 34, 50, 52, 64 | The combination of medicine and therapy helped the most patients | The waiting list helped the most patients ;; The medicine alone helped more than the combination ;; The placebo and the medicine had the same effect | The two treatments act in different ways and complement each other | The placebo contains a weak form of the medicine ;; Therapy works only without medicine ;; Waiting is the best treatment | Even on the waiting list some people get better, so a comparison group is necessary.
""")
