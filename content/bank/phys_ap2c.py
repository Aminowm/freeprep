"""Physics, part 8: AP Physics 2, units 6-7 (waves, modern physics) and free response. English only."""
from .phys import *
from .phys import n_, m_, ok, an, ratio, ANG, trig
from .phys3 import A_, V_, OHM, C_, UC, NC_, VM, UF, PJ, T_, WB, EV, NMM, MEV
from .phys_ap2 import deck, bc
from .calc import frq
from .calc_bc import rep
MM, CMU, MICRO, YRS, LY, MSEC = U("mm"), U("cm"), U("μm"), U("years"), U("light-years"), U("ms")
SND = " The speed of sound is 340 m/s."
HC = " Take $hc = 1240$ eV·nm."

# ---- 6.1 wave properties ----
@tpl("pw_wgraph", 1)
def _(R):
    a, l, v, w = R.choice([1, 2, 3, 4, 5]), R.choice([2, 4, 5, 8, 10]), R.choice([1, 2, 4, 5, 8, 10, 20]), R.randrange(5); g1 = plot((0, 20), (-6, 6), lines=[curve(lambda x: a * math.sin(2 * math.pi * x / l), 0, 20, 160)], xl="x, m", yl="y, cm"); g2 = plot((0, 20), (-6, 6), lines=[curve(lambda x: a * math.sin(2 * math.pi * x / l), 0, 20, 160)], xl="t, s", yl="y, cm")
    f = F(v, l)
    if w == 0: return an(R, "The graph shows a wave on a rope at one moment. What is the wavelength?", l, [F(l, 2), 2 * l, a if a != l else 3 * l], "The wavelength is the distance between two neighboring crests.", M, g=g1)
    if w == 1: return an(R, f"The graph shows a wave on a rope at one moment. The wave moves at {v} m/s. What is its frequency?", f, [v * l, 2 * f, f / 2], f"From the graph $\\lambda = {l}$ m. $f = \\frac{{v}}{{\\lambda}} = \\frac{{{v}}}{{{l}}} = {n_(f)}$.", HZ, g=g1) if ok(f) else None
    if w == 2: return an(R, "The graph shows the motion of one point of a rope while a wave passes. What is the period of the wave?", l, [F(l, 2), 2 * l, a if a != l else 3 * l], "The period is the time between two neighboring crests.", S, g=g2)
    if w == 3: return an(R, f"The graph shows the motion of one point of a rope while a wave passes at {v} m/s. What is the wavelength?", v * l, [F(v, l) if ok(F(v, l)) else 3 * v * l, F(v * l, 2), 2 * v * l], f"From the graph $T = {l}$ s. $\\lambda = vT = {v} \\cdot {l} = {v * l}$.", M, g=g2)
    return an(R, "The graph shows a wave on a rope at one moment. What is the amplitude?", a, [2 * a, F(a, 2), l if l not in (a, 2 * a) else 3 * a], "The amplitude is the greatest distance from the middle position, not the distance from crest to trough.", CM, g=g1)
@tpl("pw_weq", 2)
def _(R):
    a, k, o, w = R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([1, 2, 4, 5, 8, 10, 20]), R.choice([2, 4, 6, 8, 10, 20, 40, 50, 100, 200]), R.randrange(4); l, f = F(2, k), F(o, 2); v = l * f; ks = "" if k == 1 else k
    if not all(map(ok, (l, f, v))): return None
    S_ = f"A wave is described by $y = {a}\\sin({ks}\\pi x - {o}\\pi t)$, where $y$ is in centimeters, $x$ in meters and $t$ in seconds. "
    if w == 0: return an(R, S_ + "What is the wavelength?", l, [F(k), F(k, 2), 2 * l], f"$\\frac{{2\\pi}}{{\\lambda}} = {ks}\\pi$, $\\lambda = {n_(l)}$.", M)
    if w == 1: return an(R, S_ + "What is the frequency?", f, [o, 2 * o, F(2, o)], f"$2\\pi f = {o}\\pi$, $f = {n_(f)}$.", HZ)
    if w == 2: return an(R, S_ + "What is the speed of the wave?", v, [F(k, o), 2 * v, v / 2], f"$\\lambda = {n_(l)}$ m, $f = {n_(f)}$ Hz, $v = \\lambda f = {n_(v)}$.", MS)
    return an(R, S_ + "How many centimeters is it from the lowest to the highest position of a point?", 2 * a, [a, 4 * a, a * l if ok(a * l) else 3 * a], f"The amplitude is {a} cm, so the distance is twice as large.", CM)
@tpl("pw_wten", 2)
def _(R):
    w = R.randrange(3)
    if w == 0:
        v, m = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 100]), R.choice([F(1, 1000), F(1, 500), F(1, 200), F(1, 100), F(1, 50), F(1, 20), F(1, 10)]); t = v * v * m; return an(R, f"A string with a mass of {n_(m * 1000)} g per meter is pulled with a force of {n_(t)} N. What is the speed of a wave on it? Use $v = \\sqrt{{\\frac{{F_T}}{{m/\\ell}}}}$.", v, [v * v, F(v, 2), 2 * v], f"$v = \\sqrt{{\\frac{{{n_(t)}}}{{{n_(m)}}}}} = {v}$.", MS) if ok(t) and 1 <= t <= 500 else None
    k = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)])
    if w == 1: return ratio(R, f"The tension of a string {bc(F(k) * k)}. How does the speed of waves on it change?", k, [F(k) * k, 1, 1 / F(k)], "$v = \\sqrt{\\frac{F_T}{m/\\ell}}$.")
    return ratio(R, f"One string is replaced by another with the same tension. The mass per meter {bc(F(k) * k)}. How does the speed of waves change?", 1 / F(k), [F(k), 1, 1 / (F(k) * k)], "$v = \\sqrt{\\frac{F_T}{m/\\ell}}$: a heavier string carries slower waves.")
@tpl("pw_wint", 2)
def _(R):
    k, w, i = R.choice([2, 3, 4, 5, 10, F(1, 2), F(1, 3)]), R.randrange(3), R.choice([8, 16, 32, 36, 64, 72, 90, 100, 200, 400]); r = R.choice([1, 2, 3, 4, 5, 10])
    if w == 0: return ratio(R, f"The distance to a small source of sound {bc(k)}. The sound spreads equally in all directions. How does its intensity change?", 1 / F(k) ** 2, [1 / F(k), F(k), F(k) ** 2], "The energy spreads over a sphere with the area $4\\pi r^2$, so the intensity is proportional to $\\frac{1}{r^2}$.")
    if w == 1: return ratio(R, f"The amplitude of a wave {bc(k)}, and the frequency does not change. How does the energy of the wave change?", F(k) ** 2, [F(k), 1, 1 / F(k)], "The energy of a wave is proportional to the square of its amplitude.")
    if k < 1: return None
    return an(R, f"A lamp shines equally in all directions. At {r} m from it the intensity of the light is {i} W/m². What is it at {r * k} m?", F(i, k * k), [F(i, k), i, F(i, 2 * k)], f"The distance is {k} times greater, so the intensity is ${k}^2 = {k * k}$ times smaller: ${n_(F(i, k * k))}$.", U("W/m²")) if ok(F(i, k * k)) else None
deck("pw_wdeck", 1, [
 ("What does a wave carry from one place to another?", "Energy, but not matter", ["Matter, but not energy", "Both matter and energy", "Neither matter nor energy"], "The particles of the medium only oscillate around their places."),
 ("What kind of wave is sound in air?", "Longitudinal", ["Transverse", "Electromagnetic", "Transverse near the source and longitudinal far from it"], "The air moves back and forth along the direction of the wave."),
 ("What can you polarize?", "Only transverse waves", ["Only longitudinal waves", "Any waves", "Only sound"], "A longitudinal wave has only one direction of oscillation."),
 ("Two ideal polarizing filters are turned so that their axes are perpendicular. How much light passes through both?", "None", ["Half", "A quarter", "All of it"], "The first filter leaves only one direction of oscillation, and the second one stops it."),
 ("The frequency of the hand that shakes a rope doubles. What happens to the speed of the wave on the rope?", "It does not change", ["It doubles", "It becomes half as high", "It becomes 4 times as high"], "The speed depends on the rope. The wavelength becomes half as long."),
 ("Why can we not hear an explosion on the Moon from space?", "Sound needs a medium", ["Sound is too slow in space", "The Sun absorbs the sound", "The frequency is too high"], "A mechanical wave cannot travel in a vacuum."),
 ("What is true about all electromagnetic waves in a vacuum?", "They have the same speed", ["They have the same wavelength", "They have the same energy", "They are longitudinal"], "It is the speed of light, $3 \\times 10^8$ m/s."),
 ("In which material is sound usually the fastest?", "In a solid", ["In a gas", "In a liquid", "In a vacuum"], "The particles of a solid are connected the most strongly."),
 ("What decides how loud a sound of a given frequency is?", "Its amplitude", ["Its wavelength", "Its speed", "Its period"], "The frequency decides how high the sound is."),
])

# ---- 6.2 Doppler effect ----
@tpl("pw_dsrc", 2)
def _(R):
    near, w = R.random() < .5, R.randrange(2); f = R.choice(range(200, 2001, 10)); u = R.choice([10, 17, 20, 30, 34, 40, 50, 60, 68, 85]); th = R.choice(["an ambulance", "a train", "a police car", "a fire truck", "a motorcycle"]) if u < 60 else "a fast train"
    v = F(340 * f, 340 - u if near else 340 + u) if w else F(f * (340 + u if near else 340 - u), 340)
    if not ok(v, 4) or v.denominator != 1: return None
    o = F(340 * f, 340 + u if near else 340 - u) if w else F(f * (340 - u if near else 340 + u), 340); alt = F(f * (340 + u if near else 340 - u), 340) if w else F(340 * f, 340 - u if near else 340 + u); rd_ = lambda z: F(round(z))
    if w: return an(R, f"{th[0].upper() + th[1:]} with a horn of {f} Hz moves {'toward' if near else 'away from'} a person at rest at {u} m/s. What frequency does the person hear?" + SND, v, [rd_(o), f, rd_(alt) if abs(alt / v - 1) > .05 else None], f"$f' = f\\frac{{v}}{{v {'-' if near else '+'} v_s}} = {f} \\cdot \\frac{{340}}{{{340 - u if near else 340 + u}}} = {n_(v)}$: the sound is {'higher' if near else 'lower'}.", HZ)
    return an(R, f"A person in a car moves at {u} m/s {'toward' if near else 'away from'} a siren at rest with a frequency of {f} Hz. What frequency does the person hear?" + SND, v, [rd_(o), f, rd_(alt) if abs(alt / v - 1) > .05 else None], f"$f' = f\\frac{{v {'+' if near else '-'} v_o}}{{v}} = {f} \\cdot \\frac{{{340 + u if near else 340 - u}}}{{340}} = {n_(v)}$: the sound is {'higher' if near else 'lower'}.", HZ)
@tpl("pw_dspd", 3)
def _(R):
    u, near, w = R.choice([10, 15, 17, 20, 25, 30, 34, 40, 50, 60]), R.random() < .5, R.randrange(3); z = 340 - u if near else 340 + u; g = math.gcd(340, z); f = z // g * R.randint(1, 60); v = F(340 * f, z)
    if not 250 <= f <= 2000: return None
    if w == 0: return an(R, f"A train sounds a horn of {f} Hz. A person at the station hears {n_(v)} Hz. How fast is the train moving?" + SND, u, [2 * u, F(u, 2), u + 10 if u > 20 else 3 * u], f"$\\frac{{f'}}{{f}} = \\frac{{340}}{{340 {'-' if near else '+'} v_s}}$, so $340 {'-' if near else '+'} v_s = \\frac{{340 \\cdot {f}}}{{{n_(v)}}} = {340 - u if near else 340 + u}$ and $v_s = {u}$. It moves {'toward' if near else 'away from'} the person.", MS) if v.denominator == 1 else None
    a, b = R.choice([(9, 8), (8, 7), (7, 6), (6, 5), (17, 16), (18, 17), (35, 33), (5, 4), (11, 10)]); x = F(340 * (a - b), a + b)
    if w == 1: return an(R, f"A car with a horn passes a person. Before it passes, the person hears a frequency {n_(F(a, b)) if ok(F(a, b)) else f'$\\frac{{{a}}}{{{b}}}$'} times as high as after it. How fast is the car moving?" + SND, x, [2 * x, x / 2, x * 3], f"$\\frac{{f_1}}{{f_2}} = \\frac{{340 + v_s}}{{340 - v_s}} = \\frac{{{a}}}{{{b}}}$, so $v_s = 340 \\cdot \\frac{{{a} - {b}}}{{{a} + {b}}} = {n_(x)}$.", MS) if ok(x) else None
    u, q_ = R.choice([(5, 67), (10, 33), (12, 41), (15, 65), (17, 19), (17, 38), (20, 8 * 4), (20, 8 * 5), (20, 8 * 6), (20, 8 * 3), (8, 83)]); z = F(q_ * (340 + u), 340 - u); return an(R, f"A bat flies at {u} m/s toward a wall and sends a sound of {q_} kHz. What frequency does it hear in the echo?" + SND, z, [F(round(F(q_ * (340 - u), 340 + u))), q_, 2 * z - q_ if 2 * z - q_ > z * F(105, 100) else None], f"The wall gets the sound of a moving source, and the bat hears it as a moving listener: $f' = f\\frac{{v + v_b}}{{v - v_b}} = {q_} \\cdot \\frac{{{340 + u}}}{{{340 - u}}} = {n_(z)}$.", U("kHz")) if ok(z, 4) else None
@tpl("pw_dwave", 2)
def _(R):
    u, f, near, w = R.choice([10, 20, 30, 40, 50, 60, 90, 100, 140]), R.choice([50, 100, 200, 250, 400, 500, 1000]), R.random() < .5, R.randrange(2); l = F(340 - u if near else 340 + u, f)
    if not ok(l): return None
    if w: return an(R, f"A source of sound with a frequency of {f} Hz moves at {u} m/s. What is the distance between neighboring crests of the sound {'in front of' if near else 'behind'} the source?" + SND, l, [F(340, f), F(340 + u if near else 340 - u, f), F(u, f) if F(u, f) != l else 2 * l], f"In one period $T = \\frac{{1}}{{{f}}}$ s a crest goes $340T$, and the source follows it by ${u}T$ {'in the same' if near else 'in the opposite'} direction: $\\lambda' = \\frac{{340 {'-' if near else '+'} {u}}}{{{f}}} = {n_(l)}$.", M)
    c = R.choice([2, 4, 5, 10]); s_ = R.choice([1, 2, 3, 4]); g = R.choice([1, 2, 4, 5])
    if s_ >= c: return None
    l = F(c - s_ if near else c + s_, g); return an(R, f"A duck swims at {s_} m/s and makes {g} waves every second. The speed of the waves on the water is {c} m/s. What is the wavelength {'in front of' if near else 'behind'} the duck?", l, [F(c, g), F(c + s_ if near else c - s_, g), F(s_, g) if F(s_, g) != l else 3 * l], f"Every second the front of the waves goes {c} m and the duck {s_} m: {g} waves take {c - s_ if near else c + s_} m, so $\\lambda = {n_(l)}$.", M) if ok(l) else None
@tpl("pw_dlight", 2)
def _(R):
    l, k, red, w = R.choice([400, 450, 480, 500, 550, 600, 650, 656]), R.choice([F(1, 1000), F(1, 500), F(1, 200), F(1, 100), F(1, 50), F(1, 20), F(1, 250)]), R.random() < .7, R.randrange(2); dl = l * k; v = 3 * 10 ** 8 * k; ob = l + dl if red else l - dl
    if not ok(dl): return None
    ob = f"{float(ob):g}"
    if w: return an(R, f"A line of hydrogen with a wavelength of {l} nm is seen at {ob} nm in the light of a galaxy. What is the speed of the galaxy along the line of sight? Use $\\frac{{\\Delta\\lambda}}{{\\lambda}} = \\frac{{v}}{{c}}$ and $c = 3 \\times 10^8$ m/s.", v, [v / 10, v * 2, v * 10], f"$\\Delta\\lambda = {n_(dl)}$ nm, $v = c \\cdot \\frac{{{n_(dl)}}}{{{l}}} = {n_(v)}$. The wavelength is {'longer, so the galaxy moves away' if red else 'shorter, so the galaxy comes closer'}.", MS)
    return mc(f"A spectral line with a wavelength of {l} nm in the laboratory is seen at {ob} nm in the light of a star. How does the star move?", "Away from us" if red else "Toward us", ["Toward us" if red else "Away from us", "Across the line of sight", "It does not move"], f"The light is shifted to {'longer' if red else 'shorter'} waves: the {'redshift of a source that moves away' if red else 'blueshift of a source that comes closer'}.")
@tpl("pw_dcmp", 1)
def _(R):
    c = [("The source moves toward a listener at rest", 1), ("The source moves away from a listener at rest", -1), ("The source is at rest, and a listener moves toward it", 1), ("The source is at rest, and a listener moves away from it", -1), ("The source and a listener move toward each other", 1), ("The source and a listener move away from each other", -1), ("The source and a listener move in the same direction at the same speed", 0), ("The source and a listener are at rest", 0)]
    i, w = R.randrange(len(c)), R.choice(["a whistle", "a siren", "a horn", "a bell", "a violin", "an alarm"]); s, k = c[i]; f = R.choice(range(200, 1001, 20))
    return mc(f"A source of sound is {w} with a frequency of {f} Hz. {s}. What frequency does the listener hear?", [f"Exactly {f} Hz", f"More than {f} Hz", f"Less than {f} Hz"][k], [[f"Exactly {f} Hz", f"More than {f} Hz", f"Less than {f} Hz"][j] for j in (0, 1, 2) if j != k % 3] + ["It is impossible to hear the source"], "The frequency becomes higher when the distance between the source and the listener gets smaller, and lower when it grows.", key=f"{i}{w}")
deck("pw_ddeck", 1, [
 ("A source comes closer to you at a constant speed. What happens to the frequency that you hear while it comes?", "It is higher than the real one and constant", ["It grows all the time", "It falls all the time", "It is equal to the real one"], "The shift depends on the speed, not on the distance. Only the loudness grows."),
 ("An ambulance passes you. What happens to the frequency of its siren?", "It falls", ["It grows", "It does not change", "First it falls, then it grows"], "It is higher than the real one before, and lower after."),
 ("Why are the waves in front of a moving source shorter?", "The source follows its own waves", ["The source makes more waves each second", "The waves move faster in front of the source", "The air in front of the source is denser"], "The speed of the waves is set by the medium, and the source comes closer to each crest before it sends the next one."),
 ("What is the same in front of a moving source and behind it?", "The speed of sound in the air", ["The wavelength", "The frequency that people hear", "Nothing"], "The speed depends only on the medium."),
 ("A plane flies faster than sound. What do people on the ground hear when it passes?", "A loud boom", ["Nothing at all", "A sound with a very low frequency before it comes", "An ordinary sound before the plane comes"], "The crests pile up in a shock wave behind the plane."),
 ("How do police radars find the speed of a car?", "By the change of the frequency of the reflected waves", ["By the brightness of the reflected waves", "By the color of the car", "By the sound of the engine"], "The car first receives the waves as a moving listener and then sends them back as a moving source."),
 ("The light of almost all distant galaxies is shifted to red. What does it mean?", "The galaxies move away from us", ["The galaxies are cold", "The galaxies move toward us", "The galaxies are old"], "This is the evidence for the expansion of the universe."),
 ("A star and its planet turn around a common center. How does the light of the star change?", "Its lines shift to red and to blue in turn", ["Its lines shift only to red", "Its lines disappear", "Nothing changes"], "The star moves toward us and away from us. This is one way to find planets."),
 ("You sit in a train that sounds its horn. Do you hear the Doppler effect?", "No, you move together with the source", ["Yes, the sound is higher", "Yes, the sound is lower", "Yes, but only on turns"], "There is no relative motion between the source and the listener."),
])

# ---- 6.3 interference ----
@tpl("pw_nbeat", 1)
def _(R):
    f, k, w = R.choice([220, 256, 262, 294, 330, 349, 392, 440, 494, 512]), R.choice([1, 2, 3, 4, 5, 6, 8]), R.randrange(3)
    if w == 0: return an(R, f"Two tuning forks of {f} Hz and {f + k} Hz sound together. How many beats per second do you hear?", k, [2 * k, F(k, 2), 2 * f + k], f"$f_b = |f_1 - f_2| = {k}$.")
    if w == 1: up = R.random() < .5; return mc(f"A guitar string and a tuning fork of {f} Hz give {k} beats per second. When the string is pulled a little tighter, the beats become {'faster' if up else 'slower'}. What was the frequency of the string?", f"${f + k if up else f - k}$ Hz", [f"${f - k if up else f + k}$ Hz", f"${f}$ Hz", f"${f + 2 * k if up else f - 2 * k}$ Hz"], f"The string is either {f - k} Hz or {f + k} Hz. A tighter string sounds higher. The difference {'grows, so the string was higher than the fork' if up else 'becomes smaller, so the string was lower than the fork'}.")
    return an(R, f"Two instruments play notes of {f} Hz and {f + k} Hz together. What is the time between two neighboring moments of the loudest sound?", F(1, k), [F(1, 2 * k), F(2, k), k if k != 1 else F(3, 2)], f"The beat frequency is {k} Hz, so the period is $\\frac{{1}}{{{k}}} = {n_(F(1, k))}$ s.", S) if ok(F(1, k)) else None
@tpl("pw_npipe", 2)
def _(R):
    l, op, n = R.choice([F(17, 100), F(17, 50), F(1, 5), F(2, 5), F(1, 2), F(17, 20), 1, F(17, 10), 2, F(5, 2), F(17, 5), F(4, 5), F(1, 4)]), R.random() < .5, R.randrange(3); nn = n + 1 if op else 2 * n + 1; f1 = F(340) / (2 * l if op else 4 * l); f = f1 * nn; w = R.randrange(2); P = f"A pipe {n_(l)} m long is open at {'both ends' if op else 'one end and closed at the other'}."
    if not (ok(f) and ok(f1)): return None
    if w: return an(R, P + f" What is the {['lowest', 'second lowest', 'third lowest'][n]} frequency at which it sounds?" + SND, f, [f1 * 2 if nn != 2 else f1 * 3, F(340) / (4 * l if op else 2 * l) * nn, f1 if nn != 1 else f1 * 4], (f"The pipe holds half waves: $f_n = \\frac{{nv}}{{2L}}$, $n = 1, 2, 3, \\ldots$" if op else "There is a node at the closed end and an antinode at the open one: $f_n = \\frac{nv}{4L}$, $n = 1, 3, 5, \\ldots$") + f" For $n = {nn}$: {n_(f)} Hz.", HZ)
    lam = F(4 * l if not op else 2 * l); return an(R, P + " What is the longest wavelength of a standing sound wave in it?", lam, [lam * 2 if op else lam / 2, l, lam / 4 if op else lam * 2], "Half a wave fits into the pipe: $\\lambda = 2L$." if op else "A quarter of a wave fits into the pipe: $\\lambda = 4L$.", M)
@tpl("pw_nfilm", 3)
def _(R):
    n, t, w = R.choice([F(5, 4), F(6, 5), F(3, 2), F(8, 5), F(4, 3), F(13, 10)]), R.choice([60, 75, 80, 90, 100, 110, 120, 125, 150]), R.randrange(3); l = 4 * n * t; ns = "1.33" if n == F(4, 3) else n_(n)
    if not ok(l) or not 400 <= l <= 700 or n == F(4, 3): return None
    if w == 0: return an(R, f"A soap film in air has a refractive index of {ns}. What is the smallest thickness that gives a strong reflection of light with a wavelength of {n_(l)} nm (in air)?", t, [2 * t, l / 4, l / 2], f"Only the reflection from the front surface turns the wave over (a shift of half a wave). So for a bright reflection $2nt = \\frac{{\\lambda}}{{2}}$, $t = \\frac{{\\lambda}}{{4n}} = {t}$.", NMM)
    if w == 1 and n < F(3, 2): return an(R, f"A glass lens with a refractive index of 1.6 has a thin coating with an index of {ns}. What is the smallest thickness of the coating that removes the reflection of light with a wavelength of {n_(l)} nm (in air)?", t, [2 * t, l / 4, l / 2], f"Both reflections turn the wave over, so they cancel when $2nt = \\frac{{\\lambda}}{{2}}$: $t = \\frac{{\\lambda}}{{4n}} = {t}$.", NMM)
    return an(R, f"A soap film in air ($n = {ns}$) is {t} nm thick. What is the longest wavelength (in air) of light that it reflects strongly?", l, [2 * n * t, 4 * t, n * t], f"One of the two reflections turns the wave over: $2nt = \\frac{{\\lambda}}{{2}}$, $\\lambda = 4nt = {n_(l)}$.", NMM)
@tpl("pw_nsup", 1)
def _(R):
    a, b, w = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([2, 3, 4, 5, 6, 7, 9]), R.randrange(4); un = R.choice(["cm", "mm"])
    if a == b: return None
    lo, hi = min(a, b), max(a, b)
    if w == 0: return an(R, f"Two pulses on a rope come from opposite sides. Both point up, and their heights are {a} {un} and {b} {un}. What is the height of the rope at the moment when they overlap completely?", a + b, [hi - lo, hi, F(a + b, 2)], "The displacements add.", U(un))
    if w == 1: return an(R, f"Two pulses on a rope come from opposite sides. One points up with a height of {hi} {un}, the other down with a depth of {lo} {un}. What is the height of the rope at the moment when they overlap completely?", hi - lo, [hi + lo, hi, lo if lo != hi - lo else F(hi, 2)], "The displacements add with their signs.", U(un))
    if w == 2: return an(R, f"Two waves of the same frequency have amplitudes of {a} {un} and {b} {un}. What is the smallest amplitude that they can give together?", hi - lo, [hi + lo, lo if lo != hi - lo else hi, F(a + b, 2)], "When a crest meets a trough, the amplitudes are subtracted.", U(un))
    return mc(f"Two pulses with heights of {a} {un} and {b} {un} move toward each other on a rope and meet. What happens after the meeting?", "They go on with the same shapes as before", ["They stop and disappear", "They join into one pulse", "They exchange their heights"], "Waves pass through each other. The superposition exists only while they overlap.")
@tpl("pw_nyr", 2)
def _(R):
    k, w = R.choice([2, 3, 4, F(1, 2), F(1, 3), F(3, 2)]), R.randrange(4); j = R.choice([2, 3, F(1, 2), F(1, 3)]); e = "$\\Delta x = \\frac{\\lambda L}{d}$."
    if w == 0: return ratio(R, f"The distance between two slits {bc(k)}. How does the distance between the bright bands on the screen change?", 1 / F(k), [k, 1, 1 / F(k) ** 2], e)
    if w == 1: return ratio(R, f"The distance from two slits to the screen {bc(k)}, and the distance between the slits {bc(j)}. How does the distance between the bright bands change?", F(k) / j, [F(k) * j, F(j) / k, k], e) if F(k) != j else None
    a, b = R.sample([400, 450, 500, 600, 630, 650, 700], 2); x = R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12]); v = F(x * b, a)
    return an(R, f"Light with a wavelength of {a} nm gives bright bands {x} mm apart after two slits. How far apart are they for light of {b} nm?", v, [F(x * a, b) if ok(F(x * a, b)) else 2 * v, x, v * 2], f"$\\Delta x = \\frac{{\\lambda L}}{{d}}$ is proportional to the wavelength: ${x} \\cdot \\frac{{{b}}}{{{a}}} = {n_(v)}$.", MM) if ok(v) else None
@tpl("pw_nsp", 2)
def _(R):
    f, m_x, w = R.choice([170, 340, 680, 850, 1700]), R.choice([F(1, 2), 1, F(3, 2), 2, F(5, 2), 3]), R.randrange(2); l = F(340, f); r1 = R.choice([2, 3, 4, 5, 6]); r2 = r1 + m_x * l; loud = F(m_x).denominator == 1
    if w: return mc(f"Two speakers sound in phase at {f} Hz. A person is {n_(r1)} m from one and {n_(r2)} m from the other. What does the person hear?" + SND, "A loud sound: the waves add up" if loud else "A quiet sound: the waves cancel", ["A quiet sound: the waves cancel" if loud else "A loud sound: the waves add up", "Beats: the sound becomes louder and quieter", "A sound with twice the frequency"], f"$\\lambda = \\frac{{340}}{{{f}}} = {n_(l)}$ m. The path difference is {n_(m_x * l)} m, or ${n_(m_x)}$ wavelengths.")
    return an(R, f"Two speakers sound in phase at {f} Hz. What is the smallest path difference at which their waves cancel?" + SND, l / 2, [l, 2 * l, l / 4], f"$\\lambda = \\frac{{340}}{{{f}}} = {n_(l)}$ m. The waves cancel when the difference is half a wave.", M)
deck("pw_ndeck", 1, [
 ("What is needed for a stable interference pattern?", "Two coherent sources with a constant phase difference", ["Two bright sources of any kind", "Two sources with different frequencies", "A source and a mirror of metal"], "Otherwise the places of the maxima change all the time."),
 ("Why do two ordinary lamps give no interference pattern on a wall?", "Their light is not coherent", ["Their light is too weak", "Light from lamps is not a wave", "The wall absorbs the pattern"], "The phases change randomly millions of times each second."),
 ("What did Young's double-slit experiment show?", "Light behaves like a wave", ["Light consists of particles", "Light needs a medium", "Light has a mass"], "Particles alone would give two bright bands only."),
 ("Why does a thin film of oil on water show colors?", "The light from its two surfaces interferes, and different thickness favors different colors", ["Oil has many colors", "Oil absorbs all colors except one", "Water splits light like a prism"], "Each thickness makes some wavelengths bright and others dark."),
 ("What is at the center of a double-slit pattern of white light?", "A white band", ["A black band", "A red band", "A violet band"], "The path difference is zero for every color."),
 ("What is a node of a standing wave?", "A point that does not move", ["A point with the greatest amplitude", "A point where the wave is the fastest", "The end of the string"], "At a node the two waves always cancel."),
 ("How far apart are two neighboring nodes of a standing wave?", "Half a wavelength", ["One wavelength", "A quarter of a wavelength", "Two wavelengths"], "Between two nodes there is one antinode."),
 ("When two waves cancel at some points, where does the energy go?", "To the points where the waves add up", ["It disappears", "It turns into heat at these points", "It goes back to the sources"], "Interference only shares the energy in another way."),
 ("When does a light wave turn over (shift by half a wave) at reflection?", "When it reflects from a medium with a greater refractive index", ["When it reflects from a medium with a smaller refractive index", "At every reflection", "Never"], "It is like a pulse on a string that reflects from a fixed end."),
])

# ---- 6.4 diffraction ----
@tpl("pw_fslit", 2)
def _(R):
    l, a, m, w = R.choice([400, 450, 480, 500, 550, 600, 650, 700]), R.choice([1000, 2000, 2500, 4000, 5000, 8000, 10000, 20000]), R.choice([1, 1, 2, 3]), R.randrange(3); s = F(l * m, a); am = F(a, 1000); od = ["first", "second", "third"][m - 1]
    if s >= 1 or not ok(s): return None
    if w == 0: return an(R, f"Light with a wavelength of {l} nm falls on one slit {n_(am)} μm wide. What is the sine of the angle of the {od} dark band?", s, [s / 2, s * 2, s / m if m > 1 else s * 3], f"Dark bands of a single slit: $a\\sin\\theta = m\\lambda$. $\\sin\\theta = \\frac{{{m} \\cdot {l}}}{{{a}}} = {n_(s)}$.")
    if w == 1: return an(R, f"Light with a wavelength of {l} nm falls on one slit. The sine of the angle of the {od} dark band is {n_(s)}. How wide is the slit?", am, [2 * am, am / 2, am / m if m > 1 else 3 * am], f"$a\\sin\\theta = m\\lambda$, $a = \\frac{{{m} \\cdot {l}}}{{{n_(s)}}} = {a}$ nm $= {n_(am)}$ μm.", MICRO)
    return an(R, f"One slit {n_(am)} μm wide gives the {od} dark band at an angle with a sine of {n_(s)}. What is the wavelength of the light?", l, [2 * l, F(l, 2), m * l if m > 2 else F(3 * l, 2)], f"$a\\sin\\theta = m\\lambda$, $\\lambda = \\frac{{{a} \\cdot {n_(s)}}}{{{m}}} = {l}$.", NMM)
@tpl("pw_fwid", 2)
def _(R):
    l, a, L_, w = R.choice([400, 450, 500, 550, 600, 650, 700]), R.choice([F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(1, 4), F(2, 5), F(1, 2)]), R.choice([1, F(3, 2), 2, F(5, 2), 3, 4, 5]), R.randrange(3); y = F(l, 1000) * L_ / a
    if not ok(y) or not ok(2 * y): return None
    if w == 0: return an(R, f"Light with a wavelength of {l} nm passes one slit {n_(a)} mm wide. The screen is {n_(L_)} m away. How wide is the central bright band?", 2 * y, [y, 4 * y, y / 2], f"The first dark band is at $y = \\frac{{\\lambda L}}{{a}} = {n_(y)}$ mm from the center. The central band lies between two such dark bands: {n_(2 * y)} mm.", MM)
    if w == 1: return an(R, f"Light with a wavelength of {l} nm passes one slit {n_(a)} mm wide. The screen is {n_(L_)} m away. How far from the center is the first dark band?", y, [2 * y, y / 2, 3 * y], f"$y = \\frac{{\\lambda L}}{{a}} = \\frac{{{l} \\times 10^{{-9}} \\cdot {n_(L_)}}}{{{n_(a / 1000)}}} = {n_(y / 1000)}$ m $= {n_(y)}$ mm.", MM)
    return an(R, f"The central bright band behind one slit is {n_(2 * y)} mm wide on a screen {n_(L_)} m away. The wavelength of the light is {l} nm. How wide is the slit?", a, [2 * a, a / 2, 4 * a], f"Half of the band is $\\frac{{\\lambda L}}{{a}} = {n_(y)}$ mm, so $a = \\frac{{\\lambda L}}{{{n_(y)} \\text{{ mm}}}} = {n_(a)}$ mm.", MM)
@tpl("pw_frat", 1)
def _(R):
    k, j, w = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)]), R.choice([2, 3, F(1, 2), F(3, 2)]), R.randrange(3); e = "The width of the central band is $\\frac{2\\lambda L}{a}$."
    if w == 0: return ratio(R, f"The width of a slit {bc(k)}. How does the width of the central bright band change?", 1 / F(k), [k, 1, 1 / F(k) ** 2], e + " A narrower slit gives a wider pattern.")
    if w == 1: return ratio(R, f"The distance from a slit to the screen {bc(k)}. How does the width of the central bright band change?", k, [1 / F(k), 1, F(k) ** 2], e)
    return ratio(R, f"The wavelength of the light {bc(j)}, and the width of the slit {bc(k)}. How does the width of the central bright band change?", F(j) / k, [F(j) * k, F(k) / j, j], e) if F(j) != k else None
@tpl("pw_fline", 1)
def _(R):
    n, w = R.choice([50, 80, 100, 125, 200, 250, 400, 500, 800, 1000]), R.randrange(3); d_ = F(1000, n)
    if w == 0: return an(R, f"A diffraction grating has {n} lines per millimeter. What is the distance between neighboring lines?", d_, [d_ * 10, d_ / 2, d_ / 10], f"$d = \\frac{{1}}{{{n}}}$ mm $= {n_(d_)}$ μm.", MICRO)
    if w == 1: return an(R, f"The distance between neighboring lines of a diffraction grating is {n_(d_)} μm. How many lines are there in one millimeter?", n, [10 * n, F(n, 2), F(n, 10) if n > 50 else 2 * n], f"$\\frac{{1000}}{{{n_(d_)}}} = {n}$.")
    l = R.choice([400, 450, 500, 600, 625, 650, 700]); s = F(l * n, 10 ** 6); return an(R, f"Light with a wavelength of {l} nm falls normally on a grating with {n} lines per millimeter. What is the sine of the angle of the first maximum?", s, [2 * s, s / 2, 3 * s], f"$d = {n_(d_)}$ μm $= {n_(d_ * 1000)}$ nm, $\\sin\\theta = \\frac{{\\lambda}}{{d}} = {n_(s)}$.") if ok(s) and s < 1 else None
deck("pw_fdeck", 1, [
 ("When is the bending of waves around an obstacle the clearest?", "When its size is about the same as the wavelength", ["When it is much larger than the wavelength", "When it is made of metal", "When the wave is fast"], "That is why sound bends around a corner, and light almost does not."),
 ("You can hear a person behind a corner but cannot see them. Why?", "The waves of sound are much longer than the waves of light", ["Sound is faster than light", "Light is absorbed by the air", "Sound is louder than light"], "Long waves bend around the corner easily."),
 ("What does the pattern of one narrow slit look like?", "A wide bright band in the center and weaker narrow bands at the sides", ["Many equal bright bands", "One sharp image of the slit", "Two bright bands"], "The central band is twice as wide as the others."),
 ("How does the pattern of a grating differ from the pattern of two slits?", "The maxima are sharper and brighter", ["The maxima are wider", "There are no maxima", "The maxima are at other angles for the same distance between the slits"], "More slits make the light cancel better between the maxima."),
 ("White light falls on a diffraction grating. What do you see?", "A white center and colored spectra at the sides", ["Only white bands", "A colored center and white bands at the sides", "Only one color"], "The angle depends on the wavelength. In the center the path difference is zero for all colors."),
 ("Which color is the farthest from the center in the first spectrum of a grating?", "Red", ["Violet", "Green", "Blue"], "$d\\sin\\theta = \\lambda$: the longest wave has the greatest angle. In a prism violet bends the most."),
 ("Why can X-rays show the structure of a crystal?", "Their wavelength is about the distance between the atoms", ["They are faster than light", "They have an electric charge", "They are brighter than light"], "The crystal works as a diffraction grating for them."),
 ("Each point of a wave front can be treated as a source of new small waves. What does this idea explain?", "Diffraction", ["The photoelectric effect", "Radioactivity", "The Doppler effect"], "This is the principle of Huygens."),
 ("Why are there colors on the surface of a compact disc?", "Its tracks work as a diffraction grating", ["The disc is painted", "The disc absorbs white light", "The disc gives out its own light"], "The distance between the tracks is about 1.6 μm."),
])

# ---- 7.1 photoelectric effect ----
@tpl("pw_hnum", 2)
def _(R):
    l, w0, w = R.choice([155, 200, 248, 310, 400, 496, 620]), R.choice([F(19, 10), F(2), F(21, 10), F(23, 10), F(5, 2), F(3), F(43, 10), F(9, 2)]), R.randrange(4); e = F(1240, l); k = e - w0
    if w == 0: return an(R, f"What is the energy of a photon with a wavelength of {l} nm?" + HC, e, [e / 2, F(l, 1240) if ok(F(l, 1240)) else 3 * e, 2 * e], f"$E = \\frac{{hc}}{{\\lambda}} = \\frac{{1240}}{{{l}}} = {n_(e)}$.", EV)
    if w == 3: x = R.choice([F(2), F(5, 2), F(4), F(5), F(31, 10), F(31, 5), F(8)]); return an(R, f"The work function of a metal is {n_(x)} eV. What is the longest wavelength of light that can knock electrons out of it?" + HC, 1240 / x, [620 / x, 2480 / x, 1240 / (x + 1) if ok(1240 / (x + 1)) else 3 * 1240 / x], f"$\\frac{{hc}}{{\\lambda}} = \\phi$, $\\lambda = \\frac{{1240}}{{{n_(x)}}} = {n_(1240 / x)}$.", NMM) if ok(1240 / x) else None
    if k <= 0: return mc(f"Light with a wavelength of {l} nm falls on a metal with a work function of {n_(w0)} eV. What happens?" + HC, "No electrons fly out, even if the light is very bright", ["Electrons fly out only if the light is bright enough", "Electrons fly out after a long time", f"Electrons fly out with an energy of ${n_(-k)}$ eV"], f"The energy of one photon is $\\frac{{1240}}{{{l}}} = {n_(e)}$ eV, less than the work function. One electron takes the energy of one photon.") if k < 0 and ok(e) else None
    return an(R, f"Light with a wavelength of {l} nm falls on a metal with a work function of {n_(w0)} eV. What is the " + ("greatest kinetic energy of the electrons that fly out?" if w == 1 else "stopping voltage?") + HC, k, [e, e + w0, w0], f"$K_{{max}} = \\frac{{hc}}{{\\lambda}} - \\phi = {n_(e)} - {n_(w0)} = {n_(k)}$ eV." + ("" if w == 1 else " The stopping voltage in volts is the same number."), EV if w == 1 else V_) if ok(k) and ok(e) else None
@tpl("pw_hnph", 2)
def _(R):
    p, l, w = R.choice([1, 2, 3, 4, 5, 10, 20, 50]), R.choice([330, 396, 495, 550, 660, 440, 600]), R.randrange(2); e = F(198, 10) / l   # e-17 * ... h=6.6e-34, c=3e8: 1.98e-25/l(m) = 1.98e-16/l(nm)
    n = F(p, 1000) / (F(198, 10 ** 18) / l)
    if not ok(n): return None
    if w: return an(R, f"A laser with a power of {p} mW gives light with a wavelength of {l} nm. How many photons does it send every second? Take $h = 6.6 \\times 10^{{-34}}$ J·s, $c = 3 \\times 10^8$ m/s.", n, [n / 10, n * 2, n * 10], f"The energy of one photon is $\\frac{{hc}}{{\\lambda}} = {n_(F(198, 10 ** 18) / l)}$ J. $N = \\frac{{{n_(F(p, 1000))}}}{{{n_(F(198, 10 ** 18) / l)}}} = {n_(n)}$.") if ok(F(198, 10 ** 18) / l) else None
    k = R.choice([2, 3, 4]); return ratio(R, f"A lamp with a power of {p} W gives light with one wavelength. The power does not change, and the wavelength {bc(k)}. How does the number of photons per second change?", k, [F(1, k), 1, k * k], "Each photon has the energy $\\frac{hc}{\\lambda}$, which becomes smaller, so there are more photons in the same energy.")
deck("pw_hdeck", 1, [
 ("Which fact about the photoelectric effect could the wave theory not explain?", "Below some frequency no electrons fly out, however bright the light is", ["Bright light gives more electrons", "Light carries energy", "Light reflects from metals"], "In the wave theory bright light of any color should give enough energy."),
 ("Light of a given frequency becomes twice as bright. What changes in the photoelectric effect?", "The number of electrons per second doubles", ["The greatest energy of the electrons doubles", "The stopping voltage doubles", "The work function becomes half as large"], "There are twice as many photons, but each has the same energy."),
 ("What does the slope of the graph of $K_{max}$ against the frequency show?", "Planck's constant", ["The work function", "The charge of the electron", "The speed of light"], "$K_{max} = hf - \\phi$."),
 ("Two different metals are tested. What is the same on their graphs of $K_{max}$ against the frequency?", "The slope", ["The threshold frequency", "The intercept", "Nothing"], "The slope is $h$ for every metal. The work functions are different."),
 ("Light knocks electrons out of a neutral metal plate that hangs in a vacuum. What charge does the plate get?", "Positive", ["Negative", "It stays neutral", "First positive, then negative"], "It loses electrons."),
 ("How long does it take for the first electrons to fly out after weak light of a high enough frequency is switched on?", "Almost no time", ["Several minutes, until the energy collects", "The longer, the weaker the light", "Exactly one period of the light"], "One photon gives all its energy to one electron at once."),
 ("In which phenomenon does light show that it consists of particles?", "The photoelectric effect", ["Interference", "Diffraction", "Polarization"], "The other three are signs of waves."),
 ("A photon hits an electron at rest and flies away (the Compton effect). How does the wavelength of the photon change?", "It becomes longer", ["It becomes shorter", "It does not change", "It becomes zero"], "The photon gives a part of its energy and momentum to the electron."),
])

# ---- 7.2 Bohr model ----
LV = [(-10, -4, -2, -1), (-12, -6, -3, -1), (-9, -5, -2, -1), (-8, -4, -3, -1), (-10, -5, -3, -2), (-15, -7, -4, -2), (-11, -6, -4, -2), (-13, -5, -3, -1), (-14, -8, -4, -2), (-16, -8, -5, -3), (-9, -4, -2, -1)]
@tpl("pw_blev", 2)
def _(R):
    L_ = R.choice(LV); a, b = sorted(R.sample(range(4), 2)); e = L_[b] - L_[a]; w = R.randrange(5); g = plot((0, 4), (L_[0] - 1, 0), lines=[[(0, z), (4, z)] for z in L_], yl="E, eV"); S_ = "The graph shows all the energy levels of an imaginary atom. "; lam = F(1240, e); al = {L_[j] - L_[i] for i in range(4) for j in range(i + 1, 4)}; s0 = {L_[j] - L_[0] for j in range(1, 4)}
    if w == 0: return an(R, S_ + f"What is the energy of the photon that the atom gives out when it goes from level {b + 1} to level {a + 1}?", e, [-L_[a], -L_[b], -L_[a] - L_[b]], f"$E = {L_[b]} - ({L_[a]}) = {e}$.", EV, g=g)
    if w == 1: return an(R, S_ + f"What is the wavelength of the light that the atom gives out when it goes from level {b + 1} to level {a + 1}?" + HC, lam, [2 * lam, lam / 2, F(1240, -L_[a])], f"$E = {L_[b]} - ({L_[a]}) = {e}$ eV, $\\lambda = \\frac{{1240}}{{{e}}} = {n_(lam)}$.", NMM, g=g) if ok(lam) else None
    if w == 2: return an(R, S_ + "The atom is in the ground state. What energy is needed to remove the electron completely?", -L_[0], [L_[3] - L_[0], L_[1] - L_[0], -L_[0] * 2], f"The electron must get from {L_[0]} eV to 0 eV.", EV, g=g)
    if w == 3: bad = [z for z in range(1, -L_[0]) if z not in s0]; r = R.choice(sorted(s0)); return mc(S_ + "The atom is in the ground state. Which photon can it absorb?", f"${r}$ eV", [f"${z}$ eV" for z in R.sample(bad, 3)], f"The energy of the photon must be exactly the difference between level 1 and another level: {', '.join(str(z) for z in sorted(s0))} eV.", g=g) if len(bad) >= 3 else None
    k = R.choice([3, 4]); return an(R, S_ + f"Many atoms are on level {k}. How many different photon energies can they give out when they return to the ground state?", len({L_[j] - L_[i] for i in range(k) for j in range(i + 1, k)}), [k - 1, k, 2 * k], f"Each pair of levels gives a line. For {k} levels there are $\\frac{{{k} \\cdot {k - 1}}}{{2}}$ pairs." + ("" if len({L_[j] - L_[i] for i in range(k) for j in range(i + 1, k)}) == k * (k - 1) // 2 else " Some pairs have the same difference, so there are fewer different energies."), g=g)
@tpl("pw_bdb", 2)
def _(R):
    w = R.randrange(4)
    if w == 0: p = R.choice([F(33, 10), F(66, 10), F(11, 10), F(22, 10), F(132, 10), F(3), F(6)]); x = R.choice([22, 23, 24, 25, 26]); v = F(66, 10) / p * F(1, 10 ** (34 - x)); return an(R, f"A particle has a momentum of ${n_(p)} \\times 10^{{-{x}}}$ kg·m/s. What is its de Broglie wavelength? Take $h = 6.6 \\times 10^{{-34}}$ J·s.", v, [v * 10, v / 10, v * 2], f"$\\lambda = \\frac{{h}}{{p}} = {n_(v)}$.", M) if ok(v) else None
    if w == 1: m, v = R.choice([(F(1, 10), 33), (F(1, 5), 33), (F(3, 20), 44), (F(1, 2), 6), (1, 2), (F(1, 20), 60), (F(1, 10), 20), (60, F(11, 10)), (F(11, 100), 30), (F(1, 100), 330), (F(1, 5), 11), (F(1, 2), 11), (2, 3), (F(1, 10), 66)]); l = F(66, 10 ** 35) / (m * v); return an(R, f"A ball with a mass of {n_(m)} kg flies at {n_(v)} m/s. What is its de Broglie wavelength? Take $h = 6.6 \\times 10^{{-34}}$ J·s.", l, [l * 10, l / 10, l * 2], f"$\\lambda = \\frac{{h}}{{mv}} = {n_(l)}$. It is far too small to notice any diffraction.", M) if ok(l) else None
    k = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)])
    if w == 2: return ratio(R, f"The speed of an electron {bc(k)}. How does its de Broglie wavelength change?", 1 / F(k), [k, 1, 1 / F(k) ** 2], "$\\lambda = \\frac{h}{mv}$.")
    return ratio(R, f"The kinetic energy of an electron {bc(F(k) * k)}. How does its de Broglie wavelength change?", 1 / F(k), [1 / F(k) ** 2, k, F(k) ** 2], "$p = \\sqrt{2mK}$, $\\lambda = \\frac{h}{p}$.")
@tpl("pw_bhyd", 3)
def _(R):
    n, w = R.choice([2, 3, 4, 5]), R.randrange(4); T_ = {1: 13.6, 2: 3.4, 3: 1.51, 4: .85, 5: .54}
    if w == 0: return ratio(R, f"A hydrogen atom goes from level 1 to level {n}. In the Bohr model the radius is proportional to $n^2$. How does the radius of the orbit change?", n * n, [n, F(1, n * n), 1], f"$r_n = n^2r_1$.")
    if w == 1: return ratio(R, f"A hydrogen atom goes from level 1 to level {n}. How does the energy that is needed to remove the electron change?", F(1, n * n), [F(1, n), n * n, n], "$E_n = -\\frac{13.6}{n^2}$ eV.")
    a, b = sorted(R.sample([1, 2, 3, 4, 5], 2)); e = round(T_[a] - T_[b], 2); up = w == 2; f = lambda z: f"${z:.4g}$ eV"; cand = [x for x in rep(e, round(T_[a] + T_[b], 2), T_[a], T_[b], round(e * 2, 2), round(e / 2, 2)) if abs(x / e - 1) > .06][:3]
    return mc(f"The energy levels of hydrogen are $-13.6$, $-3.4$, $-1.51$, $-0.85$ and $-0.54$ eV. What energy does an atom {'take to go from level ' + str(a) + ' to level ' + str(b) if up else 'give out when it goes from level ' + str(b) + ' to level ' + str(a)}?", f(e), [f(x) for x in cand], f"The difference of the energies: ${T_[a]:g} - {T_[b]:g} = {e:g}$ eV.")
deck("pw_bdeck", 1, [
 ("What is special about the orbits in the Bohr model?", "Only some radii and energies are possible", ["The electron can have any energy", "All the electrons are on one orbit", "The electron falls slowly onto the nucleus"], "The energy is quantized."),
 ("Why does a hot gas give out only some colors?", "Its atoms have certain energy levels", ["Its atoms move at certain speeds", "The gas absorbs the other colors", "The gas is transparent"], "Each line is a jump between two levels: $hf = E_2 - E_1$."),
 ("White light passes through a cold gas. What does the spectrum look like?", "Dark lines on a continuous background", ["Bright lines on a dark background", "A continuous spectrum without lines", "Only one bright line"], "The gas absorbs exactly the lines that it gives out when it is hot."),
 ("The energy levels of an atom are negative. What does it mean?", "The electron is bound to the nucleus", ["The electron has a negative mass", "The atom has a negative charge", "The electron moves backward"], "Zero is the energy of a free electron at rest."),
 ("An atom goes from a higher level to a lower one. What happens?", "It gives out a photon", ["It absorbs a photon", "It loses an electron", "It gets a charge"], "The energy of the photon is the difference between the levels."),
 ("How do de Broglie waves explain the orbits of Bohr?", "A whole number of waves fits into the orbit", ["The electron is slower on larger orbits", "The waves push the electron away from the nucleus", "The waves carry the charge of the electron"], "$2\\pi r = n\\lambda$: a standing wave."),
 ("A beam of electrons passes through a crystal and gives a diffraction pattern. What does it show?", "Electrons have wave properties", ["Electrons are light", "Electrons have no mass", "The crystal is radioactive"], "$\\lambda = \\frac{h}{p}$."),
 ("A photon with an energy greater than the ionization energy hits an atom. What happens to the extra energy?", "It becomes the kinetic energy of the electron", ["It disappears", "It becomes the mass of the atom", "The photon cannot be absorbed"], "A free electron can have any energy."),
])

# ---- 7.3 nuclei ----
@tpl("pw_xbind", 3)
def _(R):
    w = R.randrange(3)
    if w == 2: dm = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 20]); un, p = R.choice([("g", 3), ("mg", 6), ("μg", 9)]); e = F(9 * dm * 10 ** 16, 10 ** p); return an(R, f"In a nuclear reaction the mass becomes {dm} {un} smaller. What energy is released? Take $c = 3 \\times 10^8$ m/s.", e, [e / 3, e / 1000, e * 1000], f"$E = \\Delta mc^2 = {n_(F(dm, 10 ** p))} \\cdot 9 \\times 10^{{16}} = {n_(e)}$.", J)
    dm = R.choice([F(1, 100), F(2, 100), F(3, 100), F(4, 100), F(5, 100), F(1, 10), F(1, 5), F(3, 10), F(1, 1000), F(5, 1000), F(6, 100), F(8, 100)]); e = dm * 930; x = R.choice(["fusion", "fission"])
    if w == 0: return an(R, f"In a {x} reaction the total mass of the particles becomes {n_(dm)} u smaller. What energy is released? Take 1 u = 930 MeV.", e, [e / 10, e * 2, 930 / dm if ok(930 / dm) and dm > F(1, 20) else e * 10], f"$E = \\Delta mc^2 = {n_(dm)} \\cdot 930 = {n_(e)}$.", MEV) if ok(e) else None
    a = R.choice([4, 8, 10, 12, 16, 20, 40, 50, 60]); b = R.choice([6, 7, 8]); return an(R, f"A nucleus has {a} nucleons, and its binding energy is {a * b} MeV. What is the binding energy per nucleon?", b, [a * b, F(b, 2), 2 * b], f"$\\frac{{{a * b}}}{{{a}}} = {b}$. The greater it is, the more stable the nucleus.", MEV)
@tpl("pw_xact", 2)
def _(R):
    t, k, n0, w = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30]), R.choice([1, 2, 3, 4, 5]), R.choice([160, 320, 400, 640, 800, 960, 1600, 3200]), R.randrange(4); un = R.choice(["minutes", "hours", "days", "years"]); n = F(n0, 2 ** k)
    if not ok(n): return None
    if w == 0: return an(R, f"A sample gives {n0} decays per second. Its half-life is {t} {un}. How many decays per second does it give after {t * k} {un}?", n, [n / 2, F(n0, k) if k > 2 else 3 * n, n * 2 if k > 1 else n0], f"{t * k} {un} are {k} half-life period{'s' if k > 1 else ''}: $\\frac{{{n0}}}{{2^{{{k}}}}} = {n_(n)}$.")
    if w == 1: return an(R, f"The activity of a sample falls from {n0} to {n_(n)} decays per second in {t * k} {un}. What is the half-life?", t, [t * k if k > 1 else 2 * t, 2 * t, F(t, 2)], f"$\\frac{{{n0}}}{{{n_(n)}}} = {2 ** k} = 2^{{{k}}}$, so {t * k} {un} are {k} half-life period{'s' if k > 1 else ''}.", U(un))
    if w == 2: p = 100 - F(100, 2 ** k); return an(R, f"The half-life of an isotope is {t} {un}. What part of the nuclei decays in {t * k} {un}?", p, [F(100, 2 ** k) if k > 1 else 25, 75 if k == 1 else p / 2, F(100, k) if k > 2 else 100], f"$\\frac{{1}}{{2^{{{k}}}}}$ of the nuclei is left, so {n_(p)}% has decayed.", PCT) if ok(p, 4) else None
    return an(R, f"In an old piece of wood the activity of carbon-14 is $\\frac{{1}}{{{2 ** k}}}$ of the activity in living wood. The half-life is 5730 years. How old is the wood?", 5730 * k, [5730 * (k + 1), F(5730, 2), 5730 * 2 ** k if k > 2 else 5730 * (k + 2)], f"$\\frac{{1}}{{{2 ** k}}} = \\frac{{1}}{{2^{{{k}}}}}$: {k} half-life period{'s' if k > 1 else ''} passed, ${k} \\cdot 5730 = {5730 * k}$.", YRS)
deck("pw_xdeck", 1, [
 ("Why is the mass of a nucleus less than the total mass of its separate protons and neutrons?", "Some of the mass became the energy that was released when the nucleus formed", ["Some of the nucleons disappear", "The electrons take away the mass", "The neutrons turn into light"], "$E = \\Delta mc^2$ is the binding energy."),
 ("What force holds the protons in a nucleus together?", "The strong force", ["Gravity", "The electric force", "The magnetic force"], "It is much stronger than the electric repulsion, but works only at very small distances."),
 ("What happens in beta-minus decay?", "A neutron turns into a proton and an electron", ["A proton turns into a neutron and an electron", "The nucleus loses two protons and two neutrons", "The nucleus only loses energy"], "The charge number grows by 1. An antineutrino also flies out."),
 ("What happens to a nucleus in gamma decay?", "Its energy falls, but its numbers of protons and neutrons do not change", ["It loses a proton", "It loses a neutron", "It splits into two parts"], "A gamma ray is a photon."),
 ("Why does fusion need a very high temperature?", "The nuclei must be fast to overcome their electric repulsion", ["The nuclei must melt", "The neutrons must evaporate", "Hot nuclei are heavier"], "Only then do they come close enough for the strong force."),
 ("What keeps a chain reaction of fission going?", "The neutrons that fly out of each fission", ["The protons that fly out of each fission", "The heat of the reactor", "Gamma rays from space"], "Each neutron can split another nucleus."),
 ("Can you say when one chosen radioactive nucleus will decay?", "No, only the probability is known", ["Yes, after one half-life", "Yes, after two half-lives", "Yes, if the temperature is known"], "The half-life describes a large number of nuclei."),
 ("How can you change the half-life of an isotope in an ordinary laboratory?", "You cannot", ["By heating it", "By pressing it", "By dissolving it in water"], "It is a property of the nucleus."),
 ("The mass of a sample of a radioactive isotope doubles. What happens to its half-life?", "It does not change", ["It doubles", "It becomes half as long", "It becomes 4 times as long"], "The activity doubles, but the half-life is the same."),
])

# ---- 7.4 relativity ----
GA = [(F(3, 5), F(5, 4), "0.6"), (F(4, 5), F(5, 3), "0.8"), (F(7, 25), F(25, 24), "0.28"), (F(24, 25), F(25, 7), "0.96"), (F(12, 13), F(13, 5), None), (F(5, 13), F(13, 12), None), (F(15, 17), F(17, 8), None), (F(8, 17), F(17, 15), None)]
vs = lambda z: f"${z[2]}c$" if z[2] else f"$\\frac{{{z[0].numerator}}}{{{z[0].denominator}}}c$"
@tpl("pw_ggam", 1)
def _(R):
    z = R.choice(GA); g = z[1]; r, back = z[0], R.random() < .5; root = 1 / g
    if back: return mc(f"The Lorentz factor of a spaceship is $\\gamma = {fr(g)}$. What is its speed?", vs(z), [vs(x) for x in R.sample([x for x in GA if x != z], 3)], f"$\\frac{{1}}{{\\gamma}} = {fr(root)}$, $\\frac{{v}}{{c}} = \\sqrt{{1 - \\frac{{1}}{{\\gamma^2}}}} = {fr(r)}$.")
    return mc(f"A spaceship moves at {vs(z)}. What is its Lorentz factor $\\gamma$?", f"${fr(g)}$", [f"${fr(x)}$" for x in rep(g, root, g * g, 1 / (1 - r), 1 + r, 2 * g)][:3], f"$\\gamma = \\frac{{1}}{{\\sqrt{{1 - \\frac{{v^2}}{{c^2}}}}}} = \\frac{{1}}{{{fr(root)}}} = {fr(g)}$.")
@tpl("pw_gtime", 2)
def _(R):
    z = R.choice(GA); g = z[1]; t = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30, 40, 50, 60, 70, 80]); w = R.randrange(3); un = R.choice(["years", "hours", "minutes", "days"])
    if w == 0: return an(R, f"A spaceship flies past the Earth at {vs(z)}. Its clock shows that {t} {un} have passed. How much time has passed for people on the Earth?", g * t, [t / g, t, g * g * t], f"$\\gamma = {fr(g)}$. The time on the ship is the proper time: $\\Delta t = \\gamma\\Delta t_0 = {n_(g * t)}$.", U(un)) if ok(g * t) else None
    if w == 1: return an(R, f"An astronaut flies at {vs(z)}. On the Earth {t} {un} pass. How much time passes on the astronaut's clock?", t / g, [g * t, t, t / g ** 2], f"$\\gamma = {fr(g)}$, $\\Delta t_0 = \\frac{{\\Delta t}}{{\\gamma}} = {n_(t / g)}$: the moving clock is slow.", U(un)) if ok(t / g) else None
    return an(R, f"An unstable particle lives {t} ns at rest. How long does it live for us when it flies at {vs(z)}?", g * t, [t / g, t, g * g * t], f"$\\Delta t = \\gamma\\Delta t_0 = {fr(g)} \\cdot {t} = {n_(g * t)}$.", U("ns")) if ok(g * t) else None
@tpl("pw_glen", 2)
def _(R):
    z = R.choice(GA); g = z[1]; l = R.choice([10, 20, 25, 30, 40, 50, 60, 65, 75, 80, 100, 120, 130, 150, 170, 200, 250]); w = R.randrange(4); ob = R.choice(["spaceship", "rocket", "space train"])
    if w == 0: return an(R, f"A {ob} is {l} m long at rest. How long is it for an observer past whom it flies at {vs(z)}?", l / g, [l * g, l, l / g ** 2], f"$\\gamma = {fr(g)}$, $L = \\frac{{L_0}}{{\\gamma}} = {n_(l / g)}$.", M) if ok(l / g) else None
    if w == 1: return an(R, f"A {ob} flies past an observer at {vs(z)}, and the observer measures its length as {l} m. What is its length at rest?", l * g, [l / g, l, l * g * g], f"$L_0 = \\gamma L = {fr(g)} \\cdot {l} = {n_(l * g)}$.", M) if ok(l * g) else None
    y = F(l, 5); d0 = y / z[0]
    if w == 2: return an(R, f"A star is {n_(y)} light-years from the Earth. A spaceship flies to it at {vs(z)}. What is the distance for the crew?", y / g, [y * g, y, y / g ** 2], f"$\\gamma = {fr(g)}$. For the crew the distance moves past them and is shorter: $L = \\frac{{L_0}}{{\\gamma}} = {n_(y / g)}$.", LY) if ok(y / g) else None
    return an(R, f"A star is {n_(y)} light-years from the Earth. A spaceship flies to it at {vs(z)}. How long does the flight take by the clock of the crew?", d0 / g, [d0, d0 * g, y], f"For the Earth it takes $\\frac{{{n_(y)}}}{{{fr(z[0])}}} = {n_(d0)}$ years. The clock of the crew shows $\\gamma = {fr(g)}$ times less: {n_(d0 / g)} years.", YRS) if ok(d0 / g) and ok(d0) else None
@tpl("pw_gener", 3)
def _(R):
    z = R.choice(GA); g = z[1]; w = R.randrange(4); e0 = R.choice([60, 100, 120, 200, 240, 480, 500, 720, 900, 1000, 1200]); e = g * e0; k = e - e0
    if w == 0: return an(R, f"The rest energy of a particle is {e0} MeV. What is its total energy at a speed of {vs(z)}?", e, [e0, k, e0 / g], f"$E = \\gamma mc^2 = {fr(g)} \\cdot {e0} = {n_(e)}$.", MEV) if ok(e) else None
    if w == 1: return an(R, f"The rest energy of a particle is {e0} MeV. What is its kinetic energy at a speed of {vs(z)}?", k, [e, e0 * z[0] ** 2 / 2, e0], f"$K = (\\gamma - 1)mc^2 = {fr(g - 1)} \\cdot {e0} = {n_(k)}$. The formula $\\frac{{mv^2}}{{2}}$ does not work at such speeds.", MEV) if ok(k) else None
    if w == 2: return an(R, f"The total energy of a particle is {n_(e)} MeV, and its rest energy is {e0} MeV. What is its speed in units of $c$?", z[0], [1 / g, z[0] ** 2, z[0] / 2], f"$\\gamma = \\frac{{{n_(e)}}}{{{e0}}} = {fr(g)}$, $\\frac{{v}}{{c}} = \\sqrt{{1 - \\frac{{1}}{{\\gamma^2}}}} = {fr(z[0])}$.") if ok(e) and z[2] else None
    n = R.choice([2, 3, 4, 5]); return ratio(R, f"The kinetic energy of a particle is {n} times as large as its rest energy. How does its energy change compared with the energy at rest?", n + 1, [n, n - 1 if n > 2 else 4, n * n], f"$E = mc^2 + K = {n + 1}mc^2$.")
@tpl("pw_gadd", 3)
def _(R):
    a, b = R.choice([F(1, 2), F(3, 5), F(4, 5), F(1, 4), F(1, 5), F(2, 5), F(9, 10), F(3, 4)]), R.choice([F(1, 2), F(3, 5), F(4, 5), F(1, 4), F(2, 5), F(3, 4)]); w = R.randrange(3); q = lambda z: f"{n_(z)}c"
    if w == 2: return mc(f"A spaceship flies at ${q(a)}$ and sends a ray of light forward. What is the speed of this light for people on the Earth?", "$c$", [f"${q(1 + a)}$", f"${q(1 - a)}$", f"${q(a)}$"], "The speed of light in a vacuum is the same for all observers.")
    v = (a + b) / (1 + a * b); return mc(f"A spaceship flies away from the Earth at ${q(a)}$ and fires a probe forward at ${q(b)}$ relative to the ship. What is the speed of the probe relative to the Earth? Use $u = \\frac{{v + u'}}{{1 + \\frac{{vu'}}{{c^2}}}}$.", f"${fr(v)}c$", [f"${fr(x)}c$" for x in rep(v, a + b, abs(a - b), a * b, (a + b) / 2, a + b - a * b) if x != 0][:3], f"$u = \\frac{{{n_(a)} + {n_(b)}}}{{1 + {n_(a)} \\cdot {n_(b)}}}c = {fr(v)}c$. It is always less than $c$.")
deck("pw_gdeck", 1, [
 ("What are the two postulates of special relativity?", "The laws of physics and the speed of light in a vacuum are the same in all inertial frames", ["Time is absolute, and light is a wave", "All motion is relative, and gravity bends light", "Energy is conserved, and momentum is conserved"], "All the other results follow from these two."),
 ("Can an object with a mass reach the speed of light?", "No, it would need infinite energy", ["Yes, if it has enough fuel", "Yes, in a vacuum", "Yes, if its mass is very small"], "$E = \\gamma mc^2$, and $\\gamma$ grows without limit when $v \\to c$."),
 ("Two events happen at the same time in different places for one observer. What does an observer who moves past see?", "The events can happen at different times", ["The events also happen at the same time", "The events happen in the same place", "Only one event happens"], "Simultaneity is relative."),
 ("Why do we not notice time dilation in ordinary life?", "Our speeds are much smaller than the speed of light", ["Our clocks are bad", "Time dilation works only in space", "Time dilation works only for particles"], "For $v \\ll c$ the factor $\\gamma$ is almost exactly 1."),
 ("In which direction does a moving object become shorter?", "Only along its motion", ["In all directions", "Only perpendicular to its motion", "Only upward"], "The size perpendicular to the motion does not change."),
 ("Muons are born high in the atmosphere and live about 2 μs. Why do many of them reach the ground?", "For us their clocks run slowly", ["They fly faster than light", "They are protected by the air", "They turn into light and back"], "In the frame of a muon the atmosphere is much thinner instead."),
 ("You are in a spaceship that flies past the Earth at a constant high speed. What do you notice about your own clock?", "Nothing unusual", ["It runs slowly", "It runs fast", "It stops"], "All the laws of physics are the same in your inertial frame."),
 ("Who measures the proper time between two ticks of a clock?", "The observer for whom the clock is at rest", ["The observer for whom the clock moves the fastest", "Any observer", "Only an observer on the Earth"], "It is the shortest time between these events."),
 ("What does $E = mc^2$ say about a hot and a cold cup of the same tea?", "The hot one has a slightly greater mass", ["The cold one has a slightly greater mass", "Their masses are exactly equal", "The hot one has no mass"], "Energy of any kind adds to the mass, but the difference is far too small to measure."),
])
