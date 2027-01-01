"""ACT Mathematics: number questions that the other modules do not have. The rest comes from the templates of algebra, functions, geometry and data."""
import math
from .core import *
def sup(n): return {1: "st", 2: "nd", 3: "rd"}.get(n % 10 if n % 100 not in (11, 12, 13) else 0, "th")
@tpl("am_lcm", 1)
def _(R):
    a, b = R.sample([4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 24], 2); l = math.lcm(a, b)
    if l in (a, b) or l > 180: return None
    x, y = R.choice([("A red lamp flashes every {} seconds and a green lamp every {} seconds.", "Both flash now. After how many seconds will they next flash together?"), ("One bus leaves the station every {} minutes and another every {} minutes.", "They have just left together. In how many minutes will they next leave together?"), ("Bolts are sold in packs of {} and nuts in packs of {}.", "What is the smallest number of bolts that one can buy to have exactly as many nuts?")])
    return mc(f"{x.format(a, b)} {y}", l, [a * b, a + b, math.gcd(a, b), 2 * l], f"We need the least common multiple of {a} and {b}. Multiples of {max(a, b)}: {', '.join(str(max(a, b) * i) for i in range(1, l // max(a, b) + 1))}. The first one that {min(a, b)} divides is {l}.", pos=True)
@tpl("am_gcf", 2)
def _(R):
    g = R.choice([4, 6, 8, 9, 12, 14, 15, 18]); p, q = R.sample(range(2, 9), 2)
    if math.gcd(p, q) > 1: return None
    a, b = g * p, g * q; x = R.choice([f"A florist has {a} roses and {b} lilies and wants to make equal bouquets without flowers left over. What is the greatest possible number of bouquets?", f"A floor of {a} dm by {b} dm is covered with equal square tiles, and no tile is cut. What is the greatest possible side of a tile, in dm?", f"Two ropes of {a} m and {b} m are cut into pieces of the same length, with nothing left over. What is the greatest possible length of a piece, in meters?"])
    return mc(x, g, [g // 2 if g % 2 == 0 else g // 3, a * b // g, p + q, g * 2], f"We need the greatest common factor of {a} and {b}. ${a} = {g} \\cdot {p}$ and ${b} = {g} \\cdot {q}$, and {p} and {q} have no common factor. The answer is {g}.", pos=True)
@tpl("am_unitdig", 3)
def _(R):
    b = R.choice([2, 3, 7, 8, 12, 13, 17, 18, 22, 23]); n = R.randint(21, 99); cyc = [pow(b, i, 10) for i in range(1, 5)]; r = pow(b, n, 10); w = [x for x in cyc if x != r] + [5]
    return mc(f"What is the units digit of ${b}^{{{n}}}$?", r, w[:3], f"The units digits of the powers of {b} repeat: {', '.join(map(str, cyc))}, and again from the beginning. ${n} = 4 \\cdot {n // 4}{f' + {n % 4}' if n % 4 else ''}$, so the digit is the {['fourth', 'first', 'second', 'third'][n % 4]} in the row: {r}.", num=False)
@tpl("am_sci", 2)
def _(R):
    a, b = R.choice([(3, 4), (6, 5), (8, 4), (5, 7), (2, 9), (4, 9), (7, 6)]); m, n = R.randint(4, 9), R.randint(-7, -2); p = a * b; e = m + n; c, k = (p / 10, e + 1) if p >= 10 else (p, e); f = lambda c, k: f"${dec(c)} \\times 10^{{{k}}}$"
    return mc(f"What is $({a} \\times 10^{{{m}}})({b} \\times 10^{{{n}}})$ in scientific notation?", f(c, k), [f(c, k - 1), f(c, k + 1), f(c, m * n), f(a + b if a + b < 10 else (a + b) / 10, e)], f"Multiply the numbers and add the exponents: ${a} \\cdot {b} = {p}$ and ${m} + ({n}) = {e}$. In scientific notation the first factor lies between 1 and 10, so the result is {f(c, k)}.")
@tpl("am_between", 1)
def _(R):
    k = R.randint(4, 14); n = R.randint(k * k + 1, (k + 1) ** 2 - 1); return mc(f"Between which two consecutive integers does $\\sqrt{{{n}}}$ lie?", f"{k} and {k + 1}", [f"{k - 1} and {k}", f"{k + 1} and {k + 2}", f"{n // 2} and {n // 2 + 1}"], f"${k}^2 = {k * k}$ and ${k + 1}^2 = {(k + 1) ** 2}$. Since {n} lies between them, its root lies between {k} and {k + 1}.")
@tpl("am_irr", 2)
def _(R):
    s = R.choice([2, 3, 5, 6, 7, 10]); a, b = R.choice([(2, 8), (3, 12), (2, 18), (5, 20), (3, 27), (2, 32)]); q = R.choice([4, 9, 16, 25, 36]); x, y = R.choice([(1, 3), (2, 7), (5, 9)])
    rat = [f"$\\sqrt{{{a}}} \\cdot \\sqrt{{{b}}}$", f"$\\sqrt{{{q}}} + {s}$", f"$\\frac{{{x}}}{{{y}}}$", f"$\\sqrt{{\\frac{{{q}}}{{49}}}}$"]; w = R.sample(rat, 3); r = R.choice([f"$\\sqrt{{{q}}} + \\sqrt{{{s}}}$", f"${R.randint(2, 9)}\\sqrt{{{s}}}$", f"$\\frac{{\\pi}}{{{R.randint(2, 9)}}}$"]); return mc("Which of the following numbers is irrational?", r, w, f"The other three are rational: a fraction of integers, or a root that comes out as a whole number or a fraction, for example $\\sqrt{{{a}}} \\cdot \\sqrt{{{b}}} = \\sqrt{{{a * b}}} = {math.isqrt(a * b)}$. {r} cannot be written as a fraction of two integers.", key=r + "".join(sorted(w)))
@tpl("am_order", 2)
def _(R):
    fs = R.sample([F(1, 2), F(2, 3), F(3, 4), F(3, 5), F(5, 8), F(4, 7), F(5, 9), F(7, 10), F(5, 6), F(7, 12)], 3); o = sorted(fs); import itertools; t = lambda p: ", ".join(f"${fr(x)}$" for x in p); w = [t(p) for p in itertools.permutations(fs) if list(p) != o]; w = [t(o[::-1])] + R.sample([x for x in w if x != t(o[::-1])], 2)
    return mc("Which list shows the numbers in order from least to greatest?", t(o), w, f"As decimals: {', '.join(f'${fr(x)} \\approx {float(x):.3f}$' for x in o)}.", key=t(o))
@tpl("am_cycle", 2)
def _(R):
    k = R.choice([5, 6, 7]); n = R.randint(40, 200); f = R.choice(["abc", "day"]) if k == 7 else "abc"
    if f == "day":
        D = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(); a = R.randrange(7); r = D[(a + n) % 7]; return mc(f"Today is {D[a]}. What day of the week will it be in {n} days?", r, [D[(a + n + 1) % 7], D[(a + n - 1) % 7], D[a] if n % 7 else D[(a + 3) % 7]], f"The days repeat every 7 days. ${n} = 7 \\cdot {n // 7} + {n % 7}$, so we count {n % 7} days from {D[a]}: {r}.")
    c = R.sample(["red", "blue", "green", "white", "yellow", "black", "pink"], k); r = c[(n - 1) % k]; return mc(f"Beads are put on a string in the repeating order {', '.join(c)}. What color is the {n}{sup(n)} bead?", r, R.sample([x for x in c if x != r], 3), f"The colors repeat after {k} beads. ${n} = {k} \\cdot {n // k} + {n % k}$. " + (f"The remainder is {n % k}, so the bead has the color number {n % k} in the list: {r}." if n % k else f"The remainder is 0, so it is the last color in the list: {r}."))
@tpl("am_digits", 3)
def _(R):
    a, b = R.randint(10, 99), R.choice([7, 9, 11, 13, 37, 27]); import itertools; m = R.randint(20, 90)
    rep = {7: "142857", 9: "1", 11: "09", 13: "076923", 37: "027", 27: "037"}[b]; r = rep[(m - 1) % len(rep)]
    if b == 9: return None
    return mc(f"The decimal form of $\\frac{{1}}{{{b}}}$ is $0.\\overline{{{rep}}}$. What is the {m}{sup(m)} digit after the decimal point?", r, R.sample([x for x in "0123456789" if x != r and (x in rep or R.random() < .5)] or ["1", "4", "8"], 3) if len(set(rep)) > 3 else [x for x in dict.fromkeys(rep + "518") if x != r][:3], f"The digits repeat in blocks of {len(rep)}. ${m} = {len(rep)} \\cdot {m // len(rep)} + {m % len(rep)}$, so we take the {'last digit' if m % len(rep) == 0 else ['', 'first', 'second', 'third', 'fourth', 'fifth'][m % len(rep)] + ' digit'} of the block {rep}: {r}.")
@tpl("am_mult", 3)
def _(R):
    a, b = R.sample([3, 4, 5, 6, 7, 8, 9], 2); l = math.lcm(a, b); n = R.randint(8, 30) * 10
    if l in (a, b): return None
    A, B, C = n // a, n // b, n // l; r = A + B - C; return mc(f"How many integers from 1 to {n} are divisible by {a} or by {b}?", r, [A + B, r - C, n - r, A + B + C], f"Divisible by {a}: {A}. Divisible by {b}: {B}. The multiples of {l} were counted twice, and there are {C} of them. ${A} + {B} - {C} = {r}$.", pos=True)
@tpl("am_abs", 1)
def _(R):
    a, b, c = R.randint(2, 9), R.randint(10, 19), R.randint(2, 7); r = abs(a - b) - c * abs(-a); return mc(f"What is $|{a} - {b}| - {c}|{-a}|$?", r, [(a - b) - c * a, abs(a - b) + c * a, abs(a - b) - c - a], f"$|{a} - {b}| = {b - a}$ and $|{-a}| = {a}$. Then ${b - a} - {c} \\cdot {a} = {r}$.")
@tpl("am_logic", 2)
def _(R):
    k = R.randrange(4); p = R.choice(["$m$ and $n$ are odd integers.", "$m$ is an even and $n$ an odd integer."]); odd = p[11] == "a" and "odd integers" in p
    od = [("$m + n$", 0), ("$mn$", 1), ("$m + n + 1$", 1), ("$2m + n$", 1), ("$m^2 + n$", 0), ("$m^2 + n^2$", 0), ("$3m + 2n$", 1)] if "odd integers" in p else [("$m + n$", 1), ("$mn$", 0), ("$m + n + 1$", 0), ("$m + 2n$", 0), ("$m^2 + n^2$", 1), ("$3m + n$", 1), ("$m(n + 1)$", 0)]
    want = R.randrange(2); r = R.choice([x for x, v in od if v == want]); w = [x for x, v in od if v != want]
    if len(w) < 3: return None
    w = R.sample(w, 3); return mc(f"{p} Which expression is always {'odd' if want else 'even'}?", r, w, f"Try small numbers, for example {'$m = 1$, $n = 3$' if 'odd integers' in p else '$m = 2$, $n = 1$'}: {r} is {'odd' if want else 'even'}, and the other three are {'even' if want else 'odd'}. Parity does not depend on which numbers of this kind we take.", key=p + r + "".join(sorted(w)))
@tpl("am_recipe", 1)
def _(R):
    a, b = R.choice([(4, 6), (6, 4), (8, 12), (6, 9), (4, 10), (12, 8)]); q = R.choice([F(1, 2), F(3, 4), F(3, 2), F(5, 2), F(2, 3), F(9, 4)]); r = q * b / a; w = [q * a / b, q + F(b - a, 4) if b > a else q / 3, q * 2 if r != q * 2 else q * 3, r + F(1, 2)]
    s = lambda x: f"${fr(x)}$" if x < 1 or x.denominator == 1 else f"${x.numerator // x.denominator}\\frac{{{x.numerator % x.denominator}}}{{{x.denominator}}}$"; w = [x for x in w if x > 0 and x != r]; return mc(f"A recipe for {a} people needs {s(q)} cups of flour. How many cups are needed for {b} people?", s(r), [s(x) for x in dict.fromkeys(w)], f"One person needs ${fr(q)} \\div {a} = {fr(q / a)}$ cup. For {b} people this is ${fr(q / a)} \\cdot {b} = {fr(r)}${', or ' + s(r) if r > 1 and r.denominator > 1 else ''}.")
W = str.split
PLAN = {
 "2.1": W("am_lcm am_gcf am_unitdig am_sci am_between am_irr am_order am_cycle am_digits am_mult am_abs am_logic am_recipe cx_mul cx_div cx_mod cx_pow cx_real powers powpow ratexp radsum radrat pc_mat_det pc_mat_mul pc_mat_vec pc_mat_dim vec_lin vec_len vec_dot ratio ratio3 rate kmh density mapscale twostep pct_of pct_what pct_inc pct_rev pct_two pct_tax pct_change"),
 "2.2": W("lin_both lin_frac lin_paren lin_expr lin_twofrac literal lin_word lin_consec sys_add sys_sub sys_word sys_mix sys_none ineq ineq_flip ineq_max ineq_two absineq expand sqbin polysub factor factor2 ratsimp fracadd diffsq quadroots quadirr vieta disc linquad radeq abseq rateq expeq logeq quadineq polyzero"),
 "2.3": W("fn_eval fn_find fn_two fn_table fn_model fn_comb fn_param domain compose inverse parity piecewise quadval zeros vertex quadmin ballmax shift growth halflife exptab logval logsum logbase trigval trigrange pythid periodic pc_sin_amp pc_sin_eq arith_n arith_d arith_sum geo_n geo_sum recur"),
 "2.4": W("tri_area rect_per trap_area circ_area box_vol cyl_vol sphere pyr_vol scale_area shaded ang_tri ang_iso ang_ext ang_par ang_alg poly_ang similar shadow tri_ineq midline pyth pyth_irr sohcah cofunc elev t3060 circ_eq circ_gen arc inscr tangent chord slope perp parallel line_ps line_tri dist midpoint lawcos lawsin cube_diag"),
 "2.5": W("mean median moderange meanmiss freqmean combmean meanrem outlier sdcomp prob1 twoway dice relfreq orprob indep noreplace comb perm combtwo digits combprob predict lbf_slope lbf_line lin_or_exp variance binom generalize causal")}
