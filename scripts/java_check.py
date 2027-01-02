"""Runs the programs of AP Computer Science A in real Java and compares the output with the answers.

    python3 scripts/java_check.py            every program that the build of the course has made
    python3 scripts/java_check.py 40 j11     40 variants of the templates whose names begin with j11

Needs javac 17 or newer. An endless loop is stopped after a million steps and counts as "!Loop".
"""
import base64, contextlib, io, pathlib, random, re, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "content"))
TICK = 'class T { static int n; static class Loop extends Error {} static boolean k() { if (++n > 1000000) throw new Loop(); return true; } }\n'

def source(decl, code):
    """One file: classes on the top level, methods and the code in the class P."""
    d = [x for x in decl if re.search(r"^\s*(public |abstract |final )*class ", x, re.M)]; m = [x for x in decl if x not in d]
    s = "\n".join(re.sub(r"^(\s*)public (class|interface)", r"\1\2", x, flags=re.M) for x in d) + "\nclass P {\n" + "\n".join(m) + "\nstatic void run() throws Exception {\n" + code + "\n}\n}\n"
    s = re.sub(r"\bwhile \((?!true\))", "while (T.k() && ", s) if "while (" in s else s
    s = re.sub(r"(while \(T\.k\(\) && )(.*)\)( \{|;|$)", r"\1(\2))\3", s, flags=re.M)
    s = re.sub(r"\bfor \(([^;():]*(?:\([^;:]*\))?[^;:]*);([^;]+);", r"for (\1; T.k() && (\2);", s)
    return "import java.util.*;\nimport java.io.*;\n" + TICK + s

def run(tests):
    b = lambda s: base64.b64encode(s.encode()).decode()
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t); (t / "in").write_text("\n".join(f"{i}\t{b(source(d, c))}\t" + ";".join(f"{b(n)}:{b(x)}" for n, x in f.items()) for i, (d, c, _, _, f) in enumerate(tests)) + "\n")
        subprocess.run(["javac", "-d", str(t), str(ROOT / "scripts/java/Run.java")], check=True, capture_output=True)
        r = subprocess.run(["java", "-Xss2m", "-cp", str(t), "Run", str(t / "in"), str(t / "out")], cwd=t, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-2000:]
        return {int(i): base64.b64decode(x).decode() for i, x in (l.split("\t") for l in (t / "out").read_text().splitlines())}

def main():
    from bank import core, csa
    if len(sys.argv) > 2:
        import importlib
        for m in ("csa2", "csa3", "csa4", "csa_fr"):
            with contextlib.suppress(ModuleNotFoundError): importlib.import_module("bank." + m)
        own = {}
        for n in [n for n in core.T if any(n.startswith(p) for p in sys.argv[2:])]:
            k = len(csa.CHK)
            for i in range(int(sys.argv[1])): core.variant(n, "t", "z", i, [0])
            for j in range(k, len(csa.CHK)): own[j] = n
    else:
        import build
        cid = "ap-computer-science-a"; own = {}; keys = set()
        for t in build.plan.COURSES[cid]["plan"]: keys |= {core.key(q["q"][0]) for q in build.practice((cid, t))[2]}
        build.TAKEN = {cid: keys}; build.mocks(cid)
    seen, tests, names = set(), [], []
    for j, (d, c, op, want, files) in enumerate(csa.CHK):
        k = repr((d, c, op, want, files))
        if k not in seen: seen.add(k); tests.append((d, c, op, want, files)); names.append(own.get(j, ""))
    res = run(tests); wrong = 0; shown = set()
    for i, (d, c, op, want, f) in enumerate(tests):
        got = res[i].rstrip("\n"); got_ = "!compile" if got.startswith("!compile") and want == "!compile" else got.split("\n")[-1] if want.startswith("!") else got
        good = got_ == want.rstrip("\n")
        if good != (op == "eq"):
            wrong += 1
            if names[i] not in shown or not names[i] and wrong < 12: shown.add(names[i]); print(f"--- {names[i]} ({op})\n" + "\n".join(d) + f"\n{c}\nwant: {want!r}\n got: {got!r}")
    print(f"{len(tests)} programs, {wrong} wrong"); sys.exit(bool(wrong))
if __name__ == "__main__": main()
