"""TOPIK I. Short items and frames come from content/texts/topik-*.txt.

{a/b/c} picks one of the variants, [을] and <먹다 t> are worked out by ko.py, and
*word* or *word=dictionary form* puts a word from topik-gloss.txt into the explanation.
"""
import pathlib, random, re
from .core import mc, tpl, seed, build, T
from .ko import ko

DIR = pathlib.Path(__file__).resolve().parent.parent / "texts"
rows = lambda name: [l.strip() for l in (DIR / f"topik-{name}.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
bar = lambda s: [x.strip() for x in s.split("|")]
PLAN = {}
def put(topic, name, level):
    PLAN.setdefault(topic, []).append(name); return tpl(name, level)

GLOSS = {}
for _l in rows("gloss"):
    for _x in _l.split(";"):
        _w = [y.strip() for y in _x.split("=")]; assert len(_w) == 3, _x; GLOSS.setdefault(_w[0], tuple(_w[1:]))

def pick(s, R):
    """Chooses one variant in every {a/b}, the inner braces first. {1:a/b} and {1:c/d} choose together."""
    at = {}
    def f(m):
        n, v = (m[1][0], m[1][2:].split("/")) if m[1][1:2] == ":" and m[1][0].isdigit() else (None, m[1].split("/"))
        if n is None: return R.choice(v)
        return v[at.setdefault(n, R.randrange(len(v)))]
    while "{" in s:
        t = re.sub(r"\{([^{}]*)\}", f, s); assert t != s, s
        s = t
    return s
def words(s):
    """Takes the stars out of a text and returns the marked words in dictionary form."""
    out = []
    def f(m):
        a, _, b = m[1].partition("="); w = b or a; assert w in GLOSS, f"no gloss: {w} in {s}"
        if w not in out: out.append(w)
        return a
    t = re.sub(r"\*([^*]+)\*", f, s); assert "*" not in t and "=" not in t, s
    return t, out
def gloss(ws, i): return ", ".join(f"{w} ({GLOSS[w][i]})" for w in ws)
def lines(s, R):
    """'f: … | m: …' as lines for the player."""
    t, ws = words(pick(s, R)); return [[x.strip()[0], ko(x.strip()[2:].strip(), True)] for x in t.split("|")], ws
def sound(ls): return {"title": "", "text": "", "audio": ls}
def item(stem, right, wrong, en, ru, key, audio=None, text=None, **kw):
    if audio: kw["p"] = sound(audio)
    return mc((text + "\n\n" if text else "") + stem, right, wrong, en, er=ru, key=key + "|" + stem, **kw)

# ---- 1.1, 2.4: what it is about; 2.3: where they are --------------------------------
ABOUT = {k: v for k, v in [x.split("=", 1) for x in """날씨=weather=погода;계절=seasons=времена года;과일=fruit=фрукты;음식=food=еда;운동=sport=спорт;취미=hobby=хобби;직업=job=профессия;가족=family=семья;나라=country=страна;고향=home town=родной город;나이=age=возраст;생일=birthday=день рождения;날짜=date=дата;요일=day of the week=день недели;시간=time=время;약속=an arrangement to meet=договорённость о встрече;방학=school holidays=каникулы;휴가=leave from work=отпуск;여행=travel=путешествие;쇼핑=shopping=покупки;옷=clothes=одежда;신발=shoes=обувь;색=colour=цвет;맛=taste=вкус;값=price=цена;교통=transport=транспорт;집=home=дом;위치=location=расположение;가구=furniture=мебель;공부=studying=учёба;시험=exam=экзамен;책=books=книги;영화=films=кино;음악=music=музыка;선물=presents=подарки;계획=plans=планы;꽃=flowers=цветы;동물=animals=животные;음료수=drinks=напитки;건강=health=здоровье;키=height=рост;이름=names=имена;전화번호=phone number=номер телефона""".split(";")]}
CLOSE = [x.split() for x in """날씨 계절|계절 꽃 운동 여행 취미|과일 음식 맛 쇼핑 값|음식 맛 가족 음료수 쇼핑|운동 취미 요일 건강 주말|취미 음악 영화 운동 요일 시간 가족 음식|직업 가족 계획|가족 집 나이 고향 사진|나라 고향 여행 계획 이름|고향 나이 친구 집 가족|생일 나이 날짜 음식 선물 약속|날짜 시험 요일 방학 계획|요일 날씨 계획|시간 약속 계획 영화|약속 계획 시간 요일|방학 휴가 계획 여행 공부 고향|휴가 가족 계획 건강|여행 교통 계획 취미|쇼핑 옷 신발 선물 값 위치 여행 음식|옷 색 쇼핑 선물 직업 신발 값|색 쇼핑|맛 건강|값 쇼핑 신발|교통 시간 취미 위치 운동|집 가구 위치 가족 계획|위치 건강 집 쇼핑|공부 시험 취미 계획 책|책 취미 공부|영화 음악 취미|음악 취미|선물 가족 꽃 옷 생일|계획 공부 직업 나이|꽃 계절 선물 색|동물 취미 가족|음료수 맛|건강 계획|키 나이 가족""".split("|")]
def apart(w, table):
    """Topics that could also fit are never offered next to the right one."""
    near = {y for g in CLOSE if w in g for y in g}; return [x for x in table if x != w and x not in near]
def about(topic, file, ask, spoken):
    for i, l in enumerate(rows(file)):
        lv, w, text = l.split("|", 2); lv, w, text = int(lv), w.strip(), text.strip(); assert w in ABOUT, w
        def f(R, w=w, text=text):
            en, ru = ABOUT[w].split("="); wrong = R.sample(apart(w, ABOUT), 3)
            if spoken: a, ws = lines(text, R); key = a[0][1] + a[-1][1]; kw = {"audio": a}
            else: t, ws = words(pick(text, R)); key = ko(t); kw = {"text": key}
            return item(ask, w, wrong, f"Key words: {gloss(ws, 0)}. Together they are about {w}, {en}.", f"Ключевые слова: {gloss(ws, 1)}. Вместе они говорят о теме {w}: {ru}.", key, **kw)
        put(topic, f"k{topic.replace('.', '')}_{i}", lv)(f)
about("1.1", "11", "무엇에 대한 이야기입니까?", False)
about("2.4", "24", "무엇에 대해 말하고 있습니까?", True)

PLACE = dict(x.split("=", 1) for x in """식당=a restaurant=ресторан;커피숍=a café=кофейня;은행=a bank=банк;우체국=a post office=почта;약국=a pharmacy=аптека;병원=a hospital=больница;도서관=a library=библиотека;서점=a bookshop=книжный магазин;영화관=a cinema=кинотеатр;미용실=a hair salon=парикмахерская;빵집=a bakery=пекарня;꽃집=a flower shop=цветочный магазин;공항=an airport=аэропорт;기차역=a railway station=вокзал;호텔=a hotel=гостиница;교실=a classroom=класс;미술관=an art gallery=художественная галерея;박물관=a museum=музей;옷 가게=a clothes shop=магазин одежды;신발 가게=a shoe shop=обувной магазин;택시 안=in a taxi=в такси;버스 안=on a bus=в автобусе;공원=a park=парк;수영장=a swimming pool=бассейн;세탁소=a dry cleaner's=химчистка;사진관=a photo studio=фотостудия;문구점=a stationery shop=канцелярский магазин;회사=an office=офис;부동산=an estate agency=агентство недвижимости;여행사=a travel agency=турагентство;노래방=a karaoke room=караоке;동물원=a zoo=зоопарк;놀이공원=an amusement park=парк аттракционов;시장=a market=рынок;운동장=a sports ground=спортивная площадка""".split(";"))
NEAR = [x.split(",") for x in "식당,커피숍,빵집,시장|병원,약국,회사|도서관,서점,교실,미술관|공항,기차역,여행사,호텔,버스 안,택시 안|미술관,박물관|옷 가게,신발 가게,시장,세탁소|공원,동물원,놀이공원,운동장,수영장|은행,회사,부동산,우체국|회사,교실,호텔,문구점|꽃집,공원,시장|호텔,부동산|버스 안,택시 안".split("|")]
for _i, _l in enumerate(rows("23")):
    _lv, _w, _t = _l.split("|", 2)
    def _f(R, w=_w.strip(), text=_t):
        en, ru = PLACE[w].split("="); near = {y for g in NEAR if w in g for y in g}; a, ws = lines(text, R)
        return item("여기는 어디입니까?", w, R.sample([x for x in PLACE if x != w and x not in near], 3), f"Key words: {gloss(ws, 0)}. People say this at {w}: {en}." if not w.endswith("안") else f"Key words: {gloss(ws, 0)}. People say this {en}: {w}.",
                    f"Ключевые слова: {gloss(ws, 1)}. Так говорят здесь: {w}, {ru}.", "".join(x for _, x in a), audio=a)
    put("2.3", f"k23_{_i}", int(_lv))(_f)

# ---- 1.2: the blank ----------------------------------------------------------------
BLANK = "( )에 들어갈 가장 알맞은 것을 고르십시오."
for _i, _l in enumerate(rows("12")):
    _b = bar(_l); assert len(_b) == 6, _l
    def _f(R, b=_b):
        t = ko(pick(b[1], R)); return item(BLANK, b[2], b[3].split("/"), b[4], b[5], t, text=t)
    put("1.2", f"k12_{_i}", int(_b[0]))(_f)

# ---- 2.1: a question and its answer --------------------------------------------------
REPLY = "다음을 듣고 물음에 맞는 대답을 고르십시오."
WH = {k: v.split("=") for k, v in [x.split(":") for x in """언제부터:since when=с каких пор;언제:when=когда;어디에서:where=где;어디로:where to=куда;누구하고 같이:with whom=с кем;누구하고:with whom=с кем;누구한테서:from whom=от кого, у кого;누가:who=кто;왜:why=почему, зачем;어떻게:how=как;뭘 타고:by what transport=на чём;무엇으로:with what=чем;몇 시에:at what time=во сколько;몇 시까지:until what time=до скольких;몇 시부터:from what time=со скольких;얼마나 자주:how often=как часто;얼마나:how much=сколько;얼마에:at what price=по какой цене;몇 번:how many times=сколько раз;일주일에 몇 번:how many times a week=сколько раз в неделю;일주일에 며칠:how many days a week=сколько дней в неделю;하루에 몇 잔:how many cups a day=сколько чашек в день;몇 개:how many=сколько;몇 장:how many (flat things)=сколько (плоских предметов)""".split(";")]}
say = lambda w, t: [[w, t]]
for _i, _l in enumerate(rows("21")):
    _lv, _o, _v, _w = bar(_l); _t = [(a.strip(), b.strip().split(",")) for a, b in [x.split("=") for x in _w.split(";")]]; assert len(_t) == 4 and all(a in WH for a, _ in _t), _l
    def _f(R, o=_o, v=_v, t=_t):
        v = ko(v, True); i = R.randrange(4); wh, ans = t[i]; a = R.choice(ans); q = f"{o} {wh} {v}?"
        wrong = [f"{R.choice(z)} {v}." for j, (_, z) in enumerate(t) if j != i]
        return item(REPLY, f"{a} {v}.", wrong, f"{wh} asks “{WH[wh][0]}”, and only “{a}” answers that.", f"{wh} значит «{WH[wh][1]}», и на это отвечает только «{a}».", q + a, audio=say(R.choice("mf"), q))
    put("2.1", f"k21_{_i}", int(_lv))(_f)
_B = {l[0]: l[1:].strip(" |") for l in rows("21b")}
def _noun(R):
    n = R.choice(_B["N"].split()); y = R.random() < .5; no = [f"아니요, {n}[이] 많아요.", f"네, {n}[이] 없어요.", f"네, {n}[이] 아니에요.", f"아니요, {n}[이] 좋아요."] + ([] if y else [f"아니요, {n}[이에요]."])
    return item(REPLY, ko(f"네, {n}[이에요]." if y else f"아니요, {n}[이] 아니에요."), [ko(x) for x in R.sample(no, 3)], "“네” goes with 이에요/예요, and “아니요” goes with 이/가 아니에요.", "С «네» говорят 이에요/예요, а с «아니요» — 이/가 아니에요.", n + str(y), audio=say(R.choice("mf"), ko(f"{n}[이에요]?")))
def _have(R):
    n = R.choice(_B["I"].split()); y = R.random() < .5; no = [f"네, {n}[이] 아니에요.", f"아니요, {n}[이에요].", f"네, {n}[이] 없어요.", f"아니요, {n}[이] 있어요."]
    return item(REPLY, ko(f"네, {n}[이] 있어요." if y else f"아니요, {n}[이] 없어요."), [ko(x) for x in R.sample(no, 3)], "있어요? asks whether there is one. The answer is “네, … 있어요” or “아니요, … 없어요”.", "있어요? спрашивает, есть ли это. Отвечают «네, … 있어요» или «아니요, … 없어요».", n + str(y), audio=say(R.choice("mf"), ko(f"{n}[이] 있어요?")))
def _adj(R):
    n, a, b = R.choice([x.strip().split(":") for x in _B["A"].split(";")]); A, Z = [ko(f"<{x} p>", True) for x in (a, b)]; a, b = (a, b) if R.random() < .5 else (b, a); A, Z = [ko(f"<{x} p>", True) for x in (a, b)]; y = R.random() < .5
    return item(REPLY, f"네, {A}." if y else f"아니요, {Z}.", [f"네, {Z}.", f"아니요, {A}.", ko(f"네, {n[:-1]}[이에요].")], f"{a} and {b} are opposites. “네” repeats the word of the question, “아니요” takes the opposite.", f"{a} и {b} это противоположности. «네» повторяет слово из вопроса, «아니요» требует противоположного.", n + A + str(y), audio=say(R.choice("mf"), f"{n} {A}?"))
def _verb(R):
    n, v = R.choice([x.strip().split(":") for x in _B["V"].split(";")]); V = ko(f"<{v} p>", True); y = R.random() < .5; o = ko(f"{n}[을]")
    return item(REPLY, f"네, {o} {V}." if y else f"아니요, {o} 안 {V}.", [ko(x) for x in R.sample([f"네, {n}[이에요].", f"아니요, {n}[이] 좋아요.", f"네, {n}[이] 아니에요.", f"아니요, {n}[이] 있어요."], 3)], f"The question asks about an action, {v}. The answer repeats the verb; 안 makes it negative.", f"Вопрос о действии {v}. В ответе повторяют глагол, а 안 делает его отрицательным.", n + str(y), audio=say(R.choice("mf"), f"{o} {V}?"))
for _n, _lv, _g in (("noun", 1, _noun), ("have", 1, _have), ("adj", 1, _adj), ("verb", 1, _verb)):
    for _j in "ab": put("2.1", f"k21_{_n}{_j}", _lv)(_g)

# ---- 2.2: the natural reply ------------------------------------------------------------
for _i, _l in enumerate(rows("22")):
    _b = bar(_l); assert len(_b) == 6, _l
    def _f(R, b=_b):
        t = ko(pick(b[1], R), True); a = ko(pick(b[2], R), True); return item("다음을 듣고 이어지는 말을 고르십시오.", a, R.sample([x if x[-1] in ".?" else x + "." for x in b[3].split("/")], 3), b[4], b[5], t, audio=say(R.choice("mf"), t))
    put("2.2", f"k22_{_i}", int(_b[0]))(_f)

# ---- texts and dialogues written as frames (see topik-25.txt) ----------------------------
STEM = {"S": ("다음을 듣고 대화 내용과 같은 것을 고르십시오.", "다음의 내용과 같은 것을 고르십시오."), "N": ("", "다음을 읽고 맞지 않는 것을 고르십시오."), "B": ("", "㉠에 들어갈 가장 알맞은 말을 고르십시오.")}
def frames(file):
    out = []
    for l in rows(file):
        h, _, r = l.partition(" "); r = r.strip()
        if h == "@": n, lv = r.rsplit(" ", 1); out.append({"id": n, "lv": int(lv), "slots": [], "text": [], "qs": []}); continue
        f = out[-1]
        if h in "=&":
            n, *v = bar(r); v = [[tuple(y.strip().split("^")) for y in (x.split(" ; ") if h == "&" else [x])] for x in v]; n = n.split(); assert all(len(x) == len(n) for x in v), l; f["slots"].append((n, v))
        elif h in ("f:", "m:", "T"): assert not f["qs"], l; f["text"].append(l if h != "T" else r)
        elif re.fullmatch(r"Q[123]", h): f["qs"].append({"lv": int(h[1]), "stem": r, "+": [], "-": []})
        elif h in "+-!":
            if not f["qs"]: f["qs"].append({"lv": f["lv"], "stem": "S", "+": [], "-": []})
            q = f["qs"][-1]
            if h == "+": b = bar(r); assert len(b) == 3, l; assert q["stem"] == "N" or b[1] and b[2], l; q["+"].append(b)
            else: q["-"].append(r)
        else: raise ValueError(l)
    for f in out:
        names = {n for ns, _ in f["slots"] for n in ns}; body = " ".join(f["text"] + [x for q in f["qs"] for y in q["+"] for x in y] + [x for q in f["qs"] for x in q["-"]])
        for n in names: assert "{" + n in body, (file, f["id"], "unused", n)
        for q in f["qs"]: assert q["+"] and len(q["-"]) >= 3 or q["stem"] == "N", (f["id"], q)
    assert len({f["id"] for f in out}) == len(out), file
    return out
def scene(f, R):
    """One variant of a frame: a function that fills in the slots."""
    at = {}
    for ns, v in f["slots"]:
        k = R.randrange(len(v)); j = R.choice([x for x in range(len(v)) if x != k] or [k])
        for i, n in enumerate(ns): at[n] = v[k][i]; at[n + "!"] = v[j][i]
    def g(s):
        def r(m):
            n, lg = m[1], m[2]; x = at[n + (m[3] or "")]; return x[{"en": 1, "ru": 2}[lg]] if lg else x[0]
        for _ in range(2): s = re.sub(r"\{([a-z]+[0-9]?)(?:\.(en|ru))?(!)?\}", r, s)
        return s
    return g
up = lambda s: s[0].upper() + s[1:]
def passage(f, g, R):
    talk = f["text"][0][1] == ":"; t = [pick(g(x), R) for x in f["text"]]
    return sound([[x[0], ko(x[2:].strip(), True)] for x in t]) if talk else {"title": "", "text": ko("\n".join(t))}
def ask(f, q, g, p, R, only=None):
    """A question on the passage; with N the wrong statement is the answer."""
    talk = "audio" in p; stem = ko(g(STEM[q["stem"]][0 if talk else 1] if q["stem"] in STEM else q["stem"]), talk and False)
    i = R.randrange(len(q["+"])) if q["stem"] != "N" else 0; fix = lambda s: ko(g(s)); right, en, ru = q["+"][i]
    if q["stem"] == "N":
        bad = R.choice(q["-"]).split("|"); assert len(bad) == 3, bad; right, en, ru = [x.strip() for x in bad]; wrong = R.sample([x[0] for x in q["+"]], 3)
    else: wrong = R.sample(q["-"], min(len(q["-"]), 3))
    right = fix(right); wrong = [fix(x) for x in wrong]
    if right in wrong or len(set(wrong)) < 3: return None
    return mc(stem, right, wrong, up(ko(g(en))), er=re.sub(r"(?<=\d),(?=\d{3})", "\u202f", up(ko(g(ru)))), key=f"{f['id']}|{stem}|{right}|{i}" + (g("{%s}" % f["slots"][0][0][0]) if q["stem"] == "N" else "" if "{" in q["+"][i][0] else str(seed(text_of(p)) % 2)), p=p)
text_of = lambda p: p["text"] or "".join(x for _, x in p["audio"])
FR, SPLIT = {}, {}
def framed(topic, file, split=0):
    FR[topic] = frames(file); SPLIT[topic] = split
    for f in FR[topic]:
        for j, q in enumerate(f["qs"]):
            def _f(R, f=f, q=q):
                g = scene(f, R); p = passage(f, g, R)
                if split and seed(text_of(p)) % split == 0: return None   # these variants wait for the mock tests
                return ask(f, q, g, p, R)
            put(topic, f"k{topic.replace('.', '')}_{f['id']}_{j}", q["lv"])(_f)
framed("2.5", "25")
framed("1.3", "13")
framed("1.4", "14")

# ---- 1.6: four sentences in the right order ------------------------------------------------
ORDER = "다음을 순서대로 맞게 나열한 것을 고르십시오."
for _i, _l in enumerate(rows("16")):
    _b = bar(_l); assert len(_b) == 7, _l
    def _f(R, b=_b):
        ss = [ko(x) for x in pick("|".join(b[1:5]), R).split("|")]; lab = list(range(4)); R.shuffle(lab)   # lab[i]: the letter of sentence i
        if lab == [0, 1, 2, 3]: return None
        show = [None] * 4
        for i, x in enumerate(ss): show[lab[i]] = x
        name = lambda o: "-".join(f"({'가나다라'[lab[i]]})" for i in o)
        bad = R.sample([(0, 2, 1, 3), (0, 1, 3, 2), (0, 3, 1, 2), (1, 0, 2, 3), (0, 2, 3, 1), (2, 0, 1, 3), (1, 2, 0, 3)], 3)
        return item(ORDER, name(range(4)), [name(o) for o in bad], b[5], b[6], "|".join(ss), text="\n".join(f"({'가나다라'[j]}) {x}" for j, x in enumerate(show)))
    put("1.6", f"k16_{_i}", int(_b[0]))(_f)

# ---- 1.5, 2.6: the main idea, one list of themes for reading and for listening ----------------
def theme(l):
    b = bar(l); assert len(b) == 8 and len(b[3].split("/")) == 4 and len(b[5].split("/")) == 3, l; return b
for _i, _l in enumerate(rows("main")):
    _b = theme(_l)
    def _read(R, b=_b):
        why = R.sample(b[5].split("/"), 2); t = ko(f"{b[1]}. {why[0]}. " + R.choice(["그리고", "또"]) + f" {why[1]}.")
        return item("다음을 읽고 중심 생각을 고르십시오.", b[2] + ".", [x + "." for x in R.sample(b[3].split("/"), 3)], f"Both reasons support one thought: {b[6]}. The other options are not what the writer wants to say.", f"Обе причины поддерживают одну мысль: {b[7]}. Остальные варианты автор не доказывает.", t, text=t)
    def _hear(R, b=_b):
        a, c = R.sample("mf", 2); who = {"m": "남자", "f": "여자"}[a]; why = R.sample(b[5].split("/"), 2)
        line = b[4] + ("?" if re.search(r"(않아요|안 돼요|있어요|올라가요)$", b[4]) else "."); start = R.choice(["글쎄요. ", "음, "]) if line[-1] == "?" else R.choice(["그래요? ", "음, "])
        au = [[c, line], [a, ko(f"{start}{b[1]}. {why[0]}. " + R.choice(["그리고", "또"]) + f" {why[1]}.", True)]]
        return item(f"다음을 듣고 {who}의 중심 생각을 고르십시오.", b[2] + ".", [x + "." for x in R.sample(b[3].split("/"), 3)], f"The {'man' if a == 'm' else 'woman'} gives two reasons for one thought: {b[6]}.", f"{'Мужчина' if a == 'm' else 'Женщина'} приводит две причины одной мысли: {b[7]}.", "".join(x for _, x in au), audio=au)
    put("1.5", f"k15_{_i}", int(_b[0]))(_read); put("2.6", f"k26_{_i}", int(_b[0]))(_hear)
framed("1.7", "17", 2)
framed("2.7", "27", 3)

# ---- mock tests: 30 listening and 40 reading questions, as in the paper test ------------------
LISTEN = {"2.1": 4, "2.2": 2, "2.3": 4, "2.4": 4, "2.5": 7, "2.6": 3}
READING = {"1.1": 3, "1.2": 6, "1.3": 3, "1.4": 3, "1.5": 3, "1.6": 2}
SEEN = {}
def long_part(topic, k, R, lv, n):
    """k texts with two questions each. Frames take turns, and no text comes twice in ten mocks."""
    seen = SEEN.setdefault(topic, {"frame": {}, "text": set()}) if n > 1 else SEEN.update({topic: {"frame": {}, "text": set()}}) or SEEN[topic]
    out = []
    for f in sorted(FR[topic], key=lambda f: seen["frame"].get(f["id"], 0) + 1.5 * abs(f["lv"] - lv) + R.random() / 2):
        if len(out) == k: break
        for _ in range(200):
            g = scene(f, R); p = passage(f, g, R); t = text_of(p)
            if t in seen["text"] or seed(t) % SPLIT[topic]: continue
            two = sorted(R.sample(range(len(f["qs"])), 2)); raw = [ask(f, f["qs"][j], g, p, R) for j in two]
            if None in raw: continue
            q = [build(x, 0, R) for x in raw]
            if None in q: continue
            seen["text"].add(t); seen["frame"][f["id"]] = seen["frame"].get(f["id"], 0) + 1
            out.append([{"f": f"k{topic.replace('.', '')}_{f['id']}_{j}", "i": f"m{n}", "t": topic, "d": f["qs"][j]["lv"], "q": {0: x}} for j, x in zip(two, q)]); break
    assert len(out) == k, (topic, n, len(out)); out.sort(key=lambda x: x[0]["d"] + x[1]["d"])
    return [q for x in out for q in x]
def short_part(k, weights, pick, slots):
    """The single questions; two questions of one test never share a frame."""
    out, seen = [], set(); frame = lambda f: re.sub(r"_\d+$", "", f) if f.split("_")[0] in ("k25", "k13", "k14") else f
    for q in slots(k, weights):
        if frame(q["f"]) in seen:
            new = [x for x in PLAN[q["t"]] if frame(x) not in seen]
            q = pick([x for x in new if T[x][1] == q["d"]], q["t"]) or pick(new, q["t"]) or q
        seen.add(frame(q["f"])); out.append(q)
    return sorted(out, key=lambda q: (q["t"], q["d"]))
def mock_listening(R, lv, pick, slots, n): return short_part(24, LISTEN, pick, slots) + long_part("2.7", 3, R, lv, n)
def mock_reading(R, lv, pick, slots, n): return short_part(20, READING, pick, slots) + long_part("1.7", 10, R, lv, n)
