"""AP Computer Science Principles: an interpreter for the exam's pseudocode, helpers, and topics 3.1-3.3. English only.

Every program in the questions is run here, so an answer is never only a guess of the generator. Wrong choices come from
the same program with a typical mistake in it."""
import itertools, re, textwrap
from fractions import Fraction as Fr
from .core import *
from .bio_ap import lines, semi, up, deck1, facts1, terms1, sets1
from .inf import near_
from .env import an, n_

# ---- the interpreter ----
class Err(Exception): pass
class PL(list):
    """A list whose first index is 1. A wrong index stops the program."""
    def ix(s, i):
        if i != int(i) or not 1 <= i <= len(s): raise Err("index")
        return int(i) - 1
    def __getitem__(s, i): return list.__getitem__(s, s.ix(i))
    def __setitem__(s, i, v): list.__setitem__(s, s.ix(i), v)
WORD = {"MOD": "%", "AND": "and", "OR": "or", "NOT": "not", "true": "True", "false": "False", "LENGTH": "len_", "RANDOM": "rnd_", "INPUT": "inp_"}
SIGN = {"=": "==", "≠": "!=", "≤": "<=", "≥": ">="}
TOK = re.compile(r'"[^"]*"|\d+\.\d+|\d+|[A-Za-z_]\w*|\S')
def ded(c): return textwrap.dedent(c.strip("\n")).rstrip()
def ex(s):
    """One expression as Python."""
    out, st, prev = [], [], ""
    for t in TOK.findall(s):
        if t[0] == '"': out.append(repr(t[1:-1]))
        elif t[0].isdigit(): out.append(f"N('{t}')")
        elif t == "[": lit = not prev or prev in WORD or not (prev[-1].isalnum() or prev[-1] in "])_"); st.append(lit); out.append("PL([" if lit else "[")
        elif t == "]": out.append("])" if st.pop() else "]")
        else: out.append(WORD.get(t) or SIGN.get(t) or t)
        prev = t
    return " ".join(out)
def to_py(code):
    """The program as Python. At the end of every pass of the first loop the variables are written down."""
    out, ind, st, head, first = [], 0, [], "", True
    for raw in ded(code).split("\n"):
        l = raw.strip(); p = "    " * ind
        if not l: continue
        if l == "{":
            loop = head in ("loop",) and first
            if loop: first = False
            st.append(loop); ind += 1; out.append("    " * ind + "tick_()"); continue
        if l == "}":
            if st.pop(): out.append(p + "snap_(dict(locals()))")
            ind -= 1; continue
        head = ""
        if m := re.fullmatch(r"IF\s?\((.*)\)", l): out.append(f"{p}if {ex(m[1])}:")
        elif l == "ELSE": out.append(p + "else:")
        elif m := re.fullmatch(r"REPEAT (.+) TIMES", l): out.append(f"{p}for _ in range(int({ex(m[1])})):"); head = "loop"
        elif m := re.fullmatch(r"REPEAT UNTIL\s?\((.*)\)", l): out.append(f"{p}while not ({ex(m[1])}):"); head = "loop"
        elif m := re.fullmatch(r"FOR EACH (\w+) IN (.+)", l): out.append(f"{p}for {m[1]} in list({ex(m[2])}):"); head = "loop"
        elif m := re.fullmatch(r"PROCEDURE (\w+)\((.*)\)", l): out.append(f"{p}def {m[1]}({m[2]}):")
        elif m := re.fullmatch(r"RETURN\((.*)\)", l): out.append(f"{p}return {ex(m[1])}")
        elif "←" in l: a, b = l.split("←", 1); out.append(f"{p}{ex(a)} = cp_({ex(b)})")
        else: out.append(p + ex(l))
    assert ind == 0 and not st, code
    return "\n".join(out)
def show_(v):
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, str): return v
    if isinstance(v, list): return "[" + ", ".join(f'"{x}"' if isinstance(x, str) else show_(x) for x in v) + "]"
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator)
    s = f"{float(v):.4f}".rstrip("0")
    if Fr(s) != v: raise Err("decimal")
    return s
DIRS = {"up": (-1, 0), "right": (0, 1), "down": (1, 0), "left": (0, -1)}; TURN = list(DIRS)
class Robot:
    """A robot in a grid of open (.) and blocked (#) squares."""
    def __init__(s, m, at, goal=None): s.m, s.r, s.c, s.d, s.goal, s.path = m, at[0], at[1], at[2], goal, [(at[0], at[1])]
    def free(s, d): r, c = s.r + DIRS[d][0], s.c + DIRS[d][1]; return 0 <= r < len(s.m) and 0 <= c < len(s.m[0]) and s.m[r][c] != "#"
    def MOVE_FORWARD(s):
        if not s.free(s.d): raise Err("robot")
        s.r += DIRS[s.d][0]; s.c += DIRS[s.d][1]; s.path.append((s.r, s.c))
    def ROTATE_LEFT(s): s.d = TURN[TURN.index(s.d) - 1]
    def ROTATE_RIGHT(s): s.d = TURN[(TURN.index(s.d) + 1) % 4]
    def CAN_MOVE(s, w): return s.free(TURN[(TURN.index(s.d) + ["forward", "right", "backward", "left"].index(w)) % 4])
    def GoalReached(s): return (s.r, s.c) == s.goal
    def at(s): return s.r, s.c, s.d
class Run:
    """Runs a program: .out is what it displays, .rows are the variables after each pass of the first loop, .v are the variables at the end, .err is None or the kind of error."""
    def __init__(s, code, inp=(), rnd=None, robot=None, limit=600, **given):
        s.shown, s.rows, s.err, s.n = [], [], None, 0; it = iter(inp)
        def tick():
            s.n += 1
            if s.n > limit: raise Err("endless")
        def ins(a, i, v): list.insert(a, a.ix(i), v)
        def rem(a, i): list.pop(a, a.ix(i))
        def N(t): return Fr(t)
        def rnd_(a, b): return Fr(rnd(int(a), int(b)))
        ns = {"PL": PL, "N": N, "len_": lambda a: Fr(len(a)), "rnd_": rnd_, "inp_": lambda: next(it), "tick_": tick, "snap_": lambda d: s.rows.append(d), "cp_": lambda v: PL(v) if isinstance(v, list) else v,
              "DISPLAY": lambda v: s.shown.append(show_(v)), "APPEND": lambda a, v: list.append(a, v), "INSERT": ins, "REMOVE": rem, "concat": lambda *a: "".join(a),
              "substring": lambda t, i, n: t[int(i) - 1:int(i) - 1 + int(n)], "forward": "forward", "left": "left", "right": "right", "backward": "backward", "list": list, "int": int, "range": range, "dict": dict, "locals": locals, "__builtins__": {"locals": locals}}
        if robot: ns |= {k: getattr(robot, k) for k in ("MOVE_FORWARD", "ROTATE_LEFT", "ROTATE_RIGHT", "CAN_MOVE", "GoalReached")}
        ns |= {k: PL(map(wrap, v)) if isinstance(v, (list, tuple)) else wrap(v) for k, v in given.items()}; keep = set(ns)
        try: exec(compile(to_py(code), "p", "exec"), ns)
        except Err as e: s.err = str(e)
        except ZeroDivisionError: s.err = "zero"
        s.v = {k: v for k, v in ns.items() if k not in keep or k in given}; s.out = " ".join(s.shown)
def wrap(v): return v if isinstance(v, (str, bool)) else Fr(v)
def val_(e, **v):
    """Value of an expression, as it is displayed."""
    r = Run(f"x ← {e}", **v)
    return None if r.err else show_(r.v["x"])
def out_(code, **k): r = Run(code, **k); return None if r.err else r.out

# ---- text ----
def J(c): return f"```\n{ded(c)}\n```"
def o(v): return J(v) if "\n" in str(v) else f"`{v}`"
def ls_(xs): return "[" + ", ".join(f'"{x}"' if isinstance(x, str) else str(x) for x in xs) + "]"
def table(head, rows): return "\n".join(["| " + " | ".join(map(str, head)) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows])
def watch(code, names, tail="", **k):
    """A table of the variables after every pass of the first loop, for the explanation."""
    names = names.split(); rows = [[show_(r[x]) if x in r else "" for x in names] for r in Run(code, **k).rows]
    if not rows: return "The body of the loop never runs." + tail
    if len(rows) > 8: rows = rows[:4] + [["…"] * len(names)] + rows[-2:]
    return "The values after each pass of the loop:\n\n" + table([f"`{x}`" for x in names], [[x if x in ("…", "") else f"`{x}`" for x in r] for r in rows]) + (f"\n\n{tail}" if tail else "")
ASK = "What is displayed as a result of executing the code segment?"
def shows(R, code, why, mut=(), wrong=(), ask=None, intro="", names="", n=3, **k):
    """What does the program display? `mut`: pieces of the code and what a careless reader sees in their place."""
    code = ded(code); kw = {x: k.pop(x) for x in ("p", "key", "g") if x in k}; r = Run(code, **k)
    if r.err or not r.out: return None
    ws = [str(w) for w in wrong if w is not None]
    for a, b in mut:
        assert a in code, (a, code); ws.append(out_(code.replace(a, b, 1), **k))
    w = near_(R, r.out, [x for x in ws if x], n)
    if len(w) < n: return None
    if names: why = watch(code, names, why, **k)
    return mc("\n\n".join(x for x in (intro, "Consider the following code segment.", J(code), ask or ASK) if x), o(r.out), [o(x) for x in (R.sample(w, n) if len(w) > n else w)], why, **kw)
def pick(R, stem, right, wrong, why, test=None, want=None, runs=({},), n=3, **kw):
    """Which piece of code does the job? It replaces § in `test`. The right one gives `want`, every wrong one differs in at least one run."""
    right = ded(right); wrong = [ded(x) for x in dict.fromkeys(wrong)]; wrong = [x for x in wrong if x != right]
    if test:
        res = lambda x: [(r.err, r.out) for r in (Run(test.replace("§", x), **k) for k in runs)]; good = res(right)
        if any(e for e, _ in good) or want is not None and [v for _, v in good] != list(want): raise AssertionError((right, good, want))
        wrong = [x for x in wrong if res(x) != good]
    if len(wrong) < n: return None
    return mc(stem, o(right), [o(x) for x in (R.sample(wrong, n) if len(wrong) > n else wrong)], why, **kw)
def two1(name, level, about, text, ask="Which two statements about {} are true? Select **two** answers."):
    """+ true statement, - false statement; two of the four choices are right."""
    ts = [x.strip() for x in text.strip().splitlines() if x.strip()]; tr, fa = [[x[1:].strip() for x in ts if x[0] == c] for c in "+-"]; assert len(tr) + len(fa) == len(ts) and len(tr) > 5 and len(fa) > 5, name
    @tpl(name, level)
    def _(R):
        a, b = R.sample(tr, 2), R.sample(fa, 2); return multi(ask.replace("{}", about), a, b, "Each of the other two statements contains a mistake.")
def both(pre, lf, lt, about, text):
    """One list of statements for two kinds of questions: one right answer, and two right answers."""
    facts1(pre + "_fact", lf, about, text); two1(pre + "_two", lt, about, text)
def pair(R, stem, good, bad_, why, **kw):
    """A question with two right answers out of four."""
    good, bad_ = list(dict.fromkeys(good)), [x for x in dict.fromkeys(bad_) if x not in good]
    return multi(stem + " Select **two** answers.", [o(x) for x in R.sample(good, 2)], [o(x) for x in R.sample(bad_, 2)], why, **kw) if len(good) > 1 and len(bad_) > 1 else None

NM = ["Mia", "Leo", "Aru", "Ivan", "Noor", "Chen", "Sara", "Timur", "Lina", "Omar"]
V2 = [("a", "b"), ("x", "y"), ("num1", "num2"), ("first", "second"), ("p", "q"), ("red", "blue"), ("north", "south")]
WORDS = "keyboard mountain notebook elephant umbrella triangle sandwich calendar backpack dinosaur football hospital language magazine pineapple question rainbow scissors telescope vacation waterfall computer birthday airplane blackbird chocolate dragonfly fireplace lighthouse snowflake".split()

# ================= 3.1 variables and expressions =================
@tpl("cp31_seq", 1)
def _(R):
    a, b = R.choice(V2); x, y, k, m = R.randint(2, 12), R.randint(2, 12), R.randint(2, 9), R.randint(2, 4); w = R.randrange(4)
    c = [f"{a} ← {x}\n{b} ← {a} + {k}\n{a} ← {b} * {m}\nDISPLAY({a})\nDISPLAY({b})", f"{a} ← {x}\n{b} ← {y}\n{a} ← {a} + {b}\n{b} ← {a} + {b}\nDISPLAY({a})\nDISPLAY({b})",
         f"{a} ← {x}\n{b} ← {a}\n{a} ← {a} + {k}\nDISPLAY({a})\nDISPLAY({b})", f"{a} ← {x}\n{b} ← {y}\n{b} ← {a} * {m}\n{a} ← {b} - {k}\nDISPLAY({a})\nDISPLAY({b})"][w]
    L_ = c.split("\n"); ws = [[(x + k) * m, (x + k) * m + k], [x + y, x + y], [x + k, x + k], [x * m - k, y]][w]; v = [int(t) for t in out_(c).split()]
    return shows(R, c, "The statements run one after another, and an assignment changes only the variable on the left of the arrow. " + ["", "", f"`{b}` keeps the old value of `{a}`: later changes of `{a}` do not change `{b}`.", ""][w], wrong=[f"{ws[0]} {ws[1]}", f"{v[1]} {v[0]}", f"{x} {v[1]}", f"{v[0]} {x}", f"{v[0]} {y}"])
@tpl("cp31_swap", 2)
def _(R):
    a, b = R.choice(V2); x, y = R.sample(range(2, 30), 2); k = R.randrange(3)
    c = [f"{a} ← {x}\n{b} ← {y}\n{a} ← {b}\n{b} ← {a}\nDISPLAY({a})\nDISPLAY({b})", f"{a} ← {x}\n{b} ← {y}\ntemp ← {a}\n{a} ← {b}\n{b} ← temp\nDISPLAY({a})\nDISPLAY({b})", f"{a} ← {x}\n{b} ← {y}\ntemp ← {b}\n{b} ← {a}\n{a} ← temp\nDISPLAY({a})\nDISPLAY({b})"][k]
    return shows(R, c, [f"After `{a} ← {b}` the first value is lost, so both variables hold {y}. To swap two values, a third variable is needed.", "The third variable `temp` keeps the value that would be lost, so the two values are swapped.", "The third variable `temp` keeps the value that would be lost, so the two values are swapped."][k], wrong=[f"{x} {y}", f"{y} {x}", f"{y} {y}", f"{x} {x}"])
@tpl("cp31_swapq", 2)
def _(R):
    a, b = R.choice(V2); t = R.choice(["temp", "save", "hold"]); g = [f"{t} ← {a}\n{a} ← {b}\n{b} ← {t}", f"{t} ← {b}\n{b} ← {a}\n{a} ← {t}"]; i = R.randrange(2)
    w = [f"{a} ← {b}\n{b} ← {a}", f"{t} ← {a}\n{b} ← {t}\n{a} ← {b}", f"{t} ← {a}\n{a} ← {b}\n{b} ← {a}", f"{a} ← {t}\n{t} ← {b}\n{b} ← {a}".replace(f"{a} ← {t}\n", f"{b} ← {a}\n"), f"{t} ← {b}\n{a} ← {t}\n{b} ← {a}"]
    return pick(R, f"The variables `{a}` and `{b}` hold two different numbers. Which code segment swaps their values?", g[i], w, f"The value that is going to be overwritten first must be saved in `{t}`. In the other segments one of the two numbers is lost.", test=f"{a} ← 3\n{b} ← 8\n§\nDISPLAY({a})\nDISPLAY({b})", want=["8 3"], key=f"cp31sw{a}{t}{i}")
@tpl("cp31_expr", 1)
def _(R):
    a, b, c, e = [R.randint(2, 9) for _ in range(4)]; k = R.randrange(7); m = R.randint(2, 7); n = R.randint(11, 40)
    s, ws = [(f"{a} + {b} * {c}", [(a + b) * c, a + b + c, a * b + c]), (f"{a} * ({b} + {c}) - {e}", [a * b + c - e, a * (b + c - e), a * b + a * c + e]), (f"{a * b} / {a} + {c}", [Fr(a * b, a + c), b - c, b * c]), (f"{n} MOD {m} + {a}", [n % (m + a), n // m + a, n % m * a]),
             (f"{a} + {n} MOD {m}", [(a + n) % m, a + n // m, a * (n % m)]), (f"{a} * {b} - {c} * {e}", [(a * b - c) * e, a * (b - c) * e, a * b - c - e]), (f"({n} + {a}) MOD {m}", [n + a % m, (n + a) // m, n % m + a])][k]
    v = val_(s); w = near_(R, v, [show_(x) if Fr(x).denominator == 1 else None for x in ws])
    return mc(f"What is the value of this expression?\n\n{J(s)}", o(v), [o(x) for x in w[:3]], "`*`, `/`, and `MOD` are evaluated before `+` and `-`, and parentheses come first of all." + (" `MOD` gives the remainder of a division." if "MOD" in s else "")) if len(w) > 2 else None
@tpl("cp31_mod", 1)
def _(R):
    b = R.randint(3, 12); a = R.randint(b + 1, 99); k = R.randrange(3)
    if k == 2: a = R.randint(1, b - 1)
    v = a % b; w = near_(R, v, [a // b, b - v, a - b if k < 2 else 0, 0 if v else 1, Fr(a, b) if Fr(a, b).denominator == 1 else None])
    return mc(f"What is the value of `{a} MOD {b}`?", o(v), [o(x) for x in w[:3]], f"`MOD` gives the remainder. ${a} = {a // b} \\cdot {b} + {v}$." + (" The first number is smaller than the second one, so it is the remainder itself." if k == 2 else ""))
MODS = [("eggs", "box", "are left over after all the full boxes are packed", 12), ("minutes", "hour", "are left over after all the full hours are counted", 60), ("students", "bus", "are left without a full bus", 40), ("photos", "page", "are on the last page, which is not full", 8), ("days", "week", "are left over after all the full weeks are counted", 7), ("seconds", "minute", "are left over after all the full minutes are counted", 60), ("books", "shelf", "are left over after all the full shelves are filled", 25), ("players", "team", "are left without a full team", 5)]
@tpl("cp31_left", 1)
def _(R):
    a, b, s, n = R.choice(MODS); n = n if b in ("hour", "week", "minute") else R.choice([4, 5, 6, 8, 9, 10, 12, 15]); v = R.choice(["total", "count", a])
    return pick(R, f"The variable `{v}` holds a number of {a}. There are {n} {a} in one {b}. Which expression gives the number of {a} that {s}?", f"{v} MOD {n}", [f"{v} / {n}", f"{n} MOD {v}", f"{v} - {n}", f"{n} / {v}", f"({v} - {n}) / {n}"], f"`{v} MOD {n}` is the remainder after the {a} are divided into groups of {n}.", key=f"cp31l{a}{n}{v}")
@tpl("cp31_what", 2)
def _(R):
    k = R.randrange(6); n = R.choice([3, 4, 5, 6, 7, 9]); q = [("n MOD 2 = 0", "`n` is even", ["`n` is odd", "`n` is less than 2", "`n` can be divided by every number"], "A number is even when the remainder after division by 2 is 0."), ("n MOD 2 = 1", "`n` is odd", ["`n` is even", "`n` is equal to 1", "`n` is greater than 2"], "A number is odd when the remainder after division by 2 is 1."),
        (f"n MOD {n} = 0", f"`n` is a multiple of {n}", [f"`n` is less than {n}", f"`n` is equal to {n}", f"{n} is a multiple of `n`"], f"The remainder 0 means that `n` is divided by {n} evenly."), ("n MOD 10 = 5", "the last digit of `n` is 5", ["the first digit of `n` is 5", "`n` is a multiple of 10", "`n` has exactly 5 digits"], "The remainder after division by 10 is the last digit."),
        (f"(n MOD 10) = (n MOD 100 - n MOD 10) / 10", "the last two digits of `n` are equal", ["`n` has exactly two digits", "`n` is a multiple of 11 and of 10", "all digits of `n` are equal"], "`n MOD 10` is the last digit, and `(n MOD 100 - n MOD 10) / 10` is the digit before it."), (f"n MOD {n} ≠ 0", f"`n` is not a multiple of {n}", [f"`n` is a multiple of {n}", f"`n` is not equal to {n}", f"`n` is greater than {n}"], f"There is a remainder, so `n` is not divided by {n} evenly.")][k]
    return mc(f"The variable `n` holds a positive integer. When is this expression true?\n\n{J(q[0])}", "When " + q[1], ["When " + x for x in q[2]], q[3], key=f"cp31w{k}{n if k in (2, 5) else ''}")
FORM = [("A ticket costs `price` dollars, and there is a fee of 2 dollars for the whole order. Which expression gives the cost of `n` tickets?", "price * n + 2", ["(price + 2) * n", "price + n + 2", "price * (n + 2)", "price * n * 2"], "The fee is paid once, so it is added after the multiplication."),
 ("Each ticket costs `price` dollars, and a fee of 2 dollars is added to every ticket. Which expression gives the cost of `n` tickets?", "(price + 2) * n", ["price * n + 2", "price + 2 * n", "price * (n + 2)", "price + n + 2"], "The fee belongs to every ticket, so it is added before the multiplication."),
 ("Which expression gives the average of the variables `a`, `b`, and `c`?", "(a + b + c) / 3", ["a + b + c / 3", "a / 3 + b + c", "(a + b + c) MOD 3", "(a + b) / 2 + c", "a * b * c / 3"], "The whole sum is divided by 3. Without the parentheses only `c` would be divided."),
 ("A room is `w` meters wide and `l` meters long. Which expression gives its perimeter?", "2 * (w + l)", ["2 * w + l", "w * l", "w + l", "2 * w * l"], "There are two widths and two lengths."),
 ("A film lasts `m` minutes. Which expression gives the number of minutes that are left after the full hours?", "m MOD 60", ["m / 60", "60 MOD m", "m - 60", "60 - m"], "The remainder after division by 60 is needed."),
 ("The price `p` is reduced by 20 percent. Which expression gives the new price?", "p * 0.8", ["p - 20", "p * 0.2", "p / 0.8", "p - 0.2"], "80 percent of the price is left."),
 ("The price `p` is increased by 5 percent. Which expression gives the new price?", "p * 1.05", ["p + 5", "p * 0.05", "p * 1.5", "p + 0.05"], "The new price is 105 percent of the old one."),
 ("A phone plan costs 15 dollars a month and 3 dollars for each gigabyte. Which expression gives the cost of a month with `g` gigabytes?", "15 + 3 * g", ["(15 + 3) * g", "15 * g + 3", "15 + 3 + g", "15 * 3 * g"], "15 dollars are paid once, and 3 dollars are paid for each gigabyte."),
 ("A test has 40 questions, and `c` answers are correct. Which expression gives the percent of correct answers?", "c / 40 * 100", ["40 / c * 100", "c * 40 / 100", "c / 100 * 40", "(c - 40) / 100"], "The share of correct answers is `c / 40`, and the percent is 100 times this share."),
 ("A runner covers `d` kilometers in `t` minutes. Which expression gives the speed in kilometers per hour?", "d / t * 60", ["d / (t * 60)", "t / d * 60", "d * t / 60", "d / t"], "`d / t` is the distance per minute. An hour has 60 minutes."),
 ("`n` friends share a bill of `b` dollars equally after a coupon takes 10 dollars off the bill. Which expression gives the share of one friend?", "(b - 10) / n", ["b - 10 / n", "b / n - 10", "(b - n) / 10", "b / (n - 10)"], "The coupon is used first, and then the rest is divided."),
 ("The temperature `f` is given in degrees Fahrenheit. To change it to degrees Celsius, 32 is subtracted, and the result is multiplied by 5 and divided by 9. Which expression does this?", "(f - 32) * 5 / 9", ["f - 32 * 5 / 9", "f * 5 / 9 - 32", "(f - 32) * 9 / 5", "f - (32 * 5) / 9"], "The subtraction is done first, so it needs parentheses.")]
@tpl("cp31_form", 1)
def _(R):
    i = R.randrange(len(FORM)); s, r, w, e = FORM[i]; w = R.sample(w, 3); return mc(s, o(r), [o(x) for x in w], e, key=f"cp31f{i}{sorted(w)}")
TYPES = {"number": "the number of pages in a book;the average mark of a class;the price of a ticket;the temperature outside;the distance between two cities in kilometers;the number of likes under a photo;the speed of a car;the area of a room", "string": "the name of a city;an e-mail address;the title of a film;the text of a message;the license plate of a car;the address of a house;a password;the name of a month",
 "Boolean": "whether a lamp is on;whether a user has paid;whether a door is locked;whether a seat is free;whether a message was read;whether a game is over;whether a shop is open now;whether a student passed a test", "list": "the scores of all players;the names of all students in a class;the temperatures of every day of a month;the songs of a playlist;the prices of all items in a cart;the cities on a route, in order;the results of 50 experiments;all the words that a user has typed"}
TYW = {"number": "Arithmetic can be done with it.", "string": "It is a text, a sequence of characters.", "Boolean": "There are only two possible values, true and false.", "list": "There are many values of the same kind, and a list keeps them under one name."}
@tpl("cp31_type", 1)
def _(R):
    t = R.choice(list(TYPES)); m = R.choice(TYPES[t].split(";")); return mc(f"Which data type is the best choice for this value: {m}?", up(t), [up(x) for x in TYPES if x != t], TYW[t], key="cp31t" + m)
@tpl("cp31_back", 3)
def _(R):
    a, b = R.choice(V2); x, k, m, d = R.randint(2, 9), R.randint(2, 9), R.randint(2, 4), R.randint(1, 9); w = R.randrange(3)
    c = [f"{b} ← {a} * {m}\n{b} ← {b} + {k}\nDISPLAY({b})", f"{b} ← {a} + {k}\n{a} ← {b} * {m}\nDISPLAY({a} - {b})", f"{a} ← {a} + {k}\n{a} ← {a} * {m}\nDISPLAY({a} - {d})"][w]; v = out_(c, **{a: x}); ws = [int(v) * m + k, x + 1, x - 1, x + k, int(v) - k, x + m, 2 * x, abs(x - k) + 1]
    ws = [y for y in dict.fromkeys(ws) if y != x and y > 0 and out_(c, **{a: y}) != v][:5]
    return mc(f"The variable `{a}` has a value before this code segment runs.\n\n{J(c)}\n\nThe code segment displays `{v}`. What was the value of `{a}` at the beginning?", o(x), [o(y) for y in R.sample(ws, 3)], f"Check the answer by running the code with `{a}` equal to {x}: it displays {v}. The other values give a different result.") if len(ws) > 2 else None
@tpl("cp31_ord", 3)
def _(R):
    a = R.choice(["total", "score", "sum", "points", "level"]); x, k, m, d = R.randint(4, 20), R.randint(2, 9), R.randint(2, 3), R.randint(1, 5); st = [f"{a} ← {a} + {k}", f"{a} ← {a} * {m}", f"{a} ← {a} - {d}"]; res = {}
    for p in itertools.permutations(st): res.setdefault(out_(f"{a} ← {x}\n" + "\n".join(p) + f"\nDISPLAY({a})"), []).append("\n".join(p))
    if len(res) != 4: return None
    v = R.choice(list(res)); r = R.choice(res[v]); w = [R.choice(p) for u, p in res.items() if u != v]
    return mc(f"The variable `{a}` holds {x}. In which order must the three statements run so that `{a}` holds {v} at the end?", o(r), [o(p) for p in w], f"With this order `{a}` holds {v} at the end. The other three orders give " + ", ".join(f"`{u}`" for u in res if u != v) + ".")
@tpl("cp31_eq_two", 2)
def _(R):
    a, b = R.choice(V2); m, k = R.randint(2, 6), R.randint(2, 9); w = R.randrange(3)
    s, g, bad_ = [(f"{m} * ({a} + {k})", [f"{m} * {a} + {m * k}", f"({a} + {k}) * {m}", f"{m} * {k} + {a} * {m}"], [f"{m} * {a} + {k}", f"{m} + {a} * {k}", f"({m} * {a}) + {k}", f"{a} + {k} * {m}"]), (f"({a} + {b}) / {m}", [f"{a} / {m} + {b} / {m}", f"({b} + {a}) / {m}"], [f"{a} + {b} / {m}", f"{a} / {m} + {b}", f"{m} / ({a} + {b})"]),
                  (f"{a} * {a} - {b} * {b}", [f"({a} + {b}) * ({a} - {b})", f"{a} * ({a} + {b}) - {b} * ({a} + {b})"], [f"({a} - {b}) * ({a} - {b})", f"{a} * ({a} - {b}) * {b}", f"{a} + {a} - {b} + {b}"])][w]
    for p, q in ((7, 3), (11, 5)):
        v = lambda e: Run(f"x ← {e}", **{a: p, b: q}).v["x"]
        if {v(x) for x in g} != {v(s)} or any(v(x) == v(s) for x in bad_): return None
    return pair(R, f"Which two expressions always have the same value as `{s}`?", g, bad_, f"Check with numbers, for example with `{a}` equal to 7 and `{b}` equal to 3. The other two expressions give different values.")
deck1("cp31_deck", 1, """
What does an assignment statement such as `x ← 5` do? | It stores the value 5 in the variable `x` | It checks whether `x` is equal to 5 ;; It displays the number 5 ;; It adds 5 to the value of `x` | The value on the right is computed first, and then it is stored in the variable on the left.
What happens to the old value of a variable when a new value is assigned to it? | It is replaced and can no longer be used | It is kept in a second copy ;; It is added to the new value ;; It moves to the next variable | A variable holds only one value at a time, the most recent one.
Why should a programmer name a variable `averageScore` and not `a`? | The name tells a reader what the value means | The program runs faster with long names ;; A short name uses more memory ;; Names with one letter are not allowed | Meaningful names make a program easier to read, correct, and change.
The statement `count ← count + 1` appears in a program. What is its effect? | The value of `count` becomes greater by 1 | An error, because a number cannot be equal to itself plus 1 ;; The program checks whether `count` is 1 ;; A new variable `count + 1` appears | The old value is read, 1 is added, and the result is stored back in `count`.
A program must remember the best score of a game while the game is running. What does it need? | A variable that is changed when a better score appears | A Boolean value that says whether the game is over ;; A `DISPLAY` statement after each round ;; A new program for each round | A variable stores a value and can be updated later.
What is a variable in a program? | A name for a value that can change while the program runs | A value that never changes ;; A mistake in a program ;; A list of all commands | It is an abstraction: the name stands for the value that is stored under it.
Which of these is an expression and not a statement that changes something? | `price * 2 + 1` | `price ← 2` ;; `APPEND(list, 2)` ;; `REMOVE(list, 1)` | An expression only has a value. The others change a variable or a list.
The code `DISPLAY(x = 5)` runs when `x` holds 7. What is displayed? | `false` | `5` ;; `7` ;; `x = 5` | In this language `=` compares two values, so the result is a Boolean value.
What is the difference between `x ← 3` and `x = 3`? | The first one stores a value, and the second one compares two values | There is no difference ;; The first one compares two values, and the second one stores a value ;; Both display the number 3 | The arrow is the assignment. The sign `=` gives `true` or `false`.
The value of `n` is a two-digit number. What does `n MOD 10` give? | The last digit of the number | The first digit of the number ;; The number of digits ;; The number without its last digit | The remainder after division by 10 is the last digit.
A program uses the number 0.12 for a tax in ten different places. What is the best way to improve it? | Store the tax in one variable and use the variable in all ten places | Write the number in ten different ways ;; Delete nine of the places ;; Store the tax in ten variables | When the tax changes, only one line must be changed.
What does `17 / 5` evaluate to in the language of the exam? | `3.4` | `3` ;; `2` ;; `4` | The sign `/` is the usual division. The remainder is given by `MOD`.
What is needed to swap the values of two variables? | A third variable that keeps one of the values for a while | A list with at least ten elements ;; A loop that runs twice ;; A procedure with two parameters that displays them | After the first assignment one value would be lost without a third variable.
Which expression is true only if `x` is a multiple of both 2 and 3? | `x MOD 6 = 0` | `x MOD 5 = 0` ;; `x MOD 2 = 3` ;; `x MOD 3 = 2` | A number that is divided evenly by 2 and by 3 is divided evenly by 6.
In which case is `a MOD b` equal to `a`? | When `a` is less than `b` | When `a` is a multiple of `b` ;; When `b` is equal to 1 ;; When `a` is twice as large as `b` | If `a` is smaller than `b`, `b` fits into it zero times, and all of `a` is the remainder.
""")
both("cp31", 1, 2, "variables and expressions in the exam's pseudocode", """
+ A variable holds only the last value that was assigned to it
+ The expression on the right of the arrow is evaluated before the value is stored
+ `MOD` and `*` have the same precedence
+ `MOD` gives the remainder of a division
+ An expression can contain numbers, variables, operators, and calls of procedures
+ Parentheses can change the order in which the parts of an expression are evaluated
+ `RANDOM(1, 6)` can be a part of a larger expression
+ A value of a comparison is a Boolean value
+ A variable can appear on both sides of the arrow in one assignment
+ A good name of a variable describes the value that it holds
- `x ← y` makes the two variables change together from that moment on
- `+` is evaluated before `*` when it stands first
- `7 / 2` evaluates to 3
- `MOD` gives the whole part of a quotient
- A variable remembers all the values that it has ever had
- `x = 4` stores the number 4 in `x`
- A variable can be used in an expression only once
- The name of a variable changes the speed of a program
- After `x ← x + 1` the value of `x` is the same as before
- `3 MOD 8` evaluates to 0
""")

# ================= 3.2 lists and strings =================
FRUIT = ["apple", "pear", "plum", "fig", "kiwi", "lemon", "grape", "mango"]; CITY = ["Rome", "Oslo", "Lima", "Cairo", "Astana", "Tokyo", "Delhi", "Paris"]; PETS = ["cat", "dog", "fish", "bird", "horse", "frog"]
LN = ["scores", "values", "numbers", "data", "marks", "prices"]
ST = [("fruits", FRUIT), ("cities", CITY), ("pets", PETS)]
def some(R, n): return R.sample(range(1, 40), n)
IDX = "In this language the first element of a list has index 1."
@tpl("cp32_idx", 1)
def _(R):
    if R.random() < .5: nm, ws = R.choice(ST); xs = R.sample(ws, R.randint(4, 6))
    else: nm = R.choice(LN); xs = some(R, R.randint(4, 7))
    i = R.randint(1, len(xs)); return shows(R, f"{nm} ← {ls_(xs)}\nDISPLAY({nm}[{i}])", IDX + f" So index {i} belongs to `{xs[i - 1]}`.", wrong=[xs[i] if i < len(xs) else None, xs[i - 2] if i > 1 else None, xs[0], xs[-1], xs[len(xs) // 2]])
@tpl("cp32_nest", 2)
def _(R):
    n = R.randint(4, 6); xs = [R.randint(1, n) for _ in range(n)]; nm = R.choice(LN); i = R.randint(1, n); k = R.randrange(3); e = [f"{nm}[{nm}[{i}]]", f"{nm}[{i}] + {nm}[LENGTH({nm})]", f"{nm}[LENGTH({nm}) - {min(i, n - 1)}]"][k]; z = xs + [None] * 3
    w = [[xs[i - 1], z[xs[i - 1]], xs[i - 1] + i], [i + n, xs[i - 1], z[i] and z[i] + xs[-1]], [n - min(i, n - 1), z[n - min(i, n - 1)], xs[-1], xs[min(i, n - 1) - 1]]][k]
    return shows(R, f"{nm} ← {ls_(xs)}\nDISPLAY({e})", [f"First the inner part is evaluated: `{nm}[{i}]` is {xs[i - 1]}. Then `{nm}[{xs[i - 1]}]` is displayed.", f"`{nm}[{i}]` is {xs[i - 1]}, and `{nm}[LENGTH({nm})]` is the last element, {xs[-1]}.", f"`LENGTH({nm})` is {n}, so the index is {n - min(i, n - 1)}."][k] + " " + IDX, wrong=w)
def op(R, nm, xs, mk):
    """One random operation with a list: its code and the new list."""
    k = R.randrange(4); i = R.randint(1, len(xs)); v = mk(); q = f'"{v}"' if isinstance(v, str) else v
    return [(f"APPEND({nm}, {q})", xs + [v]), (f"INSERT({nm}, {i}, {q})", xs[:i - 1] + [v] + xs[i - 1:]), (f"REMOVE({nm}, {i})", xs[:i - 1] + xs[i:]), (f"{nm}[{i}] ← {q}", xs[:i - 1] + [v] + xs[i:])][k]
@tpl("cp32_ops", 2)
def _(R):
    if R.random() < .5: nm, ws = R.choice(ST); pool = R.sample(ws, len(ws)); xs = [pool.pop() for _ in range(3)]; mk = lambda: pool.pop() if pool else "nut"
    else: nm = R.choice(LN); pool = some(R, 12); xs = [pool.pop() for _ in range(4)]; mk = pool.pop
    c = [f"{nm} ← {ls_(xs)}"]; st = [xs]; kinds = set()
    for _ in range(R.choice([2, 3])):
        s, y = op(R, nm, st[-1], mk)
        if s[:5] in kinds: return None
        kinds.add(s[:5]); c.append(s); st.append(y)
    c.append(f"DISPLAY({nm})"); v = st[-1]
    def shift(d):
        """The same program read as if the first index were 1 + d."""
        try: return out_("\n".join(re.sub(r"(INSERT\(\w+, |REMOVE\(\w+, |\[)(\d+)([,)\]] ?)(?!\d)", lambda m: m[1] + str(int(m[2]) + d) + m[3], x) if j and j < len(c) - 1 else x for j, x in enumerate(c)))
        except Exception: return None
    w = [shift(1), shift(-1), ls_(st[-2]), ls_(v[::-1]), ls_(v[1:] + v[:1]), ls_(v[:-1]) if len(v) > 2 else None, ls_([*v[:-2], v[-1], v[-2]]) if len(v) > 2 else None]
    return shows(R, "\n".join(c), "The list after each step: " + "; ".join(o(ls_(x)) for x in st[1:]) + ". " + IDX, wrong=w)
@tpl("cp32_len", 1)
def _(R):
    nm = R.choice(LN); xs = some(R, R.randint(3, 6)); c = [f"{nm} ← {ls_(xs)}"]; n = len(xs); cnt = [0, 0]
    for _ in range(R.randint(2, 4)):
        k = R.randrange(4)
        if k == 0: c.append(f"APPEND({nm}, {R.randint(1, 40)})"); n += 1; cnt[0] += 1
        elif k == 1: c.append(f"INSERT({nm}, {R.randint(1, n)}, {R.randint(1, 40)})"); n += 1; cnt[0] += 1
        elif k == 2: c.append(f"REMOVE({nm}, {R.randint(1, n)})"); n -= 1; cnt[1] += 1
        else: c.append(f"{nm}[{R.randint(1, n)}] ← {R.randint(41, 60)}")
    return shows(R, "\n".join([*c, f"DISPLAY(LENGTH({nm}))"]), f"The list starts with {len(xs)} elements. `APPEND` and `INSERT` add one element each, `REMOVE` takes one away, and an assignment to an element does not change the length. ${len(xs)} + {cnt[0]} - {cnt[1]} = {n}$.", wrong=[len(xs), len(c) - 1, n + 1, n - 1, len(xs) + len(c) - 1])
@tpl("cp32_swap", 2)
def _(R):
    nm = R.choice(LN); i, j = R.choice([("1", f"LENGTH({nm})"), ("i", "j"), ("i", "i + 1"), ("1", "2"), ("k", "k - 1")]); a, b = f"{nm}[{i}]", f"{nm}[{j}]"; k = dict(i=2, j=4, k=3); what = {"1": "the first", "2": "the second", "i": "the one with index `i`", "j": "the one with index `j`", "i + 1": "the next one", "k": "the one with index `k`", "k - 1": "the one before it", f"LENGTH({nm})": "the last"}
    return pick(R, f"Which code segment swaps two elements of the list `{nm}`: {what[i]} and {what[j]}?", f"temp ← {a}\n{a} ← {b}\n{b} ← temp", [f"{a} ← {b}\n{b} ← {a}", f"temp ← {a}\n{b} ← temp\n{a} ← {b}", f"temp ← {i}\n{a} ← {b}\n{b} ← temp", f"temp ← {a}\n{a} ← {b}\n{b} ← {a}", f"REMOVE({nm}, {i})\nAPPEND({nm}, {a})"], "One of the two values must be saved in `temp` before it is overwritten. In the other segments one value is lost.", test=f"{nm} ← [5, 9, 2, 7, 4]\n§\nDISPLAY({nm})", runs=[k], key=f"cp32s{nm}{i}{j}")
@tpl("cp32_copy", 2)
def _(R):
    a, b = R.choice([("listA", "listB"), ("first", "second"), ("old", "new"), ("aList", "bList")]); xs = some(R, 3); v = R.randint(41, 60); i = R.randint(1, 3); k = R.randrange(3); c = [f"APPEND({a}, {v})", f"{a}[{i}] ← {v}", f"REMOVE({a}, {i})"][k]; show = R.choice([a, b])
    c = f"{a} ← {ls_(xs)}\n{b} ← {a}\n{c}\nDISPLAY({show})"; other = out_(c.replace(f"DISPLAY({show})", f"DISPLAY({b if show == a else a})"))
    return shows(R, c, f"`{b} ← {a}` stores a **copy** of the list. Later changes of `{a}` do not change `{b}`.", wrong=[other, ls_(xs[::-1]), ls_([v]), ls_(xs + [v]), ls_(xs + xs), ls_(xs[:2])])
@tpl("cp32_err", 2)
def _(R):
    nm = R.choice(LN); xs = some(R, R.randint(3, 6)); n = len(xs); bad_ = R.choice([f"DISPLAY({nm}[0])", f"DISPLAY({nm}[{n + 1}])", f"REMOVE({nm}, {n + 1})", f"{nm}[{n + 1}] ← 5", f"DISPLAY({nm}[LENGTH({nm}) + 1])", f"REMOVE({nm}, 0)"])
    g = [f"DISPLAY({nm}[{n}])", f"DISPLAY({nm}[1])", f"REMOVE({nm}, {n})", f"APPEND({nm}, {xs[0]})", f"DISPLAY({nm}[LENGTH({nm})])", f"INSERT({nm}, 1, {xs[1]})", f"{nm}[{n}] ← 0", f"DISPLAY({nm}[LENGTH({nm}) - 1])"]; run = lambda x: Run(f"{nm} ← {ls_(xs)}\n{x}").err
    assert run(bad_) == "index" and not any(run(x) for x in g); return mc(f"The list `{nm}` holds `{ls_(xs)}`. Which statement causes an error?", o(bad_), [o(x) for x in R.sample(g, 3)], f"The list has {n} elements, so its indices go from 1 to {n}. An index outside of this range stops the program.")
SUB = "In the language of this question, `concat(a, b)` returns the string `a` followed by the string `b`, and `substring(s, start, length)` returns `length` characters of `s` that begin at position `start`. The first character has position 1."
@tpl("cp32_sub", 1)
def _(R):
    w = R.choice(WORDS); n = len(w); i = R.randint(1, n - 2); k = R.randint(2, min(5, n - i + 1)); v = w[i - 1:i - 1 + k]
    return shows(R, f'word ← "{w}"\nDISPLAY(substring(word, {i}, {k}))', f"The part begins with character number {i}, “{w[i - 1]}”, and has {k} characters.", wrong=[w[i:i + k] if i + k <= n else None, w[i - 1:k] if k > i - 1 + 1 else None, w[:k] if i > 1 else w[1:k + 1], w[i - 1:i + k] if i + k <= n else None, w[i - 1:i - 2 + k], w[i - 2:i - 2 + k] if i > 1 else None], intro=SUB)
@tpl("cp32_conc", 2)
def _(R):
    w, z = R.sample(WORDS, 2); a, b = R.randint(2, 4), R.randint(2, 4); i = R.randint(1, len(z) - b + 1); k = R.randrange(2); c = [f'first ← "{w}"\nsecond ← "{z}"\nDISPLAY(concat(substring(first, 1, {a}), substring(second, {i}, {b})))', f'first ← "{w}"\nsecond ← substring(first, {i}, {b})\nDISPLAY(concat(second, substring(first, 1, {a})))'][k]
    x, y = (w[:a], z[i - 1:i - 1 + b]) if k == 0 else (w[i - 1:i - 1 + b], w[:a]); t = z if k == 0 else w
    return shows(R, c, f"The two parts are “{x}” and “{y}”. `concat` joins them in this order without a space.", wrong=[y + x, w[:a] + t[i:i + b], x + y[:-1], x + t[:b], x + " " + y if k == 0 else None], intro=SUB)
@tpl("cp32_take", 2)
def _(R):
    w = R.choice(WORDS); n = len(w); k = R.randint(2, 4); q = R.randrange(3); i = R.randint(2, n - k)
    r, v = [(f"substring(word, {n - k + 1}, {k})", w[-k:]), (f"concat(substring(word, 1, 1), substring(word, {n}, 1))", w[0] + w[-1]), (f"substring(word, {i}, {k})", w[i - 1:i - 1 + k])][q]
    ws = [[f"substring(word, {n - k}, {k})", f"substring(word, {k}, {n - k})", f"substring(word, 1, {k})", f"substring(word, {n - k + 1}, {n})"[:-len(str(n)) - 1] + f"{k - 1})"], [f"substring(word, 1, {n})", "concat(substring(word, 1, 1), substring(word, 2, 1))", f"concat(substring(word, {n}, 1), substring(word, 1, 1))", "substring(word, 1, 2)"], [f"substring(word, {i - 1}, {k})", f"substring(word, {i + 1}, {k})", f"substring(word, {k}, {i})", f"substring(word, {i}, {k - 1})"]][q]
    return pick(R, f"{SUB}\n\nThe variable `word` holds `\"{w}\"`. Which expression returns `\"{v}\"`?", r, ws, f"“{w}” has {n} characters. Count the positions from 1.", test=f'word ← "{w}"\nDISPLAY(§)', want=[v], key=f"cp32t{w}{r}")
@tpl("cp32_trace", 3)
def _(R):
    nm = R.choice(LN); xs = some(R, 4); i, j = R.sample([1, 2, 3, 4], 2); k = R.randrange(3)
    c = [f"{nm} ← {ls_(xs)}\nx ← {nm}[{i}]\nREMOVE({nm}, {i})\nAPPEND({nm}, x)\nDISPLAY({nm})", f"{nm} ← {ls_(xs)}\nx ← {nm}[4]\nREMOVE({nm}, 4)\nINSERT({nm}, {min(i, 3)}, x)\nDISPLAY({nm})", f"{nm} ← {ls_(xs)}\nx ← {nm}[{i}]\n{nm}[{i}] ← {nm}[{j}]\n{nm}[{j}] ← x\nREMOVE({nm}, 1)\nDISPLAY({nm})"][k]; v = out_(c); y = [int(t) for t in v[1:-1].split(",")]
    return shows(R, c, ["The element is taken out of its place and added to the end.", "The last element is moved to another place, and the elements after that place shift to the right.", f"The elements with indices {i} and {j} are swapped, and then the first element is removed."][k], wrong=[ls_(xs), ls_(y[::-1]), ls_(y[1:] + y[:1]), ls_(y[-1:] + y[:-1]), ls_([*y[:1], *y[1:][::-1]]), ls_(xs[1:]) if k == 2 else None])
@tpl("cp32_same_two", 2)
def _(R):
    nm = R.choice(LN); xs = some(R, 3); v = R.randint(41, 60); t = f"{nm} ← {ls_(xs)}\n§\nDISPLAY({nm})"; k = R.randrange(2); n = len(xs)
    if k == 0: want = ls_(xs + [v]); g = [f"APPEND({nm}, {v})", f"INSERT({nm}, 3, {v})\nx ← {nm}[3]\n{nm}[3] ← {nm}[4]\n{nm}[4] ← x", f"{nm} ← [{', '.join(map(str, xs))}, {v}]"]; b = [f"INSERT({nm}, 3, {v})", f"{nm}[3] ← {v}", f"INSERT({nm}, 1, {v})", f"APPEND({nm}, 4)"]
    else: want = ls_([v] + xs[1:]); g = [f"{nm}[1] ← {v}", f"REMOVE({nm}, 1)\nINSERT({nm}, 1, {v})", f"INSERT({nm}, 1, {v})\nREMOVE({nm}, 2)"]; b = [f"INSERT({nm}, 1, {v})", f"REMOVE({nm}, 1)\nAPPEND({nm}, {v})", f"INSERT({nm}, 1, {v})\nREMOVE({nm}, 1)", f"{nm}[0] ← {v}"]
    assert all(out_(t.replace("§", x)) == want for x in g) and all(out_(t.replace("§", x)) != want for x in b), (g, b)
    return pair(R, f"The list `{nm}` holds `{ls_(xs)}`. After which two code segments does it hold `{want}`?", g, b, "Follow the list step by step. `INSERT` shifts the elements to the right, `REMOVE` shifts them to the left, and an assignment replaces one element.")
deck1("cp32_deck", 1, """
A teacher writes a program for the marks of 30 students. Why is a list better than 30 variables? | The whole group has one name, and a loop can process it | A list makes the marks more exact ;; A program may have at most ten variables ;; A list hides the marks from other programs | With a list the same code works for 30 or for 300 students.
What does the index of an element of a list show? | The position of the element in the list | The value of the element ;; The number of elements in the list ;; The type of the element | For example, `aList[2]` is the second element.
What happens when a program uses the index 0 with a list in the exam's pseudocode? | There is an error, and the program stops | The first element is used ;; The last element is used ;; A new element is added | The first index is 1.
A list `names` has 5 elements. What does `INSERT(names, 2, "Ann")` do? | It puts “Ann” at index 2 and shifts the later elements to the right | It replaces the second element with “Ann” ;; It adds “Ann” to the end of the list ;; It puts two copies of “Ann” in the list | The length of the list becomes 6, and no element is lost.
What is the difference between `APPEND(a, 7)` and `a[1] ← 7`? | The first one makes the list longer, and the second one replaces an element | Both make the list longer ;; The first one replaces an element, and the second one makes the list longer ;; Both replace the last element | `APPEND` adds a new element at the end.
A program keeps the names and the ages of people in two lists. The element number 4 of both lists belongs to the same person. The program removes element 4 from the first list only. What is the result? | The names and the ages no longer match | Both lists become shorter ;; The program stops with an error at once ;; The age moves to the first list | The same change must be made in both lists.
What is a string? | An ordered sequence of characters | A whole number ;; A value that is true or false ;; A connection between two computers | Letters, digits, spaces, and other signs can be characters of a string.
What does concatenation of strings mean? | Two strings are joined end to end | A string is made shorter ;; The letters are put in alphabetical order ;; Two strings are compared | For example, “sun” and “flower” give “sunflower”.
What is a substring? | A part of a string | A string without letters ;; A second name of a string ;; A string that is longer than another one | For example, “flow” is a substring of “sunflower”.
How does data abstraction with a list help a programmer? | The programmer works with the collection by its name and does not think about how each value is stored | The program does not need any variables ;; The values cannot be changed anymore ;; The program needs no testing | The details are hidden behind one name, so the program is simpler to write and to change.
A program must keep a shopping list, and the number of items is not known in advance. What should it use? | A list that grows with `APPEND` | One variable for each possible item ;; A Boolean variable ;; A list with exactly ten items | The length of a list can change while the program runs.
After `REMOVE(aList, 1)`, where is the element that had index 2? | It has index 1 | It still has index 2 ;; It has index 3 ;; It is deleted as well | All elements to the right of the removed one shift to the left by one position.
`aList` holds 8 elements. Which index does the last element have? | `LENGTH(aList)` | `LENGTH(aList) - 1` ;; `LENGTH(aList) + 1` ;; `0` | The indices go from 1 to the length of the list.
What is stored in `b` after `b ← a`, when `a` is a list? | A copy of the list `a` | Only the first element of `a` ;; The length of `a` ;; A link, so that `b` changes together with `a` | In the exam's language the assignment of a list makes a copy.
Why is a user's answer stored as a string when the program asks for a name? | A name is a text and not a number | Strings take no memory ;; A number cannot be entered by a user ;; Only strings can be stored in variables | The type of the value depends on what the value means.
""")
both("cp32", 1, 2, "lists and strings in the exam's pseudocode", """
+ The index of the first element of a list is 1
+ `LENGTH(aList)` is equal to the index of the last element
+ `APPEND(aList, value)` increases the length of the list by 1
+ `REMOVE(aList, i)` shifts the elements after index `i` to the left
+ `INSERT(aList, i, value)` shifts elements to the right and loses none of them
+ A list can hold strings as well as numbers
+ An index can be a variable or an expression, such as `i + 1`
+ A list lets a program treat many related values as a single collection
+ A string is an ordered sequence of characters
+ The same value may appear in a list more than once
+ An assignment such as `aList[2] ← 9` does not change the length of the list
- The index of the first element of a list is 0
- `INSERT(aList, 2, value)` replaces the second element
- `REMOVE(aList, 1)` leaves an empty place at the beginning of the list
- `aList[LENGTH(aList) + 1]` is the last element
- All elements of a list must be different
- `bList ← aList` means that later changes of `aList` also change `bList`
- The length of a list cannot change while a program runs
- `APPEND(aList, value)` puts the value at the beginning of the list
- A list can store at most ten elements
- An index that is too large makes the program use the last element
- A string can contain only letters
""")

# ================= 3.3 conditionals =================
def iff(c, a, b=None, k=0):
    """Code of a choice. `a` and `b` are statements."""
    f = lambda s: "\n".join("  " + x for x in s.split("\n")); return f"IF({c})\n{{\n{f(a)}\n}}" + (f"\nELSE\n{{\n{f(b)}\n}}" if b is not None else "")
@tpl("cp33_if", 1)
def _(R):
    a, b = R.choice(V2); x, y = R.randint(2, 20), R.randint(2, 20); k, m = R.randint(2, 9), R.randint(2, 9); q = R.choice([">", "<", "≥", "≤"]); w = R.randrange(3)
    c = [f"{a} ← {x}\n{b} ← {y}\n" + iff(f"{a} {q} {b}", f"{a} ← {a} + {k}", f"{b} ← {b} + {m}") + f"\nDISPLAY({a})\nDISPLAY({b})", f"{a} ← {x}\n" + iff(f"{a} {q} {y}", f"{a} ← {a} * 2") + f"\n{a} ← {a} + {k}\nDISPLAY({a})", f"{a} ← {x}\n{b} ← {y}\n" + iff(f"{a} {q} {b}", f"DISPLAY({a} + {b})", f"DISPLAY({a} * {b})")][w]
    t = val_(f"x {q} y", x=x, y=y); return shows(R, c, f"The condition is {t}, because the values are {x} and {y}. So the {'first block runs' if t == 'true' else 'first block is skipped'}." + (" The last assignment does not belong to the block and always runs." if w == 1 else ""), wrong=[[f"{x + k} {y + m}", f"{x} {y}", f"{x + k} {y}", f"{x} {y + m}"], [x * 2, x + k, x * 2 + k, x], [x + y, x * y, x, y]][w])
@tpl("cp33_chain", 2)
def _(R):
    v = R.choice(["score", "points", "level", "temp", "speed"]); T_ = sorted(R.sample(range(2, 10), 3), reverse=True); T_ = [10 * t for t in T_]; names = R.choice([["gold", "silver", "bronze", "none"], ["high", "medium", "low", "zero"], ["red", "orange", "yellow", "green"], ["fast", "normal", "slow", "stop"]]); x = R.choice([R.randint(T_[2], 99), R.choice(T_), T_[2] - R.randint(1, 9)]); els = R.random() < .5
    if els: c = iff(f"{v} ≥ {T_[2]}", f'DISPLAY("{names[2]}")', f'DISPLAY("{names[3]}")'); c = iff(f"{v} ≥ {T_[1]}", f'DISPLAY("{names[1]}")', c); c = iff(f"{v} ≥ {T_[0]}", f'DISPLAY("{names[0]}")', c)
    else: c = "\n".join(iff(f"{v} ≥ {t}", f'DISPLAY("{s}")') for t, s in zip(T_, names))
    w = [out_(f"{v} ← {x}\n" + z) for z in [iff(f"{v} ≥ {T_[2]}", f'DISPLAY("{names[2]}")')]] + [names[0], names[1], names[3], " ".join(names[1:3]), " ".join(names[:3]), " ".join(names[:2])]
    return shows(R, f"{v} ← {x}\n{c}", "Each `IF` stands inside the `ELSE` block of the one before it, so at most one word is displayed: the first condition that is true decides." if els else "These are three separate `IF` statements. Each condition is checked, so several words can be displayed.", wrong=R.sample(w, len(w)))
@tpl("cp33_over", 2)
def _(R):
    v, g = R.choice([("score", "grade"), ("points", "rank"), ("age", "group"), ("weight", "category")]); T_ = sorted(R.sample(range(2, 10), 3)); T_ = [10 * t for t in T_]; if_up = R.random() < .5; order = T_ if if_up else T_[::-1]; x = R.randint(T_[1], 99); names = {t: n for t, n in zip(T_, ["basic", "middle", "top"])}
    c = f'{v} ← {x}\n{g} ← "none"\n' + "\n".join(iff(f"{v} ≥ {t}", f'{g} ← "{names[t]}"') for t in order) + f"\nDISPLAY({g})"
    return shows(R, c, f"All three conditions are checked one after another, and a later assignment replaces an earlier one. So the **last** true condition decides: `{v} ≥ {[t for t in order if x >= t][-1]}`.", wrong=["basic", "middle", "top", "none"])
def conds(R, v):
    a = R.randint(2, 20) * R.choice([1, 5]); b = a + R.randint(3, 12) * R.choice([1, 5]); return a, b
@tpl("cp33_range", 1)
def _(R):
    v, w, un = R.choice([("age", "a person's age", "years"), ("temp", "a temperature", "degrees"), ("speed", "a speed", "kilometers per hour"), ("score", "a score", "points"), ("height", "a height", "centimeters")]); a, b = conds(R, v); k = R.randrange(4)
    st, r, ws = [(f"is from {a} to {b} {un}, including both ends", f"{v} ≥ {a} AND {v} ≤ {b}", [f"{v} ≥ {a} OR {v} ≤ {b}", f"{v} > {a} AND {v} < {b}", f"{v} ≤ {a} AND {v} ≥ {b}"]), (f"is less than {a} or greater than {b} {un}", f"{v} < {a} OR {v} > {b}", [f"{v} < {a} AND {v} > {b}", f"{v} > {a} OR {v} < {b}", f"{v} ≤ {a} OR {v} ≥ {b}"]),
                 (f"is greater than {a} and less than {b} {un}, without the ends", f"{v} > {a} AND {v} < {b}", [f"{v} ≥ {a} AND {v} ≤ {b}", f"{v} > {a} OR {v} < {b}", f"{v} < {a} AND {v} > {b}"]), (f"is **not** between {a} and {b} {un} (the ends {a} and {b} count as between)", f"NOT ({v} ≥ {a} AND {v} ≤ {b})", [f"NOT ({v} ≥ {a} OR {v} ≤ {b})", f"NOT ({v} < {a}) AND NOT ({v} > {b})", f"NOT ({v} > {a} AND {v} < {b})"])][k]
    return pick(R, f"The variable `{v}` holds {w}. Which expression is true exactly when the value {st}?", r, ws, "`AND` needs both parts to be true, and `OR` needs at least one of them. Check the two ends and a number in the middle.", test="DISPLAY(§)", runs=[{v: t} for t in (a - 1, a, a + 1, b - 1, b, b + 1)], key=f"cp33r{v}{a}{b}{k}")
NEG = {"=": "≠", "≠": "=", ">": "≤", "≤": ">", "<": "≥", "≥": "<"}
@tpl("cp33_not", 2)
def _(R):
    a, b = R.choice(V2); p, q = R.choice(list(NEG)), R.choice(list(NEG)); m, n = R.randint(1, 20), R.randint(1, 20); k = R.choice(["AND", "OR"]); j = "OR" if k == "AND" else "AND"; s = f"NOT ({a} {p} {m} {k} {b} {q} {n})"
    ws = [f"{a} {NEG[p]} {m} {k} {b} {NEG[q]} {n}", f"{a} {p} {m} {j} {b} {q} {n}", f"{a} {NEG[p]} {m} {j} {b} {q} {n}", f"{a} {p} {m} {k} {b} {NEG[q]} {n}"]
    return pick(R, f"Which expression always has the same value as this one?\n\n{J(s)}", f"{a} {NEG[p]} {m} {j} {b} {NEG[q]} {n}", ws, f"`NOT` turns each comparison into the opposite one, and it changes `{k}` into `{j}`. The opposite of `{p}` is `{NEG[p]}`" + (f", and the opposite of `{q}` is `{NEG[q]}`." if p != q else "."), test="DISPLAY(§)", runs=[{a: x, b: y} for x in (m - 1, m, m + 1) for y in (n - 1, n, n + 1)], key=s)
@tpl("cp33_bool", 2)
def _(R):
    vs = R.choice([("p", "q", "r"), ("sunny", "warm", "weekend"), ("open", "paid", "member"), ("a", "b", "c")]); vals = [R.random() < .5 for _ in vs]; x, y, z = vs; E_ = [f"{x} AND {y}", f"{x} OR {z}", f"NOT {x}", f"NOT ({y} AND {z})", f"({x} OR {y}) AND {z}", f"{x} AND (NOT {y})", f"(NOT {x}) OR {z}", f"({x} AND {y}) OR {z}", f"NOT ({x} OR {z})", f"{y} AND (NOT {z})"]; ev = {e: val_(e, **dict(zip(vs, vals))) for e in E_}
    want = R.choice(["true", "false"]); g, b = [e for e in E_ if ev[e] == want], [e for e in E_ if ev[e] != want]
    if not g or len(b) < 3: return None
    r = R.choice(g); return mc("The Boolean variables have these values: " + ", ".join(f"`{v}` is {'true' if t else 'false'}" for v, t in zip(vs, vals)) + f". Which expression is {want}?", o(r), [o(e) for e in R.sample(b, 3)], f"`{r}` is {want}. " + "`AND` is true only if both parts are true, `OR` is true if at least one part is true, and `NOT` gives the opposite value.")
@tpl("cp33_which", 2)
def _(R):
    v = R.choice(["x", "n", "num", "value"]); a = R.randint(3, 12); b = a + R.randint(4, 12); m = R.choice([2, 3, 5]); k = R.randrange(4); W4 = R.choice([["A", "B", "C", "D"], ["north", "east", "south", "west"], ["one", "two", "three", "four"]])
    c = [iff(f"{v} > {a}", iff(f"{v} < {b}", f'DISPLAY("{W4[0]}")', f'DISPLAY("{W4[1]}")'), f'DISPLAY("{W4[2]}")'), iff(f"{v} MOD {m} = 0", iff(f"{v} > {b}", f'DISPLAY("{W4[0]}")', f'DISPLAY("{W4[1]}")'), f'DISPLAY("{W4[2]}")'), iff(f"{v} > {a} AND {v} MOD 2 = 1", f'DISPLAY("{W4[0]}")', iff(f"{v} > {b}", f'DISPLAY("{W4[1]}")', f'DISPLAY("{W4[2]}")')), iff(f"{v} < {a} OR {v} > {b}", iff(f"{v} > {b}", f'DISPLAY("{W4[0]}")', f'DISPLAY("{W4[1]}")'), f'DISPLAY("{W4[2]}")')][k]
    res = {t: out_(c, **{v: t}) for t in range(1, b + 9)}; want = R.choice(W4[:3]); g, n = [t for t in res if res[t] == want], [t for t in res if res[t] != want]
    if not g or len(n) < 3: return None
    r = R.choice(g); near3 = sorted(n, key=lambda t: (min(abs(t - a), abs(t - b)), R.random()))[:6]; return mc(f"Consider the following code segment.\n\n{J(c)}\n\nFor which value of `{v}` is “{want}” displayed?", o(r), [o(t) for t in R.sample(near3, 3)], f"With `{v}` equal to {r} the conditions lead to the block that displays “{want}”. The other values lead to other blocks.")
@tpl("cp33_rule", 1)
def _(R):
    S_ = [("A ride in a park is open to people who are at least 120 centimeters tall and at most 75 years old.", "height ≥ 120 AND age ≤ 75", ["height ≥ 120 OR age ≤ 75", "height > 120 AND age > 75", "NOT (height ≥ 120) AND age ≤ 75"]), ("A museum is free for children under 7 and for members.", "age < 7 OR member", ["age < 7 AND member", "age > 7 OR member", "NOT (age < 7 OR member)"]), ("A lamp turns on when it is dark and there is somebody in the room.", "dark AND moving", ["dark OR moving", "NOT dark AND moving", "dark AND (NOT moving)"]),
          ("A parcel is sent for free if it weighs less than 2 kilograms or costs more than 50 dollars.", "weight < 2 OR price > 50", ["weight < 2 AND price > 50", "weight > 2 OR price < 50", "NOT (weight < 2 OR price > 50)"]), ("An alarm rings if the door is open and the code was not entered.", "open AND (NOT code)", ["open AND code", "(NOT open) AND code", "open OR (NOT code)"]), ("A student passes if the exam mark is at least 50 and the project is finished.", "mark ≥ 50 AND finished", ["mark ≥ 50 OR finished", "mark > 50 AND (NOT finished)", "mark ≤ 50 AND finished"]),
          ("A user can post a message only if the user is logged in and is not blocked.", "loggedIn AND (NOT blocked)", ["loggedIn AND blocked", "loggedIn OR (NOT blocked)", "(NOT loggedIn) AND (NOT blocked)"]), ("A store gives a discount to students and to people over 65.", "student OR age > 65", ["student AND age > 65", "student OR age < 65", "(NOT student) AND age > 65"]), ("A plant is watered if the soil is dry or the temperature is above 30 degrees.", "dry OR temp > 30", ["dry AND temp > 30", "dry OR temp < 30", "(NOT dry) OR temp > 30"]), ("A phone shows a warning if the battery is below 15 percent and the phone is not charging.", "battery < 15 AND (NOT charging)", ["battery < 15 OR charging", "battery < 15 AND charging", "battery > 15 AND (NOT charging)"])]
    i = R.randrange(len(S_)); s, r, w = S_[i]; return mc(s + " Which expression describes this rule?", o(r), [o(x) for x in w], "“And” in the rule means that both parts must be true, and “or” means that one of them is enough." if i not in (1, 7) else "Either of the two groups is enough, so the parts are joined with `OR`, although the sentence uses the word “and”.", key=f"cp33u{i}")
@tpl("cp33_miss", 3)
def _(R):
    a, b = R.choice(V2); k = R.randrange(3); T = [("the larger of the two values", ">", lambda x, y: max(x, y)), ("the smaller of the two values", "<", lambda x, y: min(x, y)), ("the distance between the two values, which is never negative", ">", lambda x, y: abs(x - y))][k]
    if k < 2: body = iff("§", f"DISPLAY({a})", f"DISPLAY({b})")
    else: body = iff("§", f"DISPLAY({a} - {b})", f"DISPLAY({b} - {a})")
    runs = [{a: x, b: y} for x, y in ((3, 8), (8, 3), (5, 5))]; r = f"{a} {T[1]} {b}"
    return pick(R, f"This code segment should display {T[0]}. Which expression can replace <MISSING CONDITION>?\n\n{J(body.replace('§', '<MISSING CONDITION>'))}", r, [f"{b} {T[1]} {a}", f"{a} = {b}", f"{a} ≠ {b}", f"{a} + {b} > 0"], f"When `{r}` is true, the first block must run, and otherwise the second one. If the two values are equal, both blocks give the same result.", test=body, runs=runs, want=[str(T[2](*q.values())) for q in runs], key=f"cp33m{a}{k}")
@tpl("cp33_eq_two", 3)
def _(R):
    v = R.choice(["x", "n", "value", "num"]); a = R.randint(3, 15); b = a + R.randint(3, 9); s, g, w = R.choice([(f"{v} ≥ {a}", [f"{v} > {a} OR {v} = {a}", f"NOT ({v} < {a})", f"{v} > {a - 1}"], [f"NOT ({v} > {a})", f"{v} > {a} AND {v} = {a}", f"NOT ({v} ≤ {a})"]), (f"{v} > {a} AND {v} < {b}", [f"NOT ({v} ≤ {a} OR {v} ≥ {b})", f"{v} ≥ {a + 1} AND {v} ≤ {b - 1}", f"{v} < {b} AND {v} > {a}"], [f"NOT ({v} ≤ {a} AND {v} ≥ {b})", f"{v} > {a} OR {v} < {b}", f"{v} ≥ {a} AND {v} ≤ {b}"]), (f"{v} < {a} OR {v} > {b}", [f"NOT ({v} ≥ {a} AND {v} ≤ {b})", f"{v} > {b} OR {v} < {a}", f"{v} ≤ {a - 1} OR {v} ≥ {b + 1}"], [f"{v} < {a} AND {v} > {b}", f"NOT ({v} > {a} AND {v} < {b})", f"NOT ({v} ≥ {a} OR {v} ≤ {b})"])])
    val3 = lambda e: [val_(e, **{v: t}) for t in range(a - 3, b + 4)]; assert all(val3(x) == val3(s) for x in g) and all(val3(x) != val3(s) for x in w), (s, g, w)
    return pair(R, f"The variable `{v}` holds an integer. Which two expressions are true for exactly the same values as `{s}`?", g, w, f"Check the integers around {a}" + (f" and {b}" if str(b) in s else "") + ": one wrong value is enough to reject an expression.")
deck1("cp33_deck", 1, """
What does an `IF` statement without `ELSE` do when its condition is false? | It skips its block, and the program goes on | It runs its block once ;; It stops the program ;; It checks the condition again until it is true | Nothing happens in this case, and the next statement after the block runs.
How many of the two blocks of an `IF … ELSE` statement run? | Exactly one | Both, one after the other ;; None, if the condition is false ;; The first one always, and the second one sometimes | The condition is either true or false, so one block is chosen.
What is selection in an algorithm? | A condition decides which part of the algorithm runs | The steps run in the order in which they are written ;; A part of the algorithm is repeated ;; A value is given to a variable | Sequencing, selection, and iteration are the three building blocks of algorithms.
When is `A OR B` false? | Only when both `A` and `B` are false | When `A` is false ;; When `A` and `B` are different ;; Only when both `A` and `B` are true | One true part is enough for `OR`.
When is `A AND B` true? | Only when both `A` and `B` are true | When at least one of them is true ;; When `A` and `B` are different ;; When `A` is true | Both parts are needed for `AND`.
Two separate `IF` statements are changed into one `IF … ELSE`. What may change in the program? | Now only one of the two blocks can run | The program must run twice ;; Both blocks always run ;; The conditions are no longer checked | Two separate `IF` statements can both run their blocks.
What is a nested conditional statement? | A conditional statement inside another one | Two conditional statements one after the other ;; A conditional statement in a loop that never ends ;; A condition without variables | The inner condition is checked only if the program enters the outer block.
A program must do one thing for negative numbers, another for zero, and a third for positive numbers. What fits best? | A conditional statement with a second one inside its `ELSE` block | A loop that runs three times ;; One `IF` statement without `ELSE` ;; Three variables | There are three cases, so two conditions are needed.
Which value does the condition of an `IF` statement have? | A Boolean value | A string ;; A list ;; Any number from 1 to 10 | It must be either true or false.
What does `NOT (x > 10)` mean? | `x` is 10 or less | `x` is less than 10 ;; `x` is greater than 10 ;; `x` is not a number | The opposite of “greater than” is “less than or equal to”.
In what case do `IF(a > b)` and `IF(a ≥ b)` behave differently? | When `a` and `b` are equal | When `a` is greater than `b` ;; When `b` is greater than `a` ;; When both are negative | The second condition is true for equal values, and the first one is false.
A game says “You win” if the score is over 100 and the time is not over. The score is 120, and the time is over. What happens with the condition `score > 100 AND (NOT timeOver)`? | It is false, because the second part is false | It is true, because the score is high enough ;; It is true, because one part is enough ;; It causes an error | `AND` needs both parts to be true.
Why does `x > 5 AND x < 3` never become true? | No number is greater than 5 and less than 3 at the same time | `AND` can be used only with Boolean variables ;; The two parts must be in parentheses ;; `x` can be compared only once | For such a number at least one of the two parts is false.
Why is `x > 3 OR x < 5` true for every number? | Every number fits at least one of the two parts | `OR` is always true ;; The two parts are opposite ;; The number 4 is in the middle | A number that is not greater than 3 is surely less than 5.
Two programs differ only in the order of two separate `IF` statements. When can the results be different? | When the block of the first one changes a variable that the second one checks | Never, because the order of `IF` statements does not matter ;; Always ;; Only when both conditions are false | The statements run one after another, so the second condition sees the changed value.
""")
both("cp33", 1, 2, "conditional statements and Boolean expressions", """
+ The block of an `IF` statement runs only if its condition is true
+ In an `IF … ELSE` statement exactly one of the two blocks runs
+ `NOT` changes true into false and false into true
+ `A AND B` is false if at least one of the parts is false
+ `A OR B` is true if at least one of the parts is true
+ A conditional statement can stand inside another one
+ `NOT (A AND B)` has the same value as `(NOT A) OR (NOT B)`
+ Two separate `IF` statements can both run their blocks
+ A comparison such as `x ≥ 5` is a Boolean expression
+ The order of separate `IF` statements can change the result of a program
+ The block after `ELSE` has no condition of its own
- The block of an `IF` statement is repeated until its condition becomes false
- In an `IF … ELSE` statement both blocks can run
- `A OR B` is true only if both parts are true
- `NOT (x < 5)` means the same as `x > 5`
- A condition can have three values: true, false, and zero
- `A AND B` is true if at least one of the parts is true
- An `IF` statement must always have an `ELSE` block
- `NOT (A OR B)` has the same value as `(NOT A) OR (NOT B)`
- A program stops when the condition of an `IF` statement is false
- Conditions can compare only numbers that are whole
- The statements after an `IF` block run only if the condition was true
""")
