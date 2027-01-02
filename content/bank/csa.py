"""AP Computer Science A: helpers and unit 1, Using Objects and Methods.

A template builds a small Java program and finds its output in Python. Every program also goes to CHK, and scripts/java_check.py
compiles and runs all of them, so that an answer is never only a guess of the generator.
"""
import re, textwrap
from .core import *
from .bio_ap import facts1, terms1

CHK = []   # (classes and methods, code, "eq" or "ne", expected output, {file: text})
def ded(c): return textwrap.dedent(c.strip("\n")).rstrip()
def J(c): return f"```\n{ded(c)}\n```"
def o(v): return J(v) if "\n" in v else f"`{v}`"
def jd(x): return repr(float(x))
def jb(x): return "true" if x else "false"
def js(x): return jb(x) if isinstance(x, bool) else jd(x) if isinstance(x, (float, F)) else str(x)
def jdiv(a, b): return int(F(a, b))
def jmod(a, b): return a - b * jdiv(a, b)
def up(s): return s[0].upper() + s[1:]
def table(head, rows): return "\n".join(["| " + " | ".join(map(str, head)) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows])
def near_(R, v, wrong, n=3):
    """Different wrong outputs; numbers get neighbours when the typical mistakes give too few."""
    v = js(v); out = []
    for x in map(js, [w for w in wrong if w is not None]):
        if x != v and x not in out and x.strip(): out.append(x)
    if re.fullmatch(r"-?\d+", v): more = [str(int(v) + k) for k in R.sample([-3, -2, -1, 1, 2, 3, 4], 7) if int(v) + k >= 0 or int(v) < 0]
    elif re.fullmatch(r"-?\d+\.\d+", v): more = [jd(round(float(v) + k, 4)) for k in R.sample([-2, -1, -.5, .5, 1, 2], 6) if float(v) + k > 0 or float(v) < 0]
    else: more = []
    for x in more:
        if len(out) < n and x != v and x not in out: out.append(x)
    return out
def prints(R, code, v, wrong, why, decl=(), ask="", files=None, intro="", hid="", **kw):
    """What does a program print? `decl`: classes and methods that are shown before it; `hid`: needed but not shown."""
    code = ded(code); decl = [ded(d) for d in ([decl] if isinstance(decl, str) else decl)]; v = js(v); CHK.append((decl + ([ded(hid)] if hid else []), code, "eq", v, files or {}))
    if not v.strip(): return None
    w = near_(R, v, wrong); st = [intro] if intro else []
    if decl: st += [*([] if intro else ["This class is given." if "class " in decl[0] and len(decl) == 1 else "These classes are given." if all("class " in d for d in decl) else "This code is given." if any("class " in d for d in decl) else "This method is given." if len(decl) == 1 else "These methods are given."]), *map(J, decl), ask or "What does the following code segment print?"]
    else: st += [ask or "What does this code segment print?"]
    return mc("\n\n".join(st + [J(code)]), o(v), [o(x) for x in w], why, **kw) if len(w) >= 3 else None
def pick(R, stem, right, wrong, test, want, why, decl=(), hid="", files=None, n=3, **kw):
    """Which program does the job? Each choice replaces § in `test`: the right one must give `want`, and the others must not."""
    decl = [ded(d) for d in ([decl] if isinstance(decl, str) else decl)]; right = ded(right); wrong = [ded(x) for x in wrong]; want = js(want); all_ = decl + ([ded(hid)] if hid else [])
    if right in wrong or len(set(wrong)) < len(wrong): return None
    wrong = R.sample(wrong, n) if len(wrong) > n else wrong
    for x, op in [(right, "eq")] + [(w, "ne") for w in wrong]: CHK.append(([d.replace("§", x) for d in all_], ded(test).replace("§", x), op, want, files or {}))
    return mc("\n\n".join([stem] + [J(d) for d in decl]), o(right), [o(w) for w in wrong], why, **kw)
def holds(expr, **v):
    """Value of a simple boolean expression of Java."""
    return bool(eval(re.sub(r"!(?!=)", " not ", expr).replace("&&", " and ").replace("||", " or ").replace("true", "True").replace("false", "False"), {}, v))
def bad(decl, code, err="!compile", files=None): CHK.append(([ded(d) for d in ([decl] if isinstance(decl, str) else decl)], ded(code), "eq", err, files or {}))
def fine(decl, code): CHK.append(([ded(d) for d in ([decl] if isinstance(decl, str) else decl)], ded(code), "ne", "!compile", {}))
def deckj(name, level, text):
    """question | right | wrong ;; wrong ;; wrong | explanation. One "|" with spaces divides the parts, so "||" can stand in code."""
    items = [re.split(r" \| ", x.strip()) for x in text.strip().splitlines() if x.strip()]
    for x in items: assert len(x) == 4 and len({x[1], *x[2].split(" ;; ")}) > 3, x
    @tpl(name, level)
    def _(R):
        i = R.randrange(len(items)); q, r, w, e = items[i]; return mc(q.replace("¶", "\n"), r, R.sample(w.split(" ;; "), 3), e, key=f"{name}{i}")
def compiles(R, good, bad_, decl=(), what="line", stem="", tail=""):
    """One line that does not compile among three that do, or the other way round. Each bad line comes with its reason."""
    g, b = R.sample(good, 3), R.sample(bad_, 3); d = [decl] if isinstance(decl, str) else list(decl)
    for x in g: fine(d, tail.replace("§", x) if tail else x)
    for x, _ in b: bad(d, tail.replace("§", x) if tail else x)
    st = [stem] if stem else []
    if R.random() < .6: return mc("\n\n".join([*st, *map(J, d), f"Which {what} causes a compile-time error?"]), o(b[0][0]), [o(x) for x in g], f"`{b[0][0]}`: {b[0][1]} The other three compile.", key="ce" + b[0][0] + repr(sorted(g)))
    return mc("\n\n".join([*st, *map(J, d), f"Which {what} compiles?"]), o(g[0]), [o(x) for x, _ in b], "The others have mistakes. " + " ".join(f"`{x}`: {y}" for x, y in b), key="cg" + g[0] + repr(sorted(x for x, _ in b)))

NM = ["Mia", "Leo", "Aru", "Ivan", "Noor", "Chen", "Sara", "Timur", "Lina", "Omar"]
WORDS = "keyboard mountain notebook elephant umbrella triangle sandwich calendar backpack dinosaur football hospital language magazine pineapple question rainbow scissors telescope vacation waterfall computer birthday airplane blackbird chocolate dragonfly fireplace lighthouse snowflake".split()

# ---- 1.1 variables and types ----
TYPES = {"int": "the number of pages in a book; the year of birth of a student; the number of goals in a match; the number of seats in a bus; the floor on which a person lives; the number of likes under a photo; the count of words in a text; the number of steps in a day; a whole number of minutes until a lesson; the number of siblings of a student",
 "double": "the average mark of a class; the height of a person in meters; the price of a ticket in dollars and cents; the distance between two cities in kilometers with decimals; the temperature of a body, such as 36.6; the share of correct answers, such as 0.85; the mass of an apple in kilograms; the time of a 100-meter run in seconds; the exchange rate of a currency; the average number of children per family",
 "boolean": "whether a lamp is on; whether a user has paid; whether a number is even; whether a door is locked; whether a student passed a test; whether a seat is free; whether a game is over; whether two players have the same score; whether a message was read; whether a shop is open now",
 "String": "the name of a city; the title of a film; an e-mail address; a phone number that starts with a plus sign; the text of a message; the license plate of a car; the color of a bicycle, such as “red”; the address of a house; a password; the name of a month"}
TYW = {"int": "It is a whole number, and it is used for counting.", "double": "It can have a fractional part.", "boolean": "There are only two possible values, yes or no.", "String": "It is a text, and no arithmetic is done with it."}
@tpl("j11_type", 1)
def _(R):
    t = R.choice(list(TYPES)); m = R.choice(TYPES[t].split("; ")); return mc(f"Which data type is the best choice for this value: {m}?", f"`{t}`", [f"`{x}`" for x in TYPES if x != t], TYW[t] + f" So `{t}` fits best.", key=m)
@tpl("j11_trace", 2)
def _(R):
    a, b = R.choice([("a", "b"), ("x", "y"), ("m", "n"), ("p", "q")]); va, vb = R.sample(range(2, 13), 2); S = {a: va, b: vb}; ls, rows = [f"int {a} = {va};", f"int {b} = {vb};"], []; k = R.randint(2, 6)
    ops = R.sample([(a, b, 0), (b, a, 0), (a, f"{a} + {b}", 1), (b, f"{a} + {b}", 1), (a, f"{a} - {b}", 1), (b, f"{b} * 2", 1), (a, f"{b} + {k}", 1), (b, f"{a} + {k}", 1), (a, f"{a} * {k}", 1)], 3); last = dict(S); sw = dict(S)
    for t, e, _ in ops: last = dict(S); S[t] = eval(e, {}, S); ls.append(f"{t} = {e};"); rows.append((f"`{t} = {e};`", S[a], S[b])); sw[t] = eval(e, {}, {a: va, b: vb})
    ls.append(f'System.out.println({a} + " " + {b});'); f = lambda s: f"{s[a]} {s[b]}"
    return prints(R, "\n".join(ls), f(S), [f(sw), f(last), f"{S[b]} {S[a]}", f"{va} {vb}", f"{S[a]} {vb}", f"{S[a] + 1} {S[b]}"], "An assignment copies the value on the right into the variable on the left. Nothing else changes.\n\n" + table(["after the line", f"`{a}`", f"`{b}`"], rows))
@tpl("j11_concat", 1)
def _(R):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9); w = R.choice(["Total: ", "Sum: ", "x = ", "Score ", "Room "]); f = R.randrange(6)
    e, v, wr, why = [(f'"{w}" + {a} + {b}', f"{w}{a}{b}", [f"{w}{a + b}", f"{w}{a} {b}", f"{w}{a} + {b}"], f"`+` works from left to right. First the text is joined with {a}, and then with {b}. No addition happens."),
     (f'"{w}" + ({a} + {b})', f"{w}{a + b}", [f"{w}{a}{b}", f"{w}({a} + {b})", f"{w}{a} + {b}"], f"The parentheses come first: {a} + {b} = {a + b}. Then the number is joined to the text."),
     (f'{a} + {b} + " points"', f"{a + b} points", [f"{a}{b} points", f"{a} + {b} points", f"{a} {b} points"], f"`+` works from left to right. {a} + {b} are two numbers, so they are added first. Then the text is joined."),
     (f'{a} + {b} + " and " + {c} + {a}', f"{a + b} and {c}{a}", [f"{a}{b} and {c}{a}", f"{a + b} and {c + a}", f"{a}{b} and {c + a}"], f"Before the text there are only numbers, so {a} + {b} = {a + b}. After the text every `+` joins: {c} and {a} stand side by side."),
     (f'"{w}" + {a} * {b}', f"{w}{a * b}", [f"{w}{a} * {b}", f"{w}{a}{b}", f"{w}{a + b}"], f"Multiplication comes before `+`: {a} × {b} = {a * b}. Then the product is joined to the text."),
     (f'"{w}" + {a} + {b} * {c}', f"{w}{a}{b * c}", [f"{w}{a + b * c}", f"{w}{(a + b) * c}", f"{w}{a}{b}{c}"], f"First {b} × {c} = {b * c}. Then the text is joined with {a} and after that with {b * c}.")][f]
    return prints(R, f"System.out.println({e});", v, wr, why)
@tpl("j11_print", 1)
def _(R):
    ws = R.sample(["red", "blue", "sun", "moon", "cat", "dog", "tea", "milk", "one", "two", "up", "down", "left", "right"], 4); ln = [R.random() < .5 for _ in range(3)] + [True]
    if all(ln) or not any(ln[:3]): return None
    f = lambda l: "".join(w + ("\n" if x else "") for w, x in zip(ws, l)).rstrip("\n")
    return prints(R, "\n".join(f'System.out.print{"ln" if x else ""}("{w}");' for w, x in zip(ws, ln)), f(ln), [f([True] * 4), f([False] * 4), f([not x for x in ln[:3]] + [True]), f([ln[1], ln[2], ln[0], True]), f([ln[2], ln[0], ln[1], True])], "`println` ends the line after its text, and `print` does not. The next text continues on the same line after `print`.")
@tpl("j11_swap", 2)
def _(R):
    a, b = R.choice([("a", "b"), ("x", "y"), ("first", "second"), ("left", "right"), ("low", "high"), ("home", "guest"), ("width", "height"), ("north", "south")]); t = R.choice(["int", "double", "String"]); v = {"int": ("3", "8", "8 3"), "double": ("1.5", "2.5", "2.5 1.5"), "String": ('"sea"', '"sky"', "sky sea")}[t]
    return pick(R, f"The variables `{a}` and `{b}` have the type `{t}` and already hold values. Which code segment swaps the two values?", f"{t} temp = {a};\n{a} = {b};\n{b} = temp;", [f"{a} = {b};\n{b} = {a};", f"{t} temp = {a};\n{b} = temp;\n{a} = {b};", f"{t} temp = {b};\n{a} = temp;\n{b} = {a};", f"{t} temp = {a};\n{a} = {b};\n{b} = {a};"], f'{t} {a} = {v[0]}; {t} {b} = {v[1]};\n§\nSystem.out.print({a} + " " + {b});', v[2], f"The first assignment to `{a}` would destroy its old value, so this value is saved in `temp` before. Then `{a}` gets the value of `{b}`, and `{b}` gets the saved one.", key=f"swap{a}{t}")
OKL = ["int a = 5;", "double b = 5;", 'String s = "5";', "boolean c = 3 > 2;", "double d = 7 / 2;", "int e = (int) 4.7;", 'String g = "a" + 5;', "int h = -3;", "double k = 3.0;", "boolean m = false;", "int n = 7 % 3;", "double p = 1 + 2.5;", 'String q = "true";', "boolean r = 4 == 4;", "final int MAX = 10;", 'String t = "";', "double u = -0.5;", "int v = 10 / 4;"]
NOL = [("int a = 5.0;", "a `double` value does not fit into an `int` without a cast."), ('int b = "7";', "a text in quotes is a `String` and not a number."), ("String c = 5;", "a number is not a `String`."), ('boolean d = "true";', "`\"true\"` in quotes is a `String` and not a boolean value."), ("boolean e = 1;", "only `true` and `false` are boolean values."), ("int f = 7 / 2.0;", "the result of the division is a `double`."), ("String g = true;", "a boolean value is not a `String`."), ('double h = "2.5";', "a text in quotes is a `String` and not a number."), ("int k = 3.9;", "a `double` value does not fit into an `int` without a cast."), ("int 2m = 4;", "a name cannot begin with a digit."), ("String n = 'hello';", "a `String` needs double quotes."), ("int class = 3;", "`class` is a reserved word."), ("int my score = 5;", "a name cannot contain a space."), ("double p = 1,5;", "the decimal sign in Java is a point.")]
@tpl("j11_decl", 1)
def _(R): return compiles(R, OKL, NOL)
@tpl("j11_esc", 1)
def _(R):
    a, b = R.sample(["yes", "no", "hello", "stop", "go", "welcome", "done", "wait"], 2); n = R.choice(NM); f = R.randrange(3)
    c, v, w, y = [(f'"{n} said \\"{a}\\""', f'{n} said "{a}"', [f"{n} said {a}", f'{n} said \\"{a}\\"', f"{n} said \\{a}\\"], 'Inside a `String`, `\\"` stands for a quotation mark.'), (f'"{a}\\n{b}"', f"{a}\n{b}", [f"{a}\\n{b}", f"{a} {b}", f"{a}n{b}", f"{a}{b}"], "`\\n` moves to a new line."), (f'"{a}\\\\{b}"', f"{a}\\{b}", [f"{a}\\\\{b}", f"{a}{b}", f"{a}\n{b}"], "A backslash in a `String` is written as `\\\\`, and one backslash is printed.")][f]
    return prints(R, f"System.out.println({c});", v, w, y)
deckj("j11_deck", 1, """
What does a compiler do? | It translates a program into a form that the computer can run and reports errors of syntax | It runs the program line by line without a translation ;; It corrects the logic of the program ;; It writes comments for the code | A compiler checks the rules of the language. It cannot know what the author wanted to calculate.
A program compiles and runs, but it prints a wrong average. What kind of error is this? | A logic error | A syntax error ;; A compile-time error ;; A missing semicolon | The code follows the rules of Java, but the algorithm is wrong. Only tests can show this.
A program stops in the middle with a division of an integer by zero. What kind of error is this? | A run-time error (an exception) | A compile-time error ;; A logic error that is never noticed ;; A syntax error | The program was compiled, and the problem appeared only while it was running.
What is the difference between a primitive type and a reference type? | A primitive variable holds the value itself, and a reference variable holds the address of an object | A primitive variable can hold only text ;; A reference variable can hold only numbers ;; There is no difference | `int`, `double`, and `boolean` are primitive. `String` and all other classes are reference types.
Which of these is a reference type? | `String` | `int` ;; `double` ;; `boolean` | `String` is a class, so a variable of this type refers to an object.
What does the word `final` before a variable mean? | Its value cannot be changed after it has been set | It is the last variable of the program ;; It can hold only whole numbers ;; Other classes cannot read it | A second assignment to a `final` variable is a compile-time error.
What happens when a local variable is used before it has a value? | The program does not compile | The value is 0 ;; The value is `null` ;; The program stops with an exception | Java demands that a local variable gets a value before it is read.
What does `=` mean in Java? | The value on the right is stored in the variable on the left | The two sides are compared ;; The two sides are always equal from then on ;; The left value is copied to the right | A comparison is written as `==`.
Why is `x = x + 1` a correct statement in Java, although it is false in mathematics? | The right side is calculated first, and then the result is stored in `x` | Java ignores the mistake ;; `x` is treated as a text ;; It creates a second variable with the name `x` | An assignment is an action and not an equation.
Which name follows the custom for variables in Java? | `totalScore` | `TotalScore` ;; `total score` ;; `2totalScore` | Names of variables begin with a small letter, and each following word begins with a capital one.
What does `System.out.println()` with empty parentheses do? | It ends the current line | It causes a compile-time error ;; It prints the word `null` ;; It clears the screen | Only a line break is printed.
Which values can a `boolean` variable hold? | Only `true` and `false` | `0` and `1` ;; Any whole number ;; `"yes"` and `"no"` | It is the type for conditions.
How many bits of memory does an `int` take, and what follows from this? | 32 bits, so the values have a largest and a smallest limit | 32 bits, so the values have no limits ;; 1 bit, so only 0 and 1 are possible ;; It depends on the number, so the values have no limits | The limits are `Integer.MIN_VALUE` and `Integer.MAX_VALUE`.
""")
facts1("j11_facts", 1, "variables and types in Java", """
+ A variable of the type `int` cannot hold 2.5
+ An `int` value can be stored in a variable of the type `double` without a cast
+ `String` begins with a capital letter, because it is a class
+ Java treats `total` and `Total` as two different names
+ Each variable has one type that never changes
+ A comment does not change what a program does
+ A statement in Java usually ends with a semicolon
- A `double` value can be stored in a variable of the type `int` without a cast
- The type of a variable changes when a value of another type is assigned
- `"12"` and `12` have the same type
- Java does not distinguish small and capital letters in names
- A local variable of the type `int` is 0 until it gets a value
- `b = a` links the two variables, so that later changes of `a` also change `b`
- The name of a variable may contain spaces
""")
# ---- 1.2 expressions ----
@tpl("j12_int", 1)
def _(R):
    a, b, c, d, e = R.randint(13, 60), R.randint(2, 7), R.randint(2, 9), R.randint(5, 40), R.randint(3, 9); f = R.randrange(6)
    x, v, w, y = [(f"{a} / {b} * {c}", a // b * c, [a // (b * c), a * c // b, a // b + c], f"`/` and `*` have the same rank and go from left to right. {a} / {b} gives {a // b} (the remainder is lost), and {a // b} × {c} = {a // b * c}."),
     (f"{a} + {d} % {e}", a + d % e, [(a + d) % e, a + d // e, a + e], f"`%` comes before `+`. {d} divided by {e} leaves {d % e}, and {a} + {d % e} = {a + d % e}."),
     (f"{d} % {e} * {c}", d % e * c, [d % (e * c), d // e * c, d % e + c], f"`%` and `*` have the same rank. First {d} % {e} gives {d % e}, and then {d % e} × {c} = {d % e * c}."),
     (f"{a} / {b} + {d} / {e}", a // b + d // e, [(a + d) // (b + e), round(a / b + d / e), a // b + d % e], f"Both divisions drop the fractional part: {a // b} and {d // e}. The sum is {a // b + d // e}."),
     (f"{a} - {d} / {e} * {c}", a - d // e * c, [(a - d) // e * c, a - d // (e * c), (a - d // e) * c], f"First {d} / {e} gives {d // e}, and {d // e} × {c} = {d // e * c}. Then {a} − {d // e * c} = {a - d // e * c}."),
     (f"({a} + {d}) / {b} % {c}", (a + d) // b % c, [(a + d) % b % c, (a + d) // b // c, a + d // b % c], f"The parentheses give {a + d}. Then {a + d} / {b} gives {(a + d) // b}, and the remainder after the division by {c} is {(a + d) // b % c}.")][f]
    return prints(R, f"System.out.println({x});", v, w, y)
@tpl("j12_mix", 2)
def _(R):
    a, b, c, d = R.randint(5, 30), R.choice([2, 4, 5]), R.randint(5, 30), R.choice([2, 4, 5]); f = R.randrange(5)
    x, v, w, y = [(f"{a} / {b} + {c} / {d}.0", a // b + c / d, [a / b + c / d, a // b + c // d, a / b + c // d], f"{a} / {b} has two whole numbers, so it gives {a // b}. {c} / {d}.0 has a `double`, so it gives {jd(c / d)}. The sum is {jd(a // b + c / d)}."),
     (f"{a} / {b} * 1.0", a // b * 1.0, [a / b, a // b, a * 1.0], f"The division goes first, and both numbers are whole: {a} / {b} gives {a // b}. Only then does `1.0` turn the result into a `double`."),
     (f"1.0 * {a} / {b}", a / b, [float(a // b), a // b, 1.0 * b / a if b / a * 1000 % 1 == 0 else None], f"1.0 × {a} = {jd(a)} is a `double`, so the division keeps the fractional part: {jd(a / b)}."),
     (f"({a} + {c}) / {b}", (a + c) // b, [jd((a + c) / b), a + c // b, (a + c) % b], f"{a + c} and {b} are whole numbers, so the result is a whole number: {(a + c) // b}."),
     (f"{a} / {b}.0 - {c} % {d}", a / b - c % d, [a // b - c % d, a / b - c // d, jd(a // b - c % d)], f"{a} / {b}.0 = {jd(a / b)}, and {c} % {d} gives the remainder {c % d}. The difference is {jd(a / b - c % d)}.")][f]
    return prints(R, f"System.out.println({x});", v if not isinstance(v, float) else round(v, 6), [round(z, 6) if isinstance(z, float) else z for z in w], y)
@tpl("j12_cast", 2)
def _(R):
    a, b = R.randint(5, 30), R.choice([2, 4, 5]); x, y = R.choice([2.7, 3.8, 4.6, 5.9, 1.9]), R.choice([1.6, 2.5, 3.7, 0.8]); f = R.randrange(5)
    if a % b == 0: return None
    e, v, w, t = [(f"(double) {a} / {b}", a / b, [float(a // b), a // b, f"{a}.0"], f"The cast belongs to {a} only and comes before the division. {jd(a)} / {b} = {jd(a / b)}."),
     (f"(double) ({a} / {b})", float(a // b), [a / b, a // b, round(a / b + .5, 2)], f"The parentheses come first: {a} / {b} gives {a // b}, and the fractional part is lost. The cast turns it into {jd(a // b)}."),
     (f"(int) {x} + {y}", round(int(x) + y, 6), [int(x + y), int(x) + int(y), round(x + y, 6)], f"The cast belongs to {x} only and cuts the fractional part: {int(x)}. Then {int(x)} + {y} = {jd(round(int(x) + y, 6))}."),
     (f"(int) ({x} + {y})", int(round(x + y, 6)), [round(int(x) + y, 6), int(x) + int(y), int(round(x + y, 6)) + 1, jd(round(x + y, 6))], f"{x} + {y} = {jd(round(x + y, 6))}. The cast cuts the fractional part and does not round: {int(round(x + y, 6))}."),
     (f"(int) {x} * (int) {y} + {a} / {b}", int(x) * int(y) + a // b, [int(x * y) + a // b, int(round(x * y + a / b, 6)), round(int(x) * int(y) + a / b, 6)], f"The casts give {int(x)} and {int(y)}, and their product is {int(x) * int(y)}. {a} / {b} gives {a // b}. The sum is {int(x) * int(y) + a // b}.")][f]
    return prints(R, f"System.out.println({e});", v, w, t)
@tpl("j12_comp", 1)
def _(R):
    x = s = R.randint(4, 20); ls, rows, hist = [f"int x = {x};"], [], [x]
    for op, k in zip(R.sample(["+=", "-=", "*=", "/=", "%=", "++", "--"], 4), R.sample(range(2, 8), 4)):
        t = {"+=": x + k, "-=": x - k, "*=": x * k, "/=": jdiv(x, k), "%=": jmod(x, k), "++": x + 1, "--": x - 1}[op]; l = f"x{op};" if op in ("++", "--") else f"x {op} {k};"; ls.append(l); x = t; rows.append((f"`{l}`", x)); hist.append(x)
    if x < 0 or min(hist) < 0: return None
    return prints(R, "\n".join(ls + ["System.out.println(x);"]), x, [hist[-2], hist[-3], x + hist[1], x + 1, s], "Each line changes the value that the line before has left.\n\n" + table(["after the line", "`x`"], rows))
@tpl("j12_digit", 2)
def _(R):
    i = R.randrange(7); name, right, f, wr, why = [("the ones digit", "n % 10", lambda n: n % 10, ["n / 10", "n % 100", "n / 100"], "The remainder after the division by 10 is the last digit."), ("the tens digit", "n / 10 % 10", lambda n: n // 10 % 10, ["n % 10 / 10", "n % 100", "n / 10"], "`n / 10` removes the last digit. Then `% 10` takes the new last digit."), ("the hundreds digit", "n / 100 % 10", lambda n: n // 100 % 10, ["n % 100 / 10", "n / 10 % 100", "n % 1000"], "`n / 100` removes the last two digits. Then `% 10` takes the last digit that is left."), ("the number without its last digit", "n / 10", lambda n: n // 10, ["n % 10", "n - 10", "n / 10 * 10"], "Whole-number division by 10 drops the last digit."), ("the number that is made of its last two digits", "n % 100", lambda n: n % 100, ["n / 100", "n % 10 * 10", "n / 10 % 10"], "The remainder after the division by 100 is made of the last two digits."), ("the sum of its last two digits", "n % 10 + n / 10 % 10", lambda n: n % 10 + n // 10 % 10, ["n % 100", "n % 10 + n / 10", "(n % 10 + n / 10) % 10"], "`n % 10` is the last digit, and `n / 10 % 10` is the digit before it."), ("the number with its last digit changed to 0", "n - n % 10", lambda n: n - n % 10, ["n / 10", "n - 10", "n % 10 * 10"], "`n % 10` is the last digit. When it is subtracted, a 0 is left in its place.")][i]
    k = R.choice([3, 4]); m = R.randint(1000, 9999); return pick(R, f"The `int` variable `n` holds a positive number with four digits, such as {m}. Which expression gives {name}?", right, wr, 'int[] t = {4725, 1380, 9068, 5558};\nfor (int n : t) System.out.print((§) + " ");', " ".join(str(f(n)) for n in (4725, 1380, 9068, 5558)) + " ", why + f" For {m} the result is {f(m)}.")
@tpl("j12_avg", 1)
def _(R):
    a, b, c = R.choice([("math", "physics", "art"), ("monday", "tuesday", "friday"), ("game1", "game2", "game3"), ("first", "second", "third"), ("jan", "feb", "mar")]); two = R.random() < .4; s = f"{a} + {b}" + ("" if two else f" + {c}"); n = 2 if two else 3; t = f"int {a} = 4; int {b} = 7;" + ("" if two else f" int {c} = 9;")
    return pick(R, f"The variables {'`' + a + '` and `' + b + '`' if two else '`' + a + '`, `' + b + '`, and `' + c + '`'} have the type `int`. Which expression gives their exact average as a `double`?", f"({s}) / {n}.0", [f"({s}) / {n}", f"(double) (({s}) / {n})", f"{s} / {n}.0", f"({s}) % {n}"], t + "\nSystem.out.print(§);", jd(5.5 if two else 20 / 3), f"The sum has to be calculated first, and one side of the division must be a `double`. With `/ {n}` the fractional part is lost, and a cast after this division is too late.", key=f"avg{a}{two}")
@tpl("j12_round", 3)
def _(R):
    i = R.randrange(4); q, r, w, tst, want, why = [("the positive `double` variable `x`, rounded to the nearest whole number", "(int) (x + 0.5)", ["(int) x", "(int) x + 0.5", "(int) (x + 1)", "x + 0.5"], "double[] t = {2.3, 2.5, 7.9, 4.0};\nfor (double x : t) System.out.print((§) + \" \");", "2 3 8 4 ", "A cast only cuts the fractional part. After 0.5 is added, every number with a fractional part of 0.5 or more passes the next whole number."),
     ("the positive `int` variable `n`, rounded to the nearest ten", "(n + 5) / 10 * 10", ["n / 10 * 10", "(n + 5) % 10 * 10", "n / 10 + 5", "(n + 10) / 10 * 10"], "int[] t = {43, 45, 68, 90};\nfor (int n : t) System.out.print((§) + \" \");", "40 50 70 90 ", "`n / 10 * 10` always goes down to a multiple of ten. After 5 is added, the numbers that end in 5 to 9 reach the next ten."),
     ("the positive `double` variable `p`, rounded to two decimal places", "(int) (p * 100 + 0.5) / 100.0", ["(int) (p * 100 + 0.5) / 100", "(int) (p + 0.5) * 100 / 100.0", "(int) p * 100 / 100.0", "(int) (p + 0.005)"], "double[] t = {2.347, 1.251, 8.5};\nfor (double p : t) System.out.print((§) + \" \");", "2.35 1.25 8.5 ", "Move the point by two places, round to a whole number, and move the point back. The division needs `100.0`, or the decimals are lost."),
     ("the smallest number of boxes for `n` eggs (`n` is a positive `int`, and a box holds 6)", "(n + 5) / 6", ["n / 6", "n / 6 + 1", "(n + 6) / 6", "n % 6 + 1"], "int[] t = {1, 6, 7, 12, 17};\nfor (int n : t) System.out.print((§) + \" \");", "1 1 2 2 3 ", "`n / 6` counts only full boxes. After 5 is added, each rest of 1 to 5 eggs gives one more box, and a multiple of 6 does not.")][i]
    return pick(R, f"Which expression gives {q}?", r, w, tst, want, why, key=f"round{i}" + str(R.randrange(2)))
@tpl("j12_time", 1)
def _(R):
    k = R.randrange(4); n = R.randint(70, 600); a, b, u = [(60, '" h "', " min"), (7, '" weeks "', " days"), (12, '" years "', " months"), (24, '" days "', " hours")][k]; s = b.strip('"'); var = ["minutes", "days", "months", "hours"][k]; n = n if k == 0 else n % 150 + 30
    return prints(R, f'int {var} = {n};\nSystem.out.println({var} / {a} + {b} + {var} % {a} + "{u}");', f"{n // a}{s}{n % a}{u}", [f"{n % a}{s}{n // a}{u}", f"{n // a + 1}{s}{n % a}{u}", f"{n // a}{s}{n // a % a if n // a % a != n % a else n % a + 1}{u}", f"{n // a}{s}{n}{u}"], f"{n} / {a} gives {n // a}, because {n // a} × {a} = {n // a * a}. `%` gives the rest: {n} − {n // a * a} = {n % a}.")
@tpl("j12_neg", 3)
def _(R):
    a, b = R.randint(7, 40), R.randint(2, 7); s = R.random() < .5; x, y = (-a, b) if s else (a, -b)
    if a % b == 0: return None
    return prints(R, f'int a = {x};\nint b = {y};\nSystem.out.println(a / b + " " + a % b);', f"{jdiv(x, y)} {jmod(x, y)}", [f"{x // y} {x % y}", f"{jdiv(x, y)} {-jmod(x, y)}", f"{-jdiv(x, y)} {jmod(x, y)}", f"{a // b} {a % b}"], f"Whole-number division in Java drops the fractional part, so {x} / {y} is {jdiv(x, y)}. The remainder has the sign of the first number: {x} − ({jdiv(x, y)}) × {y if y > 0 else f"({y})"} = {jmod(x, y)}.".replace("-", "−").replace("Whole−", "Whole-"))
@tpl("j12_over", 2)
def _(R):
    k = R.randint(1, 9); M = 2 ** 31 - 1; lo = R.random() < .5
    if lo: return prints(R, f"int n = Integer.MIN_VALUE;\nn = n - {k};\nSystem.out.println(n == Integer.MAX_VALUE{'' if k == 1 else f' - {k - 1}'});", "true", ["false", "0", f"-{k}"], f"An `int` has 32 bits. Below the smallest value the count goes on from the largest one: this is overflow, and no error is reported. {k} step{'s' if k > 1 else ''} below `MIN_VALUE` is `MAX_VALUE{'' if k == 1 else f' - {k - 1}'}`.")
    return prints(R, f"int n = Integer.MAX_VALUE;\nn = n + {k};\nSystem.out.println(n);", str(-M - 2 + k), [str(M + k), str(M), "0", str(k)], "An `int` has 32 bits. After the largest value, 2147483647, the count goes on from the smallest one, −2147483648. This is overflow, and Java reports no error.")
deckj("j12_deck", 2, """
What happens when this line runs: `int r = 7 / 0;`? | The program stops with an `ArithmeticException` | `r` becomes 0 ;; `r` becomes the largest `int` ;; The line does not compile | Division of an integer by zero is a run-time error.
Which type does the expression `5 / 2 + 1.0` have? | `double` | `int` ;; `String` ;; `boolean` | If one side of `+` is a `double`, the result is a `double`. The value is 3.0.
In which order does Java calculate `2 + 3 * 4 % 5`? | First `*`, then `%`, and then `+` | First `+`, then `*`, and then `%` ;; First `%`, then `*`, and then `+` ;; From left to right without any ranks | `*`, `/`, and `%` have the same rank and go from left to right. `+` comes after them.
What is the result of `n % 2` for an even positive `n`? | 0 | 1 ;; 2 ;; Half of `n` | An even number is divided by 2 without a remainder. This is the usual test for even numbers.
What does a cast such as `(int) 9.99` do? | It drops the fractional part | It rounds to the nearest whole number ;; It rounds up ;; It causes an exception | The result is 9.
Why can `0.1 + 0.2 == 0.3` be false in Java? | A `double` stores many decimals only approximately | `==` cannot compare numbers ;; `0.1` is an `int` ;; The sum is calculated from right to left | Small rounding errors appear. Compare the difference with a small number.
Which statement does the same as `x *= y + 1;`? | `x = x * (y + 1);` | `x = x * y + 1;` ;; `x = y * x + 1;` ;; `x = (x * y) + y;` | The whole right side is calculated first.
Which range do the results of `n % 6` have for `n` that is zero or positive? | From 0 to 5 | From 1 to 6 ;; From 0 to 6 ;; From 1 to 5 | A remainder is always smaller than the divisor.
What is the value of `3 / 4`? | `0` | `0.75` ;; `1` ;; `0.0` | Both numbers are whole, so the fractional part is dropped.
What does `x++;` do for an `int` variable `x`? | It adds 1 to `x` | It adds `x` to itself ;; It prints `x` ;; It sets `x` to 1 | It is a short form of `x = x + 1;`.
""")
facts1("j12_facts", 1, "expressions in Java", r"""
+ The division of two `int` values gives an `int`
+ If one number in a division is a `double`, the result is a `double`
+ `%` gives the remainder of a division
+ A cast to `int` drops the fractional part and does not round
+ Parentheses are calculated first
+ Overflow of an `int` does not stop the program
+ `x += 3` adds 3 to the value of `x`
- The division of two `int` values gives a `double`
- `%` calculates a percentage
- `(double) (7 / 2)` is 3.5
- A cast to `int` rounds to the nearest whole number
- `+` comes before `*`, if it stands on the left
- `7 / 2 * 2` is 7
- An `int` can hold any whole number, however large it is
""")
# ---- 1.3 strings ----
def grid(w): return table(["index", *range(len(w))], [["letter", *w]])
def sub(w, a, b=None): return w[a:] if b is None else w[a:b]
@tpl("j13_sub", 1)
def _(R):
    w = R.choice(WORDS); n = len(w); a = R.randint(0, n - 4); b = R.randint(a + 2, min(n, a + 5)); one = R.random() < .35
    if one: a = max(a, 1); return prints(R, f'String s = "{w}";\nSystem.out.println(s.substring({a}));', w[a:], [w[a - 1:], w[a + 1:], w[:a], w[a]], f"The first letter has the index 0. `substring({a})` takes everything from the index {a} to the end.\n\n" + grid(w))
    return prints(R, f'String s = "{w}";\nSystem.out.println(s.substring({a}, {b}));', w[a:b], [w[a:b + 1], w[a + 1:b + 1], w[max(a - 1, 0):b], w[a + 1:b], w[a:b - 1]], f"The first letter has the index 0. `substring({a}, {b})` begins at the index {a} and stops before the index {b}, so it has {b} − {a} = {b - a} letters.\n\n" + grid(w))
@tpl("j13_idx", 1)
def _(R):
    w = R.choice(WORDS); n = len(w); f = R.randrange(3)
    if f == 0: c = R.choice(w); v = w.index(c); tx = f"The first “{c}” stands at the index {v}. Counting begins at 0."
    elif f == 1: k = R.randint(0, n - 3); c = w[k:k + R.randint(2, 3)]; v = w.index(c); tx = f"“{c}” begins at the index {v}. `indexOf` gives the place of its first letter."
    else: c = R.choice([x for x in "bcdfgklmnprstvwz" if x not in w]); v = -1; tx = f"There is no “{c}” in the word. Then `indexOf` gives −1."
    return prints(R, f'String s = "{w}";\nSystem.out.println(s.indexOf("{c}"));', v, [v + 1, v + len(c) - 1 if len(c) > 1 else v - 1 if v else None, n - v if v >= 0 else 0, w.rfind(c) if w.rfind(c) != v else None, n if v < 0 else -1, 1 if v < 0 else None], tx + "\n\n" + grid(w))
@tpl("j13_nest", 2)
def _(R):
    w = R.choice(WORDS); n = len(w); k = R.randint(2, n - 3); c = w[k]; i = w.index(c); f = R.randrange(5)
    if i < 1 or i > n - 3: return None
    a, b = R.randint(1, 3), R.randint(n - 3, n - 1); e, v, wr, y = [(f's.substring(s.indexOf("{c}"))', w[i:], [w[i + 1:], w[:i], w[:i + 1], w[i - 1:]], f"`indexOf` gives {i}, and the word is taken from the index {i} to the end."),
     (f's.substring(0, s.indexOf("{c}"))', w[:i], [w[:i + 1], w[i:], w[1:i], w[:i - 1]], f"`indexOf` gives {i}. The part stops before this index, so “{c}” is not in it."),
     (f's.substring(s.indexOf("{c}") + 1)', w[i + 1:], [w[i:], w[i + 2:], w[:i + 1], w[:i]], f"`indexOf` gives {i}. The part begins one place after it."),
     (f"s.substring({b}) + s.substring(0, {a})", w[b:] + w[:a], [w[:a] + w[b:], w[b:] + w[:a + 1], w[b - 1:] + w[:a], w[b:] + w[a:]], f"The first part is “{w[b:]}”, and the second one is “{w[:a]}”. They are joined in this order."),
     (f"s.substring(s.length() - {a}) + s.substring(0, 2)", w[n - a:] + w[:2], [w[n - a - 1:] + w[:2], w[:2] + w[n - a:], w[n - a:] + w[:3], w[a:] + w[:2]], f"The length is {n}, so the first part begins at the index {n} − {a} = {n - a}: “{w[n - a:]}”. Then “{w[:2]}” is joined to it.")][f]
    return prints(R, f'String s = "{w}";\nSystem.out.println({e});', v, wr, y + "\n\n" + grid(w))
@tpl("j13_cmp", 2)
def _(R):
    P = "apple apply; banana band; cat catalog; dog door; east west; fish fist; game gate; hat heart; ice icon; jam jar; king kite; lake lamp; map mat; night nine; open orange; pan pear; rain road; sea ski; star stone; tea ten; car card; sun sunday; Zoo apple; Tree tea".split("; "); a, b = R.choice(P).split(); s = R.random()
    if s < .45: a, b = b, a
    elif s > .88: b = a
    i = 0 if a < b else 1 if a == b else 2; o_ = ["A negative number", "Zero", "A positive number", "Nothing, because the line does not compile"]; CHK.append(([], f'int r = "{a}".compareTo("{b}");\nSystem.out.print(r < 0 ? 0 : r == 0 ? 1 : 2);', "eq", str(i), {}))
    d = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), None); why = "The two words are the same, so the result is 0." if a == b else (f"The first different letters are “{a[d]}” and “{b[d]}”. " + (f"“{a[d]}” comes earlier" if a < b else f"“{a[d]}” comes later") + (", because all capital letters stand before the small ones." if a[d].isupper() != b[d].isupper() else ".") if d is not None else f"One word is the beginning of the other, and the shorter one comes first.") + ("" if a == b else f" So “{a}” stands {'before' if a < b else 'after'} “{b}”, and the result is {'negative' if a < b else 'positive'}.")
    return fixed(f'What does this expression give?\n\n{J(chr(34) + a + chr(34) + ".compareTo(" + chr(34) + b + chr(34) + ")")}', o_, i, why)
@tpl("j13_eq", 2)
def _(R):
    a, b = R.sample(WORDS, 2); x = f'"{a}"'; f = R.randrange(4); k = R.randint(2, 4)
    ln, v, y = [([f"String a = {x};", f"String b = new String({x});"], (False, True), "`new` makes a second object, so the two addresses differ and `==` gives `false`. `equals` compares the letters, and they are the same."),
     ([f"String a = {x};", f"String b = {x}.substring(0, {k});"], (False, False), f"`b` is “{a[:k]}”. It is another object with other letters, so both comparisons give `false`."),
     ([f"String a = new String({x});", "String b = a;"], (True, True), "`b = a` copies the address. Both variables refer to one object, so both comparisons give `true`."),
     ([f"String a = new String({x});", f"String b = new String({x});", "String c = b;"], (False, True), "There are two objects with the same letters. `==` compares the addresses and gives `false`, and `equals` compares the letters and gives `true`.")][f]
    f_ = lambda p: f"{jb(p[0])} {jb(p[1])}"; return prints(R, "\n".join(ln + ['System.out.println((a == b) + " " + a.equals(b));']), f_(v), [f_(z) for z in ((True, True), (False, True), (True, False), (False, False)) if z != v], y)
@tpl("j13_imm", 2)
def _(R):
    w, z = R.sample(WORDS, 2); k = R.randint(3, 5); f = R.randrange(3)
    ln, v, wr, y = [([f'String s = "{w}";', f"s.substring(0, {k});"], w, [w[:k], w[k:], w[:k + 1]], f"`substring` makes a new `String` and does not change `s`. The result is not stored anywhere, so `s` is still “{w}”."),
     ([f'String s = "{w}";', "String t = s;", f"s = s.substring({k});"], f"{w[k:]} {w}", [f"{w[k:]} {w[k:]}", f"{w} {w}", f"{w} {w[k:]}"], f"`s` now refers to the new text “{w[k:]}”. `t` still refers to the old one, which never changes."),
     ([f'String s = "{w}";', f's + "{z[:k]}";' if False else f'String t = s + "{z[:k]}";', "s = t.substring(1);"], f"{(w + z[:k])[1:]} {w + z[:k]}", [f"{w[1:]} {w + z[:k]}", f"{w} {w + z[:k]}", f"{(w + z[:k])[1:]} {(w + z[:k])[1:]}"], f"`t` is “{w + z[:k]}”. Then `s` refers to a new text without the first letter, and `t` does not change.")][f]
    return prints(R, "\n".join(ln + (["System.out.println(s);"] if f == 0 else ['System.out.println(s + " " + t);'])), v, wr, y)
@tpl("j13_len", 1)
def _(R):
    a, b = R.sample(WORDS, 2); k = R.randint(2, 5); f = R.randrange(4)
    e, v, wr, y = [("(a + b).length()", len(a) + len(b), [len(a) + len(b) + 1, len(a) + len(b) - 1, len(a) * 10 + len(b)], f"“{a}” has {len(a)} letters, and “{b}” has {len(b)}. The joined text has {len(a) + len(b)}."),
     ("a.length() + b.length() % 4", len(a) + len(b) % 4, [(len(a) + len(b)) % 4, len(a) % 4 + len(b), len(a) + len(b) // 4], f"The lengths are {len(a)} and {len(b)}. `%` comes first: {len(b)} % 4 gives {len(b) % 4}. The sum is {len(a) + len(b) % 4}."),
     (f"a.substring({k}).length()", len(a) - k, [len(a) - k - 1, len(a) - k + 1, k], f"“{a}” has {len(a)} letters. Without the first {k} there are {len(a)} − {k} = {len(a) - k} left."),
     ('(a + " " + b).length()', len(a) + len(b) + 1, [len(a) + len(b), len(a) + len(b) + 2, len(a) + len(b) + 3], f"{len(a)} letters, one space, and {len(b)} letters: {len(a) + len(b) + 1} characters. A space is a character too.")][f]
    return prints(R, f'String a = "{a}";\nString b = "{b}";\nSystem.out.println({e});', v, wr, y)
SX = [("the last letter of `s`", "s.substring(s.length() - 1)", ["s.substring(s.length())", "s.substring(0, s.length() - 1)", "s.substring(1)", "s.indexOf(s.length() - 1)"], lambda s: s[-1], "The last letter has the index `s.length() - 1`."), ("`s` without its last letter", "s.substring(0, s.length() - 1)", ["s.substring(0, s.length())", "s.substring(1, s.length())", "s.substring(s.length() - 1)", "s.substring(0, s.length() - 2)"], lambda s: s[:-1], "The second number is not included, so the index of the last letter has to stand there."), ("`s` without its first letter", "s.substring(1)", ["s.substring(0)", "s.substring(0, 1)", "s.substring(1, s.length() - 1)", "s.substring(2)"], lambda s: s[1:], "The second letter has the index 1."), ("`s` without its first and last letters", "s.substring(1, s.length() - 1)", ["s.substring(0, s.length() - 1)", "s.substring(1, s.length())", "s.substring(1, s.length() - 2)", "s.substring(2, s.length() - 1)"], lambda s: s[1:-1], "The part begins at the index 1 and stops before the index of the last letter."), ("the first three letters of `s`", "s.substring(0, 3)", ["s.substring(0, 2)", "s.substring(1, 3)", "s.substring(3)", "s.substring(1, 4)"], lambda s: s[:3], "Letters with the indexes 0, 1, and 2 are taken."), ("the last two letters of `s`", "s.substring(s.length() - 2)", ["s.substring(s.length() - 1)", "s.substring(2)", "s.substring(s.length() - 2, s.length() - 1)", "s.substring(0, s.length() - 2)"], lambda s: s[-2:], "The last two letters have the indexes `s.length() - 2` and `s.length() - 1`."), ("the third letter of `s`", "s.substring(2, 3)", ["s.substring(3, 4)", "s.substring(2)", "s.substring(3)", "s.substring(2, 2)"], lambda s: s[2], "The third letter has the index 2, and the part stops before the index 3."), ("`s` with its first letter moved to the end", "s.substring(1) + s.substring(0, 1)", ["s.substring(0, 1) + s.substring(1)", "s.substring(1) + s.substring(1, 2)", "s.substring(0) + s.substring(0, 1)", "s.substring(1) + s.substring(0)"], lambda s: s[1:] + s[0], "First everything from the index 1, and then the first letter."), ("the second half of `s`, which has an even number of letters", "s.substring(s.length() / 2)", ["s.substring(0, s.length() / 2)", "s.substring(s.length() / 2 + 1)", "s.substring(s.length() - 2)", "s.substring(s.length() / 2 - 1)"], lambda s: s[len(s) // 2:], "The first half has the indexes from 0 to `s.length() / 2 - 1`."), ("the letter before the last one in `s`", "s.substring(s.length() - 2, s.length() - 1)", ["s.substring(s.length() - 2)", "s.substring(s.length() - 1, s.length())", "s.substring(s.length() - 3, s.length() - 2)", "s.substring(1, s.length() - 1)"], lambda s: s[-2], "Its index is `s.length() - 2`, and the part stops before the next index.")]
@tpl("j13_pick", 2)
def _(R):
    i = R.randrange(len(SX)); n, r, w, f, y = SX[i]; ts = ["planet", "bridge", "sunday", "winter12"]; return pick(R, f"The `String` variable `s` holds a word of at least six letters. Which expression gives {n}?", r, w, 'String[] t = {' + ", ".join(f'"{t}"' for t in ts) + '};\nfor (String s : t) System.out.print((§) + ",");', "".join(f(t) + "," for t in ts), y)
@tpl("j13_exc", 3)
def _(R):
    w = R.choice(WORDS); n = len(w); pre = f'String s = "{w}";\nSystem.out.println(§);'; B = [(f"s.substring({n + 1})", f"The largest allowed index is the length, {n}."), (f"s.substring(2, {n + 1})", f"The second number can be at most the length, {n}."), (f"s.substring({R.randint(4, 6)}, 3)", "The first number must not be larger than the second."), ("s.substring(-1)", "An index cannot be negative."), (f's.substring(s.indexOf("{next(c for c in "qxzvkj" if c not in w)}"))', "The letter is not in the word, so `indexOf` gives −1, and an index cannot be negative.")]
    G = [f"s.substring({n})", f"s.substring(0, {n})", "s.substring(3, 3)", f"s.substring({n - 1})", f"s.substring(1, {n})", f's.indexOf("{next(c for c in "qxzvkj" if c not in w)}")', f"s.substring({R.randint(2, n - 2)}, {n - 1})", "s.substring(0, 1)"]; b, y = R.choice(B); g = R.sample(G, 3)
    bad([], pre.replace("§", b), "!StringIndexOutOfBoundsException"); [CHK.append(([], pre.replace("§", x), "ne", "!StringIndexOutOfBoundsException", {})) for x in g]
    return mc(f'The variable `s` holds the word "{w}", which has {n} letters. Which call causes a `StringIndexOutOfBoundsException`?', o(b), [o(x) for x in g], y + (" The other three are allowed. An empty part, as in `s.substring(3, 3)`, is allowed too." if any(", 3)" in x or x == G[0] for x in g) else " The other three are allowed."))
deckj("j13_deck", 1, """
Why should two `String` values be compared with `equals` and not with `==`? | `==` compares the addresses of the objects, and `equals` compares their letters | `==` does not compile for a `String` ;; `equals` is faster ;; `==` compares only the lengths | Two different objects can hold the same letters.
What does `s.length()` give for `String s = "";`? | 0 | 1 ;; `null` ;; An exception | The object exists, but it has no characters.
What happens when `s.length()` is called and `s` is `null`? | The program stops with a `NullPointerException` | The result is 0 ;; The result is −1 ;; The line does not compile | There is no object that could answer the call.
What does `s.indexOf("a")` give when there are several letters “a” in `s`? | The index of the first one | The index of the last one ;; The number of these letters ;; The sum of their indexes | The search goes from left to right and stops at the first match.
What does “a `String` is immutable” mean? | The letters of an existing `String` object never change | A `String` variable cannot get a new value ;; A `String` cannot be longer than 255 letters ;; A `String` cannot be joined with a number | Methods such as `substring` create new objects.
What is the index of the last character of a `String` `s`? | `s.length() - 1` | `s.length()` ;; `s.length() + 1` ;; `-1` | Counting begins at 0.
What does `"Java".equals("java")` give? | `false` | `true` ;; An exception ;; 0 | Capital and small letters are different characters.
What does `"a" + null` give for a `String` expression? | `"anull"` | `"a"` ;; An exception ;; `null` | When a text is joined with `null`, the word null is added.
What does `s.substring(2, 2)` give for a word of five letters? | An empty `String` | The third letter ;; An exception ;; `null` | The part begins at the index 2 and stops before it, so there is nothing in it.
How many characters does `s.substring(a, b)` have? | `b - a` | `b - a + 1` ;; `b` ;; `a + b` | The index `b` is not included.
""")
facts1("j13_facts", 1, "strings in Java", """
+ The first character of a `String` has the index 0
+ `substring` does not change the original `String`
+ `indexOf` gives −1 if nothing is found
+ A `String` and an `int` can be joined with `+`
+ `"b".compareTo("a")` is positive
+ Two `String` variables can refer to the same object
+ `s.substring(0, s.length())` has the same letters as `s`
- The first character of a `String` has the index 1
- `s.substring(1, 4)` has four letters
- `s.length()` is the index of the last character
- `equals` compares the addresses of two objects
- `s.substring(2);` removes the first two letters from `s`
- `indexOf` gives 0 if nothing is found
- `compareTo` gives `true` or `false`
""")
# ---- 1.4 Math ----
@tpl("j14_eval", 1)
def _(R):
    a, b, c = R.randint(2, 9), R.randint(10, 20), R.randint(2, 5); r = R.randint(3, 9); p = R.randint(2, 3); f = R.randrange(7)
    e, v, w, y = [(f"Math.abs({a} - {b}) + {c}", abs(a - b) + c, [a - b + c, abs(a - b + c), b - a - c], f"{a} − {b} = {a - b}, and its absolute value is {b - a}. Then {b - a} + {c} = {b - a + c}."),
     (f"Math.pow({c}, {p})", float(c ** p), [c ** p, float(c * p), float(p ** c)], f"{c} to the power {p} is {c ** p}. `Math.pow` always gives a `double`, so `{jd(c ** p)}` is printed."),
     (f"Math.sqrt({r * r}) + {c}", float(r + c), [r + c, float(r * r + c), round((r * r + c) ** .5, 1)], f"The square root of {r * r} is {r}. The result is a `double`: {jd(r)} + {c} = {jd(r + c)}."),
     (f"(int) Math.pow({c}, {p}) % {a + 1}", c ** p % (a + 1), [float(c ** p % (a + 1)), c ** p // (a + 1), c * p % (a + 1)], f"The power is {c ** p}, and the cast makes it an `int`. The remainder after the division by {a + 1} is {c ** p % (a + 1)}."),
     (f"Math.sqrt(Math.abs({b - r * r} - {b}))", float(r), [r, float(r * r), float(-r)], f"{b - r * r} − {b} = {-r * r}. The absolute value is {r * r}, and its square root is {jd(r)}."),
     (f"Math.pow(Math.sqrt({r * r}), {p})", float(r ** p), [float(r * p), float(r ** (p * 2)), r ** p], f"The square root is {jd(r)}, and {r} to the power {p} is {jd(r ** p)}."),
     (f"Math.abs({-b}) / {c} + Math.abs({a}.0)", float(b // c + a), [b / c + a, b // c + a, float(-b // c + a)], f"`Math.abs({-b})` is the `int` {b}, so {b} / {c} gives {b // c}. `Math.abs({a}.0)` is a `double`. The sum is {jd(b // c + a)}.")][f]
    return prints(R, f"System.out.println({e});", v, w, y)
RN = 'int lo = 1000, hi = -1000; java.util.Set<Integer> u = new java.util.HashSet<>();\nfor (int i = 0; i < 40000; i++) { int x = §; u.add(x); lo = Math.min(lo, x); hi = Math.max(hi, x); }\nSystem.out.print(lo + " " + hi + " " + u.size());'
@tpl("j14_rand", 2)
def _(R):
    lo = R.randint(1, 30); k = R.randint(4, 20); hi = lo + k - 1
    return pick(R, f"Which expression gives a random whole number from {lo} to {hi}, where both ends are possible?", f"(int) (Math.random() * {k}) + {lo}", [f"(int) (Math.random() * {hi}) + {lo}", f"(int) (Math.random() * {k - 1}) + {lo}", f"(int) Math.random() * {k} + {lo}", f"(int) (Math.random() * {lo}) + {hi}" if lo != k else f"(int) (Math.random() * {k + 1}) + {lo}"], RN, f"{lo} {hi} {k}", f"There are {hi} − {lo} + 1 = {k} possible numbers. `(int) (Math.random() * {k})` gives 0 to {k - 1}, and after {lo} is added the range is {lo} to {hi}.")
@tpl("j14_range", 2)
def _(R):
    k, m = R.randint(4, 25), R.randint(2, 20); CHK.append(([], RN.replace("§", f"(int) (Math.random() * {k}) + {m}"), "eq", f"{m} {m + k - 1} {k}", {})); t = lambda a, b: f"Any whole number from {a} to {b}"
    return mc(f"Which values can `x` have after this line?\n\n{J(f'int x = (int) (Math.random() * {k}) + {m};')}", t(m, m + k - 1), [t(m, m + k), t(m, k) if k > m + 1 else t(m + 1, m + k + 1), t(0, m + k - 1), t(m + 1, m + k)], f"`Math.random()` is at least 0.0 and always less than 1.0. The product is less than {k}, so the cast gives 0 to {k - 1}. With {m} added this is {m} to {m + k - 1}.")
@tpl("j14_rdbl", 3)
def _(R):
    k, m = R.randint(2, 12), R.randint(1, 15); t = lambda a, b, l, r: f"{'At least' if l else 'Greater than'} {a} and {'at most' if r else 'less than'} {b}"
    return mc(f"Which values can `x` have after this line?\n\n{J(f'double x = Math.random() * {k} + {m};')}", t(f"{m}.0", f"{m + k}.0", 1, 0), [t(f"{m}.0", f"{m + k}.0", 0, 1), t(f"{m}.0", f"{k}.0", 1, 0) if k > m else t("0.0", f"{m + k}.0", 1, 0), t("0.0", f"{k}.0", 1, 0), t(f"{m}.0", f"{m + k - 1}.0", 1, 0)], f"`Math.random()` can be 0.0 but never 1.0. So the product is from 0.0 up to, but not including, {k}.0, and {m} is added to it.")
@tpl("j14_prob", 2)
def _(R):
    p = R.choice([1, 2, 3, 4, 6, 7, 8, 9]); k = R.choice([5, 10, 20, 50]); f = R.randrange(3); w = R.choice(["win", "rain", "hit", "bonus", "red"]); c = [f"Math.random() < {p / 10}", f"Math.random() >= {p / 10}", f"(int) (Math.random() * {k}) < {max(1, k * p // 10)}"][f]; v = [p * 10, 100 - p * 10, max(1, k * p // 10) * 100 // k][f]
    CHK.append(([], f"int n = 0;\nfor (int i = 0; i < 200000; i++) if ({c}) n++;\nSystem.out.print(Math.abs(n / 2000.0 - {v}) < 1);", "eq", "true", {}))
    return mc(f"About how often is the word printed when this code segment runs very many times?\n\n{J(f'if ({c}) {{' + chr(10) + f'    System.out.println({chr(34)}{w}{chr(34)});' + chr(10) + '}')}", f"In {v}% of the runs", [f"In {x}% of the runs" for x in dict.fromkeys([100 - v, v + 10 if v < 90 else v - 10, v // 2 or 5, 100, 50]) if x != v], "`Math.random()` gives every value from 0.0 to 1.0 with the same chance. " + [f"It is less than {p / 10} in {p * 10}% of the runs.", f"It is at least {p / 10} in 100% − {p * 10}% = {100 - p * 10}% of the runs.", f"The cast gives {k} numbers, 0 to {k - 1}, with the same chance, and {max(1, k * p // 10)} of them fit."][f])
@tpl("j14_form", 2)
def _(R):
    F_ = [("the square root of the sum of the squares of `a` and `b`", "Math.sqrt(a * a + b * b)", ["Math.sqrt(a + b)", "Math.sqrt(a * a) + Math.sqrt(b * b)", "Math.pow(a + b, 2)", "Math.sqrt(a * 2 + b * 2)"], lambda a, b: (a * a + b * b) ** .5, "First the squares are added, and the root is taken from the whole sum."), ("the distance between the points `a` and `b` on a number line", "Math.abs(a - b)", ["a - b", "Math.abs(a) - Math.abs(b)", "Math.abs(a + b)", "b - a"], lambda a, b: abs(a - b), "A distance is never negative, so the absolute value of the difference is taken."), ("the cube of the sum of `a` and `b`", "Math.pow(a + b, 3)", ["Math.pow(a, 3) + Math.pow(b, 3)", "Math.pow(3, a + b)", "(a + b) * 3", "a + Math.pow(b, 3)"], lambda a, b: float((a + b) ** 3), "The sum is the base, and 3 is the exponent. The base stands first in `Math.pow`."), ("the area of a circle with the diameter `a`, divided by `b`", "Math.PI * Math.pow(a / 2.0, 2) / b", ["Math.PI * Math.pow(a, 2) / b", "Math.PI * a / 2.0 / b", "Math.pow(Math.PI * a / 2.0, 2) / b", "2 * Math.PI * a / b"], lambda a, b: 3.141592653589793 * (a / 2.0) ** 2 / b, "The radius is half of the diameter. Only the radius is squared."), ("the larger one of the distances of `a` and of `b` from zero", "Math.max(Math.abs(a), Math.abs(b))", ["Math.abs(Math.max(a, b))", "Math.max(a, b)", "Math.abs(a + b)", "Math.abs(a) + Math.abs(b)"], lambda a, b: max(abs(a), abs(b)), "The distance from zero is the absolute value. Both values are taken before they are compared."), ("the length of the side of a square with the area `a * b`", "Math.sqrt(a * b)", ["Math.pow(a * b, 2)", "a * b / 2.0", "Math.sqrt(a) * b", "Math.sqrt(a + b)"], lambda a, b: abs(a * b) ** .5, "The side is the square root of the area.")]
    i = R.randrange(len(F_)); n, r, w, f, y = F_[i]; ps = [(3, 4), (7, 2)] if i in (3, 5) else [(3, 4), (7, -2), (-6, 1)]; t = R.choice(["int", "double"])
    return pick(R, f"The variables `a` and `b` have the type `{t}`. Which expression gives {n}?", r, w, "".join(f"{{ {t} a = {a}; {t} b = {b}; System.out.print(Math.abs((§) - ({f(a, b)})) < 0.0001); }}\n" for a, b in ps), "true" * len(ps), y, key=f"form{i}{t}")
MG = ["double a = Math.sqrt(16);", "int b = (int) Math.pow(2, 5);", "int c = Math.abs(-7);", "double d = Math.abs(-7);", "double e = Math.pow(2, 3) + 1;", "double f = Math.random();", "int g = (int) (Math.random() * 6) + 1;", "double h = Math.abs(-2.5);", "int k = (int) Math.sqrt(10);", "double m = 3 * Math.sqrt(4);", "boolean n = Math.sqrt(9) == 3;", 'String p = "" + Math.pow(2, 2);']
MB = [("int a = Math.sqrt(16);", "`Math.sqrt` gives a `double`, and a cast is needed."), ("int b = Math.pow(2, 5);", "`Math.pow` gives a `double`, and a cast is needed."), ("int c = Math.abs(-7.0);", "the absolute value of a `double` is a `double`."), ("int d = Math.random() * 6;", "the product is a `double`, and a cast is needed."), ("double e = Math.sqrt();", "`Math.sqrt` needs one number in the parentheses."), ("double f = Math.pow(3);", "`Math.pow` needs two numbers."), ('double g = Math.sqrt("9");', "a text in quotes is not a number."), ("double h = Math.random(6);", "`Math.random` takes nothing in the parentheses."), ("Math m = new Math();", "no objects of the class `Math` can be made."), ("double k = sqrt(16);", "the name of the class is missing: `Math.sqrt(16)`."), ("int n = (int) Math.pow(2, 3) + 0.5;", "the cast belongs only to the power, and the sum is a `double`."), ("String p = Math.abs(-4);", "a number is not a `String`.")]
@tpl("j14_type", 1)
def _(R): return compiles(R, MG, MB)
deckj("j14_deck", 1, """
How are the methods of the class `Math` called? | With the name of the class, as in `Math.abs(x)` | With an object, as in `new Math().abs(x)` ;; Without any name, as in `abs(x)` ;; With the name of a variable, as in `x.abs()` | They are static (class) methods, so no object is needed.
Which values can `Math.random()` return? | From 0.0 up to, but not including, 1.0 | From 0.0 to 1.0, both included ;; Only 0 and 1 ;; Any `double` | 1.0 is never returned.
Which type does `Math.pow(2, 3)` return? | `double` | `int` ;; `boolean` ;; `String` | The result is 8.0.
What does `Math.abs(-8)` return? | The `int` value 8 | The `double` value 8.0 ;; −8 ;; The `boolean` value `true` | There are two versions of `abs`, and the one for `int` returns an `int`.
Why does `(int) Math.random() * 10` always give 0? | The cast is applied to `Math.random()` before the multiplication | `Math.random()` always returns 0.0 ;; The product is too small ;; `Math.random()` needs a number in the parentheses | A number less than 1 becomes 0, and 0 × 10 = 0. Parentheses around the product are needed.
How can a program simulate one throw of a die with six sides? | `(int) (Math.random() * 6) + 1` | `(int) (Math.random() * 7)` ;; `(int) (Math.random() * 5) + 1` ;; `Math.random() * 6 + 1` | Six numbers are needed, 0 to 5, and 1 is added.
What is an API? | A description of the classes and methods that other programmers can use | A program that finds errors ;; A kind of variable ;; A list of all users of a program | It says what each method needs and what it returns, and not how it works inside.
Which call gives the value 3.0? | `Math.sqrt(9)` | `Math.pow(3, 3)` ;; `Math.abs(-3)` ;; `Math.sqrt(3)` | `Math.abs(-3)` gives the `int` 3 and not 3.0.
""")
facts1("j14_facts", 1, "the class `Math`", """
+ `Math.sqrt(25)` returns 5.0
+ `Math.random()` never returns 1.0
+ `Math.abs(-3.5)` returns a `double`
+ The first number in `Math.pow` is the base
+ `(int) (Math.random() * 10)` can be 0
+ The result of one call can be used as an argument of another call
+ The methods of `Math` are called without an object
- `Math.sqrt(25)` returns the `int` 5
- `Math.random()` returns a whole number
- `Math.pow(2, 5)` is equal to 10.0
- `(int) (Math.random() * 10)` can be 10
- `Math.abs(x)` changes the value of `x` itself
- `Math.pow(3, 2)` is equal to 8.0
- An object of the class `Math` is needed for `Math.abs`
""")
# ---- 1.5 calling methods ----
ARG = {"int": ["4", "n", "3 + 2", "-7", "10 % 3"], "double": ["2.5", "d", "1.0", "n / 2.0", "-0.4"], "String": ['"pen"', "s", '"" + n', 's + "!"'], "boolean": ["true", "n > 3", "false", "d < 1.5"]}
MN_ = ["calc", "send", "mark", "build", "check", "update", "show", "plan", "draw", "select"]
@tpl("j15_sig", 1)
def _(R):
    k = R.choice([2, 2, 3]); ts = [R.choice(list(ARG)) for _ in range(k)]
    if len(set(ts)) < 2: return None
    nm = R.choice(MN_); hd = f"public static void {nm}(" + ", ".join(f"{t} {v}" for t, v in zip(ts, "abc")) + ")"; a = lambda l: f"{nm}({', '.join(l)})"; ok = [R.choice(ARG[t]) for t in ts]; g, b = [], []
    for _ in range(9):
        x = [R.choice(ARG["int" if t == "double" and R.random() < .5 else t]) for t in ts]; g += [a(x)] if a(x) not in g else []
    def spoil():
        x = [R.choice(ARG[t]) for t in ts]; z = R.randrange(4)
        if z == 0 and k > 1: x.pop(R.randrange(k)); return a(x), f"it has {len(x)} argument{'s' if len(x) > 1 else ''}, and the method needs {k}."
        if z == 1: x.append("1"); return a(x), f"it has {len(x)} arguments, and the method needs {k}."
        i = R.randrange(k); t = R.choice([u for u in ARG if u != ts[i] and not (ts[i] == "double" and u == "int")]); x[i] = R.choice(ARG[t]); return a(x), f"`{x[i]}` has the type `{t}`, and the parameter `{'abc'[i]}` needs `{ts[i]}`" + (" (a `double` does not fit into an `int`)." if (t, ts[i]) == ("double", "int") else ".")
    for _ in range(9):
        z = spoil(); b += [z] if z[0] not in [q[0] for q in b] else []
    return compiles(R, g, b, what="call", stem=f"A method has this header:\n\n{J(hd)}\n\nThe variables `n` (`int`), `d` (`double`), and `s` (`String`) have values.", decl=(), tail="int n = 5; double d = 2.0; String s = \"ab\";\nnew Object() { " + hd.replace("public static ", "") + " { }\nvoid go() { §; } }.go();") if len(g) >= 3 and len(b) >= 3 else None
@tpl("j15_nest", 2)
def _(R):
    a, b, c, x = R.randint(2, 4), R.randint(1, 6), R.randint(2, 5), R.randint(2, 9); f, g = R.choice([("first", "second"), ("grow", "cut"), ("f", "g"), ("up", "down")]); o1, o2 = R.choice([("*", "+"), ("+", "*"), ("*", "-")]); F1 = lambda n: eval(f"n {o1} {a} {o2} {b}"); G1 = lambda n: n * n - c if z else n % (c + 2) + 1
    z = R.random() < .5; d = [f"public static int {f}(int n) {{\n    return n {o1} {a} {o2} {b};\n}}", f"public static int {g}(int n) {{\n    return {f'n * n - {c}' if z else f'n % {c + 2} + 1'};\n}}"]; k = R.randrange(3)
    e, v, w, y = [(f"{f}({g}({x}))", F1(G1(x)), [G1(F1(x)), F1(x), G1(x), F1(x) + G1(x)], f"The inner call is first: `{g}({x})` returns {G1(x)}. Then `{f}({G1(x)})` returns {F1(G1(x))}."), (f"{g}({f}({x}))", G1(F1(x)), [F1(G1(x)), F1(x), G1(x), F1(x) + G1(x)], f"The inner call is first: `{f}({x})` returns {F1(x)}. Then `{g}({F1(x)})` returns {G1(F1(x))}."), (f"{f}({x}) - {g}({x})", F1(x) - G1(x), [G1(x) - F1(x), F1(x) + G1(x), F1(G1(x))], f"`{f}({x})` returns {F1(x)}, and `{g}({x})` returns {G1(x)}. The difference is {F1(x) - G1(x)}.")][k]
    return prints(R, f"System.out.println({e});", v, w, y, decl=d)
@tpl("j15_order", 2)
def _(R):
    a, b, c, d_ = R.sample(["A", "B", "C", "D", "E", "F", "K", "M", "X", "Z"], 4); m1, m2 = R.choice([("one", "two"), ("start", "finish"), ("hello", "bye"), ("open", "close")]); f = R.randrange(4)
    d = [f'public static void {m1}() {{\n    System.out.print("{a}");\n    {m2}();\n    System.out.print("{b}");\n}}' if f % 2 == 0 else f'public static void {m1}() {{\n    {m2}();\n    System.out.print("{a}");\n    System.out.print("{b}");\n}}', f'public static void {m2}() {{\n    System.out.print("{c}");\n}}']; M1 = a + c + b if f % 2 == 0 else c + a + b
    cd, v = [(f'{m1}();\nSystem.out.print("{d_}");\n{m2}();', M1 + d_ + c), (f'System.out.print("{d_}");\n{m2}();\n{m1}();', d_ + c + M1), (f'{m2}();\n{m1}();\nSystem.out.print("{d_}");', c + M1 + d_), (f"{m1}();\n{m1}();", M1 + M1)][f]
    return prints(R, cd, v, [v.replace(a + c + b, a + b + c) if f % 2 == 0 else v.replace(c + a + b, a + b + c), v.replace(c, ""), v[::-1], "".join(sorted(v)), a + b + c + d_], f"A call runs the whole body of the method, and then the program goes on with the next line after the call. `{m1}()` prints {M1}, and `{m2}()` prints {c}.", decl=d)
OB = [("Lamp", "int watts", "60", [("void turnOn()", "Turns the lamp on"), ("boolean isOn()", "Returns whether the lamp is on")], "turnOn", "isOn", "boolean", "private boolean on; public Lamp(int w) { } public void turnOn() { on = true; } public boolean isOn() { return on; }", "true"), ("Account", "String owner", '"Mia"', [("void deposit(int sum)", "Adds the sum to the balance"), ("int getBalance()", "Returns the balance")], "deposit(50)", "getBalance", "int", "private int b; public Account(String o) { } public void deposit(int s) { b += s; } public int getBalance() { return b; }", "50"), ("Robot", "double speed", "1.5", [("void move(int meters)", "Moves the robot forward"), ("int getPosition()", "Returns the distance from the start")], "move(8)", "getPosition", "int", "private int p; public Robot(double s) { } public void move(int m) { p += m; } public int getPosition() { return p; }", "8"), ("Ticket", "int seat", "12", [("void sell()", "Marks the ticket as sold"), ("boolean isSold()", "Returns whether the ticket is sold")], "sell", "isSold", "boolean", "private boolean s; public Ticket(int n) { } public void sell() { s = true; } public boolean isSold() { return s; }", "true"), ("Plant", "String name", '"rose"', [("void water(double liters)", "Gives water to the plant"), ("double getWater()", "Returns all the water that was given")], "water(0.5)", "getWater", "double", "private double w; public Plant(String n) { } public void water(double x) { w += x; } public double getWater() { return w; }", "0.5"), ("Timer", "int seconds", "30", [("void tick()", "Takes one second away"), ("int getLeft()", "Returns the seconds that are left")], "tick", "getLeft", "int", "private int s; public Timer(int n) { s = n; } public void tick() { s--; } public int getLeft() { return s; }", "29")]
@tpl("j15_obj", 2)
def _(R):
    i = R.randrange(len(OB)); C, pr_, arg, ms, act, get, t, body, want = OB[i]; v = R.choice(["x", "item", "my" + C]); act = act if "(" in act else act + "()"; f = R.randrange(2); hid = f"class {C} {{ {body} }}"
    st = f"The class `{C}` has this constructor and these methods.\n\n" + table(["header", "what it does"], [[f"`{C}({pr_})`", "Makes an object"]] + [[f"`{h}`", x] for h, x in ms])
    if f == 0: return pick(R, st + "\n\nWhich code segment makes an object, uses it, and prints the result?", f"{C} {v} = new {C}({arg});\n{v}.{act};\nSystem.out.print({v}.{get}());", [f"{C} {v} = {C}({arg});\n{v}.{act};\nSystem.out.print({v}.{get}());", f"{C} {v} = new {C}({arg});\n{C}.{act};\nSystem.out.print({C}.{get}());", f"{C} {v} = new {C}();\n{v}.{act};\nSystem.out.print({v}.{get}());", f"{C} {v} = new {C}({arg});\nSystem.out.print({v}.{act});", f"new {C} {v} = {C}({arg});\n{v}.{act};\nSystem.out.print({v}.{get}());"], "§", want, f"An object is made with `new` and an argument for the constructor. Its methods are called with the name of the variable and a dot. `{act}` returns nothing, so it cannot be printed.", hid=hid, key=f"obj{i}{v}")
    return pick(R, st + f"\n\nThe variable `{v}` refers to an object of this class. Which line compiles?", f"{t} r = {v}.{get}();", [f"{t} r = {C}.{get}();", f"{t} r = {v}.{get};", f"{t} r = {v}.{act};", f"{t} r = {get}({v});", f"{t} r = {get}();"], f"{C} {v} = new {C}({arg});\n{v}.{act};\n§\nSystem.out.print(r);", want, f"The method belongs to an object, so the name of the variable and a dot stand before it, and parentheses are needed even without arguments. `{act}` is `void` and gives no value.", hid=hid, key=f"obl{i}{v}")
CNT = "public class Counter {\n    private int value;\n    public Counter(int start) { value = start; }\n    public void add(int n) { value += n; }\n    public int get() { return value; }\n}"
@tpl("j15_alias", 3)
def _(R):
    a, b, c, e = R.randint(2, 9), R.randint(10, 20), R.randint(1, 6), R.randint(1, 6); f = R.randrange(3)
    cd, v, w, y = [(f"Counter p = new Counter({a});\nCounter q = p;\nq.add({c});\np.add({e});", (a + c + e,) * 2, [(a + e, a + c), (a, a + c), (a + e, a + c + e)], f"`q = p` copies the address and makes no new object. Both calls change the same object: {a} + {c} + {e} = {a + c + e}."),
     (f"Counter p = new Counter({a});\nCounter q = new Counter({b});\np.add({c});\nq = p;\nq.add({e});", (a + c + e,) * 2, [(a + c, b + e), (a + c, a + c + e), (a + c + e, b + e), (a + c, a + e)], f"After `q = p` both variables refer to the first object. It has {a} + {c} = {a + c}, and then {e} is added."),
     (f"Counter p = new Counter({a});\nCounter q = new Counter({a});\np.add({c});\nq.add({e});\nq.add({c});", (a + c, a + e + c), [(a + e + 2 * c,) * 2, (a + c, a + e), (a + c, a + c)], f"`new` is used twice, so there are two objects. The first one gets {c}, and the second one gets {e} and {c}.")][f]
    g = lambda z: f"{z[0]} {z[1]}"; return prints(R, cd + '\nSystem.out.println(p.get() + " " + q.get());', g(v), [g(z) for z in w], y, decl=CNT)
@tpl("j15_null", 2)
def _(R):
    w = R.choice(WORDS); k = R.randint(1, 4); f = R.randrange(3); Q = [(f'String a = "{w}";\nString b = null;', "b.length()", ["a.length()", "a == b", "a.equals(b)", 'a + b', "b == null"]), (f'String a = null;\nString b = "{w}";', 'a.equals("x")', ['"x".equals(a)', "a == null", "b.length()", 'b + a', f"b.substring({k})"]), (f'String a = null;\nString b = "{w}";', f"a.substring({k})", ["a == b", "b.equals(a)", f"b.substring({k})", "a + b", "b.length()"])][f]
    g = R.sample(Q[2], 3); bad([], f"{Q[0]}\nSystem.out.println({Q[1]});", "!NullPointerException"); [CHK.append(([], f"{Q[0]}\nSystem.out.println({x});", "ne", "!NullPointerException", {})) for x in g]
    return mc(f"Which expression causes a `NullPointerException` after these lines?\n\n{J(Q[0])}", o(Q[1]), [o(x) for x in g], f"`{Q[1][0]}` is `null`, so there is no object whose method could be called. A comparison with `null`, `+`, and the use of `null` as an argument of `equals` are allowed.")
deckj("j15_deck", 1, """
What is a constructor? | A part of a class that makes and prepares a new object | A method that deletes an object ;; A variable that holds an object ;; A file with the code of a class | It has the name of the class and is called with `new`.
What does the word `void` in the header of a method mean? | The method returns no value | The method has no parameters ;; The method does nothing ;; The method cannot be called twice | Such a call stands alone in a statement.
What is the difference between an argument and a parameter? | A parameter is a variable in the header, and an argument is the value in the call | An argument is always a number, and a parameter is a text ;; A parameter belongs to `void` methods only ;; There is no difference | At the call each parameter gets a copy of its argument.
What does a variable of a class type hold? | The address (reference) of an object, or `null` | The whole object with all its data ;; The name of the class as a text ;; Only a number | That is why two variables can refer to one object.
What are overloaded methods? | Methods with the same name and different lists of parameters | Methods that are too long ;; Methods that call themselves ;; Methods with the same name and the same parameters | Java chooses the version by the types and the number of the arguments.
What does a precondition of a method say? | What has to be true before the call, so that the method works correctly | What the method prints ;; How fast the method is ;; Which methods are called next | The method does not have to check it.
What is a class, compared with an object? | A class is a plan, and an object is one thing that was made by this plan | A class is made from an object with `new` ;; A class can exist only once, and an object never ;; There is no difference | Many objects can be made from one class.
How is an instance method called? | On an object, as in `dog.bark()` | On a class only, as in `Dog.bark()` ;; With `new`, as in `new bark()` ;; Without parentheses, as in `dog.bark` | The object before the dot is the one whose data the method uses.
What does `new Dog("Rex")` return? | A reference to a new object of the class `Dog` | The text `"Rex"` ;; `true` if the dog was made ;; Nothing | This reference is usually stored in a variable.
A method returns an `int`, and the call stands alone: `count();`. What happens to the result? | It is lost, and the program goes on | It is printed ;; The program does not compile ;; It is stored in the last variable | To keep the result, assign it or use it in an expression.
""")
facts1("j15_facts", 1, "methods and objects", """
+ The arguments must stand in the same order as the parameters
+ An `int` can be passed to a parameter of the type `double`
+ A method can be called many times with different arguments
+ After `b = a` two reference variables refer to one object
+ A call of a method that returns a value can be a part of an expression
+ A `void` method can print something
+ Every `new` makes another object
- A `double` can be passed to a parameter of the type `int` without a cast
- The names of the arguments must be the same as the names of the parameters
- A `void` method returns 0
- `b = a` makes a copy of the object that `a` refers to
- The parentheses can be left out if a method has no parameters
- A method can be called only from the class in which it stands
- A call on a variable that is `null` returns `null`
""")
from .java import jtrace, jrun
def swap_(s, pairs):
    for a, b in pairs: assert a in s, (a, s); s = s.replace(a, b, 1)
    return s
def go(R, code, why, muts=(), wrong=(), watch="", decl=(), loop=1, rows=9, files=None, hid="", **kw):
    """Like prints, but the small interpreter finds the output. `muts`: typical mistakes, as replacements in the code or in the
    declarations; they give the wrong choices. `watch`: variables for a table of the loop with the number `loop`."""
    code = ded(code); decl = [ded(d) for d in ([decl] if isinstance(decl, str) else decl)]; h = [ded(hid)] if hid else []; out, tr = jtrace(code, decl + h, files)
    if out.startswith("!") or "\n!" in out: return None
    w = [js(x) for x in wrong if x is not None]
    for m in muts:
        m = [m] if isinstance(m[0], str) else m; c, d = code, decl
        for a, b in m:
            assert a in c or any(a in x for x in d), (a, code); 
            if a in c: c = c.replace(a, b, 1)
            else: d = [x.replace(a, b, 1) for x in d]
        r = jrun(c, d + h, files)
        if not (r.startswith("!") or "\n!" in r) and len(r) < 200: w.append(r)
    w = [x for x in w if x.strip() != out.strip()]
    if watch:
        v = watch.split(); rs = [(n, [js(l["v_" + x]) for x in v]) for n, (k, l) in enumerate([t for t in tr if t[0] == loop], 1) if all("v_" + x in l for x in v)]
        if 0 < len(rs) <= rows: why += "\n\n" + table(["pass", *[f"`{x}`" for x in v]], [[n, *r] for n, r in rs])
    return prints(R, code, out.rstrip("\n"), [x.rstrip("\n") for x in w], why, decl=decl, files=files, hid=hid, **kw)
