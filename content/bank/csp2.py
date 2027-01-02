"""AP Computer Science Principles, topics 3.4-3.7: loops, procedures, random values and simulations, efficiency. English only."""
import math
from .csp import *

def block(head, *body): return head + "\n{\n" + "\n".join("  " + l for b in body for l in b.split("\n")) + "\n}"
def rep(n, *b): return block(f"REPEAT {n} TIMES", *b)
def until(c, *b): return block(f"REPEAT UNTIL({c})", *b)
def each(x, a, *b): return block(f"FOR EACH {x} IN {a}", *b)
def proc(h, *b): return block(f"PROCEDURE {h}", *b)

def again(f):
    """Random grids often do not fit, so a few are tried."""
    def g(R):
        for _ in range(25):
            if (x := f(R)) is not None: return x
    return g
# ---- the robot ----
GW = "A robot stands in a grid. It is drawn as a triangle that points in the direction of its movement. It can move into white squares. It cannot move into black squares or leave the grid."
def grid(R, n, blocks, at=None):
    """A random grid with open squares and a robot."""
    m = [["."] * n for _ in range(n)]
    for _ in range(blocks): m[R.randrange(n)][R.randrange(n)] = "#"
    free = [(r, c) for r in range(n) for c in range(n) if m[r][c] == "."]; r, c = at or R.choice(free); m[r][c] = "."; return ["".join(x) for x in m], (r, c, R.choice(TURN))
def fig(m, at, goal=None): return {"m": m, "r": [at[0], at[1], TURN.index(at[2])], **({"q": list(goal)} if goal else {})}
def place(p): return f"Row {p[0] + 1}, column {p[1] + 1}, facing {p[2]}"
def walk(R, k):
    """A random program for a robot: pieces of the form "move a times, then turn"."""
    out = []
    for i in range(k):
        n = R.randint(1, 3); out.append(rep(n, "MOVE_FORWARD()") if n > 1 else "MOVE_FORWARD()")
        if i < k - 1: out.append(R.choice(["ROTATE_LEFT()", "ROTATE_RIGHT()"]))
    if R.random() < .4: out.append(R.choice(["ROTATE_LEFT()", "ROTATE_RIGHT()"]))
    return "\n".join(out)
def flip(c): return c.replace("ROTATE_LEFT", "§").replace("ROTATE_RIGHT", "ROTATE_LEFT").replace("§", "ROTATE_RIGHT")
def go(c, m, at, goal=None): b = Robot(m, at, goal); r = Run(c, robot=b); return None if r.err else b.at()
@tpl("cp34_bot", 2)
@again
def _(R):
    m, at = grid(R, 5, R.randint(3, 7)); c = walk(R, R.choice([2, 3])); v = go(c, m, at)
    if not v or v[:2] == at[:2]: return None
    w = [go(flip(c), ["." * 9] * 9, (at[0] + 2, at[1] + 2, at[2]))]; w = [(x[0] - 2, x[1] - 2, x[2]) if x else None for x in w]; w += [(v[0], v[1], TURN[(TURN.index(v[2]) + 2) % 4]), (v[0], v[1], TURN[(TURN.index(v[2]) + R.choice([1, 3])) % 4]), (v[0] + R.choice([-1, 1]), v[1], v[2]), (v[0], v[1] + R.choice([-1, 1]), v[2])]
    w = [x for x in dict.fromkeys(w) if x and x != v and 0 <= x[0] < 5 and 0 <= x[1] < 5 and m[x[0]][x[1]] != "#"]
    return mc(f"{GW}\n\n{J(c)}\n\nThe rows are numbered from the top, and the columns from the left. Where is the robot after the program runs?", place(v), [place(x) for x in w[:3]], f"At the start the robot is in row {at[0] + 1}, column {at[1] + 1} and faces {at[2]}. `ROTATE_LEFT` and `ROTATE_RIGHT` turn it on the spot by 90 degrees, as seen from the robot itself. It ends in row {v[0] + 1}, column {v[1] + 1}.", g=fig(m, at), key=c + repr((m, at))) if len(w) > 2 else None
@tpl("cp34_goal", 2)
@again
def _(R):
    m, at = grid(R, 5, R.randint(4, 8)); k = R.choice([2, 3, 3]); c = walk(R, k).rsplit("\nROTATE", 1)[0]; v = go(c, m, at)
    if not v or abs(v[0] - at[0]) + abs(v[1] - at[1]) < 3: return None
    goal = v[:2]; ls = c.split("\n"); ws = [flip(c)] + [walk(R, k) for _ in range(6)]
    for i, l in enumerate(ls):
        if l.startswith("ROTATE"): ws.append("\n".join(ls[:i] + [flip(l)] + ls[i + 1:]))
        if l.startswith("REPEAT"): a = int(l.split()[1]); ws += ["\n".join(ls[:i] + [l.replace(str(a), str(b))] + ls[i + 1:]) for b in (a + 1, a - 1) if b > 1]
    ws = [x for x in dict.fromkeys(ws) if x != c and (go(x, m, at) or (9, 9, 9))[:2] != goal]; near4 = ws[:1] + ws[7:] + ws[1:7]
    return mc(f"{GW} The gray square is open too.\n\nAfter which code segment does the robot stand in the gray square?", o(c), [o(x) for x in near4[:3]], f"The robot starts in row {at[0] + 1}, column {at[1] + 1} and faces {at[2]}. Follow each program step by step: the other ones end in another square or lead into a wall.", g=fig(m, at, goal), key="g" + c + repr((m, at))) if len(near4) > 2 else None
@tpl("cp34_can", 3)
@again
def _(R):
    m, at = grid(R, 5, R.randint(3, 6)); t = R.choice(["ROTATE_LEFT()", "ROTATE_RIGHT()"]); k = R.choice([2, 3]); c = rep(k, until("NOT (CAN_MOVE(forward))", "MOVE_FORWARD()"), t); b = Robot(m, at); r = Run(c, robot=b)
    if r.err or len(b.path) < 5: return None
    v = b.at()[:2]; f = lambda p: f"Row {p[0] + 1}, column {p[1] + 1}"; w = [go(flip(c), m, at), b.path[-2], go(c.replace(f"REPEAT {k}", f"REPEAT {k - 1}"), m, at), go(c.replace(f"REPEAT {k}", f"REPEAT {k + 1}"), m, at), at, b.path[1]]; w = [x for x in dict.fromkeys(x[:2] for x in w if x) if x != v]
    return mc(f"{GW} `CAN_MOVE(forward)` is true if there is an open square in front of the robot.\n\n{J(c)}\n\nThe rows are numbered from the top, and the columns from the left. In which square does the robot stop?", f(v), [f(x) for x in w[:3]], f"The inner loop moves the robot until there is a wall or a black square in front of it. Then the robot turns. This happens {k} times. The path: " + ", ".join(f"({p[0] + 1}, {p[1] + 1})" for p in b.path) + ".", g=fig(m, at), key="c" + c + repr((m, at))) if len(w) > 2 else None

# ================= 3.4 loops =================
ACC = ["sum", "total", "result", "count", "value"]
@tpl("cp34_rep", 1)
def _(R):
    s = R.choice(ACC); a, k, n = R.randint(0, 9), R.randint(2, 6), R.randint(3, 6); w = R.randrange(4)
    c = [f"{s} ← {a}\n" + rep(n, f"{s} ← {s} + {k}"), f"{s} ← {a % 3 + 1}\n" + rep(min(n, 4), f"{s} ← {s} * {min(k, 3)}"), f"{s} ← 0\ni ← 1\n" + rep(n, f"{s} ← {s} + i", "i ← i + 1"), f"{s} ← {a + 40}\n" + rep(n, f"{s} ← {s} - {k}")][w] + f"\nDISPLAY({s})"; v = int(out_(c))
    return shows(R, c, "", wrong=[[a + k, k * n, a + k * (n - 1), a + k * (n + 1)], [(a % 3 + 1) * min(k, 3) * min(n, 4), v * min(k, 3), v // min(k, 3)], [n, n * (n - 1) // 2, (n + 1) * (n + 2) // 2], [a + 40 - k, v + k, v - k]][w], names=f"i {s}" if w == 2 else s)
@tpl("cp34_until", 2)
def _(R):
    x = R.choice(["x", "n", "num", "value"]); s = R.choice(["count", "steps", "times"]); w = R.randrange(4); a, k, t = R.randint(1, 5), R.randint(2, 6), R.randint(15, 40)
    c = [f"{x} ← {a}\n{s} ← 0\n" + until(f"{x} > {t}", f"{x} ← {x} * 2", f"{s} ← {s} + 1"), f"{x} ← {t}\n{s} ← 0\n" + until(f"{x} < {k}", f"{x} ← {x} - {k}", f"{s} ← {s} + 1"), f"{x} ← {a}\n" + until(f"{x} ≥ {t}", f"{x} ← {x} + {k}"), f"{x} ← {t}\n" + until(f"{x} ≤ {k + 2}", f"{x} ← {x} - {k}")][w]; d = R.choice([x, s]) if w < 2 else x
    c += f"\nDISPLAY({d})"; r = Run(c); v = int(r.out); p = int(show_(r.rows[-2][d])) if len(r.rows) > 1 else None
    return shows(R, c, f"The condition is checked before each pass, and the loop stops when it becomes **true**.", wrong=[p, v + (1 if d == s else k), v - 1 if d == s else None, t if w > 1 else None], names=f"{x} {s}" if w < 2 else x)
@tpl("cp34_times", 2)
def _(R):
    x = R.choice(["i", "n", "k", "x"]); w = R.randrange(4); a, b, k = R.randint(1, 6), R.randint(12, 30), R.randint(2, 5); cond, st, step = [(f"{x} > {b}", a, f"{x} ← {x} + {k}"), (f"{x} ≥ {b}", a, f"{x} ← {x} + {k}"), (f"{x} = {a + k * 5}", a, f"{x} ← {x} + {k}"), (f"{x} < {a}", b, f"{x} ← {x} - {k}")][w]
    c = f"{x} ← {st}\n" + until(cond, 'DISPLAY("hi")', step); r = Run(c); v = len(r.shown)
    return mc(f"Consider the following code segment.\n\n{J(c)}\n\nHow many times is “hi” displayed?", v, [v + 1, v - 1, b - a, v + 2], watch(c, x, f"The loop stops as soon as `{cond}` is true, so “hi” is displayed {v} times."), pos=1)
@tpl("cp34_each", 1)
def _(R):
    a = R.choice(LN); xs = [R.randint(1, 20) for _ in range(R.randint(4, 6))]; s = R.choice(["sum", "count", "result"]); k = R.choice([5, 8, 10, 12]); w = R.randrange(5); i = "item"
    b = [f"{s} ← {s} + {i}", iff(f"{i} > {k}", f"{s} ← {s} + 1"), iff(f"{i} MOD 2 = 0", f"{s} ← {s} + {i}"), iff(f"{i} < {k}", f"{s} ← {s} + {i}"), iff(f"{i} MOD 2 = 1", f"{s} ← {s} + 1")][w]
    f = [lambda x: True, lambda x: x > k, lambda x: x % 2 == 0, lambda x: x < k, lambda x: x % 2 == 1][w]; yes = [x for x in xs if f(x)]
    return shows(R, f"{a} ← {ls_(xs)}\n{s} ← 0\n" + each(i, a, b) + f"\nDISPLAY({s})", ("All elements are added" if w == 0 else "These elements fit the condition: " + (", ".join(map(str, yes)) or "none") + (". They are added" if w in (2, 3) else ". They are counted")) + ".", wrong=[sum(yes), len(yes), sum(xs), len(xs), sum(xs) - sum(yes), len(xs) - len(yes), yes[-1] if yes else None])
@tpl("cp34_idx", 2)
def _(R):
    a = R.choice(LN); xs = some(R, R.randint(4, 6)); n = len(xs); w = R.randrange(4)
    c = [f"i ← 1\n" + rep(f"LENGTH({a})", iff("i MOD 2 = 1", f"DISPLAY({a}[i])"), "i ← i + 1"), f"i ← 2\n" + until(f"i > LENGTH({a})", f"DISPLAY({a}[i])", "i ← i + 2"), f"i ← LENGTH({a})\n" + rep(f"LENGTH({a})", f"DISPLAY({a}[i])", "i ← i - 1"), f"i ← 1\n" + until(f"i = LENGTH({a})", f"DISPLAY({a}[i + 1] - {a}[i])", "i ← i + 1")][w]
    j = lambda v: " ".join(map(str, v)); d = [xs[i + 1] - xs[i] for i in range(n - 1)]
    return shows(R, f"{a} ← {ls_(xs)}\n{c}", ["`i` is an index and not a value. Only the elements with odd indices are displayed.", "`i` takes the values 2, 4, and so on while it is not greater than the length of the list.", "`i` goes from the last index down to 1, so the elements are displayed in reverse order.", "Each element is subtracted from the next one."][w], wrong=[j(xs[::2]), j(xs[1::2]), j(xs[::-1]), j(xs), j(x for x in xs if x % 2), j(x for x in xs if x % 2 == 0), j(d[::-1]) if w == 3 else j(xs[:-1]), j(-x for x in d) if w == 3 else None, j(sorted(xs))])
@tpl("cp34_change", 3)
def _(R):
    a = R.choice(LN); xs = some(R, 4); k = R.randint(2, 5); w = R.randrange(4)
    c = [f"i ← 1\n" + rep(f"LENGTH({a})", iff(f"{a}[i] > {sorted(xs)[1]}", f"{a}[i] ← {a}[i] - {k}"), "i ← i + 1"), f"i ← 2\n" + until(f"i > LENGTH({a})", f"{a}[i] ← {a}[i] + {a}[i - 1]", "i ← i + 1"), f"new ← []\n" + each("item", a, "INSERT(new, 1, item)" if False else f"APPEND(new, item * {k})"), f"i ← 1\n" + until(f"i > LENGTH({a})", iff(f"{a}[i] MOD 2 = 0", f"REMOVE({a}, i)", "i ← i + 1"))][w]
    d = "new" if w == 2 else a; full = f"{a} ← {ls_(xs)}\n{c}\nDISPLAY({d})"; cum = [xs[0]] + [xs[i] + xs[i - 1] for i in range(1, 4)]
    return shows(R, full, ["Only the elements that are greater than " + str(sorted(xs)[1]) + " are changed.", "Each element is increased by the **new** value of the element before it, so the sums grow along the list.", f"The new list gets every element multiplied by {k}.", "Even elements are removed. After a removal `i` does not change, because the next element has moved to this place."][w], wrong=[ls_(xs), ls_([x - k for x in xs]), ls_(cum), ls_([x * k for x in xs[::-1]]) if w == 2 else None, ls_([x for x in xs if x % 2 == 0]) if w == 3 else None, ls_([x + k for x in xs]), ls_(xs[1:])], names="i " + a if w in (1, 3) else "")
def algo(s, a): return [  # code, what it does, function for a check
    (f"{s} ← 0\n" + each("x", a, f"{s} ← {s} + x") + f"\nDISPLAY({s} / LENGTH({a}))", "the average of the numbers", lambda v: Fr(sum(v), len(v))),
    (f"{s} ← {a}[1]\n" + each("x", a, iff(f"x > {s}", f"{s} ← x")) + f"\nDISPLAY({s})", "the greatest number", max), (f"{s} ← {a}[1]\n" + each("x", a, iff(f"x < {s}", f"{s} ← x")) + f"\nDISPLAY({s})", "the smallest number", min),
    (f"{s} ← 0\n" + each("x", a, iff("x MOD 2 = 0", f"{s} ← {s} + 1")) + f"\nDISPLAY({s})", "how many numbers are even", lambda v: sum(x % 2 == 0 for x in v)), (f"{s} ← 0\n" + each("x", a, iff("x MOD 2 = 1", f"{s} ← {s} + x")) + f"\nDISPLAY({s})", "the sum of the odd numbers", lambda v: sum(x for x in v if x % 2)),
    (f"{s} ← 0\n" + each("x", a, iff("x > 10", f"{s} ← {s} + 1")) + f"\nDISPLAY({s})", "how many numbers are greater than 10", lambda v: sum(x > 10 for x in v)), (f"{s} ← 0\ni ← 1\n" + rep(f"LENGTH({a})", iff(f"{a}[i] = i", f"{s} ← {s} + 1"), "i ← i + 1") + f"\nDISPLAY({s})", "how many numbers are equal to their own index", lambda v: sum(x == i for i, x in enumerate(v, 1))),
    (f"{s} ← 0\ni ← 1\n" + until(f"i > LENGTH({a})", f"{s} ← {s} + {a}[i]", "i ← i + 2") + f"\nDISPLAY({s})", "the sum of the numbers with odd indices", lambda v: sum(v[::2])), (f"{s} ← 0\ni ← 2\n" + until(f"i > LENGTH({a})", iff(f"{a}[i] > {a}[i - 1]", f"{s} ← {s} + 1"), "i ← i + 1") + f"\nDISPLAY({s})", "how many numbers are greater than the number right before them", lambda v: sum(x < y for x, y in zip(v, v[1:]))),
    (f"{s} ← 1\n" + each("x", a, f"{s} ← {s} * x") + f"\nDISPLAY({s})", "the product of the numbers", math.prod), (f"{s} ← 0\n" + each("x", a, iff(f"x = {a}[1]", f"{s} ← {s} + 1")) + f"\nDISPLAY({s})", "how many times the first number appears in the list", lambda v: v.count(v[0])), (f"{s} ← 0\n" + each("x", a, f"{s} ← x") + f"\nDISPLAY({s})", "the last number", lambda v: v[-1]),
    (f"{s} ← {a}[1]\nbig ← {a}[1]\n" + each("x", a, iff(f"x < {s}", f"{s} ← x"), iff("x > big", "big ← x")) + f"\nDISPLAY(big - {s})", "the difference between the greatest and the smallest number", lambda v: max(v) - min(v))]
LISTS = [[4, 11, 7, 20, 5, 7], [12, 3, 3, 14, 5, 11], [1, 8, 15, 2, 30, 6, 7, 12], [9, 2, 9, 4]]
@tpl("cp34_what", 2)
def _(R):
    a, s = R.choice(LN), R.choice(["result", "answer", "r", "t", "v"]); A = algo(s, a); i = R.randrange(len(A)); c, d, f = A[i]
    for v in LISTS: assert out_(f"{a} ← {ls_(v)}\n{c}") in (show_(Fr(f(v))), None), (c, v)
    w = [x for j, x in enumerate(A) if j != i and any(x[2](v) != f(v) for v in LISTS)]; near5 = R.sample(w, 3)
    return mc(f"The list `{a}` holds several positive integers. Consider the following code segment.\n\n{J(c)}\n\nWhat does the code segment display?", up(d), [up(x[1]) for x in near5], f"Follow the code with a short list, for example `[4, 11, 9]`. It displays {out_(f'{a} ← [4, 11, 9]' + chr(10) + c)}, which is {d}.", key=f"cp34w{i}{a}{s}")
@tpl("cp34_miss", 2)
def _(R):
    a = R.choice(LN); w = R.randrange(6); s = R.choice(["count", "total", "result"]); k = R.choice([5, 10, 50])
    d, t, r, ws, f = [("the number of elements that are greater than " + str(k), f"{s} ← 0\n" + each("x", a, iff(f"x > {k}", "§")) + f"\nDISPLAY({s})", f"{s} ← {s} + 1", [f"{s} ← {s} + x", f"{s} ← 1", f"{s} ← x + 1", f"{s} ← {s} + {k}"], lambda v: sum(x > k for x in v)),
      ("the sum of all elements", f"{s} ← 0\n" + each("x", a, "§") + f"\nDISPLAY({s})", f"{s} ← {s} + x", [f"{s} ← {s} + 1", f"{s} ← x", f"{s} ← x + x", f"x ← {s} + x"], sum), ("the greatest element", f"{s} ← {a}[1]\n" + each("x", a, iff("§", f"{s} ← x")) + f"\nDISPLAY({s})", f"x > {s}", [f"x < {s}", f"{s} > x", f"x ≠ {s}", f"x > {a}[1]"], max),
      ("the smallest element", f"{s} ← §\n" + each("x", a, iff(f"x < {s}", f"{s} ← x")) + f"\nDISPLAY({s})", f"{a}[1]", ["0", "1", f"0 - {a}[1]", f"{a}[1] - {a}[1]"], min), ("all elements, each one once and in order", "i ← 1\n" + until("§", f"DISPLAY({a}[i])", "i ← i + 1"), f"i > LENGTH({a})", [f"i = LENGTH({a})", f"i ≥ LENGTH({a})", f"i < LENGTH({a})", f"{a}[i] = LENGTH({a})"], lambda v: " ".join(map(str, v))),
      ("every second element, beginning with the first one", "i ← 1\n" + until(f"i > LENGTH({a})", f"DISPLAY({a}[i])", "§"), "i ← i + 2", ["i ← i + 1", "i ← i * 2", "i ← 2", "i ← i + i"], lambda v: " ".join(map(str, v[::2])))][w]
    L3 = [[7, 60, 3, 12, 55], [20, 4, 9, 90, 11, 51, 6], [30, 70, 20, 40]]; runs = [{a: v} for v in L3]; kind = "condition" if "IF(§)" in t or "UNTIL(§)" in t else "expression" if w == 3 else "statement"; gap_ = f"<MISSING {kind.upper()}>"
    return pick(R, f"The list `{a}` holds positive numbers. This code segment should display {d}.\n\n{J(t.replace('§', gap_))}\n\nWhat can replace {gap_}?", r, ws, {0: "Each element that fits must increase the counter by 1.", 1: f"Each element is added to what `{s}` already holds.", 2: f"`{s}` must change only when a greater element is found.", 3: "The comparison must start from a real element of the list. A start value such as 0 is smaller than all elements and would never be replaced.", 4: "The loop must stop only after the last index was used, that is when `i` is greater than the length.", 5: "The index must grow by 2 in each pass."}[w], test=t, runs=runs, want=[str(f(v)) for v in L3], key=f"cp34m{w}{a}{s}{k if w == 0 else ''}")
@tpl("cp34_inf", 2)
def _(R):
    x = R.choice(["n", "x", "num", "k"]); d = R.choice([2, 3, 4, 5]); w = R.randrange(3); t = R.choice([0, 1, d, 20, 30])
    c = [until(f"{x} = {t}", f"{x} ← {x} - {d}"), until(f"{x} = {t + 20}", f"{x} ← {x} + {d}"), until(f"{x} = {t + 40}", f"{x} ← {x} * 2")][w]; goal = [t, t + 20, t + 40][w]; S = list(range(t + 1, t + 24)) if w == 0 else list(range(1, t + 19)) if w == 1 else list(range(1, t + 39)); ends = [s for s in S if not Run(c, **{x: s}).err]; never = [s for s in S if s not in ends]
    if R.random() < .5:
        if len(ends) < 3 or not never: return None
        v = R.choice(never[:12] if w < 2 else never); return mc(f"Consider the following code segment.\n\n{J(c)}\n\nFor which starting value of `{x}` does the loop **never** end?", o(v), [o(s) for s in R.sample(ends, 3)], f"The loop ends only if `{x}` becomes exactly {goal}. Starting from {v}, `{x}` passes by this value and never equals it.", key=f"cp34i{c}{v}n")
    if len(never) < 3 or not ends: return None
    v = R.choice(ends); return mc(f"Consider the following code segment.\n\n{J(c)}\n\nFor which starting value of `{x}` does the loop end?", o(v), [o(s) for s in R.sample(never, 3)], f"The loop ends only if `{x}` becomes exactly {goal}. Starting from {v}, this happens after {len(Run(c, **{x: v}).rows)} passes. The other values pass by {goal}.", key=f"cp34i{c}{v}e")
@tpl("cp34_digit", 3)
def _(R):
    n = R.randint(102, 9876); w = R.randrange(4); s = R.choice(["r", "result", "t"]); ds = [int(d) for d in str(n)][::-1]; nx = "n ← (n - n MOD 10) / 10"
    c = [f"n ← {n}\n{s} ← 0\n" + until("n = 0", f"{s} ← {s} + n MOD 10", nx), f"n ← {n}\n{s} ← 0\n" + until("n = 0", f"{s} ← {s} + 1", nx), f"n ← {n}\n{s} ← 0\n" + until("n = 0", f"{s} ← {s} * 10 + n MOD 10", nx), f"n ← {n}\n{s} ← 0\n" + until("n = 0", iff("n MOD 2 = 1", f"{s} ← {s} + 1"), nx)][w] + f"\nDISPLAY({s})"
    return shows(R, c, ["The digits are added one by one from the right.", "Each pass removes one digit, so the digits are counted.", "The digits are written in reverse order.", "A number is odd when its last digit is odd, so the odd digits are counted."][w], wrong=[sum(ds), len(ds), int("".join(map(str, ds))), sum(d % 2 for d in ds), sum(d % 2 == 0 for d in ds), n // 10, sum(ds[1:])], names=f"n {s}")
@tpl("cp34_nest", 3)
def _(R):
    a, b = R.randint(2, 6), R.randint(2, 6); k = R.randint(1, 4); w = R.randrange(4)
    c = ["count ← 0\n" + rep(a, rep(b, "count ← count + 1")) + "\nDISPLAY(count)", f"count ← 0\n" + rep(a, rep(b, "count ← count + 1"), f"count ← count + {k}") + "\nDISPLAY(count)", "count ← 0\ni ← 1\n" + rep(a, rep("i", "count ← count + 1"), "i ← i + 1") + "\nDISPLAY(count)", f"count ← 0\n" + rep(a, "x ← 0", rep(b, "x ← x + 1"), "count ← count + x") + "\nDISPLAY(count)"][w]; v = int(out_(c))
    return shows(R, c, [f"The inner loop runs {b} times in each of the {a} passes of the outer loop: ${a} \\cdot {b} = {v}$.", f"Each pass of the outer loop adds {b} and then {k}: ${a} \\cdot ({b} + {k}) = {v}$.", f"The inner loop runs `i` times: ${' + '.join(str(i) for i in range(1, a + 1))} = {v}$.", f"In each pass `x` counts from 0 to {b} again: ${a} \\cdot {b} = {v}$."][w], wrong=[a + b, a * b, a * b + k, a * a, a * (b + k), b, a * (a - 1) // 2, a + b + k], key=c)
@tpl("cp34_fix", 3)
def _(R):
    a = R.choice(LN); w = R.randrange(4); L3 = [[7, 60, 3, 12, 55], [20, 4, 9, 90], [30, 70, 20]]
    d, t, bad_, good, ws, f, e = [("the sum of all elements", f"sum ← 0\ni ← 1\n" + until("§", f"sum ← sum + {a}[i]", "i ← i + 1") + "\nDISPLAY(sum)", f"i = LENGTH({a})", f"i > LENGTH({a})", [f"i < LENGTH({a})", f"i = LENGTH({a}) - 1", f"i ≥ LENGTH({a})", "i = 1"], sum, "With the first condition the loop stops before the last element is added."),
      ("the average of the elements", f"sum ← 0\n" + each("x", a, "sum ← sum + x") + "\nDISPLAY(§)", "sum / 10", f"sum / LENGTH({a})", ["sum / x", f"sum / {a}[1]", f"LENGTH({a}) / sum", f"sum MOD LENGTH({a})"], lambda v: show_(Fr(sum(v), len(v))), "The sum must be divided by the real number of elements, whatever it is."),
      ("the number of even elements", "count ← 0\n" + each("x", a, iff("§", "count ← count + 1")) + "\nDISPLAY(count)", "x / 2 = 0", "x MOD 2 = 0", ["x MOD 2 = 1", "x / 2 = 1", "x = 2", "2 MOD x = 0"], lambda v: sum(x % 2 == 0 for x in v), "An even number has the remainder 0 after division by 2."),
      ("the greatest element", f"max ← {a}[1]\n" + each("x", a, iff("x > max", "§")) + "\nDISPLAY(max)", "x ← max", "max ← x", [f"max ← {a}[1]", "max ← max + 1", "max ← max + x", "x ← x + 1"], max, "The value of the element must be stored in `max`, and not the other way round.")][w]
    if w == 1: L3 = [[7, 60, 3, 10, 55], [20, 4, 9, 91], [30, 70, 20]]
    runs = [{a: v} for v in L3]; assert [out_(t.replace("§", bad_), **r) for r in runs] != [str(f(v)) for v in L3]
    return pick(R, f"The list `{a}` holds positive integers. This code segment should display {d}, but it does not work correctly.\n\n{J(t.replace('§', bad_))}\n\nWhat must replace `{bad_}` so that it works for every such list?", good, ws, e, test=t, runs=runs, want=[str(f(v)) for v in L3], key=f"cp34f{w}{a}")
@tpl("cp34_same_two", 3)
def _(R):
    k, n = R.randint(2, 5), R.randint(3, 6); w = R.randrange(2); i = R.choice(["i", "k", "n", "x"])
    if w == 0: want = " ".join(str(k * j) for j in range(1, n + 1)); g = [f"{i} ← {k}\n" + rep(n, f"DISPLAY({i})", f"{i} ← {i} + {k}"), f"{i} ← 1\n" + until(f"{i} > {n}", f"DISPLAY({i} * {k})", f"{i} ← {i} + 1"), f"{i} ← 0\n" + rep(n, f"{i} ← {i} + {k}", f"DISPLAY({i})")]; b = [f"{i} ← 0\n" + rep(n, f"DISPLAY({i})", f"{i} ← {i} + {k}"), f"{i} ← 1\n" + until(f"{i} = {n}", f"DISPLAY({i} * {k})", f"{i} ← {i} + 1"), f"{i} ← {k}\n" + rep(n, f"DISPLAY({i})", f"{i} ← {i} * {k}"), f"{i} ← {k}\n" + rep(k, f"DISPLAY({i})", f"{i} ← {i} + {n}")]
    else: want = " ".join(str(j) for j in range(n, 0, -1)); g = [f"{i} ← {n}\n" + rep(n, f"DISPLAY({i})", f"{i} ← {i} - 1"), f"{i} ← {n}\n" + until(f"{i} = 0", f"DISPLAY({i})", f"{i} ← {i} - 1"), f"{i} ← 0\n" + until(f"{i} = {n}", f"DISPLAY({n} - {i})", f"{i} ← {i} + 1")]; b = [f"{i} ← {n}\n" + until(f"{i} = 1", f"DISPLAY({i})", f"{i} ← {i} - 1"), f"{i} ← {n}\n" + rep(n, f"{i} ← {i} - 1", f"DISPLAY({i})"), f"{i} ← 1\n" + until(f"{i} > {n}", f"DISPLAY({i})", f"{i} ← {i} + 1"), f"{i} ← {n + 1}\n" + rep(n, f"DISPLAY({i})", f"{i} ← {i} - 1")]
    b = [x for x in b if out_(x) != want]; assert all(out_(x) == want for x in g), g
    return pair(R, f"Which two code segments display `{want}`?", g, b, "Follow the first and the last pass of each loop. A change before `DISPLAY` shifts all the numbers, and the condition decides how many of them appear.")
deck1("cp34_deck", 1, """
What is iteration in an algorithm? | A part of the algorithm is repeated | A condition chooses one of two ways ;; The steps run one after another exactly once ;; A procedure is given a name | The repetition goes on a given number of times or until a condition is met.
When does `REPEAT UNTIL(condition)` stop? | When the condition becomes true | When the condition becomes false ;; After exactly ten passes ;; When the last variable is changed | The loop repeats **until** the condition is true.
The condition of `REPEAT UNTIL` is true at the very beginning. How many times does the body run? | Zero times | Once ;; Twice ;; It never stops | The condition is checked before the first pass.
What is an infinite loop? | A loop whose stopping condition never becomes true | A loop that runs more than a thousand times ;; A loop without a body ;; A loop inside another loop | The usual reason is that the variables in the condition do not change as needed.
Which statement is best for doing something with every element of a list? | `FOR EACH item IN aList` | `IF(aList = item)` ;; `RETURN(aList)` ;; `APPEND(aList, item)` | The variable `item` takes the value of each element in turn.
A program must read numbers until the user types 0. Which kind of loop fits? | `REPEAT UNTIL`, because the number of passes is not known in advance | `REPEAT 10 TIMES`, because users type ten numbers ;; `FOR EACH`, because there is a list of users ;; No loop is needed | The loop depends on a condition and not on a fixed number.
What does a full traversal of a list mean? | Every element of the list is accessed | The list is sorted ;; Only the first half of the list is used ;; The list is copied twice | A partial traversal uses only some of the elements.
A loop should find the smallest number in a list, and its variable starts with 0. All numbers in the list are positive. What does the loop give? | 0, because no element is smaller than it | The smallest number of the list ;; The greatest number of the list ;; An error at once | The variable should start with the first element of the list.
What happens if the line `i ← i + 1` is removed from a loop `REPEAT UNTIL(i > 10)` with the starting value 1? | The loop never ends | The loop runs 10 times ;; The loop runs once ;; The body never runs | The value of `i` stays 1, so the condition never becomes true.
In `REPEAT n TIMES`, the variable `n` holds 0. What happens? | The body does not run at all | The body runs once ;; The loop never ends ;; The value of `n` becomes 1 | Zero repetitions mean that the body is skipped.
Two different algorithms give the same result for every input. What is true about them? | They solve the same problem, but they can differ in speed and clarity | They must have the same number of lines ;; One of them must be wrong ;; They must use the same kind of loop | There are usually many algorithms for one problem.
A program has a loop inside another loop. The outer one runs 10 times and the inner one runs 20 times in each pass. How many times does the body of the inner loop run? | 200 | 30 ;; 20 ;; 400 | The numbers are multiplied: 10 times 20.
Which three things are enough to express any algorithm? | Sequencing, selection, and iteration | Lists, strings, and numbers ;; Input, output, and display ;; Procedures, lists, and libraries | Steps in order, choices, and repetition are the building blocks.
A loop removes elements from a list and increases the index in every pass, also after a removal. What can go wrong? | Some elements are skipped, because the list shifts to the left | The list becomes longer ;; The index becomes negative ;; Nothing can go wrong | After a removal the next element has the same index as the removed one.
What is the best way to check what a loop does? | Write down the values of the variables after each pass | Count the lines of the program ;; Read only the last line ;; Change all names of variables | This is called tracing, and it shows mistakes in the first and the last pass.
Why are existing algorithms often used as parts of new ones? | They are already tested, and they save time | New algorithms are forbidden ;; They always make a program shorter than ten lines ;; They need no input | For example, finding a maximum or an average is a common building block.
""")
both("cp34", 1, 2, "loops and lists", """
+ `REPEAT UNTIL` checks its condition before each pass
+ The body of a `REPEAT UNTIL` loop may run zero times
+ A loop can contain a conditional statement
+ A loop can contain another loop
+ `FOR EACH` takes the elements of a list one after another, from the first to the last
+ A loop whose condition never becomes true runs forever
+ `REPEAT n TIMES` runs its body exactly `n` times if `n` is a positive integer
+ To find the sum of a list, a variable is set to 0 before the loop
+ To find the product of a list, a variable is set to 1 before the loop
+ Some algorithms look only at a part of a list
+ An algorithm can be written in a natural language, in a diagram, or in a programming language
- `REPEAT UNTIL` repeats its body while the condition is true
- The body of a loop must run at least once
- A variable that is changed in a loop returns to its old value after the loop
- To find the sum of a list, the variable must be set to 0 inside the loop
- `FOR EACH` begins with the last element of a list
- A loop can be used only with lists
- An infinite loop stops after 1,000 passes
- Every loop can be replaced with one `IF` statement
- The order of the statements inside a loop never matters
- `REPEAT 5 TIMES` runs its body 6 times, because it also checks the end
- Only one algorithm exists for each problem
""")

# ================= 3.5 procedures =================
@tpl("cp35_call", 1)
def _(R):
    f, (a, b) = R.choice(["calc", "mix", "combine", "compute"]), R.choice(V2); k = R.randint(2, 5); x, y, z = R.randint(1, 9), R.randint(1, 9), R.randint(1, 9); w = R.randrange(3); e = [f"{a} * {k} + {b}", f"{a} + {b} * {k}", f"({a} + {b}) * {k}"][w]; call = R.choice([f"{f}({x}, {y})", f"{f}({x}, {f}({y}, {z}))", f"{f}({f}({x}, {y}), {z})", f"{f}({x}, {y}) + {f}({y}, {x})"])
    c = proc(f"{f}({a}, {b})", f"RETURN({e})") + f"\n\nDISPLAY({call})"; g = {0: lambda p, q: p * k + q, 1: lambda p, q: p + q * k, 2: lambda p, q: (p + q) * k}[w]; s = lambda p, q: g(q, p)
    ws = [eval(call, {f: s}), g(x, y), g(y, z), g(x, y) + z, x + y * z, eval(call, {f: lambda p, q: p + q}) * k]
    return shows(R, c, f"The first argument goes to `{a}` and the second one to `{b}`. " + (f"The inner call is evaluated first." if call.count(f) == 2 and "+ " + f not in call else ""), wrong=ws)
@tpl("cp35_cond", 2)
def _(R):
    a, b = R.choice(V2); x, y = R.sample(range(2, 20), 2); lo, hi = sorted(R.sample(range(3, 18), 2)); w = R.randrange(4)
    p, call = [(proc(f"limit({a})", iff(f"{a} > {hi}", f"RETURN({hi})"), iff(f"{a} < {lo}", f"RETURN({lo})"), f"RETURN({a})"), f"limit({x}) + limit({y})"), (proc(f"change({a}, {b})", iff(f"{a} > {b}", f"RETURN({a} - {b})", f"RETURN({a} + {b})")), f"change({x}, {y})"), (proc(f"choose({a}, {b})", iff(f"{a} MOD 2 = 0", f"RETURN({b})", f"RETURN({a})")), f"choose({x}, {y}) * 2"), (proc(f"better({a}, {b})", iff(f"{a} > {b}", f"RETURN({a})"), f"RETURN({b})"), f"better(better({x}, {y}), {lo})")][w]
    return shows(R, p + f"\n\nDISPLAY({call})", "`RETURN` ends the procedure at once, so the statements after it do not run." if w in (0, 3) else "Only one of the two blocks runs, and its value is returned.", wrong=[x + y, abs(x - y), x, y, lo + hi, hi, lo, 2 * x, 2 * y, min(x, y)])
@tpl("cp35_early", 3)
def _(R):
    a = R.choice(LN); xs = some(R, R.randint(4, 5)); t = R.choice(xs); w = R.randrange(3); k = sorted(xs)[1]
    p, call = [(proc(f"search({a}, target)", "i ← 1", each("x", a, iff("x = target", "RETURN(i)"), "i ← i + 1"), "RETURN(0)"), f"search({ls_(xs)}, {R.choice([t, t, 50])})"), (proc(f"first({a}, k)", each("x", a, iff("x > k", "RETURN(x)")), "RETURN(0)"), f"first({ls_(xs)}, {k})"), (proc(f"add({a})", "sum ← 0", each("x", a, "sum ← sum + x", "RETURN(sum)")), f"add({ls_(xs)})")][w]; r = out_(p + f"\nDISPLAY({call})")
    return shows(R, p + f"\n\nDISPLAY({call})", ["The procedure returns the index of the first element that is equal to `target`. If there is no such element, the loop ends and 0 is returned.", "The first element that is greater than `k` is returned at once, and the loop does not go on.", "`RETURN` stands **inside** the loop, so the procedure ends in the first pass. It returns only the first element and not the sum."][w], wrong=[t, sum(xs), len(xs), xs[0], xs[-1], max(xs), 0, 1, xs.index(t) + 1, int(r) + 1])
@tpl("cp35_what", 2)
def _(R):
    P = [(("x", "y"), iff("x > y", "RETURN(x)", "RETURN(y)"), "the greater of the two numbers", lambda x, y: max(x, y)), (("x", "y"), iff("x > y", "RETURN(x - y)", "RETURN(y - x)"), "the distance between the two numbers on a number line", lambda x, y: abs(x - y)), (("x", "y"), "RETURN((x + y) / 2)", "the average of the two numbers", lambda x, y: Fr(x + y, 2)), (("x", "y"), iff("x < y", "RETURN(x)", "RETURN(y)"), "the smaller of the two numbers", lambda x, y: min(x, y)),
         (("x", "y"), "r ← 0\n" + rep("y", "r ← r + x") + "\nRETURN(r)", "the product of the two numbers", lambda x, y: x * y), (("x", "y"), "r ← 1\n" + rep("y", "r ← r * x") + "\nRETURN(r)", "the first number raised to the power of the second one", lambda x, y: x ** y), (("x", "y"), until("x < y", "x ← x - y") + "\nRETURN(x)", "the remainder after the first number is divided by the second one", lambda x, y: x % y), (("x", "y"), "r ← 0\n" + until("x < y", "x ← x - y", "r ← r + 1") + "\nRETURN(r)", "how many times the second number fits fully into the first one", lambda x, y: x // y),
         (("x", "y"), until("x MOD y = 0", "x ← x + 1") + "\nRETURN(x)", "the smallest multiple of the second number that is not less than the first one", lambda x, y: -(-x // y) * y)]
    i = R.randrange(len(P)); (a, b), body, d, f = P[i]; n = R.choice(["mystery", "find", "process", "work"]); u, v = R.choice(V2); body = re.sub(r"\bx\b", "§1", body); body = re.sub(r"\by\b", "§2", body).replace("§1", u).replace("§2", v); c = proc(f"{n}({u}, {v})", body); T_ = [(7, 3), (2, 5), (4, 4), (12, 5)]
    for s, t in T_: assert out_(f"{c}\nDISPLAY({n}({s}, {t}))") == show_(Fr(f(s, t))), (c, s, t)
    w = [q[2] for j, q in enumerate(P) if j != i]; return mc(f"The parameters of this procedure are positive integers.\n\n{J(c)}\n\nWhat does the procedure return?", up(d), [up(x) for x in R.sample(w, 3)], f"Try small numbers: `{n}(7, 3)` returns {show_(Fr(f(7, 3)))}, and `{n}(2, 5)` returns {show_(Fr(f(2, 5)))}.", key=f"cp35w{i}{n}{u}")
@tpl("cp35_use", 2)
def _(R):
    Q = [("The procedure `max2(a, b)` returns the greater of two numbers.", proc("max2(a, b)", iff("a > b", "RETURN(a)", "RETURN(b)")), "the greatest of the three variables `x`, `y`, and `z`", "max2(max2(x, y), z)", ["max2(x, y) + z", "max2(x, y, z)", "max2(x + y, z)", "max2(max2(x, x), y)"], lambda x, y, z: max(x, y, z)), ("The procedure `square(n)` returns `n * n`.", proc("square(n)", "RETURN(n * n)"), "the fourth power of `x`, that is `x * x * x * x`", "square(square(x))", ["square(x) + square(x)", "square(x * 2)", "2 * square(x)", "square(4 * x)"], lambda x, y, z: x ** 4),
         ("The procedure `half(n)` returns `n / 2`.", proc("half(n)", "RETURN(n / 2)"), "the average of `x` and `y`", "half(x + y)", ["half(x) + y", "half(x * y)", "x + half(y)", "half(half(x + y))"], lambda x, y, z: Fr(x + y, 2)), ("The procedure `dist(a, b)` returns the distance between two numbers on a number line.", proc("dist(a, b)", iff("a > b", "RETURN(a - b)", "RETURN(b - a)")), "the length of the way from `x` to `y` and then from `y` to `z`", "dist(x, y) + dist(y, z)", ["dist(x, z)", "dist(x + y, z)", "dist(dist(x, y), z)", "dist(x, y) - dist(y, z)"], lambda x, y, z: abs(x - y) + abs(y - z)),
         ("The procedure `area(w, h)` returns the area of a rectangle.", proc("area(w, h)", "RETURN(w * h)"), "the area of a frame: a rectangle with sides `x` and `y` without the square hole with the side `z`", "area(x, y) - area(z, z)", ["area(x - z, y - z)", "area(x, y) - z", "area(x, y) + area(z, z)", "area(x, y - z)"], lambda x, y, z: x * y - z * z), ("The procedure `isEven(n)` returns true if `n` is even.", proc("isEven(n)", "RETURN(n MOD 2 = 0)"), "true only if `x` is even and `y` is odd", "isEven(x) AND (NOT isEven(y))", ["isEven(x + y)", "isEven(x) OR (NOT isEven(y))", "NOT isEven(x * y)", "isEven(x) AND isEven(y)"], lambda x, y, z: x % 2 == 0 and y % 2 == 1)]
    i = R.randrange(len(Q)); s, d, what, r, w, f = Q[i]; runs = [dict(x=a, y=b, z=c) for a, b, c in ((3, 8, 5), (10, 7, 2), (6, 9, 12), (5, 7, 1))]; w = [x for x in w if x.count(",") < 2 or "max2(max2" in x or i not in (0,)]
    return pick(R, f"{s} Which expression gives {what}?", r, w, "An expression may use the result of one call as a part of another call. Check the choices with small numbers.", test=f"{d}\nDISPLAY(§)", runs=runs, want=[show_(f(**k)) for k in runs], key=f"cp35u{i}{R.randrange(3)}")
API = [("drawLine(x1, y1, x2, y2)", "draws a line from the point (x1, y1) to the point (x2, y2)", "draw a line from the point (2, 5) to the point (8, 1)", "drawLine(2, 5, 8, 1)", ["drawLine(2, 8, 5, 1)", "drawLine(5, 2, 1, 8)", "drawLine((2, 5), 8, 1, 0)", "drawLine(2, 5)"]), ("drawCircle(x, y, radius)", "draws a circle with the center (x, y)", "draw a circle with the center (4, 7) and the diameter 6", "drawCircle(4, 7, 3)", ["drawCircle(4, 7, 6)", "drawCircle(3, 4, 7)", "drawCircle(7, 4, 3)", "drawCircle(6, 4, 7)"]),
 ("replaceAll(text, old, new)", "returns `text` in which each `old` is replaced with `new`", "get the value of `s` with every “a” changed into “o”", 'replaceAll(s, "a", "o")', ['replaceAll(s, "o", "a")', 'replaceAll("a", "o", s)', 'replaceAll("a", s, "o")', 'replaceAll(s, "a")']), ("round(number, digits)", "returns `number` rounded to `digits` digits after the point", "round the value of `price` to 2 digits after the point", "round(price, 2)", ["round(2, price)", "round(price)", "round(price, 0.2)", "round(price * 2)"]),
 ("playTone(frequency, seconds)", "plays a tone of the given frequency in hertz for the given time", "play a tone of 440 hertz for half a second", "playTone(440, 0.5)", ["playTone(0.5, 440)", "playTone(440, 30)", "playTone(440)", "playTone(440, 2)"]), ("countIn(aList, value)", "returns how many times `value` appears in `aList`", "find how many times 5 appears in the list `marks`", "countIn(marks, 5)", ["countIn(5, marks)", "countIn(marks[5], 5)", "countIn(marks)", "countIn(5, 5)"]),
 ("sendMail(address, subject, text)", "sends a message to `address`", "send the message “See you” with the subject “Trip” to the address in `a`", 'sendMail(a, "Trip", "See you")', ['sendMail("Trip", "See you", a)', 'sendMail(a, "See you", "Trip")', 'sendMail("See you", "Trip", a)', 'sendMail(a, "Trip")']), ("distance(x1, y1, x2, y2)", "returns the distance between the points (x1, y1) and (x2, y2)", "find the distance from the point (1, 2) to the point (4, 6)", "distance(1, 2, 4, 6)", ["distance(1, 4, 2, 6)", "distance(2, 1, 4, 6)", "distance(1, 2) - distance(4, 6)", "distance(4, 2, 1, 6, 0)"]),
 ("setColor(red, green, blue)", "sets the color of the pen; each part is from 0 to 255", "set the color to pure green", "setColor(0, 255, 0)", ["setColor(255, 0, 0)", "setColor(0, 0, 255)", "setColor(255, 255, 255)", "setColor(0, 1, 0)"]), ("slice(aList, first, last)", "returns the elements of `aList` with indices from `first` to `last`, both included", "get the first three elements of `names`", "slice(names, 1, 3)", ["slice(names, 0, 3)", "slice(names, 3, 1)", "slice(1, 3, names)", "slice(names, 1, 4)"])]
@tpl("cp35_api", 1)
def _(R):
    i = R.randrange(len(API)); h, d, t, r, w = API[i]; w = R.sample(w, 3); return mc(f"The documentation of a library describes this procedure.\n\n`{h}`: {d}.\n\nWhich call should be used to {t}?", o(r), [o(x) for x in w], "The arguments must come in the same order as the parameters in the documentation, and their number must be the same.", key=f"cp35a{i}{sorted(w)}")
@tpl("cp35_bot", 2)
@again
def _(R):
    m, at = grid(R, 5, R.randint(2, 6)); t = R.choice(["ROTATE_LEFT()", "ROTATE_RIGHT()"]); n = R.choice(["go", "walk", "step", "moveAndTurn"]); x, y = R.sample([1, 2, 3, 4], 2); d = proc(f"{n}(k)", rep("k", "MOVE_FORWARD()"), t); c = f"{d}\n\n{n}({x})\n{n}({y})"; v = go(c, m, at)
    if not v: return None
    z = [go(f"{d}\n{n}({a})\n{n}({b})", m, at) for a, b in ((y, x), (x, x), (y, y))] + [go(flip(c), m, at), go(c.replace("\n  " + t, ""), m, at), (v[0], v[1], TURN[(TURN.index(v[2]) + 1) % 4]), (v[0], v[1], TURN[(TURN.index(v[2]) + 3) % 4]), (v[0], v[1], TURN[(TURN.index(v[2]) + 2) % 4])]
    z = [p for p in dict.fromkeys(z) if p and p != v]; return mc(f"{GW}\n\n{J(c)}\n\nThe rows are numbered from the top, and the columns from the left. Where is the robot after the program runs?", place(v), [place(p) for p in z[:3]], f"Each call moves the robot `k` squares forward and then turns it. First `k` is {x}, and then it is {y}.", g=fig(m, at), key=c + repr((m, at))) if len(z) > 2 else None
@tpl("cp35_disp", 2)
def _(R):
    a = R.choice(["x", "n", "num"]); f = R.choice(["twice", "grow", "next", "shift"]); k, v = R.randint(2, 6), R.randint(3, 15); op_ = {"twice": "* 2", "grow": f"* {k}", "next": "+ 1", "shift": f"+ {k}"}[f]; w = R.randrange(3)
    c = [proc(f"{f}({a})", f"{a} ← {a} {op_}", f"RETURN({a})") + f"\n\nresult ← {f}({v})\nDISPLAY(result)\nDISPLAY({f}(result))", proc(f"{f}({a})", f"DISPLAY({a})", f"RETURN({a} {op_})") + f"\n\nresult ← {f}({v})\nDISPLAY(result)", proc(f"{f}({a})", f"RETURN({a} {op_})", f"DISPLAY({a})") + f"\n\nDISPLAY({f}({v}))\nDISPLAY({v})"][w]
    g = lambda q: q * 2 if f == "twice" else q * k if f == "grow" else q + 1 if f == "next" else q + k; p = g(v)
    return shows(R, c, ["The first call stores its result, and the second call starts from this stored value.", "The call displays its argument first. Then the returned value is stored and displayed.", "`RETURN` ends the procedure, so the `DISPLAY` after it never runs."][w], wrong=[f"{p} {p}", f"{p} {v}", f"{v} {p}", f"{v} {v}", f"{v} {p} {v}", str(p), f"{p} {g(p)}", f"{v} {p} {p}"])
@tpl("cp35_body", 2)
def _(R):
    B = [("isBetween(x, low, high)", "true if `x` is from `low` to `high`, both included, and false otherwise", "RETURN(x ≥ low AND x ≤ high)", ["RETURN(x ≥ low OR x ≤ high)", "RETURN(x > low AND x < high)", "RETURN(low ≤ high)", "RETURN(NOT (x ≥ low AND x ≤ high))"], [(5, 2, 9), (2, 2, 9), (9, 2, 9), (1, 2, 9), (12, 2, 9)], lambda x, l, h: l <= x <= h), ("price(n, cost)", "the price of `n` items that cost `cost` each, with 10 percent off if `n` is greater than 5", iff("n > 5", "RETURN(n * cost * 0.9)", "RETURN(n * cost)"), [iff("n > 5", "RETURN(n * cost)", "RETURN(n * cost * 0.9)"), "RETURN(n * cost * 0.9)", iff("n > 5", "RETURN(n * cost * 0.1)", "RETURN(n * cost)"), iff("cost > 5", "RETURN(n * cost * 0.9)", "RETURN(n * cost)")], [(3, 10, None), (10, 4, None), (5, 2, None)], lambda n, c, _: Fr(n * c * (9 if n > 5 else 10), 10)),
         ("contains(aList, value)", "true if `value` is in `aList`, and false otherwise", each("x", "aList", iff("x = value", "RETURN(true)")) + "\nRETURN(false)", [each("x", "aList", iff("x = value", "RETURN(true)", "RETURN(false)")), each("x", "aList", iff("x ≠ value", "RETURN(false)")) + "\nRETURN(true)", each("x", "aList", "RETURN(x = value)"), each("x", "aList", iff("x = value", "RETURN(false)")) + "\nRETURN(true)"], [([4, 7, 2], 7, None), ([4, 7, 2], 9, None), ([4, 7, 2], 4, None), ([5, 1], 1, None)], lambda a, v, _: v in a)]
    i = R.randrange(len(B)); h, d, r, w, T_, f = B[i]; n = h.split("(")[0]; arg = lambda a: ls_(a) if isinstance(a, list) else str(a); runs = [{}]; test = proc(h, "¶") + "\n" + "\n".join(f"DISPLAY({n}({', '.join(arg(a) for a in t if a is not None)}))" for t in T_)
    body = lambda b: test.replace("  ¶", "\n".join("  " + l for l in b.split("\n"))); want = " ".join(show_(f(*t)) for t in T_); assert out_(body(r)) == want, (r, out_(body(r)), want)
    w = [x for x in w if out_(body(x)) != want]; return mc(f"The procedure `{h}` should return {d}. Which body does this?", o(r), [o(x) for x in R.sample(w, 3)], ["Both ends must count, and both conditions must be true.", "The discount belongs to the case when `n` is greater than 5, and 90 percent of the price is left.", "True can be returned as soon as the value is found. False can be returned only after **all** elements were checked."][i], key=f"cp35b{i}") if len(w) > 2 else None
deck1("cp35_deck", 1, """
What is a parameter of a procedure? | A variable of the procedure that gets its value from a call | The value that a procedure returns ;; The name of a procedure ;; A mistake in a procedure | In the call the values are called arguments.
What are the values `3` and `8` in the call `add(3, 8)`? | Arguments | Parameters ;; Procedures ;; Return values | Arguments give values to the parameters.
What does `RETURN(x)` do in a procedure? | It ends the procedure and gives the value of `x` back to the place of the call | It displays `x` on the screen ;; It starts the procedure from the beginning ;; It stores `x` in a file | The place of the call can then use the value in an expression.
What is the difference between `DISPLAY` and `RETURN`? | `DISPLAY` shows a value to the user, and `RETURN` gives a value to the program | There is no difference ;; `RETURN` shows a value, and `DISPLAY` stores it ;; `DISPLAY` ends a procedure, and `RETURN` does not | A returned value can be stored in a variable or used in an expression.
What is procedural abstraction? | A procedure is used by its name, without knowing how it works inside | All procedures of a program are deleted ;; A procedure is copied into every program ;; The names of variables are shortened | It is enough to know what the procedure does and which arguments it needs.
The same ten lines appear in five places of a program. What is the best improvement? | Put them into a procedure and call it five times | Add comments to all five places ;; Change the order of the lines in each place ;; Put each line into its own file | A later correction must then be made in one place only.
What is modularity? | A program is divided into separate parts, each with its own task | A program is written in one long procedure ;; A program uses only `MOD` ;; A program works only on one computer | Smaller parts are easier to write, test, and use again.
What is a software library? | A collection of procedures that can be used in new programs | A list of all programmers in a company ;; A place where old computers are kept ;; A program that finds books | Ready and tested procedures save time.
What is an API? | A description of how the procedures of a library can be called and what they do | A computer that stores web pages ;; A kind of an error in a program ;; A language for robots | The letters stand for “application program interface”.
Why is the documentation of a library important? | It tells how the procedures behave and which arguments they need | It makes the procedures faster ;; It hides the mistakes of the library ;; A program cannot run without it | Programmers can use a procedure without reading its code.
A programmer improves the inside of the procedure `sortNames`, but its name, parameters, and result stay the same. What happens with the programs that call it? | They work without changes | All of them must be written again ;; They stop with an error ;; They call the old version forever | This is an advantage of abstraction: only the behavior matters to the caller.
Why does a procedure `drawSquare(size)` have a parameter? | One procedure can draw squares of any size | The procedure would not have a name without it ;; The square is drawn faster ;; Each size needs its own procedure | Parameters make a procedure more general.
What happens with the statements that stand after a `RETURN` that has just run? | They do not run | They run once more ;; They run before the `RETURN` ;; They run only if the value is a number | The control goes back to the place of the call.
A procedure is called with its arguments in the wrong order. What is the most likely result? | The result is wrong, although there may be no error message | The computer corrects the order ;; The arguments are ignored ;; The procedure is deleted | Values are given to the parameters by their position.
Which is a good reason to use a procedure from a well-known library? | It has been tested by many people | It never needs arguments ;; It is always shorter than one line ;; It may be used only once | Well-tested parts make mistakes less likely.
A procedure has no parameters. Can it be useful? | Yes, if it always does the same task, such as turning a robot around | No, every procedure needs a parameter ;; No, it cannot be called ;; Yes, but only inside a loop | For example, `turnAround()` can call `ROTATE_LEFT()` twice.
""")
terms1("cp35_term", 1, """
parameter = a variable in the heading of a procedure that receives a value in each call
argument = a value that is given to a procedure in a call
return value = the result that a procedure gives back to the place of the call
library = a collection of ready procedures for use in new programs
API = the description of how to use the procedures of a library
modularity = the division of a program into separate parts with their own tasks
procedural abstraction = the use of a procedure by its name without the details of its code
traversal = the access to the elements of a list one after another
""")
both("cp35", 1, 2, "procedures", """
+ A procedure can be called many times with different arguments
+ The result of one call can be an argument of another call
+ A procedure can call another procedure
+ `RETURN` ends the work of the procedure
+ A procedure can return a Boolean value
+ Parameters make a procedure useful for many different inputs
+ To use a procedure, a programmer needs to know what it does and not how it does it
+ A procedure makes it possible to use the same code again without copying it
+ The documentation of a library tells how its procedures behave
+ Different names of a parameter do not change what a procedure does
+ Dividing a program into procedures can make it easier to read
- A procedure can be called only once in a program
- The name of an argument must be the same as the name of the parameter
- A procedure must always have at least one parameter
- `RETURN` and `DISPLAY` have the same effect
- The code of a procedure runs as soon as it is defined, even without a call
- The order of arguments does not matter
- A procedure can work only with numbers
- Programs with procedures always run faster than programs without them
- A procedure cannot contain a loop
- A programmer must read the whole code of a library before using it
- The statements after `RETURN` run when the program has time
""")

# ================= 3.6 random values and simulations =================
def vals(e):
    """All values that an expression with RANDOM can take, with their counts: every combination of random numbers is tried."""
    rg = [(int(a), int(b)) for a, b in re.findall(r"RANDOM\((\d+), (\d+)\)", e)]; res = {}
    for c in itertools.product(*[range(a, b + 1) for a, b in rg]): it = iter(c); v = val_(e, rnd=lambda a, b: next(it)); res[v] = res.get(v, 0) + 1
    return res
@tpl("cp36_rng", 1)
def _(R):
    a = R.randint(1, 9); b = a + R.randint(3, 9); k, c = R.randint(2, 5), R.randint(1, 9); e = R.choice([f"RANDOM({a}, {b})", f"RANDOM({a}, {b}) + {c}", f"{k} * RANDOM({a}, {b})", f"{k} * RANDOM({a}, {b}) + {c}", f"RANDOM({a}, {b}) * {k} - {min(c, a)}"]); V = sorted(map(int, vals(e))); out = [x for x in range(max(0, V[0] - 4), V[-1] + 6) if x not in V]
    why = f"`RANDOM({a}, {b})` gives an integer from {a} to {b}, both ends included. So the possible values of the expression are " + (", ".join(map(str, V)) if len(V) < 9 else ", ".join(map(str, V[:3])) + f", …, {V[-1]}") + "."
    if R.random() < .5 and len(out) > 0: return mc(f"Which value can **not** be displayed by this statement?\n\n{J(f'DISPLAY({e})')}", o(R.choice(out)), [o(x) for x in R.sample(V, 3)], why, key=e + "n")
    return mc(f"Which value can be displayed by this statement?\n\n{J(f'DISPLAY({e})')}", o(R.choice([V[0], V[-1], R.choice(V)])), [o(x) for x in R.sample(out, 3)], why, key=e + "y") if len(out) > 2 else None
@tpl("cp36_make", 2)
def _(R):
    a, n, k, c = R.randint(1, 5), R.randint(4, 8), R.choice([2, 3, 5, 10]), R.randint(1, 4); w = R.randrange(3); b = a + n
    what, r, ws = [(f"a random multiple of {k} from {a * k} to {b * k}", f"{k} * RANDOM({a}, {b})", [f"RANDOM({a * k}, {b * k})", f"RANDOM({a}, {b}) + {k}", f"RANDOM({a}, {b * k})", f"{k} * RANDOM({a * k}, {b * k})"]), (f"a random odd number from {2 * a + 1} to {2 * b + 1}", f"2 * RANDOM({a}, {b}) + 1", [f"RANDOM({2 * a + 1}, {2 * b + 1})", f"2 * RANDOM({a}, {b})", f"2 * (RANDOM({a}, {b}) + 1)", f"RANDOM({a}, {b}) + 1"]), (f"a random integer from {a + c * 10} to {b + c * 10}", f"RANDOM({a}, {b}) + {c * 10}", [f"RANDOM({a}, {b + c * 10})", f"RANDOM({a}, {b}) * {c * 10}", f"{c * 10} * RANDOM({a}, {b}) + 1", f"RANDOM({a + c}, {b + c}) * 10"])][w]
    G = set(vals(r)); ws = [x for x in ws if set(vals(x)) != G]; V = sorted(map(int, G)); assert V[0] == [a * k, 2 * a + 1, a + c * 10][w] and V[-1] == [b * k, 2 * b + 1, b + c * 10][w]
    return mc(f"Which expression gives {what}, with every such number possible and no others?", o(r), [o(x) for x in R.sample(ws, 3)], f"Put the smallest and the largest random number into the expression: it gives {V[0]} and {V[-1]}, and the steps between the values are right.") if len(ws) > 2 else None
@tpl("cp36_prob", 2)
def _(R):
    n = R.choice([4, 5, 10, 20, 25, 50, 100]); k = R.randint(1, n - 1); w = R.randrange(3); cond, t = [(f"RANDOM(1, {n}) ≤ {k}", k), (f"RANDOM(1, {n}) > {k}", n - k), (f"RANDOM(1, {n}) < {k + 1}", k)][w]; W2 = R.choice([("win", "lose"), ("rain", "sun"), ("yes", "no"), ("hit", "miss")]); c = iff(cond, f'DISPLAY("{W2[0]}")', f'DISPLAY("{W2[1]}")'); i = R.randrange(2); p = Fr(100 * (t if i == 0 else n - t), n)
    assert vals(cond).get("true", 0) == t
    return an(R, f"Consider the following code segment.\n\n{J(c)}\n\nWhat is the chance that “{W2[i]}” is displayed?", p, [100 - p, k if k != p else k + 1, Fr(100 * (k - 1), n) if k > 1 else None, Fr(100 * (k + 1), n) if k + 1 < n else None], f"Each of the {n} numbers is equally likely. “{W2[i]}” is displayed for {t if i == 0 else n - t} of them: $\\frac{{{t if i == 0 else n - t}}}{{{n}}} \\cdot 100\\% = {n_(p)}\\%$.", "%")
@tpl("cp36_sim", 2)
def _(R):
    E4 = [("a basketball player who scores in {p} percent of the throws", "score"), ("a day with a {p} percent chance of rain", "rain"), ("a seed that grows with a {p} percent chance", "grow"), ("a bus that is late on {p} percent of the days", "late"), ("a light bulb that fails a test in {p} percent of the cases", "fail"), ("a customer who buys something in {p} percent of the visits", "buy")]; s, v = R.choice(E4); p = R.choice([10, 20, 30, 40, 60, 70, 80, 90]); d = p // 10
    f = lambda c: iff(c, f'DISPLAY("{v}")'); r = R.choice([f"RANDOM(1, 10) ≤ {d}", f"RANDOM(1, 100) ≤ {p}", f"RANDOM(1, 10) > {10 - d}"]); ws = [f"RANDOM(1, 10) < {d}", f"RANDOM(1, 100) > {p}", f"RANDOM(1, 10) = {d}", f"RANDOM(1, {d}) ≤ 10", f"RANDOM(1, 10) ≥ {d}", f"RANDOM(1, 100) ≤ {d}"]
    q = lambda c: Fr(vals(c).get("true", 0), sum(vals(c).values())); assert q(r) == Fr(p, 100); ws = [x for x in ws if q(x) != Fr(p, 100)]
    return mc(f"Which code segment simulates {s.replace('{p}', str(p))}?", o(f(r)), [o(f(x)) for x in R.sample(ws, 3)], f"The condition must be true for {p} percent of the equally likely numbers. `{r}` is true for {vals(r)['true']} of {sum(vals(r).values())} numbers.", key=f"cp36s{s}{p}{r}")
@tpl("cp36_two_rnd", 2)
def _(R):
    a, b = R.randint(1, 4), R.randint(6, 9); c, d = R.randint(1, 5), R.randint(7, 12); k = R.randint(1, 5); w = R.randrange(3); x, y = R.choice(V2)
    code = [f"{x} ← RANDOM({a}, {b})\n{y} ← {x} + {k}\nDISPLAY({x})\nDISPLAY({y})", f"{x} ← RANDOM({a}, {b})\n{y} ← RANDOM({x}, {d})\nDISPLAY({x})\nDISPLAY({y})", f"{x} ← RANDOM({a}, {b})\n" + iff(f"{x} > {(a + b) // 2}", f"{y} ← {x} - {a}", f"{y} ← {x} + {k}") + f"\nDISPLAY({x})\nDISPLAY({y})"][w]
    S = set()
    for p in range(a, b + 1):
        for q in range(1, d + 1):
            if w != 1 or p <= q <= d: z = iter([p, q]); S.add(out_(code, rnd=lambda *_: next(z)))
    al = {f"{p} {q}" for p in range(a, b + 1) for q in range(max(0, p - 4), p + k + 3)} | {f"{p} {q}" for p in (a - 1, b + 1) for q in (p + k, p)}; no = sorted(al - S); yes = sorted(S)
    if len(no) < 3 or len(yes) < 3: return None
    if R.random() < .5: return mc(f"Consider the following code segment.\n\n{J(code)}\n\nWhich of these can be displayed?", o(R.choice(yes)), [o(t) for t in R.sample(no, 3)], f"`{x}` is an integer from {a} to {b}, and the second number depends on it.", key=code + "y")
    return mc(f"Consider the following code segment.\n\n{J(code)}\n\nWhich of these can **not** be displayed?", o(R.choice(no)), [o(t) for t in R.sample(yes, 3)], f"`{x}` is an integer from {a} to {b}, and the second number depends on it. The other three results are possible.", key=code + "n")
@tpl("cp36_elem", 1)
def _(R):
    a, ws = R.choice(ST + [("songs", []), ("players", []), ("cards", []), ("words", []), ("names", []), ("teams", [])]); g = [f"{a}[RANDOM(1, LENGTH({a}))]", f"i ← RANDOM(1, LENGTH({a}))\nDISPLAY({a}[i])"]; k = R.randrange(2); D = lambda e: f"DISPLAY({e})"
    w = [f"{a}[RANDOM(0, LENGTH({a}))]", f"RANDOM(1, LENGTH({a}))", f"RANDOM(1, {a})", f"{a}[RANDOM(1, LENGTH({a}) + 1)]", f"{a}[LENGTH({a})]"] if k == 0 else [f"i ← RANDOM(0, LENGTH({a}))\nDISPLAY({a}[i])", f"i ← RANDOM(1, LENGTH({a}))\nDISPLAY(i)", f"i ← RANDOM(1, LENGTH({a}) - 1)\nDISPLAY({a}[i])", f"i ← LENGTH({a})\nDISPLAY({a}[i])"]
    n = 3; res = lambda e: {(r.err, r.out) for t in range(0, n + 2) for r in [Run(D(e) if k == 0 else e, rnd=lambda p, q: p + t if p + t <= q else p, **{a: ["p", "q", "r"]})]}
    good = res(g[k]); assert good == {(None, c) for c in "pqr"}; w = [x for x in w if "RANDOM(1, " + a in x or res(x) != good]; w = R.sample(w, 3)
    return mc(f"Which {'statement' if k == 0 else 'code segment'} displays a random element of the list `{a}`, so that every element is possible and there is never an error?", o(D(g[0]) if k == 0 else g[1]), [o(D(x) if k == 0 else x) for x in w], "The random number must be an index from 1 to the length of the list, and the element with this index must be displayed.", key=f"cp36e{a}{k}{sorted(w)}")
@tpl("cp36_sum", 3)
def _(R):
    a, b = R.choice([(6, 6), (4, 4), (6, 4), (8, 8), (4, 6), (10, 10), (3, 3)]); e = f"RANDOM(1, {a}) + RANDOM(1, {b})"; V = vals(e); n = a * b; k = R.randrange(3); why = f"There are ${a} \\cdot {b} = {n}$ equally likely pairs. "
    if k == 0: s = R.randint(2, a + b); c = V[str(s)]; return mc(f"Two fair dice are simulated with this expression.\n\n{J(e)}\n\nIn how many of the {n} equally likely pairs of numbers is the result {s}?", c, [c + 1, c - 1 if c > 1 else None, s, c + 2], why + f"{'Only one pair has' if c == 1 else f'{c} pairs have'} the sum {s}.", pos=1)
    if k == 1:
        m = max(V.values()); tops = [s for s in V if V[s] == m]
        if len(tops) > 1: return None
        o_ = [s for s in V if V[s] < m]; return mc(f"Which value of this expression is the most likely one?\n\n{J(e)}", o(tops[0]), [o(x) for x in R.sample(o_, 3)], why + f"The sum {tops[0]} can be made in {m} ways, which is more than for any other sum.", key=e + "top" + str(R.randrange(2)))
    return mc(f"How does the expression `{e}` differ from `RANDOM(2, {a + b})`?", "The first one gives the middle values more often, and the second one gives all its values equally often", ["The first one can give smaller values", "The first one can give greater values", "There is no difference, because both give the same values equally often"], why + f"The smallest sum is 2 and the greatest sum is {a + b}, but each of them can be made in only one way.", key=e + "diff")
@tpl("cp36_loop", 3)
def _(R):
    n, k, N_ = R.choice([4, 5, 10, 20]), R.randint(1, 3), R.choice([100, 200, 500, 1000, 2000]); m = R.randint(1, 3); c = "count ← 0\n" + rep(N_, iff(f"RANDOM(1, {n}) ≤ {k}", "count ← count + 1")) + "\nDISPLAY(count)"; v = N_ * k // n
    if N_ * k % n: return None
    return mc(f"Consider the following code segment.\n\n{J(c)}\n\nWhich value is the closest to what will most likely be displayed?", v, [N_ - v if N_ != 2 * v else N_, N_ * k // (2 * n), N_ // 2 if v != N_ // 2 else N_ // 3, k * 10, N_], f"The condition is true for {k} of {n} equally likely numbers. So about $\\frac{{{k}}}{{{n}}} \\cdot {N_} = {v}$ of the {N_} passes increase `count`. The exact number is different in each run.", pos=1)
SIMS = [("The spread of an illness in a town is simulated.", "the number of people whom one ill person meets in a day", "the color of the lines in the picture on the screen"), ("The traffic at a crossroads is simulated to choose the time of the green light.", "how many cars arrive in a minute", "the names of the drivers"), ("A flight of a rocket is simulated.", "the mass of the fuel", "the color of the rocket"), ("The line in a school cafeteria is simulated.", "how long it takes to serve one student", "the favorite subject of each student"), ("The growth of a forest is simulated.", "how many seeds become trees each year", "the name of the forest"), ("An evacuation of a building is simulated.", "the width of the exits", "the age of the building's owner"), ("The number of fish in a lake is simulated.", "the share of fish that are caught each year", "the price of fishing boats"), ("The cooling of a cup of tea is simulated.", "the temperature of the room", "the picture on the cup")]
@tpl("cp36_part", 1)
def _(R):
    i = R.randrange(len(SIMS)); s, y, n = SIMS[i]; o3 = R.sample([x for j, x in enumerate(SIMS) if j != i], 2)
    if R.random() < .5: return mc(f"{s} Which piece of information is the **most** important for the result?", up(y), [up(n), *[up(x[2]) for x in o3]], "A simulation keeps the details that influence the result and leaves out the others.", key=f"cp36p{i}y")
    extra = {0: ["how long a person stays ill", "how many people live in the town"], 1: ["how long a car needs to cross", "how many lanes the road has"], 2: ["the force of the engine", "the density of the air"], 3: ["how many students come in a minute", "how many workers serve the food"], 4: ["how many trees die each year", "how much rain falls"], 5: ["how many people are in the building", "how fast people walk"], 6: ["how many fish are born each year", "how much food is in the lake"], 7: ["the temperature of the tea at the start", "the size of the cup"]}[i]
    return mc(f"{s} Which piece of information can be left out with the **least** effect on the result?", up(n), [up(y), *map(up, extra)], "It has no influence on the process that is simulated. Leaving out such details makes a simulation simpler.", key=f"cp36p{i}n")
deck1("cp36_deck", 1, """
What is a simulation? | A program that models a real process or object in a simplified way | An exact copy of the real world ;; A program that corrects mistakes in other programs ;; A game that has no rules | It leaves out details to study what matters.
Why do engineers simulate a car crash on a computer before a real test? | It is cheaper and safer, and many variants can be tried | The computer shows the exact result of each real crash ;; Real tests are forbidden ;; A simulation needs no data about the car | Real tests are still needed to check the model.
What is the main weakness of every simulation? | It is simplified, so its results may differ from reality | It can be run only once ;; It always takes more time than the real process ;; It cannot use random numbers | The results depend on the assumptions that were made.
Two runs of the same simulation with random numbers give different results. What does this mean? | Nothing is wrong: random numbers differ from run to run | The program has a mistake ;; The computer is broken ;; The second result must be thrown away | It is useful to run such a simulation many times and to look at the average.
Why are random numbers used in a simulation of customers in a store? | In real life the customers come at times that cannot be predicted | They make the program shorter ;; They make the results exact ;; Without them a program cannot display numbers | Random values imitate the variety of real events.
A simulation of a city assumes that no people move in or out. What is this? | A simplifying assumption | A syntax error ;; A random value ;; A result of the simulation | It makes the model simpler, but it can also influence the results.
In which case is a simulation most useful? | The real experiment would be dangerous or would take many years | The answer is already known exactly ;; The experiment takes a minute and costs nothing ;; There are no data and no ideas about the process | Simulations help where real experiments are impossible or impractical.
What does `RANDOM(1, 6)` return? | One of the integers from 1 to 6, each with the same chance | Any number between 1 and 6, including 2.5 ;; One of the integers from 2 to 5 ;; All the integers from 1 to 6 | Both ends are included.
A program must choose between two equal variants, such as heads or tails. Which expression can help? | `RANDOM(1, 2)` | `RANDOM(1, 1)` ;; `RANDOM(1, 3)` ;; `RANDOM(2, 2)` | There are two equally likely values, one for each variant.
The results of a simulation of the weather do not match the weather that was really observed. What should be done? | The model and its assumptions should be checked and improved | The observations should be changed to fit the model ;; The simulation should be run on a bigger screen ;; Nothing, a simulation is always right | A model is useful only if it agrees with reality well enough.
A simulation leaves out the wind when it computes the flight of a ball. When does this matter most? | When the wind is strong and the ball is light | When there is no wind ;; When the ball is red ;; When the computer is slow | The simplification is good only where the omitted detail has little effect.
What is an advantage of a simulation over a real experiment with the growth of trees? | Many years can be simulated in a few seconds | The simulated trees are real ;; The result is certain to be right ;; No knowledge of trees is needed | Time can be speeded up or slowed down in a model.
A program simulates 10 throws of a coin and gets 7 heads. What can be concluded? | Little: with only 10 throws such results are common | The coin in the program is not fair ;; The next throw will be tails ;; In 1,000 throws there will be 700 heads | With more throws the share of heads usually comes closer to one half.
A simulation can contain bias. What is a possible reason? | Its authors chose which details to include and which to leave out | Computers prefer even numbers ;; Simulations are always written in English ;; Random numbers are not used at all | The choices of the authors influence the results.
""")
both("cp36", 1, 2, "random values and simulations", """
+ `RANDOM(a, b)` can return `a` and can return `b`
+ All integers from `a` to `b` are equally likely in `RANDOM(a, b)`
+ A program with random numbers can give different results each time
+ A simulation is an abstraction of a real process
+ A simulation can be used to test an idea before it is tried in real life
+ The assumptions of a simulation influence its results
+ A simulation can help to study events that are too slow, too fast, or too dangerous to observe
+ Running a simulation many times gives a better picture than running it once
+ `RANDOM(1, 2) = 1` is true in about half of the cases
+ Simplifying a model can make it faster to run
+ Random numbers help to imitate events that cannot be predicted
- `RANDOM(1, 10)` can return 0
- `RANDOM(1, 4)` can return 2.5
- `RANDOM(a, b)` never returns the same number twice in a row
- A simulation includes every detail of the real world
- The result of a simulation is always exactly what happens in reality
- A simulation must not use random numbers
- A simulation with assumptions is useless
- If a simulation gives two different results, one of them is a mistake
- `RANDOM(5, 5)` can return any number
- Simulations can be used only for games
- A simulation of a dangerous event is as dangerous as the event itself
""")

# ================= 3.7 efficiency of algorithms =================
def steps_bin(n): return n.bit_length()
@tpl("cp37_bin", 2)
def _(R):
    n = R.choice([7, 15, 31, 63, 100, 127, 200, 255, 500, 511, 1000, 1023, 2000, 4000, 5000, 10000, 1000000, R.randint(20, 900)]); v = steps_bin(n)
    return mc(f"A sorted list has {n:,} elements. A binary search looks at the middle element and then throws away the half that cannot contain the value. What is the greatest number of elements that it may have to look at?", v, [n, n // 2, v + 3, v - 2 if v > 3 else v + 5, 2 * v + 1], f"Each step leaves less than half of the list. $2^{{{v - 1}}} = {2 ** (v - 1)} \\le {n} < 2^{{{v}}} = {2 ** v}$, so {v} steps are enough in every case.", key=f"cp37b{n}", pos=1)
@tpl("cp37_dbl", 2)
def _(R):
    n = R.choice([100, 200, 300, 500, 800, 1000, 2000, 5000]); k = R.choice([2, 4, 8]); v = {2: 1, 4: 2, 8: 3}[k]; kind = R.randrange(2)
    if kind: return mc(f"A linear search checks the elements of a list one after another. In the worst case it checks {n:,} elements of a list. The list becomes {k} times as long. How many elements are checked in the worst case now?", f"{n * k:,}", [f"{n + k:,}", f"{n + v:,}", f"{n * k * k:,}", f"{n:,}"], "In the worst case every element is checked, so the number of steps grows together with the length of the list.", key=f"cp37d{n}{k}l")
    return mc(f"A binary search in a sorted list with {n:,} elements needs at most {steps_bin(n)} steps. The list becomes {k} times as long and stays sorted. How many steps are needed at most now?", steps_bin(n) + v, [steps_bin(n) * k, steps_bin(n), steps_bin(n) + k if k != v else steps_bin(n) + 4, steps_bin(n) * 2 + 1], f"One step throws away half of the list. So a list that is {k} times as long needs only {v} more step{'s' if v > 1 else ''}.", key=f"cp37d{n}{k}b", pos=1)
@tpl("cp37_path", 3)
def _(R):
    n = R.choice([7, 7, 11, 15]); xs = sorted(R.sample(range(1, 90), n)); t = R.choice(xs); lo, hi, seen = 0, n - 1, []
    while lo <= hi:
        m = (lo + hi) // 2; seen.append(xs[m])
        if xs[m] == t: break
        lo, hi = (m + 1, hi) if xs[m] < t else (lo, m - 1)
    if len(seen) < 3: return None
    j = lambda v: ", ".join(map(str, v)); i = xs.index(t); w = [xs[:i + 1] if i < 5 else None, xs[i:][::-1] if n - i < 6 else None, seen[::-1], [xs[n // 2 - 1], *seen[1:]], [seen[0], *[xs[max(0, xs.index(s) - 1)] for s in seen[1:-1]], t], [xs[0], *seen], seen[1:]]
    w = [x for x in w if x and x != seen and len(set(x)) == len(x)]; w = [x for a, x in enumerate(w) if x not in w[:a]]
    return mc(f"A binary search looks for {t} in this sorted list.\n\n`{ls_(xs)}`\n\nEach time it compares the value with the middle element of the part that is left. (If there are two middle elements, it takes the left one.) Which elements does it look at, in order?", j(seen), [j(x) for x in R.sample(w, 3)], f"The list has {n} elements, so the first middle element is {seen[0]}. {t} is {'greater' if t > seen[0] else 'smaller'}, so only the {'right' if t > seen[0] else 'left'} part is left, and so on.", key=f"cp37p{xs}{t}") if len(w) > 2 else None
@tpl("cp37_sorted", 1)
def _(R):
    kind = R.randrange(2); up_ = sorted(some(R, 6)); mix = lambda: R.sample(up_, 6)
    def bad3():
        out = []
        while len(out) < 3:
            x = mix()
            if x != up_ and x != up_[::-1] and x not in out: out.append(x)
        return out
    if kind: good = up_; w = bad3()
    else: good = sorted(R.sample(FRUIT, 5)); w = []
    while len(w) < 3:
        x = R.sample(good, 5)
        if x != good and x != good[::-1] and x not in w: w.append(x)
    return mc("For which list can a binary search be used right away?", o(ls_(good)), [o(ls_(x)) for x in w], "A binary search needs data in sorted order: only then can half of the list be thrown away after one comparison.", key=f"cp37s{good}")
GRO = [("n", "the number of steps is equal to `n`", 1), ("3n + 20", "the number of steps is `3 * n + 20`", 1), ("n^2", "the number of steps is `n * n`", 1), ("5n^2", "the number of steps is `5 * n * n + n`", 1), ("n^3", "the number of steps is `n * n * n`", 1), ("2^n", "the number of steps doubles each time `n` grows by 1", 0), ("n!", "the number of steps is `n * (n - 1) * (n - 2) * … * 1`", 0), ("3^n", "the number of steps becomes three times as large each time `n` grows by 1", 0), ("log", "the number of steps grows by 1 each time `n` doubles", 1), ("100n", "the number of steps is `100 * n`", 1)]
@tpl("cp37_kind", 1)
def _(R):
    g, b = [x for x in GRO if x[2]], [x for x in GRO if not x[2]]; why = "A time is called reasonable if the number of steps grows like a polynomial of `n` or slower, for example like `n` or `n * n`. Growth such as doubling with each new element, or a product of all numbers up to `n`, is unreasonable."
    if R.random() < .5: r = R.choice(b); w = R.sample(g, 3); return mc("Four algorithms work with a list of `n` elements. Which one runs in **unreasonable** time?", up(r[1]), [up(x[1]) for x in w], why, key=f"cp37k{r[0]}{sorted(x[0] for x in w)}")
    r = R.choice(g); return mc("Four algorithms work with a list of `n` elements. Which one runs in **reasonable** time?", up(r[1]), [up(x[1]) for x in b], why, key=f"cp37k{r[0]}y")
@tpl("cp37_reason_two", 2)
def _(R):
    g, b = R.sample([x for x in GRO if x[2]], 2), R.sample([x for x in GRO if not x[2]], 2); return multi("An algorithm works with `n` elements. In which two cases does it run in reasonable time? Select **two** answers.", [up(x[1]) for x in g], [up(x[1]) for x in b], "Polynomial growth, such as `n` or `n * n`, is reasonable. Growth in which each new element multiplies the number of steps is not.")
@tpl("cp37_table", 2)
def _(R):
    F4 = [("linear", lambda n, k: k * n, "It grows in the same proportion as `n`", "reasonable"), ("quadratic", lambda n, k: k * n * n, "It grows like the square of `n`", "reasonable"), ("exponential", lambda n, k: k * 2 ** n, "It doubles each time `n` grows by 1", "unreasonable"), ("constant", lambda n, k: 10 * k, "It does not depend on `n`", "reasonable")]; i = R.randrange(4); nm, f, d, rs = F4[i]; k = R.randint(1, 4); ns = [1, 2, 3, 4, 5] if i == 2 else R.choice([[10, 20, 30, 40], [5, 10, 15, 20], [2, 4, 6, 8]]); tb = table(["`n`", *ns], [["steps", *[f(n, k) for n in ns]]]); w = R.randrange(2)
    if w == 0: return mc(f"The table shows how many steps an algorithm needs for `n` elements.\n\n{tb}\n\nHow does the number of steps change?", d, [x[2] for j, x in enumerate(F4) if j != i], {0: f"The number of steps is always {k} times `n`.", 1: f"The number of steps is {k} times `n * n`: when `n` doubles, it becomes four times as large.", 2: "Each number in the row is twice the number before it.", 3: "All numbers in the row are equal."}[i], key=f"cp37t{i}{k}{ns}")
    n2 = {2: 7}.get(i, ns[-1] * 2); v = f(n2, k); ws = [f(ns[-1], k) * 2, f(ns[-1], k) + f(ns[0], k), f(ns[-1], k) + k, k * n2, v + f(ns[0], k), 4 * f(ns[-1], k)]
    return mc(f"The table shows how many steps an algorithm needs for `n` elements.\n\n{tb}\n\nHow many steps are needed for `n = {n2}` if the pattern goes on?", v, [x for x in ws if x != v], {0: f"The number of steps is {k} times `n`.", 1: f"The number of steps is {k} times `n * n`.", 2: "The number of steps doubles each time `n` grows by 1.", 3: "The number of steps does not depend on `n`."}[i], key=f"cp37t{i}{k}{ns}n", pos=1)
@tpl("cp37_count", 3)
def _(R):
    a = R.choice(LN); w = R.randrange(4); n = R.choice([5, 6, 8, 10, 12, 20])
    c, v, ws, e = [(each("x", a, "count ← count + 1"), n, [n * n, n + 1, 1], "The body runs once for each element."), (each("x", a, each("y", a, "count ← count + 1")), n * n, [n, 2 * n, n * n + n], "For each of the elements the inner loop goes through the whole list again."), (each("x", a, "count ← count + 1") + "\n" + each("x", a, "count ← count + 1"), 2 * n, [n * n, n, n + 2], "Two loops one after the other: the numbers of passes are added and not multiplied."), ("i ← LENGTH(" + a + ")\n" + until("i < 1", "count ← count + 1", "i ← i - 2"), (n + 1) // 2, [n, n // 2 + 1 if n % 2 == 0 else n // 2, 2 * n], "The index becomes smaller by 2 in each pass, so about half of the passes are needed.")][w]
    assert Run("count ← 0\n" + c + "\nDISPLAY(count)", limit=5000, **{a: list(range(1, n + 1))}).out == str(v); return mc(f"The list `{a}` has {n} elements, and `count` holds 0.\n\n{J(c)}\n\nWhat is the value of `count` at the end?", v, ws + [v + 3], e, key=f"cp37c{w}{a}{n}", pos=1)
@tpl("cp37_which", 2)
def _(R):
    S = [("A word must be found in a list of 100,000 words that are in alphabetical order.", "Binary search, because each comparison throws away half of the list", ["Linear search, because the list is sorted", "Binary search, because it works with any list", "No search is possible in such a long list"]), ("A card must be found in a deck that has just been shuffled.", "Linear search, because the cards are in no order", ["Binary search, because there are only 52 cards", "Binary search, because it is always faster", "No algorithm can find the card"]), ("A program must find a name in an unsorted list one single time.", "Linear search, because sorting the list first takes more time than one search", ["Binary search without sorting", "Sorting and then a linear search", "Trying random names until the right one appears"]), ("A program will look up thousands of numbers in the same unsorted list.", "Sort the list once and then use binary search", ["Use binary search without sorting", "Sort the list before every search and then use linear search", "Look only at the first half of the list"])]
    i = R.randrange(4); s, r, w = S[i]; return mc(s + " What is the best choice?", r, w, ["A sorted list is exactly what a binary search needs: 17 comparisons are enough for 100,000 words.", "Without an order the middle card says nothing about the other cards.", "A linear search looks at each name once at most.", "The cost of sorting is paid once, and each of the many searches becomes much faster."][i], key=f"cp37w{i}")
deck1("cp37_deck", 2, """
What is a heuristic? | A method that finds a good enough solution when the best one takes too long to find | A proof that a problem has no solution ;; An algorithm that always finds the best solution ;; A list of all possible solutions | It is used when an exact algorithm would need unreasonable time.
A delivery company wants the shortest route through 60 addresses. Checking all routes would take longer than the age of the Earth. What should it do? | Use a heuristic that quickly finds a short, but perhaps not the shortest, route | Check all routes on a phone ;; Give up, because the problem has no solution ;; Use a binary search | The number of routes grows like a factorial.
What is an undecidable problem? | A yes-or-no problem for which no algorithm gives the right answer for every input | A problem that nobody has tried to solve ;; A problem that takes a lot of time ;; A problem with two right answers | Some single inputs may still be answered, but no algorithm works for all of them.
Which problem is undecidable? | To tell for any program and any input whether the program will ever stop | To sort a list of a million names ;; To find the shortest route between two cities ;; To check whether a number is even | This is the famous halting problem.
Nobody has found a fast algorithm for some problem, but there is a slow one that always works. Is the problem undecidable? | No, because an algorithm that always works exists | Yes, because the algorithm is slow ;; Yes, because nobody uses it ;; It cannot be known | Undecidable means that no algorithm at all can exist, neither a slow nor a fast one.
How is the efficiency of an algorithm usually described? | By how the number of steps grows when the input grows | By the number of its authors ;; By the length of its name ;; By the price of the computer | The same algorithm is described in the same way on a slow and on a fast computer.
What is a decision problem? | A problem with the answer yes or no | A problem whose goal is to find the best solution ;; A problem about a choice of a programming language ;; A problem without data | For example: is there a route shorter than 100 kilometers?
What is an optimization problem? | A problem whose goal is to find the best solution among many | A problem with the answer yes or no ;; A problem that no algorithm can solve ;; A problem with only one possible solution | For example: what is the shortest route?
Two correct algorithms solve the same problem. Algorithm A needs 2 steps per element, and algorithm B compares each element with every other one. Which one is better for long lists? | A, because its number of steps grows more slowly | B, because it does more comparisons ;; Both are the same, because both are correct ;; It depends only on the programming language | For 1,000 elements A needs about 2,000 steps, and B needs about a million.
An algorithm needs unreasonable time. What does this mean in practice? | It may work for small inputs, but even slightly larger ones take far too long | It gives wrong answers ;; It cannot be written as a program ;; It works only at night | The number of steps grows too fast, for example it doubles with each new element.
A faster computer runs an exponential algorithm twice as fast. By how much can the input grow in the same time if each new element doubles the work? | By one element | It can be twice as long ;; It can be ten times as long ;; It can be of any length | One more element already needs twice as much work.
Why is a binary search impossible in an unsorted list? | The middle element does not tell in which half the value is | The list has no middle element ;; The values must be numbers ;; The list must have an even length | Without an order no half can be thrown away.
What is the worst case for a linear search? | The value is the last element or is not in the list at all | The value is the first element ;; The list is sorted ;; The value appears many times | In this case every element is checked.
Which statement about a heuristic is right? | Its result may be not the best one, but it is found in reasonable time | It always finds the best result ;; It can solve undecidable problems for every input ;; It never gives a useful result | It trades exactness for time.
Can an undecidable problem have inputs for which the answer is known? | Yes, some single cases may be answered | No, no case can ever be answered ;; Yes, all cases can be answered with a faster computer ;; No, such problems have no inputs | There is just no single algorithm that answers all the cases.
A program needs 1 second for 10 elements, 4 seconds for 20, and 16 seconds for 40. How does its time grow? | Like the square of the number of elements | In proportion to the number of elements ;; It doubles with each new element ;; It does not depend on the number of elements | When the input doubles, the time becomes four times as long.
""")
both("cp37", 2, 2, "the efficiency of algorithms", """
+ A binary search needs sorted data
+ A linear search works with any list
+ For a long sorted list a binary search usually needs far fewer steps than a linear one
+ Different correct algorithms for the same problem can have different efficiency
+ An algorithm with the number of steps `n * n` runs in reasonable time
+ A heuristic may give a solution that is not the best one
+ For an undecidable problem no algorithm is right for every input
+ An algorithm that checks every possible order of `n` things needs unreasonable time
+ The efficiency of an algorithm can be studied by counting its steps for inputs of different sizes
+ Each step of a binary search removes about half of the remaining elements
+ Some problems cannot be solved by any algorithm
- A binary search works faster in an unsorted list
- All correct algorithms for a problem need the same time
- Every problem can be solved by an algorithm if the computer is fast enough
- A heuristic always finds the best solution
- An undecidable problem is a problem that takes a long time to solve
- A linear search always needs as many steps as there are elements
- A binary search must look at every element at least once
- An algorithm whose steps double with each new element runs in reasonable time
- If a list becomes twice as long, a binary search needs twice as many steps
- Reasonable time means less than one second
- The efficiency of an algorithm depends on the names of its variables
""")
