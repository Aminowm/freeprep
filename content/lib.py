"""Helpers for authoring questions.

In every multiple-choice question the FIRST choice is the correct one; build.py
shuffles them. `check` is a Python expression evaluated with sympy names in
scope. It must be true, otherwise the build stops: a wrong answer key is the
worst bug this site can have.
"""
from __future__ import annotations
import hashlib, random, re

NS: dict = {}
exec("from sympy import *\nfrom math import comb, perm\nx,y,z,t,a,b,c,k,n,h,r=symbols('x y z t a b c k n h r', real=True)", NS)


class Bank:
    def __init__(self, course: str):
        self.course, self.items, self.passages, self.mock, self._n = course, [], {}, [], 0
        self._section = None

    # --- structure -------------------------------------------------------
    def section(self, title: str | None, minutes: int = 0):
        """Questions added after this call belong to a timed mock section."""
        self._section = title
        if title:
            self.mock.append({"title": title, "minutes": minutes, "ids": []})

    def passage(self, pid: str, title: str, text: str, audio=None):
        self.passages[pid] = {"title": title, "text": text.strip()}
        if audio:
            self.passages[pid]["audio"] = audio

    # --- question kinds --------------------------------------------------
    def _add(self, kind, topic, diff, stem, explain, check=None, p=None, **kw):
        self._n += 1
        qid = f"{self.course}-{self._n}"
        if check:
            try:
                ok = eval(check, dict(NS))
            except Exception as e:  # noqa: BLE001
                raise SystemExit(f"{qid}: check failed to run: {check}\n{e}")
            if not bool(ok):
                raise SystemExit(f"{qid}: WRONG KEY: {check}\n{stem}")
        q = {"id": qid, "t": topic, "d": diff, "k": kind, "s": stem.strip(), "e": explain.strip(), **kw}
        if p:
            q["p"] = p
        if self._section:
            q["m"] = 1
            self.mock[-1]["ids"].append(qid)
        self.items.append(q)
        return q

    def q(self, topic, diff, stem, choices, explain, check=None, keep=False, **kw):
        if len(set(choices)) != len(choices):
            raise SystemExit(f"{self.course}: duplicate choices in: {stem}")
        order = list(range(len(choices)))
        if not keep:
            seed = int(hashlib.md5((self.course + stem + str(self._n)).encode()).hexdigest(), 16)
            nums = [num(c) for c in choices]
            if all(v is not None for v in nums):
                order.sort(key=lambda i: nums[i])
            else:
                random.Random(seed).shuffle(order)
        return self._add("mc", topic, diff, stem, explain, check,
                         c=[choices[i] for i in order], a=order.index(0), **kw)

    def fixed(self, topic, diff, stem, choices, answer, explain, **kw):
        """Choices with a fixed order, e.g. True / False / Not Given."""
        return self._add("mc", topic, diff, stem, explain, c=choices, a=answer, **kw)

    def num(self, topic, diff, stem, answers, explain, check=None, **kw):
        return self._add("num", topic, diff, stem, explain, check,
                         a=answers if isinstance(answers, list) else [answers], **kw)

    def text(self, topic, diff, stem, answers, explain, **kw):
        return self._add("text", topic, diff, stem, explain,
                         a=answers if isinstance(answers, list) else [answers], **kw)

    def multi(self, topic, diff, stem, right, wrong, explain, check=None, **kw):
        ch = right + wrong
        order = list(range(len(ch)))
        random.Random(len(stem) + self._n).shuffle(order)
        return self._add("multi", topic, diff, stem, explain, check,
                         c=[ch[i] for i in order], a=sorted(order.index(i) for i in range(len(right))), **kw)

    def open(self, topic, diff, stem, model, points, **kw):
        """Writing and speaking tasks: the student compares with a model and checks the points."""
        return self._add("open", topic, diff, stem, model, a=points, **kw)

    def match(self, topic, diff, stem, pairs, extra, explain, check=None, **kw):
        """pairs: [(left, right)], extra: spare right-hand options."""
        rights = [r for _, r in pairs] + extra
        order = list(range(len(rights)))
        random.Random(len(stem) * 7 + self._n).shuffle(order)
        return self._add("match", topic, diff, stem, explain, check, l=[l for l, _ in pairs],
                         c=[rights[i] for i in order], a=[order.index(i) for i in range(len(pairs))], **kw)


def num(s: str):
    s = s.replace("$", "").replace(",", "").replace("−", "-").strip()
    m = re.fullmatch(r"(-?)\\d?frac\{(\d+)\}\{(\d+)\}", s)
    if m:
        return (-1 if m[1] else 1) * int(m[2]) / int(m[3])
    m = re.fullmatch(r"-?\d+(\.\d+)?%?", s)
    return float(s.rstrip("%")) if m else None
