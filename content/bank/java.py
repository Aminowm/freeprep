"""A small interpreter for the part of Java that AP Computer Science A uses: jrun(code, decl) gives what the program prints.

It turns Java into Python. scripts/java_check.py compares its results with real Java, so a mistake here cannot reach the students.
"""
import functools, math, re

TOK = re.compile(r'\s+|//[^\n]*|/\*[\s\S]*?\*/|(\d+\.\d+|\d+|"(?:\\.|[^"\\])*"|[A-Za-z_]\w*|\+\+|--|&&|\|\||[-+*/%=!<>]=|[-+*/%=!<>()\[\]{};,.:?])')
PRIM = ("int", "double", "boolean", "void")
class JEx(Exception): pass
def toks(s):
    out, i = [], 0
    while i < len(s):
        m = TOK.match(s, i)
        if not m: raise SyntaxError(s[i:i + 30])
        if m.group(1): out.append(m.group(1))
        i = m.end()
    return out

# ---- the machine ----
class Arr(list): __hash__ = object.__hash__
class ArrList(list): __hash__ = object.__hash__
class Obj: pass
def jstr(x):
    if x is None: return "null"
    if x is True: return "true"
    if x is False: return "false"
    if isinstance(x, ArrList): return "[" + ", ".join(map(jstr, x)) + "]"
    if isinstance(x, Obj): return x.m_toString_0() if hasattr(x, "m_toString_0") else type(x).__name__ + "@1"
    return repr(x) if isinstance(x, float) else str(x)
def add(a, b): return jstr(a) + jstr(b) if isinstance(a, str) or isinstance(b, str) else a + b
def div(a, b):
    if isinstance(a, float) or isinstance(b, float): return a / b if b else float("nan") if not a else math.copysign(float("inf"), a)
    if b == 0: raise JEx("ArithmeticException")
    return abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1)
def mod(a, b):
    if isinstance(a, float) or isinstance(b, float): return math.fmod(a, b)
    return a - b * div(a, b)
def eq(a, b): return a is b if a is None or b is None or isinstance(a, (Obj, list, str)) else a == b
def cast(t, x): return int(x) if t == "int" else float(x)
def conv(t, x): return float(x) if t == "double" and isinstance(x, int) and not isinstance(x, bool) else x
def get(a, i):
    if a is None: raise JEx("NullPointerException")
    if not 0 <= i < len(a): raise JEx("ArrayIndexOutOfBoundsException")
    return a[i]
def put(a, i, v): get(a, i); a[i] = float(v) if isinstance(a[i], float) and isinstance(v, int) else v
def new_arr(t, dims): z = {"int": 0, "double": 0.0, "boolean": False}.get(t) if len(dims) == 1 else None; return Arr([new_arr(t, dims[1:]) for _ in range(dims[0])] if len(dims) > 1 else [z] * dims[0])
def lit(t, xs): return Arr(conv(t, x) for x in xs)
def size(a):
    if a is None: raise JEx("NullPointerException")
    return len(a)
def sub(s, a, b=None):
    b = len(s) if b is None else b
    if a < 0 or b > len(s) or a > b: raise JEx("StringIndexOutOfBoundsException")
    return s[a:b]
def cmp(a, b): return next((ord(x) - ord(y) for x, y in zip(a, b) if x != y), len(a) - len(b))
def split(s, d):
    p = re.split(d if len(d) > 1 else re.escape(d), s)
    while len(p) > 1 and p[-1] == "": p.pop()
    return Arr(p)
STR = {"length": len, "substring": sub, "indexOf": lambda s, x: s.find(x), "equals": lambda a, b: a == b, "compareTo": cmp, "split": split}
def lix(a, i, end=0):
    if not 0 <= i < len(a) + end: raise JEx("IndexOutOfBoundsException")
def l_add(a, x, y=None, two=False):
    if two: lix(a, x, 1); a.insert(x, y)
    else: a.append(x); return True
def l_get(a, i): lix(a, i); return a[i]
def l_set(a, i, v): lix(a, i); o = a[i]; a[i] = v; return o
def l_rem(a, i): lix(a, i); return a.pop(i)
LST = {"size": len, "get": l_get, "set": l_set, "remove": l_rem}
class Scan:
    def __init__(s, t): s.t = t; s.i = 0
    def word(s):
        m = re.compile(r"\s*(\S+)").match(s.t, s.i)
        if not m: raise JEx("NoSuchElementException")
        return m
    def call(s, n):
        if n == "close": return None
        if n == "hasNext": return bool(re.compile(r"\s*\S").match(s.t, s.i))
        if n == "nextLine":
            if s.i >= len(s.t): raise JEx("NoSuchElementException")
            j = s.t.find("\n", s.i); j = len(s.t) if j < 0 else j; r = s.t[s.i:j]; s.i = j + 1; return r
        m = s.word(); w = m.group(1)
        try: v = {"next": str, "nextInt": int, "nextDouble": float, "nextBoolean": lambda x: {"true": True, "false": False}[x.lower()]}[n](w)
        except (ValueError, KeyError): raise JEx("InputMismatchException")
        s.i = m.end(); return v
def call(o, n, *a):
    if o is None: raise JEx("NullPointerException")
    if isinstance(o, str): return STR[n](o, *a)
    if isinstance(o, ArrList): return l_add(o, *a, two=len(a) == 2) if n == "add" else LST[n](o, *a)
    if isinstance(o, Scan): return o.call(n)
    if isinstance(o, (int, float)) and n == "equals": return o == a[0]
    if n == "equals" and not hasattr(o, "m_equals_1"): return o is a[0]
    return getattr(o, f"m_{n}_{len(a)}")(*a)
def num(f, x):
    try: return f(x)
    except ValueError: raise JEx("NumberFormatException")
LIB = {"Math": {"abs": abs, "pow": lambda a, b: float(a) ** b, "sqrt": lambda x: math.sqrt(x) if x >= 0 else float("nan"), "max": max, "min": min}, "Integer": {"parseInt": lambda x: num(int, x)}, "Double": {"parseDouble": lambda x: num(float, x)}}
CONST = {("Integer", "MIN_VALUE"): -2 ** 31, ("Integer", "MAX_VALUE"): 2 ** 31 - 1}

# ---- from Java to Python ----
class Tr:
    def __init__(s, src, known=(), free=()): s.t = toks(src); s.i = 0; s.out = []; s.ind = 0; s.cls = None; s.known = set(known); s.free = set(free); s.types = {}; s.n = 0; s.ret = None; s.static = False; s.loops = 0
    def p(s, k=0): return s.t[s.i + k] if s.i + k < len(s.t) else ""
    def nx(s): s.i += 1; return s.t[s.i - 1]
    def eat(s, *w):
        for x in w:
            if s.p() != x: raise SyntaxError(f"{x!r} expected, {' '.join(s.t[max(0, s.i - 6):s.i + 6])!r}")
            s.i += 1
    def w(s, line): s.out.append("    " * s.ind + line)
    def type_end(s, i):
        """Index after a type that begins at i, or None."""
        t = lambda k: s.t[k] if k < len(s.t) else ""
        if not re.match(r"[A-Za-z_]", t(i)) or t(i) in ("return", "new", "else", "this", "true", "false", "null"): return None
        i += 1
        if t(i) == "<":
            d = 1; i += 1
            while d:
                if t(i) == "": return None
                if t(i) not in "<>," and not re.match(r"\w", t(i)) and t(i) not in "[]": return None
                d += {"<": 1, ">": -1}.get(t(i), 0); i += 1
        while t(i) == "[" and t(i + 1) == "]": i += 2
        return i
    def type(s): e = s.type_end(s.i); r = "".join(s.t[s.i:e]); s.i = e; return r
    def is_decl(s): e = s.type_end(s.i); return bool(e) and e < len(s.t) and re.match(r"[A-Za-z_]", s.t[e]) is not None
    # expressions
    PR = [["||"], ["&&"], ["==", "!="], ["<", ">", "<=", ">="], ["+", "-"], ["*", "/", "%"]]
    def expr(s, k=0):
        if k == len(s.PR): return s.unary()
        a = s.expr(k + 1)
        while s.p() in s.PR[k]:
            o = s.nx(); b = s.expr(k + 1)
            a = {"||": f"({a} or {b})", "&&": f"({a} and {b})", "==": f"eq({a}, {b})", "!=": f"(not eq({a}, {b}))", "+": f"add({a}, {b})", "/": f"div({a}, {b})", "%": f"mod({a}, {b})"}.get(o, f"({a} {o} {b})")
        return a
    def unary(s):
        if s.p() == "!": s.nx(); return f"(not {s.unary()})"
        if s.p() == "-": s.nx(); return f"(-{s.unary()})"
        if s.p() == "(" and s.p(1) in ("int", "double") and s.p(2) == ")": s.nx(); t = s.nx(); s.nx(); return f"cast({t!r}, {s.unary()})"
        return s.post(s.prim())
    def args(s):
        s.eat("("); a = []
        while s.p() != ")":
            a.append(s.expr())
            if s.p() == ",": s.nx()
        s.nx(); return a
    def init(s, t):
        """{1, 2} of an array with elements of the type t"""
        s.eat("{"); a = []
        while s.p() != "}":
            a.append(s.init(t[:-2]) if s.p() == "{" else s.expr())
            if s.p() == ",": s.nx()
        s.nx(); return f"lit({t!r}, [{', '.join(a)}])"
    def name(s, n):
        if n in s.types: return "v_" + n
        if s.cls and n in s.cls["f"]: return f"{'self' if not s.cls['f'][n][1] else 'C_' + s.cls['n']}.f_{n}"
        raise NameError(n)
    def prim(s):
        x = s.nx()
        if x == "(": e = s.expr(); s.eat(")"); return e
        if re.match(r'[\d"]', x): return x
        if x in ("true", "false", "null"): return {"true": "True", "false": "False", "null": "None"}[x]
        if x == "this": return "self"
        if x == "new":
            n = s.nx()
            if s.p() == "<":
                while s.nx() != ">": pass
            if s.p() == "[":
                d = []; k = 0
                while s.p() == "[":
                    s.nx(); k += 1
                    if s.p() != "]": d.append(s.expr())
                    s.eat("]")
                return s.init(n + "[]" * (k - 1)) if s.p() == "{" else f"new_arr({n!r}, [{', '.join(d)}])" if len(d) == k else f"new_arr(None, [{', '.join(d)}])"
            a = s.args(); return "ArrList()" if n == "ArrayList" else a[0] if n in ("File", "String") else f"Scan(FILES[{a[0]}])" if n == "Scanner" else f"C_{n}({', '.join(a)})"
        if s.p() == "(":
            a = s.args(); k = (x, len(a))
            if s.cls and k in s.cls["m"]: return f"{'self' if not s.cls['m'][k] else 'C_' + s.cls['n']}.m_{x}_{len(a)}({', '.join(a)})"
            if k in s.free: return f"g_{x}_{len(a)}({', '.join(a)})"
            raise NameError(x)
        if x in LIB and x not in s.types:
            s.eat("."); m = s.nx()
            return repr(CONST[x, m]) if (x, m) in CONST else f"LIB[{x!r}][{m!r}]({', '.join(s.args())})"
        if x in s.known and x not in s.types: s.eat("."); m = s.nx(); return (lambda a: f"C_{x}.m_{m}_{len(a)}({', '.join(a)})")(s.args()) if s.p() == "(" else f"C_{x}.f_{m}"
        return s.name(x)
    def post(s, a):
        while s.p() in (".", "["):
            if s.nx() == "[": i = s.expr(); s.eat("]"); a = f"get({a}, {i})"
            else:
                m = s.nx()
                if s.p() == "(": a = f"call({', '.join([a, repr(m)] + s.args())})"
                elif m == "length": a = f"size({a})"
                else: a = f"{a}.f_{m}"
        return a
    # statements
    def assign(s):
        """An assignment, x++, or a call; without the semicolon."""
        if s.p() in ("++", "--"): o = s.nx(); a = s.unary(); return s.store(a, f"{a} {o[0]} 1")
        if s.p() == "System": s.eat("System", ".", "out", "."); m = s.nx(); a = s.args(); s.w(f"OUT.append({'jstr(' + a[0] + ')' if a else repr('')}" + (" + '\\n'" if m == "println" else "") + ")"); return
        t = s.t[s.i]; a = s.unary(); o = s.p()
        if o == "=":
            s.nx(); ty = s.types.get(t) if a == "v_" + t else s.cls["f"][a.split("f_")[-1]][0] if s.cls and re.fullmatch(r"(self|C_\w+)\.f_\w+", a) else None; e = s.init(ty[:-2]) if s.p() == "{" else s.expr(); return s.store(a, f"conv({ty!r}, {e})" if ty == "double" else e)
        if o in ("++", "--"): s.nx(); return s.store(a, f"{a} {o[0]} 1")
        if len(o) == 2 and o[1] == "=" and o[0] in "+-*/%": s.nx(); e = s.expr(); return s.store(a, {"+": f"add({a}, {e})", "/": f"div({a}, {e})", "%": f"mod({a}, {e})"}.get(o[0], f"{a} {o[0]} ({e})"))
        s.w(a)
    def store(s, a, e):
        m = a.startswith("get(")
        if m: s.w("put(" + a[4:-1] + f", {e})")
        else: s.w(f"{a} = {e}")
    def local(s):
        t = s.type()
        while True:
            n = s.nx(); s.types[n] = t
            if s.p() == "=": s.nx(); e = s.init(t[:-2]) if s.p() == "{" else s.expr(); s.w(f"v_{n} = conv('double', {e})" if t == "double" else f"v_{n} = {e}")
            if s.p() != ",": break
            s.nx()
    def body(s):
        s.ind += 1; k = len(s.out)
        if s.p() == "{":
            s.nx()
            while s.p() != "}": s.stmt()
            s.nx()
        else: s.stmt()
        if len(s.out) == k: s.w("pass")
        s.ind -= 1
    def watch(s, k): s.ind += 1; s.w(f"TR.append(({k}, dict(locals())))"); s.ind -= 1
    def stmt(s):
        x = s.p()
        if x == "{": s.nx(); [None for _ in iter(lambda: s.p() != "}" and (s.stmt() or True), False)]; s.nx(); return
        if x == ";": s.nx(); return
        if x == "final": s.nx(); return s.stmt()
        if x == "if":
            s.nx(); s.eat("("); s.w(f"if {s.expr()}:"); s.eat(")"); s.body()
            while s.p() == "else":
                s.nx()
                if s.p() == "if":
                    # the condition may not need extra lines, so elif is enough
                    s.nx(); s.eat("("); s.w(f"elif {s.expr()}:"); s.eat(")"); s.body()
                else: s.w("else:"); s.body()
            return
        if x == "while":
            s.nx(); s.loops += 1; k = s.loops; s.eat("("); s.w(f"while tick() and {s.expr()}:"); s.eat(")"); s.body(); s.watch(k); return
        if x == "for":
            s.nx(); s.eat("("); s.loops += 1; k = s.loops
            e = s.type_end(s.i)
            if e and s.t[e + 1:e + 2] == [":"]:
                t = s.type(); n = s.nx(); s.nx(); s.types[n] = t; s.w(f"for v_{n} in list({s.expr()}):"); s.eat(")"); s.body(); s.watch(k); return
            if s.p() != ";": s.local() if s.is_decl() else s.assign()
            s.eat(";"); c = s.expr() if s.p() != ";" else "True"; s.eat(";"); a = s.i; d = 1
            while d: d += {"(": 1, ")": -1}.get(s.nx(), 0)
            s.w(f"while tick() and {c}:"); s.body(); s.watch(k); b = s.i; s.i = a; s.ind += 1
            while s.p() != ")":
                s.assign()
                if s.p() == ",": s.nx()
            s.ind -= 1; s.i = b; return
        if x == "return":
            s.nx(); s.w("return" + ("" if s.p() == ";" else f" conv({s.ret!r}, {s.expr()})" if s.ret == "double" else " " + s.expr())); s.eat(";"); return
        s.local() if s.is_decl() else s.assign()
        s.eat(";")
    # methods and classes
    def params(s):
        s.eat("("); ps = []
        while s.p() != ")":
            t = s.type(); ps.append((t, s.nx()))
            if s.p() == ",": s.nx()
        s.nx()
        if s.p() == "throws": s.nx(); s.nx()
        return ps
    def method(s, head, t, ps):
        s.types = {n: ty for ty, n in ps}; s.ret = t; s.w(f"def {head}({', '.join((['self'] if s.cls and not s.static else []) + ['v_' + n for _, n in ps])}):"); s.ind += 1
        for ty, n in ps:
            if ty == "double": s.w(f"v_{n} = float(v_{n})")
        s.w("tick()"); s.ind -= 1; s.body()
    def mods(s):
        st = False
        while s.p() in ("public", "private", "static", "final"): st |= s.nx() == "static"
        return st
    def skip(s):
        d = 0
        while True:
            x = s.nx(); d += {"{": 1, "}": -1}.get(x, 0)
            if x == "}" and d == 0 or x == ";" and d == 0: return
    def klass(s):
        s.mods(); s.eat("class"); n = s.nx(); s.eat("{"); a = s.i; c = {"n": n, "f": {}, "m": {}}; s.cls = None; cons = []
        while s.p() != "}":      # first the names
            st = s.mods()
            if s.p() == n and s.p(1) == "(": s.skip(); continue
            t = s.type(); x = s.nx()
            if s.p() == "(": k = s.i; ps = s.params(); s.i = k; c["m"][x, len(ps)] = st; s.skip()
            else:
                c["f"][x] = (t, st)
                while s.p() == ",": s.nx(); c["f"][s.nx()] = (t, st)
                s.skip() if s.p() != ";" else s.nx()
                if s.p() == ";": s.nx()      # after a list in braces
        s.nx(); end = s.i; s.i = a; s.cls = c; s.w(f"class C_{n}(Obj):"); s.ind += 1; start = []
        while s.p() != "}":
            s.static = s.mods(); s.types = {}
            if s.p() == n and s.p(1) == "(": s.nx(); ps = s.params(); s.static = False; cons.append(len(ps)); s.method(f"c_{len(ps)}", "void", ps); continue
            t = s.type(); x = s.nx()
            if s.p() == "(":
                ps = s.params()
                if s.static: s.w("@staticmethod")
                s.method(f"m_{x}_{len(ps)}", t, ps)
            else:
                while True:
                    z = {"int": "0", "double": "0.0", "boolean": "False"}.get(t, "None")
                    if s.p() == "=": s.nx(); z = s.init(t[:-2]) if s.p() == "{" else s.expr()
                    z = f"conv('double', {z})" if t == "double" else z
                    if s.static: s.w(f"f_{x} = {z}")
                    else: start.append(f"self.f_{x} = {z}")
                    if s.p() != ",": break
                    s.nx(); x = s.nx()
                s.eat(";")
        s.w("def __init__(self, *a):"); s.ind += 1
        for l in start: s.w(l)
        s.w("getattr(self, f'c_{len(a)}')(*a)" if cons else "pass"); s.ind -= 2; s.i = end; s.cls = None; s.static = False; s.w(f"C_{n}.__name__ = {n!r}")

@functools.lru_cache(4000)
def translate(decl, code):
    known = set(re.findall(r"\bclass (\w+)", "\n".join(decl))); free = set(); out = []
    for d in decl:
        if not re.search(r"^\s*(?:public )?class ", d, re.M):
            t = Tr(d)
            while t.p(): t.mods(); t.type(); n = t.nx(); free.add((n, len(t.params()))); t.skip()
    for d in decl:
        t = Tr(d, known, free)
        while t.p():
            if re.search(r"^\s*(?:public )?class ", d, re.M): t.klass()
            else: t.mods(); ty = t.type(); n = t.nx(); ps = t.params(); t.method(f"g_{n}_{len(ps)}", ty, ps)
        out += t.out
    t = Tr(code, known, free); t.w("def main_():"); t.ind += 1; t.w("pass")
    while t.p(): t.stmt()
    return compile("\n".join(out + t.out), "java", "exec")
BASE = {k: v for k, v in globals().items() if k in "Arr ArrList Obj Scan jstr add div mod eq cast conv get put new_arr lit size call LIB".split()}
def jtrace(code, decl=(), files=None, limit=20000):
    """(output, loop records)"""
    out, tr, n = [], [], [0]
    def tick():
        n[0] += 1
        if n[0] > limit: raise JEx("Loop")
        return True
    g = {**BASE, "OUT": out, "TR": tr, "tick": tick, "FILES": files or {}}
    try: exec(translate(tuple(decl), code), g); g["main_"](); end = ""
    except JEx as e: end = f"\n!{e}"
    except RecursionError: end = "\n!StackOverflowError"
    return "".join(out).rstrip("\n") + end if end else "".join(out), tr
def jrun(code, decl=(), files=None): return jtrace(code, decl, files)[0]
