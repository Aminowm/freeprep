"""TMUA, paper 2: logic, necessary and sufficient conditions, errors in proofs, proof. English only.
Truth is checked by going through all the small cases, not by hand."""
import math, itertools
from .core import *
from .tmua import sq, co
THREE = ["None of them", "I only", "II only", "III only", "I and II only", "I and III only", "II and III only", "I, II and III"]
def three(stem, sts, tr, why, **kw):
    i = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)].index(tuple(int(bool(t)) for t in tr))
    return fixed(stem[0] + "\n\n" + "\n\n".join(f"**{n}.** {s}" for n, s in zip(("I", "II", "III"), sts)) + "\n\n" + stem[1], THREE, i, why, **kw)
cap = lambda s: s if s.startswith("$") else s[0].upper() + s[1:]
GRID = [F(i, 4) for i in range(-72, 73)]
isp = lambda n: n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))

# ================= 2.1 The logic of arguments =================
WORLDS = [("student in the class", [("speaks French", "does not speak French"), ("plays chess", "does not play chess"), ("has a bike", "does not have a bike"), ("passed the test", "did not pass the test"), ("likes maths", "does not like maths")]),
  ("number in the list", [("is even", "is odd"), ("is greater than 10", "is at most 10"), ("is prime", "is not prime"), ("is a square", "is not a square"), ("is divisible by 3", "is not divisible by 3")]),
  ("shop in the street", [("is open on Sunday", "is closed on Sunday"), ("sells bread", "does not sell bread"), ("takes cards", "does not take cards"), ("has a car park", "does not have a car park")]),
  ("triangle in the picture", [("is right-angled", "is not right-angled"), ("is isosceles", "is not isosceles"), ("is red", "is not red"), ("has an area of at least 5 cm²", "has an area of less than 5 cm²")]),
  ("train on this line", [("stops at the airport", "does not stop at the airport"), ("has a dining car", "does not have a dining car"), ("leaves before noon", "leaves at noon or later"), ("is electric", "is not electric")])]
@tpl("tl_neg", 1)
def _(R):
    s, ps = R.choice(WORLDS); (p, np) = R.choice(ps); k = R.randrange(2); al = {"all": f"Every {s} {p}", "some": f"At least one {s} {p}", "no": f"No {s} {p}", "somenot": f"At least one {s} {np}", "one": f"Exactly one {s} {p}", "onenot": f"Exactly one {s} {np}"}
    a, r, w = [("all", "somenot", ["no", "some", "onenot", "one"]), ("some", "no", ["all", "somenot", "one", "onenot"])][k]
    return mc(f"What is the negation of this statement?\n\n**{al[a]}.**", al[r], [al[z] for z in w], "The negation must be true exactly when the statement is false. " + ("One exception is enough to make a statement about all of them false." if k == 0 else "The statement is false only when there is not a single one."), key=al[a])
@tpl("tl_neg2", 2)
def _(R):
    s, ps = R.choice(WORLDS); (p, np), (q, nq) = R.sample(ps, 2); k = R.randrange(4); E, A = f"At least one {s}", f"Every {s}"; one = s.split()[0]
    st, r, w, e = [(f"{A} {p} and {q}", f"{E} {np} or {nq}", [f"{E} {np} and {nq}", f"{A} {np} or {nq}", f"{A} {np} and {nq}", f"{E} {p} or {q}"], "One exception is enough, and for the exception it is enough to fail one of the two parts."),
      (f"{E} {p} or {q}", f"{A} {np} and {nq}", [f"{A} {np} or {nq}", f"{E} {np} and {nq}", f"{E} {np} or {nq}", f"{A} {p} and {q}"], "There must be no such case at all, so both parts must fail for every one."),
      (f"{E} {p} and {q}", f"{A} {np} or {nq}", [f"{A} {np} and {nq}", f"{E} {np} or {nq}", f"{E} {np} and {nq}", f"{A} {p} or {q}"], "There must be no case with both parts, so at least one part must fail for every one."),
      (f"If a {s} {p}, then this {one} {q}", f"{E} {p} and {nq}", [f"If a {s} {p}, then this {one} {nq}", f"If a {s} {np}, then this {one} {nq}", f"{E} {np} and {q}", f"{A} {p} and {nq}"], "An if-then statement is false only when there is a case where the first part is true and the second one is false.")][k]
    return mc(f"What is the negation of this statement? The word “or” includes the case of both.\n\n**{st}.**", r, w, e, key=st)
@tpl("tl_neg3", 3)
def _(R):
    k, c = R.randrange(5), R.randint(1, 20); V = R.choice(["real", "positive", "integer"]); a = "an" if V == "integer" else "a"; op, no = R.choice([(">", r"\le"), ("<", r"\ge"), ("=", r"\ne")]); ex = R.choice(["x + y", "xy", "x - y", "x^2 + y", "x - 2y"]); num = {"real": "real number", "positive": "positive number", "integer": "integer"}[V]; A, E = f"For every {num} ", f"There is {a} {num} "
    X1, Y1 = "$x$", "$y$"; rel = lambda o: f"${ex} {o} {c}$"
    st = [f"{A}$x$ there is {a} {num} $y$ such that {rel(op)}", f"{E}$x$ such that for every {num} $y$, {rel(op)}", f"For all {num}s $x$ and $y$, {rel(op)}", f"{E}$x$ and {a} {num} $y$ such that {rel(op)}", f"{A}$x$ there is {a} {num} $y$ such that {rel(op)}"][k]
    r = [f"{E}$x$ such that for every {num} $y$, {rel(no)}", f"{A}$x$ there is {a} {num} $y$ such that {rel(no)}", f"{E}$x$ and {a} {num} $y$ such that {rel(no)}", f"For all {num}s $x$ and $y$, {rel(no)}", f"{E}$x$ such that for every {num} $y$, {rel(no)}"][k]
    al = [f"{E}$x$ such that for every {num} $y$, {rel(no)}", f"{A}$x$ there is {a} {num} $y$ such that {rel(no)}", f"{E}$x$ and {a} {num} $y$ such that {rel(no)}", f"For all {num}s $x$ and $y$, {rel(no)}", f"{E}$x$ such that for every {num} $y$, {rel(op)}"]; w = [z for z in al if z not in (r, st)]; R.shuffle(w)
    return mc(f"What is the negation of this statement?\n\n**{st}.**", r, w, "Read the statement from left to right. “For every” becomes “there is”, “there is” becomes “for every”, and the relation at the end becomes its opposite. The order of $x$ and $y$ stays the same.", key=st)
def implications(R):
    k, j, a = R.choice([2, 3, 5, 7]), R.choice([2, 3, 4, 5]), R.randint(1, 12)
    return R.choice([(f"$n$ is divisible by {k * j}", f"$n$ is not divisible by {k * j}", f"$n$ is divisible by {k}", f"$n$ is not divisible by {k}"), (f"$x > {a}$", f"$x \\le {a}$", f"$x^2 > {a * a}$", f"$x^2 \\le {a * a}$"), (f"$x < -{a}$", f"$x \\ge -{a}$", f"$|x| > {a}$", f"$|x| \\le {a}$"),
      ("it rains", "it does not rain", "the match is cancelled", "the match is not cancelled"), (f"$a + b > {2 * a}$", f"$a + b \\le {2 * a}$", f"$a > {a}$ or $b > {a}$", f"$a \\le {a}$ and $b \\le {a}$"), ("the triangle is equilateral", "the triangle is not equilateral", "the triangle is isosceles", "the triangle is not isosceles"),
      (f"$n$ is a prime greater than {k}", f"$n$ is not a prime greater than {k}", f"$n$ is not divisible by {k}", f"$n$ is divisible by {k}"), (f"$ab = {a}$", f"$ab \\ne {a}$", "$a \\ne 0$ and $b \\ne 0$", "$a = 0$ or $b = 0$"), ("the lamp is on", "the lamp is off", "the switch is closed", "the switch is open"), (f"$x = {a}$", f"$x \\ne {a}$", f"$x^2 = {a * a}$", f"$x^2 \\ne {a * a}$"), (f"the code starts with {a}", f"the code does not start with {a}", "the door opens", "the door stays closed")])
@tpl("tl_contra", 1)
def _(R):
    a, na, b, nb = implications(R); k = R.randrange(3); I = lambda p, q: f"If {p}, then {q}"; st = I(a, b)
    ask, r, w, e = [("What is the contrapositive of this statement?", I(nb, na), [I(b, a), I(na, nb), I(a, nb), I(nb, a)], "To write the contrapositive, swap the two parts and negate both."), ("What is the converse of this statement?", I(b, a), [I(nb, na), I(na, nb), I(b, na), I(a, nb)], "To write the converse, swap the two parts and change nothing else."), ("Which statement means the same as this one?", I(nb, na), [I(b, a), I(na, nb), I(a, nb), I(nb, a)], "A statement and its contrapositive are always true together. The converse is a different statement.")][k]
    return mc(f"{ask}\n\n**{st}.**", r, w, e, key=f"{k}{st}")
def conds(R, v="x"):
    a, b = sorted(R.sample(range(-6, 9), 2)); c = R.randint(1, 7)
    return R.choice([(f"${v} > {a}$", lambda x: x > a), (f"${v} < {b}$", lambda x: x < b), (f"${v}^2 > {c * c}$", lambda x: x * x > c * c), (f"${v}^2 < {c * c}$", lambda x: x * x < c * c), (f"${a} < {v} < {b}$", lambda x: a < x < b), (f"${v}^3 > {c ** 3}$", lambda x: x > c), (f"$|{v}| < {c}$", lambda x: abs(x) < c), (f"$({v} {sg(-a)})({v} {sg(-b)}) < 0$".replace(f"({v} + 0)", v), lambda x: a < x < b), (f"$({v} {sg(-a)})({v} {sg(-b)}) > 0$".replace(f"({v} + 0)", v), lambda x: x < a or x > b), (f"${v} = {c}$", lambda x: x == c), (f"${v}^2 = {c * c}$", lambda x: x * x == c * c), (f"${v} \\ge {c}$", lambda x: x >= c), (f"$|{v}| > {c}$", lambda x: abs(x) > c), (f"$2^{v} > {2 ** c}$", lambda x: x > c), (f"$\\frac{{1}}{{{v}}} > \\frac{{1}}{{{c}}}$", lambda x: 0 < x < c)])
imp = lambda f, g, D=GRID: all(g(x) for x in D if f(x))
def example(f, g, D=GRID):
    """The simplest number for which f is true and g is false."""
    return min((x for x in D if f(x) and not g(x)), key=lambda x: (x.denominator if isinstance(x, F) else 1, abs(x), -x), default=None)
def related(R, want=None, v="x"):
    """Two conditions, with a given relation: 1 = sufficient, 2 = necessary, 3 = both, 0 = neither."""
    for _ in range(400):
        (a, f), (b, g) = conds(R, v), conds(R, v); s, n = imp(f, g), imp(g, f); k = s + 2 * n
        if a != b and (want is None or k == want) and any(map(f, GRID)) and any(map(g, GRID)): return a, f, b, g, k
    return None
@tpl("tl_truth", 2)
def _(R):
    z = related(R, R.choice([0, 1, 2, 3]))
    if z is None: return None
    a, f, b, g, k = z; s, c = k & 1, k >> 1; e1, e2 = example(f, g), example(g, f)
    return three((f"Consider the statement about real numbers $x$: **if {a}, then {b}**.", "Which of them are true?"), ["the statement", "its converse", "its contrapositive"], (s, c, s), ("The statement is true. " if s else f"The statement is false: for example, $x = {fr(e1)}$. ") + ("The converse is true. " if c else f"The converse is false: for example, $x = {fr(e2)}$. ") + "The contrapositive is true exactly when the statement is true.")
@tpl("tl_only", 2)
def _(R):
    p, np, q, nq = implications(R); k = R.randrange(6); I = lambda a, b: f"If {a}, then {b}"; P, Q = cap(p), cap(q)
    st, r, e = [(f"{P} only if {q}", 0, "“P only if Q” says that P cannot be true without Q: if P, then Q"), (f"{P} if {q}", 1, "“P if Q” is the same as “if Q, then P”"), (f"{P} whenever {q}", 1, "“P whenever Q” is the same as “if Q, then P”"), (f"It cannot be that {p} unless {q}", 0, "P is impossible without Q: if P, then Q"), (f"For it to be true that {p}, it is necessary that {q}", 0, "Without the necessary condition Q the statement P is impossible: if P, then Q"), (f"For it to be true that {p}, it is enough that {q}", 1, "The sufficient condition Q guarantees P: if Q, then P")][k]
    al = [I(p, q), I(q, p)]; return mc(f"Which statement means the same as this one?\n\n**{st}.**", al[r], [al[1 - r], I(p, nq), I(np, q), f"{P}, and {q}"], e + ".", key=f"{k}{st}")
@tpl("tl_cards", 2)
def _(R):
    V, C = "AEIU", "BDFGKLMRST"; kind = R.randrange(3); v, c, e, o = R.choice(V), R.choice(C), R.choice([2, 4, 6, 8]), R.choice([3, 5, 7, 9]); cs = [v, c, str(e), str(o)]; R.shuffle(cs)
    rule, need, w = [("If there is a vowel on one side, then there is an even number on the other side", {v, str(o)}, "The vowel must have an even number behind it, and the odd number must not have a vowel behind it. Nothing behind the consonant or the even number can break the rule."), ("If there is an even number on one side, then there is a vowel on the other side", {str(e), c}, "The even number must have a vowel behind it, and the consonant must not have an even number behind it. Nothing behind the vowel or the odd number can break the rule."), ("If there is a consonant on one side, then there is an odd number on the other side", {c, str(e)}, "The consonant must have an odd number behind it, and the even number must not have a consonant behind it. Nothing behind the vowel or the odd number can break the rule.")][kind]
    nm = lambda s: " and ".join(z for z in cs if z in s); al = [nm(set(z)) for n in (1, 2) for z in itertools.combinations(cs, n)] + ["All four"]; r = nm(need); w_ = [z for z in al if z != r]; R.shuffle(w_)
    return mc(f"Each card has a letter on one side and a number on the other side. You see four cards: **{', '.join(cs)}**. Which cards must you turn over to check this rule?\n\n**{rule}.**", r, w_[:4], w)
QS = [("For every real $x$ there is a real $y$ with $y > x$", 1, "take $y = x + 1$"), ("There is a real $y$ with $y > x$ for every real $x$", 0, "there is no greatest real number"), ("For every real $x$ there is a real $y$ with $x + y = 0$", 1, "take $y = -x$"), ("There is a real $y$ with $x + y = 0$ for every real $x$", 0, "one $y$ cannot fit all $x$"), ("There is a real $y$ with $xy = 0$ for every real $x$", 1, "$y = 0$ fits"), ("For every real $x$ there is a real $y$ with $xy = 1$", 0, "it fails for $x = 0$"), ("For every real $x$ there is a real $y$ with $y^2 = x$", 0, "it fails for negative $x$"), ("For every real $x$ there is a real $y$ with $y^3 = x$", 1, "take the cube root"), ("There is an integer $n$ with $n^2 = n$", 1, "$n = 1$ fits"), ("For every integer $n$, $n^2 > n$", 0, "it fails for $n = 0$"), ("For every integer $n$, $n^2 + n$ is even", 1, "one of $n$ and $n + 1$ is even"), ("For all real $a$ and $b$, $|a + b| = |a| + |b|$", 0, "it fails for $a = 1$, $b = -1$"), ("For every real $x$, $x^2 \\ge x$", 0, "it fails for $x = \\frac{1}{2}$"), ("For every real $x > 1$, $x^2 > x$", 1, "multiply $x > 1$ by the positive number $x$"), ("There are irrational numbers $a$ and $b$ with a rational sum", 1, "for example, $\\sqrt{2}$ and $-\\sqrt{2}$"), ("The product of any two irrational numbers is irrational", 0, "$\\sqrt{2} \\cdot \\sqrt{2} = 2$"), ("For every positive $x$ there is a positive $y$ with $y < x$", 1, "take $y = \\frac{x}{2}$"), ("There is a positive $y$ with $y < x$ for every positive $x$", 0, "there is no least positive number"), ("For every real $x$, $\\sqrt{x^2} = x$", 0, "it fails for negative $x$"), ("There is a real $x$ with $\\sin 2x = 2\\sin x$", 1, "$x = 0$ fits"), ("For every real $x$, $\\sin 2x = 2\\sin x$", 0, "it fails for $x = \\frac{\\pi}{2}$"), ("There is a real $x$ with $2^x = x^2$", 1, "$x = 2$ fits"), ("For every positive integer $n$, $n^2 + n + 17$ is prime", 0, "for $n = 17$ it is divisible by 17"), ("There is a real $x$ with $x^2 + 2x + 2 = 0$", 0, "$x^2 + 2x + 2 = (x + 1)^2 + 1 > 0$"), ("For every integer $n$ there is an integer $m$ with $m = 2n$", 1, "twice an integer is an integer"), ("For every integer $n$ there is an integer $m$ with $2m = n$", 0, "it fails for odd $n$")]
@tpl("tl_quant", 3)
def _(R):
    z = R.sample(QS, 3); return three(("Consider three statements.", "Which of them are true?"), [q[0] + "." for q in z], [q[1] for q in z], " ".join(f"{n} is {'true' if q[1] else 'false'}: {q[2]}." for n, q in zip(("I", "II", "III"), z)))
NM = [("Ann", "Ben", "Cara"), ("Dina", "Egor", "Filip"), ("Kim", "Leo", "Mia"), ("Nora", "Oskar", "Pia"), ("Rita", "Sam", "Tom"), ("Aru", "Bek", "Dana")]
@tpl("tl_liars", 3)
def _(R):
    n = R.choice(NM); S = []
    for i in range(3):
        o = [j for j in range(3) if j != i]; a, b = R.sample(o, 2)
        S.append(R.choice([(f"{n[a]} is a liar", lambda t, a=a: not t[a]), (f"{n[a]} always tells the truth", lambda t, a=a: t[a]), (f"Exactly one of us is a liar", lambda t: sum(t) == 2), (f"Exactly two of us are liars", lambda t: sum(t) == 1), (f"All three of us are liars", lambda t: sum(t) == 0), (f"{n[a]} and {n[b]} are both liars", lambda t, a=a, b=b: not t[a] and not t[b]), (f"At least one of {n[o[0]]} and {n[o[1]]} is a liar", lambda t, a=a, b=b: not (t[a] and t[b])), (f"{n[a]} and {n[b]} are of the same kind", lambda t, a=a, b=b: t[a] == t[b])]))
    ok = [t for t in itertools.product((1, 0), repeat=3) if all(bool(t[i]) == bool(S[i][1](t)) for i in range(3))]
    if len(ok) != 1 or len({s[0] for s in S}) < 3: return None
    t = ok[0]; nm = ["Nobody", n[0], n[1], n[2], f"{n[0]} and {n[1]}", f"{n[0]} and {n[2]}", f"{n[1]} and {n[2]}", "All three"]; i = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)].index(t)
    return fixed("Each of three people either always tells the truth or always lies. They say:\n\n" + "\n\n".join(f"{a}: “{s[0]}.”" for a, s in zip(n, S)) + "\n\nWho tells the truth?", nm, i, f"Check the possible cases. If {'nobody tells' if i == 0 else 'all three tell' if i == 7 else nm[i] + (' tells' if i < 4 else ' tell')} the truth, then " + ", ".join(f"the words of {a} are {'true' if x else 'false'}" for a, x in zip(n, t)) + ", as it should be. Each of the other seven cases gives a contradiction.", key=repr([s[0] for s in S]))
@tpl("tl_boxes", 3)
def _(R):
    m, L_ = 4, []
    for i in range(m):
        a, b = R.sample([j for j in range(m) if j != i], 2); L_.append(R.choice([("The prize is here", lambda p, i=i: p == i), ("The prize is not here", lambda p, i=i: p != i), (f"The prize is in box {a + 1}", lambda p, a=a: p == a), (f"The prize is not in box {a + 1}", lambda p, a=a: p != a), (f"The prize is in box {min(a, b) + 1} or in box {max(a, b) + 1}", lambda p, a=a, b=b: p in (a, b))]))
    k = R.choice([1, 2, 3]); ok = [p for p in range(m) if sum(bool(f(p)) for _, f in L_) == k]
    if len(ok) != 1: return None
    return fixed(f"A prize is in one of four boxes. The labels on them say:\n\n" + "\n\n".join(f"Box {i + 1}: “{l[0]}.”" for i, l in enumerate(L_)) + f"\n\nExactly {['', 'one', 'two', 'three'][k]} of the labels {'is' if k == 1 else 'are'} true. Where is the prize?", [f"In box {i + 1}" for i in range(m)] + ["It is impossible to say"], ok[0], "Count the true labels for each place of the prize: " + ", ".join(f"box {p + 1} gives {sum(bool(f(p)) for _, f in L_)}" for p in range(m)) + ".", key=f"{k}{[l[0] for l in L_]}")
@tpl("tl_andor", 1)
def _(R):
    a, b = R.choice([10, 12, 15, 20, 25]), R.choice([3, 4, 5, 7]); C = [("$n$ is even", lambda n: n % 2 == 0), ("$n$ is odd", lambda n: n % 2 == 1), (f"$n > {a}$", lambda n: n > a), (f"$n < {a}$", lambda n: n < a), (f"$n$ is divisible by {b}", lambda n: n % b == 0), ("$n$ is prime", isp), ("$n$ is a square", lambda n: math.isqrt(n) ** 2 == n)]
    (p, f), (q, g), (r, h) = R.sample(C, 3); st, fn = R.choice([(f"{p} or {q}", lambda n: f(n) or g(n)), (f"{p} and {q}", lambda n: f(n) and g(n)), (f"{p}, and ({q} or {r})", lambda n: f(n) and (g(n) or h(n))), (f"{p} or ({q} and {r})", lambda n: f(n) or g(n) and h(n))]); want = R.random() < .5
    Y, N = [n for n in range(2, 41) if bool(fn(n)) == want], [n for n in range(2, 41) if bool(fn(n)) != want]
    if len(Y) < 3 or len(N) < 6: return None
    v = R.choice(Y); w = R.sample(N, 4); return mc(f"For which of these values of $n$ is the following statement **{'true' if want else 'false'}**? The word “or” includes the case of both.\n\n{st}", v, w, f"For $n = {v}$: " + ", ".join(f"“{x}” is {'true' if y(v) else 'false'}" for x, y in ((p, f), (q, g), (r, h)) if x in st) + f". So the whole statement is {'true' if want else 'false'}.", key=f"{st}{want}{v}")

# ================= 2.2 Necessary and sufficient =================
REL = ["sufficient but not necessary", "necessary but not sufficient", "necessary and sufficient", "neither necessary nor sufficient"]; RI = {1: 0, 2: 1, 3: 2, 0: 3}
def relq(intro, a, b, k, why, **kw): return fixed(f"{intro}\n\n**P:** {a}\n\n**Q:** {b}\n\nWhich words complete the sentence: “P is … for Q”?", REL, RI[k], why, **kw)
def relwhy(k, e1, e2, v="x"):
    return ("If P is true, then Q is true, so P is sufficient. " if k & 1 else f"For ${v} = {fr(e1)}$ P is true and Q is false, so P is not sufficient. ") + ("If Q is true, then P is true, so P is necessary." if k & 2 else f"For ${v} = {fr(e2)}$ Q is true and P is false, so P is not necessary.")
@tpl("tn_cond", 1)
def _(R):
    z = related(R, R.choice([0, 1, 2, 3]))
    if z is None: return None
    a, f, b, g, k = z; return relq("$x$ is a real number.", a, b, k, relwhy(k, example(f, g), example(g, f)))
@tpl("tn_int", 2)
def _(R):
    def c():
        a, b, j = R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12]), R.choice([2, 3, 4, 5, 6, 9, 10]), R.choice([1, 2, 3]); s = R.choice([2, 3, 4, 5, 6, 8, 9, 12])
        return R.choice([(f"$n$ is divisible by {a}", lambda n: n % a == 0), (f"$n$ is divisible by {a}", lambda n: n % a == 0), (f"$n$ is divisible by {a} and by {b}", lambda n: n % a == 0 and n % b == 0), (f"$n^2$ is divisible by {s}", lambda n: n * n % s == 0), (f"$n + {j * a}$ is divisible by {a}", lambda n: n % a == 0), (f"$2n$ is divisible by {s}", lambda n: 2 * n % s == 0), ("the last digit of $n$ is 0", lambda n: n % 10 == 0), ("$n$ is even", lambda n: n % 2 == 0), (f"$n$ is divisible by {a} or by {b}", lambda n: n % a == 0 or n % b == 0)])
    D, want = range(1, 361), R.choice([0, 1, 2, 3])
    for _ in range(300):
        (a, f), (b, g) = c(), c()
        if len(set(re.findall(r"\d+", a.split("divisible")[-1]))) < a.count(" by ") or len(set(re.findall(r"\d+", b.split("divisible")[-1]))) < b.count(" by "): continue
        k = imp(f, g, D) + 2 * imp(g, f, D)
        if a != b and k == want: return relq("$n$ is a positive integer.", a, b, k, relwhy(k, example(f, g, D), example(g, f, D), "n"))
GEO = [("all sides of $Q$ are equal", "$Q$ is a square", 2, "A rhombus has equal sides, but it is not always a square"), ("$Q$ is a rectangle", "the diagonals of $Q$ are equal", 1, "Other quadrilaterals, for example an isosceles trapezoid, also have equal diagonals"), ("the diagonals of $Q$ bisect each other", "$Q$ is a parallelogram", 3, "This is a property and a test of a parallelogram"), ("the diagonals of $Q$ are perpendicular", "$Q$ is a rhombus", 2, "A kite has perpendicular diagonals, but it is not always a rhombus"), ("$Q$ has one pair of sides that are equal and parallel", "$Q$ is a parallelogram", 3, "This is a property and a test of a parallelogram"), ("$Q$ has three right angles", "$Q$ is a rectangle", 3, "The fourth angle is then $360^\\circ - 3 \\cdot 90^\\circ = 90^\\circ$"), ("$Q$ has two equal angles", "$Q$ is a parallelogram", 2, "A kite has two equal angles, but it is not always a parallelogram"), ("$Q$ is a square", "$Q$ has a right angle", 1, "A rectangle that is not a square also has a right angle"), ("all angles of $Q$ are equal", "$Q$ is a rectangle", 3, "Four equal angles with the sum of 360° are 90° each"),
  ("$T$ is equilateral", "$T$ is isosceles", 1, "A triangle can have only two equal sides"), ("$T$ has two equal angles", "$T$ is isosceles", 3, "Equal angles lie opposite equal sides, and the other way round"), ("the sides of $T$ are 3, 4 and 5", "$T$ is right-angled", 1, "There are other right triangles, for example with the sides 5, 12, 13"), ("two angles of $T$ have a sum of 90°", "$T$ is right-angled", 3, "The third angle is then 90°, and the other way round"), ("$T$ has an angle of 60°", "$T$ is equilateral", 2, "The angles 30°, 60°, 90° give a triangle that is not equilateral"), ("$T$ is right-angled", "$T$ is isosceles", 0, "The sides 3, 4, 5 give a right triangle that is not isosceles, and an equilateral triangle is isosceles but not right-angled"), ("all angles of $T$ are acute", "$T$ is equilateral", 2, "The angles 50°, 60°, 70° are acute, but they are not equal"),
  ("two triangles have equal areas", "the triangles are congruent", 2, "Triangles of different shapes can have equal areas"), ("two triangles have equal angles", "the triangles are congruent", 2, "Similar triangles of different sizes have equal angles"), ("two circles have equal areas", "the circles have equal radii", 3, "$\\pi r^2$ and $r > 0$ define each other"), ("the integers $a$ and $b$ are both even", "$ab$ is even", 1, "One even factor is enough"), ("the integers $a$ and $b$ are both odd", "$a + b$ is even", 1, "The sum of two even numbers is also even"), ("the integers $a$ and $b$ are both odd", "$ab$ is odd", 3, "One even factor would make the product even"), ("for integers $a$ and $b$ the sum $a + b$ is odd", "$ab$ is even", 1, "One of the numbers is even, so the product is even. But 2 and 4 have an even product and an even sum"), ("$f'(2) = 0$ for a polynomial $f$", "$f$ has a local maximum or minimum at $x = 2$", 2, "For $f(x) = (x - 2)^3$ the derivative at 2 is zero, but there is no maximum or minimum"), ("$f'(x) > 0$ for all real $x$", "$f$ is an increasing function", 1, "The function $x^3$ is increasing, but its derivative at 0 is zero"), ("$f(0) = 0$ for a polynomial $f$", "$f(-x) = -f(x)$ for all real $x$", 2, "$f(x) = x^2$ gives 0 at 0, but it is an even function"), ("the common ratio of a geometric series is between 0 and 1", "the series has a sum to infinity", 1, "The ratio can also be between $-1$ and 0"), ("the line $y = mx + c$ has $m = 0$", "the line is parallel to the $x$-axis or is the $x$-axis", 3, "The slope is zero exactly for horizontal lines"), ("$\\sin\\theta = \\frac{1}{2}$", "$\\theta = 30^\\circ$", 2, "The angle of 150° has the same sine"), ("$b^2 = ac$ for nonzero numbers $a$, $b$, $c$", "$a$, $b$, $c$ are consecutive terms of a geometric sequence", 3, "The condition means $\\frac{b}{a} = \\frac{c}{b}$")]
@tpl("tn_geom", 2)
def _(R):
    a, b, k, w = R.choice(GEO)
    if R.random() < .5: a, b, k = b, a, {1: 2, 2: 1, 3: 3, 0: 0}[k]
    i = "$Q$ is a quadrilateral." if "$Q$" in a + b else "$T$ is a triangle." if "$T$" in a + b else "Consider two statements."
    return relq(i, a, b, k, f"{w}. " + {1: "So P is enough for Q, but Q can be true without P.", 2: "So Q is impossible without P, but P alone does not give Q.", 3: "So each of the statements follows from the other one.", 0: "So neither statement follows from the other one."}[k], key=a + b)
@tpl("tn_which", 3)
def _(R):
    want = R.choice([1, 2, 3]); z = related(R, want)
    if z is None: return None
    a, f, b, g, _ = z; w = []
    for _ in range(300):
        c, h = conds(R); k = imp(h, g) + 2 * imp(g, h)
        if k != want and c not in [a, b] + [x[0] for x in w] and any(map(h, GRID)) and not any(all(h(x) == u(x) for x in GRID) for _, u, _ in w): w.append((c, h, k))
        if len(w) == 4: break
    if len(w) < 4: return None
    return mc(f"$x$ is a real number. Which condition is **{REL[RI[want]]}** for {b}?", a, [x[0] for x in w], {1: f"If {a}, then {b}. But {b} is also true for $x = {fr(example(g, f) or 0)}$, where the condition is false.", 2: f"If {b}, then {a}. But for $x = {fr(example(f, g) or 0)}$ the condition is true, and {b} is false.", 3: "Both describe the same set of numbers."}[want] + " Each of the other conditions stands in another relation: compare the sets on a number line.")
@tpl("tn_quad", 3)
def _(R):
    m, fam, want = R.randint(1, 4), R.randrange(2), R.choice([0, 1, 1, 2, 2, 3]); eq, D, S, P_ = [(f"x^2 + kx + {m * m} = 0", lambda k: k * k - 4 * m * m, lambda k: -k, lambda k: m * m), (f"x^2 - {2 * m}x + k = 0", lambda k: 4 * m * m - 4 * k, lambda k: 2 * m, lambda k: k)][fam]
    pr_ = [("two different real solutions", lambda k: D(k) > 0), ("at least one real solution", lambda k: D(k) >= 0), ("two different positive solutions", lambda k: D(k) > 0 and S(k) > 0 and P_(k) > 0), ("no real solutions", lambda k: D(k) < 0)] + ([("one positive and one negative solution", lambda k: P_(k) < 0)] if fam else [("two different negative solutions", lambda k: D(k) > 0 and S(k) < 0 and P_(k) > 0)])
    t, g = R.choice(pr_); real = [x for x in GRID if g(x)]
    for _ in range(300):
        a, f = conds(R, "k"); k = imp(f, g) + 2 * imp(g, f)
        if k == want and any(map(f, GRID)):
            return relq(f"Consider the equation ${eq}$ with a real parameter $k$.", a, f"the equation has {t}", k, ("The discriminant is " + (f"$k^2 - {4 * m * m}$" if fam == 0 else f"${4 * m * m} - 4k$") + ". " + (f"The product of the solutions is {m * m}, and the sum is $-k$. " if fam == 0 else f"The sum of the solutions is {2 * m}, and the product is $k$. ")) + relwhy(k, example(f, g), example(g, f), "k"))
@tpl("tn_three", 3)
def _(R):
    b, g = conds(R); nec = R.random() < .5; z = []
    for _ in range(60):
        c, h = conds(R)
        if c != b and c not in [x[0] for x in z] and any(map(h, GRID)): z.append((c, h, imp(g, h) if nec else imp(h, g)))
        if len(z) == 3: break
    if len(z) < 3 or sum(x[2] for x in z) in (0,) or not any(map(g, GRID)): return None
    ex = lambda h: example(g, h) if nec else example(h, g)
    return three((f"$x$ is a real number, and **{b}** is the statement Q. Consider three conditions.", f"Which of them are {'necessary' if nec else 'sufficient'} for Q?"), [x[0] for x in z], [x[2] for x in z], ("A necessary condition is true whenever Q is true. " if nec else "A sufficient condition guarantees Q. ") + " ".join(f"{n}: {'yes' if x[2] else f'no, for example $x = {fr(ex(x[1]))}$'}." for n, x in zip(("I", "II", "III"), z)))
@tpl("tn_words", 1)
def _(R):
    k, j = R.choice([2, 3, 4, 5, 6, 7]), R.choice([2, 3, 4, 5, 10]); p, q = R.choice([(f"the number is divisible by {k * j}", f"the number is divisible by {k}"), ("a shape is a square", "the shape has four equal sides"), (f"a person is over {10 * k}", f"the person is over {10 * k - j}"), ("it is raining", "there are clouds in the sky"), (f"$x > {k * j}$", f"$x > {k}$"), ("a student gets the scholarship", f"the student has at least {10 * k + j} points"), (f"$x = {k}$", f"$x^2 = {k * k}$")])
    F1 = [f"If {p}, then {q}", f"{cap(p)} only if {q}", f"The condition that {q} is necessary for it to be true that {p}", f"The condition that {p} is sufficient for it to be true that {q}"]; G1 = [f"If {q}, then {p}", f"{cap(p)} if {q}", f"The condition that {q} is sufficient for it to be true that {p}", f"The condition that {p} is necessary for it to be true that {q}"]; a, r = R.sample(F1, 2); w = G1[:]; R.shuffle(w)
    return mc(f"Which sentence says the same as this one?\n\n**{a}.**", r, w, "All these forms say “P gives Q”: if P, then Q; P only if Q; Q is necessary for P; P is sufficient for Q. The other sentences say “Q gives P”.", key=a + r)
