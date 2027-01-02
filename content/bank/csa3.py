"""AP Computer Science A, unit 3: class creation."""
from .core import *
from .bio_ap import facts1, terms1
from .csa import *

CITY = ["Oslo", "Lima", "Cairo", "Seoul", "Paris", "Almaty", "Tokyo", "Quito"]
# class, text field and its values, number field, a method that adds, a method that takes away
TH = [("Player", "name", NM, "score", "addPoints", "losePoints"), ("Tank", "color", ["red", "blue", "green", "white"], "liters", "fill", "drain"), ("Book", "title", ["Dune", "Emma", "Hobbit", "Ulysses"], "pages", "addPages", "cutPages"), ("Phone", "model", ["X1", "S20", "N9", "P7"], "battery", "charge", "use"), ("Runner", "name", NM, "meters", "run", "goBack"), ("Bus", "route", ["A5", "B7", "C12", "D3"], "riders", "board", "leave"), ("Garden", "owner", NM, "trees", "plant", "cut"), ("Wallet", "owner", NM, "coins", "earn", "spend"), ("Robot", "model", ["R2", "K9", "Z4", "V8"], "steps", "walk", "stepBack"), ("Team", "city", CITY, "goals", "score", "cancel"), ("Store", "city", CITY, "boxes", "receive", "ship"), ("Cloud", "label", ["first", "main", "north", "top"], "drops", "grow", "rain")]
def th(R): C, s, sv, n, a, t = R.choice(TH); return C, s, R.sample(sv, 2), n, a, t
def G(x): return "get" + x[0].upper() + x[1:]
def ind(s, k=1): return "\n".join("    " * k + l if l else l for l in s.split("\n"))
def cls(C, *parts): return f"public class {C} {{\n" + "\n\n".join(ind(p) for p in parts) + "\n}"
def getter(t, n): return f"public {t} {G(n)}() {{\n    return {n};\n}}"

# ---- 3.1 constructors ----
@tpl("j31_pick", 1)
def _(R):
    C, s, v, n, *_ = th(R); k = R.randint(2, 60); a, b = R.choice([("a", "b"), (s[0], n[0]) if s[0] != n[0] else ("a", "b"), ("first", "second")]); sm = R.random() < .5; d = cls(C, f"private String {s};\nprivate int {n};", "§", getter("String", s), getter("int", n))
    r = f"public {C}(String {s}, int {n}) {{\n    this.{s} = {s};\n    this.{n} = {n};\n}}" if sm else f"public {C}(String {a}, int {b}) {{\n    {s} = {a};\n    {n} = {b};\n}}"
    w = [f"public {C}(String {s}, int {n}) {{\n    {s} = {s};\n    {n} = {n};\n}}", f"public {C}(String {a}, int {b}) {{\n    {a} = {s};\n    {b} = {n};\n}}", f"public {C}(String {a}, int {b}) {{\n    String {s} = {a};\n    int {n} = {b};\n}}", f"public void {C}(String {a}, int {b}) {{\n    {s} = {a};\n    {n} = {b};\n}}", f"public {C}(String {s}, int {n}) {{\n    {s} = this.{s};\n    {n} = this.{n};\n}}"]; w = R.sample(w, 3); show = d.replace("§", "/* constructor */"); stem = f"Which constructor stores both arguments in the instance variables of this class?\n\n{J(show)}"
    return pick(R, stem, r, w, f'{C} x = new {C}("{v[0]}", {k});\nSystem.out.print(x.{G(s)}() + " " + x.{G(n)}());', f"{v[0]} {k}", ("The parameters have the same names as the instance variables, so `this.` is needed to reach the instance variables." if sm else "The values have to go from the parameters to the instance variables, so the instance variables stand on the left.") + " A constructor has no return type, and a second declaration inside of it would only make local variables.", hid=d, key=f"con{C}{a}{sm}{sorted(w)}")
@tpl("j31_two", 1)
def _(R):
    C, s, v, n, a, t = th(R); k, z = R.randint(2, 50), R.choice([0, 1, 5, 10, 100]); o_ = R.choice(["none", "new", "unknown"]); d = cls(C, f"private String {s};\nprivate int {n};", f"public {C}() {{\n    {s} = \"{o_}\";\n    {n} = {z};\n}}", f"public {C}(String x) {{\n    {s} = x;\n    {n} = {k};\n}}", f"public String info() {{\n    return {s} + \" \" + {n};\n}}"); f = R.randrange(2)
    return go(R, f'{C} p = new {C}({"" if f else chr(34) + v[0] + chr(34)});\n{C} q = new {C}({chr(34) + v[1] + chr(34) if f else ""});\nSystem.out.println(p.info() + ", " + q.info());', f"Java chooses the constructor by the arguments. `new {C}()` uses the first one, and `new {C}(\"…\")` uses the second one.", decl=d, wrong=[f"{x} {y}, {p} {q}" for x, y, p, q in ((o_, z, o_, z), (v[1], k, o_, z), (o_, z, v[0], k), (v[0], z, v[1], k), (v[0], k, v[1], z), (v[1], z, o_, k))])
@tpl("j31_default", 2)
def _(R):
    C, s, v, n, *_ = th(R); k = R.randint(2, 60); f = R.randrange(3); e = R.choice(["open", "active", "ready", "full"]); d = cls(C, f"private String {s};\nprivate int {n};\nprivate boolean {e};", [f"public {C}(String x) {{\n    {s} = x;\n}}", f"public {C}(int x) {{\n    {n} = x;\n}}", f"public {C}() {{\n}}"][f], f"public void show() {{\n    System.out.print({s} + \" \" + {n} + \" \" + {e});\n}}")
    return go(R, f'{C} a = new {C}({[chr(34) + v[0] + chr(34), k, ""][f]});\na.show();', "Instance variables without a value of their own get default values: 0 for `int`, `false` for `boolean`, and `null` for a `String`.", decl=d, wrong=[" ".join(x) for x in ((v[0], str(k), "true"), ("null", "null", "null"), ("", "0", "false"), (v[0] if f == 0 else "null", "1" if f != 1 else str(k), "false"), (v[0] if f == 0 else "null", "0" if f != 1 else str(k), "true"), ("null", "0", "false"), (v[0], "null", "false"))])
@tpl("j31_shadow", 3)
def _(R):
    C, s, v, n, *_ = th(R); k = R.randint(2, 60); z = R.randint(1, 20); f = R.randrange(4); b = [(f"{s} = {s};", f"this.{n} = {n};", ("null", k)), (f"this.{s} = {s};", f"{n} = {n};", (v[0], z)), (f"this.{s} = {s};", f"int {n}2 = {n};", (v[0], z)), (f"{s} = {s};", f"{n} = {n};", ("null", z))][f]; d = cls(C, f"private String {s};\nprivate int {n} = {z};", f"public {C}(String {s}, int {n}) {{\n    {b[0]}\n    {b[1]}\n}}", f"public String toString() {{\n    return this.{s} + \" \" + this.{n};\n}}")
    return go(R, f'{C} a = new {C}("{v[0]}", {k});\nSystem.out.println(a);', "Inside of the constructor the names without `this.` mean the parameters. " + ("An assignment of a parameter to itself changes nothing in the object, so the instance variable keeps its first value." if f != 2 else f"`{n}2` is only a local variable, so the instance variable `{n}` keeps its first value."), decl=d, wrong=[f"{x} {y}" for x, y in ((v[0], k), ("null", k), (v[0], z), ("null", z), (v[0], 0), ("null", 0))])
@tpl("j31_call", 1)
def _(R):
    C, s, v, n, *_ = th(R); k = R.randint(2, 60); two = R.random() < .5; d = cls(C, f"private String {s};\nprivate {'double' if two else 'int'} {n};", f"public {C}(String a) {{\n    {s} = a;\n}}", f"public {C}(String a, {'double' if two else 'int'} b) {{\n    {s} = a;\n    {n} = b;\n}}"); q = lambda x: f'"{x}"'
    g = [f"{C} x = new {C}({q(v[0])});", f"{C} x = new {C}({q(v[1])}, {k});", f"{C} x = new {C}({q(v[0])} + {k});", f"{C} x = new {C}({q(v[1])}, {k} / 2);", f"{C} x = null;"] + ([f"{C} x = new {C}({q(v[0])}, {k}.5);"] if two else [])
    b = [(f"{C} x = new {C}();", "there is no constructor without parameters."), (f"{C} x = new {C}({k}, {q(v[0])});", "the arguments stand in a wrong order."), (f"{C} x = {C}({q(v[0])});", "the word `new` is missing."), (f"{C} x = new {C}({k});", "no constructor takes one number."), (f"{C} x = new {C}({q(v[1])}, {q(str(k))});", "the second argument has to be a number."), (f"{C} x = new {C}({q(v[1])}, {k}, 1);", "no constructor takes three arguments.")] + ([] if two else [(f"{C} x = new {C}({q(v[0])}, {k}.5);", "a `double` does not fit into an `int`.")])
    return compiles(R, g, b, decl=d)
@tpl("j31_guard", 2)
def _(R):
    C, s, v, n, *_ = th(R); m = R.choice([10, 20, 50, 100]); a, b = R.randint(-30, -1), R.choice([R.randint(1, m), m + R.randint(1, 40)]); x = [a, b]; R.shuffle(x); d = cls(C, f"private int {n};", f"public {C}(int start) {{\n    if (start < 0) {{\n        {n} = 0;\n    }} else if (start > {m}) {{\n        {n} = {m};\n    }} else {{\n        {n} = start;\n    }}\n}}", getter("int", n)); f = lambda z: max(0, min(m, z))
    return go(R, f'{C} a = new {C}({x[0]});\n{C} b = new {C}({x[1]});\nSystem.out.println(a.{G(n)}() + " " + b.{G(n)}());', f"The constructor allows only values from 0 to {m}. {x[0]} gives {f(x[0])}, and {x[1]} gives {f(x[1])}.", decl=d, wrong=[f"{p} {q}" for p, q in ((x[0], x[1]), (f(x[0]), x[1]), (x[0], f(x[1])), (f(x[1]), f(x[0])), (0, 0), (abs(x[0]), abs(x[1])), (m, m))])
@tpl("j31_ref", 3)
def _(R):
    a, b, c, e = R.randint(1, 9), R.randint(1, 9), R.randint(10, 20), R.randint(1, 9); nm = R.choice(["Marks", "Row", "Data", "Result", "Series"]); cp = R.random() < .5
    d = cls(nm, "private int[] data;", f"public {nm}(int[] values) {{\n    " + ("data = new int[values.length];\n    for (int i = 0; i < values.length; i++) {\n        data[i] = values[i];\n    }" if cp else "data = values;") + "\n}", "public int first() {\n    return data[0];\n}")
    return go(R, f"int[] t = {{{a}, {b}}};\n{nm} x = new {nm}(t);\nt[0] = {c};\nt[1] += {e};\nSystem.out.println(x.first() + \" \" + t[0]);", "The constructor makes a new array and copies the values. So a later change of `t` does not reach the object." if cp else "The constructor stores the address of the same array. So the change of `t[0]` is seen in the object too.", decl=d, wrong=[f"{a} {a}", f"{c} {c}", f"{a} {c}", f"{c} {a}", f"{b + e} {c}"])
deckj("j31_deck", 1, """
What is the main task of a constructor? | To give the instance variables of a new object their first values | To delete an object ;; To print an object ;; To compare two objects | It is called with `new`.
Which name does a constructor have? | Exactly the name of its class | `new` ;; `main` ;; Any name that begins with `set` | It also has no return type, not even `void`.
What does Java do if a class has no constructor? | It gives the class a constructor without parameters that sets default values | It reports a compile-time error ;; It does not let anyone make objects of this class ;; It asks for the values while the program runs | As soon as you write your own constructor, this free one disappears.
What does `this` mean in a constructor? | The object that is being made | The class itself ;; The first parameter ;; The object that was made before | `this.name = name;` stores the parameter in the instance variable.
Can a class have several constructors? | Yes, if their lists of parameters are different | No, only one is allowed ;; Yes, if they have different names ;; Yes, if they have different return types | This is called overloading.
What is the first value of an instance variable of the type `double` if nobody sets it? | 0.0 | `null` ;; It has no value, and the program does not compile ;; 1.0 | Only local variables have no default values.
What does `public void Dog(String n)` inside of the class `Dog` declare? | A usual method with the name `Dog`, and not a constructor | A constructor ;; A static variable ;; A subclass | With `void` it becomes a method, and `new Dog("Rex")` does not find it.
What is the state of an object? | The values of its instance variables at a given moment | The list of its methods ;; The name of its class ;; Its place in the source file | Methods can read the state and change it.
What is a “has-a” relationship between classes? | An object of one class has an instance variable that refers to an object of another class | Two classes have the same name ;; A class has a method with parameters ;; A class has two constructors | For example, a `School` has a list of `Student` objects.
""")
facts1("j31_facts", 1, "constructors in Java", """
+ A constructor has no return type
+ A constructor is called with the word `new`
+ A class may have more than one constructor
+ Inside of a constructor `this.x` is the instance variable `x`
+ An `int` instance variable that is not set has the value 0
+ A constructor can contain an `if` statement
- The return type of a constructor is `void`
- A constructor must have at least one parameter
- A constructor can have any name
- An instance variable of the type `String` that is not set holds an empty text
- A constructor is called again each time when a method of the object is called
- All constructors of a class must have the same parameters
""")
# ---- 3.2 methods ----
def klass(C, n, *ms, s=None): return cls(C, (f"private String {s};\n" if s else "") + f"private int {n};", f"public {C}({'String a, ' if s else ''}int start) {{\n" + (f"    {s} = a;\n" if s else "") + f"    {n} = start;\n}}", *ms)
@tpl("j32_trace", 1)
def _(R):
    C, s, v, n, a, t = th(R); x, p, q, r = R.randint(5, 30), R.randint(1, 12), R.randint(1, 30), R.randint(1, 12); d = klass(C, n, f"public void {a}(int k) {{\n    {n} += k;\n}}", f"public void {t}(int k) {{\n    if (k <= {n}) {{\n        {n} -= k;\n    }}\n}}", getter("int", n)); y = x + p; z = y - q if q <= y else y
    return go(R, f"{C} x = new {C}({x});\nx.{a}({p});\nx.{t}({q});\nx.{a}({r});\nSystem.out.println(x.{G(n)}());", f"The object begins with {x}. After `{a}({p})` it has {y}. " + (f"{q} is not greater than {y}, so `{t}({q})` leaves {z}." if q <= y else f"{q} is greater than {y}, so `{t}({q})` changes nothing.") + f" After `{a}({r})` it has {z + r}.", decl=d, wrong=[y - q + r, x + p + r, x, z, x + r, r])
@tpl("j32_pick", 2)
def _(R):
    C, s, v, n, a, t = th(R); k = R.randrange(4); m = R.choice([10, 50, 100]); base = lambda: klass(C, n, "§", getter("int", n))
    st, r, w, test, want, y = [(f"`{t}` has to take `k` away from `{n}` and return `true`. If there is not enough, nothing changes and `false` is returned.", f"public boolean {t}(int k) {{\n    if (k > {n}) {{\n        return false;\n    }}\n    {n} -= k;\n    return true;\n}}", [f"public boolean {t}(int k) {{\n    {n} -= k;\n    if (k > {n}) {{\n        return false;\n    }}\n    return true;\n}}", f"public boolean {t}(int k) {{\n    if (k > {n}) {{\n        {n} -= k;\n    }}\n    return k <= {n};\n}}", f"public void {t}(int k) {{\n    if (k <= {n}) {{\n        {n} -= k;\n    }}\n}}", f"public boolean {t}(int k) {{\n    if (k <= {n}) {{\n        return true;\n        {n} -= k;\n    }}\n    return false;\n}}"], f"{C} x = new {C}(10);\nSystem.out.print(x.{t}(7) + \" \" + x.{t}(4) + \" \" + x.{G(n)}());", "true false 3", "The check must come before the change, and `return` ends the method. So the change has to stand before the last `return`."),
     (f"`{a}` has to add `k` to `{n}`, but the result must not be greater than {m}.", f"public void {a}(int k) {{\n    {n} += k;\n    if ({n} > {m}) {{\n        {n} = {m};\n    }}\n}}", [f"public void {a}(int k) {{\n    if ({n} > {m}) {{\n        {n} = {m};\n    }}\n    {n} += k;\n}}", f"public void {a}(int k) {{\n    if ({n} + k > {m}) {{\n        {n} += k;\n    }}\n}}", f"public int {a}(int k) {{\n    if ({n} + k > {m}) {{\n        return {m};\n    }}\n    return {n} + k;\n}}", f"public void {a}(int k) {{\n    k += {n};\n    if (k > {m}) {{\n        k = {m};\n    }}\n}}"], f"{C} x = new {C}(4);\nx.{a}(3);\nSystem.out.print(x.{G(n)}() + \" \");\nx.{a}({m});\nSystem.out.print(x.{G(n)}());", f"7 {m}", f"First the sum is stored in the instance variable, and then it is cut to {m}. A change of the parameter `k` or a returned value does not change the object."),
     (f"`isMore` has to return whether this object has a larger `{n}` than the object `other`.", f"public boolean isMore({C} other) {{\n    return {n} > other.{n};\n}}", [f"public boolean isMore({C} other) {{\n    return other.{n} > {n};\n}}", f"public boolean isMore({C} other) {{\n    return this > other;\n}}", f"public boolean isMore(int other) {{\n    return {n} > other;\n}}", f"public boolean isMore({C} other) {{\n    if ({n} > other.{n}) {{\n        return true;\n    }}\n}}"], f"{C} x = new {C}(8);\n{C} y = new {C}(5);\nSystem.out.print(x.isMore(y) + \" \" + y.isMore(x) + \" \" + x.isMore(x));", "true false false", f"A method of the class may read the private variables of another object of the same class: `other.{n}`. Every way through the method must end with `return`."),
     (f"`moveTo` has to give all of `{n}` to the object `other`, so that this object has 0.", f"public void moveTo({C} other) {{\n    other.{n} += {n};\n    {n} = 0;\n}}", [f"public void moveTo({C} other) {{\n    {n} = 0;\n    other.{n} += {n};\n}}", f"public void moveTo({C} other) {{\n    other.{n} = {n};\n    {n} = 0;\n}}", f"public void moveTo({C} other) {{\n    {n} += other.{n};\n    other.{n} = 0;\n}}", f"public void moveTo({C} other) {{\n    other = this;\n    {n} = 0;\n}}"], f"{C} x = new {C}(8);\n{C} y = new {C}(5);\nx.moveTo(y);\nSystem.out.print(x.{G(n)}() + \" \" + y.{G(n)}());", "0 13", "The value has to be added to the other object before it is set to 0 here.")][k]
    w = R.sample(w, 3); d = base(); return pick(R, f"{st} Which method does this?\n\n{J(d.replace('§', '/* method */'))}", r, w, test, want, y, hid=d, key=f"met{k}{C}{m if k == 1 else ''}{[x[:60] for x in sorted(w)]}")
@tpl("j32_value", 2)
def _(R):
    a, b = R.sample(range(2, 20), 2); f = R.choice(["change", "twice", "mix", "update", "swap"]); k = R.randrange(4); p, q = R.choice([("a", "b"), ("x", "y"), ("m", "n")])
    d, c, y, w = [(f"public static void {f}(int a, int b) {{\n    int t = a;\n    a = b;\n    b = t;\n}}", f"int {p} = {a};\nint {q} = {b};\n{f}({p}, {q});\nSystem.out.println({p} + \" \" + {q});", "The parameters are copies of the two values. The method exchanges only the copies.", [f"{b} {a}", f"{a} {a}", f"{b} {b}"]), (f"public static int {f}(int a) {{\n    a = a * 2;\n    return a;\n}}", f"int {p} = {a};\nint {q} = {f}({p});\nSystem.out.println({p} + \" \" + {q});", f"The parameter is a copy, so `{p}` keeps its value. Only the returned value goes to `{q}`.", [f"{2 * a} {2 * a}", f"{2 * a} {a}", f"{a} {a}"]), (f"public static int {f}(int a) {{\n    a = a + {b};\n    return a;\n}}", f"int {p} = {a};\n{f}({p});\n{p} = {f}({p});\nSystem.out.println({p});", "The result of the first call is not stored anywhere, so it is lost. Only the second call changes the variable.", [a, a + 2 * b, 2 * a + b]), (f"public static void {f}(String s) {{\n    s = s + \"!\";\n}}", f'String {p} = "{R.choice(WORDS)}";\n{f}({p});\nSystem.out.println({p} + "{b}");', "In the method `s` begins to refer to a new text. The variable outside still refers to the old one.", [])][k]
    if k == 3: w0 = re.search(r'"(\w+)"', c).group(1); w = [f"{w0}!{b}", f"{w0}{b}!", "!" + str(b)]
    return go(R, c, y, decl=d, wrong=w)
@tpl("j32_obj", 3)
def _(R):
    C, s, v, n, a, t = th(R); x, y, p = R.sample(range(2, 30), 3); k = R.randrange(3); d = [klass(C, n, f"public void {a}(int k) {{\n    {n} += k;\n}}", getter("int", n)), f"public static void work({C} p, {C} q) {{\n    " + [f"p.{a}({p});\n    q = p;\n    q.{a}({p});", f"p = new {C}({p});\n    p.{a}({x});\n    q.{a}({p});", f"{C} r = p;\n    p = q;\n    q = r;\n    p.{a}({p});"][k] + "\n}"]
    r = [(x + 2 * p, y), (x, y + p), (x, y + p)][k]; return go(R, f"{C} a = new {C}({x});\n{C} b = new {C}({y});\nwork(a, b);\nSystem.out.println(a.{G(n)}() + \" \" + b.{G(n)}());", ["The parameters are copies of the addresses. `p` refers to the same object as `a`, so its change is seen outside. After `q = p` both calls change this object, and `b` stays the same.", "`p = new …` lets only the parameter refer to a new object, so `a` does not change. `q` still refers to the same object as `b`, so `b` changes.", "Only the copies of the addresses are exchanged. After that `p` refers to the same object as `b`, and this object changes."][k], decl=d, wrong=[f"{i} {j}" for i, j in ((x + p, y + p), (x, y), (x + p, y), (y, x), (x + 2 * p, x + 2 * p), (p + x, y + p), (y + p, x)) if (i, j) != r])
@tpl("j32_str", 2)
def _(R):
    C, s, v, n, a, t = th(R); x, p = R.randint(2, 40), R.randint(2, 20); sep = R.choice([": ", " - ", "/", " has "]); k = R.randrange(3); d = klass(C, n, f"public void {a}(int k) {{\n    {n} += k;\n}}", f"public String toString() {{\n    return {[f'{s} + {chr(34)}{sep}{chr(34)} + {n}', f'{chr(34)}{C}{sep}{chr(34)} + {n} + 1', f'{s}.substring(0, 2) + {chr(34)}{sep}{chr(34)} + ({n} + 1)'][k]};\n}}", s=s)
    return go(R, f'{C} x = new {C}("{v[0]}", {x});\nx.{a}({p});\nSystem.out.println(x);', "`println` calls `toString` of the object and prints its result. " + ["", "After the text every `+` joins, so the digit 1 is put at the end and not added.", "The parentheses are calculated first, so 1 is added to the number."][k], decl=d, wrong=[f"{v[0]}{sep}{x}", f"{C}{sep}{x + p + 1}", f"{v[0]}{sep}{x + p}", f"{C}{sep}{x + p}1", f"{v[0][:2]}{sep}{x + p}1", f"{v[0][:2]}{sep}{x + p + 1}", f"{s}{sep}{n}"][:7])
@tpl("j32_head", 2)
def _(R):
    Q = [("returns the average of its two `int` parameters", "public static double average(int a, int b)", ["public static void average(int a, int b)", "public static int average(double a, double b)", "public static average(int a, int b)", "public static double average(a, b)"], "double r = average(3, 4);\nint x = 1; r = average(x, 2);", "return (a + b) / 2.0;"), ("returns whether the `String` parameter is longer than `n` letters", "public static boolean isLong(String s, int n)", ["public static String isLong(String s, int n)", "public static void isLong(String s, int n)", "public static boolean isLong(int n)", "public static boolean isLong(String s, n)"], "boolean r = isLong(\"abc\", 2);", "return s.length() > n;"), ("prints a line of `n` stars and returns nothing", "public static void stars(int n)", ["public static int stars(int n)", "public static void stars()", "public static stars(int n)", "public static String stars(n)"], "stars(3);", 'for (int i = 0; i < n; i++) { System.out.print("*"); }'), ("returns the first letter of its `String` parameter as a text", "public static String first(String s)", ["public static void first(String s)", "public static int first(String s)", "public static String first()", "public static boolean first(String s)"], 'String r = first("ab");', "return s.substring(0, 1);"), ("returns the larger one of two prices in dollars and cents", "public static double larger(double a, double b)", ["public static int larger(double a, double b)", "public static double larger(int a, int b)", "public static boolean larger(double a, double b)", "public static void larger(double a, double b)"], "double r = larger(2.5, 1.0);", "if (a > b) { return a; } return b;"), ("returns how many times a text occurs in another text", "public static int count(String s, String part)", ["public static boolean count(String s, String part)", "public static String count(String s, String part)", "public static int count(String s)", "public static void count(String s, String part)"], 'int r = count("abab", "ab");', "int c = 0; for (int i = 0; i + part.length() <= s.length(); i++) { if (s.substring(i, i + part.length()).equals(part)) { c++; } } return c;")]
    i = R.randrange(len(Q)); t, r, w, c, b = Q[i]; w = R.sample(w, 3); fine(f"{r} {{ {b} }}", c)
    for x in w: bad(f"{x} {{ {b} }}", c)
    return mc(f"A method {t}. Which header fits it?", o(r), [o(x) for x in w], "The return type stands before the name and has to fit the result; `void` means that nothing is returned. Each parameter needs its own type.", key=f"head{i}{sorted(w)}")
@tpl("j32_self", 2)
def _(R):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(2, 5); C = R.choice(["Box", "Tile", "Card", "Window", "Poster", "Field"]); k = R.randrange(3); d = cls(C, "private int width;\nprivate int height;", f"public {C}(int w, int h) {{\n    width = w;\n    height = h;\n}}", "public int area() {\n    return width * height;\n}", "public void turn() {\n    int t = width;\n    width = height;\n    height = t;\n}", ["public boolean fits(int a) {\n    return area() <= a && width < height;\n}", f"public int price() {{\n    return area() * {c} + width;\n}}", f"public void stretch() {{\n    width *= {c};\n    turn();\n}}"][k])
    cd = [f"{C} x = new {C}({a}, {b});\nboolean p = x.fits({a * b});\nx.turn();\nSystem.out.println(p + \" \" + x.fits({a * b}));", f"{C} x = new {C}({a}, {b});\nx.turn();\nSystem.out.println(x.price() + \" \" + x.area());", f"{C} x = new {C}({a}, {b});\nx.stretch();\nx.turn();\nSystem.out.println(x.area() + \" \" + x.area() / {b});"][k]
    return go(R, cd, "A method can call another method of the same object without a name before it. " + [f"The area is {a * b} both times. `turn` exchanges the width and the height, so the second condition changes.", f"After `turn` the width is {b}. The price is {a * b} × {c} + {b} = {a * b * c + b}.", f"`stretch` makes the width {a} × {c} = {a * c} and turns the figure. `turn` turns it back. The area is {a * c} × {b} = {a * b * c}."][k], decl=d, wrong=[["true true", "true false", "false true", "false false"], [f"{a * b * c + a} {a * b}", f"{a * b * (c + 1)} {a * b}", f"{a * b * c + b} {a * b * c}"], [f"{a * b} {a}", f"{a * b * c * c} {a * c * c}", f"{a * b * c} {a}"]][k])
deckj("j32_deck", 1, """
What is an accessor method? | A method that returns information about an object and does not change it | A method that changes an object ;; A method that makes an object ;; A method that deletes an object | Its typical name begins with `get`.
What is a mutator method? | A method that changes the instance variables of an object | A method that only returns a value ;; A method without parameters ;; A method of the class `Math` | It is often `void`, and its name often begins with `set`.
What happens to the statements after a `return` that has been carried out? | They do not run | They run before the method ends ;; They run in the next call ;; They run in another thread | `return` ends the method at once.
How are arguments of the type `int` passed to a method? | The method gets a copy of the value | The method gets the variable itself ;; The method gets only the name ;; The method gets the address of the variable | So the method cannot change the variable of the caller.
What can a method do with an object that it gets as an argument? | It can change the object by calling its mutator methods | It can only read the object ;; It gets a copy of the object, so changes are lost ;; It can let the variable of the caller refer to another object | The copied address leads to the same object.
What does `println` print for an object whose class has the method `toString`? | The text that `toString` returns | The names of all methods ;; Only the address ;; Nothing | Without an own `toString` the output is the name of the class and a code.
What must a method with the return type `int` do on every way through its code? | Return an `int` value | Print an `int` value ;; Call another method ;; Change an instance variable | If one way has no `return`, the program does not compile.
What is a postcondition? | What is true after the method has finished, if the precondition was fulfilled | What must be true before the call ;; The last line of the method ;; The type of the result | It describes the result or the change of the object.
Why is a long task divided into several methods? | Each part can be understood, tested, and used again separately | The program always becomes faster ;; Java allows only ten lines in a method ;; Then no comments are needed | This is procedural abstraction: you need to know what a method does, not how.
""")
facts1("j32_facts", 1, "methods of a class", """
+ A `void` method may contain `return;` without a value
+ A method can call another method of the same class
+ A method of a class can read the private variables of another object of the same class
+ A change of a parameter of the type `int` does not change the argument
+ A method can return an object
+ `toString` returns a `String`
- A method can return two values with one `return`
- `toString` prints the object on the screen
- A `void` method can be used in a sum such as `x + show()`
- An accessor method changes the state of the object
- A method gets a copy of each object that is passed to it
- The code after `return` runs when the method is called for the second time
""")
# ---- 3.3 scope and access ----
@tpl("j33_private", 1)
def _(R):
    C, s, v, n, a, t = th(R); k = R.randint(2, 30); x = R.choice(["x", "item", "one"]); d = cls(C, f"private int {n};", f"public {C}(int start) {{\n    {n} = start;\n}}", f"public void {a}(int k) {{\n    {n} += k;\n}}", getter("int", n), "private void reset() {\n    " + n + " = 0;\n}")
    g = [f"{x}.{a}({k});", f"int y = {x}.{G(n)}();", f"System.out.println({x}.{G(n)}() + 1);", f"{x}.{a}({x}.{G(n)}());", f"{x} = new {C}({k + 1});", f"{C} y = {x};"]
    b = [(f"{x}.{n} = {k};", f"`{n}` is private."), (f"int y = {x}.{n};", f"`{n}` is private, and the getter has to be used."), (f"{x}.reset();", "`reset` is private."), (f"int y = {x}.{a}({k});", f"`{a}` is `void` and returns nothing."), (f"int y = {G(n)}();", "the object before the dot is missing."), (f"System.out.println({x}.{n});", f"`{n}` is private.")]
    return compiles(R, g, b, decl=d, stem=f"In another class the variable `{x}` refers to an object of the class `{C}`.", tail=f"{C} {x} = new {C}({k});\n§")
@tpl("j33_block", 2)
def _(R):
    k, m = R.randint(2, 9), R.randint(3, 20); u = R.choice(["n", "r", "sum", "best"]); g = [f"int {u} = 0;\nfor (int i = 0; i < {k}; i++) {{\n    {u} += i;\n}}\nSystem.out.println({u});", f"int {u} = {m};\nif ({u} > {k}) {{\n    int half = {u} / 2;\n    {u} = half;\n}}\nSystem.out.println({u});", f"int i = 0;\nwhile (i < {k}) {{\n    i++;\n}}\nSystem.out.println(i);", f"for (int i = 0; i < {k}; i++) {{\n    int {u} = i * 2;\n    System.out.println({u});\n}}", f"for (int i = 0; i < {k}; i++) {{\n    System.out.print(i);\n}}\nfor (int i = 0; i < {m}; i++) {{\n    System.out.print(i);\n}}"]
    b = [(f"for (int i = 0; i < {k}; i++) {{\n    int {u} = i;\n}}\nSystem.out.println({u});", f"`{u}` exists only in the body of the loop."), (f"for (int i = 0; i < {k}; i++) {{\n    System.out.print(i);\n}}\nSystem.out.println(i);", "`i` exists only in the loop."), (f"int {u};\nif ({k} > {m}) {{\n    int {u} = 1;\n}}", f"`{u}` is declared a second time in the same area."), (f"if ({m} > {k}) {{\n    int {u} = {m};\n}}\nSystem.out.println({u});", f"`{u}` exists only in the block of the `if`."), (f"int {u} = {k};\nfor (int {u} = 0; {u} < 3; {u}++) {{\n    System.out.print({u});\n}}", f"`{u}` is declared a second time in the same area.")]
    c, z = R.choice(b), R.sample(g, 3)
    if R.random() < .5:
        bad([], c[0]); [fine([], x) for x in z]; return mc("Which code segment does **not** compile?", o(c[0]), [o(x) for x in z], f"In the wrong code segment {c[1]} A variable can be used only inside of the braces in which it is declared.", key="nb" + c[0] + str(sorted(z)))
    c, z = z[0], R.sample(b, 3); fine([], c); [bad([], x) for x, _ in z]; return mc("Which code segment compiles?", o(c), [o(x) for x, _ in z], "A variable can be used only inside of the braces in which it is declared, and the same name cannot be declared twice in one area. The other three break one of these rules.", key="yb" + c + str(sorted(x for x, _ in z)))
@tpl("j33_hide", 3)
def _(R):
    C, s, v, n, a, t = th(R); x, p, q = R.randint(5, 30), R.randint(2, 15), R.randint(2, 15); k = R.randrange(4); body = [f"int {n} = k;\n    {n} += {q};", f"this.{n} += k;\n    int {n} = {q};\n    {n}++;", f"int old = {n};\n    {n} = k;\n    old += {q};", f"int {n} = this.{n} + k;\n    this.{n} = {n} * 2;"][k]; d = klass(C, n, f"public void {a}(int k) {{\n    {body}\n}}", getter("int", n))
    return go(R, f"{C} x = new {C}({x});\nx.{a}({p});\nSystem.out.println(x.{G(n)}());", [f"`int {n} = k;` makes a local variable that hides the instance variable. Only the local variable changes, and it is lost at the end.", f"`this.{n}` is the instance variable, and it becomes {x + p}. The later lines use a local variable with the same name.", f"`old` is a copy of the value. Its change does not touch the instance variable, which gets the value of `k`.", f"The local variable is {x} + {p} = {x + p}. Then the instance variable gets {x + p} × 2."][k], decl=d, wrong=[x, p + q, x + p, q + 1, q, p, x + q, (x + p) * 2, x + p + q, x * 2 + p])
@tpl("j33_where", 2)
def _(R):
    C, s, v, n, a, t = th(R); m = R.choice(["bonus", "limit", "step"]); tt = R.choice(["total", "result", "extra"]); d = cls(C, f"private int {n};", f"public void {a}(int {m}) {{\n    int {tt} = {m} * 2;\n    {n} += {tt};\n}}", f"public void show() {{\n    System.out.println(§);\n}}"); ok = R.choice([n, f"this.{n}", f"{n} * 2"]); w = [m, tt, f"this.{m}", f"{n} + {tt}", f"this.{tt}"]
    w = R.sample(w, 3); fine(d.replace("§", ok), f"{C} q = null;"); [bad(d.replace("§", x), f"{C} q = null;") for x in w]
    return mc(f"Which expression can stand in place of `/* expression */`?\n\n{J(d.replace('§', '/* expression */'))}", o(ok), [o(x) for x in w], f"`{n}` is an instance variable, so all methods of the class can use it. `{m}` is a parameter and `{tt}` is a local variable of `{a}`, so they do not exist in `show`.", key=f"wh{C}{m}{tt}{ok}{sorted(w)}")
@tpl("j33_same", 2)
def _(R):
    C, s, v, n, a, t = th(R); x, y, p, q = R.sample(range(2, 30), 4); d = klass(C, n, f"public void {a}(int k) {{\n    {n} += k;\n}}", f"public int diff({C} other) {{\n    return {n} - other.{n};\n}}"); k = R.randrange(3)
    c, w = [(f"a.{a}({p});\nb.{a}({q});\nSystem.out.println(a.diff(b));", x + p - y - q), (f"a.{a}({p});\nSystem.out.println(b.diff(a));", y - x - p), (f"b.{a}({q});\nSystem.out.println(a.diff(b) + a.diff(a));", x - y - q)][k]
    return go(R, f"{C} a = new {C}({x});\n{C} b = new {C}({y});\n{c}", f"Each object has its own `{n}`. In `diff` the plain name belongs to the object before the dot, and `other.{n}` belongs to the argument.", decl=d, wrong=[-w, x - y, x + p - y, x + y, w + p, 0])
deckj("j33_deck", 1, """
Why are instance variables usually private? | The object itself controls how its data change, and other classes cannot put in wrong values | The program runs faster ;; Java demands it ;; Then no constructor is needed | This is encapsulation. Access goes through public methods.
Who can use a private method? | Only the code inside of the same class | Every class of the program ;; Only the method `main` ;; Nobody | It is a helper for the other methods of the class.
What is the scope of a variable? | The part of the program in which the variable can be used | The largest value of the variable ;; The type of the variable ;; The number of its changes | For a local variable this is the block in which it is declared.
How long does a local variable live? | From its declaration to the end of its block | As long as the program runs ;; As long as the object exists ;; Until the next method call | At the next call of the method it is made again.
A method has a local variable with the same name as an instance variable. What does the plain name mean in this method? | The local variable | The instance variable ;; Both at once ;; It is a compile-time error | The instance variable can still be reached with `this.`.
Which access do the constructors and the main methods of a class usually have? | `public` | `private` ;; `static` ;; `final` | Other classes have to be able to make objects and to use them.
Can the parameter of a method be used in another method of the same class? | No, it exists only in its own method | Yes, always ;; Yes, if the method is public ;; Yes, if it is an `int` | To keep the value, store it in an instance variable.
What is data encapsulation? | The data are kept private, and they are used only through the methods of the class | All data are stored in one file ;; All variables are public ;; The data are written in capital letters | The inner structure can change later without changes in other classes.
A class has a getter for `price`, but no setter. What does this mean for other classes? | They can read the price but cannot change it directly | They can change the price but cannot read it ;; They can do both ;; They can do neither | The author of the class decides what is allowed.
""")
facts1("j33_facts", 1, "scope and access in Java", """
+ An instance variable can be used in all methods of its class
+ A private variable cannot be read directly in another class
+ A variable that is declared in the body of a loop does not exist after the loop
+ `this.x` always means the instance variable `x`
+ Two methods may have local variables with the same name
+ A local variable has no default value
- A private variable can be changed from any class with a dot
- A parameter can be used in all methods of the class
- A local variable keeps its value until the next call of the method
- Private methods cannot be called even inside of their own class
- Two different methods cannot have local variables with the same name
- A public variable can be used only in its own class
""")
# ---- 3.4 static ----
@tpl("j34_count", 1)
def _(R):
    C, s, v, n, a, t = th(R); k = R.randint(2, 5); z = R.choice([0, 0, 1, 10, 100]); loop = R.random() < .4; d = cls(C, f"private static int count = {z};\nprivate int number;", f"public {C}() {{\n    count++;\n    number = count;\n}}", "public int getNumber() {\n    return number;\n}", "public static int getCount() {\n    return count;\n}")
    c = f"{C} a = new {C}();\n" + (f"for (int i = 0; i < {k}; i++) {{\n    {C} x = new {C}();\n}}\n" if loop else "") + f"{C} b = new {C}();\n{C} c = a;\nSystem.out.println(a.getNumber() + \" \" + b.getNumber() + \" \" + {C}.getCount());"; m = z + 2 + (k if loop else 0); f = lambda *x: " ".join(map(str, x))
    return go(R, c, f"`count` is static, so all objects share one variable. Each `new` adds 1 to it. `number` belongs to one object and never changes later. `c = a` makes no new object.", decl=d, wrong=[f(m, m, m), f(z + 1, z + 1, z + 1), f(z + 1, m, m + 1), f(z + 1, z + 2, z + 2), f(z, m - 1, m), f(1, 1, 1), f(m, m, m + 1)])
@tpl("j34_mix", 2)
def _(R):
    C, s, v, n, a, t = th(R); p, q, r, x, y = R.randint(1, 9), R.randint(1, 9), R.randint(1, 9), R.randint(1, 20), R.randint(1, 20); d = cls(C, f"private static int total = 0;\nprivate int {n};", f"public {C}(int start) {{\n    {n} = start;\n    total += start;\n}}", f"public void {a}(int k) {{\n    {n} += k;\n    total += k;\n}}", f"public String info() {{\n    return {n} + \"/\" + total;\n}}"); A, B = x + p + r, y + q; T_ = x + y + p + q + r
    return go(R, f"{C} a = new {C}({x});\n{C} b = new {C}({y});\na.{a}({p});\nb.{a}({q});\na.{a}({r});\nSystem.out.println(a.info() + \" \" + b.info());", f"Each object has its own `{n}`: {A} and {B}. `total` is static and common for both, so it is {x} + {y} + {p} + {q} + {r} = {T_} in both texts.", decl=d, wrong=[f"{A}/{A} {B}/{B}", f"{T_}/{T_} {T_}/{T_}", f"{A}/{x + p + r + y} {B}/{T_}", f"{A}/{p + q + r} {B}/{p + q + r}", f"{x}/{T_} {y}/{T_}"])
@tpl("j34_call", 2)
def _(R):
    C, s, v, n, a, t = th(R); k = R.randint(2, 30); d = cls(C, f"private static int count = 0;\nprivate int {n};", f"public {C}(int start) {{\n    {n} = start;\n    count++;\n}}", getter("int", n), "public static int getCount() {\n    return count;\n}", f"public static {C} best({C} p, {C} q) {{\n    return p.{n} > q.{n} ? p : q;\n}}".replace(f"return p.{n} > q.{n} ? p : q;", f"if (p.{n} > q.{n}) {{\n        return p;\n    }}\n    return q;"))
    g = [f"int r = {C}.getCount();", f"int r = x.{G(n)}();", f"{C} r = {C}.best(x, y);", f"int r = {C}.best(x, y).{G(n)}();", f"int r = {C}.getCount() + x.{G(n)}();", f"{C} r = {C}.best(x, new {C}({k}));"]
    b = [(f"int r = {C}.{G(n)}();", f"`{G(n)}` is an instance method and needs an object."), (f"int r = {C}.{n};", f"`{n}` is private, and it belongs to an object."), (f"int r = getCount();", "outside of the class the name of the class is needed before the dot."), (f"{C} r = {C}.best(x);", "two arguments are needed."), (f"{C} r = best(x, y);", "outside of the class the name of the class is needed before the dot."), (f"int r = {C}.best(x, y);", f"the method returns an object of the class `{C}` and not an `int`."), (f"int r = new {C}.getCount();", "a static method is called without `new`.")]
    return compiles(R, g, b, decl=d, stem=f"In another class the variables `x` and `y` refer to objects of the class `{C}`.", tail=f"{C} x = new {C}({k}), y = new {C}({k + 1});\n§")
@tpl("j34_ctx", 3)
def _(R):
    C, s, v, n, a, t = th(R); m = R.choice([10, 50, 100]); d = cls(C, f"private static int count = 0;\nprivate static final int MAX = {m};\nprivate int {n};", "§"); g = ["public static int free() {\n    return MAX - count;\n}", f"public int left() {{\n    return MAX - {n};\n}}", "public static void reset() {\n    count = 0;\n}", f"public void clear() {{\n    {n} = 0;\n    count--;\n}}", f"public static int of({C} x) {{\n    return x.{n};\n}}", f"public boolean isFull() {{\n    return this.{n} >= MAX;\n}}"]
    b = [(f"public static int left() {{\n    return MAX - {n};\n}}", f"a static method has no object, so it cannot use `{n}`."), (f"public static void clear() {{\n    this.{n} = 0;\n}}", "there is no `this` in a static method."), ("public void grow() {\n    MAX = MAX + 1;\n}", "`MAX` is `final` and cannot be changed."), (f"public static boolean isFull() {{\n    return {n} == MAX;\n}}", f"a static method has no object, so it cannot use `{n}`."), (f"public static void add(int k) {{\n    {n} += k;\n    count++;\n}}", f"a static method has no object, so it cannot use `{n}`.")]
    w = R.random() < .5; B, G_ = R.sample(b, 3), R.sample(g, 3); stem = f"Which method {'does **not** compile' if w else 'compiles'} in place of `/* method */`?\n\n{J(d.replace('§', '/* method */'))}"; c = B[:1] if w else B
    for x, _ in c: bad(d.replace("§", x), f"{C} q = null;")
    for x in (G_ if w else G_[:1]): fine(d.replace("§", x), f"{C} q = null;")
    if w: return mc(stem, o(B[0][0]), [o(x) for x in G_], f"In the wrong method {B[0][1]} The other three are correct. An instance method may use both static and instance variables.", key=f"cx{C}{m}{B[0][0]}{sorted(G_)}")
    return mc(stem, o(G_[0]), [o(x) for x, _ in B], "The other methods have mistakes. " + " ".join(up(y) for y in dict.fromkeys(y for _, y in B)), key=f"cy{C}{m}{G_[0]}{sorted(x for x, _ in B)}")
@tpl("j34_id", 2)
def _(R):
    C, s, v, n, a, t = th(R); z, k = R.choice([1, 10, 100, 500]), R.choice([1, 2, 5, 10]); d = cls(C, f"private static int next = {z};\nprivate int id;\nprivate String {s};", f"public {C}(String x) {{\n    {s} = x;\n    id = next;\n    next += {k};\n}}", f"public String toString() {{\n    return {s} + id;\n}}"); A, B = v
    return go(R, f'{C} a = new {C}("{A}");\n{C} b = new {C}("{B}");\na = new {C}("{B}");\nSystem.out.println(a + " " + b);', f"`next` is common for the whole class. The first object gets {z}, the second one {z + k}, and the third one {z + 2 * k}. In the end `a` refers to the third object.", decl=d, wrong=[f"{B}{z} {B}{z + k}", f"{A}{z} {B}{z + k}", f"{B}{z + k} {B}{z + k}", f"{B}{z + 3 * k} {B}{z + 2 * k}", f"{B}{z + 2 * k} {B}{z + 2 * k}"])
@tpl("j34_choose", 1)
def _(R):
    Q = [("a class `Student`", "the number of all `Student` objects that were made", ["the name of the student", "the average mark of the student", "the grade of the student"]), ("a class `Car`", "the largest speed that the law allows for all cars", ["the color of the car", "the number of kilometers on the car", "the owner of the car"]), ("a class `Account`", "the interest rate, which is the same for all accounts", ["the balance", "the name of the owner", "the number of the account"]), ("a class `Ticket`", "the number that the next new ticket will get", ["the number of this ticket", "the seat of this ticket", "whether this ticket was used"]), ("a class `Pizza`", "the price of one topping, which is the same for all pizzas", ["the list of toppings", "the size of the pizza", "the name of the customer"]), ("a class `Circle`", "the value of π", ["the radius", "the color of the circle", "the position of the center"]), ("a class `Player` of a game", "the number of players who are in the game now", ["the score of the player", "the name of the player", "the number of lives of the player"]), ("a class `Song`", "the total time of all songs that were played", ["the title", "the length of the song", "the name of the singer"]), ("a class `Employee`", "the smallest wage, which is the same for the whole company", ["the wage of the employee", "the date of the first working day", "the position of the employee"]), ("a class `Book` of a library", "how many days any book may be borrowed", ["the author", "whether the book is borrowed", "the number of pages"])]
    i = R.randrange(len(Q)); c, r, w = Q[i]
    if R.random() < .5: return mc(f"Which value should be a **static** variable of {c}?", up(r), [up(x) for x in w], "A static variable exists once for the whole class. Values that differ from object to object are instance variables.", key=f"ch{i}a")
    k = R.randrange(3); return mc(f"Which value should be an **instance** variable of {c}?", up(w[k]), [up(r), "The name of the class itself", "The number of objects that all users have made together"], "This value is different for each object, so each object needs its own variable. A value that is common for all objects is static.", key=f"ch{i}b{k}")
deckj("j34_deck", 1, """
How many copies of a static variable exist? | One for the whole class | One for each object ;; One for each method ;; As many as there are threads | All objects see the same variable.
How is a public static method called from another class? | With the name of the class, as in `Dog.getCount()` | Only with an object, as in `rex.getCount()` ;; With `new`, as in `new getCount()` ;; With `this`, as in `this.getCount()` | No object is needed.
Why can a static method not use an instance variable directly? | It is called without an object, so Java would not know whose variable is meant | Static methods are always private ;; Instance variables are always 0 ;; Static methods run before the program begins | It can use such a variable only through an object, for example through a parameter.
What does `public static final double RATE = 0.05;` declare? | A constant that belongs to the class | A variable of each object ;; A method ;; A local variable | `static` means one for all, and `final` means that it does not change.
Can an instance method use a static variable of its class? | Yes | No, never ;; Only if the variable is `final` ;; Only if no objects exist | The static variable is common for all objects, so each object may use it.
Which of these methods is static? | `Math.sqrt` | `length` of the class `String` ;; `add` of the class `ArrayList` ;; `substring` of the class `String` | It is called with the name of the class and without an object.
What does one object change for the other ones, when it changes a static variable? | All objects see the new value | Nothing, each object keeps its own value ;; Only newer objects see it ;; The program stops | There is only one variable.
Why is the method `main` static? | Java can call it before any object has been made | It must not have parameters ;; It returns a number ;; It is private | No object of the class is needed to start the program.
""")
facts1("j34_facts", 1, "static members of a class", """
+ A static variable is shared by all objects of the class
+ A static method can be called without an object
+ A constructor may change a static variable
+ There is no `this` in a static method
+ A static method may get an object as a parameter and use it
+ The methods of the class `Math` are static
- Each object has its own copy of a static variable
- A static method can use instance variables directly
- A static variable can never change
- An instance method cannot use static variables
- A static variable exists only after the first object has been made
- A static method is called with the word `new`
""")
