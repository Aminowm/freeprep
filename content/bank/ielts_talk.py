"""IELTS writing and speaking: tables with computed answers, essay skeletons, speaking cards with sample answers."""
import random, re
from .core import mc, gap, fixed, openq, build, seed
from .ielts import put, bar, up, DIR

# ---- writing, task 1: tables ---------------------------------------------
# title of the table, what one figure is ("the share of people who ..."), unit, total (100 if the rows add up), rows, two years
TABLES = [
 ("How the people of one town travelled to work", "the share of people who travelled {}", "%", 100, ["by car", "by bus", "by bicycle", "on foot"], "ways of travelling to work", ["cars", "buses", "bicycles", "walking"]),
 ("Where the electricity of one island came from", "the share of electricity from {}", "%", 100, ["coal", "gas", "wind", "the sun"], "sources of electricity", ["coal", "gas", "wind", "the sun"]),
 ("How the households of one country spent their money", "the share of money spent on {}", "%", 100, ["food", "housing", "transport", "leisure"], "areas of spending", ["food", "housing", "transport", "leisure"]),
 ("What the students of one college studied", "the share of students who chose {}", "%", 100, ["engineering", "medicine", "languages", "law"], "subjects", ["engineering", "medicine", "languages", "law"]),
 ("How one region used its water", "the share of water used by {}", "%", 100, ["farms", "factories", "households", "power stations"], "groups of users", ["farms", "factories", "households", "power stations"]),
 ("Where the visitors of one country came from", "the share of visitors from {}", "%", 100, ["Asia", "Europe", "North America", "Africa"], "regions", ["Asia", "Europe", "North America", "Africa"]),
 ("What one town did with its waste", "the share of waste that was {}", "%", 100, ["burned", "recycled", "composted", "buried"], "methods of treating waste", ["burning", "recycling", "composting", "burying"]),
 ("How people in one country heard the news", "the share of people who got the news from {}", "%", 100, ["newspapers", "television", "the radio", "other people"], "sources of news", ["newspapers", "television", "the radio", "other people"]),
 ("Visitors to four museums in one city", "the number of visitors to {}", "thousand", 0, ["the Art Museum", "the Science Museum", "the Toy Museum", "the Sea Museum"], "museums", ["the Art Museum", "the Science Museum", "the Toy Museum", "the Sea Museum"]),
 ("Books borrowed from one library", "the number of {} borrowed", "thousand", 0, ["novels", "children's books", "travel guides", "textbooks"], "kinds of book", ["novels", "children's books", "travel guides", "textbooks"]),
 ("What the households of one country owned", "the share of households with {}", "%", 0, ["a car", "a garden", "a dishwasher", "a piano"], "household possessions", ["cars", "gardens", "dishwashers", "pianos"]),
 ("Members of four sports clubs in one city", "the number of members of {}", "hundred", 0, ["the swimming club", "the tennis club", "the running club", "the chess club"], "clubs", ["the swimming club", "the tennis club", "the running club", "the chess club"]),
 ("Passengers at four stations", "the number of passengers at {}", "thousand", 0, ["North Station", "South Station", "East Station", "West Station"], "stations", ["North Station", "South Station", "East Station", "West Station"]),
 ("Teenagers who did four activities every week", "the share of teenagers who {} every week", "%", 0, ["played sport", "read a book", "played music", "met their friends"], "activities", ["sport", "reading", "music", "meeting friends"]),
]
YEARS = [(1990, 2020), (1995, 2015), (2000, 2020), (2000, 2025), (2005, 2025), (2010, 2025)]
TASK1 = "Spend about 20 minutes on this task. Write at least 150 words."
def table(R, k=None):
    """Two columns of figures with at least one clear rise and one clear fall."""
    title, fig, unit, total, rows, kind, short = TABLES[R.randrange(len(TABLES)) if k is None else k]; y = R.choice(YEARS)
    while True:
        if total:
            cut = lambda: [b - a for a, b in zip([0] + c, c + [100])] if (c := sorted(R.sample(range(6, 95), 3))) else 0
            a, b = cut(), cut()
        else: a, b = [[R.randint(8, 88) for _ in range(4)] for _ in "ab"]
        df = [v - u for u, v in zip(a, b)]
        if min(a + b) < 5 or len(set(a)) < 4 or len(set(b)) < 4 or any(u == v for u, v in zip(a, b)): continue
        if sum(x > 5 for x in df) < 1 or sum(x < -5 for x in df) < 1 or min(abs(p - q) for c in (a, b) for i, p in enumerate(c) for q in c[:i]) < 2: continue
        if any(2 < abs(x) < 6 for x in df): continue
        return dict(title=title, fig=lambda i: fig.format(rows[i]), unit=unit, total=total, rows=rows, kind=kind, short=short, y=y, a=a, b=b, df=df)
def num(t, v): return f"{v}%" if t["unit"] == "%" else f"{v},000" if t["unit"] == "thousand" else f"{v}00" if v < 10 else f"{v * 100:,}"
def show(t):
    y = t["y"]; return f"**{t['title']}, {y[0]} and {y[1]}**\n\n| | {y[0]} | {y[1]} |\n|---|---|---|\n" + "\n".join(f"| {up(r)} | {num(t, u)} | {num(t, v)} |" for r, u, v in zip(t["rows"], t["a"], t["b"]))
def tkey(t, *more): return "|".join(map(str, [t["title"], t["a"], t["b"], *more]))
def word(x): return ("rose" if x > 0 else "fell") + (" sharply" if abs(x) >= 20 else " slightly" if abs(x) <= 2 else "")
def facts(t, R):
    """True and false sentences about the table."""
    a, b, df, y, good, bad = t["a"], t["b"], t["df"], t["y"], [], []
    hi, lo = [c.index(max(c)) for c in (a, b)], [c.index(min(c)) for c in (a, b)]; F = lambda i: up(t["fig"](i))
    for i in range(4):
        w, x = ("rose", "fell") if df[i] > 0 else ("fell", "rose")
        good.append(f"{F(i)} {w} from {num(t, a[i])} to {num(t, b[i])}."); bad += [f"{F(i)} {x} from {num(t, b[i])} to {num(t, a[i])}.", f"{F(i)} {w} by {num(t, b[i])}." if b[i] != abs(df[i]) and abs(abs(df[i]) * 100 / a[i] - b[i]) > 8 else None]
        for c, yy in ((a, y[0]), (b, y[1])):
            for j in range(4):
                if i != j: (good if c[i] > c[j] else bad).append(f"In {yy}, {t['fig'](i)} was higher than {t['fig'](j)}.")
    for c, yy, h, l in ((a, y[0], hi[0], lo[0]), (b, y[1], hi[1], lo[1])):
        for i in range(4):
            (good if i == h else bad).append(f"In {yy}, {t['fig'](i)} was the highest of the four figures."); (good if i == l else bad).append(f"In {yy}, {t['fig'](i)} was the lowest of the four figures.")
    return good, [x for x in bad if x]
def overall(t):
    """An overview without figures, and one with the trends the wrong way round."""
    sh = t["short"]; u, dn = [i for i in range(4) if t["df"][i] > 0], [i for i in range(4) if t["df"][i] < 0]; names = lambda ix: ", ".join(sh[i] for i in ix[:-1]) + (" and " if len(ix) > 1 else "") + sh[ix[-1]]
    h = [c.index(max(c)) for c in (t["a"], t["b"])]; fig = lambda ix: "the figures for" if len(ix) > 1 else "the figure for"; that = lambda ix: "those for" if len(ix) > 1 else "that for"
    lead = f"{sh[h[0]]} had the highest figure in both years" if h[0] == h[1] else f"{sh[h[1]]} replaced {sh[h[0]]} at the top of the table"
    return tuple(f"Overall, {fig(x)} {names(x)} rose, while {that(y)} {names(y)} fell, and {lead}." for x, y in ((u, dn), (dn, u)))
OPINION = ["People clearly did not think enough about the future.", "I think that this is a very positive development for everybody.", "The government should do something about these figures as soon as possible.", "Everybody knows that such changes are typical of modern life."]

@put("3.1", "w_true", 2)
def _(R):
    t = table(R); g, b = facts(t, R); r = R.choice(g); return mc(f"{show(t)}\n\nWhich sentence describes the table correctly?", r, R.sample(b, 3), "Compare the two columns: only this sentence agrees with the figures. In the others the direction, the comparison or the size of the change is wrong.", er="Сравните столбцы: с цифрами совпадает только это предложение. В остальных неверны направление, сравнение или размер изменения.", key=tkey(t, "true"))
@put("3.1", "w_false", 2)
def _(R):
    t = table(R); g, b = facts(t, R); r = R.choice(b); return mc(f"{show(t)}\n\nWhich sentence does **not** agree with the table?", r, R.sample(g, 3), "The other three sentences agree with the figures. This one does not.", er="Остальные три предложения совпадают с цифрами, а это нет.", key=tkey(t, "false"))
@put("3.1", "w_over", 3)
def _(R):
    t = table(R); g, b = overall(t); i = R.randrange(4)
    return mc(f"{show(t)}\n\nWhich sentence is the best overview for a report about this table?", g, [b, f"In {t['y'][0]}, {t['fig'](i)} was {num(t, t['a'][i])}.", R.choice(OPINION)], "An overview names the main trends without exact figures. One of the other sentences gives a single detail, one gives an opinion, and one has the trends the wrong way round.", er="Обзор называет главные тенденции без точных цифр. Остальные: одна деталь, личное мнение и перепутанные тенденции.", key=tkey(t, "over"))
@put("3.1", "w_verb", 1)
def _(R):
    t = table(R); i = R.randrange(4); x = t["df"][i]; r = word(x); o = word(-x)
    if r in ("rose", "fell"): bad = [o, "remained the same", o + " slightly"]
    else: bad = [o, "remained the same", r.split()[0] + (" slightly" if "sharply" in r else " sharply")]
    return mc(f"{show(t)}\n\nComplete the sentence. Between {t['y'][0]} and {t['y'][1]}, {t['fig'](i)} ______.", r, bad, f"The figure changed from {num(t, t['a'][i])} to {num(t, t['b'][i])}.", er=f"Показатель изменился с {num(t, t['a'][i])} до {num(t, t['b'][i])}.", key=tkey(t, "verb", i))
@put("3.1", "w_points", 2)
def _(R):
    t = table(R)
    if t["unit"] != "%": return None
    i = R.randrange(4); x = t["df"][i]
    return gap(f"{show(t)}\n\nComplete the sentence with a number. {up(t['fig'](i))} {'rose' if x > 0 else 'fell'} by ______ percentage points.", [str(abs(x))], f"{max(t['a'][i], t['b'][i])} − {min(t['a'][i], t['b'][i])} = {abs(x)}. The difference between two percentages is given in percentage points, not in per cent.", er=f"{max(t['a'][i], t['b'][i])} − {min(t['a'][i], t['b'][i])} = {abs(x)}. Разность процентов измеряют в процентных пунктах, а не в процентах.", key=tkey(t, "points", i))
@put("3.1", "w_times", 2)
def _(R):
    t = table(R, R.choice([8, 9, 11, 12])); i = R.randrange(4); k, w, ru = R.choice([(2, "doubled", "вдвое больше"), (3, "trebled", "втрое больше"), (.5, "halved", "вдвое меньше"), (4, "increased fourfold", "вчетверо больше")]); a = R.randint(6, 22) * (2 if k == .5 else 1); b = int(a * k); t["a"][i], t["b"][i] = a, b; t["df"][i] = b - a
    if len(set(t["a"])) < 4 or len(set(t["b"])) < 4: return None
    return mc(f"{show(t)}\n\nComplete the sentence. Between {t['y'][0]} and {t['y'][1]}, {t['fig'](i)} ______.", w, [z for z in ("doubled", "trebled", "halved", "increased fourfold") if z != w], f"The figure changed from {num(t, a)} to {num(t, b)}.", er=f"Было {num(t, a)}, стало {num(t, b)}: {ru}.", key=tkey(t, "times", i))
PREP = [("rose ______ {a} to {b}", "from", "“From … to …” names the start and the end.", "From … to … называет начало и конец."), ("rose from {a} ______ {b}", "to", "“From … to …” names the start and the end.", "From … to … называет начало и конец."), ("rose ______ {d}, from {a} to {b}", "by", "“By” gives the size of the change.", "By показывает, на сколько изменился показатель."), ("stood ______ {a} at the beginning of the period", "at", "A level “stands at” a figure.", "Уровень «stands at» какое-то число."), ("reached a peak ______ {b}", "of", "The phrase is “a peak of”.", "Устойчивое выражение: a peak of."), ("showed an increase ______ {d}", "of", "The noun “increase” takes “of” before a figure.", "После существительного increase перед числом стоит of.")]
@put("3.1", "w_prep", 1)
def _(R):
    title, fig, unit, total, rows, kind, _s = R.choice(TABLES); f, r, en, ru = R.choice(PREP); a = R.randint(10, 50); b = a + R.randint(8, 40); i = R.randrange(4); t = dict(unit=unit); n = lambda v: num(t, v)
    s = f.format(a=n(a), b=n(b), d=f"{b - a} percentage points" if unit == "%" else n(b - a))
    return mc(f"Choose the right word. {up(fig.format(rows[i]))} {s}.", r, R.sample([x for x in ("from", "to", "by", "at", "of", "in", "on") if x != r and not (r == "of" and x in ("at", "to")) and not (r == "at" and x == "in") and not (r == "by" and x in ("to", "from", "at")) and not (r == "to" and x == "by")], 3), en, er=ru, key=f"prep|{f}|{fig}|{i}|{a}|{b}")
@put("3.1", "w_same", 1)
def _(R):
    title, fig, unit, total, rows, kind, _s = R.choice(TABLES); x = fig.format(R.choice(rows)); adj, adv = R.choice([("sharp", "sharply"), ("slight", "slightly"), ("steady", "steadily"), ("gradual", "gradually"), ("dramatic", "dramatically"), ("rapid", "rapidly")]); noun, verb, o = R.choice([("rise", "rose", "fell"), ("fall", "fell", "rose"), ("increase", "increased", "decreased"), ("decrease", "decreased", "increased"), ("decline", "declined", "increased")])
    far = {"sharp": "slightly", "slight": "sharply", "steady": "suddenly", "gradual": "suddenly", "dramatic": "slightly", "rapid": "slowly"}[adj]
    return mc(f"Which sentence means the same?\n\n**There was a {adj} {noun} in {x}.**".replace("a increase", "an increase"), f"{up(x)} {verb} {adv}.", [f"{up(x)} {o} {adv}.", f"{up(x)} {verb} {far}.", f"{up(x)} remained {'almost ' if adj == 'slight' else ''}unchanged."], f"The noun “{noun}” becomes the verb “{verb}”, and the adjective “{adj}” becomes the adverb “{adv}”. Using both forms makes a report less repetitive.", er=f"Существительное {noun} превращается в глагол {verb}, прилагательное {adj} — в наречие {adv}. Чередуйте обе формы, чтобы не повторяться.", key=f"same|{x}|{adj}|{noun}")
# Processes: title | step: subject | verb | right passive | rest of the sentence
PROC = [
 ("How paper is recycled", [("Old newspapers", "collect", "are collected", "from houses and offices"), ("The paper", "sort", "is sorted", "by hand"), ("It", "mix", "is mixed", "with warm water"), ("The ink", "remove", "is removed", "with soap"), ("The wet mass", "press", "is pressed", "into thin sheets"), ("The sheets", "dry", "are dried", "between hot rollers")]),
 ("How tea is produced", [("The young leaves", "pick", "are picked", "early in the morning"), ("The leaves", "spread", "are spread", "on long tables"), ("They", "roll", "are rolled", "by a machine"), ("The leaves", "leave", "are left", "in a warm room until they turn brown"), ("They", "heat", "are heated", "to stop the process"), ("The tea", "pack", "is packed", "into boxes")]),
 ("How bricks are made", [("Clay", "dig", "is dug", "out of the ground"), ("The clay", "break", "is broken", "into small pieces"), ("Sand and water", "add", "are added", "to the clay"), ("The mixture", "cut", "is cut", "into blocks with a wire"), ("The blocks", "put", "are put", "into an oven for three days"), ("The bricks", "cool", "are cooled", "in a separate room")]),
 ("How olive oil is made", [("The olives", "shake", "are shaken", "from the trees into nets"), ("The olives", "wash", "are washed", "in cold water"), ("They", "grind", "are ground", "into a thick paste"), ("The paste", "stir", "is stirred", "for half an hour"), ("The oil", "separate", "is separated", "from the water"), ("The oil", "keep", "is kept", "in dark bottles")]),
 ("How a book reaches the reader", [("The text", "write", "is written", "by the author"), ("The text", "correct", "is corrected", "by an editor"), ("A cover", "design", "is designed", "by an artist"), ("The pages", "print", "are printed", "on large sheets"), ("The sheets", "fold", "are folded", "and sewn together"), ("The books", "send", "are sent", "to the shops")]),
 ("How chocolate is produced", [("The cocoa fruits", "cut", "are cut", "from the trees"), ("The beans", "take", "are taken", "out of the fruits"), ("They", "dry", "are dried", "in the sun for a week"), ("The beans", "roast", "are roasted", "at a low temperature"), ("Sugar and milk", "add", "are added", "to the paste"), ("The chocolate", "pour", "is poured", "into forms")]),
 ("How clean water reaches a town", [("Water", "pump", "is pumped", "from a river into a tank"), ("Large objects", "hold", "are held", "back by a metal screen"), ("The water", "pass", "is passed", "through a layer of sand"), ("Chemicals", "use", "are used", "to kill bacteria"), ("The clean water", "store", "is stored", "in a tower"), ("It", "carry", "is carried", "to the houses through pipes")]),
]
for _p, (_title, _steps) in enumerate(PROC):
    for _s in range(6):
        @put("3.1", f"w_proc_{_p}_{_s}", 1 + (_s % 3 == 0))
        def _(R, title=_title, steps=_steps, s=_s):
            sub, v, ok, rest = steps[s]
            return gap(f"**{title}**, step {s + 1} of 6. Complete the sentence with the correct passive form of the verb.\n\n{sub} ______ (**{v}**) {rest}.", [ok], f"{sub} {ok} {rest}. In the description of a process the person is not important, so the present passive is used: am, is or are and the third form of the verb.", er=f"{sub} {ok} {rest}. При описании процесса неважно, кто действует, поэтому нужен пассив настоящего времени: is или are и третья форма глагола.", key=f"proc|{title}|{s}")
POINTS1 = ["The first paragraph says what the table shows, in my own words", "There is a clear overview with the main trends and no detailed numbers", "I compared figures instead of listing them one by one", "Every number is correct", "I wrote at least 150 words"]
def report(t):
    """A model answer computed from the table."""
    y, a, b, df = t["y"], t["a"], t["b"], t["df"]; n = lambda v: num(t, v); F = t["fig"]; order = sorted(range(4), key=lambda i: -a[i]); last = sorted(range(4), key=lambda i: -b[i]); ups = sorted((i for i in range(4) if df[i] > 0), key=lambda i: -df[i]); dns = sorted((i for i in range(4) if df[i] < 0), key=lambda i: df[i])
    sh = t["short"]; fs = lambda i: "the figure for " + sh[i]
    def moves(ix, v):
        i = ix[0]; s = f"The most noticeable {'rise' if v == 'rose' else 'fall'} was in {F(i)}, which {v} from {n(a[i])} to {n(b[i])}." if len(ix) > 1 else f"{up(F(i))} {word(df[i])}, from {n(a[i])} to {n(b[i])}."
        if len(ix) > 1: j = ix[1]; s += f" {up(fs(j))} also {word(df[j])}, from {n(a[j])} to {n(b[j])}."
        if len(ix) > 2: j = ix[2]; s += f" The smallest of these changes was for {sh[j]}, from {n(a[j])} to {n(b[j])}."
        return s
    first = f"In {y[0]}, {F(order[0])} was the highest, at {n(a[order[0]])}, followed by {fs(order[1])}, at {n(a[order[1]])}. {up(fs(order[3]))} was the lowest, at only {n(a[order[3]])}."
    gap_ = (max(b) - min(b)) - (max(a) - min(a))
    end = f"By {y[1]}, {sh[last[0]]} stood at the top of the table with {n(b[last[0]])}, and {sh[last[3]]} at the bottom with {n(b[last[3]])}. The gap between the highest and the lowest figure had {'widened' if gap_ > 0 else 'narrowed' if gap_ < 0 else 'not changed'}."
    return f"The table compares four {t['kind']} in {y[0]} and {y[1]}.\n\n{overall(t)[0]}\n\n{first} {moves(ups, 'rose')}\n\n{'The other figures moved' if len(dns) > 1 else 'The remaining figure moved'} in the opposite direction. {moves(dns, 'fell')} {end}"
def task1(R, k=None):
    t = table(R, k); return openq(f"{TASK1}\n\nThe table below gives information about four {t['kind']}. Summarise it by selecting and reporting the main features, and make comparisons where relevant.\n\n{show(t)}", report(t), POINTS1, key="open|" + t["title"])
for _k in range(len(TABLES)):
    @put("3.1", f"w_open_{_k}", 3)
    def _(R, k=_k): return task1(R, k)

# ---- writing, task 2 ------------------------------------------------------
def essays():
    out, mock = [], False
    for l in (DIR / "ielts-essay.txt").read_text().splitlines():
        if "only in mock tests" in l: mock = True
        if not l.strip() or l[0] == "#": continue
        h, r = l[0], l[2:]
        if h == "t": k, q = bar(r); out.append({"k": k, "q": q, "mock": mock})
        elif h in "12": b = bar(r); out[-1][h] = b[:2]; out[-1]["x" + h] = b[2:]
        elif h == "w": out[-1]["w"] = bar(r)
        else: out[-1][h] = r.strip()
    for e in out: assert set("v12c") <= set(e) and (e["mock"] or len(e["w"]) == 3 == len(e["x1"])), e["q"]
    return out
ESSAYS = essays(); KIND = {"agree": "To say how far I agree with one opinion", "both": "To present two opinions and to give my own", "problem": "To name causes or problems and to suggest solutions", "outweigh": "To decide whether the positive sides are greater than the negative ones"}
POINTS2 = ["My opinion is clear in the first paragraph and stays the same to the end", "Every paragraph has one main idea", "Every idea has a reason or an example", "I answered all parts of the question", "I wrote at least 250 words"]
def task2(e, ready=True):
    plan = f"This is a skeleton of a good answer. It is shorter than 250 words: in a complete essay every paragraph gets one more reason or example.\n\n**Introduction.** {e['v']}\n\n**First idea.** {e['1'][0]} {e['1'][1]}\n\n**Second idea.** {e['2'][0]} {e['2'][1]}\n\n**Conclusion.** {e['c']}"
    return openq(f"Spend about 40 minutes on this task. Write at least 250 words.\n\n{e['q']}\n\nGive reasons for your answer and include examples from your own knowledge or experience.", plan, POINTS2, key="essay|" + e["q"])
LINKS = [bar(l) for l in (DIR / "ielts-link.txt").read_text().splitlines() if l.strip() and l[0] != "#"]
_mine = [e for e in ESSAYS if not e["mock"]]
for _j in range(max(len(LINKS), len(_mine))):
    if _j < len(LINKS):
        @put("3.2", f"w2_link_{_j}", 1 + _j % 2)
        def _(R, b=LINKS[_j]): return mc("Complete the sentence.\n\n" + b[0].replace("___", "______"), b[1], b[2:5], b[5], er=b[6], once=1)
    if _j < len(_mine):
        _e = _mine[_j]
        @put("3.2", f"w2_thesis_{_j}", 2)
        def _(R, e=_e): return mc(f"{e['q']}\n\nWhich sentence is the best thesis statement?", e["v"], e["w"], "A thesis answers the question and says why. The other sentences only repeat the topic or say nothing that a reader could argue with.", er="Тезис отвечает на вопрос и называет причину. Остальные предложения только повторяют тему, и спорить в них не с чем.", key="thesis|" + e["q"])
        @put("3.2", f"w2_support_{_j}", 2)
        def _(R, e=_e): return mc(f"A paragraph begins with this sentence:\n\n**{e['1'][0]}**\n\nWhich sentence should come next?", e["1"][1], e["x1"], "This sentence explains or proves the main idea of the paragraph. The others are about the same field, but they do not support it.", er="Это предложение объясняет или доказывает главную мысль абзаца. Остальные о той же области, но мысль не поддерживают.", key="support|" + e["1"][0])
        @put("3.2", f"w2_first_{_j}", 3)
        def _(R, e=_e): return mc(f"{e['q']}\n\nA paragraph contains this sentence:\n\n**{e['2'][1]}**\n\nWhich sentence should stand at the beginning of this paragraph?", e["2"][0], [e["1"][0], e["v"], e["c"]], "The first sentence of a paragraph names the idea that the example belongs to. The others are the thesis, the conclusion and the first sentence of another paragraph.", er="Первое предложение абзаца называет мысль, к которой относится пример. Остальные: тезис, вывод и начало другого абзаца.", key="first|" + e["2"][0])
        @put("3.2", f"w2_kind_{_j}", 1)
        def _(R, e=_e): ks = list(KIND); return fixed(f"What does this task ask you to do?\n\n**{e['q']}**", list(KIND.values()), ks.index(e["k"]), "Look at the last sentence of the task: it tells you which parts your essay must have.", er="Смотрите на последнее предложение задания: оно говорит, какие части должны быть в эссе.", key="kind|" + e["q"])
        @put("3.2", f"w2_open_{_j}", 3)
        def _(R, e=_e): return task2(e)

# ---- speaking -------------------------------------------------------------
def speaking():
    p1, p2, p3, sets, cur = [], [], [], [], None
    for l in (DIR / "ielts-speak.txt").read_text().splitlines():
        if not l.strip() or l[0] == "#": continue
        h, r = l[0], l[2:].strip()
        if h in "13": cur = (r, []); (p1 if h == "1" else p3).append(cur)
        elif h == "q": b = bar(r); assert len(b) == 2, l; cur[1].append(b)
        elif h == "2": b = bar(r); assert len(b) == 4, l; p2.append(b)
        elif h == "M": b = bar(r); sets.append({"t": b[0], "q": [x.strip() for x in b[1].split(" ; ")]})
        elif h == "m": b = bar(r); assert len(b) == 4, l; sets[-1]["m"] = b
        elif h == "d": sets[-1]["d"] = bar(r)
        else: raise ValueError(l)
    for s in sets: assert len(s["q"]) == 4 == len(s["d"]) and "m" in s, s["t"]
    return p1, p2, p3, sets
P1, P2, P3, SETS = speaking()
S1 = ["I answered the question in the first sentence", "I added a reason or a detail", "I used the right tense", "I did not learn the answer by heart"]
S2 = ["I spoke for at least one minute", "I covered all the points on the card", "I told a short story or gave an example", "I used the preparation minute to write key words, not sentences"]
S3 = ["I gave my opinion and then a reason", "I gave an example or compared two cases", "I spoke about people in general, not only about myself", "I spoke for about half a minute"]
# For each kind of card: useful beginnings and one complete answer to another card of the same kind.
KINDS = {
 "person": (["The person I'd like to talk about is …", "We first met when …", "What strikes me most about them is …", "I'll never forget the day when …", "The reason why I admire them is that …"], "Describe a coach who was important to you.",
  "I'd like to talk about my first swimming coach, Mrs Aliyeva. I was eight when I met her, and I was terrified of water. All the other children jumped in, and I held on to the edge.\n\nShe didn't shout, and she didn't push me. She sat down next to me, put her feet in the water and told me that she'd been afraid of dogs all her life. Then she said, “If you put your face in the water, I'll touch a dog tomorrow.” I did it, and the next day she really brought a photograph of herself with a huge black dog.\n\nI trained with her for six years. I never became a champion, but I learned how to deal with fear: take a very small step and do it today.\n\nThe reason why I admire her is that she never pretended to be perfect. Whenever I have to do something frightening now, such as this test, I think of that dog."),
 "place": (["The place I have in mind is …", "You'll find it …", "As soon as you enter, you notice …", "I usually go there when …", "What makes it special for me is …"], "Describe a bridge that you like.",
  "The place I have in mind is an old footbridge in my home town. You'll find it behind the railway station, and it's made of iron, which was painted green a long time ago.\n\nIt isn't beautiful. The paint is coming off, and when a train passes, everything shakes. But from the top you can see the whole town, and in the evening the lights go on one after another, as if somebody were walking through the houses.\n\nI usually go there when I have to make a decision. I went there before I chose my subjects, and I stood there for an hour in the cold. My grandfather used to take me there, too. He had worked for the railway, and he could tell from the sound whether a train was on time.\n\nWhat makes it special for me is that nothing happens there. Everywhere else somebody wants something from me. On the bridge I only have to watch."),
 "object": (["I'd like to tell you about …", "It looks …", "I got it when …", "I mainly use it for …", "It may not be worth much, but …"], "Describe a cup or plate that you like.",
  "I'd like to tell you about a blue cup that stands in our kitchen. It looks a bit strange, because the handle was broken and somebody glued it on slightly too high.\n\nThat somebody was me. I got the cup when I was ten, from my aunt, who makes pottery. A week later I dropped it. I was so ashamed that I repaired it secretly and told nobody. My aunt noticed it at once on her next visit. She laughed and said that in Japan people repair cups with gold, so that everybody can see where they were broken.\n\nI mainly use it for tea when I study at night. It holds more than the others, and it keeps warm.\n\nIt may not be worth much, but it reminds me that a mistake isn't the end of a thing. Sometimes it's the part that makes it yours."),
 "event": (["This happened about two years ago, when …", "At first everything went well, but then …", "To my surprise, …", "Looking back, I think that …", "What I learned from it was …"], "Describe a time when you missed a bus or train.",
  "This happened about two years ago, when I was travelling alone for the first time. I had to change trains in a small town, and I had twenty minutes. At first everything went well. Then I saw a bakery.\n\nWhen I came back with a warm roll in my hand, the train was leaving. My suitcase was on the platform, but the next train was five hours later, and it was getting dark.\n\nI was close to tears. To my surprise, the woman from the bakery came out. She'd seen everything. She took me to the room behind the shop, gave me soup and let me help her to prepare the bread for the next morning. I still know how to make those rolls.\n\nLooking back, I think that it was the best part of the journey. What I learned from it was that you should look at the clock. But I also learned that a plan that fails can turn into a story."),
 "activity": (["Something that I really enjoy is …", "I took it up when …", "It usually takes place …", "The difficult part is …", "It suits me because …"], "Describe something that you do in winter.",
  "Something that I really enjoy is skating on our river. I took it up when I was six, with skates that were two sizes too big and three pairs of socks.\n\nThe ice is usually thick enough from December to February. My father checks it first, and we never go alone. We take a flask of tea, and there are always some neighbours with a radio.\n\nThe difficult part is stopping. For years I only knew one way, which was to fall. Now I can turn backwards, and I'm teaching my little cousin.\n\nIt suits me because it's something between sport and thinking. After ten minutes your legs know what to do, and your head is free. I often have my best ideas there. I also like the sound. On a very cold day, the ice sings, and if you've never heard it, you won't believe me."),
 "media": (["I'd like to talk about …, which …", "It tells the story of …", "I came across it when …", "The part that I remember best is …", "I'd recommend it to anybody who …"], "Describe a programme about nature that you have seen.",
  "I'd like to talk about a programme about cranes, which are large grey birds. I came across it by accident, when I was ill and had watched everything else.\n\nIt follows a family of cranes from the north to the south. Nothing much happens: they fly, they eat, they rest. But the film was made by a man who had waited in a wet field for three springs, and you feel his patience in every picture.\n\nThe part that I remember best is a storm. One of the young birds can't keep up, and the others don't leave. They fly lower and slower, and you see that they're losing time. I hadn't expected to hold my breath because of a bird.\n\nI'd recommend it to anybody who thinks that nature films are boring. It taught me that a good story doesn't need many words. Since then I've looked up every time I hear them in autumn."),
}
def card(b, lead="You have one minute to prepare. Then speak for one to two minutes."):
    return f"{lead}\n\n**{b[1]}** You should say:\n\n" + "\n".join("- " + x.strip() for x in b[2].split(" ; ")) + f"\n\nand explain {b[3]}."
def help2(b, sample=True):
    ph, q, a = KINDS[b[0]]; s = "**Useful beginnings**\n\n" + "\n".join("- " + x for x in ph)
    return s + (f"\n\n**A sample answer to a similar card:** {q}\n\n{a}" if sample else "")
for _t, _qs in P1:
    for _n, _b in enumerate(_qs):
        @put("4.1", f"s1_{_t.split()[0].lower()}_{len(_t)}_{_n}", 1)
        def _(R, t=_t, b=_b): return openq(f"Answer aloud in two or three sentences. Topic: {t}.\n\n**{b[0]}**", f"**A sample answer.** {b[1]}", S1, key="s1|" + b[0])
for _n, _b in enumerate(P2):
    @put("4.2", f"s2_{_n}", 2)
    def _(R, b=_b): return openq(card(b), help2(b), S2, key="s2|" + b[1])
for _t, _qs in P3:
    for _n, _b in enumerate(_qs):
        @put("4.3", f"s3_{_t.split()[0].lower()}_{len(_t)}_{_n}", 3)
        def _(R, t=_t, b=_b): return openq(f"Answer aloud. Speak for about half a minute. Topic: {t}.\n\n**{b[0]}**", f"**A sample answer.** {b[1]}", S3, key="s3|" + b[0])

# ---- mock tests ------------------------------------------------------------
def item(f, n, t, d, raw): return {"f": f, "i": f"m{n}", "t": t, "d": d, "q": {0: build(raw, 0, random.Random(seed(f, n)))}}
def mock_writing(R, lv, pick, slots, n):
    return [item("w_open", n, "3.1", 3, task1(R, (n * 3) % len(TABLES))), item("w2_open", n, "3.2", 3, task2([e for e in ESSAYS if e["mock"]][n - 1]))]
def mock_speaking(R, lv, pick, slots, n):
    s = SETS[n - 1]; lst = lambda xs: "\n".join(f"{i}. {x}" for i, x in enumerate(xs, 1))
    return [item("s1", n, "4.1", 1, openq(f"**Part 1, 4 to 5 minutes.** Answer each question aloud in two or three sentences. Topic: {s['t']}.\n\n{lst(s['q'])}", "**How to check yourself.** Record your answers and listen to them once. A good answer begins with the answer itself and adds one reason or detail: *Yes, I do. I usually … because …* Questions with *did* and *ever* need the past or the present perfect, and questions with *would* need *I’d …*", S1)),
            item("s2", n, "4.2", 2, openq("**Part 2, 3 to 4 minutes.** " + card(s["m"]), help2(s["m"]), S2)),
            item("s3", n, "4.3", 3, openq(f"**Part 3, 4 to 5 minutes.** Answer each question aloud. Speak for about half a minute on each.\n\n{lst(s['d'])}", "**How to check yourself.** Record your answers and listen to them once. A strong answer has three steps:\n\n- an opinion: *On the whole, I’d say that …*\n- a reason: *The main reason is that …*\n- an example or the other side: *For example, … / On the other hand, …*\n\nIn part 3 speak about people in general, not only about yourself.", S3))]
