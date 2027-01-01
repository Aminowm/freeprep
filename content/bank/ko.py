"""Korean for the TOPIK questions: particles and verb endings are computed, not typed.

In the text files  [을]  becomes 을 or 를 after the word before it, and  <먹다 t>  becomes
먹었어요 in a dialogue and 먹었습니다 in a written text.
"""
import re

BASE = 0xAC00
CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
JUNG = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
JONG = ["", *"ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ"]
def split(c):
    n = ord(c) - BASE; return CHO[n // 588], JUNG[n % 588 // 28], JONG[n % 28]
def join(a, b, c=""): return chr(BASE + CHO.index(a) * 588 + JUNG.index(b) * 28 + JONG.index(c))
def final(word):
    """The last consonant of a word, '' when it ends in a vowel. Digits are read as 영 일 이 삼…"""
    w = re.sub(r"[^가-힣0-9]+$", "", word); c = w[-1]
    return split("영일이삼사오육칠팔구"[int(c)])[2] if c.isdigit() else split(c)[2]

PAIRS = {"은": ("은", "는"), "이": ("이", "가"), "을": ("을", "를"), "과": ("과", "와"), "이나": ("이나", "나"), "이에요": ("이에요", "예요"), "이었": ("이었", "였"), "아": ("아", "야"),
         "이지요": ("이지요", "지요"), "이라서": ("이라서", "라서"), "이지만": ("이지만", "지만"), "이라고": ("이라고", "라고"), "이라는": ("이라는", "라는")}
def particles(s):
    def f(m):
        end = final(m[1]); p = m[2]
        if p == "으로": return m[1] + ("로" if end in ("", "ㄹ") else "으로")
        return m[1] + PAIRS[p][0 if end else 1]
    while True:
        t = re.sub(r"([^\[\]]*[가-힣0-9][^\[\]가-힣0-9]*)\[([가-힣]+)\]", f, s, count=1)
        if t == s: return s
        s = t

P_REG = set("입 잡 좁 씹 뽑 접 업 집".split()); D_IRR = {"듣", "걷", "묻", "싣"}; S_IRR = {"낫", "짓", "붓", "잇"}; RU_REG = ("들르", "따르", "치르")
def open_stem(st):
    """The stem before 아/어, with the vowel joined: 마시 → 마셔, 춥 → 추워."""
    head, c = st[:-1], st[-1]; a, b, t = split(c)
    if c == "하": return head + "해"
    if t == "ㅂ" and c not in P_REG: return head + join(a, b) + ("와" if c == "돕" else "워")
    if c in D_IRR: t = "ㄹ"; c = join(a, b, t)
    if c in S_IRR: return head + join(a, b) + ("아" if b in "ㅏㅗ" else "어")
    if t: return head + c + ("아" if b in "ㅏㅗ" else "어")
    if b == "ㅡ":
        prev = split(head[-1]) if head else None; bright = prev and prev[1] in "ㅏㅗ"
        if c == "르" and not st.endswith(RU_REG): return head[:-1] + join(prev[0], prev[1], "ㄹ") + ("라" if bright else "러")
        return head + join(a, "ㅏ" if bright else "ㅓ")
    return head + {"ㅏ": c, "ㅓ": c, "ㅐ": c, "ㅔ": c, "ㅕ": c, "ㅗ": join(a, "ㅘ"), "ㅜ": join(a, "ㅝ"), "ㅣ": join(a, "ㅕ"), "ㅚ": join(a, "ㅙ"), "ㅟ": c + "어", "ㅢ": c + "어"}[b]
def eu_stem(st):
    """The stem before 으 endings: 먹 → 먹으, 춥 → 추우, 살 → 살, 가 → 가."""
    head, c = st[:-1], st[-1]; a, b, t = split(c)
    if t == "ㅂ" and c not in P_REG: return head + join(a, b) + "우"
    if c in D_IRR: return head + join(a, b, "ㄹ") + "으"
    if c in S_IRR: return head + join(a, b) + "으"
    return st + "으" if t and t != "ㄹ" else st
def add(s, t):
    """Puts a last consonant under an open syllable. ㄹ at the end gives way."""
    a, b, c = split(s[-1]); return s[:-1] + join(a, b, t)
def ss(s): return add(s, "ㅆ")

def conj(lemma, form, yo):
    """p present, t past, f future, w wish, h and ht with respect."""
    if lemma == "이다": return {"p": "[이에요]" if yo else "입니다", "t": "[이었]" + ("어요" if yo else "습니다")}[form]
    if lemma.endswith("아니다") and form == "p": return lemma[:-1] + ("에요" if yo else "") if yo else lemma[:-2] + "닙니다"
    st = lemma[:-1]
    if form == "p":
        if yo: return open_stem(st) + "요"
        t = split(st[-1])[2]; return add(st, "ㅂ") + "니다" if t in ("", "ㄹ") else st + "습니다"
    if form == "t": return ss(open_stem(st)) + ("어요" if yo else "습니다")
    if form == "f": return add(eu_stem(st), "ㄹ") + (" 거예요" if yo else " 겁니다")
    if form == "w": return st + ("고 싶어요" if yo else "고 싶습니다")
    e = eu_stem(st); e = add(e, "") if split(e[-1])[2] == "ㄹ" else e
    if form == "h": return e + ("세요" if yo else "십니다")
    if form == "ht": return e + ("셨어요" if yo else "셨습니다")
    raise KeyError(form)
def verbs(s, yo): return re.sub(r"<([가-힣 ]+다) (\w+)>", lambda m: conj(m[1], m[2], yo), s)
def ko(s, yo=False): return particles(verbs(s, yo))

KNOWN = """먹다 p 먹어요 먹습니다|가다 p 가요 갑니다|오다 p 와요 옵니다|보다 t 봤어요 봤습니다|마시다 p 마셔요 마십니다|배우다 t 배웠어요 배웠습니다|살다 p 살아요 삽니다|살다 f 살_거예요 살_겁니다
춥다 p 추워요 춥습니다|돕다 t 도왔어요 도왔습니다|입다 p 입어요 입습니다|듣다 t 들었어요 들었습니다|받다 p 받아요 받습니다|걷다 f 걸을_거예요 걸을_겁니다|모르다 p 몰라요 모릅니다|부르다 t 불렀어요 불렀습니다
바쁘다 p 바빠요 바쁩니다|예쁘다 t 예뻤어요 예뻤습니다|쓰다 p 써요 씁니다|크다 p 커요 큽니다|낫다 t 나았어요 나았습니다|웃다 p 웃어요 웃습니다|공부하다 t 공부했어요 공부했습니다|되다 p 돼요 됩니다|되다 f 될_거예요 될_겁니다
쉬다 t 쉬었어요 쉬었습니다|보내다 t 보냈어요 보냈습니다|바꾸다 f 바꿀_거예요 바꿀_겁니다|주다 t 줬어요 줬습니다|만들다 h 만드세요 만드십니다|읽다 ht 읽으셨어요 읽으셨습니다|가다 h 가세요 가십니다|있다 p 있어요 있습니다|없다 t 없었어요 없었습니다
어렵다 f 어려울_거예요 어려울_겁니다|아니다 p 아니에요 아닙니다|놀다 w 놀고_싶어요 놀고_싶습니다|끝나다 t 끝났어요 끝났습니다|기다리다 t 기다렸어요 기다렸습니다|닫다 p 닫아요 닫습니다|들르다 t 들렀어요 들렀습니다|고프다 p 고파요 고픕니다|힘들다 p 힘들어요 힘듭니다
계시다 p 계셔요 계십니다|켜다 t 켰어요 켰습니다|가깝다 p 가까워요 가깝습니다|맵다 t 매웠어요 매웠습니다|나쁘다 p 나빠요 나쁩니다|외우다 p 외워요 외웁니다|좋다 f 좋을_거예요 좋을_겁니다|싫다 p 싫어요 싫습니다|많다 t 많았어요 많았습니다|앉다 t 앉았어요 앉았습니다
빌리다 t 빌렸어요 빌렸습니다|고르다 t 골랐어요 골랐습니다|짓다 t 지었어요 지었습니다|묻다 t 물었어요 물었습니다|무겁다 p 무거워요 무겁습니다|끄다 t 껐어요 껐습니다|모으다 p 모아요 모읍니다|누르다 t 눌렀어요 눌렀습니다"""
for _x in KNOWN.replace("\n", "|").split("|"):
    _l, _f, _y, _n = (x.replace("_", " ") for x in _x.split(" ")); assert (conj(_l, _f, True), conj(_l, _f, False)) == (_y, _n), (_x, conj(_l, _f, True), conj(_l, _f, False))
