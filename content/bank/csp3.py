"""AP Computer Science Principles: creative development (1.1-1.3), data (2.1-2.3), systems and networks (4.1-4.3). English only."""
import math
from .csp2 import *
from .bio_ap import whole

# ================= 1.1 collaboration =================
deck1("cs11_deck", 1, """
Why does a team with different backgrounds often make a better program? | Different people notice different needs of the users and different mistakes | A larger team always writes longer programs ;; Such a team does not need to test the program ;; Everyone writes the same part and the best one is chosen | Different points of view help to avoid bias and to see problems early.
Two programmers work at one computer. One writes the code, and the other reads each line and suggests changes. What is this called? | Pair programming | Crowdsourcing ;; Parallel computing ;; Procedural abstraction | They usually change their roles from time to time.
In pair programming, what is the main task of the person who is not typing? | To read the code critically and think about the next steps | To wait until the other person is tired ;; To write another program at the same time ;; To read aloud the error messages only | Both people are busy with the same code, but in different ways.
Why should programmers talk to the future users of a program early? | The users can tell what they need before much work is done | The users will write the code themselves ;; Later changes are impossible ;; The users must learn the programming language first | It is much cheaper to change a plan than a finished program.
A team keeps all its code in an online tool that stores every version. What is an important advantage? | Everyone can work on the same project and go back to an earlier version | The tool corrects all logic errors ;; Nobody needs to talk to the others any more ;; The program runs faster | Such tools support teams whose members are in different places.
Two members of a team disagree about the design of a screen. What is the best way to decide? | Show both designs to several users and compare their reactions | Choose the design of the older person ;; Make a program with no screen ;; Let both members leave the team | Feedback from users is a good reason for a decision.
A student uses a procedure that a classmate wrote. What must the student do? | Name the classmate as the author of this procedure | Change the names of the variables and keep silent ;; Delete all comments ;; Nothing, because code has no authors | Code written by others must always be acknowledged.
Which sentence shows a good comment on the code of a teammate? | “This loop skips the last element. Could you check the condition?” | “This is bad.” ;; “I would never write it like this.” ;; “Delete everything.” | Useful feedback is specific and polite, and it speaks about the code and not about the person.
What does a team need most when its members write different parts of one program? | An agreement about what each part takes and what it gives back | The same computer for everyone ;; The same number of lines in each part ;; A rule that nobody may ask questions | The parts must fit together when they are combined.
An app for older people is made by a team of young programmers. What should the team do first? | Ask older people what is difficult for them and watch how they use similar apps | Make the letters as small as possible ;; Trust its own taste ;; Wait for complaints after the release | The people for whom the program is made are the best source of information.
Which of these is an example of collaboration in the development of a program? | A designer, a programmer, and a doctor plan a health app together | One person writes a program and shows it to nobody ;; A program runs on two processors ;; A computer checks a password | Experts from different fields add different knowledge.
Why are interpersonal skills, such as listening, important for programmers? | Most programs are made by people who have to understand each other | Computers react to a friendly voice ;; They replace testing ;; They make the code shorter | Communication and agreement are a part of the work of every team.
A team of four divides the work so that nobody knows what the others do until the last day. What is the most likely problem? | The parts do not fit together, and there is no time to repair them | The program becomes too fast ;; There will be too many users ;; There is no problem, this is the best way | Teams should combine and test their parts regularly.
What can a team do so that one person's opinion does not decide everything? | Give everyone a chance to speak and look at the reasons for each idea | Vote without any discussion ;; Accept the first idea ;; Let the loudest person decide | Reaching an agreement is one of the skills of collaboration.
Why can working in a team reduce bias in a program? | Someone with another experience may notice that some users are treated unfairly | Teams are not allowed to use data ;; Large teams make no mistakes ;; Bias exists only in programs for games | One person often does not see the limits of their own experience.
A programmer in Peru and a programmer in Japan make one app together. What makes this possible? | Online tools for shared code, messages, and video calls | Only a flight to the same city ;; The same native language ;; Two separate programs that are never combined | Online tools let people work together from different places and time zones.
""")
terms1("cs11_term", 1, """
collaboration = the work of several people on one common goal
pair programming = two people write one program together at one computer, one types and the other checks
feedback = the opinion of users or teammates that helps to improve a program
acknowledgment of code = a note that says who wrote a part of the program
consensus = an agreement that all members of the team can accept
version history = the saved earlier states of a project, to which one can return
interview = a talk with a possible user to learn what this person needs
""")
sets1("cs11_set", 1, """
good practice in a team : asking users for their opinion early ; naming the authors of borrowed code ; combining and testing the parts often ; giving specific and polite comments ; letting everyone speak at the meetings ; agreeing on the tasks before the work begins
bad practice in a team : presenting a classmate's code as your own ; hiding a mistake from the others ; combining the parts only on the last day ; ignoring all complaints of users ; letting one person decide everything without reasons
""", "Which of these is {}?", "Which of these is **not** {}?", "How can this be described: {}?")
ROLE = [("An app should help farmers decide when to water their fields.", "a farmer", ["a professional singer", "a taxi driver", "a tennis coach"]), ("An app should teach small children to count.", "a teacher of a primary school", ["a truck driver", "a sailor", "a fashion model"]), ("A program should help blind people read signs in the street.", "a blind person who walks in the city every day", ["a painter of landscapes", "a collector of stamps", "a pilot"]), ("A program should remind patients to take their medicine.", "a nurse", ["an astronomer", "a football referee", "a bus driver"]), ("An app should show free seats in a library.", "a librarian", ["a fisherman", "a dentist", "a tailor"]), ("A program should plan the routes of school buses.", "a driver of a school bus", ["a violinist", "a baker", "a diver"]), ("An app should help tourists find their way in an old city.", "a local guide", ["a chemist", "a judge", "a swimmer"]), ("A program should help a theater sell its tickets.", "a cashier of the theater", ["a miner", "a beekeeper", "a mechanic"]),
        ("An app should help people with an allergy choose food in a store.", "a person with a food allergy", ["a gardener", "a boxer", "a clockmaker"]), ("A program should count the plastic on beaches.", "a scientist who studies the sea", ["a hairdresser", "a goalkeeper", "a jeweler"])]
@tpl("cs11_who", 1)
def _(R): i = R.randrange(len(ROLE)); s, y, n = ROLE[i]; return mc(f"{s} Whose participation in the project would add the most useful knowledge about its users?", up(y), [up(x) for x in n], "Collaboration is especially useful with people who know the problem from their own experience.", key=f"cs11w{i}")
both("cs11", 1, 2, "collaboration in programming", """
+ Collaboration with users can lead to a better program
+ People with different experience can find mistakes that one person would miss
+ Online tools make it possible to work on one program from different cities
+ In pair programming two people work on the same code
+ Code taken from another person must be acknowledged
+ A good comment on someone's code is specific
+ The users of a program can help to improve it, even if they cannot program
+ Members of a team should test how their parts work together
+ Collaboration can reduce bias in a program
+ The members of a team need an agreement about who does what
+ Programs are often improved after the feedback of users
- A program written by one person always has fewer mistakes
- Only professional programmers can give useful feedback
- Pair programming means that two people write two different programs
- It is not necessary to name the author of code from the internet
- Collaboration is possible only if everyone is in the same room
- Users should see a program only after all work is finished
- A team in which everyone has the same experience finds the most problems
- Listening to others is a waste of time in programming
- The best team is always the largest one
- If a team has a plan, its members do not need to talk any more
- The opinion of users is important only for games
""")

# ================= 1.2 program design =================
APPS = [("An app shows the nearest bus stop on a map after the user presses a button", "To help people get around the city by public transport", "It finds the location of the user and shows the closest stop"), ("A program reads the temperature in a greenhouse every minute and opens a window when it is too hot", "To keep the plants healthy", "It compares the temperature with a limit and opens a window"), ("An app shows a word in a foreign language and checks the translation that the user types", "To help people learn a language", "It compares the typed translation with the right one"), ("A program adds up the prices of all products in a shopping list", "To help people plan their spending", "It adds the prices and displays the sum"),
        ("An app counts the steps of its user and shows a message after 10,000 steps", "To encourage people to move more", "It counts steps and displays a message at 10,000"), ("A program plays a sound if a baby cries in another room", "To let parents know that their baby needs them", "It compares the level of sound with a limit and plays a signal"), ("An app takes a photo of a plant and displays its name", "To help people learn about nature", "It compares the photo with stored pictures and displays a name"), ("A program mixes the questions of a test in a random order for each student", "To make cheating at a test harder", "It puts the questions into a random order"),
        ("An app reads the text of a web page aloud", "To help people who cannot see the page well", "It turns text into speech"), ("A program stores the marks of a class and displays the average", "To help a teacher follow the progress of the class", "It computes the average of the stored marks"), ("An app lets neighbors offer things that they do not need", "To reduce waste and help neighbors", "It stores offers and shows them to other users"), ("A program draws a graph of the money spent each month", "To make people aware of their spending", "It displays the monthly sums as a graph")]
@tpl("cs12_aim", 1)
def _(R):
    i, j, k = R.sample(range(len(APPS)), 3); a, p, f = APPS[i]; w = R.randrange(2); q = ("purpose", p, [f, APPS[j][1], APPS[k][1]]) if w == 0 else ("function", f, [p, APPS[j][2], APPS[k][2]])
    return mc(f"{a}. Which statement describes the **{q[0]}** of the program?", q[1], q[2], "The purpose is the reason why a program was made, the problem that it solves. The function is what the program does while it runs.", key=f"cs12a{i}{w}{j % 3}")
sets1("cs12_io", 1, """
input to a program : a text typed on a keyboard ; a tap on a touch screen ; a sound recorded by a microphone ; a photo taken by the camera for a program ; the temperature measured by a sensor ; a file that a program opens and reads ; the position sent by a GPS receiver ; data that a program receives from another program
output of a program : a picture shown on the screen ; a sound played by the speaker ; a vibration of the phone ; a page printed by the printer ; a message sent to another program ; a file that a program saves ; a light turned on by a program ; a text displayed for the user
""", "Which of these is an example of {}?", "Which of these is **not** an example of {}?", "What is this an example of: {}?")
EVENTS = [("A light turns on when a person claps.", "the sound of clapping", "the light"), ("A phone shows a message when its battery is low.", "the level of the battery", "the message on the screen"), ("A door opens when a card is held near the reader.", "the data on the card", "the movement of the door"), ("A game adds a point when the player taps a star.", "the tap of the player", "the new number of points on the screen"), ("A car beeps when it comes close to a wall.", "the distance to the wall", "the beep"), ("A heater starts when the room is colder than 18 degrees.", "the temperature of the room", "the signal that starts the heater"), ("An app translates a spoken sentence and displays the translation.", "the spoken sentence", "the displayed translation"), ("A robot stops when its sensor touches a box.", "the signal of the sensor", "the stop of the motors"), ("A camera takes a picture when someone smiles.", "the image of the face", "the saved picture"), ("A watch vibrates when a message arrives.", "the message from the network", "the vibration")]
@tpl("cs12_ev", 1)
def _(R):
    i, j, k = R.sample(range(len(EVENTS)), 3); s, a, b = EVENTS[i]; w = R.randrange(2); r, x = (a, b) if w == 0 else (b, a); return mc(f"{s} What is the {'input' if w == 0 else 'output'} of the program?", up(r), [up(x), up(EVENTS[j][1 + w]), up(EVENTS[k][1 + w])], "Input is the data that a program receives, and output is the data or the signal that it sends out. An event, such as a tap, supplies input.", key=f"cs12e{i}{w}{j % 2}")
deck1("cs12_deck", 1, """
What is an iterative development process? | The program is tested, improved, and tested again, many times | Every part of the program is written only once ;; The program contains a loop ;; The program is written in several languages | The results of each round are used in the next one.
What is an incremental development process? | The program is divided into small parts, each of which works before the next one is added | All parts are written at once and tested on the last day ;; Each version has fewer features than the one before ;; The program increases a variable by 1 | It is easier to find a mistake in the part that was just added.
Which step usually comes first in the development of a program? | Finding out what the users need | Writing the last procedure ;; Selling the program ;; Correcting the mistakes of users | The requirements come from the study of the problem and its users.
What is a program specification? | A description of what the program must do | The price of the program ;; A list of the mistakes in the program ;; The size of the screen | It is made before or together with the design.
Why are comments written in the code? | To explain to people what the code does | To make the program run faster ;; To hide mistakes from the computer ;; To store the data of the users | Comments do not change how the program runs.
When should the documentation of a program be written? | During the whole development | Only after all users have complained ;; Never, if the code is short ;; Only before the first line of code | It is easier to describe a part when it has just been written.
What is a prototype? | An early and simple version that shows how the program could look or work | The final version that is sold ;; A list of passwords ;; A mistake in the design | Users can try it and give their opinion early.
A program reacts to the press of a button. What is the press of the button called? | An event | A comment ;; A syntax error ;; A simulation | In event-driven programs the code runs when an event happens.
In an event-driven program, what decides the order in which its parts run? | The events, such as clicks and key presses | The number of comments ;; The alphabetical order of procedures ;; The size of the file | The parts do not run strictly from top to bottom.
Which question helps to define the **purpose** of a program? | What problem should it solve? | In which line does the loop begin? ;; How many variables are there? ;; Which color do the comments have? | The purpose is the reason for making the program.
What belongs to the investigation phase of a project? | Surveys, interviews, and observation of users | Printing the final version ;; Deleting old versions ;; Choosing names for local variables | The investigation shows the needs and the limits of the project.
A team made a diagram of all screens of an app and of the ways between them. Which phase is this? | Design | Testing ;; Sale ;; Investigation of mistakes after the release | The design describes how the program will be organized and what the user will see.
Why is a layout of the user interface drawn before the code is written? | Changes in a drawing are quick and cheap | The computer cannot run a program without a drawing ;; It replaces the testing ;; The drawing is a part of the code | Users can also give their opinion about a drawing.
A program behaves in the same way each time it gets the same input and has no random values. How can its behavior be described? | By its inputs and the outputs that belong to them | Only by the name of its author ;; By the number of its comments ;; It cannot be described | The function of a program is what it does for the inputs that it gets.
A student used a part of a program from a website with permission. Where should this be written? | In the documentation or in a comment, with the author and the source | Nowhere, because there was permission ;; Only in a private message to a friend ;; In the name of a variable | Each piece of code by another author must be acknowledged.
After the test, users say that the text in an app is hard to read. What does an iterative process suggest? | To change the design, and then to test it with users again | To ignore the opinion ;; To start a completely different project ;; To remove all text from the app | Feedback leads to a new version, and the new version is tested too.
A program is too complex to write at once. What should a programmer do? | Divide it into smaller parts and make them work one by one | Write all lines without running them ;; Wait for a faster computer ;; Give all variables short names | Small parts are easier to design, test, and understand.
Which information is the most useful in the description of a procedure? | What it does, which parameters it needs, and what it returns | How long it took to write it ;; The favorite color of the author ;; The number of spaces in it | Other programmers can then use it without reading its code.
""")
terms1("cs12_term", 1, """
program = a collection of statements that performs a task when a computer runs it
code segment = a part of a program
input = data that is sent to a program to be processed
output = data that is sent from a program to a device or to another program
event = an action, such as a click, that supplies input to a program
event-driven program = a program whose parts run when something happens, and not simply one after another
user interface = the part of a program with which people see it and control it
prototype = an early and simple version of a program for trying out ideas
program requirement = a statement of what the program must be able to do
comment = a note in the code that is written for people and ignored by the computer
purpose of a program = the problem that it solves or the interest that it follows
""")
sets1("cs12_phase", 2, """
investigation of a project : a survey among future users ; an interview with a doctor about a health app ; a study of similar programs ; watching how people solve the problem now
design of a program : a drawing of the screens ; a diagram of the parts of the program ; a plan of how the parts exchange data ; a list of procedures with their parameters
testing of a program : running the program with unusual input ; comparing the result with the expected one ; letting a group of users try the program ; checking the smallest and the largest allowed values
""", "Which of these belongs to this phase: {}?", "Which of these does **not** belong to this phase: {}?", "To which phase does this belong: {}?")
both("cs12", 1, 2, "the development of programs", """
+ A development process can be both iterative and incremental
+ The requirements describe what a program must do
+ The input of a program can come from a user, a sensor, a file, or another program
+ The output of a program often depends on its input
+ Comments help people understand a program
+ The documentation should be written during the whole development
+ The same program can have a purpose such as fun or creativity
+ Testing a prototype can change the design of a program
+ An incremental process adds working parts one by one
+ The needs of users can be studied with surveys and interviews
+ Different development processes are possible, but most of them include design and testing
- The purpose of a program is the list of all its variables
- Comments make a program slower
- In an iterative process each step is done only once
- A program can get input only from a keyboard
- A program without errors does not need any documentation
- The output of a program is always a text
- The design should be finished before anybody talks to the users
- All programs must solve a scientific problem
- An incremental process means that the program is tested only when it is complete
- The computer runs the comments of a program first
- A program that reacts to clicks always runs strictly from the first line to the last
""")

# ================= 1.3 debugging =================
ERRK = {"A syntax error": "The rules of the programming language are broken, so the program cannot be run at all.", "A logic error": "The program runs without any message, but it gives a wrong result.", "A run-time error": "The mistake appears while the program is running and stops it.", "An overflow error": "The computer tries to store a number that is too large for the given number of bits."}
ERRX = {"A syntax error": ["A closing bracket is missing, and the program cannot be started", "The word `REPEAT` is written as `REPAET`, and the program does not start", "One of the quotation marks of a string is missing, and the code cannot be translated", "A comma between two parameters was forgotten, and the computer does not accept the line"], "A logic error": ["A program for the area of a rectangle adds the sides, and its answer is wrong", "A discount is given to orders below 100 dollars, although it was planned for orders above 100", "A loop stops too early, so the last student is missing from the list", "The average of five marks is always displayed as five times too large", "A game adds a point when the player misses"],
        "A run-time error": ["The program starts, but it stops when it tries to divide by zero", "A program stops with a message when it asks for the 11th element of a list with 10 elements", "A program works until the user types a word where it expects a number, and then it stops", "A program stops when it tries to open a file that does not exist"], "An overflow error": ["A counter with 8 bits holds 255, and the program adds 1 to it", "The product of two large integers does not fit into the 32 bits that are reserved for it", "The number of views of a video becomes greater than the largest integer that the program can store"]}
@tpl("cs13_kind", 1)
def _(R):
    k = R.choice(list(ERRX)); i = R.randrange(len(ERRX[k])); s = ERRX[k][i]; return mc(f"{s}. What kind of error is this?", k, [x for x in ERRK if x != k], ERRK[k], key=f"cs13k{k}{i}")
@tpl("cs13_ex", 1)
def _(R):
    k = R.choice(list(ERRX)); i = R.randrange(len(ERRX[k])); o3 = [R.choice(ERRX[x]) for x in ERRX if x != k] if "run" not in k else [*R.sample(ERRX["A logic error"], 2), R.choice(ERRX["A syntax error"])]; return mc(f"Which situation is an example of {k[0].lower() + k[1:]}?", ERRX[k][i], o3, ERRK[k], key=f"cs13x{k}{i}{o3[0][:12]}")
BUG = [  # description, right code, wrong code, what it should do as a test, values for the test, a hint
    ("display “pass” for a score of 60 or more, and “fail” otherwise", iff("score ≥ 60", 'DISPLAY("pass")', 'DISPLAY("fail")'), iff("score > 60", 'DISPLAY("pass")', 'DISPLAY("fail")'), "score", [60, 59, 75, 30, 61, 90], "The border value must be tested: 60 itself belongs to “pass”."),
    ("display “child” for ages below 12, “teen” for ages from 12 to 17, and “adult” from 18", iff("age < 12", 'DISPLAY("child")', iff("age < 18", 'DISPLAY("teen")', 'DISPLAY("adult")')), iff("age < 12", 'DISPLAY("child")', iff("age < 17", 'DISPLAY("teen")', 'DISPLAY("adult")')), "age", [17, 5, 12, 16, 18, 40], "With `age < 17` only the age 17 falls into the wrong group: it is displayed as “adult”."),
    ("display the distance of `n` from zero", iff("n < 0", "DISPLAY(0 - n)", "DISPLAY(n)"), "DISPLAY(n)", "n", [-4, 0, 7, 12, 3, 25], "A negative number shows the mistake, because its sign is not removed."),
    ("display “even” for even numbers and “odd” for odd ones", iff("n MOD 2 = 0", 'DISPLAY("even")', 'DISPLAY("odd")'), iff("n MOD 4 = 0", 'DISPLAY("even")', 'DISPLAY("odd")'), "n", [6, 4, 7, 12, 15, 20], "6 is even, but it is not divisible by 4."),
    ("display the price of `n` tickets: 5 dollars each, but 4 dollars each if there are 10 tickets or more", iff("n ≥ 10", "DISPLAY(n * 4)", "DISPLAY(n * 5)"), iff("n > 10", "DISPLAY(n * 4)", "DISPLAY(n * 5)"), "n", [10, 9, 11, 20, 1, 3], "The border value is 10, and the wrong program still counts 5 dollars there."),
    ("display “yes” if `n` is from 1 to 6, and “no” otherwise", iff("(n ≥ 1) AND (n ≤ 6)", 'DISPLAY("yes")', 'DISPLAY("no")'), iff("n ≤ 6", 'DISPLAY("yes")', 'DISPLAY("no")'), "n", [0, 1, 6, 7, 4, 15], "The lower border is never checked, so 0 gives “yes”."),
    ("display “free” for children younger than 6 and for people older than 65, and “pay” for the others", iff("(age < 6) OR (age > 65)", 'DISPLAY("free")', 'DISPLAY("pay")'), iff("age < 6", 'DISPLAY("free")', 'DISPLAY("pay")'), "age", [70, 3, 6, 20, 65, 40], "The second group is missing in the program."),
    ("display “divisible” if `n` is divisible by 3 and by 5, and “not divisible” otherwise", iff("(n MOD 3 = 0) AND (n MOD 5 = 0)", 'DISPLAY("divisible")', 'DISPLAY("not divisible")'), iff("(n MOD 3 = 0) OR (n MOD 5 = 0)", 'DISPLAY("divisible")', 'DISPLAY("not divisible")'), "n", [9, 15, 30, 7, 8, 45], "9 is divisible by 3 only, but the wrong program accepts it.")]
for _d, _g, _b, _v, _t, _h in BUG: assert [Run(_g, **{_v: x}).out != Run(_b, **{_v: x}).out for x in _t] == [True] + [False] * 5, _d
@tpl("cs13_test", 2)
def _(R):
    i = R.randrange(len(BUG)); d, g, b, v, t, h = BUG[i]; w = R.sample(t[1:], 3); return mc(f"The program should {d}.\n\n{J(b)}\n\nWhich value of `{v}` shows that there is a mistake in the program?", o(t[0]), [o(x) for x in w], f"{h} For `{v}` = {t[0]} the program displays “{out_(b, **{v: t[0]})}” instead of “{out_(g, **{v: t[0]})}”. For the other values the output is right.", key=f"cs13t{i}{sorted(w)}")
@tpl("cs13_fix", 2)
def _(R):
    i = R.randrange(len(BUG)); d, g, b, v, t, h = BUG[i]; M = []
    for a, c in (("≥", "≤"), ("<", ">"), (">", "<"), ("AND", "OR"), ("OR", "AND"), ("= 0", "= 1"), ("60", "61"), ("18", "19"), ("< 12", "< 11"), ("* 4", "* 5"), ("0 - n", "n - 0"), ("≤", "<"), ("n ≥ 10", "n = 10"), ("MOD 2", "MOD 3"), ("> 65", "< 65"), ("n ≥ 1)", "n > 1)")):
        if a in g: M.append(g.replace(a, c))
    want = [Run(g, **{v: x}).out for x in t]; w = [b] + [x for x in dict.fromkeys(M) if x != b and [Run(x, **{v: y}).out for y in t] != want]
    return mc(f"Which code segment will {d}?", o(g), [o(x) for x in w[:1] + R.sample(w[1:], 2)], h, key=f"cs13f{i}{R.randrange(2)}") if len(w) > 2 else None
BUGL = [("the sum of all numbers in the list `a`", "s ← 0\n" + each("x", "a", "s ← s + x") + "\nDISPLAY(s)", "s ← 0\n" + each("x", "a", "s ← x") + "\nDISPLAY(s)", "The variable `s` is replaced in each pass, and nothing is added to it."), ("how many numbers in the list `a` are greater than 10", "s ← 0\n" + each("x", "a", iff("x > 10", "s ← s + 1")) + "\nDISPLAY(s)", "s ← 0\n" + each("x", "a", iff("x > 10", "s ← s + x")) + "\nDISPLAY(s)", "The program adds the numbers themselves and does not count them."), ("the greatest number of the list `a`", "s ← a[1]\n" + each("x", "a", iff("x > s", "s ← x")) + "\nDISPLAY(s)", "s ← a[1]\n" + each("x", "a", iff("x < s", "s ← x")) + "\nDISPLAY(s)", "The comparison is turned around, so the program finds the smallest number."),
        ("the average of the numbers in the list `a`", "s ← 0\n" + each("x", "a", "s ← s + x") + "\nDISPLAY(s / LENGTH(a))", "s ← 0\n" + each("x", "a", "s ← s + x") + "\nDISPLAY(s * LENGTH(a))", "The sum is multiplied by the number of elements and not divided by it."), ("the sum of all numbers in the list `a`", "s ← 0\ni ← 1\n" + until("i > LENGTH(a)", "s ← s + a[i]", "i ← i + 1") + "\nDISPLAY(s)", "s ← 0\ni ← 2\n" + until("i > LENGTH(a)", "s ← s + a[i]", "i ← i + 1") + "\nDISPLAY(s)", "The index starts with 2, so the first element is never added."), ("the product of the numbers in the list `a`", "s ← 1\n" + each("x", "a", "s ← s * x") + "\nDISPLAY(s)", "s ← 0\n" + each("x", "a", "s ← s * x") + "\nDISPLAY(s)", "The product starts with 0, so it stays 0 for ever.")]
@tpl("cs13_got", 2)
def _(R):
    i = R.randrange(len(BUGL)); d, g, b, h = BUGL[i]; n = R.choice([2, 4]) if i == 3 else R.randint(3, 4)
    for _ in range(50):
        a = R.sample(range(2, 25 if i != 5 else 6), n)
        if i != 3 or sum(a) % n == 0: break
    want, got = out_(g, a=a), out_(b, a=a)
    if want is None or got is None or want == got: return None
    return an(R, f"The program should display {d}, but it has a mistake.\n\n{J(b)}\n\nThe list `a` is `{ls_(a)}`. What does this program display?", int(got), [int(want), sum(a), len(a), max(a), a[-1], sum(a[:-1]), int(got) + 1], h + f" It displays {got} instead of {want}.", key=f"cs13g{i}{a}")
@tpl("cs13_why", 2)
def _(R):
    i = R.randrange(len(BUGL)); d, g, b, h = BUGL[i]; w = [x[3] for j, x in enumerate(BUGL) if j != i]; return mc(f"The program should display {d}, but its result is wrong.\n\n{J(b)}\n\nWhat is the mistake?", h, R.sample(w, 3), "Follow the program with a short list, for example `[3, 12]`. " + f"It displays {out_(b, a=[3, 12])}, but {out_(g, a=[3, 12])} is expected.", key=f"cs13y{i}{R.randrange(3)}")
@tpl("cs13_set", 3)
def _(R):
    a = R.choice([10, 18, 20, 50, 60, 100]); lo = R.choice([1, 0]); nm = R.choice(["n", "x", "value"]); k = R.randrange(2); hi = a
    good = ls_([lo - 1, lo, hi, hi + 1]); w = [ls_([lo + 2, lo + 3, hi - 3, hi - 2]), ls_([hi + 1, hi + 5, hi + 10, hi + 50]), ls_([lo, lo + 1, hi - 1, hi]), ls_([lo + 5] * 4)]
    return mc(f"A program accepts a whole number `{nm}` only if it is from {lo} to {hi}, both included. Which set of four values is the best for testing the limits?", o(good), [o(x) for x in R.sample(w, 3)], f"Mistakes often hide at the borders. The values right at the borders ({lo} and {hi}) must be accepted, and the values right outside ({lo - 1} and {hi + 1}) must be refused.", key=f"cs13s{a}{lo}{nm}")
@tpl("cs13_over", 2)
def _(R):
    b = R.choice([3, 4, 5, 6, 7, 8]); m = 2 ** b - 1; x = R.randint(m // 2 + 1, m); y = R.randint(1, m); over = x + y > m; w = R.randrange(2)
    if w == 0:
        good = [(p, q) for p in range(1, m + 1) for q in range(1, m + 1) if p + q > m]; fine = [(p, q) for p in range(1, m + 1) for q in range(1, m + 1) if p + q <= m and p + q > m // 2]; r, ws = R.choice(good), R.sample(fine, 3); s = lambda t: f"`{t[0]} + {t[1]}`"
        return mc(f"A program stores non-negative integers with {b} bits. Which addition causes an overflow error?", s(r), [s(t) for t in ws], f"With {b} bits the largest number is $2^{{{b}}} - 1 = {m}$. The sum {r[0] + r[1]} is greater, so it cannot be stored.", key=f"cs13o{b}{r}")
    return an(R, f"A program stores non-negative integers with {b} bits. A variable holds {x}. What is the smallest whole number that causes an overflow when it is added?", m + 1 - x, [m - x, m, m + 2 - x, x], f"The largest number with {b} bits is $2^{{{b}}} - 1 = {m}$. An overflow happens when the sum is {m + 1} or more: ${m + 1} - {x} = {m + 1 - x}$.", key=f"cs13v{b}{x}")
deck1("cs13_deck", 1, """
What is the debugging of a program? | Finding and correcting its mistakes | Making it longer ;; Translating it into another language ;; Selling it | Testing shows that there is a mistake, and debugging removes it.
A program runs without any message, but its result is wrong. What is the best first step? | Run it with simple values for which the right result is known, and compare | Buy a faster computer ;; Delete the program ;; Change a random line | A simple case shows where the values begin to differ.
Why do programmers add extra `DISPLAY` statements while they look for a mistake? | To see the values of variables at different moments | To make the program faster ;; To hide the mistake ;; To confuse the users | These statements are removed when the mistake is found.
What does it mean to trace a program by hand? | To follow it step by step and write down the values of its variables | To copy it with a pencil ;; To draw its screen ;; To count its words | Tracing shows the step at which something goes wrong.
Which input is especially useful in a test? | Values at the borders, such as the smallest and the largest allowed ones | Only values that the programmer likes ;; The same value many times ;; Only the values from the instructions | Many mistakes appear only at the borders.
A program was tested with ten inputs, and all results were right. What follows? | It works for these inputs, but there may still be mistakes | It is certainly free of mistakes ;; Testing was useless ;; The eleventh input will be wrong | Tests can show that there are mistakes, but they cannot prove that there are none.
A program worked yesterday. Today one new procedure was added, and it gives wrong results. Where should the search begin? | In the new procedure and in the places where it is called | In the operating system ;; In the oldest part of the program ;; In the keyboard | This is an advantage of adding small parts one by one.
Which kind of error is found by the computer before the program starts to run? | A syntax error | A logic error ;; A wrong purpose ;; A mistake in the plan of the user interface | The computer cannot translate code that breaks the rules of the language.
Which kind of error is the hardest for a computer to report? | A logic error, because the program runs and only its result is wrong | A syntax error, because the program does not start ;; A run-time error, because the program stops ;; An overflow error, because the number is large | The computer does not know what result the programmer wanted.
What should a test case contain? | The input and the expected result | Only the name of the tester ;; Only the time of the test ;; The full code of the program | Without an expected result it is impossible to tell whether the output is right.
An old program stores the year with two digits, so 2000 looks like 1900. What is the best name for this kind of problem? | A wrong design decision that leads to logic errors | A syntax error ;; A fault of the keyboard ;; A mistake of the user | The program runs, but it computes with wrong dates.
What tool of a programming environment stops the program at a chosen line, so that the variables can be looked at? | A debugger | A search engine ;; A firewall ;; A router | Besides debuggers, programmers use test values, tracing by hand, and extra output.
An error message names line 12, but line 12 looks right. What should the programmer check next? | The lines before it, for example a missing bracket in line 11 | The color of the screen ;; Only the last line ;; Nothing, the message is a mistake of the computer | The computer often notices a mistake only after the place where it was made.
A user finds a mistake after the release of a program. What should the programmer do? | Repeat the steps that lead to it, correct the code, and test again | Ask the user not to do this ;; Write a new program in another language ;; Hide the message | A mistake that can be repeated can be studied and corrected.
""")
both("cs13", 1, 2, "errors and testing", """
+ A logic error makes a program give a wrong result
+ A program with a syntax error does not run
+ A run-time error appears while the program is running
+ Testing with border values can find hidden mistakes
+ Division by zero causes a run-time error
+ Tests should include values for which the expected result is known
+ A test with unusual input helps to see how a program behaves
+ The results of testing are used to improve a program
+ Tracing by hand can help to find a mistake
+ An overflow error happens when a number is outside the range that can be stored
+ A program may have more than one mistake
- If a program runs without messages, its results are right
- A computer corrects logic errors by itself
- One test is enough for every program
- A syntax error can be found only by the users
- Only the largest input has to be tested
- A good programmer never makes mistakes and does not need tests
- Extra output statements always remove a mistake
- A program should be tested only once, at the very end
- An overflow error means that there is too much text on the screen
- A missing bracket is a logic error
- Testing proves that a program works for all possible inputs
""")

# ================= 2.1 binary numbers =================
def B(n, w=0): return f"{n:b}".zfill(w)
def powers(n): return " + ".join(str(2 ** i) for i in range(n.bit_length() - 1, -1, -1) if n >> i & 1)
def nearb(R, n, w):
    """Binary numbers that look like the right one."""
    c = [n ^ 1, n ^ 2, n ^ 4, n + 1, n - 1, int(B(n)[::-1], 2), n ^ (1 << max(0, n.bit_length() - 2))]; c = [x for x in dict.fromkeys(c) if x != n and 0 < x < 2 ** w]; return R.sample(c, 3) if len(c) > 2 else None
@tpl("cs21_to", 1)
def _(R):
    w = R.choice([4, 5, 6, 8]); n = R.randint(2 ** (w - 1) // 2 + 2, 2 ** w - 1); z = nearb(R, n, w); return mc(f"What is the decimal number {n} in binary?", o(B(n, w)), [o(B(x, w)) for x in z], f"${n} = {powers(n)}$. So there is a 1 at each of these places and a 0 at the other places.", key=f"cs21t{n}") if z else None
@tpl("cs21_from", 1)
def _(R):
    w = R.choice([4, 5, 6, 8]); n = R.randint(5, 2 ** w - 1); return an(R, f"What is the value of the binary number `{B(n, w)}` in decimal?", n, [n + 1, n - 1, n ^ 2, n ^ 4, 2 * n, int(B(n, w)[::-1], 2)], f"Each place is worth twice as much as the place to its right. The ones stand for ${powers(n)} = {n}$.", key=f"cs21f{B(n, w)}")
@tpl("cs21_order", 2)
def _(R):
    a = R.randint(6, 60); s = {a}
    while len(s) < 3: s.add(a + R.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]))
    x, y, z = R.sample(sorted(s), 3); show = [f"binary `{B(x)}`", f"decimal {y}", f"binary `{B(z)}`"]; V = [x, y, z]; names = ["I", "II", "III"]; p = lambda ix: ", ".join(names[i] for i in ix); good = tuple(sorted(range(3), key=lambda i: V[i])); w = R.sample([q for q in itertools.permutations(range(3)) if q != good], 3)
    return mc("Three numbers are given.\n\n" + "\n".join(f"- {names[i]}: {show[i]}" for i in range(3)) + "\n\nWhat is their order from the least to the greatest?", p(good), [p(q) for q in w], f"In decimal the numbers are {x}, {y}, and {z}.", key=f"cs21o{x},{y},{z}")
@tpl("cs21_bits", 1)
def _(R):
    w = R.randrange(3); b = R.randint(3, 10)
    if w == 0: n = R.randint(2 ** (b - 1), 2 ** b - 1); return an(R, f"How many bits are needed at least to store the number {n} in binary?", b, [b - 1, b + 1, b + 2, n // 2 if n // 2 not in (b, b + 1, b - 1) else b + 3], f"$2^{{{b - 1}}} = {2 ** (b - 1)} \\le {n}$ and ${n} < 2^{{{b}}} = {2 ** b}$. So {b} bits are needed.", key=f"cs21b{n}")
    if w == 1: th = R.choice(["students", "products", "countries", "colors", "seats", "books", "rooms", "songs", "sensors"]); n = R.randint(2 ** (b - 1) + 1, 2 ** b); return an(R, f"Each of {n} {th} gets its own code. All codes have the same number of bits. What is the smallest possible number of bits?", b, [b - 1, b + 1, b + 2, b * 2], f"{b - 1} bits give only ${2 ** (b - 1)}$ different codes, and {b} bits give ${2 ** b}$.", key=f"cs21c{n}{th}")
    return whole(R, f"How many different values can be written with {b} bits?", 2 ** b, [2 * b, 2 ** b - 1, 2 ** (b - 1), b * b], f"Each bit has two possible values, so there are $2^{{{b}}} = {2 ** b}$ combinations.", key=f"cs21v{b}")
@tpl("cs21_more", 2)
def _(R):
    a = R.randint(4, 16); d = R.randint(1, 5); th = R.choice(["A company changes the codes of its products", "A program changes the codes of its colors", "A library changes the codes of its books", "A school changes the codes of its students", "A zoo changes the codes of its animals"]); return an(R, f"{th} from {a} bits to {a + d} bits. How many times as many different codes are possible now?", 2 ** d, [d, 2 * d, 2 ** (d + 1), d + 1], f"Each extra bit doubles the number of codes: $2^{{{d}}} = {2 ** d}$.", key=f"cs21m{a}{d}{th[:12]}")
@tpl("cs21_max", 1)
def _(R):
    b = R.randint(3, 12); return whole(R, f"What is the largest non-negative integer that can be stored with {b} bits?", 2 ** b - 1, [2 ** b, 2 ** (b - 1), 2 ** (b - 1) - 1, 2 * b], f"All {b} bits are 1. This number is one less than $2^{{{b}}} = {2 ** b}$.", key=f"cs21x{b}")
@tpl("cs21_shift", 2)
def _(R):
    n = R.randint(5, 40); w = R.randrange(3)
    if w == 0: return an(R, f"A 0 is written at the right end of the binary number `{B(n)}`. What is the decimal value of the new number?", 2 * n, [n, 10 * n, 2 * n + 1, n + 2], f"`{B(n)}` is {n}. Each digit moves to a place that is worth twice as much, so the number doubles.", key=f"cs21s{n}0")
    if w == 1: return an(R, f"A 1 is written at the right end of the binary number `{B(n)}`. What is the decimal value of the new number?", 2 * n + 1, [n + 1, 10 * n + 1, 2 * n, 2 * n + 2], f"`{B(n)}` is {n}. The number doubles, and the new digit adds 1.", key=f"cs21s{n}1")
    return an(R, f"The last digit of the binary number `{B(2 * n)}` is removed. What is the decimal value of the new number?", n, [2 * n - 1, 2 * n, n + 1, n // 2], f"`{B(2 * n)}` is {2 * n}. Without the last 0 each digit is worth half as much: {n}.", key=f"cs21s{n}r")
@tpl("cs21_add", 2)
def _(R):
    a, b = R.randint(3, 30), R.randint(3, 30); s = a + b; w = max(5, s.bit_length()); z = nearb(R, s, w); return mc(f"What is the sum of the binary numbers `{B(a)}` and `{B(b)}`?", o(B(s, w)), [o(B(x, w)) for x in z], f"In decimal: ${a} + {b} = {s}$, and {s} is `{B(s, w)}` in binary.", key=f"cs21a{a},{b}") if z else None
@tpl("cs21_odd", 2)
def _(R):
    k = R.randrange(3); w = R.choice([5, 6, 7]); g = lambda f: R.choice([n for n in range(2 ** (w - 1), 2 ** w) if f(n)]); q, f, e = [("is odd", lambda n: n % 2 == 1, "The last place is worth 1, and all the other places are worth even numbers. So an odd number ends with 1."), ("is divisible by 4", lambda n: n % 4 == 0, "The last two places are worth 2 and 1, and all the others are multiples of 4. So both last digits must be 0."), (f"is greater than {2 ** (w - 1) + 2 ** (w - 2)}", lambda n: n > 2 ** (w - 1) + 2 ** (w - 2), f"The two highest places are worth {2 ** (w - 1)} and {2 ** (w - 2)}. Both must be 1, and at least one more digit must be 1.")][k]
    r = g(f); ws = set()
    while len(ws) < 3: ws.add(g(lambda n: not f(n)))
    return mc(f"Which of these binary numbers {q}?", o(B(r)), [o(B(x)) for x in sorted(ws)], e, key=f"cs21d{k}{r}{sorted(ws)[0]}")
@tpl("cs21_samp", 2)
def _(R):
    s, m, b = R.choice([10, 20, 50, 100, 1000, 8000]), R.choice([2, 3, 5, 10, 30, 60]), R.choice([8, 16]); k = R.randrange(2)
    if k == 0: return an(R, f"A sensor measures the temperature {s} times per second, and each measurement takes {b} bits. How many bits are stored in {m} seconds?", s * m * b, [s * m, s * b, m * b, s * m * b // 2], f"${s} \\cdot {m} = {s * m}$ measurements, and ${s * m} \\cdot {b} = {s * m * b}$ bits.", key=f"cs21p{s}{m}{b}")
    return an(R, f"A sound is recorded with {s} samples per second, {b // 8} byte{'s' if b > 8 else ''} each. How many bytes does a recording of {m} seconds take?", s * m * b // 8, [s * m * b, s * m + b // 8, s * b // 8, m * b // 8 if m * b // 8 != s * m * b // 8 else s * m * 3], f"${s} \\cdot {m} = {s * m}$ samples, and each one takes {b // 8} byte{'s' if b > 8 else ''}.", key=f"cs21q{s}{m}{b}")
deck1("cs21_deck", 1, """
What is a bit? | A binary digit, 0 or 1 | A group of ten digits ;; A part of a screen ;; A kind of a program | All digital data is made of bits.
How many bits are in one byte? | 8 | 2 ;; 10 ;; 16 | A byte can hold 256 different values.
The same bits can mean a number, a letter, or a color. What decides what they mean? | The way in which a program interprets them | The brand of the computer ;; The time of the day ;; The length of the cable | Bits have no meaning of their own, and the meaning comes from the rules of the program.
What is analog data? | Data that changes smoothly, such as the volume of music or the position of a runner | Data that is stored in binary ;; Data that never changes ;; Data about old computers | It can be approximated digitally with samples.
How is a sound turned into digital data? | Its value is measured at regular moments, and the measurements are stored as numbers | It is printed on paper ;; All its possible values are stored at once ;; It is compressed until nothing is left | This is called sampling.
What happens if a sound is sampled more often? | The digital copy is closer to the original, but it takes more memory | The file becomes smaller ;; The sound becomes louder ;; Nothing changes | More samples describe the smooth curve better.
Why is a digital copy of an analog signal an abstraction? | It leaves out the details between the samples | It contains more details than the original ;; It is always wrong ;; It has no connection with the original | The samples only approximate the real signal.
In a programming language, integers take 32 bits. What can happen with a very large result? | An overflow error | A syntax error ;; The computer adds more paper ;; The number becomes a string | The number of values that can be stored is limited.
A program computes `0.1 + 0.2` and displays 0.30000000000000004. What is the reason? | A round-off error: some decimal fractions cannot be stored exactly in binary | An overflow error ;; The computer is broken ;; A logic error of the user | Real numbers are stored with a limited number of bits.
Which statement about abstraction in number systems is right? | Each higher abstraction, such as a letter or a color, is built from bits | A computer stores letters without bits ;; Colors are stored as small pictures ;; Decimal digits are stored with ten different voltages | At the lowest level all data is a sequence of bits.
What is the value of the leftmost 1 in the binary number `10000`? | 16 | 10000 ;; 5 ;; 8 | The places are worth 16, 8, 4, 2, 1.
Why do computers use the binary system? | Two states, such as low and high voltage, are easy to build and to tell apart | People count in binary ;; Binary numbers are shorter than decimal ones ;; Decimal numbers cannot be written in any other way | The two states are written as 0 and 1.
A color is stored as three numbers from 0 to 255: red, green, and blue. How many bits does one color take? | 24 | 3 ;; 8 ;; 255 | Each of the three numbers takes 8 bits.
What does the number system with the base 2 have in common with the decimal one? | The value of a digit depends on its place | Both use ten digits ;; Both use letters ;; A number has the same digits in both | In decimal the places are powers of 10, and in binary they are powers of 2.
""")
terms1("cs21_term", 1, """
bit = the smallest unit of data, which is 0 or 1
byte = a group of 8 bits
analog data = data with values that change smoothly over time
digital data = data that is stored as a limited number of separate values
sampling = the measurement of an analog signal at regular moments
overflow error = the result of an operation does not fit into the given number of bits
round-off error = a real number is stored only approximately
base 2 = a number system with the two digits 0 and 1
""")
both("cs21", 1, 2, "binary numbers and digital data", """
+ With each extra bit the number of possible values doubles
+ A binary number that ends with 0 is even
+ Text, sound, and pictures are all stored as bits
+ The same sequence of bits can stand for different things in different programs
+ With 8 bits there are 256 different values
+ A digital recording of a sound is an approximation
+ More samples per second give a better approximation
+ Real numbers are often stored only approximately
+ A fixed number of bits limits the range of integers
+ The binary number `111` is equal to 7
+ A byte has 8 bits
- With 8 bits the largest non-negative integer is 256
- The binary number `100` is equal to 100 in decimal
- Two bits can hold only two different values
- A computer stores letters directly, without numbers
- A digital copy always contains all the details of an analog signal
- Every decimal fraction can be stored exactly in binary
- A binary number that ends with 1 is even
- Sampling less often gives a more exact copy
- A bit can hold any digit from 0 to 9
- The bits `01000001` always mean the letter A, in every program
- Overflow can be avoided by displaying fewer digits
""")

# ================= 2.2 compression =================
def rle(s): return "".join(f"{len(list(g))}{c}" for c, g in itertools.groupby(s))
def runs_(R, k, hi=9, cs="ABC"):
    out, last = "", ""
    for _ in range(k): c = R.choice([x for x in cs if x != last]); out += c * R.randint(1, hi); last = c
    return out
RL = "A picture with few colors is stored row by row. Each letter stands for the color of one pixel. To compress a row, each group of equal letters is replaced with the length of the group and the letter."
@tpl("cs22_rle", 1)
def _(R):
    s = runs_(R, R.choice([3, 4, 5]), 6, R.choice(["ABC", "RGB", "WB", "XYZ"])); r = rle(s); g = [(len(list(v)), c) for c, v in itertools.groupby(s)]; mk = lambda t: "".join(f"{n}{c}" for n, c in t); i = R.randrange(len(g))
    w = [mk([(n + (1 if j == i else 0), c) for j, (n, c) in enumerate(g)]), "".join(f"{c}{n}" for n, c in g), mk(sorted(g, key=lambda t: t[1])), mk([(s.count(c), c) for c in dict.fromkeys(s)]), mk(g[::-1]), mk(g[:-1])]; w = [x for x in dict.fromkeys(w) if x != r]
    return mc(f"{RL} For example, `AAAB` becomes `3A1B`.\n\nWhat does the row `{s}` become?", o(r), [o(x) for x in R.sample(w, 3)], f"The groups are, in order: {', '.join(f'{n} × {c}' for n, c in g)}.", key=f"cs22r{s}")
@tpl("cs22_unrle", 1)
def _(R):
    s = runs_(R, R.choice([3, 4]), 5, R.choice(["ABC", "RGB", "WB", "XYZ"])); r = rle(s); g = [(len(list(v)), c) for c, v in itertools.groupby(s)]; mk = lambda t: "".join(c * n for n, c in t); w = [mk(g[::-1]), mk([(n + 1, c) for n, c in g]), mk(sorted(g, key=lambda t: t[1])), mk([(g[j - 1][0], c) for j, (n, c) in enumerate(g)]), mk([(n, c) for n, c in g[:-1]] + [(g[-1][0] + 1, g[-1][1])]), mk([(1, c) for _, c in g])]; w = [x for x in dict.fromkeys(w) if x != s]
    return mc(f"{RL} For example, `AAAB` becomes `3A1B`.\n\nWhich row was compressed to `{r}`?", o(s), [o(x) for x in R.sample(w, 3)], "Each number tells how many times the next letter is repeated. The original row can be restored exactly, so this compression is lossless.", key=f"cs22u{r}")
@tpl("cs22_best", 2)
def _(R):
    n = R.choice([10, 12, 14]); long_ = lambda k: (lambda c: "".join(x * m for x, m in zip(R.sample("ABCD", k), c)))([n // k + (1 if i < n % k else 0) for i in range(k)])
    r = long_(2); w = []
    while len(w) < 3:
        x = "".join(R.choice("ABCD") for _ in range(n))
        if len(rle(x)) > len(rle(r)) + 4 and x not in w: w.append(x)
    if R.random() < .5: return mc(f"{RL} Which row becomes the shortest after this compression?", o(r), [o(x) for x in w], f"Long groups of equal letters compress well. `{r}` becomes `{rle(r)}`.", key=f"cs22b{r}{w[0]}")
    bad_ = "".join("ABCD"[i % 4] for i in range(n)) if R.random() < .5 else "".join("AB"[i % 2] for i in range(n)); g = [long_(k) for k in (2, 3, 4)]; return mc(f"{RL} Which row becomes **longer** than it was?", o(bad_), [o(x) for x in g], f"All groups have the length 1, so each letter becomes two characters. `{bad_}` becomes `{rle(bad_)}`. No method makes every file shorter.", key=f"cs22l{bad_}{g[0]}")
@tpl("cs22_pct", 1)
def _(R):
    a = R.choice([200, 400, 500, 800, 1000, 1200, 2000, 5000]); p = R.choice([10, 20, 25, 30, 40, 50, 60, 70, 75, 80, 90]); b = a * (100 - p) // 100; k = R.randrange(3); u = R.choice(["kilobytes", "megabytes", "bytes"])
    if k == 0: return an(R, f"A file of {a} {u} becomes a file of {b} {u} after compression. By what percent did the size decrease?", p, [100 - p, p + 5, p - 5, 100 * (a - b) // b if (a - b) % b == 0 or b == 0 else p + 10], f"The size decreased by {a - b} {u}: $\\frac{{{a - b}}}{{{a}}} \\cdot 100\\% = {p}\\%$.", "%", key=f"cs22p{a}{p}{u}")
    if k == 1: return an(R, f"A compression method makes files smaller by {p} percent. What is the size of a file of {a} {u} after the compression, in {u}?", b, [a - b, a - p, b + a // 10, a + b], f"{100 - p} percent of the size is left: ${n_(Fr(100 - p, 100))} \\cdot {a} = {b}$.", key=f"cs22q{a}{p}{u}")
    return an(R, f"After a compression by {p} percent a file has {b} {u}. What was its size before, in {u}?", a, [b + b * p // 100, a - b, 2 * b if 2 * b != a else 3 * b, a + b], f"{b} {u} are {100 - p} percent of the original size: ${b} : {n_(Fr(100 - p, 100))} = {a}$.", key=f"cs22o{a}{p}{u}")
DICT = [("the", "#"), ("ing", "*"), ("and", "&"), ("ould", "%"), ("ther", "@"), ("row", "$"), ("ea", "!")]
SENT = ["the cat and the dog and the bird", "sing a song and bring the thing", "row row row the boat and sing", "she could and he should and we would", "mother and father and brother", "grow and throw and row", "read the tea and eat the meat", "the rain and the wind and the snow", "going and coming and staying", "neither the other nor the brother", "the sand and the land and the hand", "each teacher can reach the peach"]
def squeeze(s, d):
    for a, b in d: s = s.replace(a, b)
    return s
@tpl("cs22_key", 2)
def _(R):
    for _ in range(20):
        s = R.choice(SENT); d = [x for x in R.sample(DICT, 2) if s.count(x[0]) > 1]
        if len(d) == 2 and not any(a[0] in b[0] for a in d for b in d if a != b): break
    else:
        d = [x for x in DICT if s.count(x[0]) > 1][:1]
        if not d: return None
    t = squeeze(s, d); k = "\n".join(f"- `{b}` stands for `{a}`" for a, b in d)
    if R.random() < .5: return an(R, f"A text is compressed with this key.\n\n{k}\n\nHow many characters, spaces included, does the compressed text of this sentence have (without the key)?\n\n`{s}`", len(t), [len(s), len(t) + 2, len(t) - 2, len(s) - sum(len(a) for a, _ in d)], f"The compressed text is `{t}`. It has {len(t)} characters instead of {len(s)}.", key=f"cs22k{s}{d}")
    w = [squeeze(s, d[:1]) if len(d) > 1 else s.replace(d[0][0], d[0][1], 1), s.replace(d[0][0], d[0][1], 1), squeeze(s, d).replace(" ", ""), squeeze(s, [(d[0][0], d[-1][1]), (d[-1][0], d[0][1])]) if len(d) > 1 else s.replace(d[0][0], ""), squeeze(s, d)[:-2]]; w = [x for x in dict.fromkeys(w) if x != t]
    return mc(f"A text is compressed with this key.\n\n{k}\n\nWhat is the compressed form of this sentence?\n\n`{s}`", o(t), [o(x) for x in w[:3]], f"Every place where a part of the key appears is replaced. The key is needed to restore the text exactly.", key=f"cs22c{s}{d}") if len(w) > 2 else None
WHEN = [("A hospital sends X-ray pictures to another hospital, and no detail may be lost", 1), ("A text of a contract must be restored exactly", 1), ("The code of a program is stored in a compressed folder", 1), ("A table with the marks of all students is sent by mail", 1), ("A bank stores the list of its payments", 1), ("An archive keeps the original recordings for later work with them", 1), ("A scientist stores measurements that will be analyzed later", 1), ("A video call runs over a slow connection", 0), ("A website shows small preview pictures that must load quickly", 0), ("A music app saves the traffic of its users, and small losses of quality are fine", 0), ("A phone must send a holiday photo with a slow connection as fast as possible", 0), ("A film is streamed to a small screen with a limited data plan", 0), ("A thousand photos must fit on a small memory card, and the quality is not very important", 0)]
@tpl("cs22_when", 1)
def _(R):
    i = R.randrange(len(WHEN)); s, k = WHEN[i]; r, w = ("Lossless compression, because the original must be restored exactly", "Lossy compression, because a much smaller file is more important than every detail"); c = [r, w] if k else [w, r]
    return mc(f"{s}. Which kind of compression fits best?", c[0], [c[1], "Lossless compression, because it always gives the smallest file", "Lossy compression, because the original can be restored exactly"], "Lossless compression restores the original exactly. Lossy compression usually saves more space, but some details are lost for ever.", key=f"cs22w{i}")
deck1("cs22_deck", 1, """
What is lossless compression? | The original data can be restored completely | The file always becomes half as large ;; A part of the data is deleted for ever ;; The data is made secret | Nothing is lost when the file is opened again.
What is lossy compression? | The file becomes smaller, but the original can be restored only approximately | The file is lost after the compression ;; The original can be restored exactly ;; The file becomes larger | It is often used for photos, music, and video.
What is the main reason for compressing data? | To save storage space and the time of transmission | To protect it with a password ;; To make it easier to read for people ;; To add new information | Fewer bits are stored and sent.
Which kind of compression usually makes a photo file smaller? | Lossy compression | Lossless compression ;; Both always give the same size ;; Photos cannot be compressed | It removes details that people hardly notice.
A compressed file has fewer bits than the original. Does it always contain less information? | No, in lossless compression all information is still there | Yes, fewer bits always mean less information ;; Yes, because a part of the text is deleted ;; No, but only if the file is a video | Repeated parts can be written in a shorter way.
On what does the amount of saved space depend? | On the repetition in the data and on the method | Only on the name of the file ;; Only on the speed of the computer ;; On the number of its users | Data without repetition is hard to compress.
A file was compressed with a lossless method, and then it was compressed again in the same way. What usually happens? | The second time almost nothing is saved | The file becomes half as large each time ;; The file becomes empty ;; The original is lost | After the first time there is hardly any repetition left.
Why can text not be compressed with a lossy method for a contract? | A changed word or number could change its meaning | Text has too many bits ;; Text has no repetition ;; Lossy methods work only in the dark | In texts and programs each character matters.
A photo was compressed with a lossy method and then saved again in high quality. What happens to the lost details? | They stay lost | They come back ;; They become twice as good ;; They move to another file | Lossy compression cannot be undone.
What is a key (or a dictionary) in the compression of a text? | A table that tells which short sign stands for which part of the text | A password ;; The first word of the text ;; The size of the file | The key must be stored too, because the text cannot be restored without it.
Two methods were tried on a song. Method A gave 4 megabytes and restores the song exactly. Method B gave 1 megabyte and sounds slightly different. Which statement is right? | A is lossless and B is lossy | A is lossy and B is lossless ;; Both are lossless ;; Both are lossy | Only method A restores the original data.
When is lossless compression a better choice than lossy? | When the quality or the exact restoration is the most important thing | When the file must be as small as possible ;; When the connection is very slow ;; Never | The choice depends on what matters more: quality or size.
""")
both("cs22", 1, 2, "data compression", """
+ Lossless compression makes it possible to restore the original data exactly
+ Lossy compression usually reduces the size more than lossless compression
+ Data with many repeated parts can be compressed well
+ Fewer bits after the compression do not always mean less information
+ A lossy method is often good enough for a video call
+ A program file should be compressed with a lossless method
+ Compressed files can be sent faster
+ Some files hardly become smaller after compression
+ After lossy compression some details are lost for ever
+ The choice of a method depends on what matters more, size or quality
+ To restore a text that was compressed with a key, the key is needed
- Lossy compression can always be undone completely
- Every file can be made smaller by every compression method
- Lossless compression always gives a smaller file than lossy compression
- Compression is the same as encryption
- A compressed file always contains less information than the original
- Compression adds details to a picture
- Lossless compression removes the details that people do not notice
- A file can be compressed again and again until it has one bit
- Only texts can be compressed
- Lossy compression is the best choice for the payments of a bank
- Compression makes sense only for computers without the internet
""")

# ================= 2.3 extracting information =================
CTX3 = [("store", ["product", "price", "sold", "month"], [["tea", "milk", "bread", "rice", "juice"], [2, 3, 4, 5, 6, 8], range(5, 60), ["May", "June", "July"]]), ("library", ["book", "pages", "loans", "section"], [["Atlas", "Poems", "Chess", "Ocean", "Stars"], [90, 120, 200, 250, 310, 420], range(1, 40), ["science", "art", "travel"]]), ("sports club", ["player", "age", "points", "team"], [["Mia", "Leo", "Noor", "Chen", "Sara", "Omar"], [13, 14, 15, 16, 17], range(2, 30), ["red", "blue", "green"]]), ("school", ["student", "grade", "score", "subject"], [["Aru", "Ivan", "Lina", "Timur", "Kim"], [8, 9, 10, 11], range(40, 100), ["math", "art", "music"]])]
@tpl("cs23_filter", 1)
def _(R):
    i = R.randrange(4); pl, h, v = CTX3[i]; v = [list(x) for x in v]; rows = [[R.choice(v[0]), R.choice(v[1]), R.choice(v[2]), R.choice(v[3])] for _ in range(R.choice([6, 7, 8]))]; a = sorted(r[2] for r in rows)[R.randint(2, 4)]; g = R.choice(v[3]); w = R.randrange(3)
    c, f = [(f"`{h[2]}` is greater than {a}", lambda r: r[2] > a), (f"`{h[3]}` is “{g}” **and** `{h[2]}` is greater than {a}", lambda r: r[3] == g and r[2] > a), (f"`{h[3]}` is “{g}” **or** `{h[2]}` is greater than {a}", lambda r: r[3] == g or r[2] > a)][w]; n = sum(map(f, rows)); x, y = sum(r[3] == g for r in rows), sum(r[2] > a for r in rows)
    if w and (n in (x, y) or n == 0): return None
    return an(R, f"A {pl} keeps its data in this table.\n\n{table(h, rows)}\n\nHow many rows are left after a filter that keeps only the rows in which {c}?", n, [x, y, x + y, n + 1, n - 1 if n > 1 else n + 2, len(rows) - n], "Check the condition row by row." + (" With **and** both parts must be true." if w == 1 else " With **or** one true part is enough, and a row in which both are true counts once." if w == 2 else ""), key=f"cs23f{rows}{w}") if n else None
ASKD = [("A store saves the date, the time, the products, and the price of each purchase. Names of customers are not saved.", ["On which day of the week are the sales the highest?", "Which products are often bought together?", "How much money is spent in the evening?", "How did the sales of milk change during the year?"], ["How old are the customers who buy milk?", "How many different people came to the store last month?", "Do women spend more than men?"]), ("A bus company saves when and where each ticket is scanned. The number of a ticket changes every day.", ["At what time are the buses full?", "Which stop is used by the most passengers?", "On which route are few tickets scanned?"], ["Why do the passengers travel?", "How many tickets does one passenger use in a month?", "Which passengers have a car?"]), ("A school library saves the title of each borrowed book, the grade of the student, and the dates of the loan and of the return.", ["Which books are borrowed most often?", "How long is a book kept on average?", "Which grade borrows the most books?"], ["Did the students like the books?", "Which student reads the fastest?", "How many books do students buy?"]), ("A weather station saves the temperature, the wind, and the rain every hour.", ["Which month had the most rain?", "At what hour is it usually the warmest?", "Are windy days colder than calm ones?"], ["How many people got a cold?", "Why is the climate changing?", "How many umbrellas were sold?"]), ("A music app saves which song was played, when, and in which country.", ["Which song is played most often in Brazil?", "At what hour do people listen the most?", "Did a song become more popular in spring?"], ["What were the listeners doing?", "How old is the average listener?", "Why did the listeners choose the song?"]), ("A fitness app saves the steps and the sleep of each user for each day, without any other information.", ["Do people who sleep longer also walk more?", "On which day do users walk the most?", "How much do the users sleep on average?"], ["What do the users eat?", "Does walking cause good sleep?", "Which users play football?"])]
@tpl("cs23_ask", 2)
def _(R):
    i = R.randrange(len(ASKD)); s, y, n = ASKD[i]; w = R.randrange(2)
    if w: r = R.choice(n); return mc(f"{s} Which question can **not** be answered with this data alone?", r, R.sample(y, 3), "The data has nothing about this. The other questions need only what is saved.", key=f"cs23a{i}{r[:20]}")
    r = R.choice(y); return mc(f"{s} Which question can be answered with this data alone?", r, n, "This question needs only what is saved. The other questions need information that is not in the data.", key=f"cs23b{i}{r[:20]}")
META = [("a photo", ["the date and the place where it was taken", "the size of the file", "the model of the camera"], "the faces of the people in the picture"), ("a song file", ["the name of the singer", "the length of the recording", "the year of the release"], "the melody itself"), ("an e-mail", ["the time when it was sent", "the addresses of the sender and the receiver", "the size of the message"], "the text of the message"), ("a video", ["the date of the upload", "the length", "the name of the author"], "the moving pictures"), ("a web page", ["the date of the last change", "the name of the author", "the language that is given in its description"], "the text that visitors read"), ("a phone call", ["the time when it began", "how long it lasted", "the two phone numbers"], "the words that were said"), ("a text document", ["the name of the author", "the time of the last change", "the number of its pages"], "the sentences of the text"), ("a book in a library", ["the year of publication", "the number of its shelf", "the name of the publisher"], "the story that it tells")]
@tpl("cs23_meta", 1)
def _(R):
    i = R.randrange(len(META)); s, m, d = META[i]; e = f"Metadata is data about data. It describes {s}, but it is not its content."
    if R.random() < .5: return mc(f"Which of these is **not** metadata of {s}?", up(d), [up(x) for x in m], e, key=f"cs23m{i}n")
    o3 = R.sample([META[j][2] for j in range(len(META)) if j != i], 2); r = R.choice(m); return mc(f"Which of these is metadata of {s}?", up(r), [up(d), *map(up, o3)], e, key=f"cs23m{i}{r[:12]}")
COR = [("On days with more ice cream sales there are more sunburns.", "Hot and sunny weather leads to both", "Ice cream causes sunburns"), ("Children with larger shoes read better.", "Older children have larger feet and read better", "Large shoes improve reading"), ("In cities with more firefighters there are more fires.", "Large cities have more of both", "Firefighters cause fires"), ("Students who own more books have better marks.", "Other things, such as the time spent reading, may explain both", "Buying a book raises the marks at once"), ("When more umbrellas are sold, there are more traffic jams.", "Rain leads to both", "Umbrellas cause traffic jams"), ("Villages with more storks have more babies.", "Larger villages have more roofs for storks and more families", "Storks bring babies"), ("People who wear glasses more often have university degrees.", "Other things, such as a lot of reading, may be connected with both", "Glasses give people a degree"), ("In months with more swimming accidents more cold drinks are sold.", "In summer there is more of both", "Cold drinks cause swimming accidents")]
@tpl("cs23_cor", 2)
def _(R):
    i, j = R.sample(range(len(COR)), 2); s, r, w = COR[i]; k = R.randrange(2)
    if k: return mc(f"A study found: {s[0].lower() + s[1:]} Which conclusion is justified by this alone?", "There is a correlation between the two things", [w, "One of the two things must be the cause of the other", "There is no connection between the two things"], f"A correlation does not prove a cause. A possible explanation: {r[0].lower() + r[1:]}.", key=f"cs23c{i}a")
    return mc(f"A study found: {s[0].lower() + s[1:]} Which explanation is the most reasonable one?", r, [w, "The numbers must be wrong, because such a connection is impossible", COR[j][2]], "Two things can change together because of a third one. A correlation alone does not show what the cause is.", key=f"cs23c{i}b{j % 2}")
DIRT = [("In a survey, the city is written as “Almaty”, “almaty”, “ALMATY”, and “Almaty ”.", "Write all these forms in one way, without changing their meaning", ["Delete all answers from this city", "Count them as four different cities", "Replace the city with a random one"]), ("In a table some people gave their height in centimeters and others in inches.", "Convert all values to the same unit", ["Delete the unit from the heading", "Add all the values as they are", "Keep only the largest numbers"]), ("The dates in a file are written as 03/04/26, 4 March 2026, and 2026-03-04.", "Find out what each form means and write all dates in one format", ["Sort the dates as texts", "Delete the years", "Treat each form as a different event"]), ("In a list of ages one value is 199.", "Check it, and leave it out if it cannot be corrected", ["Change all the other ages to 199", "Accept it, because data cannot be wrong", "Divide all ages by 2"]), ("The same customer appears twice in a list because the form was sent two times.", "Keep one of the two equal entries", ["Keep both and count two customers", "Delete the whole list", "Add a third entry"]), ("Some rows of a survey have no answer to one question.", "Decide how to treat the empty answers, and say so in the report", ["Invent answers for these rows", "Count each empty answer as “yes”", "Pretend that the question did not exist for anybody"])]
@tpl("cs23_clean", 1)
def _(R): i = R.randrange(len(DIRT)); s, r, w = DIRT[i]; return mc(f"{s} What is the best way to clean this data?", r, w, "Cleaning makes the data uniform without changing its meaning.", key=f"cs23d{i}")
@tpl("cs23_join", 2)
def _(R):
    J2 = [("Table A has the number and the age of each student. Table B has the number of each student and the books that the student borrowed.", "the number of the student", "Which books are popular among 15-year-olds?", ["Which books are borrowed most often?", "How old is the average student?", "How many students are there?"]), ("Table A has the code and the price of each product. Table B has the code of each product and the number of pieces sold.", "the code of the product", "How much money did each product bring?", ["Which product was sold most often?", "What is the highest price?", "How many products cost less than 5 dollars?"]), ("Table A has the name of each city and its population. Table B has the name of each city and the number of its hospitals.", "the name of the city", "In which city does one hospital serve the most people?", ["Which city has the most hospitals?", "What is the population of the largest city?", "How many cities have no hospital?"]), ("Table A has the code of each flight and its airline. Table B has the code of each flight and its delay.", "the code of the flight", "Which airline has the longest delays?", ["How many flights does each airline have?", "What was the longest delay?", "How many flights were on time?"])]; i = R.randrange(4); s, k, r, w = J2[i]
    if R.random() < .5: return mc(f"{s} For which question are **both** tables needed?", r, w, f"The rows of the two tables are connected by {k}. Each of the other questions can be answered with one table.", key=f"cs23j{i}a")
    o3 = [J2[j][1] for j in range(4) if j != i]; return mc(f"{s} What makes it possible to combine the two tables?", up(k), [up(x) for x in o3], "Both tables contain this column, so each row of one table can be matched with the rows of the other.", key=f"cs23j{i}b")
@tpl("cs23_read", 2)
def _(R):
    n = R.sample(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], 4); n = [d for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"] if d in n]; th = R.choice(["visitors of a museum", "cups of tea sold in a cafe", "messages sent in a class chat", "bicycles rented in a park", "books borrowed from a library"]); v = R.sample(range(12, 95), 4); top = max(v) - min(v); q = R.randrange(3); head = f"The graph shows the number of {th} on four days."; g = {"x": [0, 1], "y": [0, round(max(v) * 1.15)], "b": [[a[:3], b] for a, b in zip(n, v)]}; k = f"cs23r{v}{q}"
    if q == 0: return an(R, head + " What is the difference between the highest and the lowest number?", top, [max(v), min(v), sorted(v)[2] - min(v), max(v) - sorted(v)[1], top + 1], f"${max(v)} - {min(v)} = {top}$.", g=g, key=k)
    if q == 1: return an(R, head + f" How many were there on {n[0]} and {n[1]} together?", v[0] + v[1], [v[0] + v[2], v[1] + v[2], sum(v), abs(v[0] - v[1]) or 1], f"${v[0]} + {v[1]} = {v[0] + v[1]}$.", g=g, key=k)
    i = v.index(max(v)); return mc(head + " Which conclusion follows from the graph?", f"There were more on {n[i]} than on any of the other three days", [f"There were more on {n[v.index(min(v))]} than on any of the other three days", f"On {n[i]} the number will also be the highest next week", f"The weather was the reason for the high number on {n[i]}"], "The graph shows only what was counted. It says nothing about the reasons and about other weeks.", g=g, key=k)
deck1("cs23_deck", 1, """
What is information in the sense of data science? | The facts and patterns that are found in data | Any sequence of bits without a meaning ;; The cable that carries data ;; Only numbers with many digits | Data must be processed before it tells something.
What is metadata? | Data about data | Data without mistakes ;; Secret data ;; Data on paper | For example, the date and the size of a file.
The metadata of a photo is deleted. What happens to the picture itself? | It does not change | It disappears ;; It becomes black and white ;; It becomes larger | Changes in metadata do not change the main data.
What is the purpose of cleaning data? | To make it uniform and correct without changing its meaning | To delete all of it ;; To make it secret ;; To get the result that one wanted | For example, “NY” and “New York” are written in one way.
What does a correlation between two things show? | That they change together | That one of them causes the other ;; That both are wrong ;; That they have the same unit | More research is needed to find a cause.
A survey about reading was made only in a bookstore. What is the problem? | The people in a bookstore probably read more than others, so the data is biased | Bookstores have no computers ;; The survey is too cheap ;; There is no problem | More answers from the same place would not remove this bias.
Would it help to collect ten times as many answers in the same biased way? | No, the bias stays | Yes, a large amount of data has no bias ;; Yes, because the average becomes larger ;; No, because more data is always worse | Bias comes from the way in which the data is collected.
Why are large sets of data often processed on many computers at once? | One computer would need too much time or memory | One computer makes more mistakes ;; It is required by law ;; The data must be printed on each of them | The ability to grow with the amount of data is called scalability.
What is the use of a graph when one works with a large table? | Patterns and unusual values can be seen at once | The data becomes more exact ;; It deletes wrong values ;; It shows the reason for each value | Visualization is a way to find and to show information.
What does a filter do with a set of data? | It leaves only the rows that fit a condition | It adds missing rows ;; It changes all numbers to zero ;; It translates the data | The original data stays as it is.
A company combines the data about the weather with the data about its sales. Why? | To find patterns that cannot be seen in only one of the two sources | To make both files smaller ;; To hide the sales ;; Because the weather data is wrong | Combining sources often gives new information.
A single source of data has only the answers of 12 people. What is the best conclusion? | More data is needed before general statements can be made | The result is true for the whole world ;; The data must be made up ;; 12 is enough, because it is an even number | A small set of data is often not enough for a conclusion.
What can metadata be used for? | To find, sort, and organize large numbers of files | To change the content of a picture ;; To write programs without mistakes ;; To charge a battery | For example, photos can be sorted by date.
In which case is the data incomplete? | Some of the students did not answer the question about their age | All answers are in one language ;; The table has a heading ;; The values are sorted | Missing values must be taken into account.
Which step turns data into information? | Finding that the sales of soup grow when it gets colder | Copying a file to another disk ;; Changing the name of a file ;; Turning off the computer | A pattern was found in the data.
Which question is about a trend? | How did the number of users change from year to year? | What is the name of the first user? ;; In which folder is the file? ;; Who wrote the program? | A trend is a change over time.
""")
terms1("cs23_term", 1, """
metadata = data that describes other data
correlation = a connection in which two values tend to change together
data cleaning = making data uniform and removing wrong or repeated entries
filtering = choosing only the data that fits a condition
visualization = showing data as a graph or a picture
scalability = the ability of a system to work with more and more data
data bias = a systematic mistake that comes from the way in which data is collected
trend = a general direction in which values change over time
""")
both("cs23", 1, 2, "information from data", """
+ Metadata describes other data
+ Deleting metadata does not change the main data
+ A correlation does not prove that one thing causes another
+ Collecting more data in the same biased way does not remove the bias
+ Data from different sources can be combined to find new patterns
+ Users can type the same thing in different ways, so data often needs cleaning
+ Large sets of data may need parallel systems for their processing
+ A graph can help to see patterns in data
+ A filter leaves only the data that fits a condition
+ A small set of data may be not enough for a general conclusion
+ Programs help to process data and to find trends in it
- A strong correlation always shows a cause
- Metadata is the main content of a file
- Cleaning data means changing the results to the wanted ones
- A very large set of data can never be biased
- Data from two sources must never be combined
- A table with missing values must always be thrown away
- A filter changes the values in the original data
- Every question about people can be answered from the data of a store
- Only numbers can be data
- A graph makes wrong data right
- Information can be found in data only without computers
""")

# ================= 4.1 the internet =================
deck1("cs41_deck", 1, """
What is the internet? | A network of connected networks that use open, standard protocols | One very large computer ;; A program for reading pages ;; A company that owns all websites | Any device that follows the protocols can join it.
What is the World Wide Web? | A system of linked pages, programs, and files that is used through the internet | Another name for the internet ;; The cable between two countries ;; A kind of a browser | The web uses the internet, but the internet also carries mail, calls, and much more.
What is a protocol? | An agreed set of rules for the exchange of data | A list of all computers ;; A program with a mistake ;; The speed of a cable | Devices from different makers can work together because they follow the same rules.
Which protocol do browsers and web servers use to exchange web pages? | HTTP | IP ;; UDP ;; DNS | HTTPS is its protected version.
What does the IP protocol describe? | How devices are addressed and how packets travel to an address | How a page looks ;; How passwords are chosen ;; How a picture is compressed | Each device on the internet has an IP address.
What does TCP add to IP? | It checks that all packets arrive and puts them in the right order | It makes the cable faster ;; It gives names to websites ;; It encrypts every message | Lost packets are sent again.
When is UDP often used instead of TCP? | In live video or games, where speed is more important than each single packet | In the transfer of a program file ;; In a bank payment ;; In an e-mail with a contract | UDP does not check whether the packets arrive.
What is the task of the Domain Name System (DNS)? | To find the IP address that belongs to a name such as example.org | To check the spelling of texts ;; To store all web pages ;; To count visitors | People remember names, and computers need numbers.
What happens to a long message before it is sent over the internet? | It is divided into packets | It is printed ;; It is translated into English ;; It is sent to all devices | Each packet contains a part of the data and the information that is needed to deliver it.
Two packets of the same message are sent. Do they always travel the same way? | No, each of them can take a different path | Yes, the path is fixed before the message is sent ;; Yes, packets of one message are tied together ;; No, because only one of them is sent | Routers decide step by step where to send a packet.
Packets arrive in a different order from the one in which they were sent. What does the receiver do? | It puts them together with the help of their numbers | It throws all of them away ;; It reads them in the order of arrival ;; It stops the connection for ever | The metadata of a packet tells its place in the message.
What is a router? | A device that passes packets on toward their destination | A program that shows web pages ;; A list of passwords ;; A kind of a virus | It chooses the next step for each packet.
Why were new, longer addresses (IPv6) introduced? | There were not enough IPv4 addresses for all devices | The old addresses were too hard to remember ;; The old addresses were too long ;; To make web pages more colorful | IPv4 has 32 bits, and IPv6 has 128 bits.
What does the bandwidth of a connection mean? | The greatest amount of data that can be sent in a given time | The length of the cable ;; The number of users in a city ;; The time that one bit needs to arrive | It is measured in bits per second.
Why can a new kind of device be connected to the internet without changing the whole network? | The protocols are open and used by everyone | Each new device brings its own internet ;; The internet is switched off for a moment ;; All old devices are replaced | Open standards helped the internet to grow.
What does the letter S in HTTPS mean for the user? | The data between the browser and the website is encrypted | The website tells only the truth ;; The page is loaded from a school ;; The page has no mistakes | It protects the exchange of data, but it says nothing about the honesty of the owner.
Who decides which path a packet takes? | The routers on the way, one step at a time | The author of the web page ;; The user, who chooses each router ;; The browser, before the packet is sent | This is called dynamic routing.
A browser shows a page with text and three pictures. What is the most likely way in which it was loaded? | The browser sent several requests, and each answer came in packets | The whole page came as one single signal ;; The page was already printed in the browser ;; The pictures came by mail | The parts of a page are usually requested one by one.
""")
terms1("cs41_term", 1, """
protocol = an agreed set of rules for the exchange of data
packet = a small part of a message together with the information about its delivery
router = a device that sends packets on toward their destination
IP address = a number that identifies a device on the internet
DNS = the system that turns names of websites into IP addresses
bandwidth = the largest amount of data that a connection can carry in a second
HTTP = the protocol by which browsers and web servers exchange pages
TCP = the protocol that makes sure that all packets arrive and are put in order
UDP = the protocol that sends packets quickly without checking their arrival
World Wide Web = the system of linked pages that is used through the internet
routing = finding a path from the sender to the receiver
path = a sequence of directly connected devices between the sender and the receiver
""")
sets1("cs41_set", 1, """
computing device : a laptop ; a phone ; a server ; a router ; a smart sensor ; a tablet
protocol : HTTP ; TCP ; UDP ; IP
""", "Which of these is a {}?", "Which of these is **not** a {}?", "What is this: {}?")
@tpl("cs41_band", 1)
def _(R):
    b = R.choice([2, 4, 5, 8, 10, 20, 25, 50, 100]); t = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30]); m = b * t; k = R.randrange(3); th = R.choice(["A film", "A game", "A photo album", "A program", "A video lesson"])
    if k == 0: return an(R, f"{th} has {m} megabits. The bandwidth of a connection is {b} megabits per second. How many seconds does the transfer take at least?", t, [m * b, 2 * t, m - b, t + b], f"${m} : {b} = {t}$ seconds.", key=f"cs41b{b}{t}{th}")
    if k == 1: return an(R, f"A connection has a bandwidth of {b} megabits per second. How many megabits can be sent in {t} seconds at most?", m, [b + t, m * 2, m // 2, b * (t + 1)], f"${b} \\cdot {t} = {m}$ megabits.", key=f"cs41c{b}{t}")
    return an(R, f"A file of {m} **megabytes** is sent over a connection with {8 * b} **megabits** per second. How many seconds does it take at least? (1 byte = 8 bits)", t, [Fr(m, 8 * b), 8 * t, 2 * t, m], f"${m} \\cdot 8 = {8 * m}$ megabits, and ${8 * m} : {8 * b} = {t}$ seconds.", key=f"cs41d{b}{t}")
@tpl("cs41_pack", 2)
def _(R):
    p = R.choice([4, 5, 8, 10, 20, 25, 50, 64, 100, 200, 500, 1000]); n = R.randint(3, 24); ex_ = R.choice([0, R.randint(1, p - 1)]); m = p * n - ex_; return an(R, f"A message of {m} bytes is divided into packets. Each packet carries at most {p} bytes of the message. How many packets are needed at least?", n, [n - 1, n + 1, p, 2 * n], f"{n - 1} packets carry at most {p * (n - 1)} bytes, which is not enough. {n} packets carry up to {p * n} bytes.", key=f"cs41p{m}{p}")
@tpl("cs41_mix", 2)
def _(R):
    w = R.choice("PLANET SILVER ORANGE BRIDGE GARDEN ROCKET WINTER CASTLE ISLAND FOREST MARKET PENCIL DRAGON PYTHON THREAD".split()); n = 3; parts = [(i + 1, w[2 * i:2 * i + 2]) for i in range(n)]; q = R.sample(parts, n)
    if q == parts: return None
    j = lambda t: "".join(x for _, x in t); ws = [j(q), j(q[::-1]), j(parts[::-1]), j([parts[0], parts[2], parts[1]]), j([parts[1], parts[0], parts[2]])]; ws = [x for x in dict.fromkeys(ws) if x != w]
    return mc("A word was sent in three packets. They arrived from top to bottom in this order.\n\n" + table(["packet number", "content"], [[a, f"`{b}`"] for a, b in q]) + "\n\nWhich word does the receiver get after putting the packets together?", o(w), [o(x) for x in ws[:3]], "The packets can arrive in any order. Their numbers tell how to put them together.", key=f"cs41m{w}{[a for a, _ in q]}") if len(ws) > 2 else None
@tpl("cs41_addr", 2)
def _(R):
    a = R.choice([4, 6, 8, 10, 12, 16]); d = R.choice([1, 2, 3, 4]); k = R.randrange(2)
    if k: return whole(R, f"A small network uses addresses with {a} bits. How many devices can have different addresses?", 2 ** a, [2 * a, 2 ** (a - 1), a * a if a * a != 2 ** a else a + 2, 10 * a], f"$2^{{{a}}} = {2 ** a}$ different addresses are possible.", key=f"cs41a{a}")
    return an(R, f"The length of the addresses in a network grows from {a} to {a + d} bits. How many times as many addresses are there now?", 2 ** d, [d, 2 * d, 2 ** (d + 1), d + 3], f"Each new bit doubles the number of addresses: $2^{{{d}}} = {2 ** d}$.", key=f"cs41e{a}{d}")
both("cs41", 1, 2, "the internet", """
+ The internet is a network of networks
+ The World Wide Web is only one of the services that use the internet
+ Packets of one message can travel along different paths
+ Packets can arrive in an order that differs from the order of sending
+ A packet contains a part of the data and metadata about its delivery
+ Open protocols allow devices from different makers to communicate
+ DNS finds the IP address that belongs to a name
+ HTTP is used for the exchange of web pages
+ Bandwidth is measured in bits per second
+ Anyone with a suitable device can join the internet by following its protocols
+ Lost packets can be sent again
- The internet and the World Wide Web are the same thing
- A message is always sent in one piece
- All packets of a message must use the same path
- Each website has its own separate internet
- The path of each packet is fixed before the packet leaves
- A protocol is a device that connects two cables
- HTTPS guarantees that the owner of a website is honest
- Only one company decides which devices may join the internet
- Packets always arrive in the order in which they were sent
- UDP checks the arrival of each packet and sends lost ones again
- An IP address is the same as the title of a web page
""")

# ================= 4.2 fault tolerance =================
LAY = [([(0, 1), (1, 0), (1, 2), (2, 1), (3, 0), (3, 2), (4, 1)], [(0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (2, 5), (3, 4), (3, 5), (4, 6), (5, 6), (1, 2), (4, 5), (0, 3), (3, 6)], [((1, 2), (0, 3)), ((4, 5), (3, 6))]), ([(0, 1), (1, 0), (1, 2), (2.6, 0), (2.6, 2), (3.6, 1)], [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4), (1, 4), (2, 3), (3, 5), (4, 5)], [((1, 4), (2, 3))]), ([(0, 0), (1.5, 0), (3, 0), (0, 2), (1.5, 2), (3, 2)], [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5), (0, 4), (1, 3), (1, 5), (2, 4)], [((0, 4), (1, 3)), ((1, 5), (2, 4))])]
class Net:
    """A random connected network of devices, drawn without crossing lines."""
    def __init__(s, R, lo=7, hi=10):
        P, E, no = R.choice(LAY); s.n = len(P); s.P = P; k = R.randint(min(lo, len(E)), min(hi, len(E))); s.e = []
        for _ in range(60):
            e = sorted(R.sample(E, k))
            if not any(a in e and b in e for a, b in no) and all(any(i in x for x in e) for i in range(s.n)) and s.near(e, 0) == set(range(s.n)): s.e = e; break
        s.N = R.sample("ABCDEFGH"[:s.n], s.n) if R.random() < .5 else list("ABCDEFGH"[:s.n])
    def near(s, e, a, off=()):
        seen, q = {a}, [a]
        while q:
            x = q.pop()
            for i, j in e:
                for u, v in ((i, j), (j, i)):
                    if u == x and v not in seen and v not in off: seen.add(v); q.append(v)
        return seen
    def nb(s, a): return sorted({j if i == a else i for i, j in s.e if a in (i, j)})
    def paths(s, a, b, seen=()):
        if a == b: return [[a]]
        return [[a, *p] for x in s.nb(a) if x not in seen for p in s.paths(x, b, (*seen, a))]
    def cut(s, a, b):
        for k in range(1, 5):
            c = [x for x in itertools.combinations(s.e, k) if b not in s.near([e for e in s.e if e not in x], a)]
            if c: return k, c
    def g(s): return {"n": [[x, y, t] for (x, y), t in zip(s.P, s.N)], "e": [list(x) for x in s.e]}
    def nm(s, p): return "-".join(s.N[i] for i in p)
    def key(s): return f"{s.N}{s.e}{s.P[1]}"
NET = "The diagram shows the devices of a network and the direct connections between them. Devices that are not connected directly can communicate through other devices."
@tpl("cs42_cut", 2)
@again
def _(R):
    N = Net(R)
    if not N.e: return None
    a, b = R.sample(range(N.n), 2)
    if (min(a, b), max(a, b)) in N.e: return None
    k, c = N.cut(a, b)
    if k < 2 and R.random() < .6: return None
    return an(R, f"{NET}\n\nWhat is the smallest number of connections that must be broken so that {N.N[a]} and {N.N[b]} can no longer communicate?", k, [k + 1, k - 1 if k > 1 else None, k + 2, len(N.nb(a)) + 2], "For example, it is enough to break " + " and ".join(f"{N.N[i]}–{N.N[j]}" for i, j in c[0]) + f". With {'no broken connection' if k == 1 else f'only {k - 1} broken connection' + ('s' if k > 2 else '')} there is always a path left.", key=f"cs42c{N.key()}{a}{b}", g=N.g())
@tpl("cs42_short", 1)
@again
def _(R):
    N = Net(R)
    if not N.e: return None
    a, b = R.sample(range(N.n), 2); P = sorted(N.paths(a, b), key=len); k = len(P[0]) - 1
    if k < 2: return None
    return an(R, f"{NET}\n\nA message goes from {N.N[a]} to {N.N[b]}. What is the smallest number of connections on its way?", k, [k + 1, k - 1, k + 2, len(N.e)], f"One of the shortest paths is {N.nm(P[0])}. It has {k} connections.", key=f"cs42s{N.key()}{a}{b}", g=N.g())
@tpl("cs42_path", 1)
@again
def _(R):
    N = Net(R)
    if not N.e: return None
    a, b = R.sample(range(N.n), 2); P = N.paths(a, b)
    if len(P) < 3: return None
    bad_ = [[a, *q, b] for k in (1, 2, 3) for q in itertools.permutations([x for x in range(N.n) if x not in (a, b)], k)]; bad_ = [q for q in bad_ if q not in P and sum(tuple(sorted(x)) not in N.e for x in zip(q, q[1:])) == 1]
    if R.random() < .5: return mc(f"{NET}\n\nWhich of these is a possible path from {N.N[a]} to {N.N[b]}?", N.nm(R.choice(P)), [N.nm(x) for x in R.sample(bad_, 3)], "On a possible path each two neighbors are connected directly. In each of the other three choices one connection is missing in the diagram.", key=f"cs42p{N.key()}{a}{b}", g=N.g()) if len(bad_) > 2 else None
    return mc(f"{NET}\n\nWhich of these is **not** a possible path from {N.N[a]} to {N.N[b]}?", N.nm(R.choice(bad_)), [N.nm(x) for x in R.sample(P, 3)], "On a possible path each two neighbors are connected directly. In this choice one of the connections does not exist.", key=f"cs42q{N.key()}{a}{b}", g=N.g()) if bad_ else None
@tpl("cs42_fail", 2)
@again
def _(R):
    N = Net(R, 6, 9)
    if not N.e: return None
    x = R.randrange(N.n); rest = [i for i in range(N.n) if i != x]; prs = list(itertools.combinations(rest, 2)); lost = [(a, b) for a, b in prs if b not in N.near(N.e, a, (x,))]; ok = [p for p in prs if p not in lost]; f = lambda p: f"{N.N[p[0]]} and {N.N[p[1]]}"
    if not lost or len(ok) < 3: return None
    return mc(f"{NET}\n\nThe device {N.N[x]} fails. Which two devices can no longer communicate?", f(R.choice(lost)), [f(p) for p in R.sample(ok, 3)], f"All paths between these two devices go through {N.N[x]}. For the other pairs there is a path around it.", key=f"cs42f{N.key()}{x}", g=N.g())
@tpl("cs42_weak", 2)
@again
def _(R):
    N = Net(R, 6, 9)
    if not N.e: return None
    weak = [x for x in range(N.n) if len(N.near(N.e, (x + 1) % N.n, (x,))) < N.n - 1]; good = [x for x in range(N.n) if x not in weak]
    if not weak or len(good) < 3: return None
    x = R.choice(weak); return mc(f"{NET}\n\nThe failure of which device cuts the other devices into parts that cannot communicate with each other?", N.N[x], [N.N[y] for y in R.sample(good, 3)], f"Without {N.N[x]} there is no path between some of the other devices. If one of the other three fails, all the remaining devices can still communicate.", key=f"cs42w{N.key()}{x}", g=N.g())
@tpl("cs42_add", 3)
@again
def _(R):
    N = Net(R, 6, 8)
    if not N.e: return None
    a, b = R.sample(range(N.n), 2)
    if N.cut(a, b)[0] != 1: return None
    br = {c[0] for c in N.cut(a, b)[1]}; al = [p for p in itertools.combinations(range(N.n), 2) if p not in N.e]; good, bad_ = [], []
    for p in al: e = N.e + [p]; (bad_ if any(b not in N.near([x for x in e if x != y], a) for y in e) else good).append(p)
    if not good or len(bad_) < 3: return None
    f = lambda p: f"{N.N[p[0]]}–{N.N[p[1]]}"; r = R.choice(good); return mc(f"{NET}\n\nNow one broken connection can be enough to separate {N.N[a]} from {N.N[b]}. Which new connection would make the network fault-tolerant for these two devices, so that they can communicate when any one connection is broken?", f(r), [f(p) for p in R.sample(bad_, 3)], f"Without a new line, the connection {f(sorted(br)[0])} is on every path between the two devices. After adding {f(r)} there are two paths from {N.N[a]} to {N.N[b]} without a common connection.", key=f"cs42a{N.key()}{a}{b}", g=N.g())
@tpl("cs42_count", 2)
@again
def _(R):
    N = Net(R, 6, 8)
    if not N.e: return None
    a, b = R.sample(range(N.n), 2); P = sorted(N.paths(a, b), key=len)
    if not 2 <= len(P) <= 5: return None
    return an(R, f"{NET}\n\nHow many different paths lead from {N.N[a]} to {N.N[b]} if no device is visited twice?", len(P), [len(P) + 1, len(P) - 1, len(P) + 2, len(N.nb(b)) + 4], "The paths are: " + ", ".join(N.nm(p) for p in P) + ".", key=f"cs42n{N.key()}{a}{b}", g=N.g())
deck1("cs42_deck", 1, """
What does it mean that a system is fault-tolerant? | It goes on working even if some of its parts fail | It never has any faults ;; It reports faults to the police ;; It stops at once when a part fails | The failure of one part does not stop the whole system.
What is redundancy in a network? | There are extra devices and connections, so there is more than one path | Every message is deleted after it is read ;; All devices have the same name ;; The network is as small as possible | Redundancy is the usual way to get fault tolerance.
What is the disadvantage of redundancy? | It needs more devices and cables, and so it costs more | The network fails more often ;; Messages become longer ;; Only two devices can be connected | Reliability has its price.
One cable between two cities is cut, but the internet in both cities still works. What is the best explanation? | The packets take another path | The packets wait in the cable ;; The internet does not need cables in cities ;; All data was stored before | There are many paths between most places on the internet.
In a network all devices are connected only to one central device. What is the weak point? | If the central device fails, none of the others can communicate | There are too many paths ;; The network has no connections ;; Nothing, this network cannot fail | There is only one path between each two devices.
Each device of a network is directly connected to every other device. What can be said about it? | It is very fault-tolerant, but it needs many connections | It has no connections ;; It fails if one cable is cut ;; It is the cheapest network | Six devices already need 15 connections.
Why was fault tolerance important for the growth of the internet? | Single failures do not stop the whole network, although devices fail every day | Without it, pages would have no pictures ;; It makes all programs free ;; It gives each user a name | Large systems always have some broken parts.
A hospital has two connections to the internet from two companies. Why? | If one of them fails, the other one is still there | The law forbids one connection ;; Two connections are cheaper than one ;; Each doctor needs a separate company | This is an example of redundancy.
Which of these is an example of redundancy outside networks? | A spare wheel in a car | A fast engine ;; A red traffic light ;; A short road | It is not needed until something fails.
A message must go through exactly one cable, and there is no other way. What happens if the cable is cut? | The two sides cannot communicate until it is repaired | The packets find another path ;; The message arrives twice ;; The message arrives faster | Without redundancy there is no fault tolerance.
How does dynamic routing help in the case of a failure? | The routers send the packets along a path that still works | It repairs broken cables ;; It stops all packets ;; It prints the messages | The path is not fixed in advance.
""")
@tpl("cs42_full", 2)
def _(R):
    n = R.randint(4, 12); k = R.randrange(3); v = n * (n - 1) // 2
    if k == 0: return an(R, f"In a network each of {n} devices is directly connected to each of the others. How many connections are there?", v, [n * (n - 1), n, n - 1, v + n], f"Each of the {n} devices has {n - 1} connections, and each connection is counted twice: $\\frac{{{n} \\cdot {n - 1}}}{{2}} = {v}$.", key=f"cs42u{n}a")
    if k == 1: return an(R, f"In a network each of {n} devices is directly connected to each of the others. How many connections must be broken at least to separate one chosen device from all the others?", n - 1, [1, n, 2, v], f"Every one of its {n - 1} connections must be broken.", key=f"cs42u{n}b")
    return an(R, f"{n} devices form a ring: each of them is connected to exactly two neighbors. What is the smallest number of connections whose failure can separate the ring into two parts?", 2, [1, 3, n, n - 1], "After one failure the ring becomes a line, and everyone can still communicate. The second failure cuts this line into two parts.", key=f"cs42u{n}c")
both("cs42", 1, 2, "fault tolerance", """
+ In a fault-tolerant system the failure of one part does not stop the whole system
+ Redundancy means that there are extra parts for the case of a failure
+ More paths between two devices usually make a network more reliable
+ Redundancy usually makes a system more expensive
+ The internet was designed so that it goes on working when some connections fail
+ If there is only one path between two devices, one broken connection can separate them
+ A network can be fault-tolerant for some pairs of devices and not for others
+ Packets can go around a device that has failed
+ Two paths without a common connection protect against the failure of any one connection
+ A ring of devices still works if one of its connections is broken
+ If all devices are connected through one central device, its failure stops the communication
- A fault-tolerant system has parts that never fail
- Redundancy is a mistake in the design that should always be removed
- A network with only one path between its devices is the most reliable one
- If one router on the internet fails, the whole internet stops
- More connections always make a network less reliable
- Redundancy makes a network cheaper
- A message can be delivered even if all paths to the receiver are broken
- A broken cable repairs itself if the network is fault-tolerant
- Fault tolerance means that the users make no mistakes
- In a fault-tolerant network each device has exactly one connection
- Packets must wait until the broken connection is repaired, even if there is another path
""")

# ================= 4.3 parallel computing =================
def best(ts, k=2):
    """The smallest possible time for independent tasks on k processors."""
    return min(max(sum(t for t, c in zip(ts, a) if c == j) for j in range(k)) for a in itertools.product(range(k), repeat=len(ts)))
LET = "ABCDEFG"
def tasks(ts): return table(["task", *LET[:len(ts)]], [["seconds", *ts]])
@tpl("cs43_best", 2)
@again
def _(R):
    n = R.choice([3, 4, 5]); ts = [R.choice([5, 10, 15, 20, 25, 30, 40, 50, 60]) for _ in range(n)]; v = best(ts); s = sum(ts)
    if v == s: return None
    return an(R, f"A program consists of independent tasks.\n\n{tasks(ts)}\n\nTwo processors of the same kind work in parallel, and each processor runs one task at a time. What is the smallest time, in seconds, in which all tasks can be finished?", v, [s, n_ and (Fr(s, 2) if Fr(s, 2) != v else v + 5), max(ts) if max(ts) != v else v + 10, v + 5, s - v if s - v != v else v - 5], f"The tasks are divided so that both processors finish as early as possible. The best division gives {v} seconds for one processor and {s - v} seconds for the other." + (f" An equal division into {n_(Fr(s, 2))} and {n_(Fr(s, 2))} seconds is impossible." if 2 * v != s else ""), key=f"cs43t{ts}")
@tpl("cs43_seq", 1)
def _(R):
    n = R.choice([3, 4, 5]); ts = [R.randint(3, 60) for _ in range(n)]; s = sum(ts); k = R.randrange(2)
    if k == 0: return an(R, f"A program runs these tasks one after another on one processor.\n\n{tasks(ts)}\n\nHow many seconds does the sequential solution take?", s, [max(ts), best(ts), s - min(ts), s + 10], f"The times are added: ${' + '.join(map(str, ts))} = {s}$.", key=f"cs43s{ts}")
    return an(R, f"A program consists of independent tasks.\n\n{tasks(ts)}\n\nThere are {n} processors, one for each task. How many seconds does the parallel solution take?", max(ts), [s, min(ts), sorted(ts)[-2] if sorted(ts)[-2] != max(ts) else max(ts) + 1, n_ and max(ts) + min(ts)], f"All tasks start at the same time, and the result is ready when the longest one is finished: {max(ts)} seconds.", key=f"cs43m{ts}")
@tpl("cs43_up", 1)
def _(R):
    p = R.choice([2, 3, 4, 5, 6, 8, 10, 20, 30]); u = R.choice([Fr(3, 2), Fr(2), Fr(5, 2), Fr(3), Fr(4), Fr(5), Fr(6), Fr(8)]); s = p * u * R.choice([1, 2, 5]); t = s / u
    if s != int(s) or t != int(t) or s > 400: return None
    return an(R, f"A sequential solution takes {int(s)} minutes, and a parallel solution of the same problem takes {int(t)} minutes. What is the speedup of the parallel solution?", u, [s - t, Fr(t, s) if Fr(t, s).denominator in (1, 2, 4, 5, 8, 10, 20) else u + 1, u + 1, u * 2], f"The speedup is the sequential time divided by the parallel time: $\\frac{{{int(s)}}}{{{int(t)}}} = {n_(u)}$.", key=f"cs43u{s}{t}")
@tpl("cs43_part", 3)
def _(R):
    a, k = R.choice([5, 10, 15, 20, 30]), R.choice([2, 3, 4, 5, 10]); b = k * R.choice([5, 6, 8, 10, 12, 20]); v = a + b // k; w = R.randrange(3)
    if w == 0: return an(R, f"A program has a part of {a} seconds that must be run sequentially, and a part of {b} seconds that can be divided equally among processors. How many seconds does it take with {k} processors?", v, [a + b, Fr(a + b, k), b // k, v + a], f"The first part still takes {a} seconds, and the second one takes ${b} : {k} = {b // k}$ seconds. Together: ${a} + {b // k} = {v}$.", key=f"cs43p{a}{b}{k}")
    if w == 1: return an(R, f"A program has a part of {a} seconds that must be run sequentially, and a part of {b} seconds that can be divided among any number of processors. Which time, in seconds, can the program never beat, no matter how many processors there are?", a, [b, a + b, 0, Fr(a, 2)], f"More processors shorten only the second part. The sequential part always takes {a} seconds.", key=f"cs43q{a}{b}")
    sp = Fr(a + b, v); return an(R, f"A program takes {a + b} seconds on one processor. A part of {a} seconds must be sequential, and the rest is divided equally among {k} processors. What is the speedup?", sp, [k, Fr(a + b, b // k), Fr(v, a + b), sp + 1], f"The parallel solution takes ${a} + {b // k} = {v}$ seconds. The speedup is $\\frac{{{a + b}}}{{{v}}} = {n_(sp)}$.", key=f"cs43r{a}{b}{k}") if sp.denominator in (1, 2, 4, 5, 8, 10, 20) else None
@tpl("cs43_dep", 3)
def _(R):
    a, b, c = (R.choice([10, 20, 30, 40, 50]) for _ in range(3)); w = R.randrange(3)
    s, v, e = [("Task C can begin only when both A and B are finished. A and B do not depend on each other.", max(a, b) + c, f"A and B run at the same time: {max(a, b)} seconds. Then C takes {c} seconds."), ("Task B and task C can begin only when A is finished. B and C do not depend on each other.", a + max(b, c), f"A takes {a} seconds. Then B and C run at the same time: {max(b, c)} seconds."), ("Task B can begin only when A is finished. C does not depend on the other tasks.", max(a + b, c), f"One processor runs A and then B: {a + b} seconds. The other one runs C: {c} seconds. The longer time counts.")][w]
    return an(R, f"A program has three tasks.\n\n{tasks([a, b, c])}\n\n{s} What is the smallest time, in seconds, with two processors?", v, [a + b + c, best([a, b, c]), max(a, b, c), v + 10, v - 10], e, key=f"cs43d{w}{a}{b}{c}")
@tpl("cs43_batch", 2)
def _(R):
    p = R.choice([2, 3, 4, 5, 6, 8]); t = R.choice([2, 3, 4, 5, 10, 15, 20]); n = R.randint(p + 1, 5 * p); v = -(-n // p) * t; th = R.choice(["photos", "videos", "songs", "files", "reports"]); return an(R, f"A program must process {n} {th}. Each of them takes {t} seconds on one processor and cannot be divided. How many seconds do {p} processors need at least?", v, [n * t, Fr(n * t, p), v + t, v - t, n * p], f"Each round takes {t} seconds, and {p} {th} are processed in it. {n} {th} need {-(-n // p)} rounds.", key=f"cs43b{p}{t}{n}{th}")
deck1("cs43_deck", 1, """
What is sequential computing? | The operations run one after another, in order | Many processors work at the same time ;; Several computers share a task over a network ;; The operations run in a random order | This is the simplest model.
What is parallel computing? | A program is divided into parts, some of which run at the same time | One processor runs the same program twice ;; A program is written by two people ;; A program runs without any processor | The parts that depend on each other still have to wait.
What is distributed computing? | Several devices connected by a network work on one problem | One computer solves many problems ;; A program is sold in many countries ;; A program is printed in parts | It can solve problems that are too large for a single computer.
How is the time of a parallel solution determined? | By the sequential part and the longest of the parallel parts | By the shortest of the parallel parts ;; By the sum of all parts ;; By the number of comments | The result is ready only when the last part is finished.
Why does adding more and more processors help less and less? | The sequential part of the program does not become shorter | Processors become tired ;; The data becomes larger ;; Each new processor is slower than the one before | The speedup has a limit.
Which task is easy to divide among many processors? | Changing the brightness of each of a million photos | Following a recipe in which each step needs the result of the one before ;; Reading one long sentence aloud ;; Waiting for the answer of a user | The photos do not depend on each other.
Which task is hard to speed up with more processors? | A computation in which each step needs the result of the previous one | Counting the words in each of 1,000 books ;; Making small copies of 500 pictures ;; Checking 10,000 passwords | There are no independent parts.
What is the speedup of a parallel solution? | The sequential time divided by the parallel time | The parallel time divided by the sequential time ;; The sum of both times ;; The number of processors | A speedup of 3 means that the work is finished three times as fast.
A scientist sends small parts of a large problem to the computers of thousands of volunteers. What is this? | Distributed computing | Sequential computing ;; Lossy compression ;; A binary search | The computers work on one problem and are connected by the internet.
Why are large simulations run on parallel systems? | They need so many operations that one processor would take too long | Simulations cannot run on one processor ;; Parallel systems make no mistakes ;; The results are kept secret in this way | Parallel systems scale better.
Two tasks are independent of each other. What does this mean for a parallel solution? | They can run at the same time | They must run one after another ;; They have the same length ;; One of them can be left out | Only tasks that need each other's results must wait.
A program runs on 4 processors, but it is only twice as fast as before. What is a possible reason? | A part of the program has to run sequentially | Four processors are always twice as fast as one ;; The program has comments ;; Two of the processors belong to another company | The speedup is usually smaller than the number of processors.
""")
sets1("cs43_set", 1, """
sequential computing : one cook prepares soup step by step ; one cashier serves the line of customers one by one ; a program adds the numbers of a list one after another on one processor
parallel computing : several cashiers serve customers at the same time ; four processors of one computer each change a quarter of a picture at the same time ; two cooks in one kitchen prepare different dishes at the same time
distributed computing : thousands of home computers search together for new prime numbers ; computers in five cities share the work on one weather model over a network ; the servers of a search engine in many places answer one request together
""", "Which of these is like {}?", "Which of these is **not** like {}?", "What is this like: {}?")
both("cs43", 1, 2, "parallel and distributed computing", """
+ In a parallel solution some parts of a program run at the same time
+ The speedup is the sequential time divided by the parallel time
+ The sequential part of a program limits the speedup
+ A parallel solution takes at least as long as its longest task
+ Tasks that depend on each other cannot run at the same time
+ Distributed computing uses several devices that are connected by a network
+ Distributed computing makes it possible to solve problems that are too large for one computer
+ Adding more processors usually helps less and less
+ Independent tasks are good candidates for parallel computing
+ A parallel solution can contain a sequential part
+ With two processors a program is often less than twice as fast
- A program on 8 processors is always exactly 8 times as fast
- Every program can be divided into parts that run at the same time
- The time of a parallel solution is the sum of the times of all its tasks
- A parallel solution is finished when its shortest task is finished
- Sequential computing needs at least two processors
- The speedup is the parallel time divided by the sequential time
- With enough processors any program can be finished in zero seconds
- Distributed computing works only inside one computer
- Tasks that need each other's results are the best ones for parallel computing
- Parallel computing changes the results of a correct program
- More processors make the sequential part of a program shorter
""")
