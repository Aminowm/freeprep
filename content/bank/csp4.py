"""AP Computer Science Principles: impact of computing (5.1-5.6) and the reading passages of the mocks. English only."""
import math
from .csp3 import *
from .mathlit import ctx

# ================= 5.1 beneficial and harmful effects =================
INNO = [("A navigation app that shows the fastest way", "Drivers lose less time in traffic", "Quiet streets suddenly get a lot of traffic"), ("A program that recognizes faces in photos", "Lost people can be found faster", "People can be followed without their knowledge"), ("A social network for sharing photos", "Friends in different countries stay in touch", "Some users compare themselves with others and feel worse"), ("An app for paying with a phone", "People do not need to carry cash", "Those who have no smartphone are left out in shops without cash"), ("A program that translates speech at once", "Travelers can talk to a doctor in another country", "A wrong translation can lead to a wrong treatment"), ("An online store that suggests products", "Buyers find suitable things faster", "Detailed information about the habits of buyers is collected"),
        ("Cars that drive themselves", "People who cannot drive become more independent", "Professional drivers may lose their work"), ("A program that writes short texts", "A first draft is ready in seconds", "False statements can be spread quickly and in large numbers"), ("Cameras on drones", "Farmers see which plants need water", "People can be filmed in their own gardens"), ("A video site that chooses the next video by itself", "Viewers easily find more about their favorite topics", "Viewers may see only one point of view"), ("A watch that measures the heartbeat", "A dangerous change can be noticed early", "Private facts about health may be seen by others"), ("Online lessons", "Students in villages can listen to good teachers", "Students without a good connection fall behind")]
@tpl("cs51_eff", 1)
def _(R):
    i, j, k = R.sample(range(len(INNO)), 3); s, g, b = INNO[i]; w = R.randrange(2); r, x = (g, b) if w == 0 else (b, g); return mc(f"{s} has different effects. Which of these is a **{'beneficial' if w == 0 else 'harmful'}** effect of this innovation?", r, [x, INNO[j][1 + w], INNO[k][1 + w]], "One innovation can have beneficial and harmful effects at the same time, often for different people. Two of the choices belong to other innovations.", key=f"cs51e{i}{w}{j % 2}")
UNEX = [("A network was made so that researchers could exchange their papers", "People began to buy clothes with its help", ["Researchers in two countries read each other's papers", "Results are published faster", "A group of scientists writes an article together"]), ("A short message service was made so that technicians of a phone company could reach each other", "It became a popular way to flirt and joke with friends", ["A technician reports a broken cable", "The workers get the plan for the day", "The office asks a technician to go to a customer"]), ("Small flying cameras were made for the hobby of taking pictures from above", "Rescuers use them to look for people in the mountains", ["A hobby pilot takes a picture of a lake", "A family films its trip from the air", "Members of a club compare their photos of a city"]), ("A game in which players walk through the city was made for fun", "Shops near the places of the game got many more customers", ["Players collect points in the streets", "Friends play together after school", "Players enjoy a walk in the evening"]), ("A site was made so that students of one university could see each other's photos", "Companies around the world use it to advertise their products", ["Students recognize people from their lectures", "A student shows the photos of a trip to the others", "New students get to know each other"]), ("A map app was made to show drivers the way", "Scientists used the data of its phones to study the spread of an illness", ["A driver finds a new address", "A family avoids a traffic jam", "A tourist finds the way back to the hotel"]), ("A label with a code was made for the parts of cars in a factory", "Restaurants use it to show their menus on phones", ["A worker finds the right part", "The factory counts its parts", "A machine checks which part has arrived"]), ("A camera at a door was made to show who is ringing", "The police ask for its recordings to find a stolen car", ["The owner sees a guest at the door", "The owner speaks with a courier", "The owner knows that the children have come home"])]
@tpl("cs51_unex", 1)
def _(R): i = R.randrange(len(UNEX)); s, e, w = UNEX[i]; return mc(f"{s}. Which of these effects was most probably **not** planned by its authors?", e, w, "Computing innovations are often used in ways that nobody planned. The other three effects are exactly what the innovation was made for.", key=f"cs51u{i}")
deck1("cs51_deck", 1, """
Can the same effect of an innovation be good for one person and bad for another? | Yes, for example an app that brings many visitors helps a cafe and disturbs its neighbors | No, an effect is always good for everyone ;; No, an effect is always bad for everyone ;; Yes, but only if the program has a mistake | The evaluation depends on the point of view.
Who can foresee all effects of a new innovation? | Nobody, because people use innovations in unexpected ways | Its author ;; The first user ;; Every programmer | But developers should try to think of possible harmful uses.
What should developers do about harmful effects that nobody planned? | Watch how the innovation is used and react to problems | Nothing, because they did not plan them ;; Hide them from the users ;; Blame the users and stop all contact | Responsibility does not end with the release.
What is a computing innovation? | A new product or idea that has a program as an important part of it | Any new object made of plastic ;; A mathematical formula without a use ;; A computer that is switched off | It can be a thing, such as a self-driving car, a program, such as an editor for pictures, or an idea, such as online shopping.
Which of these is a computing innovation? | A thermostat that learns when people are at home | A wooden chair ;; A new kind of apple ;; A paper calendar | It works with a program and with data.
How did the internet change scientific work? | Researchers in different countries can share data and results at once | Scientists no longer need any experiments ;; All results are now correct ;; Only one university can publish results | Faster exchange leads to new discoveries.
Targeted advertising shows different ads to different people. What is a possible disadvantage? | Data about the behavior of people is collected, often without their attention | Everyone sees the same ad ;; Shops cannot reach their customers ;; The ads become longer | It can help stores and buyers, but it costs privacy.
A hospital uses a program that finds signs of an illness in pictures. Which concern is the most serious? | Doctors may trust the program even when it is wrong | The pictures are too colorful ;; The program never gets tired ;; The pictures can be sent quickly | Results of programs need a critical look.
A law makes the authors of an app responsible for dangerous uses. What is the aim of such a law? | To make developers think about possible harm in advance | To make apps more expensive ;; To forbid all programs ;; To make programs shorter | People who make innovations have a responsibility.
Why can a fast spread of news over a social network be harmful? | False news spreads just as fast as true news | News is never interesting ;; True news cannot be shared ;; The network becomes slower at night | Speed is useful for warnings and dangerous for rumors.
A machine in a factory now does the work of ten people. Which two-sided effect is the most likely one? | Goods become cheaper, but some workers lose their jobs | Goods disappear, and the workers get richer ;; Nothing changes for anyone ;; The machine has to sleep at night | Automation has winners and losers.
A game for a phone was made for fun. Later doctors use it to train the memory of older people. What is this an example of? | An unplanned beneficial use | A syntax error ;; An unplanned harmful use ;; A use that is against the law | New uses of a program often appear after its release.
What does it mean to evaluate a computing innovation? | To compare its beneficial and harmful effects for different groups | To count the lines of its code ;; To ask only its seller ;; To look at the design of its logo | A good evaluation looks at more than one group of people.
An app makes it easy to rent a flat for a few days. Tourists are happy, but rents for local people grow. What does this show? | An innovation can help one group and harm another one at the same time | Innovations harm only tourists ;; Programs cannot influence prices ;; The app has a logic error | Effects differ between groups and places.
""")
sets1("cs51_set", 1, """
beneficial effect of computing : a translation program helps two people understand each other ; a screen reader lets a blind person read the news ; a warning on the phone reaches people before a storm ; a doctor sees a patient in a far village by video ; a program finds the shortest route for an ambulance ; an online library gives free access to old books
harmful effect of computing : false news spreads to millions of people in an hour ; a hacker publishes private messages ; children spend the whole night with a game ; a program refuses a loan because of a wrong record ; someone is followed with the location data of a phone ; old devices become dangerous waste
""", "Which of these is a {}?", "Which of these is **not** a {}?", "What is this an example of: {}?")
both("cs51", 1, 2, "the effects of computing innovations", """
+ One innovation can have both beneficial and harmful effects
+ People can use an innovation in ways that its authors did not plan
+ The same effect can be good for one group and bad for another
+ Developers should think about possible harmful uses of their programs
+ Not every effect of an innovation can be known in advance
+ Computing has changed the way in which people work and learn
+ Some unplanned uses of innovations are beneficial
+ The fast exchange of information helps scientists in different countries
+ Advertising for chosen groups can help businesses, but it raises questions of privacy
+ A computing innovation can be a physical object, a program, or an idea
+ The effects of an innovation can differ from place to place
- A useful innovation has no harmful effects
- All effects of a program are known before its release
- Only programs with mistakes can be harmful
- An innovation affects only the people who use it directly
- The authors of a program decide how everyone will use it
- If an innovation harms one person, it cannot help another one
- A computing innovation is always a computer
- Unplanned effects are always harmful
- New technology affects everybody in the same way
- A program that is free of charge cannot have harmful effects
- Developers can never influence how their programs are used
""")

# ================= 5.2 digital divide =================
@tpl("cs52_pct", 2)
def _(R):
    pl = R.sample(["the city", "the villages", "the mountains", "the coast", "the capital", "the islands"], 2); n = [R.choice([200, 300, 400, 500, 600, 800, 1000]) for _ in range(2)]; p = R.sample([20, 25, 30, 40, 45, 50, 60, 70, 75, 80, 90, 95], 2)
    if any(x * y % 100 for x, y in zip(n, p)): return None
    h = [x * y // 100 for x, y in zip(n, p)]; t = table(["place", "households", "with internet"], [[a, b, c] for a, b, c in zip(pl, n, h)]); k = R.randrange(2)
    if k == 0: return an(R, f"A study asked households about their connection to the internet.\n\n{t}\n\nWhat percent of the households in {pl[0]} have the internet?", p[0], [p[1], 100 - p[0], p[0] + 5, p[0] - 5], f"$\\frac{{{h[0]}}}{{{n[0]}}} \\cdot 100\\% = {p[0]}\\%$.", "%", key=f"cs52p{n}{p}{pl[0]}")
    a, b = (0, 1) if p[0] < p[1] else (1, 0); return mc(f"A study asked households about their connection to the internet.\n\n{t}\n\nWhich conclusion does the table support?", f"The share of households without the internet is larger in {pl[a]}", [f"The share of households without the internet is larger in {pl[b]}", "The share is the same in both places", f"The people in {pl[a]} do not want to have the internet"], f"{pl[0][0].upper() + pl[0][1:]}: {p[0]} percent have a connection. {pl[1][0].upper() + pl[1][1:]}: {p[1]} percent. The table says nothing about the reasons.", key=f"cs52q{n}{p}{pl[0]}")
CAUS = [("A village in the mountains has no fast connection, because no company has built a line there", "geography"), ("A family cannot pay for a computer for each child", "income"), ("An old man has a phone but does not know how to fill in an online form", "digital skills"), ("A website cannot be read by a program for blind people", "accessibility for people with disabilities"), ("A rule of a country blocks most foreign websites", "laws and restrictions"), ("An island gets the internet only from a slow satellite", "geography"), ("A student does homework on a phone because a laptop is too expensive", "income"), ("A woman who never had computer lessons asks her neighbor to book a doctor's visit online", "digital skills"), ("A video lesson has no subtitles, so a deaf student cannot follow it", "accessibility for people with disabilities"), ("A school in a poor district has one computer for thirty students", "income"), ("A farmer far from the city must drive ten kilometers to get a signal", "geography"), ("A government switches off the mobile network in one region", "laws and restrictions")]
@tpl("cs52_cause", 1)
def _(R):
    i = R.randrange(len(CAUS)); s, c = CAUS[i]; al = sorted({x[1] for x in CAUS} - {c})
    if R.random() < .5: return mc(f"{s}. Which cause of the digital divide is shown here?", up(c), [up(x) for x in R.sample(al, 3)], "The digital divide has several causes: geography, income, skills, accessibility, and laws.", key=f"cs52c{i}")
    o3 = R.sample([x[0] for x in CAUS if x[1] != c], 3); return mc(f"In which situation is this cause of the digital divide the main one: {c}?", s, o3, "The digital divide has several causes: geography, income, skills, accessibility, and laws.", key=f"cs52d{i}{o3[0][:9]}")
HELP = [("Many families in a district cannot pay for the internet.", "Give free access in the library and lend laptops", ["Move all services of the city online at once", "Raise the price of the connection", "Publish an advertisement on the internet"]), ("Older people do not use the online service of a hospital.", "Offer short courses and keep the possibility to call", ["Close the phone line", "Make the letters on the site smaller", "Ask for a new password every day"]), ("A region in the mountains has no cable.", "Build a tower or use satellites for the connection", ["Wait until the people move away", "Send them longer cables by mail", "Make the websites more colorful"]), ("Blind people cannot use the site of a shop.", "Add descriptions of the pictures that a screen reader can read", ["Add more pictures", "Play loud music on the site", "Remove all text"]), ("A school gives homework that can be done only with a fast connection.", "Let the students download the materials at school", ["Give twice as much homework", "Give marks for the speed of the connection", "Allow the homework only for students with a connection"]), ("An app is available only in one language, which a part of the city does not speak.", "Translate the app into the languages of its users", ["Write the same text in capital letters", "Delete the help pages", "Show the text for a shorter time"])]
@tpl("cs52_help", 1)
def _(R): i = R.randrange(len(HELP)); s, r, w = HELP[i]; return mc(f"{s} Which step would reduce the digital divide the most?", r, w, "A good measure removes the real obstacle: the price, the distance, the missing skills, or the missing accessibility.", key=f"cs52h{i}")
deck1("cs52_deck", 1, """
What is the digital divide? | The unequal access of people to computers, the internet, and the skills to use them | The border between two websites ;; The division of a message into packets ;; The difference between 0 and 1 | It exists between countries, regions, and groups of people.
Does the digital divide exist only between rich and poor countries? | No, it also exists inside one country and inside one city | Yes, inside a country everyone has the same access ;; Yes, because the internet is free everywhere ;; No, it exists only between continents | Income, place, age, and education play a role.
A town offers all its services only on a website. Who can be harmed? | People without a connection or without the skills to use it | People with two phones ;; The programmers of the website ;; Nobody, because websites are open to all | A step forward for some can be an obstacle for others.
Why does the digital divide influence education? | Students without a good connection cannot use the same materials | Books cannot be read at home ;; Teachers do not use computers ;; Students with a connection do not study | Access to information is an important resource.
Which group is most likely affected by the digital divide? | Families with a low income in a place without fast connections | Programmers in a large city ;; Students of a university with free access ;; Employees of an internet company | Several causes can add up.
Why do public libraries matter for the digital divide? | They give free access to computers, to the internet, and often to help | They sell the cheapest computers ;; They forbid the use of phones ;; They replace all schools | Free access helps people who cannot afford their own.
How can a government reduce the digital divide? | By paying for lines in regions that are not profitable for companies | By taxing the use of libraries ;; By closing computer classes ;; By moving all offices to one city | Companies often build lines only where there are many customers.
How can the design of a website increase the digital divide? | It needs the newest phone and a very fast connection | It has a clear menu ;; It works on old devices ;; It can be read aloud by a program | Simple pages reach more people.
Who can influence the digital divide? | People, organizations, and governments | Only the users ;; Only the makers of phones ;; Nobody | Decisions about prices, lines, laws, and design all matter.
A survey is done only on the internet. How is this connected with the digital divide? | People without access are not heard, so the result is biased | The survey is always exact ;; The survey is too long ;; Only people without access answer | Missing groups can make the data unfair.
Two schools have the same number of computers, but in one of them nobody teaches how to use them. What is missing? | Digital skills | Electricity ;; Income ;; A law about copyright | Devices alone are not enough.
What is a typical effect of fast internet that comes to a village? | People can study, work, and sell things from home | The village gets more rain ;; The digital divide becomes larger there ;; Books disappear | Access opens new possibilities.
""")
sets1("cs52_set", 1, """
measure that reduces the digital divide : free internet in a library ; computer courses for older people ; cheap connections for families with a low income ; a website that works on old phones ; a new line to a far village ; subtitles in video lessons
measure that increases the digital divide : services that exist only as an app for the newest phone ; higher prices for connections in villages ; the closing of a free computer room ; a site that cannot be used without a mouse or good eyes ; homework that needs expensive programs
""", "Which of these is a {}?", "Which of these is **not** a {}?", "What is this: {}?")
both("cs52", 1, 2, "the digital divide", """
+ Access to the internet differs between countries, regions, and groups of people
+ Income can influence whether a family has the internet
+ People in the country often have slower connections than people in cities
+ Digital skills are a part of the digital divide
+ A website that works with a screen reader helps to reduce the digital divide
+ Public libraries can help people who have no computer at home
+ Governments can influence the digital divide with laws and money
+ The digital divide can influence education and the search for work
+ A survey on the internet does not reach people without access
+ The digital divide can exist inside one city
+ Organizations that make programs can increase or reduce the digital divide
- The digital divide disappeared when smartphones appeared
- The digital divide depends only on the age of people
- Everyone in a rich country has the same access to the internet
- Having a device is always enough, and skills do not matter
- The digital divide means that data is divided into packets
- Moving all services online helps every person in the same way
- Only companies can reduce the digital divide
- The digital divide has no influence on school
- People without the internet do not need any information
- Websites that need the newest devices reduce the digital divide
- The place where people live has nothing to do with their access
""")

# ================= 5.3 bias =================
@tpl("cs53_rate", 2)
def _(R):
    g = R.sample(["men", "women", "children", "adults", "older people", "people with an accent", "left-handed people", "people with glasses"], 2); n = R.sample([100, 200, 250, 400, 500, 800, 1000, 2000], 2); p = R.sample([1, 2, 3, 4, 5, 10, 12, 15, 20, 25, 30], 2)
    if any(x * y % 100 for x, y in zip(n, p)): return None
    e = [x * y // 100 for x, y in zip(n, p)]; s = R.choice(["recognizes spoken words", "recognizes faces", "reads handwriting", "recognizes gestures"]); t = table(["group", "tests", "mistakes"], [[a, b, c] for a, b, c in zip(g, n, e)]); k = R.randrange(3); a, b = (0, 1) if p[0] > p[1] else (1, 0); key = f"cs53r{k}{g}{n}{p}"
    if k == 0: return an(R, f"A program {s}. Here are the results of its test.\n\n{t}\n\nWhat is the share of mistakes for the group “{g[0]}”?", p[0], [p[1], 2 * p[0], Fr(p[0], 2), p[0] + 5], f"$\\frac{{{e[0]}}}{{{n[0]}}} \\cdot 100\\% = {p[0]}\\%$.", "%", key=key)
    if k == 1: return mc(f"A program {s}. Here are the results of its test.\n\n{t}\n\nWhich statement about the program is right?", f"It makes mistakes more often for the group “{g[a]}”", [f"It makes mistakes more often for the group “{g[b]}”", "It makes mistakes equally often for both groups", "Nothing can be said, because the groups have different sizes"], f"The shares must be compared, and not the numbers: {p[a]} percent for “{g[a]}” and {p[b]} percent for “{g[b]}”.", key=key)
    return mc(f"A program {s}. Here are the results of its test.\n\n{t}\n\nWhat is the best first step to make the program fairer?", f"Add more examples of the group “{g[a]}” to the training data and test again", [f"Add more examples of the group “{g[b]}” only", "Publish only the average of both groups", f"Forbid the group “{g[a]}” to use the program"], f"The share of mistakes is higher for “{g[a]}” ({p[a]} percent against {p[b]} percent). A frequent reason is that this group was rare in the training data.", key=key)
BIAS = [("A program for choosing employees learned from old decisions, and the company had hired mostly men.", "It repeats the unfair decisions of the past", "Let people check its decisions and change the training data"), ("A program that recognizes speech was trained with the voices of young people from one city.", "It understands people with other accents worse", "Record voices of people of different ages and from different places"), ("A program that recognizes faces was trained mostly with faces of one skin color.", "It makes more mistakes with the faces of other people", "Use pictures of people with different skin colors"), ("A health app was tested only with adults, but it is also used for children.", "Its advice may be wrong for children", "Test it with data about children before they use it"), ("A program for a bank refuses loans to everyone from one district, because some people there did not pay.", "Honest people are judged by their address", "Do not use the address in the decision"), ("A translation program writes “he” for every doctor and “she” for every nurse.", "It repeats stereotypes from its texts", "Show both forms or ask the user"), ("A program that suggests news learned only from the clicks of its most active users.", "The interests of the other users are hardly seen", "Take the interests of all groups into account"), ("A test of a new app was done only by the friends of its author.", "Problems of other users stay unknown", "Invite testers of different ages and experience"), ("A program for a taxi service sends fewer cars to districts from which there were few orders.", "People in these districts wait even longer and order even less", "Check the waiting time in all districts")]
@tpl("cs53_case", 1)
def _(R):
    i = R.randrange(len(BIAS)); s, e, f = BIAS[i]; w = R.randrange(2); no = ["It becomes completely neutral, because computers have no feelings", "It stops with a syntax error", "It works equally well for everyone", "Its mistakes are spread evenly over all groups of people"] if w == 0 else ["Keep the problem secret", "Use a faster computer", "Test the program again only with the people for whom it already works well", "Forbid the users to complain"]; z = R.sample(no, 3)
    return mc(f"{s} What is the most likely result?" if w == 0 else f"{s} What is the best way to reduce this bias?", e if w == 0 else f, z, "A program takes over the bias of its data and of the decisions of its authors." if w == 0 else "Bias must be looked for and corrected at the place where it arises: in the data, in the algorithm, or in its use.", key=f"cs53c{i}{w}{no.index(z[0]) % 2}")
deck1("cs53_deck", 1, """
What is bias in a program? | A systematic unfairness in its results toward some people | A random mistake that happens once ;; A slow connection ;; A missing bracket | It can come from data, from the algorithm, or from its use.
How can bias get into a program that contains no opinion of its author? | Through the data from which it learns | Through the keyboard ;; Through the electricity ;; It cannot get into such a program | Data often reflects the unfairness of real life.
At which stage can bias appear? | At every stage of the development | Only during the sale ;; Only in the last test ;; Only in the name of the program | The choice of the goal, the data, the algorithm, and the testers can all bring bias.
Why are diverse teams useful against bias? | Their members notice problems that others do not see | They write programs without data ;; They make no mistakes ;; They need no tests | People with different experience ask different questions.
Is a decision of a computer always fair, because a computer has no feelings? | No, it follows the data and the rules that people gave it | Yes, numbers cannot be unfair ;; Yes, if the computer is new ;; No, because computers are angry | The algorithm can repeat human bias.
A program was accused of being unfair to one group. What should its developers do? | Compare its results for different groups and correct the cause | Say that the program is neutral ;; Delete the results of the group ;; Change the color of the program | Bias can be measured and reduced.
A search for “scientist” shows only pictures of old men. What is the problem? | The results repeat a stereotype and do not show the real variety of scientists | The pictures are too large ;; Scientists do not use computers ;; There is no problem | Such results can influence how people think.
Can a program have bias although its authors did not want it? | Yes, bias is often not intended | No, bias is always planned ;; No, because programs are tested ;; Yes, but only in games | This is why one must actively look for it.
Why can removing the column “gender” from the data be not enough? | Other columns, such as hobbies or the name of a school, can still be connected with it | The table becomes too short ;; The program does not run without it ;; The column comes back by itself | Bias can hide in connected values.
What helps to find bias in a program before its release? | Testing it with people from many different groups | Testing it with the same ten people ;; Reading the code very fast ;; Waiting for the first complaint | Different groups can get different results.
Which training data is the best for a program that recognizes the handwriting of all students in a country? | Samples from students of different regions, ages, and schools | Samples from the best class of one school ;; Samples of one teacher ;; Printed letters | The data should represent all future users.
Who is responsible for reducing bias in a program? | The people who develop and use it | The computer ;; Only the people who are harmed by it ;; Nobody | It is a part of the responsibility of developers.
""")
both("cs53", 1, 2, "bias in computing", """
+ A program can repeat the bias that is in its data
+ Bias can appear at every stage of the development of a program
+ Bias is often not intended
+ Testing with different groups of users helps to find bias
+ A program that works well for most people can still be unfair to some
+ The results for different groups should be compared
+ People must look for bias actively and reduce it
+ Training data should represent the people who will use the program
+ Decisions of the past can be unfair, and a program can learn this
+ The choice of the data is a decision that can bring bias
+ A diverse team can notice a bias that others would miss
- A computer is always fair, because it has no feelings
- Bias comes only from programmers who want to harm somebody
- A large amount of data never has any bias
- If the average result is good, there is no bias
- Bias can be found only after many years
- Nothing can be done about bias in a program
- A program with bias always stops with an error message
- Only programs about people's money can have bias
- Data from one school represents all the students of a country
- It is enough to remove the names from the data to make every decision fair
- Bias in a program is the same as a slow program
""")

# ================= 5.4 crowdsourcing =================
@tpl("cs54_rate", 2)
def _(R):
    c = [R.randint(0, 12) for _ in range(5)]; n = sum(c)
    if n < 5: return None
    t = sum((i + 1) * x for i, x in enumerate(c)); th = R.choice(["A cafe", "A film", "An app", "A book", "A museum", "A bicycle path"]); k = R.randrange(2); tb = table(["stars", 1, 2, 3, 4, 5], [["ratings", *c]])
    if k == 0:
        v = Fr(t, n)
        if v.denominator not in (1, 2, 4, 5, 10): return None
        return an(R, f"{th} was rated by users of a site.\n\n{tb}\n\nWhat is the average rating?", v, [Fr(5 + 4 + 3 + 2 + 1, 5) if v != 3 else Fr(7, 2), v + Fr(1, 2), v - Fr(1, 2), v + 1 if v < 4 else v - 1], f"The sum of all stars is {t}, and there are {n} ratings: $\\frac{{{t}}}{{{n}}} = {n_(v)}$.", key=f"cs54a{c}{th}")
    hi = c[3] + c[4]; p = Fr(100 * hi, n); return an(R, f"{th} was rated by users of a site.\n\n{tb}\n\nWhat percent of the users gave 4 or 5 stars?", p, [100 - p, Fr(100 * c[4], n) if c[3] else None, p / 2, p + 5 if p < 90 else p - 5], f"${c[3]} + {c[4]} = {hi}$ of {n} ratings: $\\frac{{{hi}}}{{{n}}} \\cdot 100\\% = {n_(p)}\\%$.", "%", key=f"cs54p{c}{th}") if p.denominator in (1, 2, 4, 5) and 0 < p < 100 else None
@tpl("cs54_vote", 2)
def _(R):
    an_ = R.sample(["fox", "deer", "owl", "hare", "wolf", "bear"], 3); m = R.choice([5, 6, 7]); rows, res = [], []
    for i in range(4):
        v = [R.choice(an_) for _ in range(m)]; top = sorted(an_, key=lambda x: -v.count(x))
        if v.count(top[0]) == v.count(top[1]): return None
        rows.append([f"{i + 1}", *[v.count(x) for x in an_]]); res.append(top[0])
    need = R.choice([m // 2 + 1, m - 1]); k = R.randrange(2); tb = table(["photo", *an_], rows)
    if k == 0: a = R.choice(an_); return an(R, f"Volunteers look at photos of animals in a forest and choose the animal that they see. The table shows the number of votes.\n\n{tb}\n\nThe animal with the most votes is accepted. In how many of the four photos is it the {a}?", res.count(a), [x for x in (0, 1, 2, 3, 4) if x != res.count(a)], "The accepted animals are: " + ", ".join(f"photo {i + 1} – {x}" for i, x in enumerate(res)) + ".", key=f"cs54v{rows}{a}")
    c = sum(max(r[1:]) >= need for r in rows); return an(R, f"Volunteers look at photos of animals in a forest and choose the animal that they see. Each photo is shown to {m} people. The table shows the number of votes.\n\n{tb}\n\nAn answer is accepted only if at least {need} of the {m} people agree. In how many photos is an answer accepted?", c, [x for x in (0, 1, 2, 3, 4) if x != c], "The largest numbers of equal votes are " + ", ".join(str(max(r[1:])) for r in rows) + f". The number must be {need} or more.", key=f"cs54w{rows}{need}")
deck1("cs54_deck", 1, """
What is crowdsourcing? | Getting ideas, work, or money from a large number of people, usually over the internet | Hiring one expert for a secret task ;; Running a program on two processors ;; Selling data about users | Many small contributions add up to a large result.
What is citizen science? | Scientific research in which people who are not scientists help, for example by collecting data | Research about the life of cities ;; Lessons of science for citizens only ;; Research that is done without any data | Volunteers use their own phones and computers.
Volunteers count birds in their gardens and send the numbers to a website. What is this an example of? | Citizen science | Phishing ;; Lossy compression ;; Sequential computing | Scientists get data from many places at once.
What is crowdfunding? | Many people give small sums of money for a project | One bank pays for a project ;; People pay taxes ;; A company buys another company | It is a form of crowdsourcing.
What is the main advantage of crowdsourcing for the collection of data? | Data comes from many places and people in a short time | Every contribution is correct ;; Nobody has to check the data ;; It works without the internet | A small team could not be everywhere.
What is a disadvantage of data that was collected by volunteers? | Some of it can be wrong or incomplete | It always belongs to one person ;; It cannot be stored ;; It is always too old | Mistakes can be reduced if several people do the same task.
How can a project check the quality of the answers of volunteers? | Give the same task to several people and compare the answers | Accept only the first answer ;; Delete the answers that came at night ;; Ask the volunteers to hurry | If most people agree, the answer is probably right.
An online encyclopedia can be edited by anyone. How are mistakes usually corrected? | Other users notice them and change the text | The mistakes correct themselves ;; Only a court may correct them ;; They are never corrected | Many readers are also many checkers.
A company asks its customers for ideas for a new chocolate. What does the company gain? | Many different ideas and the interest of future buyers | The certainty that every idea is good ;; A recipe without any tests ;; A ban on other chocolates | The crowd brings variety.
Which task is **not** suitable for crowdsourcing? | Treating a patient during an operation | Naming the animals in a million photos ;; Collecting photos of street signs ;; Translating the texts of a free program | The task needs one responsible expert and cannot be divided among strangers.
A map app shows traffic jams with the help of the phones of its drivers. Why does this work well? | Many drivers send their positions at the same time | One driver knows all the roads ;; The app guesses the traffic ;; The phones are all in one garage | This is a use of data from a crowd.
Why can the ratings of a restaurant on a website be misleading? | People with a very good or a very bad experience write more often, and some ratings are false | Ratings are always written by machines ;; Numbers cannot be compared ;; Restaurants have no websites | The people who write do not represent all guests.
How did the internet influence crowdsourcing? | It made it easy to reach many people all over the world | It made crowdsourcing impossible ;; It limited it to one city ;; It had no influence | A request can be seen by millions of people.
""")
sets1("cs54_set", 1, """
example of crowdsourcing : an online encyclopedia written by volunteers ; a request to the public for a new logo ; volunteers name the galaxies in photos from a telescope ; drivers report holes in the roads with an app ; many people give small sums for the printing of a book ; users translate the menus of a free program
example of work without a crowd : one doctor examines a patient ; an author writes a novel alone ; a teacher corrects the tests of a class ; two engineers of a company repair a server ; a program sorts a list on one computer
""", "Which of these is an {}?", "Which of these is **not** an {}?", "What is this: {}?")
both("cs54", 1, 2, "crowdsourcing", """
+ In crowdsourcing many people contribute to one project
+ Citizen science lets people without special training help with research
+ The internet makes crowdsourcing much easier
+ The data from a crowd can contain mistakes
+ The same task can be given to several people to check the answers
+ Crowdfunding collects small sums of money from many people
+ Volunteers can collect data in places that scientists cannot visit
+ Crowdsourcing can give a company new ideas
+ People can take part in a project from their own homes
+ The people who take part may not represent the whole population
+ A large task can be divided into many small ones for a crowd
- In crowdsourcing one expert does all the work
- All data from volunteers is correct
- Citizen science is allowed only for professors
- Crowdsourcing needs all people in the same room
- Ratings on the internet always show the opinion of all customers
- Crowdfunding means that a bank gives one large loan
- A project with volunteers does not need to check its data
- Crowdsourcing is possible only for computer games
- Every task in the world can be solved better by a crowd than by an expert
- The participants of crowdsourcing always get a salary
- Crowdsourcing was impossible to use in science until now
""")

# ================= 5.5 legal and ethical concerns =================
LIC = [("A photographer wants everyone to be able to use a photo, if the name of the author is given.", "Publish it under a Creative Commons license that requires attribution", ["Publish it without any information", "Keep it on a private disk", "Sell all rights to one company"]), ("A programmer wants others to read, use, and improve the code of a program.", "Publish it as open source", ["Publish only the finished program without its code", "Encrypt the code and lose the key", "Forbid all copies"]), ("A scientist wants people all over the world to read the results of a study without paying.", "Publish it with open access", ["Publish it in a journal that only paying readers can open", "Send it to three friends", "Publish only the title"]), ("A musician wants to be asked before anyone uses a song.", "Keep all rights under copyright", ["Put it into the public domain", "Publish it under a license that allows everything", "Publish it as open source"])]
@tpl("cs55_lic", 1)
def _(R):
    i = R.randrange(len(LIC)); s, r, w = LIC[i]; w2 = w if i < 3 else R.sample(w + [x[1] for x in LIC[:3]], 3); return mc(f"{s} What should this person do?", r, w2, "The author decides under which conditions others may use the work.", key=f"cs55l{i}{sorted(w2)[0][:12]}")
MAY = [("A student copies a page from a website into an essay without naming the source.", "This is plagiarism", 0), ("A student quotes two sentences from a book and names the author and the book.", "This is a normal quotation with a source", 1), ("A company uses a photo from the internet in an advertisement without asking the photographer.", "This breaks the copyright of the photographer", 0), ("A teacher uses a picture with a Creative Commons license and gives the name of the author, as the license demands.", "This is allowed by the license", 1), ("A user buys a film and then offers copies of it for free on a website.", "This breaks the copyright of the film company", 0), ("A programmer uses an open-source library according to its license.", "This is allowed by the license", 1), ("A band performs a song from 1750, whose author died long ago.", "This is allowed, because the song is in the public domain", 1), ("A person copies a paid program from a friend instead of buying it.", "This is an illegal copy of a program", 0), ("An artist sells a picture that the artist painted without using the work of others.", "This is allowed, because it is the artist's own work", 1), ("A student hands in a program that a classmate wrote, under the student's own name.", "This is plagiarism", 0)]
@tpl("cs55_may", 1)
def _(R):
    i = R.randrange(len(MAY)); s, r, k = MAY[i]; o3 = sorted({x[1] for x in MAY if x[2] != k and x[1] != r}); w = R.sample(o3, min(2, len(o3))) + (["This is always allowed, because the work is on the internet"] if not k else ["This is always forbidden, because the work of another person is used"] if "own work" not in r else ["This is forbidden without a license"])
    return mc(f"{s} Which description fits best?", r, w[:3], "Work on the internet has an author too. It may be used if the author or the law allows it, and the source must be named.", key=f"cs55m{i}{w[0][:14]}")
@tpl("cs55_which", 1)
def _(R):
    k = R.randrange(2); y = [x[0] for x in MAY if x[2] == k]; n = [x[0] for x in MAY if x[2] != k]; i = R.randrange(len(y)); w = R.sample(n, 3); return mc("Which of these actions is " + ("allowed?" if k else "**not** allowed?"), y[i], w, "The important questions are: who made the work, what does the license say, and is the source named?", key=f"cs55w{k}{i}{sorted(w)[0][:14]}")
deck1("cs55_deck", 1, """
What is intellectual property? | Works of the mind, such as texts, music, pictures, and programs, that belong to their authors | The computers of a university ;; Only the patents of large companies ;; Everything that is published on the internet and has no owner | The author has rights to the work.
What does copyright give to an author? | The right to decide how the work is copied and used | The duty to sell the work ;; The right to copy the works of others ;; A new computer | Others need permission, a license, or an exception in the law.
What does a Creative Commons license do? | It tells in advance which uses of a work the author allows | It forbids every use of the work ;; It makes a work secret ;; It removes the name of the author from all copies | Different licenses have different conditions, for example to name the author.
What is open-source software? | Programs whose code may be read, changed, and shared under their license | Programs that were stolen ;; Programs without any author ;; Programs that run only when the internet is on | Many well-known programs are developed in this way.
What does open access mean for scientific articles? | They can be read online free of charge and with few limits | They can be read only in one library ;; They are written by anyone without a check ;; They are kept secret for ten years | It makes knowledge available to more people.
What is plagiarism? | Presenting the work of someone else as one's own | Quoting a text with its source ;; Writing a text by hand ;; Publishing one's own poem | It is dishonest and often has serious consequences.
Why was it harder to protect the rights to songs after the internet appeared? | Digital copies are perfect, cheap, and easy to spread | Songs became shorter ;; Nobody listens to songs any more ;; Copyright was abolished | This is why new laws and technical means appeared.
A company collects the locations of its users and sells them. Which concern is the most important? | The privacy of the users | The color of the app ;; The speed of the app ;; The number of its versions | The users often do not know what happens to their data.
Something is allowed by law. Does it mean that it is also ethical? | Not always, because laws and moral ideas can differ | Yes, always ;; No, legal things are always wrong ;; Yes, if it brings money | For example, collecting data may be legal but unfair to the users.
A program that is made for the security of a house can also be used to watch a neighbor. What kind of concern is this? | An ethical one: a useful tool can be used to harm the privacy of others | A syntax problem ;; A problem of compression ;; There is no concern | Developers should think about such uses.
How can a student use a picture from the internet in a presentation in the right way? | Check its license and name the author and the source | Cut off the name of the author ;; Use it without saying anything ;; Draw a line across it | Permission and attribution are the two main questions.
A program decides which patients are treated first. Why is this an ethical question? | Its decisions influence the lives of people, and someone must be responsible for them | Hospitals have no computers ;; The program is written in English ;; The program is too short | People should understand and check such decisions.
What is a possible ethical problem of programs that watch employees all day? | They take away the privacy and the trust of the employees | They make the day longer ;; They need no electricity ;; They delete the salary | Technology makes constant control possible, but it may not be right.
A game sells children surprise boxes for real money. What is the main concern? | Children may spend money without understanding the chances | The boxes are too heavy ;; The game has too many colors ;; Children cannot play games | The design of a program can use the weaknesses of its users.
""")
terms1("cs55_term", 1, """
copyright = the right of an author to decide how a work is copied and used
Creative Commons = a set of licenses with which authors allow certain uses of their work in advance
open source = software whose code may be read, changed, and shared under a license
open access = research that can be read online free of charge and with few limits
plagiarism = presenting the work of someone else as one's own
public domain = works that anybody may use, because no copyright protects them
attribution = naming the author of a work that is used
license = a permission that tells how a work may be used
intellectual property = works of the mind that belong to their authors
""")
both("cs55", 1, 2, "legal and ethical questions of computing", """
+ A work on the internet can be protected by copyright
+ The author of a work can allow others to use it with a license
+ Using the code of another person without naming the source is plagiarism
+ Open-source programs may be changed and shared under their license
+ Open access makes research available to more people
+ Something can be legal and still be unethical
+ Digital copies are easy to make and to spread
+ The collection of personal data raises ethical questions
+ The conditions of a Creative Commons license must be respected
+ Computing can help to watch people, and this raises questions of privacy
+ Material created on a computer is the intellectual property of its creator or of an organization
- Everything on the internet may be used freely
- A Creative Commons license means that there is no author
- Copyright protects only printed books
- It is enough to change a few words to make a text one's own
- Open-source software has no license
- Everything that is allowed by law is also fair
- A quotation with its source is plagiarism
- Programs cannot be protected by copyright
- The authors of a program have no responsibility for its effects
- Buying a song gives the right to sell its copies
- Ethical questions appear only in programs for the army
""")

# ================= 5.6 safe computing =================
AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def caesar(w, k): return "".join(AB[(AB.index(c) + k) % 26] for c in w)
SECR = "MATH CODE RIVER MUSIC APPLE HOUSE TRAIN CLOUD LIGHT BREAD STONE NIGHT OCEAN PAPER GREEN TIGER LEMON SNOW BOOK STAR".split()
@tpl("cs56_caes", 2)
def _(R):
    w, k = R.choice(SECR), R.randint(1, 5); e = caesar(w, k); ex1 = f"For example, with this key `A` becomes `{caesar('A', k)}`."
    if R.random() < .5: x = [caesar(w, k + 1), caesar(w, -k), caesar(w, k - 1) if k > 1 else caesar(w, k + 2), w[::-1]]; return mc(f"A simple cipher replaces each letter with the letter that stands {k} place{'s' if k > 1 else ''} later in the alphabet. After `Z` the alphabet begins again. {ex1}\n\nThe alphabet: `{AB}`\n\nHow is the word `{w}` encrypted?", o(e), [o(y) for y in R.sample(x, 3)], f"Each letter moves {k} place{'s' if k > 1 else ''} forward. To read the message, the receiver must know the key, so this is symmetric encryption.", key=f"cs56c{w}{k}")
    x = [caesar(w, 1), caesar(w, -1), caesar(w, 2 * k), w[::-1]]; x = [y for y in dict.fromkeys(x) if y != w]; return mc(f"A simple cipher replaces each letter with the letter that stands {k} place{'s' if k > 1 else ''} later in the alphabet. After `Z` the alphabet begins again. {ex1}\n\nThe alphabet: `{AB}`\n\nThe encrypted word is `{e}`. What was the original word?", o(w), [o(y) for y in x[:3]], f"To decrypt, each letter moves {k} place{'s' if k > 1 else ''} back. The same key is used in both directions.", key=f"cs56d{w}{k}")
@tpl("cs56_count", 2)
def _(R):
    k = R.randrange(3); n = R.randint(2, 6)
    if k == 0: return whole(R, f"A code consists of {n} digits from 0 to 9. How many different codes are possible?", 10 ** n, [10 * n, 9 ** n if n < 4 else 10 ** (n - 1), 10 ** (n + 1), n ** 10 if n == 2 else 10 ** n // 2], f"There are 10 possibilities for each digit: $10^{{{n}}}$.", key=f"cs56n{n}")
    if k == 1: d = R.randint(1, 3); return whole(R, f"A code with digits from 0 to 9 becomes longer by {d} digit{'s' if d > 1 else ''}. How many times as many codes are possible now?", 10 ** d, [10 * d if d > 1 else 2, d + 1, 2 ** d if d > 1 else 9, 10 ** (d + 1)], f"Each new digit multiplies the number of codes by 10: $10^{{{d}}} = {10 ** d}$. This is why longer passwords are safer.", key=f"cs56m{d}{R.randrange(2)}")
    b = R.randint(4, 12); return whole(R, f"A key for encryption has {b} bits. How many different keys would an attacker have to try at most?", 2 ** b, [2 * b, 2 ** (b - 1), b * b, 10 * b], f"Each bit doubles the number of keys: $2^{{{b}}} = {2 ** b}$. Real keys have 128 bits or more.", key=f"cs56k{b}")
ATT = {"Phishing": ["A letter that seems to come from a bank asks the reader to open a link and type the password", "A message says that the user has won a phone and must enter the data of a bank card", "A copy of the page of a school asks students to sign in again"], "A keylogger": ["A hidden program writes down every key that is pressed and sends it to someone", "A strange device between the keyboard and the computer of a cafe stores all passwords that guests type"], "A rogue access point": ["A stranger opens a wireless network with the name of the airport and reads the data that goes through it", "In a hotel there are two networks with almost the same name, and one of them was made by a thief to catch the traffic of the guests"], "A computer virus": ["A program in an attachment copies itself into other files and spreads to other computers", "After a game from an unknown site was started, a hidden program in it began to copy itself to every memory card"]}
ATW = {"Phishing": "Phishing tricks a person into giving personal data, usually with a false letter or a false page.", "A keylogger": "A keylogger records what is typed in order to get passwords and other secrets.", "A rogue access point": "A rogue access point is a wireless network that gives unauthorized people access to the traffic.", "A computer virus": "A virus is a harmful program that copies itself and spreads, often inside other files."}
@tpl("cs56_att", 1)
def _(R):
    k = R.choice(list(ATT)); i = R.randrange(len(ATT[k])); s = ATT[k][i]
    if R.random() < .5: return mc(f"{s}. What is this?", k, [x for x in ATT if x != k], ATW[k], key=f"cs56a{k}{i}")
    o3 = [R.choice(ATT[x]) for x in ATT if x != k]; return mc(f"Which situation is an example of {k[0].lower() + k[1:]}?", s, o3, ATW[k], key=f"cs56b{k}{i}{o3[0][:9]}")
FACTOR = {"something the user knows": ["a password", "a PIN code", "the answer to a secret question"], "something the user has": ["a phone that receives a code", "a bank card", "a key card for a door", "a small device that shows a new code every minute"], "something the user is": ["a fingerprint", "the face", "the pattern of the iris", "the voice"]}
@tpl("cs56_mfa", 2)
def _(R):
    a, b = R.sample(list(FACTOR), 2); r = f"{R.choice(FACTOR[a])} and {R.choice(FACTOR[b])}"; w = []
    for k in FACTOR: x, y = R.sample(FACTOR[k], 2); w.append(f"{x} and {y}")
    return mc("Which pair gives real multifactor authentication, that is, proofs of two different kinds?", up(r), [up(x) for x in w], "The three kinds are: something the user knows, something the user has, and something the user is. Two proofs of the same kind do not count as two factors.", key=f"cs56f{r}")
@tpl("cs56_mfk", 1)
def _(R):
    k = R.choice(list(FACTOR)); x = R.choice(FACTOR[k]); w = [R.choice(FACTOR[j]) for j in FACTOR if j != k] + [R.choice([y for j in FACTOR if j != k for y in FACTOR[j]])]
    if len(set(w)) < 3: return None
    return mc(f"Which of these proofs belongs to the kind “{k}”?", up(x), [up(y) for y in w], "Examples. The user knows a password, has a phone, and is recognized by a fingerprint.", key=f"cs56g{x}{sorted(w)}")
PUB = [("Anna wants to send Ben a secret message with public key encryption. Which key does she use to encrypt it?", "Ben's public key", ["Ben's private key", "Anna's private key", "Anna's public key"], "Everyone may know the public key of Ben. Only Ben has the private key that decrypts the message."), ("Ben gets a message that was encrypted with his public key. Which key does he use to read it?", "His own private key", ["His own public key", "The private key of the sender", "The public key of the sender"], "The private key belongs to the receiver and is never given to anyone."), ("What is the main difference between symmetric and public key encryption?", "Symmetric encryption uses one shared key, and public key encryption uses a pair of keys", ["Symmetric encryption has no key", "Public key encryption can be read by everyone", "Symmetric encryption works only with pictures"], "The shared key must be exchanged secretly. This problem does not exist with public keys."), ("What is the weak point of symmetric encryption?", "Both sides need the same secret key and must exchange it safely", ["It cannot be decrypted by anyone", "It is forbidden on the internet", "The key must be published in a newspaper"], "Whoever gets the key can read all messages."), ("Why may a public key be shown to everybody?", "Messages that were encrypted with it can be decrypted only with the private key", ["It is the same as the private key", "It changes every second", "It contains no numbers"], "Knowing the public key does not help to decrypt the messages in practice."), ("What is the task of a certificate authority?", "It confirms that a public key really belongs to a certain website", ["It writes all web pages", "It gives each user a password", "It stores the private keys of all people"], "Browsers trust certificates that were issued by known authorities."), ("A browser warns that the certificate of a bank's site is not valid. What should the user do?", "Leave the page and not enter any data", ["Enter the password quickly", "Send the password by mail", "Turn off the warnings for ever"], "The page may be a copy that was made by criminals.")]
@tpl("cs56_key", 2)
def _(R): i = R.randrange(len(PUB)); q, r, w, e = PUB[i]; return mc(q, r, w, e, key=f"cs56p{i}")
deck1("cs56_deck", 1, """
What is personally identifiable information (PII)? | Information about a person that can identify this person, such as the name, the address, or the date of birth | Any information on the internet ;; Only the color of one's eyes ;; The list of all programs on a phone | It can be used to help a person and also to harm one.
Which password is the strongest? | `river!Lamp7-cactus` | `12345678` ;; `password` ;; `qwerty` | It is long, has different kinds of characters, and is not a common word or sequence.
Why should different sites have different passwords? | If one site is hacked, the other accounts stay safe | It is easier to remember them ;; Sites do not accept letters ;; The sites load faster | Attackers try a stolen password on many sites.
Why should programs be updated regularly? | Updates often close gaps in the security | Updates always make programs free ;; Old programs become louder ;; Updates delete all passwords | Known gaps are used by attackers.
A letter asks a user to open an attachment from an unknown sender. What is the safest thing to do? | Not to open it | To open it on a friend's computer ;; To send it to all contacts ;; To open it twice | Attachments can contain harmful programs.
How can the position data of a phone harm a person? | Strangers can find out where the person lives and when nobody is at home | The phone becomes heavier ;; The person gets lost ;; The pictures become darker | Location data is personal data.
A photo was deleted by its author. Can it still be on the internet? | Yes, others may have copied it | No, it is deleted everywhere at once ;; No, because photos have no copies ;; Yes, but only for one hour | Information that was published is difficult to remove.
What does a website do with cookies? | It stores small pieces of data in the browser, for example to recognize the user again | It bakes advertisements ;; It charges the battery ;; It cleans the disk | Cookies are practical, but they can also be used to follow the behavior of users.
What does a search engine often store about its users? | The words that they searched for | The color of their clothes ;; The thoughts of the users ;; Nothing at all | It is used for better results and for advertising.
What is the purpose of encryption? | To make data unreadable for people without the key | To make data shorter ;; To delete data ;; To translate data into English | Encryption protects data during its transmission and storage.
Why is a public wireless network in a cafe a risk? | Others in the network may try to read data that is not encrypted | The coffee can become cold ;; The network has too much bandwidth ;; Phones break in cafes | Encrypted connections, such as HTTPS, reduce the risk.
What is the use of an antivirus program? | It finds and removes harmful programs | It writes letters ;; It makes photos sharper ;; It replaces passwords | It must be updated, because new harmful programs appear.
What can be a result of identity theft? | A criminal takes a loan in the name of another person | A person gets a second passport by mail ;; A computer gets a new name ;; A program runs faster | This is why personal data must be protected.
Why can small pieces of harmless information about a person be dangerous together? | Combined, they can show where the person lives, works, and what the person does | They take too much memory ;; They cannot be combined ;; They are always false | Data from several sources can be joined into a detailed picture.
What should a user check before entering a password on a page? | That the address of the page is exactly right and the connection is protected | That the page has many pictures ;; That the page is blue ;; That the page has music | False pages often look exactly like the real ones.
An app for a flashlight asks for access to the contacts and the location. What is the best reaction? | Refuse, because a flashlight does not need this data | Agree, because all apps need it ;; Give the app a password ;; Send the app the contacts of a friend | An app should get only the data that it needs.
What happens in multifactor authentication if a thief knows the password? | The thief still cannot sign in without the second proof | The thief can sign in at once ;; The account is deleted ;; The password changes by itself | Several layers of protection make an account safer.
How does a virus usually get into a computer? | With a program or a file that the user opens | Through the electric cable ;; Through the air from another room ;; With dust in the keyboard | Files from unknown sources are dangerous.
""")
terms1("cs56_term", 1, """
phishing = a trick with a false letter or page that makes people give away their personal data
keylogger = a program or device that records every key that is pressed
malware = a program that is made to damage a system or to take control of it
rogue access point = a wireless network that gives unauthorized people access to the traffic
symmetric encryption = encryption in which one shared key is used for encrypting and decrypting
public key encryption = encryption with a pair of keys, one for everybody and one that is kept private
decryption = turning encrypted data back into readable data
multifactor authentication = a check of identity with at least two proofs of different kinds
personally identifiable information = information that can be used to identify a person
certificate authority = an organization that confirms who owns a public key
cookie = a small piece of data that a website stores in the browser
""")
sets1("cs56_set", 1, """
personal information that can identify someone : the full name together with the date of birth ; the number of a passport ; a fingerprint ; a home address ; a phone number ; the number of a bank card
information that alone identifies nobody : the height of a mountain ; the number of students in a country ; the favorite color of one unknown visitor ; the average age of the people in a city ; the temperature in a room
""", "Which of these is {}?", "Which of these is **not** {}?", "What is this: {}?")
both("cs56", 1, 2, "safe computing", """
+ A strong password is long and hard to guess
+ Multifactor authentication uses proofs of different kinds
+ Phishing tries to trick people into giving away personal data
+ Information that was published on the internet is hard to remove
+ A public key can be known to everybody
+ The private key must be kept secret
+ Updates of programs often close gaps in the security
+ Websites can store data about the behavior of their visitors
+ The position of a phone can show where a person lives
+ Encryption protects data from people who do not have the key
+ Symmetric encryption uses the same key for encrypting and decrypting
- It is safe to use one password everywhere
- A letter with the logo of a bank always comes from this bank
- A deleted post disappears from all computers in the world
- A password and a PIN code are two different factors
- A virus can come only from programs that cost money
- A public key must be kept secret from everybody
- Encryption makes files smaller
- A private browser window makes a person invisible to all websites
- Free wireless networks are always safe
- Only famous people need to protect their data
- Antivirus programs make passwords unnecessary
""")

# ================= passages for the mocks =================
# Each passage describes a computing innovation. Five questions: [stem, right, three wrong, explanation].
PASS = {}
def passage(name, level, title, text, *qs): PASS[name] = (level, title, text.strip(), qs)
passage("cp_bin", 1, "Smart waste bins", """
A city has put sensors into 2,000 public waste bins. Every hour a sensor measures how full its bin is. It sends the number of the bin, the level in percent, the temperature inside, and the time to a server of the city.

Each night a program on the server chooses the bins that are more than 70 percent full or that will probably be full the next day. It then plans a route for each waste truck and sends it to the phone of the driver. Before the change, the trucks visited every bin every day.

In the first year the trucks drove 38 percent fewer kilometers, and there were fewer complaints about full bins. The sensors also warn the fire department if the temperature in a bin rises quickly. Some workers were moved to other tasks. In two districts with a weak mobile network the data often arrives late, and the bins there are sometimes not emptied in time. The city publishes the data on its website without limits, and a student has already made an app that shows the nearest bin with free space.
""", ("Which data is needed to plan the routes of the trucks?", "The number and the level of each bin", ["The names of the drivers", "The number of complaints in the last year", "The temperature in the offices of the city"], "The program chooses the bins by their level, and the number tells which bin it is."), ("Which statement describes a beneficial effect that was probably **not** the main purpose of the system?", "A fire in a bin can be noticed early", ["The trucks drive fewer kilometers", "Full bins are found faster", "The routes are planned by a program"], "The system was made to plan the emptying of bins. The warning about a fire is an additional use of the same sensors."), ("Which problem in the text is an example of the influence of unequal access to networks?", "The bins in two districts are sometimes emptied late", ["Some workers got other tasks", "A student made an app", "The trucks visited every bin every day"], "In districts with a weak network the data arrives late, so the people there get a worse service."), ("How does the program decide which bins to visit?", "It compares the level with a limit and predicts which bins will be full the next day", ["It chooses the bins at random", "It visits all bins in the order of their numbers", "It asks the residents for their opinion"], "The text names both conditions: more than 70 percent full, or probably full the next day."), ("Why was it possible for the student to make the app?", "The city made the data available to everybody", ["The student worked as a driver", "The sensors send the data to the phones of all residents", "The student measured the bins without the city"], "Open data allows people to create new uses that the city did not plan."))
passage("cp_bird", 1, "Listening for birds", """
BirdEar is an app that recognizes birds by their songs. The user starts a recording, and the app sends the sound, the date, and the position of the phone to a server. There a program compares the recording with a large collection of songs. After a few seconds the app shows the three most likely birds together with pictures.

The program was trained with 300,000 recordings that volunteers had collected. Most of them come from Europe and North America. In tests the right bird was among the three suggestions in 92 percent of the recordings from Europe, but in only 61 percent of those from East Africa.

Users may allow the app to store their recordings. Scientists use this collection to study how the routes of birds change with the climate. To protect rare birds from hunters and too many visitors, the app shows their position only as a large area on the map. Recordings sometimes contain the voices of people nearby. The company says that it deletes such parts automatically, but it admits that this does not always work.
""", ("Which of these is an input of the app?", "The sound that the phone records", ["The pictures of the three birds", "The list of the most likely birds", "The map with a large area"], "The sound, the date, and the position are sent to the program. The other things are its output."), ("What is the most likely reason for the worse results in East Africa?", "The training data contains few recordings from this region", ["Birds in East Africa do not sing", "The phones there have no microphones", "The program was not tested there"], "The program learned mostly from European and North American songs, so its results are biased."), ("What is the collection of recordings by volunteers an example of?", "Crowdsourcing", ["Phishing", "Lossless compression", "Parallel computing"], "Many people contribute small parts to a large collection. Scientists use it, so it is also citizen science."), ("Why does the app show only a large area for rare birds?", "An exact position could be used to harm the birds", ["The phones cannot measure a position", "Rare birds are larger than others", "An area takes less memory than a position"], "The developers thought about a possible harmful use of their data."), ("Which concern about privacy is mentioned in the text?", "Conversations of people nearby can be recorded", ["The songs of the birds belong to the birds", "The pictures of the birds are protected by copyright", "The users have to send a photo of their faces"], "Voices may stay in the recordings, because the automatic deletion does not always work."))
passage("cp_exam", 2, "A program that grades essays", """
A company offers schools a program that grades essays. A teacher uploads the texts of the students, and after a minute the program returns a grade from 1 to 6 for each essay and short comments about spelling, the structure, and the length of the sentences.

The program was trained with 80,000 essays that had been graded by experienced teachers in three large cities. In a test it gave the same grade as a teacher in 78 percent of the cases. Two teachers who graded the same essays agreed in 81 percent of the cases.

Teachers like the time that they save, and students get comments at once and can improve a text several times before they hand it in. However, students found out that long sentences and rare words lead to better grades, even if the text has little meaning. Essays of students for whom English is a second language got lower grades from the program than from teachers. The company keeps the essays to improve the program. It removes the names, but some essays contain stories from the lives of their authors. Therefore one school decided to use the program only for comments and not for grades.
""", ("Which statement about the accuracy of the program is supported by the text?", "It agrees with a teacher almost as often as two teachers agree with each other", ["It never makes mistakes", "It agrees with teachers more often than teachers agree with each other", "It gives the right grade in half of the cases"], "The text gives 78 percent for the program and 81 percent for two teachers."), ("What allowed students to get better grades without better texts?", "The program measures features that are easy to count, and not the meaning", ["The program knows the names of the students", "The teachers did not upload the texts", "The program gives the best grade to everyone"], "Long sentences and rare words are signs that the program rewards."), ("Which group may be treated unfairly by the program?", "Students for whom English is a second language", ["Students who hand in a text several times", "Teachers in large cities", "Students who write long sentences"], "Their essays got lower grades from the program than from teachers."), ("Why is the removal of names not enough to protect the privacy of the students?", "The stories in the essays can show who wrote them", ["The program cannot read texts without names", "The teachers forget the names", "Names are not personal data"], "Other details, such as events in a family, can also identify a person."), ("Which data would be the **least** useful for finding out whether the program is fair?", "The time of the day when the essays were uploaded", ["The grades of the program for different groups of students", "The grades of teachers for the same essays", "The first language of the students"], "Fairness is tested by comparing the grades of the program and of teachers for different groups."))
passage("cp_heat", 2, "Warning of heat", """
In a hot summer, older people who live alone are in danger. A region has therefore started a free service called CoolCall. People who want to take part give their name, age, address, phone number, and information about their illnesses.

Every morning a program reads the weather forecast and the measurements of 400 small weather stations, many of which stand on the balconies of volunteers. It computes the danger for each participant from the temperature on the street, the age, and the illnesses. If the danger is high, a computer calls the person and asks how he or she feels. If nobody answers after three calls, a neighbor or a nurse is informed.

During the last heat wave there were 20 percent fewer emergencies in the region than in a similar heat wave before. But only people with a phone who had heard of the service took part, and many of the poorest residents did not know about it. The stations of the volunteers are sometimes placed in the sun and show too high values. The program therefore leaves out a value that differs by more than 6 degrees from all its neighbors. The data of the participants is encrypted, and only two employees can read it.
""", ("Which two kinds of data does the program combine?", "Measurements of the weather and information about the participants", ["Prices of phones and the number of calls", "The names of nurses and the color of balconies", "The answers of volunteers and the routes of ambulances"], "The danger is computed from the temperature, the age, and the illnesses."), ("What is the purpose of leaving out values that differ greatly from all their neighbors?", "To clean the data from wrong measurements", ["To save the volunteers from work", "To make the forecast warmer", "To encrypt the data"], "A station in the sun gives a wrong value. Cleaning makes the result more reliable."), ("Why can the 20 percent not be explained by the service alone with certainty?", "Other things could also differ between the two heat waves", ["The program does not use numbers", "Emergencies cannot be counted", "There was only one participant"], "For example, people may have been better prepared. A comparison of two summers does not prove the cause."), ("Which problem is connected with the digital divide?", "People without a phone or without information about the service do not take part", ["A nurse is informed after three calls", "The data is encrypted", "The program runs every morning"], "Those who need help the most may be the ones who are not reached."), ("Why is the information about illnesses encrypted?", "It is sensitive personal data, and strangers must not be able to read it", ["Encrypted data takes less space", "The weather stations can read only encrypted data", "Encryption makes the calls louder"], "Only people with the key can read encrypted data."))
passage("cp_store", 1, "A store without cash desks", """
In a new kind of store there are no cash desks. At the entrance, customers open an app and hold the phone near a reader. Hundreds of cameras under the ceiling and scales in the shelves follow which products each person takes or puts back. When the customer leaves the store, the sum is taken from the bank card that is stored in the app, and a receipt appears on the phone.

The system does not recognize faces, says the company. It follows the shapes and the movements of people. The videos are kept for 30 days so that complaints can be checked. The purchases of each customer are stored for a longer time and are used to suggest products and special offers.

Most customers like that there are no lines. The store needs fewer cashiers, but it has hired people who fill the shelves and help the customers. In about one of 100 visits the receipt contains a mistake, usually when two people stand very close to each other. People without a smartphone or a bank card cannot shop there. For this reason some cities have passed a law that stores must also accept cash.
""", ("Which of these is an output of the system?", "The receipt on the phone of the customer", ["The pictures of the cameras", "The weight measured by a shelf", "The signal of the phone at the entrance"], "The other three are inputs that the system receives."), ("Which effect of the store is harmful to a group of people?", "People without a smartphone or a bank card cannot shop there", ["There are no lines", "The receipt appears on the phone", "The store hired people who help the customers"], "New technology can leave out those who do not have the needed devices."), ("When does the system make mistakes most often?", "When two people stand very close to each other", ["When a customer buys only one product", "When the store is empty", "When a product is put back"], "The cameras then cannot tell exactly who took the product."), ("Which use of the stored data goes beyond what is needed for the payment?", "Suggesting products on the basis of earlier purchases", ["Computing the sum of a purchase", "Checking a complaint with a video", "Showing a receipt"], "The list of purchases is kept to influence what the customer buys later. This is a question of privacy."), ("Which change would reduce the harmful effect of the store on people without bank cards the most?", "One desk where people can pay with cash", ["More cameras under the ceiling", "A new color of the app", "A longer storage of the videos"], "It removes the obstacle for this group. This is also the aim of the laws that the text mentions."))
passage("cp_farm", 2, "Drones over the fields", """
A group of 60 farmers shares five drones. Twice a week a drone flies over each field and takes pictures with a special camera that also sees infrared light. Healthy plants reflect much infrared light, and dry or ill plants reflect less. One flight over a large field gives about 2,000 pictures.

A single computer would need nine hours to put the pictures together and to compute a map of the field. The group therefore rents 20 computers in a data center, which divide the pictures among themselves. Putting the finished parts together takes ten minutes on one computer. The whole work is now done in less than 40 minutes, so the farmer sees the map on the same morning.

The map is colored from green to red. With its help the farmers use 25 percent less water and fewer chemicals. Two neighbors complained that the drones also film their gardens. The program now cuts off everything outside the fields before the pictures are stored. Farmers who do not belong to the group say that they cannot pay for such help and that they fall behind.
""", ("Why are 20 computers used instead of one?", "Different pictures can be processed at the same time", ["Each farmer needs a separate computer", "One computer cannot store a picture", "Twenty computers make the pictures sharper"], "The pictures are independent of each other, so this part of the work is easy to divide."), ("Which part of the work limits the speedup, however many computers are rented?", "Putting the finished parts together on one computer", ["Dividing the pictures among the farmers", "The number of the drones", "The color of the map"], "This part is sequential. It always takes ten minutes."), ("What was done to protect the privacy of the neighbors?", "Parts of the pictures outside the fields are removed before they are stored", ["The drones fly only at night", "The neighbors get a copy of each picture", "The maps are colored red"], "The data that is not needed is not stored at all."), ("Which effect of the innovation is good for the environment?", "Less water and fewer chemicals are used", ["Two thousand pictures are taken", "The map is ready in the morning", "The computers stand in a data center"], "The farmers treat only the places that need it."), ("What do the farmers outside the group complain about?", "The new technology increases the differences between farmers", ["The maps are wrong", "The drones are too slow", "The group publishes their data"], "Those who cannot pay for the technology fall behind. This is a form of the digital divide."))
passage("cp_sign", 2, "A glove that speaks", """
Two students have built a glove that translates sign language into spoken words. Small sensors in the glove measure 50 times per second how each finger bends and how the hand moves. The values go to a phone by a wireless connection. A program on the phone compares the movement with stored examples and says the most likely word aloud.

The first version knew 30 words and was tested by the two students only. It recognized 95 percent of their signs. Then deaf people tried the glove, and the share fell to 58 percent: their hands had other sizes, and they signed much faster. The students recorded new examples with 40 deaf people of different ages. The second version knows 200 words and recognizes 88 percent of the signs.

The testers also explained that the face is an important part of a sign language, for example in questions, and that the glove translates only in one direction: the answer of the other person is not turned into signs. So the students added a function that shows the spoken answer as text on the phone. The plans and the code were published as open source, and a school in Brazil has already adapted the glove to Brazilian Sign Language.
""", ("Why did the share of recognized signs fall when deaf people tried the first version?", "The examples came from only two people and did not represent the real users", ["Deaf people do not use their hands", "The sensors were removed", "The phone did not know any words"], "The program had learned the signs of two people with their own hands and speed."), ("How does the development of the glove show an iterative process?", "The results of a test were used to make a better version, which was tested again", ["The glove was finished after the first attempt", "The program contains a loop", "The glove was made by two people"], "Testing, feedback, and improvement were repeated."), ("Which feature was added because of the collaboration with the testers?", "The spoken answer appears as text on the phone", ["The sensors measure 50 times per second", "The program says a word aloud", "The glove has a wireless connection"], "The testers explained that the first version translated only in one direction."), ("Why could the school in Brazil adapt the glove so quickly?", "The plans and the code were open for everyone to use and change", ["The school bought the company", "Both sign languages are the same", "The glove knows all languages"], "Open source allows others to build on existing work."), ("The sensors measure 50 times per second. What would happen if they measured 10 times per second?", "Less data would be sent, but fast movements would be described less exactly", ["The glove would know more words", "The movements would be described more exactly", "Nothing would change in the data"], "Fewer samples describe a smooth movement worse, but they take less memory."))
passage("cp_taxi", 3, "Prices that change every minute", """
RideNow is an app for ordering a taxi. The price of a ride is computed by a program every minute. It depends on the distance, on the number of free cars nearby, on the number of people who have opened the app, on the weather, and on the time of the day. If many people want a ride and there are few cars, the price rises. This brings more drivers to the area, and the waiting time becomes shorter.

After a storm last autumn a ride cost five times as much as usual, and many people who wanted to get home were angry. The company then set a limit: in an emergency the price can rise to at most twice the normal one.

A group of researchers compared 100,000 rides. On average the waiting time in poorer districts was 40 percent longer. The program sends free drivers to places where there were many orders in the past, and few people in these districts had used the app. The company had not noticed this, because it looked only at the average of the whole city. It now checks the waiting time in every district once a week. The app stores the start and the end of every ride. The researchers showed that two rides of a person are often enough to find out where this person lives.
""", ("Which information would **lower** the price of a ride, if everything else stays the same?", "There are more free cars nearby", ["More people have opened the app", "The distance is longer", "It has begun to rain and many people need a taxi"], "The price rises when there are many passengers and few cars. More free cars have the opposite effect."), ("Why did the program treat poorer districts worse, although nobody had planned it?", "It learned from past orders, and few orders had come from these districts", ["The drivers could not read the map", "The program knows the income of each passenger", "The price there was limited by law"], "Data about the past brought a bias into the decisions: few cars, long waiting, and so again few orders."), ("Why did the company not notice the problem?", "An average of the whole city hides the differences between its districts", ["The company stored no data about rides", "The researchers kept the results secret", "The waiting time cannot be measured"], "Results must be compared for different groups to find bias."), ("What do the researchers' results about two rides show?", "A few pieces of location data can identify a person", ["Two rides are cheaper than one", "People take a taxi only twice", "The app does not store any data"], "The start and the end of rides show the home address, so this is sensitive data."), ("Which statement describes a benefit of changing prices for the **passengers**?", "More drivers come to areas where they are needed, so the waiting becomes shorter", ["Rides are always cheaper than usual", "The price never changes during a ride", "The passengers can choose the limit of the price"], "This effect is described in the first paragraph."))
passage("cp_news", 3, "Who chooses the news?", """
An app shows each of its users a personal list of news. A program gives every article points. An article gets more points if the user has read similar articles before, if friends of the user have shared it, and if many people have opened it in the last hour. The articles with the most points are at the top. Users open 30 percent more articles than in a list that is ordered by time.

Critics say that people see more and more of the same. In an experiment, 1,000 volunteers used the app for three months, and another 1,000 saw a list in the order of time. At the end, the people in the first group knew less about the opinions of others. Articles with false statements were shared more often than the corrections that appeared later.

The company made three changes. Every tenth article now comes from a topic that the user does not usually read. Articles that were checked and found false are marked and get fewer points. And users can switch to a list in the order of time. About 4 percent of them do so. Advertisers pay for places between the articles, and they can choose the age, the city, and the interests of the people who see their ads.
""", ("Which data about a user does the program need for the points?", "Which articles this user has read before", ["The full name of the user", "The number of the user's phone", "The brand of the user's computer"], "The program looks for articles that are similar to those that the user has read."), ("What is the purpose of showing every tenth article from an unusual topic?", "To let users meet other topics and opinions", ["To make the list shorter", "To hide articles that are false", "To increase the number of advertisers"], "It works against the effect that people see only more of the same."), ("Why was a second group with a list in the order of time needed in the experiment?", "To see which changes are connected with the program and not with other things", ["To get twice as many clicks", "To make the experiment cheaper", "To show more advertisements"], "Both groups lived through the same three months. A difference between them is then probably connected with the list."), ("Which statement is supported by the text?", "Most users do not change the order that the app gives them", ["Most users switch to the order of time", "False articles are never shared", "The app shows all users the same list"], "Only about 4 percent of the users switch. So the default choice of the developers has a great influence."), ("How does the company probably earn money?", "It lets advertisers choose the groups of users who see their ads", ["It sells printed newspapers", "Users pay for each article", "Volunteers give money for the experiment"], "The last sentence describes advertising for chosen groups, which is based on data about the users."))
passage("cp_vote", 3, "Deciding about a park online", """
A city wanted to know what its residents expect from a new park. It opened a website on which people could suggest ideas, comment on them, and vote. To take part, residents had to enter their name and the number of their identity card. The site then sent a code to their phone.

In four weeks there were 1,200 ideas and 45,000 votes. A program put similar ideas into groups, so that the planners had to read 90 groups instead of 1,200 single texts. The most popular wish was a path for bicycles.

The planners then noticed that 62 percent of the participants were between 20 and 40 years old, although this group is only 30 percent of the population. Older residents, who wanted benches and toilets, had hardly taken part. So the city held meetings in libraries and put paper forms into pharmacies. After that, benches were in second place. A few days later someone tried to vote thousands of times with invented numbers of identity cards. The attempt failed, because no phone received the codes. The list of votes was published, but only with the age and the district of each voter. The names and the numbers of the cards were stored encrypted and were deleted after the decision.
""", ("What does the code on the phone add to the number of the identity card?", "A second proof: something that the person has", ["A second vote", "A better idea for the park", "A shorter name"], "The number is something a person knows, and the phone is something a person has. This is multifactor authentication."), ("How did the city notice that the participants did not represent the population?", "It compared the ages of the participants with the ages of all residents", ["It counted the ideas about bicycles", "It read all 1,200 texts aloud", "It asked the program for its opinion"], "The group from 20 to 40 years was 62 percent of the participants but only 30 percent of the residents."), ("Which measure was a reaction to the digital divide?", "Paper forms in pharmacies and meetings in libraries", ["The code on the phone", "The groups of similar ideas", "The publication of the votes"], "They let people take part who do not use the website."), ("What was the use of the program that made groups?", "It helped people to get an overview of a large amount of text", ["It chose the winner", "It removed the wishes of older people", "It sent the codes to the phones"], "Programs can find similarities in large sets of data, and the decision stays with people."), ("Why were the names not published together with the votes?", "The opinions of single people should not be visible to everyone", ["The names take too much memory", "The names were all invented", "Names cannot be written on a website"], "Publishing only the age and the district protects the privacy of the voters and still lets everyone check the result."))
def mkctx(n):
    level, title, text, qs = PASS[n]
    @ctx(n, level)
    def f(R): return title, text, [mc(s, r, list(w), e, key=f"{n}{i}") for i, (s, r, w, e) in enumerate(qs)]
for _n in PASS: mkctx(_n)
