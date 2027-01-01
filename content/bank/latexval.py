"""Reads a small part of LaTeX as a number, to see whether two choices are secretly equal."""
import math, re

FN = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "ln": math.log, "arctan": math.atan, "arcsin": math.asin, "arccos": math.acos,
      "tg": math.tan, "arctg": math.atan, "ctg": lambda x: 1 / math.tan(x), "cot": lambda x: 1 / math.tan(x), "sec": lambda x: 1 / math.cos(x), "csc": lambda x: 1 / math.sin(x), "log": math.log10}
TOK = re.compile(r"\\[a-zA-Z]+|\d+(?:\.\d+)?|[a-zA-Z]|[-+*/^_(){}\[\]|=,'§]|\\.")

class Bad(Exception): pass
class P:
    def __init__(s, t, env): s.t = t; s.i = 0; s.env = env
    def peek(s): return s.t[s.i] if s.i < len(s.t) else None
    def take(s, x=None):
        v = s.peek()
        if v is None or (x and v != x): raise Bad(f"{v} instead of {x}")
        s.i += 1; return v
    def expr(s):
        v = s.term()
        while s.peek() in ("+", "-"): v = v + s.term() if s.take() == "+" else v - s.term()
        return v
    def term(s):
        if s.peek() == "-": s.take(); return -s.term()
        if s.peek() == "+": s.take(); return s.term()
        v = s.power()
        while True:
            p = s.peek()
            if p in (r"\cdot", r"\times", "*"): s.take(); v *= s.unary()
            elif p in ("/",): s.take(); v /= s.unary()
            elif p and p not in ("+", "-", ")", "}", "]", "|", "=", ",", "§", r"\pm", r"\right", "'") and not p.startswith(r"\le") or p == r"\left": v *= s.power()
            else: return v
    def unary(s):
        if s.peek() == "-": s.take(); return -s.power()
        return s.power()
    def group(s): s.take("{"); v = s.expr(); s.take("}"); return v
    def power(s):
        v = s.atom()
        while s.peek() == "^":
            s.take(); e = s.group() if s.peek() == "{" else s.atom()
            v = v ** e
        return v
    def atom(s):
        p = s.take()
        if re.match(r"\d", p): return float(p)
        if p == "(" or p == "[": v = s.expr(); s.take(")" if p == "(" else "]"); return v
        if p == "{": v = s.expr(); s.take("}"); return v
        if p == r"\left":
            o = s.take(); v = s.expr(); s.take(r"\right"); s.take(); return abs(v) if o == "|" else v
        if p == "|": v = s.expr(); s.take("|"); return abs(v)
        if p in (r"\frac", r"\dfrac", r"\tfrac"): a = s.group() if s.peek() == "{" else s.atom(); b = s.group() if s.peek() == "{" else s.atom(); return a / b
        if p == r"\sqrt":
            n = 2
            if s.peek() == "[": s.take(); n = s.expr(); s.take("]")
            v = s.group() if s.peek() == "{" else s.atom(); return v ** (1 / n)
        if p == r"\pi": return math.pi
        if p == "e": return math.e
        if p[0] == "\\" and p[1:] in FN:
            f, e, base = FN[p[1:]], 1, None
            if p == r"\log" and s.peek() == "_": s.take(); base = s.group() if s.peek() == "{" else s.atom()
            if s.peek() == "^": s.take(); e = s.group() if s.peek() == "{" else s.atom()
            if s.peek() in ("(", r"\left"): a = s.atom()
            else:
                a = s.power()
                while s.peek() and (re.fullmatch(r"[a-zA-Z]|\d+(?:\.\d+)?|\\frac|\\sqrt|\\pi|\\theta", s.peek())): a *= s.power()
            v = math.log(a, base) if base else f(a)
            return f(a) if False else (v ** e if e != -1 else {"sin": math.asin, "cos": math.acos, "tan": math.atan, "tg": math.atan}[p[1:]](a))
        if p in (r"\theta", r"\alpha", r"\omega", r"\mu", r"\rho", r"\lambda", r"\varphi", r"\Delta"): return s.env[p]
        if re.fullmatch(r"[a-zA-Z]", p): return s.env[p]
        raise Bad(p)

ENV = [{c: 0.31 + ((i * 37 + k * 53) % 97) / 61 for i, c in enumerate("abcdfghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")} | {g: 0.4 + 0.17 * j + 0.11 * k for j, g in enumerate((r"\theta", r"\alpha", r"\omega", r"\mu", r"\rho", r"\lambda", r"\varphi", r"\Delta"))} for k in range(3)]

def one(tex, env):
    tex = tex.replace(r"\,", "").replace(r"\;", "").replace(r"\!", "").replace("{,}", ".").replace(r"\displaystyle", "").replace(r"^\circ", "")
    t = TOK.findall(tex)
    if "".join(t).replace(" ", "") != tex.replace(" ", ""): raise Bad("unknown sign")
    p = P(t, env); v = p.expr()
    if p.peek() is not None: raise Bad("rest")
    return v

def same(a, b):
    """True if two choices have equal value. Text around formulas must be the same."""
    if a == b: return True
    A, B = a.split("$"), b.split("$")
    if len(A) != len(B) or [x.strip() for x in A[::2]] != [x.strip() for x in B[::2]]: return False
    for x, y in zip(A[1::2], B[1::2]):
        if x == y: continue
        xs, ys = x.split("="), y.split("=")
        if len(xs) != len(ys): return False
        for u, v in zip(xs, ys):
            if u == v: continue
            try:
                hits = 0
                for env in ENV:
                    try: p, q = one(u, env), one(v, env)
                    except (ValueError, ZeroDivisionError, OverflowError): continue
                    if isinstance(p, complex) or isinstance(q, complex): return False
                    if abs(p - q) > 1e-9 * max(1, abs(p), abs(q)): return False
                    hits += 1
                if not hits: return False
            except (Bad, KeyError, TypeError, IndexError): return False
    return True
