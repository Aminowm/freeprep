"""Reading literacy (ЕНТ / ҰБТ): questions to the texts in content/texts/ent-reading-*.txt.

The texts are our own, apart from the excerpts from Abai: those are quoted in Kazakh
and translated into Russian for this site. Nothing here is copied from a real exam.
"""
import pathlib, random, re
from .core import L, mc, tpl, build, seed

DIR = pathlib.Path(__file__).resolve().parent.parent / "texts"
E = lambda ru, kk: L("", ru, kk)
lines = lambda name: [l.strip() for l in (DIR / f"ent-reading-{name}.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
two = lambda s: [x.strip() for x in s.split("||")]
bar = lambda s: [x.strip() for x in s.split("|")]
def both(s):
    """'a | b || а | ә' is [E(a, а), E(b, ә)]."""
    ru, kk = two(s); ru, kk = bar(ru), bar(kk)
    assert len(ru) == len(kk), s
    return [E(a, b) for a, b in zip(ru, kk)]
def marked(s):
    """Takes the '#3' (sentence that proves the answer) out of the Russian side."""
    n = [int(x) for x in re.findall(r"#(\d+)", s)]
    return re.sub(r"\s*#\d+", "", s), n
def ask(s):
    """'question? a | b | c | d || сұрақ? а | ә | б | в' is (question, [options])."""
    ru, kk = two(s); q, o = [], []
    for x in (ru, kk):
        a, b = re.split(r"(?<=\?)\s+", x, maxsplit=1); q.append(a); o.append(bar(b))
    assert len(o[0]) == len(o[1]) == 4, s
    return E(*q), [E(a, b) for a, b in zip(*o)]

# ---- practice texts ------------------------------------------------------------
TEXTS = []
for l in lines("1") + lines("2"):
    k, v = l[0], l[1:].strip()
    if k == "@":
        i, kind, aim, lv, *poem = v.split(); cur = dict(id=i, kind=kind, aim=aim, lv=int(lv), poem=bool(poem), s=[], Q=[], src=None); TEXTS.append(cur)
    elif k == ".": cur["s"].append(two(v))
    elif k == "S": cur["src"] = two(v)
    elif k == "Q": a, n = marked(v); cur["Q"].append((*ask(a), n[0]))
    elif k in "TMYNIJ": a, n = marked(v); cur[k], cur[k + "n"] = both(a), n
    elif k == "V":
        ru, kk = two(v); w = [x.split("=")[0].strip() for x in (ru, kk)]
        cur["V"] = (w, both(" || ".join(x.split("=", 1)[1] for x in (ru, kk))))
    elif k == "P": cur["P"] = v.split()
    else: raise ValueError(l)

def page(t):
    glue = "\n" if t["poem"] else " "
    title = E(*t["src"]) if t["src"] else E("Текст", "Мәтін")
    return {"title": title, "text": E(*[glue.join(s[j] for s in t["s"]) for j in (0, 1)])}
strip = lambda s: re.sub(r"\s*[.:,;—]$", "", s.strip()).replace("«", "„").replace("»", "“")
def bare(x):
    """A text to stand inside «…»: no full stop, inner quotes of the other kind."""
    return E(strip(x.v[1]), strip(x.v[2]))
def quote(t, n):
    a, b = [x if x.count("„") == x.count("“") else re.sub("[„“]", "", x) for x in map(strip, t["s"][n - 1])]
    return E(f"В тексте сказано: «{a}».", f"Мәтінде былай делінген: «{b}».")

KINDS = {}
def kind(name, has=lambda t: True):
    """One template for every level, so that the difficulty follows the text."""
    def w(f):
        for lv in (1, 2, 3):
            pool = [t for t in TEXTS if t["lv"] == lv and has(t)]
            if not pool: continue
            KINDS.setdefault(name, []).append(f"{name}_{lv}")
            def make(R, pool=pool):
                t = R.choice(pool); q = f(R, t)
                if q is None: return None
                return {**q, "p": page(t), "key": f"{name}|{t['id']}|{q.pop('n', '')}"}
            tpl(f"{name}_{lv}", lv)(make)
        return f
    return w

# 1.1 finding information
@kind("r_find")
def _(R, t):
    i = R.randrange(len(t["Q"])); q, o, n = t["Q"][i]
    return mc(q, o[0], o[1:], quote(t, n), n=i)
@kind("r_true")
def _(R, t):
    i = R.randrange(3)
    return mc(E("Какое утверждение соответствует тексту?", "Мәтінге сәйкес келетін тұжырымды табыңыз."), t["Y"][i], t["N"],
              quote(t, t["Yn"][i]) + E(" Остальные утверждения текст не подтверждает.", " Қалған тұжырымдарды мәтін растамайды."))
@kind("r_false")
def _(R, t):
    return mc(E("Какое утверждение НЕ соответствует тексту?", "Мәтінге сәйкес КЕЛМЕЙТІН ақпаратты көрсетіңіз."), R.choice(t["N"]), t["Y"],
              E("Три других утверждения легко найти в тексте, а это ему противоречит или в нём не встречается.", "Қалған үш тұжырымды мәтіннен оңай табуға болады, ал бұл оған қайшы немесе онда мүлде жоқ."))

# 1.2 main idea
@kind("r_idea")
def _(R, t):
    a, b, c, d_ = t["M"]
    return mc(E("Какова основная мысль текста?", "Мәтіннің негізгі ойы қандай?"), a, [b, c, d_],
              E("Основная мысль охватывает весь текст. «", "Негізгі ой бүкіл мәтінді қамтиды. «") + bare(b) + E("» — только одна деталь. «", "» — тек бір бөлшек. «") + bare(c) + E("» противоречит тексту. «", "» мәтінге қайшы. «") + bare(d_) + E("» — слишком широкое утверждение, текст этого не доказывает.", "» — тым кең тұжырым, мәтін оны дәлелдемейді."))
@kind("r_title")
def _(R, t):
    return mc(E("Какой заголовок лучше всего подходит к тексту?", "Мәтінге ең лайықты тақырыпты таңдаңыз."), t["T"][0], t["T"][1:],
              E("Хороший заголовок называет то, о чём говорит весь текст: «", "Жақсы тақырып бүкіл мәтіннің не туралы екенін атайды: «") + bare(t["M"][0]) + E("».", "»."))
@kind("r_detail")
def _(R, t):
    a, b, c, d_ = t["M"]
    return mc(E("Какое утверждение верно, но передаёт только деталь, а не основную мысль текста?", "Қай тұжырым дұрыс, бірақ мәтіннің негізгі ойын емес, бір бөлшегін ғана береді?"), b, [a, c, d_],
              E("Об этом говорит лишь часть текста. Основная мысль шире: «", "Бұл туралы мәтіннің бір бөлігі ғана айтады. Негізгі ой кеңірек: «") + bare(a) + E("».", "»."))
AIM = {"explain": E("Объяснить, почему и как что-то происходит", "Бір құбылыстың неге және қалай болатынын түсіндіру"), "persuade": E("Убедить читателя в своём мнении", "Оқырманды өз пікіріне сендіру"),
       "tell": E("Рассказать о случае из жизни", "Өмірде болған оқиғаны баяндау"), "describe": E("Нарисовать словами картину", "Сөзбен сурет салып, көріністі бейнелеу"),
       "instruct": E("Сообщить, как нужно действовать", "Қалай әрекет ету керегін айту"), "introduce": E("Познакомить с предметом или явлением", "Бір затпен не құбылыспен таныстыру")}
AIMWHY = {"explain": E("Текст отвечает на вопросы «почему?» и «как?».", "Мәтін «неге?» және «қалай?» деген сұрақтарға жауап береді."), "persuade": E("Автор высказывает мнение и приводит доводы.", "Автор пікірін айтып, дәлел келтіреді."),
          "tell": E("В тексте есть герой и события, которые следуют друг за другом.", "Мәтінде кейіпкер мен бірінен соң бірі болған оқиғалар бар."), "describe": E("Событий почти нет: автор показывает, как всё выглядит.", "Оқиға жоқтың қасы: автор бәрінің қалай көрінетінін суреттейді."),
          "instruct": E("Текст называет условия и говорит, что нужно сделать.", "Мәтін шарттарды атап, не істеу керегін айтады."), "introduce": E("Текст рассказывает, что это такое и чем оно интересно.", "Мәтін оның не екенін және несімен қызық екенін айтады.")}
FAR = {"explain": "introduce", "introduce": "explain describe", "tell": "describe", "describe": "introduce tell", "persuade": "instruct", "instruct": "persuade"}
@kind("r_aim")
def _(R, t):
    w = [v for k, v in AIM.items() if k != t["aim"] and k not in FAR[t["aim"]].split()]; R.shuffle(w)
    return mc(E("С какой целью написан текст?", "Мәтін қандай мақсатпен жазылған?"), AIM[t["aim"]], w, AIMWHY[t["aim"]])

# 1.3 inferences
@kind("r_infer")
def _(R, t):
    i = R.randrange(2)
    return mc(E("Какой вывод можно сделать из текста?", "Мәтіннен қандай қорытынды жасауға болады?"), t["I"][i], t["J"],
              quote(t, t["In"][i]) + E(" Отсюда и следует вывод. Про остальное в тексте нет сведений.", " Қорытынды осыдан шығады. Қалғаны туралы мәтінде дерек жоқ."), n=i)
@kind("r_cannot")
def _(R, t):
    return mc(E("Чего НЕЛЬЗЯ утверждать, опираясь на текст?", "Мәтінге сүйеніп, нені айтуға БОЛМАЙДЫ?"), R.choice(t["J"]), t["I"] + [R.choice(t["Y"])],
              E("В тексте об этом ничего не сказано. Остальное либо написано прямо, либо следует из написанного.", "Мәтінде бұл туралы ештеңе айтылмаған. Қалғаны не тура жазылған, не жазылғаннан шығады."))
PROV = {k: (E(a, b), E(c, d_)) for k, a, b, c, d_ in [
    ("repeat", "Повторенье — мать ученья.", "Қайталау — білім анасы.", "знание держится на повторении", "білім қайталаумен бекитіні"),
    ("health", "Здоровье дороже богатства.", "Бірінші байлық — денсаулық.", "здоровье важнее всего", "денсаулықтың бәрінен маңызды екені"),
    ("hares", "За двумя зайцами погонишься — ни одного не поймаешь.", "Екі кеменің құйрығын ұстаған суға кетеді.", "нельзя хорошо делать два дела сразу", "екі істі қатар жақсы атқаруға болмайтыны"),
    ("patience", "Терпение и труд всё перетрут.", "Сабыр түбі — сары алтын.", "терпение приводит к цели", "сабырдың мақсатқа жеткізетіні"),
    ("look", "По одёжке встречают, по уму провожают.", "Сырты жылтырақ, іші қалтырақ.", "внешность не говорит о человеке главного", "сырт көріністің бастысы емес екені"),
    ("unity", "Один в поле не воин.", "Жұмыла көтерген жүк жеңіл.", "вместе можно сделать больше, чем поодиночке", "бірігіп істегенде жұмыстың жеңілдейтіні"),
    ("thrift", "Копейка рубль бережёт.", "Тиыннан теңге құралады.", "бережливость начинается с малого", "үнемділік аздан басталатыны"),
    ("friend", "Не имей сто рублей, а имей сто друзей.", "Жүз теңгең болғанша, жүз досың болсын.", "дружба и доброе отношение дороже денег", "достық пен жақсы көңілдің ақшадан қымбат екені"),
    ("honest", "Береги платье снову, а честь смолоду.", "Малым — жанымның садағасы, жаным — арымның садағасы.", "честь дороже выгоды", "ар-намыстың пайдадан қымбат екені"),
    ("haste", "Тише едешь — дальше будешь.", "Асықпаған арбамен қоян алады.", "без спешки добиваются большего", "асықпаған адамның көбірек жететіні"),
    ("elders", "Без корня и полынь не растёт.", "Жеті атасын білмеген — жетесіз.", "человеку важно помнить свой род", "адамға ата-тегін білудің маңызды екені"),
    ("ruin", "Ломать — не строить.", "Бұзу оңай, түзу қиын.", "разрушить легко, а восстановить трудно", "бұзу оңай, ал қалпына келтіру қиын екені"),
    ("care", "Бережёного Бог бережёт.", "Сақтықта қорлық жоқ.", "осторожность никогда не лишняя", "сақ болудың ешқашан артық емес екені"),
    ("order", "Порядок — душа всякого дела.", "Тәртіпсіз ел болмайды.", "любому делу нужны правила", "кез келген іске тәртіп керек екені"),
    ("prep", "Готовь сани летом, а телегу зимой.", "Қыста арбаңды, жазда шанаңды сайла.", "готовиться надо заранее", "алдын ала дайындалу керек екені"),
    ("know", "Ученье — свет, а неученье — тьма.", "Білекті бірді жығады, білімді мыңды жығады.", "знание даёт силу", "білімнің күш беретіні"),
    ("labour", "Без труда не вытащишь и рыбку из пруда.", "Еңбек етсең ерінбей, тояды қарның тіленбей.", "результат приносит труд", "нәтижеге еңбекпен жететіні"),
    ("home", "Всякому мила своя сторона.", "Туған жердей жер болмас.", "родной край дороже всего", "туған жердің бәрінен қымбат екені"),
    ("word", "Слово не воробей: вылетит — не поймаешь.", "Айтылған сөз — атылған оқ.", "сказанного не вернуть", "айтылған сөздің қайтпайтыны"),
    ("return", "Как аукнется, так и откликнется.", "Не ексең, соны орасың.", "что сделаешь, то к тебе и вернётся", "не істесең, өзіңе сол қайтатыны"),
    ("small", "Мал золотник, да дорог.", "Аз да болса, саз.", "небольшое тоже бывает ценным", "аз нәрсенің де құнды болатыны")]}
@kind("r_proverb", lambda t: "P" in t)
def _(R, t):
    right, *skip = t["P"]; w = [v[0] for k, v in PROV.items() if k != right and k not in skip]; R.shuffle(w)
    return mc(E("Какая пословица ближе всего к смыслу текста?", "Мәтіндегі ойға сәйкес келетін мақал-мәтелді табыңыз."), PROV[right][0], w,
              E("Пословица о том, что ", "Мақал ") + PROV[right][1] + E(". Об этом и текст: «", " туралы. Мәтіннің ойы да осы: «") + bare(t["M"][0]) + E("».", "»."))

# 1.4 language
@kind("r_word", lambda t: "V" in t)
def _(R, t):
    (ru, kk), o = t["V"]
    return mc(E(f"Что значит в тексте «{ru}»?", f"Мәтіндегі «{kk}» {'тіркесі' if ' ' in kk else 'сөзі'} нені білдіреді?"), o[0], o[1:],
              E(f"Подставьте значение в предложение: «{ru}» здесь — «", f"Мағынасын сөйлемге қойып көріңіз: «{kk}» бұл жерде — «") + o[0] + E("». Остальные варианты в этом месте смысла не дают.", "». Қалған нұсқалар бұл жерде мағына бермейді."))
STYLE = {"sci": (E("Научно-популярный", "Ғылыми-көпшілік стиль"), E("Точные факты и термины, спокойный тон, нет личных чувств автора.", "Нақты деректер мен терминдер, байсалды баяндау, автордың жеке сезімі жоқ.")),
         "pub": (E("Публицистический", "Публицистикалық стиль"), E("Автор обращается к широкому читателю, говорит о важном для общества и показывает своё отношение.", "Автор көпшілікке арнап, қоғамға маңызды мәселені айтады және өз көзқарасын білдіреді.")),
         "off": (E("Официально-деловой", "Ресми іс қағаздары стилі"), E("Правила, сроки и условия названы точно и без эмоций.", "Ереже, мерзім және шарттар дәл әрі сезімсіз айтылған.")),
         "art": (E("Художественный", "Көркем әдебиет стилі"), E("Автор создаёт образы и настроение, есть герои или картины природы.", "Автор бейне мен көңіл күй жасайды, кейіпкерлер немесе табиғат көрінісі бар.")),
         "conv": (E("Разговорный", "Ауызекі сөйлеу стилі"), E("Живое обращение к знакомому человеку, восклицания и простые разговорные слова.", "Таныс адамға тікелей сөйлеу, леп белгілі сөйлемдер мен қарапайым ауызекі сөздер."))}
@kind("r_style", lambda t: t["kind"] != "-")
def _(R, t):
    k = t["kind"]; near = {"sci": "pub", "pub": "sci", "art": "pub"}.get(k); w = [v[0] for x, v in STYLE.items() if x not in (k, near)]; R.shuffle(w)
    return mc(E("К какому стилю относится текст?", "Мәтін қай стильге жатады?"), STYLE[k][0], w, STYLE[k][1])

IDIOM, DEV = [], []
for l in lines("words"):
    k, v = l[0], l[1:].strip()
    if k == "I":
        ru, kk, g = two(v); IDIOM.append(([x.split("=")[0].strip() for x in (ru, kk)], [x.split("=")[1].strip() for x in (ru, kk)], g))
    else:
        k, v = v.split(" ", 1); DEV.append((k, E(*two(v))))
# Meanings that are too close to stand side by side.
CLOSE = [set(x.split()) for x in ["fear shame sad", "idle careless nohelp passive", "silent lie sincere talk", "calm patience peace", "help nohelp hinder kind", "glad praise respect", "many choice few", "fast early hard", "anger fear shame", "ignore silent careless", "skill experience work", "confused choice", "risk back", "near far", "settle back", "same different", "exaggerate lie praise"]]
close = lambda a, b: a == b or any(a in c and b in c for c in CLOSE)
def others(R, g): w = [x for x in IDIOM if not close(g, x[2])]; R.shuffle(w); return w[:3]
@tpl("r_idiom", 2)
def _(R):
    (ru, kk), m, g = R.choice(IDIOM)
    return mc(E(f"Что значит выражение «{ru}»?", f"«{kk}» тіркесі нені білдіреді?"), E(*m), [E(*x[1]) for x in others(R, g)],
              E(f"Это устойчивое выражение, слова в нём нельзя понимать буквально: «{ru}» значит «{m[0]}».", f"Бұл — тұрақты тіркес, сөздерін тура мағынада түсінуге болмайды: «{kk}» дегені — «{m[1]}»."), key="r_idiom|" + g)
@tpl("r_mean", 2)
def _(R):
    (ru, kk), m, g = R.choice(IDIOM)
    return mc(E(f"Какое выражение имеет значение «{m[0]}»?", f"Қай тіркестің мағынасы «{m[1]}»?"), E(ru, kk), [E(*x[0]) for x in others(R, g)],
              E(f"«{ru}» значит «{m[0]}».", f"«{kk}» дегені — «{m[1]}»."), key="r_mean|" + g)
DEVICE = {"metaphor": (E("Метафора", "Метафора"), E("один предмет назван именем другого, без слова «как»", "бір зат екіншісінің атымен аталған, «сияқты» деген сөз жоқ")),
          "simile": (E("Сравнение", "Теңеу"), E("один предмет сопоставлен с другим словами «как», «словно», «будто»", "бір зат екіншісіне «-дай/-дей, -тай/-тей» жұрнағы немесе «сияқты» сөзі арқылы теңелген")),
          "person": (E("Олицетворение", "Кейіптеу"), E("неживому приписаны действия и чувства человека", "жансыз затқа адамның әрекеті мен сезімі берілген")),
          "hyper": (E("Гипербола", "Әсірелеу (гипербола)"), E("нарочитое преувеличение", "әдейі асыра айту")),
          "anti": (E("Антитеза", "Шендестіру (антитеза)"), E("противоположные понятия поставлены рядом", "қарама-қарсы ұғымдар қатар қойылған")),
          "rhet": (E("Риторический вопрос", "Риторикалық сұрақ"), E("вопрос, на который не ждут ответа: он уже содержит мысль автора", "жауабы күтілмейтін сұрақ: онда автордың ойы тұр")),
          "repeat": (E("Повтор", "Қайталау"), E("слово намеренно повторяется, чтобы усилить впечатление", "әсерді күшейту үшін сөз әдейі қайталанған"))}
# A sentence can hold two devices at once: these pairs never meet among the choices.
BOTH = {"metaphor": "person hyper simile anti", "simile": "metaphor hyper", "person": "metaphor hyper", "hyper": "metaphor person simile", "anti": "metaphor repeat rhet", "rhet": "anti metaphor repeat", "repeat": "anti rhet metaphor"}
@tpl("r_device", 2)
def _(R):
    k, ex = R.choice(DEV); w = [v[0] for x, v in DEVICE.items() if x != k and x not in BOTH[k].split()]; R.shuffle(w)
    if k == "metaphor": w = [DEVICE[x][0] for x in ("rhet", "repeat", "simile")]
    return mc(E("Какое средство языка использовано в предложении? ", "Сөйлемде қандай көркемдегіш құрал қолданылған? ") + ex, DEVICE[k][0], w,
              DEVICE[k][0] + E(": ", ": ") + DEVICE[k][1] + E(".", "."), key="r_device|" + ex.v[1])
@tpl("r_which", 3)
def _(R):
    k, ex = R.choice([x for x in DEV if x[0] != "metaphor"]); w = [x for x in DEV if x[0] != k and x[0] not in BOTH[k].split() and k not in BOTH[x[0]].split()]; R.shuffle(w)
    name = {"simile": ("сравнение", "теңеу"), "person": ("олицетворение", "кейіптеу"), "hyper": ("гипербола", "әсірелеу (гипербола)"), "anti": ("антитеза", "шендестіру (антитеза)"), "rhet": ("риторический вопрос", "риторикалық сұрақ"), "repeat": ("повтор", "қайталау")}[k]
    return mc(E(f"В каком предложении есть {name[0]}?", f"Қай сөйлемде {name[1]} бар?"), ex, [x[1] for x in w],
              E("Здесь ", "Мұнда ") + DEVICE[k][1] + E(": ", ": ") + ex + E(".", "."), key="r_which|" + ex.v[1])

# 1.5 two texts
PAIRS = []
for l in lines("pairs"):
    k, v = l[0], l[1:].strip()
    if k == "@": i, lv = v.split(); cur = dict(id=i, lv=int(lv), a=[], b=[], c=[]); PAIRS.append(cur)
    elif k == "S": cur["S"] = both(v)
    elif k in "WABC": cur[k] = E(*two(v))
    else: cur[k].append(E(*two(v)))
for x in PAIRS: assert [len(x[k]) for k in "abc"] == [3, 3, 2] and all(k in x for k in "WABCS"), x["id"]
def side(x, j, lang):
    pos, args, last = (x["A"], x["a"], x["c"][0]) if j == 0 else (x["B"], x["b"], x["c"][1])
    return " ".join([pos.v[lang], *[a.v[lang] + "." for a in args], last.v[lang]])
def spread(x): return {"title": E("Два мнения", "Екі пікір"), "text": E(*[f"**{w} 1.** {side(x, 0, lg)}\n\n**{w} 2.** {side(x, 1, lg)}" for w, lg in (("Автор", 1), ("Автор", 2))])}
def pair(name, lift=0):
    def w(f):
        for lv in (1, 2, 3):
            pool = [x for x in PAIRS if x["lv"] == lv]; KINDS.setdefault(name, []).append(f"{name}_{lv}")
            def make(R, pool=pool):
                x = R.choice(pool); q = f(R, x)
                return {"p": spread(x), **q, "key": f"{name}|{x['id']}|{q.pop('n', '')}"}
            tpl(f"{name}_{lv}", min(3, lv + lift))(make)
        return f
    return w
@pair("p_about")
def _(R, x):
    w = [y["W"] for y in PAIRS if y is not x]; R.shuffle(w)
    return mc(E("О чём спорят авторы?", "Авторлар не туралы дауласады?"), x["W"], w, E("Автор 1: «", "1-автор: «") + bare(x["A"]) + E("». Автор 2: «", "». 2-автор: «") + bare(x["B"]) + E("».", "»."))
@pair("p_only")
def _(R, x):
    j = R.randrange(2); mine, other = (x["a"], x["b"]) if j == 0 else (x["b"], x["a"]); i = R.randrange(3)
    return mc(E(f"Какой довод приводит только автор {j + 1}?", f"Қай дәлелді тек {j + 1}-автор келтіреді?"), mine[i], list(other),
              E(f"Остальные доводы принадлежат автору {2 - j}: он защищает ", f"Қалған дәлелдер {2 - j}-авторға тиесілі: ол ") + x["S"][1 - j] + E(".", " қорғайды."), n=j)
@pair("p_agree", 1)
def _(R, x):
    return mc(E("С чем согласны оба автора?", "Екі автор неге келіседі?"), x["C"], [R.choice(x["a"]), R.choice(x["b"]), bare(x["A"])],
              E("Автор 1: «", "1-автор: «") + bare(x["c"][0]) + E("». Автор 2: «", "». 2-автор: «") + bare(x["c"][1]) + E("». Остальное говорит только один из них.", "». Қалғанын тек біреуі ғана айтады."))
@pair("p_differ")
def _(R, x):
    s, z = x["S"]; say = lambda a, b: E("Первый автор за ", "Бірінші автор ") + a + E(", второй за ", ", екіншісі ") + b + E(".", " қолдайды."); same = lambda a: E("Оба автора за ", "Екі автор да ") + a + E(".", " қолдайды.")
    return mc(E("Чем различаются позиции авторов?", "Авторлардың көзқарасы немен ерекшеленеді?"), say(s, z), [say(z, s), same(s), same(z)], E("Автор 1: «", "1-автор: «") + bare(x["A"]) + E("». Автор 2: «", "». 2-автор: «") + bare(x["B"]) + E("».", "»."))
@pair("p_answer", 1)
def _(R, x):
    i = R.randrange(3); rest = [b for j, b in enumerate(x["b"]) if j != i]
    return mc(E("Как автор 2 отвечает на довод «", "2-автор «") + x["a"][i] + E("»?", "» деген дәлелге қалай жауап береді?"), x["b"][i], rest + [R.choice([a for j, a in enumerate(x["a"]) if j != i])],
              E("Ответ должен касаться того же самого, что и довод: «", "Жауап дәлелмен бір мәселе туралы болуы керек: «") + x["b"][i] + E("».", "»."), n=i)
@pair("p_against", 1)
def _(R, x):
    i = R.randrange(3); rest = [a for j, a in enumerate(x["a"]) if j != i]
    return mc(E("Какой довод автора 1 опровергают слова «", "«") + x["b"][i] + E("»?", "» деген сөз 1-автордың қай дәлелін теріске шығарады?"), x["a"][i], rest + [R.choice([b for j, b in enumerate(x["b"]) if j != i])],
              E("Оба высказывания об одном и том же: «", "Екі пікір де бір мәселе туралы: «") + x["a"][i] + E("» и «", "» және «") + x["b"][i] + E("».", "»."), n=i)
# One opinion alone is good practice for the main idea too.
@pair("p_claim")
def _(R, x):
    j = R.randrange(2); mine, other, args = (x["A"], x["B"], x["a"]) if j == 0 else (x["B"], x["A"], x["b"]); w = R.sample(args, 2)
    return {**mc(E("Какова главная мысль автора?", "Автордың негізгі ойы қандай?"), bare(mine), [bare(other), *w], E("Остальное либо доводы, которые подкрепляют эту мысль, либо чужое мнение.", "Қалғаны — не осы ойды бекітетін дәлелдер, не өзгенің пікірі."), n=j), "p": {"title": E("Текст", "Мәтін"), "text": E(side(x, j, 1), side(x, j, 2))}}

# ---- mocks: three texts each, 2 + 3 + 5 questions --------------------------------
MOCK = {}
for l in lines("mock-1") + lines("mock-2"):
    k, v = l[0], l[1:].strip()
    if k == "@": n, size = int(v[:-1]), v[-1]; cur = MOCK.setdefault(n, {})[size] = dict(s=[], body=[], q=[], src=None, poem=False)
    elif k == ".": cur["s"].append(two(v)); cur["body"].append(two(v))
    elif k == "+": cur["body"].append(two(v))
    elif k == "=": cur["body"].append([f"\n\n**{x}.**" for x in two(v)])
    elif k == "S": cur["src"] = two(v)
    elif k == "?":
        t, d, rest = v.split(" ", 2); a, n_ = marked(rest); cur["q"].append([t, int(d), *ask(a), n_, None])
    elif k == "!": cur["q"][-1][-1] = E(*two(v))
def mock_part(R, lv, pick, slots, n):
    """The ready texts of mock n."""
    out = []
    for size, count in zip("sml", (2, 3, 5)):
        t = MOCK[n][size]; assert len(t["q"]) == count, (n, size)
        text = E(*[" ".join(s[j] for s in t["body"]).replace(" \n", "\n").strip() for j in (0, 1)])
        p = {"title": E(*t["src"]) if t["src"] else E("Текст", "Мәтін"), "text": text}
        for i, (topic, d, q, o, proof, why) in enumerate(t["q"]):
            assert proof or why, (n, size, i)
            e = why if why else quote(t, proof[0])
            raw = {**mc(q, o[0], o[1:], e), "p": p}
            v = {lg: build(raw, lg, random.Random(seed("reading", n, size, i))) for lg in (1, 2)}
            assert None not in v.values(), (n, size, i)
            out.append({"f": "r_mock", "i": f"{size}{i}", "t": topic, "d": d, "q": v})
    return out
