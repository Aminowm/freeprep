"""ACT English. Essays (content/texts/act-eng-*.txt) go to the mock tests; the practice questions come from paragraph cards,
from lists of wordy phrases, and from the grammar sentences of the SAT module, shown with an underlined part and “No change”."""
import pathlib, re
from .core import *
from . import rw_cards, rw_evid, rw_gram, rw_words
DIR = pathlib.Path(__file__).parent.parent / "texts"
up = lambda s: s[0].upper() + s[1:]
ASK = {"C": "Which choice makes the sentence most grammatically acceptable?", "K": "Which choice is the clearest and least redundant in context?", "S": "Which choice best fits the style and tone of the essay?", "T": "Which word or phrase gives the most logical transition?"}
TOPIC = {"C": "1.3", "K": "1.2", "S": "1.2", "T": "1.1", "G": "1.1"}
def nochange(stem, right, wrongs, why, R, **kw):
    """One of the four versions stands in the text; its choice is “No change”."""
    al = [right] + list(wrongs); i = R.randrange(4); rest = [x for j, x in enumerate(al) if j != i]; R.shuffle(rest); ch = ["No change"] + rest
    return al[i], lambda s: fixed(s, ch, 0 if i == 0 else ch.index(right), why, **kw)

# ---------------- essays for the mock tests ----------------
def essays():
    out = []
    for f in ("1", "2"):
        t = (DIR / f"act-eng-{f}.txt").read_text()
        for e in re.split(r"^@ ", t, flags=re.M)[1:]:
            head, *ls = e.strip().split("\n"); id_, title, lv = head.split(" | "); q = [x[2:].split(" | ") for x in ls if x.startswith("? ")]
            out.append({"id": id_, "title": title, "lv": int(lv), "text": "\n".join(x for x in ls if not x.startswith("? ")).strip(), "q": q})
    return out
ESSAYS = essays()
def essay(e, R, n):
    """The essay with its questions: [(topic, level, raw)]."""
    qs, num = [], 0
    def put(m):
        nonlocal num; num += 1; r, *w, code, why = [x.strip() if x.strip() else x for x in m[1].split(" || ")]; code, _, own = code.partition(":"); assert len(w) == 3 and len({r, *w}) == 4, (e["id"], r)
        shown, make = nochange(None, r, w, why, R); qs.append((TOPIC[code[0]], int(code[1]), own or ASK[code[0]], make, num)); return f"<u>{shown}</u> **[{num}]**"
    body = re.sub(r"\[\[(.*?)\]\]", put, e["text"], flags=re.S); p = {"title": e["title"], "text": body}
    res = [(t, d, {**make(f"**[{k}]** {ask}"), "p": p}) for t, d, ask, make, k in qs]
    for st, r, a, b, c, code, why in e["q"]: res.append(("1.1", int(code[1]), {**mc(f"This question is about the whole essay. {st}" + ("" if st[-1] in "?" else " …"), r, [a, b, c], why), "p": p}))
    return res

# ---------------- 1.1 paragraphs ----------------
CARDS = []
for _c in re.split(r"^@ ", (DIR / "act-cards.txt").read_text(), flags=re.M)[1:]:
    _h, *_l = _c.strip().split("\n"); _t, _v = _h.split(" | "); _a, _w = _l[6][3:].split(" | "); CARDS.append({"t": _t, "lv": int(_v), "s": _l[:5], "o": _l[5][3:], "a": _a, "why": _w, "z": _l[7][3:].split(" | ")})
num = lambda ss: " ".join(f"[{i}] {s}" for i, s in enumerate(ss, 1))
CQ = {}
def card(name, lv):
    def w(f): CQ[name] = (f, lv); tpl("ae_" + name, lv)(lambda R: f(R, R.choice(CARDS))); return f
    return w
def _order(R, lv, c=None):
    c = c or R.choice([c for c in CARDS if c["lv"] == lv]); i = R.randint(1, 4); rest = [s for j, s in enumerate(c["s"]) if j != i]; j = R.choice([x for x in range(0, 5) if x != i]); ss = rest[:j] + [c["s"][i]] + rest[j:]; k = j + 1
    lab = lambda pos: "before sentence 1" if pos == 0 else f"after sentence {[x for x in range(1, 6) if x != k][pos - 1]}"; here = j
    opt = [lab(p) for p in range(5) if p != here]; right = lab(i); w = [x for x in opt if x != right]; R.shuffle(w)
    return fixed(f"{num(ss)}\n\nFor the paragraph to be most logical, sentence {k} should be placed", ["where it is now"] + sorted([right] + w[:2], key=opt.index), 1 + sorted([right] + w[:2], key=opt.index).index(right), f"The logical order: “{c['s'][i - 1]}” comes first, and then “{c['s'][i]}” Look for words that point back, such as “it”, “they”, “then”, and “the”.", key=f"{c['t']}{i}{j}")
for _v in (1, 2, 3): tpl(f"ae_order{_v}", _v)(lambda R, v=_v: _order(R, v))
@card("off", 1)
def _(R, c):
    j = R.randint(1, 4); ss = c["s"][:j] + [c["o"]] + c["s"][j:]; w = R.sample([x for x in range(1, 7) if x != j + 1], 3); o = sorted(w + [j + 1])
    return fixed(f"{num(ss)}\n\nWhich sentence should be deleted because it does not belong to the topic of the paragraph?", [f"Sentence {x}" for x in o], o.index(j + 1), f"The paragraph is about {c['t']}. Sentence {j + 1} tells about something else, and the sentences around it join well without it.", key=f"{c['t']}{j}")
@card("add", 2)
def _(R, c):
    yes = R.random() < .5; t = " ".join(c["s"]); s = c["a"] if yes else c["o"]
    o = [f"Yes, because {c['why']}.", "Yes, because it corrects a mistake in the first sentence.", "No, because it repeats what the first sentence has already said.", "No, because it has no connection with the topic of the paragraph."]
    return fixed(f"{t}\n\nThe writer is thinking about adding this sentence to the paragraph: “{s}” Should it be added?", o if yes else [f"Yes, because it explains the main idea of the paragraph.", "Yes, because it corrects a mistake in the first sentence.", "No, because it contradicts the last sentence.", "No, because it moves away from the topic of the paragraph."], 0 if yes else 3, (f"The paragraph is about {c['t']}. " + (f"The sentence belongs to it: {c['why']}." if yes else "The new sentence names something from the text but says nothing about this topic.")), key=f"{c['t']}{yes}")
@card("open", 1)
def _(R, c):
    w = R.sample(c["z"], 2) + [c["o"]]; return mc(f"______ {' '.join(c['s'][1:])}\n\nWhich choice introduces the paragraph most effectively?", c["s"][0], w, f"The opening must announce what the paragraph is about: {c['t']}. The other choices speak about something that the paragraph never returns to.", key=c["t"])
@card("end", 2)
def _(R, c):
    w = R.sample(c["z"], 2) + [c["o"]]; return mc(f"{' '.join(c['s'][:4])} ______\n\nWhich choice ends the paragraph most effectively?", c["s"][4], w, f"The ending must complete the thought of the sentence before it: “{c['s'][3]}” The other choices start a new topic.", key=c["t"])
@card("goal", 3)
def _(R, c):
    o = R.choice([x for x in CARDS if x is not c]); t = " ".join(c["s"]); k = R.randrange(3); G = [(f"to give a short account of {c['t']}", 0), (f"to write a detailed report about {o['t']}", 1), ("to persuade readers to change a law", 2)][k]
    ch = [f"Yes, because every sentence adds something to the topic of {c['t']}.", "Yes, because the paragraph compares several opinions.", f"No, because the paragraph is about {c['t']} and not about {o['t'] if k == 1 else 'a law'}." if k else "No, because the paragraph never names its topic.", "No, because the paragraph gives no facts at all."]
    return fixed(f"{t}\n\nSuppose the writer's goal had been {G[0]}. Would this paragraph accomplish that goal?", ch, 2 if k else 0, f"First say in a few words what the paragraph does: it tells about {c['t']}. Then compare this with the goal in the question.", key=f"{c['t']}{k}{o['t'] if k == 1 else ''}")

# ---------------- 1.2 words ----------------
FREQ = {"annually": ["annually every year", "each year on an annual basis", "every year, once in each year"], "daily": ["daily every day", "each day on a daily basis", "every single day, daily"], "weekly": ["weekly every week", "each week on a weekly basis", "every week, once in each week"], "monthly": ["monthly every month", "each month on a monthly basis", "every month, once in each month"]}
FR = [("The harbor is measured", "am"), ("The committee meets", "mwa"), ("The bells are tested", "dwm"), ("The newsletter is printed", "wma"), ("The water of the lake is checked", "dwm"), ("The choir performs in the old mill", "am"), ("The list of guests is updated", "dwm"), ("The river floods the lower fields", "a"), ("The judges visit the vineyard", "am"), ("The fountain is cleaned", "dwm"), ("The ferry to the island runs", "d"), ("The chess club holds a tournament", "ma"), ("The shelves are filled", "dw"), ("The prize is awarded", "a"), ("The engines are inspected", "wma"), ("The museum changes its exhibition", "ma"), ("The temperature of the cave is recorded", "dwm"), ("The pond is emptied", "a")]
LET = {"a": "annually", "m": "monthly", "w": "weekly", "d": "daily"}
def red(before, right, wrongs, after, why, R, level_key):
    shown, make = nochange(None, right, wrongs, why, R, key=level_key); return make(f"{before} <u>{shown}</u>{after}\n\n{ASK['K']}")
@tpl("ae_freq", 1)
def _(R):
    s, k = R.choice(FR); r = LET[R.choice(k)]; return red(s, r, FREQ[r], ".", f"“{up(r)}” already says how often it happens. Each of the other choices says it twice.", R, s + r)
ADJ = {"brief": (["brief and short", "brief, not long", "short in length and brief"], ["The mayor gave a # speech and sat down.", "After a # pause, the pianist began again.", "A # note on the door said that the shop had moved."]), "huge": (["huge and enormous", "huge in its large size", "big, huge"], ["A # wave lifted the boat onto the pier.", "The workers uncovered a # stone wheel.", "In the yard stood a # wooden horse."]),
  "silent": (["silent and quiet", "silent, without any noise", "quiet, silent"], ["The # crowd waited for the result.", "They walked through the # factory at night.", "A # audience is not always a bored one."]), "empty": (["empty, with nothing in it,", "empty and not full", "empty, containing nothing,"], ["She found the # box behind the stove.", "An # nest hung over the gate.", "The detective stared at the # safe."]),
  "final": (["final and last", "last, final", "final, at the very end,"], ["The # chapter was written in a hospital.", "In the # minute the visitors scored twice.", "The # version of the map has no mistakes."]), "annual": (["annual yearly", "annual, every year,", "yearly annual"], ["The # fair fills every hotel in the valley.", "The # report is only four pages long.", "Hundreds of swimmers enter the # race across the lake."]),
  "anonymous": (["anonymous and unnamed", "anonymous, with no name,", "unsigned, anonymous"], ["An # letter reached the editor on Monday.", "An # donor paid for the new roof.", "The song is the work of an # poet."]), "ancient": (["ancient and very old", "ancient old", "old, ancient"], ["An # road runs under the parking lot.", "The villagers still use the # well.", "The # coins were found in a jar of honey."]),
  "harmless": (["harmless and not dangerous", "harmless, doing no harm,", "safe, harmless"], ["The # snake is often mistaken for a viper.", "It began as a # joke.", "The yellow spots are caused by a # fungus."]), "unique": (["unique and one of a kind", "one and only unique", "unique, unlike any other,"], ["The museum bought a # clock made of bone.", "The island has a # kind of daisy.", "Her # method uses only thread and wax."]),
  "visible": (["visible to the eye and able to be seen", "visible, able to be seen,", "visible to see"], ["The comet was # for three weeks.", "The old letters are # only in slanting light.", "From the tower the sea is # on clear days."]), "sufficient": (["sufficient and enough", "enough, sufficient,", "sufficiently enough"], ["The food was # for the whole winter.", "One match was # to light the lamp.", "Two witnesses are # for this document."])}
@tpl("ae_adj", 1)
def _(R):
    r = R.choice(list(ADJ)); w, fr_ = ADJ[r]; f = R.choice(fr_); a, b = f.split("#"); shown, make = nochange(None, r, w, f"“{up(r)}” gives the whole meaning. The other choices add a word that means the same.", R, key=f); return make(f"{a}<u>{shown}</u>{b}\n\n{ASK['K']}")
VRB = {"returned": (["returned back", "returned again back", "came back in return"], ["After the war the painter # to the village.", "The swallows # two days later than usual.", "The letter # unopened."]), "repeated": (["repeated again", "said again in repetition", "repeated once again"], ["The captain # the order.", "The teacher # the question in a softer voice.", "The parrot # the whole poem."]),
  "merged": (["merged together", "joined and merged", "merged into one together"], ["In 1990 the two clubs #.", "The three villages # after the flood.", "Beyond the bridge the two paths #."]), "descended": (["descended down", "went down and descended", "descended downward"], ["The divers # into the dark water.", "The climbers # before the storm.", "The balloon # behind the barn."]), "gathered": (["gathered together in a group", "gathered and came together", "gathered up together"], ["The neighbors # around the fire.", "At noon the actors # on the stage.", "Hundreds of cranes # on the lake."]),
  "collaborated": (["collaborated together", "worked together in collaboration", "collaborated jointly with each other"], ["The two composers # on an opera.", "The rival newspapers # on one article.", "Surgeons and watchmakers # on the tool."]), "postponed": (["postponed until later", "delayed and postponed", "postponed to a later time"], ["The launch was # because of wind.", "The trial was # twice.", "The picnic was # after all."]), "surrounded": (["surrounded on all sides", "surrounded all around", "encircled and surrounded"], ["The castle is # by water.", "The speaker was soon # by children.", "The ship was # by ice."]),
  "circled": (["circled around", "circled in a circle around", "circled round and round in circles"], ["The hawk # the field and flew away.", "The runners # the lake twice.", "A small plane # the lighthouse."]), "shared": (["shared together", "shared jointly in common", "both shared together"], ["The two sisters # one pair of skates.", "The crews # the last bottle of water.", "For years the families # a garden."]), "disappeared": (["disappeared from view and could not be seen", "disappeared and was gone", "disappeared out of sight and vanished"], ["The old signature has #.", "By morning the snow had #.", "In the fog the other boat #."]), "vanished": (["vanished and disappeared", "vanished away from sight", "completely vanished and was gone"], ["The recipe # with its inventor.", "Within a year the whole colony had #.", "The smile # from his face."])}
@tpl("ae_verb", 2)
def _(R):
    r = R.choice(list(VRB)); w, fr_ = VRB[r]; f = R.choice(fr_); a, b = f.split("#"); shown, make = nochange(None, r, w, f"The meaning of the extra words is already in the verb “{r}”. The shortest choice says everything.", R, key=f); return make(f"{a}<u>{shown}</u>{b}\n\n{ASK['K']}")
PHR = {"because": (["due to the fact that", "for the reason that it was because", "on account of the fact that"], ["The match was stopped # lightning had struck the mast.", "The bread is famous # it stays fresh for a week.", "He sold the boat # he could no longer repair it.", "The bridge was closed # one of its cables had rusted."]), "if": (["in the event that", "in case of the condition that", "on the condition if"], ["The alarm rings # the door is left open.", "The seeds will rot # they become wet.", "You can keep the book # nobody else has ordered it.", "The dye fades # it is washed in hot water."]), "now": (["at this point in time now", "at the present moment in time", "currently at the present time"], ["The factory # produces bicycles.", "The former prison is # a hotel.", "The twins # live on different continents.", "The road # goes around the village."]), "can": (["has the ability to be able to", "is capable of being able to", "has the possible ability to"], ["The robot # open a door.", "A trained dog # find a phone under snow.", "This lens # focus on a grain of sand.", "The youngest member # name every star in the picture."]),
  "before": (["prior to the time when", "at a time earlier than when", "previously to when"], ["The roof must be repaired # the rain comes.", "She had read the letter # the train left.", "They tasted the soup # the guests arrived.", "The bees were moved # the field was sprayed."]), "to": (["in order so as to", "for the purpose of being able to", "with the aim in mind to"], ["The crew worked all night # save the archive.", "He bent the wire # reach the key.", "The city planted hedges # keep out the wind.", "They built a tunnel # protect the toads."]), "many": (["a large number of many", "a great multitude of numerous", "numerous in number"], ["The fire was seen by # people.", "The valley has # hot springs.", "She wrote # songs for children.", "The storm damaged # greenhouses."]), "although": (["despite the fact that, even though", "in spite of the fact, although", "although, nevertheless,"], ["The lake never freezes, # the winters are cold.", "He refused the prize, # he needed the money.", "The bell still rings, # the tower leans.", "She finished the race, # she had lost a shoe."])}
@tpl("ae_phrase", 2)
def _(R):
    r = R.choice(list(PHR)); w, fr_ = PHR[r]; f = R.choice(fr_); a, b = f.split("#"); shown, make = nochange(None, r, w, f"One word, “{r}”, does the work of the whole phrase. Choose the shortest version that keeps the meaning.", R, key=f); return make(f"{a}<u>{shown}</u>{b}\n\n{ASK['K']}")
STY = [("The expedition lost two sleds and most of its food, but all of its members", "survived", "didn't kick the bucket", "persisted in the continuation of existence", "did a thing"), ("The new vaccine protects nine patients out of ten, and its side effects are", "mild", "no biggie", "of inconsiderable gravitas", "side effects"), ("When the theater burned down, the actors continued to perform in a barn, and the public", "came", "totally showed up", "effectuated its attendance", "was the public"), ("The senator answered the question", "calmly", "like a boss", "with imperturbable equanimity of demeanor", "in a way"), ("The excavation revealed a kitchen with its pots still on the stove, a discovery that", "surprised the whole team", "blew everybody's mind", "occasioned collective astonishment among the personnel", "was discovered"), ("The judges praised the young pianist for her", "precision", "crazy good stuff", "digital exactitude upon the ivories", "things"), ("After the flood the residents received help", "within hours", "super fast", "with commendable celerity", "at some time"), ("The manuscript was damaged, but the experts", "restored it", "fixed it right up, no sweat", "effected its rehabilitation", "did something with it"), ("The director's first film was ignored; the second one", "won three awards", "was a total smash, folks", "was the recipient of a triad of accolades", "was second"), ("The engineers found the cause of the accident: a bolt that was", "too short", "way puny", "deficient in longitudinal extension", "a bolt"), ("The strike ended when both sides", "accepted a compromise", "quit being so stubborn and stuff", "arrived at mutual accommodation of their divergent positions", "ended it"), ("The reef recovered faster than the biologists had", "expected", "figured, which is wild", "entertained as a hypothesis of anticipation", "recovered"), ("The author describes her childhood without", "self-pity", "whining on and on", "lachrymose self-commiseration", "describing it"), ("The bridge was designed to last a century, and so far it has", "needed no repairs", "been rock solid, seriously", "necessitated no remedial intervention", "been a bridge"), ("Most visitors spend less than ten seconds in front of a painting, which the museum finds", "disappointing", "a real bummer", "productive of dejection", "to be a finding"), ("The committee rejected the plan because it was", "too expensive", "a total rip-off", "characterized by pecuniary excess", "a plan"), ("The old clockmaker explained the mechanism to the children", "patiently", "and was super chill about it", "with exemplary forbearance of temperament", "by explaining"), ("The results of the survey are", "encouraging", "pretty awesome", "conducive to optimistic sentiment", "results"), ("The ship was carrying tea and silk when it", "sank", "went belly-up", "underwent submersion in its entirety", "was a ship"), ("The chemist noticed that the liquid had changed color and", "repeated the experiment", "gave it another shot, just because", "reiterated the experimental undertaking", "noticed it")]
@tpl("ae_style", 3)
def _(R):
    a, r, *w = R.choice(STY); w = [w[0], w[1], w[2]]; shown, make = nochange(None, r, w, f"The sentence comes from a factual essay in plain, neutral language. “{up(r)}” fits it. The other choices are slang, needlessly heavy, or empty.", R, key=a)
    return make(f"{a} <u>{shown}</u>.\n\nWhich choice best fits the style and tone of a factual essay?")

# ---------------- sentences of the SAT module in the ACT form ----------------
def wrap(name, ask):
    def f(R):
        q = T[name][0](R)
        if q is None: return None
        s = q["s"].split("\n\nWhich choice")[0]; r, w = q["r"], list(q["w"])[:3]
        if "______" not in s or len(w) < 3: return None
        if s.startswith("______") or ". ______" in s: r, w = up(r), [up(x) for x in w]
        why = q["e"] if isinstance(q["e"], str) else q["e"]; why = re.sub(r"\b([Tt])he blank\b", r"\1he underlined part", why).replace("with that person", "with that person")
        shown, make = nochange(None, r, w, why, R, key=s); return make(s.replace("______", f"<u>{shown}</u>") + "\n\n" + ask)
    return f
GRAM = "rg_join1 rg_join2 rg_join3 rg_supp0 rg_supp1 rg_supp2 rg_intro rg_none rg_colon rg_series rg_adv rg_ask rf_agree1 rf_agree2 rf_agree3 rf_form1 rf_form2 rf_form3 rf_own rf_mod2 rf_mod3 rf_thing".split()
for _n in GRAM: tpl("ae_" + _n, T[_n][1])(wrap(_n, ASK["C"]))
for _n in ("rw_link1", "rw_link2", "rw_link3"): tpl("ae_" + _n, T[_n][1])(wrap(_n, ASK["T"]))
for _n in ("rw_word1", "rw_word2", "rw_word3"): tpl("ae_" + _n, T[_n][1])(wrap(_n, "Which choice is the most precise and logical in context?"))
PLAN = {"1.1": "ae_order1 ae_order2 ae_order3 ae_off ae_add ae_open ae_end ae_goal ae_rw_link1 ae_rw_link2 ae_rw_link3".split(), "1.2": "ae_freq ae_adj ae_verb ae_phrase ae_style ae_rw_word1 ae_rw_word2 ae_rw_word3".split(), "1.3": ["ae_" + n for n in GRAM]}
def mock_english(R, lv, pick, slots, n):
    """Two essays and single sentences up to 50 questions."""
    by = {e["id"]: e for e in ESSAYS}; out = []
    for x in PAIRS[n - 1]:
        for j, (t, d, raw) in enumerate(essay(by[x], R, n)): out.append({"f": f"m_{x}_{j}", "i": f"m{n}", "t": t, "d": d, "q": {0: build(raw, 0, R)}})
    deck = sorted(CARDS, key=lambda c: seed("act", c["t"])); mine = [deck[((n - 1) * 6 + j) % len(deck)] for j in range(6)]; kinds = ["order", "off", "order", "add", "open" if n % 2 else "end", "goal" if lv > 1 else "off"]
    for j, (c, k) in enumerate(zip(mine, kinds)):
        raw = _order(R, 0, c) if k == "order" else CQ[k][0](R, c); out.append({"f": f"m_card{j}", "i": f"m{n}", "t": "1.1", "d": c["lv"] if k == "order" else CQ[k][1], "q": {0: build(raw, 0, R)}})
    links = lambda x: "link" in x or not x.startswith("ae_") or x not in PLAN["1.1"]
    rest = slots(50 - len(out), {"1.1": 5, "1.2": 8, "1.3": 11}, links); rest.sort(key=lambda q: (q["t"], q["d"])); return out + rest
# easy, easy, easy, medium ×4, hard ×3
PAIRS = [("e1", "e5"), ("e8", "e11"), ("e15", "e19"), ("e2", "e3"), ("e6", "e7"), ("e10", "e13"), ("e16", "e18"), ("e4", "e9"), ("e12", "e14"), ("e17", "e20")]

# ---------------- reading ----------------
def texts():
    out = {}
    for f in ("1", "2"):
        for e in re.split(r"^@ ", (DIR / f"act-read-{f}.txt").read_text(), flags=re.M)[1:]:
            h, *ls = e.strip().split("\n"); i, title, kind, lv = h.split(" | "); out[i] = {"title": title, "kind": kind, "lv": int(lv), "text": "\n".join(x for x in ls if not x.startswith("? ")).strip(), "q": [x[2:].split(" | ") for x in ls if x.startswith("? ")]}
    return out
TEXTS = texts()
READ = {"3.1": "rc_main1 rc_main2 rc_main3 rc_detail1 rc_detail2 rc_detail3 rv_infer1 rv_infer2 rv_infer3 rv_hours rv_date rv_third".split(), "3.2": "rw_mean1 rw_mean2 rw_mean3 rc_struct1 rc_struct2 rc_struct3 rc_aim1 rc_aim2 rc_aim3 rc_role1 rc_role2 rc_role3".split(),
  "3.3": "rx_resp1 rx_resp2 rx_resp3 rx_both1 rx_both2 rx_both3 rx_does1 rx_does2 rx_does3 rx_more rx_cond rx_third rv_claim1 rv_claim2 rv_claim3 rv_quote1 rv_quote2 rv_quote3 rv_lot rt_most rt_diff rt_except rt_trend rt_control".split()}
def mock_reading(R, lv, pick, slots, n):
    """A story and a factual text with nine questions each, and eighteen short texts."""
    out = []
    for x in (f"r{n}a", f"r{n}b"):
        t = TEXTS[x]
        for j, (c, s, r, *w, why) in enumerate(t["q"]): out.append({"f": f"m_{x}_{j}", "i": f"m{n}", "t": f"3.{c[0]}", "d": int(c[1]), "q": {0: build({**mc(s if s[-1] in "?," else s + ":", r, w, why), "p": {"title": t["title"], "text": t["text"]}}, 0, R)}})
    rest = slots(18, {"3.1": 9, "3.2": 5, "3.3": 4}); rest.sort(key=lambda q: (q["t"], q["d"])); start = [q["q"][0]["s"].replace("<u>", "")[:60] for q in rest]
    # two questions about the same short text stand next to each other
    return out + sorted(rest, key=lambda q: start.index(q["q"][0]["s"].replace("<u>", "")[:60]))
