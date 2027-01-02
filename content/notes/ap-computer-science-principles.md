## 1.1
A **computing innovation** is something new that has a program as an important part: an object (a self-driving car), a program (a photo editor), or an idea (online shopping).

- Programs are usually made by **teams**. People with different experience have different ideas, and they notice problems and bias that others would miss.
- **Users** belong to the process too. Interviews, surveys, and tests show what they really need.
- Good teamwork needs clear tasks, open communication, and readiness to change one's own ideas.
- In **pair programming** one person types (the driver) and the other one checks and thinks ahead (the navigator). They change roles often.
- Online tools let several people work on one document or program at the same time and keep the older versions.

? A team for a hospital app talks with nurses first. It learns that they wear gloves, so the buttons must be large.

! Collaboration does not mean that one person does everything and the others only put their names on it. On the exam project you must also name the code that you did not write.
## 1.2
A **program** is a set of instructions. It takes **input** (touch, sound, text, data from a file or sensor) and gives **output** (text, picture, sound, movement).

- The **purpose** is why the program exists: a problem to solve or an interest. The **function** is what it does when it runs.
- A program that reacts to clicks and keys is **event-driven**.
- Development has phases: **investigating** (who are the users, what do they need), **designing** (plan, drawings of the screens), **prototyping**, and **testing**.
- **Iterative** means that the phases are repeated, and each version is better than the one before. **Incremental** means that the program is made of small pieces, and each piece is tested before the next one is added.
- **Comments** explain the code for people. They do not change how the program runs. Documentation is written during the whole work.

? The purpose of a step counter is to help people move more. Its function is to count steps with a sensor and to show the number.

! Write a comment when you write the code. After a month even the author does not remember why a line is there.
## 1.3
| kind of error | what happens |
|---|---|
| **syntax error** | a rule of the language is broken, and the program does not run |
| **run-time error** | the program starts and then stops, for example at an index that does not exist |
| **logic error** | the program runs to the end, but the result is wrong |
| **overflow error** | a number is too large for the place in memory |

- To find an error: follow the values by hand, add extra `DISPLAY` statements, test small parts separately, use a debugger.
- A **test case** is an input together with the result that one expects. Choose ordinary values, values at the **border** of a condition, and unusual ones (0, an empty list).
- A test can show that there is an error. It cannot prove that there is none.

? The rule is “free from 65 years on”, and the code says `age > 65`. The values 30 and 80 work. Only the test with 65 shows the error.

! If several errors are present, correct one, test again, and only then go on.
## 2.1
Everything in a computer is stored in **bits**, each 0 or 1. Eight bits are a **byte**.

- The places of a binary number are worth 1, 2, 4, 8, 16, 32, 64, 128 from the right.
- **Binary to decimal:** add the values of the places with a 1. `1011` is $8 + 2 + 1 = 11$.
- **Decimal to binary:** take away the largest possible power of 2 again and again. $22 = 16 + 4 + 2$, so it is `10110`.
- With $n$ bits there are $2^n$ different values. The numbers go from 0 to $2^n - 1$. One more bit doubles the number of values.
- An odd number ends with 1. A 0 added at the right end doubles the number.
- A fixed number of bits leads to **overflow** (the number is too large) and to **round-off** (a fraction is stored only approximately).
- **Analog** data changes smoothly. It is measured at equal time steps (**sampling**), and the samples are stored as numbers. This is an approximation.

? To give each of 100 students a code, 7 bits are needed: $2^6 = 64$ is too few, and $2^7 = 128$ is enough.

! The same bits can mean a number, a letter, or a color. The program decides how to read them.
## 2.2
**Compression** makes data smaller, so that it takes less space and is sent faster.

| | lossless | lossy |
|---|---|---|
| original | can be restored exactly | can be restored only approximately |
| size | usually larger | usually smaller |
| good for | texts, programs, medical data | photos, music, video |

- **Run-length encoding** writes how often a character is repeated: `AAAABBB` becomes `4A3B`. It helps only if there are long runs.
- A **key** replaces repeated pieces with short signs. The key must be stored too, so it counts as part of the size.
- Fewer bits do not always mean less information. A lossless method removes only repetition.
- How much is saved depends on the method **and** on the data.

? A text of 200 characters becomes 150 characters long. $\frac{50}{200} \cdot 100\% = 25\%$ are saved.

! If the quality or the possibility of an exact restoration is the most important thing, choose lossless. If the size or the time of sending is the most important thing, choose lossy.
## 2.3
**Information** is what people learn from data: patterns, trends, connections.

- **Metadata** is data about data: date, place, size, and author of a photo. If it is changed or deleted, the picture itself stays the same.
- **Cleaning** makes the data uniform without changing its meaning: “KZ”, “Kazakhstan”, and “kazakhstan” become one spelling.
- **Filtering** chooses the rows that fulfill a condition. Tables can also be sorted, combined, and drawn.
- Large sets of data may need several computers that work in parallel. The method must be **scalable**.
- **Bias** in the data does not disappear when more data of the same kind is collected.
- Data of one source is often not enough. Two tables can be joined with a common column, such as a number of a student.

? The sale of ice cream and the number of sunburns grow together. Neither is the cause of the other one. The cause of both is the sun.

! **Correlation is not causation.** When two things change together, more research is needed to find the cause.
## 3.1
`x ← 5` stores a value in the variable `x`. The right side is calculated first.

- `x ← x + 1` takes the old value, adds 1, and stores the result. The old value is gone.
- Statements run from the top to the bottom. Follow the values in a table.
- `a / b` is the ordinary division: `7 / 2` is 3.5. `a MOD b` is the remainder: `17 MOD 5` is 2.
- `MOD` has the same rank as `*` and `/`. Parentheses come first.
- `n MOD 2 = 0` tests for an even number, `n MOD 10` is the last digit.
- `DISPLAY(x)` shows the value and a space.

? To exchange two values, use a third variable:

```
temp ← a
a ← b
b ← temp
```

! `a ← b` copies the value of `b` at this moment. If `b` changes later, `a` stays the same.
## 3.2
A **list** keeps many values under one name. The index of the first element is **1**.

- `nums[2]` is the second element. `LENGTH(nums)` is the number of elements, so the last one is `nums[LENGTH(nums)]`.
- `APPEND(nums, 8)` adds at the end. `INSERT(nums, 2, 8)` puts 8 in the second place and moves the others to the right. `REMOVE(nums, 2)` removes the second element and moves the others to the left.
- `a ← b` with lists makes a **copy**. Changes in `a` do not change `b`.
- An index below 1 or above the length stops the program.
- A **string** is an ordered sequence of characters. Joining strings is called **concatenation**, and a part of a string is a **substring**.
- Lists are a **data abstraction**: the program works with one name, and it does not matter how many values there are.

? `nums` is `[4, 7, 9]`. After `INSERT(nums, 2, 5)` it is `[4, 5, 7, 9]`, and after `REMOVE(nums, 1)` it is `[5, 7, 9]`.

! After `REMOVE` all later elements have a new index. A loop that removes elements while it goes forward can skip one.
## 3.3
An `IF` runs its block only if the condition is **true**. The `ELSE` block runs if it is **false**. Exactly one of the two runs.

- Comparisons: `=`, `≠`, `<`, `>`, `≤`, `≥`.
- `AND` is true only if both sides are true. `OR` is true if at least one side is true. `NOT` turns the value around.
- A range: `(x ≥ 10) AND (x ≤ 20)`. Outside of it: `(x < 10) OR (x > 20)`.
- `NOT(a AND b)` is the same as `(NOT a) OR (NOT b)`. `NOT(x > 5)` is the same as `x ≤ 5`.
- **Nested** conditionals stand in each other. In a chain the first true condition decides.

? Grades: test `score ≥ 90` first, then `score ≥ 70` in the `ELSE` block. In the other order everybody with 90 would get the lower grade.

! Two separate `IF` statements are not the same as `IF`/`ELSE`. In the first case both blocks can run, and the first one may change the value that the second one tests.
## 3.4
| loop | use |
|---|---|
| `REPEAT n TIMES` | the number of passes is known |
| `REPEAT UNTIL(condition)` | until something happens |
| `FOR EACH x IN list` | for each element of a list |

- The condition of `REPEAT UNTIL` is tested **before** each pass. If it is true at once, the block never runs. If it never becomes true, the loop is **infinite**.
- Patterns: sum (`sum ← sum + x`), counter (`count ← count + 1`), largest value (begin with the first element and replace it), search.
- To go through a list by index: start with 1, stop when `i > LENGTH(list)`, and do not forget `i ← i + 1`.
- Loops can stand in each other. The inner one runs completely in each pass of the outer one.
- With a **robot**, draw its place and direction after each step. After four turns to the right it looks in the same direction as before.

? `REPEAT UNTIL(NOT CAN_MOVE(forward)) { MOVE_FORWARD() }` leads the robot to the wall.

! When you look for the largest value, do not begin with 0. If all numbers are negative, the result would be 0, which is not in the list.
## 3.5
A **procedure** is a named group of instructions. **Parameters** are its variables in the definition, and **arguments** are the values in the call.

- The values are assigned in the order in which they are written: `area(3, 5)`.
- `RETURN(value)` gives back a result and **ends** the procedure at once. The lines after it do not run.
- A result can be stored (`x ← area(3, 5)`) or used in an expression (`area(3, 5) + 1`).
- **Procedural abstraction**: to use a procedure, one needs to know **what** it does and not **how**. The inside can be improved without changing the calls.
- Procedures avoid repeated code and divide a large problem into small ones (**modularity**).
- A **library** is a collection of ready procedures. Its **API** describes how to call them.

? `isEven(n)` returns `n MOD 2 = 0`. Then `IF(isEven(x))` reads almost like an English sentence.

! `DISPLAY` shows a value to the user, and `RETURN` gives it to the program. A procedure that only displays its result cannot be used in an expression.
## 3.6
`RANDOM(a, b)` gives a whole number from `a` to `b`. Both ends are possible, and there are $b - a + 1$ equally likely values.

- `RANDOM(1, 6)` is a die. `RANDOM(1, 100) ≤ 30` is true in 30 percent of the cases.
- `list[RANDOM(1, LENGTH(list))]` chooses a random element.
- Two calls are independent: `RANDOM(1, 6) + RANDOM(1, 6)` is not the same as `2 * RANDOM(1, 6)`, which gives only even numbers.
- A **simulation** is a simplified model of something real. It is cheaper, faster, and safer than an experiment, and one can change one condition at a time.
- A simulation leaves out details, so its result is only as good as its assumptions. Many runs give a more reliable result.

? To simulate a bag with 3 red and 7 blue balls, take `RANDOM(1, 10) ≤ 3` for “red”.

! If a program with random numbers must always be right, think about **every** possible value, and not only about the one in your head.
## 3.7
An **algorithm** can be correct and still be too slow. Efficiency says how the number of steps grows with the size of the input.

- **Reasonable time**: the number of steps grows like a polynomial: $n$, $n^2$, $n^3$. **Unreasonable time**: it grows like $2^n$ or $n!$.
- **Linear search** checks the elements one by one. It works for every list and needs up to $n$ steps.
- **Binary search** halves the rest in each step. The list must be **sorted**. 1000 elements need at most 10 steps, because $2^{10} = 1024$. Twice as many elements need only one step more.
- A **heuristic** finds a good solution in a short time when the best one would take too long.
- A **decision problem** has the answer yes or no. An **optimization problem** asks for the best solution. An **undecidable** problem has no algorithm that is right for all inputs.

? For 20 cities a salesperson would have to compare more than $10^{17}$ round trips. Going to the nearest city each time is a heuristic.

! Binary search in an unsorted list can miss an element that is there.
## 4.1
The **internet** is a network of networks. All devices follow common, open rules, which are called **protocols**.

- Data is divided into **packets**. Each has the address of its goal and its number. Packets can take different ways and arrive in a different order.
- **IP** is about addresses and ways. **TCP** checks that all packets have arrived and puts them in order. **UDP** is faster, but it does not check. **HTTP** is the protocol of web pages, and HTTPS is its encrypted form.
- **DNS** translates names such as `example.org` into IP addresses.
- **Routing** is finding a way through the network. A router knows only the next step.
- **Bandwidth** is the largest amount of data per second, measured in bits per second.
- The **World Wide Web** is a system of linked pages that *uses* the internet.

? 80 megabits at 20 megabits per second take $80 : 20 = 4$ seconds. 10 megabytes are 80 megabits.

! The web is not the internet. E-mail and video calls use the internet too.
## 4.2
A system is **fault-tolerant** if it goes on working when a part of it fails.

- **Redundancy** means extra parts or ways. If one connection breaks, the packets take another way.
- In a diagram, look for a second way that does not use the broken part.
- A device or connection whose failure divides the network is a weak point.
- Redundancy costs money, but it makes the network more reliable. It also helps when new devices are added (**scalability**).
- The internet was designed so that the failure of some routers does not stop it.

? Four devices in a ring: if one connection is cut, all can still reach each other. If two are cut, the ring falls into two parts.

! To find the smallest number of connections that separates two devices, count the ways between them that share no connection.
## 4.3
| | how the work is done |
|---|---|
| **sequential** | one step after the other on one processor |
| **parallel** | parts of the task at the same time on several processors |
| **distributed** | on several computers, which send data to each other |

- Sequential time: the **sum** of all times. Parallel time: the time of the processor that works the **longest**.
- **Speedup** = sequential time : parallel time.
- Some parts must wait for others. This sequential part limits the speedup, however many processors there are.
- Distributed computing solves problems that are too large for one computer.

? Tasks of 30, 50, and 60 seconds on two processors: 60 on one of them, $30 + 50 = 80$ on the other. The time is 80 seconds, and the speedup is $140 : 80 = 1.75$.

! Two processors do not always mean half of the time. Look for the best division of the tasks and for the steps that depend on each other.
## 5.1
One innovation can have **beneficial and harmful effects** at the same time.

- The same effect can be good for one group and bad for another one. A navigation app saves time for drivers and brings traffic into quiet streets.
- People use innovations in ways that the authors did not plan. Some of these uses are good, and some are harmful.
- Nobody can foresee everything, but developers should think about possible misuse and react when problems appear.
- The fast exchange of information helps science, and it also spreads false news.
- Advertising for chosen groups helps shops, and it uses data about people.

? A medical program finds an illness early (benefit). If doctors trust it blindly, they may miss its mistakes (harm).

! In questions about effects, read carefully: **for whom** is the effect good or bad, and was it **planned** or not?
## 5.2
The **digital divide** is the unequal access to computers, the internet, and the skills to use them.

- Causes: income, place (country or city), age and education, disability, laws.
- It exists between countries and also inside one city.
- Measures: cheap or free connections, libraries, courses, websites that work on old devices and with a screen reader, lines to far villages.
- People, organizations, and governments can reduce it or make it larger.
- A service that exists only online can exclude those who need it the most.

? A survey on a website does not reach people without the internet. So its result is not about everyone.

! A device alone is not enough. Without skills and a connection it does not help.
## 5.3
**Bias** in a program means that its results are systematically unfair to some people.

- It can come from the **data** (one group is rare in it), from the **algorithm**, or from the way in which the program is **used**.
- It is often not intended. A program that learns from unfair old decisions repeats them.
- To find it, compare the results for different groups, and not only the average.
- To reduce it: more diverse data, a diverse team, tests with many kinds of users, people who check the decisions.
- It can appear at every stage of the development.

? A program makes mistakes with 2 percent of one group and with 12 percent of another one. The average can look good, but the second group is treated unfairly.

! “A computer has no feelings, so it is fair” is wrong. It follows the data and the rules that people gave it.
## 5.4
**Crowdsourcing** is getting ideas, work, data, or money from many people, usually over the internet.

- In **citizen science** people without special training help with research: they count birds or name galaxies in photos.
- **Crowdfunding** collects small sums for a project.
- Advantages: many places, many ideas, little time. Disadvantages: some of the contributions are wrong, and the people who take part may not represent everybody.
- To check the quality, give the same task to several people and compare their answers.

? Each photo of a forest camera is shown to seven people. If at least five of them see a fox, the answer is accepted.

! Ratings on a website come from people who *wanted* to write one. They do not show the opinion of all customers.
## 5.5
Works made with a computer are the **intellectual property** of their creators. To use them without permission and to present them as one's own is **plagiarism**.

| term | meaning |
|---|---|
| **copyright** | the author decides how the work may be copied and used |
| **Creative Commons** | the author allows certain uses in advance |
| **open source** | the code may be read, changed, and shared under its license |
| **open access** | research that can be read online free of charge |

- Always ask: who is the author, what does the license allow, have I named the source?
- Digital copies are easy to make, so protecting rights has become harder.
- Programs can also raise **ethical** questions: constant watching, decisions without people, the collection of data.

? A photo with a Creative Commons license may be used in a presentation if you fulfill its conditions, for example, if you name the author.

! Legal and ethical are not the same. Something can be allowed by law and still be unfair.
## 5.6
**Personally identifiable information** (PII) is data that can identify a person: name, address, date of birth, fingerprint, location.

- Websites collect data: searches, purchases, positions. Single harmless pieces together give a detailed picture of a person. What was published is hard to delete.
- **Strong passwords** are long and hard to guess. **Multifactor authentication** asks for proofs of different kinds: something you know, something you have, something you are.
- **Encryption** makes data unreadable without a key. **Symmetric**: one shared key. **Public key**: everybody may know the public key, and only the owner has the private key, which decrypts.
- **Certificate authorities** confirm who owns a public key.
- Dangers: **phishing** (a false letter or page), **keylogger** (records the keys that are pressed), **virus** (copies itself), **rogue access point** (a false wireless network).
- Updates and antivirus programs close gaps.

? A message from “the bank” asks for your password. Do not open the link. Type the address of the bank yourself.

! A password and a PIN code are both things that you *know*, so they are only **one** factor.
