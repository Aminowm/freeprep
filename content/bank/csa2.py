"""AP Computer Science A, unit 2: selection and iteration."""
import itertools, math
from .core import *
from .bio_ap import facts1, terms1
from .csa import *

# ---- 2.1 boolean logic ----
def atoms(R, x="x", y="y", lo=1, hi=12):
    a, b = R.randint(lo, hi), R.randint(lo, hi); return R.choice([f"{x} > {a}", f"{x} < {a}", f"{x} >= {a}", f"{x} <= {a}", f"{x} == {a}", f"{x} != {a}"]), R.choice([f"{y} > {b}", f"{y} < {b}", f"{y} >= {b}", f"{y} % 2 == 0", f"{x} < {y}", f"{x} + {y} > {a + b}"])
@tpl("j21_pick", 1)
def _(R):
    x, y = R.randint(1, 12), R.randint(1, 12); t, f = [], []
    for _ in range(16):
        a, b = atoms(R); e = R.choice([f"{a} && {b}", f"{a} || {b}", f"!({a}) && {b}", f"{a} || !({b})", f"!({a} || {b})"]); (t if holds(e, x=x, y=y) else f).append(e)
    w = R.random() < .6; g, o_ = (t, f) if w else (f, t)
    if len(set(g)) < 1 or len(set(o_)) < 3: return None
    c = g[0]; z = list(dict.fromkeys(o_))[:3]; p = [e for e in re.split(r" && | \|\| ", c)]
    for e in [c] + z: CHK.append(([], f"int x = {x}, y = {y};\nSystem.out.print({e});", "eq", jb(holds(e, x=x, y=y)), {}))
    why = f"`{c}` with these values: " + join_([f"`{q}` is {jb(holds(q, x=x, y=y))}" for q in re.findall(r"!?\(?[xy][^&|()]*(?:\([^)]*\))?\)?", "")] or [f"`{q.strip('!()')}` is {jb(holds(q.strip('!()'), x=x, y=y))}" for q in p]) + f". So the whole expression is {jb(w)}."
    return mc(f"The `int` variables are `x = {x}` and `y = {y}`. Which expression is `{jb(w)}`?", o(c), [o(e) for e in z], why + f" The other three are {jb(not w)}.", key=f"{x},{y},{c}{sorted(z)}")
def join_(a): return a[0] if len(a) == 1 else ", ".join(a[:-1]) + " and " + a[-1]
@tpl("j21_two", 1)
def _(R):
    x, y = R.randint(2, 15), R.randint(2, 15); a, b = atoms(R); c, d = atoms(R); e1, e2 = f"{a} {R.choice(['&&', '||'])} {b}", f"!({c}) {R.choice(['&&', '||'])} {d}"; v = lambda e: holds(e, x=x, y=y); f = lambda p, q: f"{jb(p)} {jb(q)}"; r = (v(e1), v(e2))
    return prints(R, f"int x = {x};\nint y = {y};\nboolean p = {e1};\nboolean q = {e2};\nSystem.out.println(p + \" \" + q);", f(*r), [f(*z) for z in itertools.product([True, False], repeat=2) if z != r], f"`p`: `{a}` is {jb(v(a))}, and `{b}` is {jb(v(b))}, so the result is {jb(r[0])}. `q`: `{c}` is {jb(v(c))}, so its opposite is {jb(not v(c))}; `{d}` is {jb(v(d))}. The result is {jb(r[1])}.")
@tpl("j21_morgan", 2)
def _(R):
    a, b = R.randint(1, 9), R.randint(10, 30); x, y = R.choice([("x", "y"), ("age", "sum"), ("m", "n"), ("speed", "time"), ("price", "count")]); op = {">": "<=", "<": ">=", ">=": "<", "<=": ">", "==": "!=", "!=": "=="}; p, q = R.choice(list(op)), R.choice(list(op)); k = R.random() < .5; c, d = ("&&", "||") if k else ("||", "&&")
    opp = {">": "<", "<": ">", ">=": "<=", "<=": ">=", "==": "!=", "!=": "=="}; right = f"{x} {op[p]} {a} {d} {y} {op[q]} {b}"; wr = [f"{x} {op[p]} {a} {c} {y} {op[q]} {b}", f"{x} {opp[p]} {a} {d} {y} {opp[q]} {b}", f"!({x} {p} {a}) {d} {y} {q} {b}", f"{x} {p} {a} {d} {y} {q} {b}", f"{x} {p} {a} {d} {y} {op[q]} {b}"]
    wr = [w for w in dict.fromkeys(wr) if any(holds(w, **{x: i, y: j}) != holds(right, **{x: i, y: j}) for i in range(0, 32) for j in range(0, 32))]; e = f"!({x} {p} {a} {c} {y} {q} {b})"
    return pick(R, f"Which expression always has the same value as `{e}`?", right, wr, f"boolean ok = true;\nfor (int {x} = 0; {x} < 32; {x}++) for (int {y} = 0; {y} < 32; {y}++) if ((§) != ({e})) ok = false;\nSystem.out.print(ok);", "true", f"De Morgan's law: the opposite of `A {c} B` is the opposite of `A`, then `{d}`, then the opposite of `B`. The opposite of `{p}` is `{op[p]}`, and the opposite of `{q}` is `{op[q]}`.")
@tpl("j21_words", 1)
def _(R):
    a = R.randint(2, 40); b = a + R.randint(3, 40); x = R.choice(["n", "age", "score", "temp", "level", "points"]); k = R.randrange(6); d = R.randint(3, 9)
    t, r, w, y = [(f"is from {a} to {b}, both ends included", f"{x} >= {a} && {x} <= {b}", [f"{x} >= {a} || {x} <= {b}", f"{x} > {a} && {x} < {b}", f"{x} <= {a} && {x} >= {b}"], "Both conditions must hold at the same time, so `&&` is needed. “Included” means `>=` and `<=`."),
     (f"is less than {a} or greater than {b}", f"{x} < {a} || {x} > {b}", [f"{x} < {a} && {x} > {b}", f"{x} <= {a} || {x} >= {b}", f"{x} > {a} || {x} < {b}"], "One of the two conditions is enough, so `||` is needed. No number could satisfy both at once."),
     (f"is greater than {a} but not greater than {b}", f"{x} > {a} && {x} <= {b}", [f"{x} > {a} && {x} < {b}", f"{x} > {a} || {x} <= {b}", f"{x} >= {a} && {x} < {b}"], f"“Not greater than {b}” means `<= {b}`, so {b} itself is allowed, and {a} is not."),
     (f"is even and greater than {a}", f"{x} % 2 == 0 && {x} > {a}", [f"{x} / 2 == 0 && {x} > {a}", f"{x} % 2 == 0 || {x} > {a}", f"{x} % 2 == 1 && {x} > {a}"], "An even number has the remainder 0 after the division by 2."),
     (f"is a multiple of {d} or is equal to {a}", f"{x} % {d} == 0 || {x} == {a}", [f"{x} % {d} == 0 && {x} == {a}", f"{x} / {d} == 0 || {x} == {a}", f"{d} % {x} == 0 || {x} == {a}"], f"A multiple of {d} has the remainder 0 after the division by {d}."),
     (f"is not equal to {a} and not equal to {b}", f"{x} != {a} && {x} != {b}", [f"{x} != {a} || {x} != {b}", f"!({x} == {a} && {x} == {b})", f"{x} == {a} || {x} == {b}"], f"Both must hold. With `||` the expression would always be true, because no number is equal to {a} and {b} at once.")][k]
    if k == 4 and a % d == 0: return None
    return pick(R, f"The variable `{x}` has the type `int`. Which expression is `true` exactly when `{x}` {t}?", r, w, f"int s = 0;\nfor (int {x} = 1; {x} < 200; {x}++) if (§) s += {x} * {x};\nSystem.out.print(s);", sum(i * i for i in range(1, 200) if holds(r, **{x: i})), y)
@tpl("j21_count", 2)
def _(R):
    a = R.randint(2, 8); b = a + R.randint(3, 9); d = R.randint(2, 4); e = R.choice([f"n >= {a} && n < {b}", f"n < {a} || n >= {b}", f"n % {d} == 0 && n > {a}", f"!(n > {a} && n <= {b})", f"n % {d} == 0 || n == {b}", f"!(n <= {a}) && n != {b}"]); N = b + R.randint(2, 8); ok = [n for n in range(1, N + 1) if holds(e, n=n)]; v = len(ok)
    if v < 2 or len(ok) > 14: return None
    CHK.append(([], f"int c = 0;\nfor (int n = 1; n <= {N}; n++) if ({e}) c++;\nSystem.out.print(c);", "eq", str(v), {})); w = [x for x in dict.fromkeys([v + 1, v - 1, N - v, v + 2, v - 2, v + 3]) if x != v and x >= 0]
    return mc(f"For how many of the whole numbers `n` from 1 to {N} is this expression `true`?\n\n{J(e)}", v, w[:3], f"It is true for {', '.join(map(str, ok))}. That is {v} numbers.")
@tpl("j21_short", 3)
def _(R):
    a = R.randint(10, 90); k = R.randint(1, 5); f = R.randrange(3); d, E, good, badly, y = [(f"int n = 0;\nint total = {a};", "ArithmeticException", [f"n != 0 && total / n > {k}", f"n == 0 || total / n > {k}", f"total > {k} || total / n > {k}", f"n > 0 && total % n == 0"], [f"total / n > {k} && n != 0", f"n != 0 || total / n > {k}", f"n == 0 && total / n > {k}", f"total % n == 0 || n == 0"], "A division by zero"),
     (f"String s = null;\nint total = {a};", "NullPointerException", ["s != null && s.length() > 2", "s == null || s.length() > 2", f"total > {k} || s.length() > 2", f"total < {k} && s.length() > 2"], ["s.length() > 2 && s != null", "s != null || s.length() > 2", "s == null && s.length() > 2", f"total > {k} && s.length() > 2"], "A call on `null`"),
     (f'String s = "ok";\nint n = {k + 2};', "StringIndexOutOfBoundsException", ['n <= s.length() && s.substring(n).equals("")', 'n > s.length() || s.substring(n).equals("")', 'n < 0 && s.substring(n).equals("k")'], ['s.substring(n).equals("") && n <= s.length()', 'n > s.length() && s.substring(n).equals("")', 'n <= s.length() || s.substring(n).equals("")', 'n > 0 && s.substring(n).equals("k")'], f"A part from the index {k + 2} of a word with 2 letters")][f]
    w = R.random() < .5; c = R.choice(good if w else badly); z = R.sample(badly if w else good, 3)
    for e in [c] + z: CHK.append(([], f"{d}\nSystem.out.print({e});", "eq" if e in badly else "ne", "!" + E, {}))
    return mc(f"These lines have run:\n\n{J(d)}\n\nWhich expression {'causes **no** exception' if w else 'causes an exception'}?", o(c), [o(e) for e in z], f"{y} causes an exception. Java stops as soon as the result is known: `A && B` skips `B` when `A` is false, and `A || B` skips `B` when `A` is true. " + (f"In `{c}` the first part decides, and the second one is never calculated." if w else f"In `{c}` the dangerous part is calculated."))
@tpl("j21_const", 2)
def _(R):
    a = R.randint(2, 20); b = a + R.randint(2, 15); T_ = [f"n > {a} || n <= {a}", f"n != {a} || n != {b}", f"n < {b} || n > {a}", f"!(n > {b} && n < {a})", f"n >= {a} || n < {b}"]; F_ = [f"n > {b} && n < {a}", f"n == {a} && n == {b}", f"n > {a} && n <= {a}", f"!(n < {b} || n > {a})", f"n < {a} && n >= {b}"]; S = [f"n > {a} && n < {b}", f"n < {a} || n > {b}", f"n != {a} && n != {b}", f"n == {a} || n == {b}", f"!(n > {a})", f"n >= {b} && n > {a}"]; t = R.random() < .5; c = R.choice(T_ if t else F_); w = R.sample(S, 2) + [R.choice(F_ if t else T_)]
    for e in [c] + w: CHK.append(([], f"int c = 0;\nfor (int n = -60; n <= 60; n++) if ({e}) c++;\nSystem.out.print(c);", "eq" if e == c else "ne", "121" if t else "0", {}))
    return mc(f"Which expression is `{jb(t)}` for **every** value of the `int` variable `n`?", o(c), [o(e) for e in w], (f"Each number satisfies at least one of the two conditions, so the expression can never be false." if t and "||" in c else f"No number can be greater than {b} and less than {a} at once, so the part in the parentheses is always false, and its opposite is always true." if t else "Every number satisfies one of the two conditions in the parentheses, and `!` turns this into false." if c[0] == "!" else "No number can satisfy both conditions at once."))
deckj("j21_deck", 1, """
In which order are the logical operators applied in `!a || b && c`? | First `!`, then `&&`, and then `||` | First `||`, then `&&`, and then `!` ;; First `&&`, then `||`, and then `!` ;; From left to right without any ranks | `!` has the highest rank, and `&&` comes before `||`.
What is short-circuit evaluation? | Java skips the second part when the first part already decides the result | Java always calculates both parts and then compares them ;; Java stops the program when a condition is false ;; Java calculates the second part first | It is used to protect a division or a call on an object that may be `null`.
When is `a && b` true? | Only when both `a` and `b` are true | When at least one of them is true ;; Only when both are false ;; When they are different | `&&` means “and”.
When is `a || b` false? | Only when both `a` and `b` are false | When at least one of them is false ;; Only when both are true ;; When they are different | `||` means “or”, and both may be true as well.
Which expression is true when exactly one of the boolean variables `a` and `b` is true? | `a != b` | `a == b` ;; `a && b` ;; `a || b` | The two values have to be different.
How can the condition `done == false` be written in a shorter way? | `!done` | `done` ;; `-done` ;; `done != false` | For a boolean variable `!` gives the opposite.
What is wrong with the condition `if (1 < x < 10)` in Java? | `1 < x` gives a boolean value, which cannot be compared with 10 | Nothing, it checks that `x` is between 1 and 10 ;; The numbers must stand on the right ;; `<` cannot be used with an `int` | It has to be written as `1 < x && x < 10`.
What is a truth table? | A table with the value of an expression for all combinations of true and false | A table of all variables of a program ;; A list of errors ;; A table with the results of a loop | Two boolean variables give four rows, and three give eight.
What does `!(a || b)` mean? | `!a && !b` | `!a || !b` ;; `a && b` ;; `!a || b` | De Morgan's law: “or” becomes “and”, and both parts change to their opposites.
How many rows does a truth table for three boolean variables have? | 8 | 3 ;; 6 ;; 9 | 2 × 2 × 2 = 8 combinations.
""")
facts1("j21_facts", 1, "boolean expressions in Java", """
+ `&&` is applied before `||`
+ `!true` is `false`
+ `5 >= 5` is `true`
+ The result of a comparison can be stored in a `boolean` variable
+ If `a` is false, then `b` is not calculated in `a && b`
+ `!(x < 3)` means the same as `x >= 3`
+ `a || !a` is always `true`
- `||` is true only when exactly one part is true
- `!(x < 3)` means the same as `x > 3`
- `=` and `==` mean the same in a condition
- `!(a && b)` means the same as `!a && !b`
- If `a` is true, then `b` is not calculated in `a && b`
- `3 < x < 7` is a correct condition in Java
- `a && !a` is always `true`
""")
# ---- 2.2 if ----
GR = [("score", [("excellent", 90), ("good", 75), ("fair", 50), ("weak", None)]), ("speed", [("danger", 120), ("fast", 80), ("normal", 40), ("slow", None)]), ("age", [("senior", 60), ("adult", 18), ("teen", 13), ("child", None)]), ("temp", [("hot", 30), ("warm", 20), ("cool", 10), ("cold", None)]), ("coins", [("gold", 100), ("silver", 50), ("bronze", 20), ("none", None)]), ("height", [("giant", 200), ("tall", 180), ("middle", 160), ("short", None)])]
def chain(v, ls, els=True, op=">="): return "\n".join((("if" if i == 0 else "} else if" if els else "if") + f" ({v} {op} {n}) {{" if n is not None else "} else {") + f'\n    System.out.print("{t} ");' + ("\n}" if not els and n is not None else "") for i, (t, n) in enumerate(ls)) + ("\n}" if els else "")
@tpl("j22_chain", 1)
def _(R):
    v, ls = R.choice(GR); op = R.choice([">=", ">"]); ns = [n for _, n in ls if n]; x = R.choice([R.choice(ns), R.choice(ns) + R.randint(1, 9), R.choice(ns) - R.randint(1, 9)]); t = [a for a, _ in ls]; i = next((k for k, (_, n) in enumerate(ls) if n is None or holds(f"x {op} {n}", x=x)))
    return prints(R, f"int {v} = {x};\n" + chain(v, ls, op=op), t[i] + " ", [a + " " for a in t if a != t[i]] + [" ".join(t[i:]) + " "], f"The conditions are checked from top to bottom, and only the first true branch runs. " + (f"`{v} {op} {ls[i][1]}` is the first true condition for {x}." if ls[i][1] else f"No condition is true for {x}, so the `else` branch runs."))
@tpl("j22_sep", 2)
def _(R):
    v, ls = R.choice(GR); ls = ls[:3]; x = ls[R.choice([0, 1, 1])][1] + R.randint(0, 9); t = [a for a, _ in ls]; r = [a for a, n in ls if x >= n]; f = lambda a: " ".join(a) + " "
    return prints(R, f"int {v} = {x};\n" + chain(v, ls, els=False), f(r), [f(r[:1]), f(r[-1:]), f(t) if len(r) < 3 else f(t[:2]), f([a for a in t if a not in r]) if len(r) < 3 else f(t[1:])], f"There is no `else`, so each `if` is checked separately. The conditions with {join_([str(n) for a, n in ls if x >= n])} are true for {x}, and all their texts are printed.")
@tpl("j22_mod", 2)
def _(R):
    x = R.randint(5, 30); a, b, c = R.randint(8, 22), R.randint(2, 9), R.randint(2, 3); d = R.randint(10, 40)
    return go(R, f"int x = {x};\nif (x > {a}) {{\n    x = x - {b};\n}} else {{\n    x = x * {c};\n}}\nif (x > {d}) {{\n    x = x - {d};\n}}\nif (x % 2 == 0) {{\n    x = x / 2;\n}} else {{\n    x++;\n}}\nSystem.out.println(x);", "Follow the value of `x` step by step. " + (lambda s: s)(f"The first `if` changes it to {x - b if x > a else x * c}. " + (lambda y: f"`x > {d}` is {jb(y > d)}, so it {'becomes ' + str(y - d) if y > d else 'stays'}. " + (lambda z: f"{z} is {'even, so it is halved' if z % 2 == 0 else 'odd, so 1 is added'}.")(y - d if y > d else y))(x - b if x > a else x * c)), muts=[("}\nif (x % 2", "} else if (x % 2"), (f"}} else {{\n    x = x * {c};\n}}", f"}}\nx = x * {c};"), (f"x > {a}", f"x <= {a}"), ("x % 2 == 0", "x % 2 != 0")])
@tpl("j22_nest", 2)
def _(R):
    a, b = R.randint(1, 20), R.randint(1, 20); m, n = R.randint(5, 15), R.randint(5, 15); w = R.sample(["A", "B", "C", "D", "E", "F"], 4)
    return go(R, f'int a = {a};\nint b = {b};\nif (a > {m}) {{\n    if (b > {n}) {{\n        System.out.print("{w[0]}");\n    }} else {{\n        System.out.print("{w[1]}");\n    }}\n}} else if (b > a) {{\n    System.out.print("{w[2]}");\n}}\nSystem.out.print("{w[3]}");', f"`a > {m}` is {jb(a > m)}. " + (f"So the inner `if` decides: `b > {n}` is {jb(b > n)}." if a > m else f"So `else if (b > a)` is checked, and it is {jb(b > a)}.") + f" The last line stands after the whole `if`, so “{w[3]}” is always printed.", wrong=[w[0] + w[3], w[1] + w[3], w[2] + w[3], w[3], w[0]])
@tpl("j22_brace", 3)
def _(R):
    x = R.randint(1, 20); m = R.randint(5, 15); a, b = R.sample(range(2, 10), 2); t = x + a if x > m else x
    return go(R, f"int x = {x};\nif (x > {m})\n    x = x + {a};\n    x = x * {b};\nSystem.out.println(x);", f"Without braces only the next statement belongs to the `if`. The indentation does not matter, so `x = x * {b};` always runs. `x > {m}` is {jb(x > m)}, so the value is {t} × {b} = {t * b}.", wrong=[(x + a) * b, x, x * b, x + a, (x + a) * b + a])
@tpl("j22_max", 2)
def _(R):
    a, b, c = R.choice([("a", "b", "c"), ("x", "y", "z"), ("first", "second", "third"), ("p", "q", "r")]); g = R.random() < .5; o1 = ">" if g else "<"; n = "largest" if g else "smallest"; v = R.choice(["best", "result", "m"]); t = R.choice(["int", "double"]); T = [(3, 7, 5), (9, 2, 4), (1, 2, 8), (6, 6, 1), (8, 3, 5), (2, 5, 9), (9, 5, 2)]; f = max if g else min; k = (lambda z: jd(z)) if t == "double" else str
    return pick(R, f"The variables `{a}`, `{b}`, and `{c}` have the type `{t}`. Which code segment stores the {n} of the three values in `{v}`?", f"{t} {v} = {a};\nif ({b} {o1} {v}) {{\n    {v} = {b};\n}}\nif ({c} {o1} {v}) {{\n    {v} = {c};\n}}", [f"{t} {v} = {a};\nif ({b} {o1} {v}) {{\n    {v} = {b};\n}} else if ({c} {o1} {v}) {{\n    {v} = {c};\n}}", f"{t} {v} = {a};\nif ({b} {o1} {a}) {{\n    {v} = {b};\n}}\nif ({c} {o1} {a}) {{\n    {v} = {c};\n}}", f"{t} {v} = {c};\nif ({a} {o1} {b}) {{\n    {v} = {a};\n}} else {{\n    {v} = {b};\n}}", f"{t} {v} = 0;\nif ({a} {o1} {b} && {b} {o1} {c}) {{\n    {v} = {a};\n}} else if ({b} {o1} {c}) {{\n    {v} = {b};\n}} else {{\n    {v} = {c};\n}}"],
        "\n".join(f"{{ {t} {a} = {p}; {t} {b} = {q}; {t} {c} = {r};\n§\nSystem.out.print({v} + \" \"); }}" for p, q, r in T), "".join(k(f(z)) + " " for z in T), f"The best value so far is kept in `{v}`, and each of the other two is compared with it. With `else if` the third value would be skipped after a change, and a comparison with `{a}` instead of `{v}` forgets the change.", key=f"max{a}{g}{v}{t}")
@tpl("j22_same", 2)
def _(R):
    a, b = R.randint(2, 20), R.randint(21, 50); x, y = R.choice([("x", "y"), ("m", "n"), ("age", "height"), ("sum", "count"), ("width", "length")]); k = R.randrange(3); w = R.choice(["yes", "ok", "go", "win"]); pr_ = f'System.out.print("{w}");'
    c, r, wr, t = [(f"if ({x} > {a}) {{\n    if ({y} < {b}) {{\n        {pr_}\n    }}\n}}", f"{x} > {a} && {y} < {b}", [f"{x} > {a} || {y} < {b}", f"!({x} > {a}) && {y} < {b}", f"!({x} > {a} && {y} < {b})"], "The text is printed only when the outer and the inner condition are both true."),
     (f"if ({x} > {a}) {{\n    {pr_}\n}} else if ({y} < {b}) {{\n    {pr_}\n}}", f"{x} > {a} || {y} < {b}", [f"{x} > {a} && {y} < {b}", f"{x} <= {a} && {y} < {b}", f"!({x} > {a} || {y} < {b})"], "The text is printed when the first condition is true, and also when only the second one is true."),
     (f"if ({x} > {a}) {{\n    if ({y} < {b}) {{\n        System.out.print(\"\");\n    }} else {{\n        {pr_}\n    }}\n}}", f"{x} > {a} && {y} >= {b}", [f"{x} > {a} && {y} < {b}", f"{x} > {a} || {y} >= {b}", f"{x} <= {a} && {y} >= {b}"], "The text stands in the inner `else`. So the outer condition is true and the inner one is false.")][k]
    want = "".join(w if holds(r, **{x: i, y: j}) else "-" for i in (1, a, a + 1, 60) for j in (1, b - 1, b, 90)); lp = f"for (int {x} : new int[] {{1, {a}, {a + 1}, 60}}) for (int {y} : new int[] {{1, {b - 1}, {b}, 90}})"
    CHK.append(([], f'String r = "";\n{lp} {{ if (§) r += "{w}"; else r += "-"; }}\nSystem.out.print(r);'.replace("§", r), "eq", want, {}))
    return pick(R, f"Which condition can replace § in the second code segment, so that both segments always print the same?\n\n{J(c)}\n\n{J(f'if (§) {{' + chr(10) + '    ' + pr_ + chr(10) + '}')}".replace("§", "`/* condition */`", 1).replace("§", "/* condition */"), r, wr, f"int bad = 0;\n{lp} {{ boolean p = false; " + c.replace(pr_, "p = true;") + " boolean q = §; if (p != q) bad++; }\nSystem.out.print(bad);", "0", t)
@tpl("j22_test", 3)
def _(R):
    v, ls = R.choice(GR); (A, n1), (B, n2), (C, n3) = ls[:3]; D_ = ls[3][0]; code = chain(v, [(C, n3), (B, n2), (A, n1), (D_, None)]); good = chain(v, ls); k = R.random() < .5; lo, mid = n3 - R.randint(1, 8), n3 + R.randint(0, max(1, n2 - n3 - 1)); hi = n2 + R.randint(0, 9); x, w = (hi, [lo, mid, n3]) if k else (mid, [hi, n1 + R.randint(0, 9), n2])
    if len({x, *w}) < 4: return None
    for z in [x, *w]: CHK.append(([], f"int {v} = {z};\n{code}", "ne" if (z >= n2) else "eq", next(t for t, n in ls if n is None or z >= n) + " ", {}))
    return mc(f"The code has to print “{A}” from {n1}, “{B}” from {n2}, “{C}” from {n3}, and “{D_}” below {n3}. But the conditions stand in a wrong order.\n\n{J(code)}\n\nFor which value of `{v}` is the printed word {'wrong' if k else 'still correct'}?", x, w, f"The first condition is already true for every value from {n3} on, so “{C}” is printed even for large values. The result is wrong from {n2} on, and below {n2} it is correct.", key=f"{v}{x}{sorted(w)}")
@tpl("j22_str", 2)
def _(R):
    w, z = R.sample(WORDS, 2); k = R.randint(5, 9); c = R.choice("aeiorst")
    return go(R, f'String s = "{w}";\nString t = "{z}";\nif (s.length() > {k} && s.indexOf("{c}") >= 0) {{\n    s = s.substring(0, 3);\n}} else if (t.compareTo(s) < 0) {{\n    s = t.substring(1, 4);\n}}\nSystem.out.println(s);', f"“{w}” has {len(w)} letters, and `indexOf` gives {w.find(c)}. So the first condition is {jb(len(w) > k and c in w)}." + ("" if len(w) > k and c in w else f" “{z}” stands {'before' if z < w else 'after'} “{w}” in the alphabet, so the second condition is {jb(z < w)}."), wrong=[w[:3], z[1:4], w, z, z[:3], w[:4]])
@tpl("j22_ret", 2)
def _(R):
    a, b = R.randint(2, 5), R.randint(6, 12); f = R.choice(["rate", "fee", "level", "check", "price", "bonus"]); p, q, r = R.sample(range(1, 30), 3); xs = [R.randint(0, a - 1), R.randint(a, b - 1), R.randint(b, b + 6)]; R.shuffle(xs); x, y = xs[:2]
    return go(R, f'System.out.println({f}({x}) + {f}({y}));', f"`return` ends the method at once, so at most one value is returned for each call. `{f}({x})` returns {p if x < a else q if x < b else r}, and `{f}({y})` returns {p if y < a else q if y < b else r}.", decl=f"public static int {f}(int n) {{\n    if (n < {a}) {{\n        return {p};\n    }}\n    if (n < {b}) {{\n        return {q};\n    }}\n    return {r};\n}}", muts=[(f"n < {a}", f"n > {a}"), (f"n < {b}", f"n > {b}")], wrong=[p + q, q + r, p + r, r * 2])
deckj("j22_deck", 1, """
How many branches of an `if` … `else if` … `else` statement can run in one pass? | Exactly one | At least two ;; All whose conditions are true ;; None or all | The first true condition wins, and the rest is skipped. If nothing is true, `else` runs.
When does the `else` branch run? | When none of the conditions before it is true | Always, after the `if` branch ;; When the first condition is true ;; When the program has an error | It has no condition of its own.
What is the difference between two separate `if` statements and `if` … `else if`? | Both separate statements are checked, and `else if` is checked only when the first condition is false | There is no difference ;; Separate statements are checked in a random order ;; `else if` is always checked | If the first branch changes a variable, the second separate `if` sees the new value.
What does an `if` without `else` do when its condition is false? | Nothing, and the program goes on after it | It stops the program ;; It runs the branch anyway ;; It repeats the check | The program simply skips the branch.
To which `if` does an `else` without braces belong? | To the nearest `if` before it that has no `else` yet | To the first `if` of the method ;; To the `if` with the same indentation ;; To all of them | Java does not look at the indentation. Braces make it clear.
What happens with the line `if (x > 5);` followed by a block in braces? | The semicolon ends the `if`, and the block always runs | The block runs only if `x` is greater than 5 ;; The program does not compile ;; The block never runs | It is a typical mistake that the compiler does not report.
Which values are the best tests for the condition `age >= 18`? | 17, 18, and 19 | 18, 180, and 1800 ;; 5, 50, and 500 ;; Only 18 | Mistakes such as `>` instead of `>=` appear at the border, so test the border and its neighbors.
What is the condition in the parentheses of an `if` statement? | An expression with a boolean value | A whole number ;; A text ;; An assignment | In Java `if (x)` works only when `x` is boolean.
""")
facts1("j22_facts", 1, "the `if` statement", """
+ Braces can be left out if only one statement belongs to the `if`
+ The order of the conditions in an `else if` chain can change the result
+ An `if` statement can stand inside of another `if` statement
+ At most one branch of an `if`-`else` statement runs
+ An `if` statement does not need an `else`
+ After a branch has run, the program goes on after the whole `if` statement
- The indentation shows Java which statements belong to the `if`
- All true conditions of an `else if` chain run their branches
- Every `if` must have an `else`
- An `if` statement repeats its branch while the condition is true
- `else` needs a condition in parentheses
- A variable cannot be changed inside of an `if` statement
""")
# ---- 2.3 while ----
@tpl("j23_trace", 1)
def _(R):
    a, b, s, m = R.randint(1, 6), R.randint(2, 5), R.randint(0, 5), R.randint(12, 30); f = R.randrange(3)
    c = [f"int n = {a};\nint sum = {s};\nwhile (n < {m}) {{\n    sum += n;\n    n += {b + 1};\n}}\nSystem.out.println(sum);", f"int n = {m};\nint sum = {s};\nwhile (n > {a}) {{\n    sum += n;\n    n -= {b + 1};\n}}\nSystem.out.println(sum);", f"int n = {a};\nint sum = {s};\nwhile (sum < {m}) {{\n    sum += n;\n    n += {b - 1};\n}}\nSystem.out.println(sum);"][f]
    x = [f"n += {b + 1}", f"n -= {b + 1}", f"n += {b - 1}"][f]; cond = [f"n < {m}", f"n > {a}", f"sum < {m}"][f]
    return go(R, c, f"The loop runs while `{cond}` is true. The condition is checked only before each pass.", muts=[((f"sum += n;\n    {x};", f"{x};\n    sum += n;"),), (f"sum = {s}", "sum = 0") if s else (f"sum = {s}", "sum = 1"), (cond, cond.replace("n <", "n + 4 <").replace("n >", "n - 4 >").replace("sum <", "sum + n <"))], watch="n sum")
@tpl("j23_count", 2)
def _(R):
    f = R.randrange(5); a, b, k = R.randint(2, 9), R.randint(30, 99), R.randint(2, 6)
    c = [f"int n = {b};\nint count = 0;\nwhile (n > 0) {{\n    n = n / {R.choice([2, 3])};\n    count++;\n}}\nSystem.out.println(count);", f"int n = {a};\nint count = 0;\nwhile (n < {b * 3}) {{\n    n = n * {R.choice([2, 3])};\n    count++;\n}}\nSystem.out.println(count);", f"int n = {b};\nint count = 0;\nwhile (n >= {k}) {{\n    n -= {k + 5};\n    count++;\n}}\nSystem.out.println(count);", f"int a = {a};\nint b = {b};\nint count = 0;\nwhile (a < b) {{\n    a += {k};\n    b -= {k + 1};\n    count++;\n}}\nSystem.out.println(count);", f"int n = {b * R.randint(3, 40)};\nint count = 0;\nwhile (n > 0) {{\n    if (n % 10 > {k}) {{\n        count++;\n    }}\n    n = n / 10;\n}}\nSystem.out.println(count);"][f]
    return go(R, c, ["Each pass divides `n` and drops the fractional part.", "Each pass multiplies `n`. The loop stops as soon as the border is reached.", f"{k + 5} is subtracted in each pass, as long as `n` is at least {k}.", "The two variables move towards each other. The loop stops when `a` is no longer less than `b`.", f"The loop takes the digits one by one from the right, and it counts the digits that are greater than {k}."][f], muts=[("count = 0", "count = 1")], watch="a b count" if f == 3 else "n count")
@tpl("j23_digits", 2)
def _(R):
    n = R.randint(1000, 99999); f = R.randrange(4)
    b, i, y, w = [("r += n % 10;", 0, "The last digit `n % 10` is added to `r`, and `n / 10` removes it. So the result is the sum of the digits.", []), ("r = r * 10 + n % 10;", 0, "The digits are taken from the right and put at the end of `r`. So the number is turned around.", [str(n)]), ("if (n % 10 > r) {\n        r = n % 10;\n    }", 0, "Each digit is compared with the best one so far. So the result is the largest digit.", [min(str(n))]), ("if (n % 2 == 0) {\n        r++;\n    }", 0, "`n % 2` looks at the last digit. So the even digits are counted.", [str(sum(int(c) % 2 for c in str(n)))])][f]
    return go(R, f"int n = {n};\nint r = {i};\nwhile (n > 0) {{\n    {b}\n    n = n / 10;\n}}\nSystem.out.println(r);", y, muts=[("n > 0", "n > 9"), ("n % 10" if f != 3 else "n % 2 == 0", "n / 10 % 10" if f != 3 else "n / 10 % 2 == 0")], wrong=w + [str(len(str(n)))], watch="n r")
@tpl("j23_out", 1)
def _(R):
    a, m, k = R.randint(1, 9), R.randint(15, 40), R.randint(2, 7); f = R.randrange(3)
    c, y = [(f"int n = {a};\nwhile (n < {m}) {{\n    System.out.print(n + \" \");\n    n += {k};\n}}", "The value is printed first, and then it grows."), (f"int n = {a};\nwhile (n < {m}) {{\n    n += {k};\n    System.out.print(n + \" \");\n}}", f"The value grows first and is printed after that. So {a} is not printed, and the last number can pass the border."), (f"int n = {m};\nwhile (n > {a}) {{\n    System.out.print(n + \" \");\n    n -= {k + 1};\n}}", "The value is printed first, and then it becomes smaller.")][f]
    P = 'System.out.print(n + " ");'; U = [f"n += {k};", f"n += {k};", f"n -= {k + 1};"][f]
    return go(R, c, y, muts=[((f"{P}\n    {U}", f"{U}\n    {P}") if f != 1 else (f"{U}\n    {P}", f"{P}\n    {U}"),), (f"n < {m}" if f < 2 else f"n > {a}", f"n + {k} < {m}" if f < 2 else f"n - {k} > {a}"), (f"n = {a}" if f < 2 else f"n = {m}", f"n = {a + 1}" if f < 2 else f"n = {m - 1}"), (f"n < {m}" if f < 2 else f"n > {a}", f"n < {m + k}" if f < 2 else f"n > {a - k}")])
@tpl("j23_inf", 2)
def _(R):
    a, b, k = R.randint(1, 9), R.randint(20, 60), R.randint(2, 5); fin = [f"int n = {a};\nwhile (n < {b}) {{\n    n += {k};\n}}", f"int n = {b};\nwhile (n > {a}) {{\n    n = n / 2;\n}}", f"int n = {b};\nwhile (n != 0) {{\n    n--;\n}}", f"int n = {b};\nwhile (n < {a}) {{\n    n -= {k};\n}}", f"int n = {a};\nwhile (n * n < {b}) {{\n    n++;\n}}", f"int n = {2 * b};\nwhile (n % 7 != 0) {{\n    n++;\n}}"]
    inf = [(f"int n = {a};\nwhile (n < {b}) {{\n    int m = n + {k};\n}}", f"`n` never changes in the loop, so the condition stays true."), (f"int n = {2 * k * a + 1};\nwhile (n != 0) {{\n    n -= 2;\n}}", "`n` is odd and becomes smaller by 2, so it jumps over 0 and is never equal to it."), (f"int n = {b};\nwhile (n >= 0) {{\n    n = n / 2;\n}}", "`n` becomes 0 and then stays 0, and `0 >= 0` is true."), (f"int n = {a};\nwhile (n < {b}) {{\n    n += {k};\n    n -= {k};\n}}", "The two lines cancel each other, so `n` never reaches the border."), (f"int n = {a};\nwhile (n > 0 || n < {b}) {{\n    n += {k};\n}}", f"Every number is greater than 0 or less than {b}, so the condition is always true.")]
    c, y = R.choice(inf); z = R.sample(fin, 3)
    for x in z: CHK.append(([], x + '\nSystem.out.print("end");', "eq", "end", {}))
    if "|| n" not in c and "n -= 2" not in c: CHK.append(([], c + '\nSystem.out.print("end");', "eq", "!Loop", {}))
    return mc("Which loop never ends by its condition?" if "|| n" in c or "n -= 2" in c else "Which loop is infinite?", o(c), [o(x) for x in z], y + " The other loops end.", key=c)
@tpl("j23_cond", 2)
def _(R):
    a, k, n = R.randint(1, 9), R.randint(2, 6), R.randint(4, 6); xs = [a + k * i for i in range(n)]; l = xs[-1]; up_ = R.random() < .6
    if not up_: xs = xs[::-1]; a = xs[0]
    c = f"int n = {a};\nwhile (§) {{\n    System.out.print(n + \" \");\n    n {'+' if up_ else '-'}= {k};\n}}"; r, w = (f"n <= {l}", [f"n < {l}", f"n <= {l + k}", f"n > {l}", f"n == {l}"]) if up_ else (f"n >= {xs[-1]}", [f"n > {xs[-1]}", f"n < {xs[-1]}", f"n >= {xs[-1] - k}", f"n == {xs[-1]}"])
    return pick(R, f"Which condition must stand in place of `/* condition */`, so that the code prints `{' '.join(map(str, xs))} `?\n\n{J(c.replace('§', '/* condition */'))}", r, w, c, " ".join(map(str, xs)) + " ", f"The loop has to go on as long as the next number should still be printed. {xs[-1]} is printed, so the condition must be true for it. The following value, {xs[-1] + (k if up_ else -k)}, must end the loop.")
@tpl("j23_gcd", 3)
def _(R):
    g = R.randint(2, 9); p, q = R.sample([2, 3, 4, 5, 7, 9, 11], 2)
    if math.gcd(p, q) > 1: return None
    a, b = g * p, g * q; f = R.random() < .5
    return go(R, f"int a = {a};\nint b = {b};\nwhile (a != b) {{\n    if (a > b) {{\n        a = a - b;\n    }} else {{\n        b = b - a;\n    }}\n}}\nSystem.out.println(a);" if f else f"int a = {a};\nint b = {b};\nwhile (b > 0) {{\n    int r = a % b;\n    a = b;\n    b = r;\n}}\nSystem.out.println(a);", f"This is the algorithm of Euclid. It finds the greatest common divisor of {a} and {b}.", wrong=[1 if g > 1 else 2, abs(a - b) if abs(a - b) != g else g + 1, a * b // g, 0, g * 2], watch="a b", rows=12)
@tpl("j23_first", 2)
def _(R):
    f = R.randrange(3); m = R.randint(20, 90); p, q = R.sample([3, 4, 5, 6, 7, 8], 2)
    c, y = [(f"int n = {m};\nwhile (n % {p} != 0 || n % {q} != 0) {{\n    n++;\n}}\nSystem.out.println(n);", f"The loop goes on while `n` is not divisible by {p} or not divisible by {q}. So it stops at the first number from {m} on that is divisible by both."), (f"int n = {m};\nwhile (n % {p} != 0 && n % {q} != 0) {{\n    n++;\n}}\nSystem.out.println(n);", f"The loop goes on while `n` is divisible neither by {p} nor by {q}. So it stops at the first number from {m} on that is divisible by at least one of them."), (f"int n = 1;\nwhile (n * n < {m * 3}) {{\n    n++;\n}}\nSystem.out.println(n);", f"The loop stops at the first number whose square is at least {m * 3}.")][f]
    return go(R, c, y, muts=[("||", "&&") if f == 0 else ("&&", "||") if f == 1 else ("n * n <", "n + n <")], wrong=[m, p * q, m + p])
deckj("j23_deck", 1, """
When is the condition of a `while` loop checked? | Before every pass of the loop | After every statement in the body ;; Only once, before the first pass ;; Only after the last pass | If it is false at the beginning, the body never runs.
How many times does the body of `while (false) { … }` run? | 0 | 1 ;; Without end ;; It depends on the body | In fact, Java even reports an error for a constant `false`. A variable that is false gives 0 passes.
What is an infinite loop? | A loop whose condition never becomes false | A loop that runs many times ;; A loop without a body ;; A loop in another loop | Something in the body has to lead to the end of the loop.
What does `return` inside of a loop do? | It ends the loop and the whole method | It ends only the current pass ;; It starts the loop again ;; It ends only the loop | The method returns at once.
What is an accumulator? | A variable that collects a result during a loop, such as a sum | The condition of a loop ;; A loop that never ends ;; The number of variables | It gets a starting value before the loop and grows in every pass.
Why should a loop such as `while (x != 1.0)` with `x += 0.1` be avoided? | Small rounding errors of a `double` can make `x` jump over 1.0 | `!=` cannot be used with a `double` ;; The loop would run only once ;; `0.1` is an `int` | It is safer to use `<`.
What is a sentinel value? | A special value in the input that says that the data has ended | The largest value of an array ;; The first value of a loop ;; A value that is never used | For example, a program reads numbers until it meets −1.
When is a `while` loop a natural choice? | When the number of passes is not known before | When the number of passes is always 10 ;; When nothing has to be repeated ;; When two branches are needed | A `for` loop suits a known number of passes.
What has to be true after the loop `while (n < 10) { … }` has ended by its condition? | `n >= 10` | `n == 10` ;; `n < 10` ;; `n > 10` | The loop ends when the condition is false, and the opposite of `<` is `>=`.
""")
facts1("j23_facts", 1, "the `while` loop", """
+ The body of a `while` loop may run zero times
+ The condition is checked before each pass
+ A loop can end earlier because of `return`
+ A missing change of the variable in the condition often causes an infinite loop
+ Every `for` loop can be rewritten as a `while` loop
+ The loop does not stop in the middle of the body when the condition becomes false there
- A `while` loop always runs at least once
- The loop stops at once in the middle of the body when its condition becomes false
- The compiler reports every infinite loop
- The condition is checked only once
- A `while` loop must have a counter with the name `i`
- `while` and `if` mean the same
""")
# ---- 2.4 for ----
@tpl("j24_sum", 1)
def _(R):
    a, b, k = R.randint(0, 4), R.randint(6, 12), R.randint(1, 3); s = R.choice([0, 0, 1, 10]); op = R.choice(["<", "<="]); f = R.randrange(4)
    body, cnd = [("r += i;", ""), (f"if (i % 2 == {a % 2}) {{\n        r += i;\n    }}", ""), ("r = r + i * i;", ""), (f"if (i % {k + 1} == 0) {{\n        r += {k + 1};\n    }} else {{\n        r++;\n    }}", "")][f]
    st = "i++" if f in (1, 3) else R.choice(["i++", f"i += {k + 1}"])
    if f == 2: b = min(b, 7)
    return go(R, f"int r = {s};\nfor (int i = {a}; i {op} {b}; {st}) {{\n    {body}\n}}\nSystem.out.println(r);", f"`i` begins at {a}, and the last pass has the largest `i` with `i {op} {b}`.", muts=[(f"i {op} {b}", f"i {'<=' if op == '<' else '<'} {b}"), (f"i = {a};", f"i = {a + 1};"), (f"r = {s}", f"r = {s + 1}")], watch="i r", rows=12)
@tpl("j24_out", 1)
def _(R):
    a, b, k = R.randint(0, 6), R.randint(10, 24), R.randint(2, 5); dn = R.random() < .5; op = R.choice(["<", "<="]) if not dn else R.choice([">", ">="]); e = R.choice(["i", "i", "i * 2", "i - 1", "i % 3"])
    c = f'for (int i = {a}; i {op} {b}; i += {k}) {{\n    System.out.print({e} + " ");\n}}' if not dn else f'for (int i = {b}; i {op} {a}; i -= {k}) {{\n    System.out.print({e} + " ");\n}}'; L = b if not dn else a; z = a if not dn else b
    c = c.replace(f"print({e}", f"print(({e})") if " " in e and e != "i * 2" and e != "i % 3" else c; x = op[0] + ("" if "=" in op else "=")
    return go(R, c, f"`i` begins at {z} and changes by {k}. The loop runs while `i {op} {L}`." + (f" The value of `{e}` is printed, not `i` itself." if e != "i" else ""), muts=[(f"i {op} {L}", f"i {op} {L + (k if not dn else -k)}"), (f"i = {z}", f"i = {z + (k if not dn else -k)}"), (f"i {op} {L}", f"i {x} {L}"), (f"= {k})", f"= {k + 1})"), (f"i {op} {L}", f"i {op} {L - (k if not dn else -k)}")])
@tpl("j24_times", 1)
def _(R):
    a, k = R.randint(0, 9), R.randint(1, 5); b = a + R.randint(10, 60); f = R.randrange(4); h, n = [(f"for (int i = {a}; i < {b}; i += {k})", len(range(a, b, k))), (f"for (int i = {a}; i <= {b}; i += {k})", len(range(a, b + 1, k))), (f"for (int i = {b}; i > {a}; i -= {k})", len(range(b, a, -k))), (f"for (int i = {b}; i >= {a}; i -= {k})", len(range(b, a - 1, -k)))][f]
    CHK.append(([], f"int c = 0;\n{h} {{\n    c++;\n}}\nSystem.out.print(c);", "eq", str(n), {})); w = [x for x in dict.fromkeys([n + 1, n - 1, b - a, b, (b - a) // k, n + 2, n - 2]) if x != n and x > 0][:3]; ls = list(range(a, b, k) if f == 0 else range(a, b + 1, k) if f == 1 else range(b, a, -k) if f == 2 else range(b, a - 1, -k))
    return mc(f"How many times is the word printed?\n\n{J(h + ' {' + chr(10) + '    System.out.println(' + chr(34) + R.choice(['hi', 'star', 'go', 'tick']) + chr(34) + ');' + chr(10) + '}')}", n, w, f"`i` takes the values {ls[0]}, {ls[1]}, …, {ls[-1]}. " + (f"Their number is ({max(ls)} − {min(ls)}) / {k} + 1 = {n}." if k > 1 else f"Their number is {max(ls)} − {min(ls)} + 1 = {n}."), key=h)
@tpl("j24_str", 2)
def _(R):
    w = R.choice([x for x in WORDS if len(x) <= 9]); f = R.randrange(6); k = R.choice([2, 3]); c0 = R.choice(sorted(set(w)))
    c, y, m = [(f'String s = "{w}";\nString r = "";\nfor (int i = 0; i < s.length(); i++) {{\n    r = s.substring(i, i + 1) + r;\n}}\nSystem.out.println(r);', "Each new letter is put **before** the text so far. So the word is turned around.", [("s.substring(i, i + 1) + r", "r + s.substring(i, i + 1)"), ("i = 0", "i = 1"), ("i < s.length()", "i < s.length() - 1")]),
     (f'String s = "{w}";\nString r = "";\nfor (int i = 0; i < s.length(); i += {k}) {{\n    r += s.substring(i, i + 1);\n}}\nSystem.out.println(r);', f"The letters with the indexes 0, {k}, {2 * k}, … are taken.", [("i = 0", "i = 1"), (f"i += {k}", f"i += {5 - k}"), ("i < s.length()", "i < s.length() - 2")]),
     (f'String s = "{w}";\nint count = 0;\nfor (int i = 0; i < s.length(); i++) {{\n    if ("aeiou".indexOf(s.substring(i, i + 1)) >= 0) {{\n        count++;\n    }}\n}}\nSystem.out.println(count);', f"A letter is counted when it is found in “aeiou”. So the vowels of the word are counted: {', '.join(x for x in w if x in 'aeiou')}.", [(">= 0", "> 0"), (">= 0", "< 0"), ("i = 0", "i = 2")]),
     (f'String s = "{w}";\nString r = "";\nfor (int i = 0; i < s.length(); i++) {{\n    String c = s.substring(i, i + 1);\n    if (!c.equals("{c0}")) {{\n        r += c;\n    }}\n}}\nSystem.out.println(r);', f"Every letter except “{c0}” is added to `r`.", [("!c.equals", "c.equals"), ("i = 0", "i = 1"), ("i < s.length()", "i < s.length() - 1"), ('r += c', 'r = c + r')]),
     (f'String s = "{w}";\nfor (int i = s.length() - 1; i >= 0; i -= {k}) {{\n    System.out.print(s.substring(i, i + 1));\n}}', f"The loop goes from the last index, {len(w) - 1}, down in steps of {k}.", [("s.length() - 1", "s.length() - 2"), (f"i -= {k}", f"i -= {5 - k}"), ("i >= 0", "i > 1")]),
     (f'String s = "{w}";\nString r = "";\nfor (int i = 0; i < s.length() - 1; i++) {{\n    if (s.substring(i, i + 1).compareTo(s.substring(i + 1, i + 2)) < 0) {{\n        r += s.substring(i, i + 1);\n    }}\n}}\nSystem.out.println(r);', "Each letter is compared with the next one. It is taken if it stands earlier in the alphabet.", [("< 0", "> 0"), ("r += s.substring(i, i + 1)", "r += s.substring(i + 1, i + 2)"), ("i = 0", "i = 1"), ("i = 0", "i = 2")])][f]
    return go(R, c, y + "\n\n" + grid(w), muts=m, wrong=[w] if f != 2 else [len(w)])
@tpl("j24_conv", 2)
def _(R):
    a, b, k = R.randint(0, 9), R.randint(20, 50), R.randint(2, 6); v = R.choice(["i", "n", "k"]); p = f'System.out.print({v} + " ");'; w0 = f"int {v} = {a};\nwhile ({v} < {b}) {{\n    {p}\n    {v} += {k};\n}}"; F = lambda x, c, u: f"for (int {v} = {x}; {v} {c}; {u}) {{\n    {p}\n}}"; r = F(a, f"< {b}", f"{v} += {k}")
    if (b - a) % k == 0: wr = [F(a, f"<= {b}", f"{v} += {k}")]
    else: wr = []
    return pick(R, f"Which `for` loop prints the same as this `while` loop?\n\n{J(w0)}", r, wr + [F(a + k, f"< {b}", f"{v} += {k}"), F(a, f"< {b}", f"{v}++"), F(a, f"> {b}", f"{v} += {k}"), F(0 if a else 1, f"< {b}", f"{v} += {k}")], "§", jrun(w0), "The three parts of a `for` loop are the starting value, the condition, and the change after each pass. They are the same three lines as in the `while` loop.")
@tpl("j24_what", 3)
def _(R):
    Q = [("int r = 1;\n    for (int i = 1; i <= n; i++) {\n        r *= i;\n    }\n    return r;", "The product of the whole numbers from 1 to `n`", ["The sum of the whole numbers from 1 to `n`", "`n` to the power `n`", "The number of divisors of `n`"], "`r` is multiplied by 1, 2, 3, and so on up to `n`.", lambda n: math.prod(range(1, n + 1)), [lambda n: n * (n + 1) // 2, lambda n: n ** n, lambda n: sum(n % i == 0 for i in range(1, n + 1))]),
     ("int r = 0;\n    for (int i = 1; i <= n; i++) {\n        if (n % i == 0) {\n            r++;\n        }\n    }\n    return r;", "The number of divisors of `n`", ["The sum of the divisors of `n`", "The number of even numbers from 1 to `n`", "1 if `n` is even, and 0 if it is odd"], "`i` is counted when `n` is divisible by it.", lambda n: sum(n % i == 0 for i in range(1, n + 1)), [lambda n: sum(i for i in range(1, n + 1) if n % i == 0), lambda n: n // 2, lambda n: 1 - n % 2]),
     ("int r = 0;\n    for (int i = n; i > 0; i -= 2) {\n        r += i;\n    }\n    return r;", "The sum of `n`, `n - 2`, `n - 4`, and so on, as long as the number is positive", ["The sum of all whole numbers from 1 to `n`", "Half of `n`", "The sum of the even numbers up to `n`, for every `n`"], "`i` begins at `n` and becomes smaller by 2.", lambda n: sum(range(n, 0, -2)), [lambda n: n * (n + 1) // 2, lambda n: n // 2, lambda n: sum(range(2, n + 1, 2))]),
     ("int r = 1;\n    for (int i = 0; i < n; i++) {\n        r *= 2;\n    }\n    return r;", "2 to the power `n`", ["`n` to the power 2", "2 multiplied by `n`", "2 to the power `n - 1`"], "`r` is doubled `n` times, and it begins at 1.", lambda n: 2 ** n, [lambda n: n * n, lambda n: 2 * n, lambda n: 2 ** (n - 1)]),
     ("int r = 0;\n    for (int i = 1; i <= n; i++) {\n        r += 2 * i - 1;\n    }\n    return r;", "The sum of the first `n` odd numbers", ["The sum of the odd numbers that are not greater than `n`", "The number of odd numbers up to `n`", "The sum of the first `n` even numbers"], "`2 * i - 1` gives 1, 3, 5, and so on, and there are `n` of these numbers.", lambda n: n * n, [lambda n: sum(range(1, n + 1, 2)), lambda n: (n + 1) // 2, lambda n: n * (n + 1)]),
     ("int r = n;\n    for (int i = n - 1; i > 1; i--) {\n        if (n % i == 0) {\n            r = i;\n        }\n    }\n    return r;", "The smallest divisor of `n` that is greater than 1", ["The largest divisor of `n` that is less than `n`", "The number of divisors of `n`", "The last digit of `n`"], "`i` goes down, and each new divisor replaces the one before. So the last one stays, and it is the smallest.", lambda n: next(i for i in range(2, n + 1) if n % i == 0), [lambda n: next(i for i in range(n - 1, 0, -1) if n % i == 0), lambda n: sum(n % i == 0 for i in range(1, n + 1)), lambda n: n % 10])]
    i = R.randrange(len(Q)); b, r, w, y, f, fs = Q[i]; nm = R.choice(["mystery", "calc", "compute", "secret"]); d = f"public static int {nm}(int n) {{\n    {b}\n}}"; ns = [6, 7, 9, 10]; k = R.randint(5, 10) if i not in (0,) else R.randint(4, 7)
    if R.random() < .35:
        CHK.append(([d], "\n".join(f'System.out.print({nm}({n}) + " ");' for n in ns), "eq", "".join(f"{f(n)} " for n in ns), {})); assert all(any(g(n) != f(n) for n in ns) for g in fs), i
        return mc(f"What does this method return for a whole number `n` that is greater than 1?\n\n{J(d)}", r, w, y, key=f"what{i}{nm}")
    return go(R, f"System.out.println({nm}({k}));", y + f" {r} is returned.".replace("`n`", f"{k}") if False else y, decl=d, wrong=[str(g(k)) for g in fs])
@tpl("j24_find", 2)
def _(R):
    a, b = R.randint(5, 30), R.randint(3, 9); n = a + R.randint(12, 30); f = R.randrange(2); r = R.randint(1, b - 1)
    if f: return go(R, f"int last = -1;\nfor (int i = {a}; i <= {n}; i++) {{\n    if (i % {b} == {r}) {{\n        last = i;\n    }}\n}}\nSystem.out.println(last);", f"Each number with the remainder {r} after the division by {b} replaces the one before. So the **last** such number stays.", wrong=[next(i for i in range(a, n + 1) if i % b == r), n, sum(i % b == r for i in range(a, n + 1)), -1])
    return go(R, f"int count = 0;\nfor (int i = {a}; i <= {n}; i++) {{\n    if (i % {b} == {r}) {{\n        count++;\n    }}\n}}\nSystem.out.println(count);", f"The numbers from {a} to {n} with the remainder {r} after the division by {b} are counted: {', '.join(str(i) for i in range(a, n + 1) if i % b == r)}.", wrong=[n - a + 1, (n - a) // b + 2, next(i for i in range(a, n + 1) if i % b == r)])
deckj("j24_deck", 1, """
In which order do the parts of `for (A; B; C) { D }` run? | A, B, D, C, B, D, C, … | A, B, C, D, B, C, D, … ;; A, D, B, C, D, B, C, … ;; B, A, D, C, B, A, D, … | A runs once. B is checked before each pass, and C runs after the body.
How many times is the condition of `for (int i = 0; i < 5; i++)` checked? | 6 | 5 ;; 4 ;; 1 | It is true five times, and the sixth check ends the loop.
What is an off-by-one error? | A loop runs one time too many or too few | A variable with a wrong name ;; A loop that never starts ;; A missing semicolon | The typical cause is `<` instead of `<=`.
What happens when a program uses `i` after the loop `for (int i = 0; i < 5; i++) { … }`? | It does not compile, because `i` exists only in the loop | `i` is 5 ;; `i` is 4 ;; `i` is 0 | A variable that is declared in the header of the loop cannot be seen outside.
Which condition lets `i` take all indexes of a `String` `s`, if it begins at 0? | `i < s.length()` | `i <= s.length()` ;; `i < s.length() - 1` ;; `i == s.length()` | The last index is `s.length() - 1`.
Which header lets `i` go through the indexes of `s` from the last one to the first one? | `for (int i = s.length() - 1; i >= 0; i--)` | `for (int i = s.length(); i > 0; i--)` ;; `for (int i = s.length() - 1; i > 0; i--)` ;; `for (int i = s.length(); i >= 0; i--)` | It begins at the last index, and 0 is included.
When do a `for` loop and a `while` loop do the same? | When the start, the condition, and the change are the same | Never ;; Only when the body is empty ;; Only for strings | A `for` loop puts the three parts into one line.
What does the body of `for (int i = 5; i < 5; i++)` do? | It never runs | It runs once ;; It runs five times ;; It runs without end | The condition is false before the first pass.
Which part of a `for` loop runs after every pass of the body? | The third part, for example `i++` | The first part, for example `int i = 0` ;; None of them ;; All three parts | After that the condition is checked again.
""")
facts1("j24_facts", 1, "the `for` loop", """
+ The first part of the header runs only once
+ The counter can also become smaller, as in `i--`
+ The body may run zero times
+ `for (int i = 0; i < n; i++)` and `for (int i = 1; i <= n; i++)` run the same number of times
+ The third part runs after the body
+ The counter can change by more than 1
- The condition is checked only once
- `for (int i = 0; i <= 5; i++)` runs five times
- The third part runs before the first pass
- The counter must always begin at 0
- A `for` loop always runs at least once
- The counter that is declared in the header can be used after the loop
""")
# ---- 2.5 nested loops ----
@tpl("j25_count", 1)
def _(R):
    a, b = R.randint(2, 9), R.randint(2, 9); f = R.randrange(4); h1 = f"for (int i = 0; i < {a}; i++)"; h2, n, y = [(f"for (int j = 0; j < {b}; j++)", a * b, f"The inner loop runs {b} times in each of the {a} passes of the outer loop: {a} × {b} = {a * b}."), ("for (int j = 0; j < i; j++)", a * (a - 1) // 2, f"The inner loop runs 0, 1, 2, … times, and {a - 1} times in the last pass. The sum is {a * (a - 1) // 2}."), ("for (int j = 0; j <= i; j++)", a * (a + 1) // 2, f"The inner loop runs 1, 2, 3, … times, and {a} times in the last pass. The sum is {a * (a + 1) // 2}."), (f"for (int j = i; j < {a}; j++)", a * (a + 1) // 2, f"The inner loop runs {a} times at first, and then one time fewer in each pass, down to 1. The sum is {a * (a + 1) // 2}.")][f]
    return prints(R, f"int count = 0;\n{h1} {{\n    {h2} {{\n        count++;\n    }}\n}}\nSystem.out.println(count);", n, [a + b if f == 0 else a * a, (a - 1) * (b - 1) if f == 0 else a * (a + 1) // 2 if f == 1 else a * (a - 1) // 2, (a + 1) * b if f == 0 else 2 * a], y)
@tpl("j25_tri", 2)
def _(R):
    n, m = R.randint(3, 5), R.randint(3, 5); ch = R.choice(['"*"', "i", "j", '"#"', "i + j"]); f = R.randrange(4); h = [f"for (int j = 1; j <= i; j++)", f"for (int j = i; j <= {n}; j++)", f"for (int j = 1; j <= {m}; j++)", "for (int j = i; j >= 1; j--)"][f]
    c = f"for (int i = 1; i <= {n}; i++) {{\n    {h} {{\n        System.out.print({'(' + ch + ')' if '+' in ch else ch});\n    }}\n    System.out.println();\n}}"; m_ = [(h, "for (int j = 1; j < i; j++)"), (h, f"for (int j = i; j <= {n}; j++)"), (h, "for (int j = 1; j <= i; j++)"), (h, f"for (int j = 1; j <= {n}; j++)"), (h, "for (int j = i; j >= 1; j--)")]
    if ch in ("i", "j"): m_.insert(0, (f"print({ch})", f"print({'j' if ch == 'i' else 'i'})"))
    return go(R, c, f"The outer loop makes {n} lines. In the line `i` the inner loop runs " + ["`i` times.", f"from `i` to {n}, so each line is shorter by one.", f"{m} times.", "`i` times, and `j` goes down from `i` to 1."][f] + " `println` moves to the next line after each pass of the outer loop.", muts=[x for x in m_ if x[0] != x[1]])
@tpl("j25_pick", 2)
def _(R):
    n = R.randint(3, 5); ch = R.choice(["*", "#", "+", "o"]); P = [("growing lines", "int j = 1; j <= i; j++", lambda i: i), ("shrinking lines", f"int j = i; j <= {n}; j++", lambda i: n - i + 1), ("a square", f"int j = 1; j <= {n}; j++", lambda i: n), ("lines that grow by two", "int j = 1; j < 2 * i; j++", lambda i: 2 * i - 1), ("lines of even length", "int j = 1; j <= 2 * i; j++", lambda i: 2 * i)]; i = R.randrange(5); w = [p[1] for k, p in enumerate(P) if k != i]; out = "\n".join(ch * P[i][2](k) for k in range(1, n + 1)) + "\n"
    c = f"for (int i = 1; i <= {n}; i++) {{\n    for (§) {{\n        System.out.print(\"{ch}\");\n    }}\n    System.out.println();\n}}"; return pick(R, f"Which header of the inner loop makes the code print this pattern?\n\n{J(out)}\n\n{J(c.replace('§', '/* header */'))}", P[i][1], R.sample(w, 3), c, out, "Count the characters in each line: " + ", ".join(str(P[i][2](k)) for k in range(1, n + 1)) + f". In the line `i` the inner loop has to run this many times.", key=f"pat{i}{n}{ch}")
@tpl("j25_sum", 2)
def _(R):
    a, b = R.randint(2, 4), R.randint(2, 4); f = R.randrange(4); k = R.randint(2, 4)
    c, y = [(f"int s = 0;\nfor (int i = 1; i <= {a}; i++) {{\n    for (int j = 1; j <= {b}; j++) {{\n        s += i * j;\n    }}\n}}\nSystem.out.println(s);", f"Every product `i * j` is added. The sum is (1 + … + {a}) × (1 + … + {b}) = {a * (a + 1) // 2} × {b * (b + 1) // 2}."), (f"int s = 0;\nfor (int i = 0; i < {a + 1}; i++) {{\n    s += i;\n    for (int j = 0; j < {b}; j++) {{\n        s++;\n    }}\n}}\nSystem.out.println(s);", f"In each pass of the outer loop `i` is added once, and 1 is added {b} times."), (f"int s = 0;\nfor (int i = 1; i <= {a + 1}; i++) {{\n    for (int j = i; j <= {a + 1}; j++) {{\n        s += j;\n    }}\n}}\nSystem.out.println(s);", "The inner loop begins at `i`, so the number `j` is added `j` times in all."), (f"int s = 0;\nfor (int i = 1; i <= {a + 2}; i++) {{\n    for (int j = 1; j <= {b + 2}; j++) {{\n        if ((i + j) % {k} == 0) {{\n            s++;\n        }}\n    }}\n}}\nSystem.out.println(s);", f"The pairs whose sum is divisible by {k} are counted.")][f]
    return go(R, c, y, muts=[("i <= ", "i < ") if f != 1 else ("i = 0", "i = 1"), ("j <= ", "j < ") if f != 1 else ("j = 0", "j = 1"), ("s = 0", "s = 1")], watch="i s")
@tpl("j25_str", 3)
def _(R):
    f = R.randrange(3); w = R.choice(["banana", "level", "pepper", "coffee", "letter", "papaya", "mirror", "success", "rabbit", "kitten", "balloon", "address", "tomato", "cocoa", "giggle", "noon", "puzzle", "hobby", "apple", "cheese"]); q = R.choice(["cab", "dog", "sun", "red", "fox", "map", "ice", "tea", "pen", "key", "box", "hat", "one", "sky"])
    if f == 0: return go(R, f'String s = "{w}";\nint count = 0;\nfor (int i = 0; i < s.length(); i++) {{\n    for (int j = i + 1; j < s.length(); j++) {{\n        if (s.substring(i, i + 1).equals(s.substring(j, j + 1))) {{\n            count++;\n        }}\n    }}\n}}\nSystem.out.println(count);', "Every pair of two places is compared once. The pairs with equal letters are counted. A letter that occurs three times gives three pairs, and two times gives one.", muts=[("j = i + 1", "j = i"), ("j = i + 1", "j = 0")], wrong=[len(w) - len(set(w)), len(set(w)), sum(w.count(c) > 1 for c in set(w))])
    if f == 1: return go(R, f'String s = "{q}";\nfor (int i = 0; i < s.length(); i++) {{\n    for (int j = i + 1; j <= s.length(); j++) {{\n        System.out.print(s.substring(i, j) + " ");\n    }}\n}}', "`i` is the beginning of a part, and `j` is its end, which is not included. So all parts of the word are printed, ordered by their beginning.", muts=[("j = i + 1; j <= s", "j = i + 1; j < s"), ("j = i + 1", "j = i + 2"), ("i = 0", "i = 1"), ("s.substring(i, j)", "s.substring(i)")])
    k = R.randint(2, 3); return go(R, f'String s = "{q}";\nString r = "";\nfor (int i = 0; i < s.length(); i++) {{\n    for (int j = 0; j {R.choice(["<=", "<"])} {k if R.random() < .5 else "i"}; j++) {{\n        r += s.substring(i, i + 1);\n    }}\n}}\nSystem.out.println(r);', "The inner loop repeats the letter with the index `i`. Count its passes for each `i`.", wrong=["".join(c * n for c in q) for n in (2, 3, 4)] + ["".join(c * (i + d) for i, c in enumerate(q)) for d in (0, 1, 2)] + [q * 2])
@tpl("j25_grow", 3)
def _(R):
    f = R.randrange(5); n0 = R.choice([10, 20, 50, 100]); k = R.choice([2, 3, 5]); Q = [("for (int i = 0; i < n; i++) {\n    for (int j = 0; j < n; j++) {\n        count++;\n    }\n}", lambda n: n * n, k * k, "The body runs `n * n` times."), (f"for (int i = 0; i < n; i++) {{\n    for (int j = 0; j < {R.choice([4, 8, 10])}; j++) {{\n        count++;\n    }}\n}}", None, k, "The inner loop always has the same number of passes, so the whole number grows like `n`."), ("for (int i = 0; i < n; i++) {\n    count++;\n}\nfor (int j = 0; j < n; j++) {\n    count++;\n}", None, k, "The loops stand one after the other. The body runs `n + n` times, and this grows like `n`."), ("for (int i = 0; i < n; i++) {\n    for (int j = 0; j < n; j++) {\n        for (int m = 0; m < n; m++) {\n            count++;\n        }\n    }\n}", None, k ** 3, "The body runs `n * n * n` times."), (f"for (int i = 0; i < n; i++) {{\n    for (int j = 0; j < 2 * n; j++) {{\n        count++;\n    }}\n}}", None, k * k, "The body runs `2 * n * n` times.")][f]
    n1 = 10; CHK.append(([], f"int[] r = new int[2];\nfor (int q = 0; q < 2; q++) {{ int n = q == 0 ? {n1} : {n1 * k}; int count = 0;\n{Q[0]}\nr[q] = count; }}\nSystem.out.print(r[1] / r[0]);", "eq", str(Q[2]), {}))
    c = {k * k: f"{k * k} times as large", k: f"{k} times as large", k ** 3: f"{k ** 3} times as large", 1: "It does not change", 2 * k: f"{2 * k} times as large"}; v = Q[2]; w = [x for x in (k, k * k, k ** 3, 1, 2 * k) if x != v]; w = list(dict.fromkeys(w))[:3]
    return mc(f"`count` begins at 0. The number `n` changes from {n0} to {n0 * k}. How does the final value of `count` change?\n\n{J(Q[0])}", c[v], [c[x] for x in w], Q[3] + f" When `n` becomes {k} times as large, the result becomes {v} times as large.", keep=False)
deckj("j25_deck", 1, """
How often does the body of the inner loop run if the outer loop has 4 passes and the inner loop always has 6? | 24 times | 10 times ;; 6 times ;; 4 times | The inner loop starts again in every pass of the outer loop: 4 × 6 = 24.
What happens with the counter of the inner loop in each new pass of the outer loop? | It begins again at its starting value | It goes on from the last value ;; It takes the value of the outer counter ;; It is set to −1 | The header of the inner loop is carried out from the beginning.
Which loop ends first? | The inner loop ends all its passes before the outer loop goes on | The outer loop ends before the inner one ;; Both end at the same moment ;; They run at the same time | One pass of the outer loop contains all passes of the inner loop.
Where must `System.out.println();` stand so that each pass of the outer loop makes one line? | After the inner loop, but still in the body of the outer loop | In the body of the inner loop ;; Before both loops ;; After both loops | It runs once in every pass of the outer loop.
What is a statement execution count? | The number of times that a statement runs | The number of statements in a program ;; The number of lines of code ;; The number of errors | It shows how the work of an algorithm grows with the size of the data.
Why do nested loops usually have different counters, such as `i` and `j`? | Each loop needs its own variable, and Java does not allow a second local variable with the same name there | It makes the program faster ;; It is only a custom without any reason ;; The names have to be in alphabetical order | A second `int i` inside of the first loop does not compile.
An outer loop goes over the rows and an inner loop over the columns. What does one pass of the outer loop do? | It works on one whole row | It works on one whole column ;; It works on one cell ;; It works on the whole table | The inner loop visits all columns of the row.
""")
facts1("j25_facts", 1, "nested loops", """
+ The inner loop runs completely in each pass of the outer loop
+ The inner loop may use the counter of the outer loop
+ The number of passes of the inner loop can be different in each pass of the outer loop
+ A `while` loop can stand inside of a `for` loop
+ If both loops have `n` passes, the body runs `n * n` times
+ The inner loop may run zero times in some passes
- The body of the inner loop runs as often as the outer loop
- The two loops run at the same time
- The number of passes is the sum of the passes of both loops
- The inner loop must have more passes than the outer one
- The outer counter grows after each pass of the inner loop
- Only `for` loops can be nested
""")
