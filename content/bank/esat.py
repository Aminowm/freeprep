"""ESAT: problems with several steps in the five modules. English only, no calculator, five choices."""
import math
from .core import *
from .phys import n_, m_, ok
from .chem import DECKS
up = lambda s: s[:1].upper() + s[1:]
def five(stem, v, wrong, why, unit="", key=None):
    """A numerical question with four wrong answers. Each of them is a typical slip; the rest are near values."""
    v = F(v)
    if not ok(v, 4): return None
    out = []
    for x in list(wrong) + [v * 2, v / 2, v * F(3, 2), v * 4, v * F(3, 4), v * 3, v / 4]:
        if x is None: continue
        x = F(x).limit_denominator(10 ** 12) if not isinstance(x, F) else x
        if unit == "%" and v <= 100 < x: continue
        if x <= 0 or x == v or not ok(x, 3) or any(abs(x - y) <= abs(y) / 25 for y in [v] + out): continue
        out.append(x)
        if len(out) == 4: break
    if len(out) < 4: return None
    return mc(stem, m_(v) + unit, [m_(x) + unit for x in out], why, **({"key": key} if key else {}))
def cards(name, level, text):
    """One line is one question: question | right | wrong ;; wrong ;; wrong ;; wrong | why."""
    rows = [[y.strip() for y in x.split("|")] for x in text.strip().splitlines() if x.strip()]
    for r in rows: assert len(r) == 4 and len(r[2].split(";;")) >= 4, (name, r[0])
    @tpl(name, level)
    def _(R):
        q, a, w, e = R.choice(rows); return mc(q, a, [x.strip() for x in w.split(";;")], e, key=name + q[:60])
def part(name, old, level, no=("Who ", "When ", "Kazakhstan")):
    """A deck of another exam without the questions about names and dates."""
    rows = [x for x in DECKS[old] if not any(z in x[0].v[0] for z in no)]
    @tpl(name, level)
    def _(R):
        s, r, w, e = R.choice(rows); return mc(s.v[0], r.v[0], [x.v[0] for x in w], e.v[0], key=name + s.v[0][:60])

# ================= Physics: mechanics =================
@tpl("es_motor", 2)
def _(R):
    W, h, t, V, e = R.choice([200, 300, 400, 500, 600, 800, 1200]), R.choice([3, 4, 5, 6, 8, 10, 12]), R.choice([4, 5, 6, 8, 10, 12, 15, 20]), R.choice([10, 12, 20, 24, 50, 100, 200]), R.choice([25, 40, 50, 60, 75, 80]); P = F(W * h, t); I = P * 100 / e / V
    if not ok(P) or not ok(I, 2) or I > 60: return None
    return five(f"An electric motor lifts a load of weight {W} N through {h} m at a constant speed in {t} s. The motor runs from a {V} V supply and is {e}% efficient. What is the current in the motor?", I, [P / V, P * e / 100 / V, F(W * h * 100, e * V), I * h], rf"Useful power: $\frac{{{W} \cdot {h}}}{{{t}}} = {n_(P)}$ W. Input power: $\frac{{{n_(P)}}}{{{n_(F(e, 100))}}} = {n_(P * 100 / e)}$ W. Current: $I = \frac PV = \frac{{{n_(P * 100 / e)}}}{{{V}}} = {n_(I)}$ A.", " A")
@tpl("es_bounce", 2)
def _(R):
    w = R.choice([0, 1]); k = R.choice([(1, 2), (2, 3), (3, 4), (3, 5), (4, 5), (1, 3), (2, 5), (1, 4)]); r = F(*k); m = R.choice([1, 2, 3, 4, 5, 8]); h1 = F(k[1] ** 2 * m, 20 if k[1] ** 2 * m % 5 == 0 and R.random() < .5 else 10); h2 = h1 * r * r
    if not ok(h1, 2) or not ok(h2, 3) or h1 > 12 or h1 < F(1, 2): return None
    st = f"A ball is dropped from rest from a height of {n_(h1)} m and rises to {n_(h2)} m after its first bounce. Air resistance can be ignored. "
    if w: return mc(st + "What is the ratio of its speed just after the bounce to its speed just before it?", f"${fr(r)}$", [f"${fr(x)}$" for x in dict.fromkeys((r * r, 1 - r * r, 1 - r, r * r / 2 if r * r / 2 != 1 - r else r / 3, F(1, 2) if r != F(1, 2) else F(3, 4), F(5, 6), F(1, 9))) if x != r and 0 < x < 1], rf"$\frac12 mv^2 = mgh$, so $v$ is proportional to $\sqrt h$: $\sqrt{{\frac{{{n_(h2)}}}{{{n_(h1)}}}}} = {fr(r)}$.")
    return five(st + "What percentage of its kinetic energy does it lose in the bounce?", 100 * (1 - r * r), [100 * r * r, 100 * (1 - r), 100 * r], rf"The energy is proportional to the height. The ball keeps $\frac{{{n_(h2)}}}{{{n_(h1)}}} = {fr(r * r)}$ of it.", "%")
@tpl("es_stop", 2)
def _(R):
    v, t, a = R.choice([10, 12, 15, 16, 18, 20, 24, 25, 30]), R.choice([F(1, 2), F(3, 5), F(4, 5), 1, F(2, 5), F(7, 10)]), R.choice([2, 4, 5, 6, 8, 10]); b = F(v * v, 2 * a); d = v * t + b; w = R.choice([0, 1])
    if not ok(b) or not ok(d): return None
    if w: return five(f"A car travels at {v} m/s. The driver sees an obstacle, reacts after {n_(t)} s, and then brakes with a constant deceleration of {a} m/s². What is the total stopping distance?", d, [b, v * t + 2 * b, v * t + F(v, a), v * (t + F(v, a))], rf"Before braking: ${v} \cdot {n_(t)} = {n_(v * t)}$ m. While braking: $\frac{{v^2}}{{2a}} = \frac{{{v * v}}}{{{2 * a}}} = {n_(b)}$ m.", " m")
    k = R.choice([F(3, 2), 2, 3, F(1, 2), F(5, 2)]); 
    if not ok(b * k * k) or not ok(k * v, 2): return None
    return five(f"A car that moves at {v} m/s needs {n_(b)} m to stop after the brakes are applied. The braking force stays the same. What braking distance does the car need at {n_(k * v)} m/s?", b * k * k, [b * k, b * (k + 1), b * k * 2, b * k ** 3], rf"The work of the brakes equals the kinetic energy, so the distance is proportional to $v^2$: ${n_(b)} \cdot {n_(k)}^2 = {n_(b * k * k)}$ m.", " m")
@tpl("es_trip", 2)
def _(R):
    a1, t1, t2, t3 = R.choice([F(1, 2), 1, F(3, 2), 2, 3, 4]), R.choice([4, 5, 6, 8, 10, 12, 20]), R.choice([5, 10, 15, 20, 30, 40, 60]), R.choice([2, 4, 5, 6, 8, 10, 12]); v = a1 * t1; d = v * (F(t1 + t3, 2) + t2); w = R.choice([0, 1]); T = t1 + t2 + t3
    if v > 40 or v.denominator != 1: return None
    st = f"A train starts from rest and accelerates at {n_(a1)} m/s² for {t1} s. It then moves at a constant speed for {t2} s and slows down evenly to rest in {t3} s. "
    if w: return five(st + "What distance does it travel in all?", d, [v * T, v * t2, v * (t1 + t2 + F(t3, 2)), F(v * T, 2)], rf"The top speed is ${n_(a1)} \cdot {t1} = {n_(v)}$ m/s. The area under the speed graph: $\frac12 \cdot {n_(v)} \cdot {t1} + {n_(v)} \cdot {t2} + \frac12 \cdot {n_(v)} \cdot {t3} = {n_(d)}$ m.", " m")
    if not ok(d / T): return None
    return five(st + "What is its average speed for the whole journey?", d / T, [v, v / 2, F(2, 3) * v, v * F(3, 4)], rf"The top speed is {n_(v)} m/s, the distance is {n_(d)} m, and the time is {T} s: $\frac{{{n_(d)}}}{{{T}}} = {n_(d / T)}$ m/s.", " m/s")
@tpl("es_spring2", 3)
def _(R):
    k, F1 = R.choice([20, 25, 40, 50, 80, 100, 200]), R.choice([2, 4, 5, 6, 8, 10, 12, 20]); x = F(F1, k); n = R.choice([2, 3, 4]); w = R.choice([0, 1, 2])
    if w == 0: return five(f"A spring with a spring constant of {k} N/m obeys Hooke's law. It is stretched slowly by a force that grows from 0 to {F1} N. How much energy is stored in the spring?", F1 * x / 2, [F1 * x, F(F1 * k), F1 * x / 4, x * x * k * 2], rf"Extension: $x = \frac{{{F1}}}{{{k}}} = {n_(x)}$ m. Energy: $\frac12 Fx = \frac12 \cdot {F1} \cdot {n_(x)} = {n_(F1 * x / 2)}$ J.", " J") if ok(x) and ok(F1 * x / 2) else None
    if w == 1: return five(f"A force of {F1} N stretches a spring by {n_(100 * x)} cm within the limit of proportionality. {['', '', 'Two', 'Three', 'Four'][n]} such springs are joined end to end, and the same force stretches the chain. What is the total extension?", 100 * x * n, [100 * x, 100 * x / n, 100 * x * n * n], rf"The same force acts on every spring, so each of them stretches by {n_(100 * x)} cm.", " cm") if ok(100 * x) and ok(100 * x / n) else None
    return five(f"A load of {F1} N stretches a spring by {n_(100 * x)} cm within the limit of proportionality. The same load now hangs from {['', '', 'two', 'three', 'four'][n]} such springs side by side, sharing it equally. What is the extension of each spring?", 100 * x / n, [100 * x, 100 * x * n, 100 * x / n / n], rf"Each spring carries ${n_(F(F1, n))}$ N, so its extension is ${n_(100 * x)} : {n} = {n_(100 * x / n)}$ cm.", " cm") if ok(100 * x) and ok(100 * x / n) and ok(F(F1, n)) else None
@tpl("es_drag", 2)
def _(R):
    m, a = R.choice([50, 60, 70, 80, 90, 100, 120]), R.choice([2, 3, 4, 5, 6, 7, 8]); D = m * (10 - a); w = R.choice([0, 1])
    if w: return five(f"A skydiver with a total mass of {m} kg falls straight down. At one moment the air resistance is {D} N. What is the acceleration at this moment? Take $g = 10$ N/kg.", a, [F(D, m) if F(D, m) != a else 10 - a + 1, 10, F(m * 10 + D, m)], rf"The resultant force is ${m * 10} - {D} = {m * a}$ N, so $a = \frac{{{m * a}}}{{{m}}} = {a}$ m/s².", " m/s²")
    return five(f"A skydiver with a total mass of {m} kg falls straight down with an acceleration of {a} m/s² at one moment. What is the air resistance at this moment? Take $g = 10$ N/kg.", D, [m * a if m * a != D else m * 10, m * 10, m * (10 + a)], rf"${m * 10} - D = {m} \cdot {a}$, so $D = {D}$ N.", " N")
@tpl("es_explode", 3)
def _(R):
    m1, m2, v1 = R.choice([1, 2, 3, 4, 5]), R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([2, 3, 4, 6, 8, 10, 12]); v2 = F(m1 * v1, m2); E1, E2 = F(m1 * v1 * v1, 2), m2 * v2 * v2 / 2; w = R.choice([0, 1])
    if m1 == m2 or not ok(v2, 2) or not ok(E1 + E2): return None
    st = f"Two trolleys with masses {m1} kg and {m2} kg stand at rest with a compressed spring between them. The spring is released, and the {m1} kg trolley moves off at {v1} m/s. "
    if w: return five(st + "How much energy did the spring pass to the trolleys?", E1 + E2, [E1, E1 * 2, F((m1 + m2) * v1 * v1, 2), E2], rf"Momentum is conserved: ${m1} \cdot {v1} = {m2}v$, so $v = {n_(v2)}$ m/s. The energies: ${n_(E1)} + {n_(E2)} = {n_(E1 + E2)}$ J.", " J")
    return mc(st + "What is the ratio of the kinetic energy of the lighter trolley to that of the heavier one?", f"${max(m1, m2)} : {min(m1, m2)}$", [f"$1 : 1$", f"${min(m1, m2)} : {max(m1, m2)}$", f"${max(m1, m2) ** 2} : {min(m1, m2) ** 2}$", f"${m1 + m2} : {min(m1, m2)}$"], r"The momenta are equal, and $E = \frac{p^2}{2m}$, so the energies are in the inverse ratio of the masses.") if math.gcd(m1, m2) == 1 else None
cards("es_mech_deck", 2, """
A skydiver falls at terminal velocity before the parachute opens. Which statement is true? | The weight equals the air resistance | The weight is greater than the air resistance ;; The acceleration is $g$ ;; The kinetic energy increases ;; No forces act on the skydiver | At a constant velocity the resultant force is zero.
A book lies on a table. Which force is the pair of the book's weight by Newton's third law? | The pull of the book on the Earth | The push of the table on the book ;; The push of the book on the table ;; The weight of the table ;; The friction between the book and the table | A pair acts on two different bodies and is of the same kind, here gravity.
A ball is thrown straight up with no air resistance. What is its acceleration at the highest point? | $g$ downward | Zero ;; $g$ upward ;; Less than $g$, downward ;; It depends on the mass of the ball | The speed is zero for a moment, but the weight still acts.
Which of these quantities is a scalar? | Kinetic energy | Momentum ;; Acceleration ;; Weight ;; Displacement | Energy has no direction.
Which of these quantities is a vector? | Momentum | Speed ;; Mass ;; Power ;; Work | Momentum has the direction of the velocity.
What does the area under a velocity–time graph give? | The displacement | The acceleration ;; The force ;; The momentum ;; The power | Velocity multiplied by time is a distance in the given direction.
What does the gradient of a distance–time graph give? | The speed | The acceleration ;; The total distance ;; The force ;; The kinetic energy | It is the change of distance per unit of time.
A car moves at a constant speed along a straight level road. What is the resultant force on it? | Zero | Equal to the driving force ;; Equal to the weight ;; Forward and constant ;; Backward and constant | The driving force balances the resistance.
The speed of a car doubles. How does its kinetic energy change? | It becomes 4 times greater | It doubles ;; It stays the same ;; It becomes 8 times greater ;; It becomes $\\sqrt2$ times greater | $E = \\frac12 mv^2$.
Why does a crumple zone make a crash less dangerous? | The time of stopping grows, so the force falls | The change of momentum falls ;; The mass of the car falls ;; The kinetic energy disappears before the crash ;; The speed before the crash falls | $F = \\frac{\\Delta p}{\\Delta t}$, and the change of momentum is the same.
An astronaut flies from the Earth to the Moon. What happens to the mass and the weight? | The mass stays the same, the weight falls | Both fall ;; Both stay the same ;; The mass falls, the weight stays the same ;; The mass stays the same, the weight grows | Mass is the amount of matter, weight depends on the gravitational field.
In which collision is kinetic energy conserved? | In an elastic one | In any collision ;; In a collision after which the bodies stick together ;; Only if the masses are equal ;; In no collision at all | Momentum is conserved in all of them, kinetic energy only in an elastic one.
""")
# ================= Physics: electricity and magnetism =================
@tpl("es_three", 2)
def _(R):
    r, w = R.choice([2, 4, 6, 8, 10, 12, 20, 30, 40]), R.choice([0, 1, 2, 3]); I = R.choice([F(1, 5), F(2, 5), F(1, 2), F(3, 5), F(4, 5), 1, 2]); V = F(3 * r, 2) * I
    if not ok(V, 2): return None
    st = f"Three identical {r} Ω resistors are connected to a {n_(V)} V battery: two of them in parallel, and the third in series with this pair. "
    if w == 0: return five(st + "What is the current in the battery?", I, [V / r, V / (3 * r), I / 2, V / (2 * r)], rf"The pair has a resistance of ${n_(F(r, 2))}$ Ω, and the whole circuit ${n_(F(3 * r, 2))}$ Ω. $I = \frac{{{n_(V)}}}{{{n_(F(3 * r, 2))}}} = {n_(I)}$ A.", " A")
    if w == 1: return five(st + "What is the voltage across one of the parallel resistors?", V / 3, [V / 2, F(2, 3) * V, V, V / 6], rf"The pair has half the resistance of the third resistor, so it takes one third of the voltage: $\frac{{{n_(V)}}}{{3}} = {n_(V / 3)}$ V.", " V")
    if w == 2: return five(st + "What is the total power?", V * I, [I * I * r, V * I / 2, V * V / r, V * V / (3 * r)], rf"$R = {n_(F(3 * r, 2))}$ Ω, $I = {n_(I)}$ A, $P = VI = {n_(V * I)}$ W.", " W")
    return mc(f"Three identical resistors are connected to a {n_(V)} V battery: two of them in parallel, and the third in series with this pair. How many times greater is the power in the third resistor than in one of the parallel ones?", "$4$", ["$2$", "$1$", r"$\frac12$", "$8$", r"$\frac14$"], "The third resistor has twice the current of each parallel one, and $P = I^2R$.", key="es_three4")
@tpl("es_transf", 2)
def _(R):
    V1, k, I2 = R.choice([12, 20, 24, 120, 240, 400]), R.choice([2, 4, 5, 10, 20]), R.choice([F(1, 2), 1, 2, 3, 4, 5, 6, 8, 10]); N2 = R.choice([50, 100, 200, 250]); dn = R.random() < .6; V2 = F(V1, k) if dn else V1 * k; N1 = N2 * k if dn else None; w = R.choice([0, 1])
    if not ok(V2): return None
    if not dn: N1, N2 = N2, N2 * k
    I1 = V2 * I2 / V1; st = f"An ideal transformer has {N1} turns on its primary coil and {N2} turns on its secondary coil. The primary voltage is {V1} V. "
    if not ok(I1): return None
    if w: return five(st + f"The current in the secondary coil is {n_(I2)} A. What is the current in the primary coil?", I1, [I2 * V1 / V2, I2, I1 * 2], rf"$V_2 = {V1} \cdot \frac{{{N2}}}{{{N1}}} = {n_(V2)}$ V. The powers are equal: $I_1 = \frac{{{n_(V2)} \cdot {n_(I2)}}}{{{V1}}} = {n_(I1)}$ A.", " A")
    return five(st + f"A device that takes {n_(I2)} A is connected to the secondary coil. What is the power of the device?", V2 * I2, [V1 * I2, V1 * V1 * I2 / V2, V2 * I2 / 2], rf"$V_2 = {V1} \cdot \frac{{{N2}}}{{{N1}}} = {n_(V2)}$ V, $P = {n_(V2)} \cdot {n_(I2)} = {n_(V2 * I2)}$ W.", " W")
@tpl("es_heater", 3)
def _(R):
    V, I, m, c, dT = R.choice([10, 12, 20, 24, 200, 230, 240]), R.choice([2, 3, 4, 5, 8, 10]), R.choice([F(1, 2), 1, 2, F(1, 5), F(1, 4)]), R.choice([400, 500, 900, 2000, 4200]), R.choice([5, 10, 15, 20, 25, 30, 40]); e = R.choice([100, 80, 50, 60]); Q = F(m * c * dT); t = Q * 100 / e / (V * I)
    if not ok(t) or t < 5 or t > 4000 or t.denominator != 1: return None
    return five(f"A heater works at {V} V and {I} A. It heats {n_(m)} kg of a material with a specific heat capacity of {c} J/(kg·°C). {'All the energy goes to the material.' if e == 100 else f'{e}% of the energy goes to the material.'} How long does it take to raise the temperature by {dT} °C?", t, [t * e / 100 if e != 100 else t * 2, Q / V, Q * 100 / e / I if Q / I / t > 1 else None, t * 60 if t < 60 else t / 60], rf"Energy needed: ${n_(m)} \cdot {c} \cdot {dT} = {n_(Q)}$ J. Useful power: ${V} \cdot {I}{'' if e == 100 else rf' \cdot {n_(F(e, 100))}'} = {n_(F(V * I * e, 100))}$ W. Time: ${n_(t)}$ s.", " s")
@tpl("es_cost", 1)
def _(R):
    P, t, d = R.choice([F(1, 2), 1, F(3, 2), 2, F(5, 2), 3]), R.choice([10, 15, 20, 30, 40, 45]), R.choice([2, 4, 5, 10, 20, 30]); E_ = P * t * d / 60
    if not ok(E_): return None
    return five(f"A {n_(1000 * P)} W heater is used for {t} minutes a day. How much energy does it transfer in {d} days?", E_, [P * t * d if P * t * d < 2000 else None, P * t / 60, E_ * 60 / 24, E_ * F(36, 10)], rf"The time is $\frac{{{t} \cdot {d}}}{{60}} = {n_(F(t * d, 60)) if ok(F(t * d, 60)) else fr(F(t * d, 60))}$ h. Energy: ${n_(P)} \cdot \frac{{{t} \cdot {d}}}{{60}} = {n_(E_)}$ kWh.", " kWh")
@tpl("es_force_wire", 2)
def _(R):
    B, I, l_, k = R.choice([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2)]), R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([10, 20, 25, 40, 50]), R.choice([2, 3, 4]); f = B * I * F(l_, 100); w = R.choice([0, 1])
    if not ok(f): return None
    if w: return five(f"A wire {l_} cm long lies at right angles to a uniform magnetic field of {n_(B)} T and carries a current of {I} A. What is the force on the wire?", f, [f * 100, f * 10, f / 10, B * I], rf"$F = BIL = {n_(B)} \cdot {I} \cdot {n_(F(l_, 100))} = {n_(f)}$ N.", " N")
    m = f * 100
    if not ok(m): return None
    return five(f"A horizontal wire {l_} cm long hangs at rest in a horizontal magnetic field of {n_(B)} T, at right angles to it. The current in the wire is {I} A, and the magnetic force balances the weight. What is the mass of the wire? Take $g = 10$ N/kg.", m, [m * 10, m / 10, m * 2, m / 2], rf"$mg = BIL = {n_(f)}$ N, so $m = {n_(f / 10)}$ kg, which is {n_(m)} g.", " g")
cards("es_el_deck", 2, """
The voltage across a filament lamp grows. Why does its resistance grow? | The filament gets hotter | There are fewer electrons in the filament ;; The filament gets shorter ;; The current falls to zero ;; The filament becomes an insulator | In a hot metal the ions vibrate more and electrons collide with them more often.
What happens to the resistance of an LDR when the light on it gets brighter? | It falls | It grows ;; It stays the same ;; It becomes infinite ;; It first grows and then falls | Light frees more charge carriers.
What happens to the resistance of an NTC thermistor when it is heated? | It falls | It grows ;; It stays the same ;; It becomes zero at once ;; It depends on the direction of the current | More charge carriers appear as the temperature rises.
One more resistor is added in parallel to a circuit with an ideal battery. What happens? | The total resistance falls and the battery current grows | The total resistance grows and the battery current falls ;; Nothing changes ;; The voltage of the battery falls to zero ;; The current in the other resistors falls | There is one more path for the current.
How is an ammeter connected, and what is its ideal resistance? | In series, zero | In parallel, zero ;; In series, infinite ;; In parallel, infinite ;; Either way, zero | It must not change the current that it measures.
How is a voltmeter connected, and what is its ideal resistance? | In parallel, infinite | In series, infinite ;; In parallel, zero ;; In series, zero ;; Either way, infinite | It must not take any current from the circuit.
Why is electricity sent over long distances at a high voltage? | The current is smaller, so less energy is lost as heat | The resistance of the wires falls ;; The electrons move faster ;; The frequency becomes higher ;; The power sent becomes smaller | For the same power $I = \\frac PV$, and the loss is $I^2R$.
Why does a transformer not work with direct current? | A steady current gives a magnetic field that does not change | Direct current cannot flow in a coil ;; The iron core melts ;; The voltage is always too low ;; Direct current has no magnetic field | A voltage is induced only when the field through the coil changes.
What makes the induced voltage in a coil larger when a magnet moves into it? | Moving the magnet faster | Holding the magnet still inside ;; Using fewer turns ;; Using a weaker magnet ;; Increasing the resistance of the coil | The voltage depends on how fast the field through the coil changes.
A charged rod repels a small ball with a positive charge. What is the charge of the rod? | Positive | Negative ;; Negative, if the rod is made of plastic ;; Zero ;; It depends on the mass of the ball | Like charges repel each other.
What does a split-ring commutator do in a d.c. motor? | It reverses the current in the coil every half turn | It makes the magnetic field stronger ;; It measures the current ;; It turns d.c. into heat ;; It reverses the poles of the magnet | So the coil keeps turning in one direction.
Which change makes an electromagnet weaker? | Taking the iron core out | Adding turns ;; Increasing the current ;; Winding the turns closer together ;; Adding a second battery in series | Iron makes the field many times stronger.
""")
# ================= Physics: waves =================
@tpl("es_echo", 1)
def _(R):
    w = R.choice([0, 1, 2]); t = R.choice([F(1, 5), F(2, 5), F(3, 5), F(4, 5), 1, F(6, 5), F(3, 2), 2, F(5, 2), 3, 4])
    if w == 0: v = R.choice([320, 330, 340]); return five(f"A person claps near a cliff and hears the echo {n_(t)} s later. The speed of sound is {v} m/s. How far away is the cliff?", v * t / 2, [v * t, v * t / 4, v * t * 2], rf"The sound travels there and back: $\frac{{{v} \cdot {n_(t)}}}{{2}} = {n_(v * t / 2)}$ m.", " m")
    if w == 1: v = 1500; return five(f"A ship sends a pulse of sound straight down and receives its echo {n_(t)} s later. Sound moves through the sea water at {v} m/s. How deep is the sea there?", v * t / 2, [v * t, v * t / 4, v * t * 2], rf"The pulse travels down and back: $\frac{{{v} \cdot {n_(t)}}}{{2}} = {n_(v * t / 2)}$ m.", " m")
    v, d = R.choice([1000, 1500, 5000]), R.choice([3, 6, 9, 12, 15, 30, 45, 60]); u = F(2 * d * 10 ** 6, 100 * v)
    if not ok(u): return None
    return five(f"An ultrasound pulse moves at {v} m/s through a block of material and returns from its far side. The block is {d} cm thick. How long is it between the sending and the return of the pulse?", u, [u / 2, u * 2, u * 10], rf"The path is ${n_(F(2 * d, 100))}$ m, so the time is $\frac{{{n_(F(2 * d, 100))}}}{{{v}}}$ s, which is {n_(u)} µs.", " µs")
@tpl("es_depth", 2)
def _(R):
    v1, l1, k = R.choice([12, 15, 16, 20, 24, 30, 40, 60]), R.choice([2, 3, 4, 5, 6, 8, 10, 12]), R.choice([F(1, 2), F(2, 3), F(3, 4), F(1, 4), F(3, 5), F(4, 5)]); v2, l2, f = v1 * k, l1 * k, F(v1, l1); w = R.choice([0, 1])
    if not (ok(v2) and ok(l2) and ok(f)): return None
    st = f"Water waves move at {v1} cm/s with a wavelength of {l1} cm in deep water. In shallow water their speed falls to {n_(v2)} cm/s. "
    if w: return five(st + "What is their wavelength in the shallow water?", l2, [l1, l1 / k, F(v1, l1), v2], rf"The frequency stays the same: $\frac{{{v1}}}{{{l1}}} = {n_(f)}$ Hz. The wavelength is $\frac{{{n_(v2)}}}{{{n_(f)}}} = {n_(l2)}$ cm.", " cm")
    return five(st + "What is their frequency in the shallow water?", f, [f * k, f / k, v2], rf"The source sets the frequency, and it does not change: $\frac{{{v1}}}{{{l1}}} = {n_(f)}$ Hz.", " Hz")
@tpl("es_crests", 2)
def _(R):
    n, l_, m, t = R.choice([4, 5, 6, 7, 9, 11]), R.choice([F(1, 2), F(3, 2), 2, 3, 4, 5, 6, 8]), R.choice([3, 4, 5, 6, 8, 10, 12, 15, 20]), R.choice([2, 4, 5, 8, 10, 12, 20, 30]); f = F(m, t); v = f * l_; d = (n - 1) * l_
    if not ok(f) or not ok(v): return None
    return five(f"The distance from the 1st to the {n}th crest of a water wave is {n_(d)} m. In {t} s {m} whole waves pass a pole. What is the speed of the wave?", v, [f * d / n, f * d, l_ / f, f * d / (n - 2)], rf"There are {n - 1} wavelengths between these crests, so $\lambda = {n_(l_)}$ m. $f = \frac{{{m}}}{{{t}}} = {n_(f)}$ Hz. $v = f\lambda = {n_(v)}$ m/s.", " m/s")
@tpl("es_em", 2)
def _(R):
    a, e = R.choice([1, 2, 3, 4, 5, 6, 10, 12, 15]), R.choice([5, 6, 7, 8, 9, 10]); f = a * 10 ** e; lam = F(3 * 10 ** 8, f); w = R.choice([0, 1])
    if not ok(lam, 2): return None
    if w: return five(f"An electromagnetic wave has a frequency of {m_(f)} Hz. What is its wavelength in a vacuum? The speed of light is $3 \\times 10^{{8}}$ m/s.", lam, [lam * 10, lam / 10, F(f, 3 * 10 ** 8), lam * 9], rf"$\lambda = \frac cf = \frac{{3 \times 10^{{8}}}}{{{n_(f)}}} = {n_(lam)}$ m.", " m")
    return five(f"The wavelength of an electromagnetic wave in a vacuum is {m_(lam)} m. What is its frequency? The speed of light is $3 \\times 10^{{8}}$ m/s.", f, [f * 10, F(f, 10), 3 * 10 ** 8 * lam, f * 9], rf"$f = \frac c\lambda = \frac{{3 \times 10^{{8}}}}{{{n_(lam)}}} = {n_(f)}$ Hz.", " Hz")
cards("es_wave_deck", 1, """
Which of these waves is longitudinal? | Sound in air | Light ;; A wave on a rope shaken sideways ;; Radio waves ;; X-rays | In it the particles vibrate along the direction of travel.
Which list is in the order of increasing frequency? | Radio, microwaves, infrared, visible light | Visible light, infrared, microwaves, radio ;; X-rays, ultraviolet, visible light, infrared ;; Microwaves, radio, visible light, infrared ;; Infrared, ultraviolet, visible light, X-rays | The full order is radio, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays.
What do all electromagnetic waves have in common? | Their speed in a vacuum | Their wavelength ;; Their frequency ;; Their energy ;; Their source | It is $3 \\times 10^{8}$ m/s.
Light goes from air into glass. What happens to its speed, wavelength, and frequency? | The speed and the wavelength fall, the frequency stays the same | All three fall ;; The speed falls, the wavelength and the frequency stay the same ;; The speed stays the same, the wavelength falls, the frequency grows ;; The speed and the frequency fall, the wavelength stays the same | The source sets the frequency, and $v = f\\lambda$.
An ambulance with its siren on moves away from a listener. What does the listener hear? | A lower pitch than the real one | A higher pitch than the real one ;; The real pitch ;; No sound ;; A pitch that grows all the time | The wavelength that reaches the listener becomes longer. This is the Doppler effect.
A sound becomes louder, but its pitch does not change. What changed in the wave? | The amplitude | The frequency ;; The wavelength ;; The speed ;; The period | The pitch depends on the frequency, the loudness depends on the amplitude.
Why can sound not travel through a vacuum? | There are no particles to pass the vibration on | A vacuum is too cold ;; Sound is too slow ;; The frequency becomes zero ;; A vacuum reflects sound | Sound is a vibration of matter.
Which waves are used in remote controls and thermal cameras? | Infrared | Ultraviolet ;; X-rays ;; Gamma rays ;; Sound waves | Warm objects send out infrared radiation.
Which waves can ionize atoms? | Gamma rays | Radio waves ;; Microwaves ;; Infrared ;; Red light | Ionization needs a high frequency.
What does a ray of light do when it enters a glass block along the normal? | It goes on without bending | It bends toward the normal ;; It bends away from the normal ;; It is reflected completely ;; It turns back | The angle of incidence is zero, so the angle of refraction is zero too.
When can total internal reflection happen? | When light goes from glass to air at a large angle of incidence | When light goes from air to glass at a large angle ;; When light goes from air to water along the normal ;; Only in a mirror ;; When light goes from glass to air along the normal | Light must come from the denser medium, and the angle must be greater than the critical one.
What is the range of sound frequencies that a healthy young person hears? | From 20 Hz to 20 kHz | From 20 kHz to 20 MHz ;; From 0 to 200 Hz ;; From 2 kHz to 200 kHz ;; From 200 kHz up | Sound above 20 kHz is called ultrasound.
""")
# ================= Physics: heat, matter, radioactivity =================
@tpl("es_count", 3)
def _(R):
    b, k, T, a = R.choice([10, 15, 20, 25, 30, 40]), R.choice([2, 3, 4]), R.choice([2, 3, 5, 6, 8, 10, 12]), R.choice([10, 15, 20, 25, 30, 40]); A0, A1 = a * 2 ** k + b, a + b; w = R.choice([0, 1])
    st = f"Near a radioactive source a counter shows {A0} counts per minute. The background is {b} counts per minute. "
    if w: return five(st + f"After {T * k} hours the counter shows {A1}. What is the half-life of the source?", T, [F(T * k), T * 2, F(T * k, k + 1), F(T * k, 2) if k != 2 else T * 3], rf"Without the background: {a * 2 ** k} and {a}, which is ${2 ** k} = 2^{k}$ times less. So {k} half-lives passed: ${T * k} : {k} = {T}$ h.", " hours")
    return five(st + f"The half-life is {T} hours. What will the counter show in {T * k} hours?", A1, [a, F(A0, 2 ** k), a * 2 + b, F(A0, 2 ** k) + b], rf"The source alone gives {a * 2 ** k}. After {k} half-lives: ${a * 2 ** k} : 2^{k} = {a}$. With the background: ${a} + {b} = {A1}$.", "")
@tpl("es_two_iso", 3)
def _(R):
    T1, r = R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([2, 3, 4]); T2 = T1 * r; n = R.choice([1, 2]); t = T2 * n; k = r * n - n
    if k > 6: return None
    return mc(f"A sample contains equal numbers of atoms of isotopes X and Y. The half-life of X is {T1} days, and the half-life of Y is {T2} days. What is the ratio of the number of atoms of Y to the number of atoms of X after {t} days?", f"${2 ** k} : 1$", [f"${x} : 1$" for x in dict.fromkeys((r, 2 ** (r * n), 2 ** n, 2 ** (k + 1), k + 1, 2 ** k + 1, 2 ** k * 3)) if x not in (2 ** k, 1)], rf"X has {r * n} half-lives and Y has {n}. The ratio is $\frac{{2^{{{r * n}}}}}{{2^{{{n}}}}} = {2 ** k}$.")
@tpl("es_alloy", 2)
def _(R):
    d1, d2, v1, v2 = R.choice([2, 3, 4, 5]), R.choice([6, 7, 8, 9, 10, 11]), R.choice([10, 20, 30, 40, 50, 60]), R.choice([10, 20, 30, 40, 50, 60]); w = R.choice([0, 1])
    if w: d = F(d1 * v1 + d2 * v2, v1 + v2); return five(f"{v1} cm³ of a metal with a density of {d1} g/cm³ is melted together with {v2} cm³ of a metal with a density of {d2} g/cm³. The volumes add up. What is the density of the alloy?", d, [F(d1 + d2, 2), F(d1 * v2 + d2 * v1, v1 + v2), d1 + d2], rf"Mass: ${v1} \cdot {d1} + {v2} \cdot {d2} = {d1 * v1 + d2 * v2}$ g. Volume: {v1 + v2} cm³. Density: ${n_(d)}$ g/cm³.", " g/cm³") if ok(d, 2) and v1 != v2 else None
    m = R.choice([1, 2, 3, 4, 5]) * d1 * d2; d = F(2 * m * d1 * d2, m * d1 + m * d2)
    return five(f"Equal masses of two liquids with densities of {d1} g/cm³ and {d2} g/cm³ are mixed, and the volumes add up. What is the density of the mixture?", d, [F(d1 + d2, 2), d1 + d2, F(d2 - d1)], rf"Take {m} g of each. The volumes are {m // d1} cm³ and {m // d2} cm³, so the density is $\frac{{{2 * m}}}{{{m // d1 + m // d2}}} = {n_(d)}$ g/cm³.", " g/cm³", key=f"es_alloy{d1}{d2}") if ok(d, 2) else None
@tpl("es_bubble", 3)
def _(R):
    d, V = R.choice([5, 10, 20, 30, 40, 50]), R.choice([1, 2, 4, 5, 6, 10, 20]); k = F(100 + 10 * d, 100); w = R.choice([0, 1])
    if w: return five(f"An air bubble of volume {V} cm³ rises from a depth of {d} m to the surface of a lake at constant temperature. The atmospheric pressure is 100 kPa, and each metre of water adds 10 kPa. What is the volume of the bubble at the surface?", V * k, [V * (k - 1), V / k, V * 2 * k], rf"The pressure falls from {100 + 10 * d} kPa to 100 kPa. $pV$ stays the same: $V = {V} \cdot \frac{{{100 + 10 * d}}}{{100}} = {n_(V * k)}$ cm³.", " cm³")
    return five(f"A cylinder holds {V} litres of gas at {100 + 10 * d} kPa. What volume will this gas take up at 100 kPa and the same temperature?", V * k, [V * (k - 1), V / k, V * 2 * k], rf"$p_1V_1 = p_2V_2$: $V_2 = \frac{{{100 + 10 * d} \cdot {V}}}{{100}} = {n_(V * k)}$ litres.", " litres")
@tpl("es_chain", 2)
def _(R):
    Z, N_ = R.choice([84, 86, 88, 90, 91, 92, 93, 94]), R.choice([130, 132, 134, 136, 138, 140, 142, 144]); A = Z + N_; a, b = R.choice([(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2), (2, 3), (1, 3)]); Z2, A2 = Z - 2 * a + b, A - 4 * a; w = R.choice([0, 1, 2]); pl = lambda n, x: f"{['', 'one', 'two', 'three'][n]} {x} particle{'s' if n > 1 else ''}"
    st = f"A nucleus has {Z} protons and {A - Z} neutrons. It gives out {pl(a, 'alpha')} and {pl(b, 'beta')} (electrons). "
    if w == 0: return five(st + "How many neutrons does the final nucleus have?", A2 - Z2, [A - Z - 2 * a, A - Z - 2 * a + b, A - Z - 4 * a, A2], rf"Each alpha particle takes away 2 neutrons, and each beta decay turns a neutron into a proton: ${A - Z} - {2 * a} - {b} = {A2 - Z2}$.")
    if w == 1: return mc(st + "How many protons does the final nucleus have?", f"${Z2}$", [f"${x}$" for x in dict.fromkeys((Z - 2 * a, Z - 2 * a - b, Z + b, Z - 4 * a + b, Z, Z + 2 * a - b)) if x != Z2], rf"Each alpha particle takes away 2 protons, each beta decay adds one: ${Z} - {2 * a} + {b} = {Z2}$.")
    return mc(st + "What is the mass number of the final nucleus?", f"${A2}$", [f"${x}$" for x in dict.fromkeys((A - 2 * a, A - 4 * a - b, A - 4 * a + b, A - 2 * a + b, A)) if x != A2], rf"Only alpha particles change it: ${A} - 4 \cdot {a} = {A2}$.")
cards("es_matter_deck", 1, """
How does energy pass through a metal spoon in hot tea? | Mainly by free electrons | By convection ;; By radiation only ;; By moving ions along the spoon ;; By evaporation | Free electrons carry energy quickly, so metals conduct well.
Why does convection not happen in solids? | Their particles cannot move from place to place | Solids have no particles ;; Solids do not expand ;; Solids are always cold ;; Their particles do not vibrate | In convection the hot fluid itself moves up.
Which surface gives out the most infrared radiation at the same temperature? | Matt black | Shiny silver ;; Matt white ;; Shiny white ;; Polished copper | Dull dark surfaces are the best emitters and absorbers.
Ice at 0 °C melts. What happens to its temperature and energy? | The temperature stays the same, the internal energy grows | Both grow ;; Both stay the same ;; The temperature grows, the internal energy stays the same ;; The temperature stays the same, the internal energy falls | The energy goes into breaking the bonds between the molecules.
Why does a gas press on the walls of its container? | Its molecules hit the walls | Its molecules attract the walls ;; The molecules expand ;; The molecules are hot ;; The gas has no weight | Each hit changes the momentum of a molecule.
Which radiation is stopped by a sheet of paper? | Alpha | Beta ;; Gamma ;; X-rays ;; Neutrons | Alpha particles are heavy and strongly ionizing, so they lose energy quickly.
Which radiation is the most penetrating? | Gamma | Alpha ;; Beta ;; Infrared ;; Visible light | Thick lead or concrete is needed to weaken it.
Which radiation ionizes air the most strongly? | Alpha | Beta ;; Gamma ;; Microwaves ;; Radio waves | The charge of an alpha particle is $+2$ and it moves slowly.
What is an alpha particle? | A nucleus of helium | A fast electron ;; A neutron ;; An electromagnetic wave ;; A nucleus of hydrogen | It has two protons and two neutrons.
What happens in the nucleus during beta (electron) decay? | A neutron turns into a proton and an electron | A proton turns into a neutron and an electron ;; An electron from the shell leaves the atom ;; Two protons and two neutrons leave ;; Only energy leaves | The mass number stays the same, and the atomic number grows by 1.
What is the half-life? | The time in which half of the nuclei decay | Half of the time in which all nuclei decay ;; The time until the first decay ;; The time in which the mass of one nucleus halves ;; The age of half of the atoms | It does not depend on how many nuclei there are.
What happens to the half-life of a source when it is heated? | It stays the same | It becomes shorter ;; It becomes longer ;; It doubles ;; It becomes zero | The decay of nuclei does not depend on temperature or pressure.
What happens in nuclear fusion? | Light nuclei join into a heavier one | A heavy nucleus splits ;; Electrons join a nucleus ;; Atoms form a molecule ;; A nucleus gives out an alpha particle | It gives energy to the stars.
What is fission? | A heavy nucleus splits into two parts after it takes in a neutron | Two light nuclei join ;; An atom loses an electron ;; A molecule breaks into atoms ;; A nucleus gives out gamma rays only | New neutrons fly out, so a chain reaction is possible.
Why does water in a pan get hot faster with a lid on? | Less energy leaves with the vapor | The boiling point falls a lot ;; The lid makes energy ;; The water becomes lighter ;; The lid stops conduction through the pan | Evaporation carries a lot of energy away.
A gas in a closed rigid container is heated. What happens to its pressure? | It grows, because the molecules hit the walls harder and more often | It falls, because the molecules become lighter ;; It stays the same, because the volume is the same ;; It grows, because the molecules expand ;; It falls, because there are fewer molecules | The average kinetic energy of the molecules grows with the temperature.
""")
# ================= Mathematics 1 =================
@tpl("es_std", 1)
def _(R):
    a, b, c = R.choice([2, 3, 4, 5, 6, 8]), R.choice([2, 3, 4, 5, 6, 9]), R.choice([2, 3, 4, 5, 6, 8]); p, q, r = R.randint(3, 9), R.randint(-8, 6), R.randint(-6, 7); v = F(a * b, c); e = p + q - r
    if q in (0, 1) or r in (0, 1) or not ok(v, 3): return None
    while v >= 10: v /= 10; e += 1
    while v < 1: v *= 10; e -= 1
    if e in (0, 1): return None
    t = lambda m, k: rf"${n_(m)} \times 10^{{{k}}}$"
    return mc(rf"What is $\frac{{({a} \times 10^{{{p}}}) \times ({b} \times 10^{{{q}}})}}{{{c} \times 10^{{{r}}}}}$ in standard form?", t(v, e), [t(v, x) for x in (e + 1, e - 1, p + q + r if p + q + r not in (e, e + 1, e - 1, 0, 1) else e + 2)] + [t(v, x) for x in (e - 2, e + 3, e - 3) if x not in (0, 1)], rf"$\frac{{{a} \cdot {b}}}{{{c}}} = {n_(F(a * b, c))}$, and the powers give $10^{{{p} + ({q}) - ({r})}} = 10^{{{p + q - r}}}$." + (rf" In standard form: ${t(v, e)[1:-1]}$." if p + q - r != e else ""))
@tpl("es_recurd", 2)
def _(R):
    w = R.choice([0, 1]); d = R.randint(1, 9); a = R.randint(10, 98)
    if w == 0:
        if a % 11 == 0: return None
        v = F(a, 99); s = rf"0.\dot{{{a // 10}}}\dot{{{a % 10}}}"; why = rf"Let $x = {s}$. Then $100x - x = {a}$, so $x = \frac{{{a}}}{{99}}{'' if v.denominator == 99 else ' = ' + fr(v)}$."; W = [F(a, 100), F(a, 90), F(a + 1, 99), F(a, 999)]
    else:
        e = R.randint(1, 9)
        if e == 9 or e == d: return None
        v = F(10 * d + e - d, 90); s = rf"0.{d}\dot{{{e}}}"; why = rf"Let $x = {s}$. Then $100x - 10x = {10 * d + e} - {d}$, so $x = \frac{{{10 * d + e - d}}}{{90}}{'' if v.denominator == 90 else ' = ' + fr(v)}$."; W = [F(10 * d + e, 99), F(10 * d + e, 90), F(10 * d + e, 100), F(e, 9) if F(e, 9) != v else None]
    return mc(f"Which fraction is equal to the recurring decimal ${s}$?", f"${fr(v)}$", [f"${fr(x)}$" for x in W if x and x != v and x < 1], why)
@tpl("es_prop", 2)
def _(R):
    w = R.choice(["sq", "inv", "invsq", "sqrt", "cube"]); k = R.choice([2, 3, 4, F(1, 2), 5]); x1 = R.choice([1, 2, 3, 4, 5, 6, 10]); y1 = R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 36, 40, 48])
    f = {"sq": lambda z: z * z, "inv": lambda z: 1 / F(z), "invsq": lambda z: 1 / F(z) ** 2, "sqrt": None, "cube": lambda z: F(z) ** 3}[w]; nm = {"sq": "proportional to the square of $x$", "inv": "inversely proportional to $x$", "invsq": "inversely proportional to the square of $x$", "sqrt": "proportional to the square root of $x$", "cube": "proportional to the cube of $x$"}[w]
    if w == "sqrt":
        if k not in (2, 3, 4, 5): return None
        x2, y2 = x1 * k * k, F(y1 * k); tot = f"$x$ is multiplied by ${k * k}$, so $y$ is multiplied by $\\sqrt{{{k * k}}} = {k}$."; W = [y1 * k * k, F(y1, k), y1 * k * 2]
    else:
        x2 = x1 * k; y2 = y1 * F(f(k)); tot = f"$x$ is multiplied by ${fr(F(k))}$, so $y$ is multiplied by ${fr(F(f(k)))}$."; W = [F(y1 * k), F(y1) / k, y1 / F(f(k))]
    if F(x2).denominator != 1 or F(y2).denominator > 4 or not ok(y2): return None
    return five(f"$y$ is {nm}. When $x = {x1}$, $y = {y1}$. What is $y$ when $x = {n_(x2)}$?", y2, W, tot)
@tpl("es_bounds", 3)
def _(R):
    a, b = R.randint(3, 12), R.randint(3, 12); w = R.choice([0, 1, 2])
    if a == b: return None
    hi, lo = (a + F(1, 2)) * (b + F(1, 2)), (a - F(1, 2)) * (b - F(1, 2))
    if w == 0: return five(f"The sides of a rectangle are {max(a, b)} cm and {min(a, b)} cm, each correct to the nearest centimetre. What is the upper bound of its area?", hi, [a * b, lo, (a + 1) * (b + 1), a * b + F(1, 4)], rf"${n_(max(a, b) + F(1, 2))} \cdot {n_(min(a, b) + F(1, 2))} = {n_(hi)}$.", " cm²")
    if w == 1: return five(f"The sides of a rectangle are {max(a, b)} cm and {min(a, b)} cm, each correct to the nearest centimetre. What is the lower bound of its area?", lo, [a * b, hi, (a - 1) * (b - 1), a * b - F(1, 4)], rf"${n_(max(a, b) - F(1, 2))} \cdot {n_(min(a, b) - F(1, 2))} = {n_(lo)}$.", " cm²")
    d, t = 10 * R.randint(9, 40), R.choice([10, 20, 30, 40, 50]); v = F(d + 5, t - 5)
    return five(f"A cyclist covers {d} m, correct to the nearest 10 m, in {t} s, correct to the nearest 10 s. What is the upper bound of the average speed?", v, [F(d, t), F(d + 5, t + 5), F(d - 5, t - 5), F(d + 10, t - 10) if t > 10 else None], rf"The greatest distance is divided by the smallest time: $\frac{{{d + 5}}}{{{t - 5}}} = {n_(v)}$ m/s.", " m/s") if ok(v) else None
@tpl("es_hcf", 1)
def _(R):
    w = R.choice([0, 1]); g = R.choice([4, 6, 8, 9, 10, 12, 14, 15, 18]); p, q = R.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (5, 6), (3, 7), (2, 7), (5, 7)]); a, b = g * p, g * q; l_ = g * p * q
    if w: return five(f"Two lights flash together. The first flashes every {a} s, and the second every {b} s. After how many seconds will they next flash together?", l_, [a * b, g, a + b, l_ * 2], rf"The lowest common multiple of {a} and {b} is {l_}.", " s")
    return five(f"What is the highest common factor of {a} and {b} multiplied by their lowest common multiple?", a * b, [l_, g * (a + b), l_ * l_ // g, a * b // 2], rf"It is always the product of the numbers: ${g} \cdot {l_} = {a * b}$.")
@tpl("es_chg", 2)
def _(R):
    p, q = R.choice([10, 20, 25, 30, 40, 50, 60]), R.choice([10, 20, 25, 30, 40, 50]); up1, up2 = R.choice([(1, -1), (-1, 1), (1, 1), (-1, -1)]); k = (1 + F(up1 * p, 100)) * (1 + F(up2 * q, 100)); d = (k - 1) * 100
    if d == 0 or not ok(d): return None
    t = lambda x: f"{n_(abs(x))}% {'increase' if x > 0 else 'decrease'}"
    vals = [x for x in dict.fromkeys((F(up1 * p + up2 * q), -d, d + 5, d - 5, d * 2, F(up1 * p * up2 * q, 100), F(up1 * p - up2 * q))) if x not in (0, d) and x > -100]
    return mc(f"The length of a rectangle is {'increased' if up1 > 0 else 'decreased'} by {p}%, and its width is {'increased' if up2 > 0 else 'decreased'} by {q}%. What is the change in its area?", t(d), [t(x) for x in vals], rf"${n_(1 + F(up1 * p, 100))} \cdot {n_(1 + F(up2 * q, 100))} = {n_(k)}$.")
@tpl("es_simsol", 3)
def _(R):
    a, b = R.choice([(1, 2), (2, 3), (1, 3), (3, 4), (2, 5), (3, 5), (4, 5)]); k = R.choice([1, 2, 3, 4, 5]); w = R.choice([0, 1, 2]); S1, S2, V1, V2 = a * a * k, b * b * k, a ** 3 * k, b ** 3 * k
    if w == 0: return five(f"Two solids are mathematically similar. Their surface areas are {S1} cm² and {S2} cm². The volume of the smaller one is {V1} cm³. What is the volume of the larger one?", V2, [F(V1 * b, a), F(V1 * b * b, a * a), V1 + S2 - S1, V2 * 2], rf"The ratio of the lengths is $\sqrt{{\frac{{{S2}}}{{{S1}}}}} = {fr(F(b, a))}$, so the volume is ${V1} \cdot {fr(F(b ** 3, a ** 3))} = {V2}$ cm³.", " cm³")
    if w == 1: return five(f"Two solids are mathematically similar. Their volumes are {V1} cm³ and {V2} cm³. The surface area of the larger one is {S2} cm². What is the surface area of the smaller one?", S1, [F(S2 * a, b), F(S2 * a ** 3, b ** 3), F(S2, 2)], rf"The ratio of the lengths is $\sqrt[3]{{\frac{{{V1}}}{{{V2}}}}} = {fr(F(a, b))}$, so the area is ${S2} \cdot {fr(F(a * a, b * b))} = {S1}$ cm².", " cm²")
    h = R.choice([2, 3, 4, 5]); 
    return mc(f"A cone is cut by a plane parallel to its base. The height of the small cone on top is {a * h} cm, and the height of the whole cone is {b * h} cm. What fraction of the volume of the whole cone is the lower part?", f"${fr(1 - F(a ** 3, b ** 3))}$", [f"${fr(x)}$" for x in dict.fromkeys((F(a ** 3, b ** 3), 1 - F(a, b), 1 - F(a * a, b * b), F(a, b), F(a * a, b * b))) if x != 1 - F(a ** 3, b ** 3)], rf"The small cone is $\left({fr(F(a, b))}\right)^3 = {fr(F(a ** 3, b ** 3))}$ of the whole one.")
@tpl("es_bag", 2)
def _(R):
    r, b = R.randint(2, 8), R.randint(2, 8); n = r + b; w = R.choice([0, 1, 2]); two = F(r * (r - 1) + b * (b - 1), n * (n - 1)); st = f"A bag contains {r} red and {b} blue balls. Two balls are taken out at random, one after the other, without putting the first one back. "
    if w == 0: v = two; q = "What is the probability that they have the same color?"; why = rf"$\frac{{{r}}}{{{n}}} \cdot \frac{{{r - 1}}}{{{n - 1}}} + \frac{{{b}}}{{{n}}} \cdot \frac{{{b - 1}}}{{{n - 1}}} = {fr(v)}$."
    elif w == 1: v = 1 - two; q = "What is the probability that they have different colors?"; why = rf"$2 \cdot \frac{{{r}}}{{{n}}} \cdot \frac{{{b}}}{{{n - 1}}} = {fr(v)}$."
    else: v = 1 - F(b * (b - 1), n * (n - 1)); q = "What is the probability that at least one of them is red?"; why = rf"$1 - \frac{{{b}}}{{{n}}} \cdot \frac{{{b - 1}}}{{{n - 1}}} = {fr(v)}$."
    return mc(st + q, f"${fr(v)}$", [f"${fr(x)}$" for x in dict.fromkeys((F(r * r + b * b, n * n), 1 - v, F(r * b, n * (n - 1)), F(2 * r * b, n * n), F(r, n), F(r * (r - 1), n * (n - 1)), F(1, 2))) if x != v and 0 < x < 1], why)
@tpl("es_meanx", 2)
def _(R):
    n, m, k = R.choice([4, 5, 6, 8, 9, 10]), R.randint(6, 30), R.choice([1, 2, 3]); d = R.choice([-4, -3, -2, -1, 1, 2, 3, 4]); m2 = m + d; x = (m2 * (n + k) - m * n); each = F(x, k)
    if each.denominator != 1 or each <= 0: return None
    if k == 1: return five(f"The mean of {n} numbers is {m}. One more number is added, and the mean becomes {m2}. What is this number?", each, [m2, m2 + d, abs(each - m) if each != m else None, each + d], rf"The sums: ${n} \cdot {m} = {n * m}$ and ${n + 1} \cdot {m2} = {(n + 1) * m2}$. The difference is {n_(each)}.")
    return five(f"The mean of {n} numbers is {m}. {['', '', 'Two', 'Three'][k]} more numbers are added, and the mean of all {n + k} numbers is {m2}. What is the mean of the added numbers?", each, [m2, x, m2 + d, F(m + m2, 2)], rf"The sums: ${n} \cdot {m} = {n * m}$ and ${n + k} \cdot {m2} = {(n + k) * m2}$. The added numbers give {x}, and their mean is ${n_(each)}$.")
@tpl("es_venn", 2)
def _(R):
    a, b, c, o = R.randint(3, 20), R.randint(3, 20), R.randint(2, 15), R.randint(1, 12); T = a + b + c + o; w = R.choice([0, 1, 2]); st = f"In a group of {T} students {a + c} study physics, {b + c} study chemistry, and {o} {'studies' if o == 1 else 'study'} neither. "
    if w == 0: return five(st + "How many study both subjects?", c, [a, b, a + b, c + o], rf"At least one subject: ${T} - {o} = {T - o}$. Both: ${a + c} + {b + c} - {T - o} = {c}$.")
    v = F(c, b + c) if w == 1 else F(a + b, T); q = "A student who studies chemistry is chosen at random. What is the probability that this student also studies physics?" if w == 1 else "A student is chosen at random. What is the probability that the student studies exactly one of the two subjects?"
    why = rf"Both subjects: ${a + c} + {b + c} - {T - o} = {c}$. " + (rf"$\frac{{{c}}}{{{b + c}}}{'' if v.denominator == b + c else ' = ' + fr(v)}$." if w == 1 else rf"Exactly one: ${a} + {b} = {a + b}$, and $\frac{{{a + b}}}{{{T}}}{'' if v.denominator == T else ' = ' + fr(v)}$.")
    return mc(st + q, f"${fr(v)}$", [f"${fr(x)}$" for x in dict.fromkeys((F(c, T), F(c, a + c), F(a + b + c, T), F(a, T), F(b, T), F(b + c, T))) if x != v and x < 1], why)
# ================= Chemistry =================
cards("es_ch_atom", 1, """
Going down Group 1, what happens to the reactivity of the metals, and why? | It grows, because the outer electron is farther from the nucleus | It falls, because the atoms are larger ;; It grows, because there are more outer electrons ;; It falls, because the charge of the nucleus grows ;; It stays the same | The outer electron is lost more easily.
Going down Group 17 (the halogens), what happens to the reactivity? | It falls, because it is harder to gain an electron | It grows, because the atoms are larger ;; It grows, because there are more outer electrons ;; It falls, because there are fewer protons ;; It stays the same | The new electron is farther from the nucleus and is attracted less.
Why are noble gases unreactive? | Their outer shells are full | They have no electrons ;; They have no neutrons ;; They are gases ;; Their atoms are the largest in the period | They have no need to gain, lose, or share electrons.
Which substance conducts electricity when molten but not when solid? | Sodium chloride | Copper ;; Graphite ;; Diamond ;; Iodine | In the melt its ions are free to move.
Why is graphite soft and a good conductor? | Its layers slide, and it has free electrons between them | It has free ions ;; Its molecules are small ;; Each atom has four strong bonds ;; It contains metal atoms | Each carbon atom forms three bonds, and the fourth electron is free.
Why does diamond have a very high melting point? | Many strong covalent bonds must be broken | Strong forces act between its molecules ;; It contains ions ;; It has free electrons ;; Its atoms are heavy | It is a giant covalent structure.
Why does carbon dioxide boil at a low temperature? | The forces between its molecules are weak | The bonds inside its molecules are weak ;; It is made of ions ;; Its molecules are very heavy ;; It has free electrons | Boiling separates molecules and does not break covalent bonds.
What are isotopes? | Atoms of one element with different numbers of neutrons | Atoms of one element with different numbers of protons ;; Ions of one element with different charges ;; Atoms with the same number of neutrons ;; Molecules with the same formula | Their chemical properties are almost the same.
An element X is in Group 2, and an element Y is in Group 17. What is the formula of their compound? | $\\mathrm{XY_2}$ | $\\mathrm{X_2Y}$ ;; $\\mathrm{XY}$ ;; $\\mathrm{X_2Y_7}$ ;; $\\mathrm{XY_7}$ | $\\mathrm{X^{2+}}$ needs two ions $\\mathrm{Y^-}$.
An element X is in Group 13, and an element Y is in Group 16. What is the formula of their compound? | $\\mathrm{X_2Y_3}$ | $\\mathrm{X_3Y_2}$ ;; $\\mathrm{XY}$ ;; $\\mathrm{XY_2}$ ;; $\\mathrm{XY_3}$ | Two ions $\\mathrm{X^{3+}}$ balance three ions $\\mathrm{Y^{2-}}$.
Which property is typical of transition metals? | They form colored compounds and several kinds of ions | They float on water ;; They melt below 100 °C ;; They form only ions with a charge of $1+$ ;; They do not conduct electricity | For example, $\\mathrm{Fe^{2+}}$ is pale green and $\\mathrm{Fe^{3+}}$ is brown or orange.
Why are metals malleable? | Their layers of atoms can slide, and the free electrons still hold them together | Their atoms are soft ;; Their bonds are weak ;; They are made of molecules ;; They contain water | Metallic bonding acts in all directions.
""")
cards("es_ch_acid", 1, """
Which method separates two liquids that mix and boil at different temperatures? | Fractional distillation | Filtration ;; A separating funnel ;; Crystallization ;; Evaporation to dryness | The liquid with the lower boiling point turns to vapor first.
How can sand be separated from salt water? | By filtration | By distillation ;; By chromatography ;; With a magnet ;; With a separating funnel | Sand does not dissolve and stays on the filter.
In paper chromatography a spot moves 6 cm and the solvent moves 8 cm. What is the $R_f$ value? | $0.75$ | $1.33$ ;; $0.48$ ;; $2$ ;; $14$ | $R_f = \\frac68 = 0.75$.
Which salt solution is made from copper(II) oxide and sulfuric acid? | Copper(II) sulfate | Copper(II) sulfide ;; Copper(II) chloride ;; Copper(II) sulfite ;; Copper(II) nitrate | $\\mathrm{CuO + H_2SO_4 \\rightarrow CuSO_4 + H_2O}$.
A metal carbonate reacts with an acid. What forms? | A salt, water, and carbon dioxide | A salt and hydrogen ;; A salt and water only ;; A salt and oxygen ;; A base and carbon dioxide | The gas turns limewater milky.
What is the ionic equation for any neutralization of a strong acid by a strong alkali? | $\\mathrm{H^+ + OH^- \\rightarrow H_2O}$ | $\\mathrm{H_2 + O_2 \\rightarrow H_2O}$ ;; $\\mathrm{Na^+ + Cl^- \\rightarrow NaCl}$ ;; $\\mathrm{2H^+ + O^{2-} \\rightarrow H_2O}$ ;; $\\mathrm{H^+ + Cl^- \\rightarrow HCl}$ | The other ions stay in the solution.
A solution of pH 3 is diluted until its pH is 5. How does the concentration of hydrogen ions change? | It becomes 100 times smaller | It becomes 2 times smaller ;; It becomes 20 times smaller ;; It becomes 100 times greater ;; It becomes 10 times smaller | Each unit of pH means a factor of 10.
Which gas relights a glowing splint? | Oxygen | Hydrogen ;; Carbon dioxide ;; Chlorine ;; Nitrogen | Substances burn better in oxygen.
Which gas bleaches damp litmus paper? | Chlorine | Ammonia ;; Carbon dioxide ;; Hydrogen ;; Oxygen | With water chlorine forms a substance that bleaches.
Which gas turns damp red litmus paper blue? | Ammonia | Chlorine ;; Sulfur dioxide ;; Carbon dioxide ;; Hydrogen chloride | It is the only common alkaline gas.
What color is the precipitate of silver bromide? | Cream | White ;; Bright yellow ;; Blue ;; Brown | Silver chloride is white, and silver iodide is yellow.
Which ion gives a blue precipitate with sodium hydroxide solution? | $\\mathrm{Cu^{2+}}$ | $\\mathrm{Fe^{2+}}$ ;; $\\mathrm{Fe^{3+}}$ ;; $\\mathrm{Ca^{2+}}$ ;; $\\mathrm{Al^{3+}}$ | It is copper(II) hydroxide. The ion $\\mathrm{Fe^{3+}}$ gives a brown precipitate.
Which ion is found with barium chloride and hydrochloric acid? | $\\mathrm{SO_4^{2-}}$ | $\\mathrm{Cl^-}$ ;; $\\mathrm{NO_3^-}$ ;; $\\mathrm{CO_3^{2-}}$ ;; $\\mathrm{I^-}$ | White barium sulfate does not dissolve in the acid.
In the electrolysis of concentrated sodium chloride solution, what forms at the anode and at the cathode? | Chlorine at the anode, hydrogen at the cathode | Hydrogen at the anode, chlorine at the cathode ;; Chlorine at the anode, sodium at the cathode ;; Oxygen at the anode, sodium at the cathode ;; Sodium at the anode, chlorine at the cathode | Sodium is more reactive than hydrogen, so it stays in the solution.
What happens at the cathode in any electrolysis? | Positive ions gain electrons | Positive ions lose electrons ;; Negative ions gain electrons ;; Negative ions lose electrons ;; Neutral molecules lose protons | Reduction takes place at the cathode.
""")
cards("es_ch_rate", 2, """
Why does a powder react faster than lumps of the same mass? | Its surface area is larger | Its particles are hotter ;; Its concentration is higher ;; Its activation energy is lower ;; There are more moles of it | More particles are open to collisions.
How does a catalyst make a reaction faster? | It gives a path with a lower activation energy | It heats the mixture ;; It raises the concentration ;; It makes more product in the end ;; It makes the particles move faster | The energy change of the reaction stays the same.
A reaction reaches equilibrium. What is true? | The forward and backward reactions have equal rates | Both reactions have stopped ;; The amounts of reactants and products are equal ;; Only the forward reaction goes on ;; The temperature falls to zero | The concentrations stay constant.
The forward reaction is exothermic. What happens to the yield of the product when the temperature rises? | It falls | It grows ;; It stays the same ;; It becomes 100% ;; It first falls and then grows | The equilibrium moves in the endothermic direction.
In $\\mathrm{N_2 + 3H_2 \\rightleftarrows 2NH_3}$ all substances are gases. What does a higher pressure do? | It raises the yield of ammonia | It lowers the yield of ammonia ;; It does not change the yield ;; It stops the reaction ;; It breaks the catalyst | There are fewer molecules of gas on the right: 2 instead of 4.
In which process is energy given out? | Making bonds | Breaking bonds ;; Melting ice ;; Boiling water ;; Splitting water into hydrogen and oxygen | Breaking a bond always needs energy.
An energy profile shows the products higher than the reactants. What kind of reaction is it? | Endothermic | Exothermic ;; Neutral ;; A reaction without activation energy ;; A reaction that cannot happen | The products have more energy, so energy was taken in.
50 cm³ of acid reacts with an excess of marble. The acid is replaced by 50 cm³ of an acid with double the concentration. The marble is still in excess. What happens to the final volume of gas? | It doubles | It stays the same ;; It halves ;; It becomes 4 times greater ;; It becomes zero | There are twice as many moles of the acid.
The temperature of a reaction mixture is raised. Which statement is true? | Particles collide more often and with more energy | The activation energy falls ;; The energy change of the reaction doubles ;; The particles become larger ;; The concentration grows | More collisions now have enough energy.
Which change does **not** make the reaction of magnesium with an excess of hydrochloric acid faster? | A larger flask with the same mixture | A higher temperature ;; A more concentrated acid ;; Magnesium powder instead of ribbon ;; Stirring | The size of the flask does not change the contact of the substances.
""")
cards("es_ch_org", 1, """
What is the general formula of the alkanes? | $\\mathrm{C_nH_{2n+2}}$ | $\\mathrm{C_nH_{2n}}$ ;; $\\mathrm{C_nH_{2n-2}}$ ;; $\\mathrm{C_nH_{2n+1}OH}$ ;; $\\mathrm{C_nH_n}$ | All the bonds in them are single.
What is the general formula of the alkenes with one double bond? | $\\mathrm{C_nH_{2n}}$ | $\\mathrm{C_nH_{2n+2}}$ ;; $\\mathrm{C_nH_{2n-2}}$ ;; $\\mathrm{C_nH_{2n+1}OH}$ ;; $\\mathrm{C_nH_n}$ | The double bond takes away two hydrogen atoms.
How can ethene be told from ethane? | Ethene takes the color out of bromine water | Ethene relights a glowing splint ;; Ethane takes the color out of bromine water ;; Ethene turns limewater milky ;; Ethane turns damp litmus blue | Bromine adds to the double bond.
What is cracking? | Breaking long alkanes into shorter molecules | Joining small molecules into a long chain ;; Burning a fuel in air ;; Separating crude oil by boiling points ;; Turning an alkene into an alcohol | It gives more petrol and alkenes for plastics.
How does the length of an alkane chain affect its boiling point? | The longer the chain, the higher the boiling point | The longer the chain, the lower the boiling point ;; There is no link ;; All alkanes boil at 100 °C ;; Only the number of double bonds matters | Forces between long molecules are stronger.
What does the incomplete combustion of a hydrocarbon give that is poisonous? | Carbon monoxide | Carbon dioxide ;; Water ;; Hydrogen ;; Nitrogen | It binds to hemoglobin instead of oxygen.
Which polymer is made from ethene? | Poly(ethene) | Nylon ;; Protein ;; Starch ;; Polyester | The double bonds open, and the molecules join into a long chain.
What forms when ethanol is oxidized by air for a long time? | Ethanoic acid | Ethene ;; Ethane ;; Methanol ;; Methane | So wine slowly turns into vinegar.
How is ethanol made from sugar? | By fermentation with yeast at about 30 °C without air | By cracking ;; By burning sugar ;; By electrolysis ;; With bromine water | Yeast also gives carbon dioxide.
Which metal is extracted from its oxide by electrolysis and not by heating with carbon? | Aluminium | Iron ;; Zinc ;; Lead ;; Copper | It is more reactive than carbon.
Which metal is found in nature as an element? | Gold | Sodium ;; Aluminium ;; Calcium ;; Zinc | It is very unreactive.
Why is zinc used to protect iron from rust even when the coating is scratched? | Zinc is more reactive and is oxidized first | Zinc is less reactive than iron ;; Zinc does not react with anything ;; Zinc takes the water away ;; Zinc makes iron an insulator | This is called sacrificial protection.
Why are alloys usually harder than pure metals? | Atoms of different sizes stop the layers from sliding | Alloys have no free electrons ;; Alloys are made of molecules ;; Alloys contain no metals ;; Atoms in alloys do not vibrate | For example, steel is harder than pure iron.
Which gas makes up about one fifth of dry air? | Oxygen | Nitrogen ;; Carbon dioxide ;; Argon ;; Hydrogen | Nitrogen makes up about 78%.
""")
@tpl("es_ch_gas", 2)
def _(R):
    n, al = R.randint(2, 8), R.random() < .6; h = 2 * n + 2 if al else 2 * n; o = F(4 * n + h, 4); V = R.choice([10, 20, 30, 40, 50, 100]); w = R.choice([0, 1, 2]); nm = {2: "eth", 3: "prop", 4: "but", 5: "pent", 6: "hex", 7: "hept", 8: "oct"}[n] + ("ane" if al else "ene"); fm = rf"\mathrm{{C_{n}H_{{{h}}}}}"
    if n > 4: return None
    st = f"{V} cm³ of {nm}, ${fm}$, burns completely. All volumes are measured at the same temperature and pressure. "
    eq = rf"${fm} + {fr(o)}\,\mathrm{{O_2}} \rightarrow {n}\,\mathrm{{CO_2}} + {h // 2}\,\mathrm{{H_2O}}$. "
    if w == 0: return five(st + "What volume of oxygen is needed?", o * V, [n * V, F(h, 2) * V, 2 * o * V, V], eq + rf"${V} \cdot {fr(o)} = {n_(o * V)}$ cm³.", " cm³")
    if w == 1: return five(st + "What volume of carbon dioxide forms?", n * V, [o * V, F(h, 2) * V, V, 2 * n * V], eq + rf"${V} \cdot {n} = {n * V}$ cm³.", " cm³")
    if o * V >= 20 * V or 5 * o * V > 99999: return None
    return five(st + "Air contains 20% oxygen by volume. What volume of air is needed?", 5 * o * V, [o * V, o * V * F(6, 5), 5 * n * V, 4 * o * V], eq + rf"Oxygen: {n_(o * V)} cm³. Air: ${n_(o * V)} : 0.2 = {n_(5 * o * V)}$ cm³.", " cm³")
# ================= Biology =================
cards("es_bio_cell", 1, """
Which cell parts do a plant cell and a bacterium have in common? | A cell wall, a cell membrane, and ribosomes | A nucleus and mitochondria ;; Chloroplasts and a large vacuole ;; A nucleus and a cell wall ;; Mitochondria and plasmids | Bacteria have no nucleus and no mitochondria.
Where is the DNA of a bacterium? | In a single loop in the cytoplasm, and in plasmids | In the nucleus ;; In the mitochondria ;; In the cell wall ;; In the ribosomes | Bacteria have no nucleus.
Root hair cells take in minerals when the soil has less of them than the cell. What is this process? | Active transport | Diffusion ;; Osmosis ;; Transpiration ;; Photosynthesis | Moving against the concentration gradient needs energy.
Red blood cells are put into pure water. What happens? | Water enters by osmosis, and they burst | Water leaves, and they shrink ;; Nothing ;; Salt enters by osmosis ;; They divide | They have no cell wall to stop the swelling.
A plant cell is put into a strong salt solution. What happens? | The membrane comes away from the cell wall | The cell bursts ;; The cell wall dissolves ;; The cell swells ;; The cell divides | Water leaves the vacuole and the cytoplasm.
Which feature does **not** make diffusion into a cell faster? | A thicker membrane | A larger surface area ;; A higher temperature ;; A steeper concentration gradient ;; A shorter distance | The longer the path, the slower diffusion is.
Why do most enzymes stop working at a very high temperature? | The shape of the active site changes | The enzyme is used up ;; The substrate disappears ;; The enzyme turns into a sugar ;; The molecules stop moving | The enzyme is denatured.
An enzyme works best at pH 2. Where in the human body does it work? | In the stomach | In the mouth ;; In the blood ;; In the small intestine ;; In the lungs | Gastric juice contains hydrochloric acid.
What breaks starch down, and into what? | Amylase, into sugars | Protease, into amino acids ;; Lipase, into fatty acids ;; Amylase, into amino acids ;; Lipase, into sugars | Amylase is in saliva and in the small intestine.
What does lipase break down, and into what? | Fats, into fatty acids and glycerol | Proteins, into amino acids ;; Starch, into sugars ;; Fats, into amino acids ;; Cellulose, into glycerol | Bile helps it by breaking fat into small drops.
What is the difference between aerobic and anaerobic respiration in muscles? | Aerobic respiration uses oxygen and gives much more energy | Anaerobic respiration uses oxygen ;; Aerobic respiration makes lactic acid ;; Anaerobic respiration gives more energy ;; Only aerobic respiration uses glucose | Without oxygen glucose turns into lactic acid.
What are the products of anaerobic respiration in yeast? | Ethanol and carbon dioxide | Lactic acid only ;; Water and carbon dioxide ;; Oxygen and glucose ;; Ethanol and oxygen | Bread rises because of the gas.
""")
cards("es_bio_gene", 2, """
How do stem cells differ from most other cells? | They can divide and turn into different kinds of cells | They have no DNA ;; They have half the chromosomes ;; They cannot divide ;; They are found only in plants | In adults they are found, for example, in the bone marrow.
A bacterium receives a human gene for insulin. Which enzymes cut the DNA and join the gene to the plasmid? | Restriction enzymes cut, ligase joins | Ligase cuts, amylase joins ;; Protease cuts, lipase joins ;; Lipase cuts, ligase joins ;; Restriction enzymes both cut and digest proteins | Both pieces are cut with the same restriction enzyme, so their sticky ends match.
How do bacteria become resistant to an antibiotic? | Resistant mutants survive treatment and multiply | Each bacterium gets used to the drug ;; People become resistant ;; The antibiotic turns into food for all bacteria ;; Viruses protect the bacteria | This is natural selection.
Which variation is caused by the environment only? | A scar | A blood group ;; Eye color ;; Sex ;; The shape of the ear lobe | Scars are not inherited.
Two brown-eyed parents have a blue-eyed child. The brown allele is dominant. What are the genotypes of the parents? | Both are heterozygous | Both are homozygous dominant ;; Both are homozygous recessive ;; One is homozygous dominant ;; One is homozygous recessive | The child got a recessive allele from each of them.
Who decides the sex of a human child by chromosomes, and how? | The father, by a sperm with X or Y | The mother, by an egg with X or Y ;; The father, by a sperm with XX ;; Both, by eggs and sperm with Y ;; The temperature of the body | All egg cells carry an X chromosome.
How do sexual and asexual reproduction differ? | In asexual reproduction the offspring are genetically identical to the parent | In asexual reproduction there are two parents ;; Sexual reproduction makes clones ;; Asexual reproduction needs gametes ;; Sexual reproduction happens only in animals | There is no fusion of gametes in asexual reproduction.
What is the sequence of events from a gene to a protein? | DNA, mRNA, chain of amino acids | Protein, mRNA, DNA ;; mRNA, DNA, chain of amino acids ;; DNA, amino acids, mRNA ;; DNA, lipid, protein | Transcription comes first, translation comes second.
A mutation changes one base in a gene, but the protein stays the same. Why can this happen? | Several triplets can code for the same amino acid | Proteins do not depend on DNA ;; The ribosome corrects every mistake ;; Bases are not in genes ;; One triplet codes for several amino acids | The genetic code has 64 triplets for 20 amino acids.
How does a clone of a sheep get its genes? | From the nucleus of a body cell of the copied animal | From the egg cell that lost its nucleus ;; From the surrogate mother ;; From two parents equally ;; From a sperm cell | The nucleus is put into an egg cell without a nucleus.
In which process does a cell with 2n chromosomes give four cells with n? | Meiosis | Mitosis ;; Binary fission ;; Fertilization ;; Replication | Gametes form this way.
What does selective breeding do to the variety of alleles? | It reduces it | It increases it a lot ;; It does not change it ;; It makes all alleles dominant ;; It doubles the number of genes | So a new disease can be dangerous for the whole breed.
""")
part("es_d_cell", "bc_deck", 1); part("es_d_met", "bm_deck", 2); part("es_d_div", "bd_deck", 2); part("es_d_plant", "bp_deck", 1); part("es_d_man", "bh_deck", 1); part("es_d_sph", "bo_deck", 1, no=("Who ", "When ", "Red Book", "lists of rare", "Timiryazev", "How do living"))

# ================= Mathematics 1, several steps =================
@tpl("es_fraceq", 3)
def _(R):
    x, d = R.randint(2, 12), R.choice([1, 2, 3, 4, 5, 6]); p = x * (x + d); ks = [k for k in (1, 2, 3, 4) if p % k == 0]; k = R.choice(ks); a = F(p * k, d)
    if a.denominator != 1 or a > 200 or a < 2: return None
    return five(rf"What is the positive solution of $\frac{{{a}}}{{x}} - \frac{{{a}}}{{x + {d}}} = {k}$?", x, [x + d, d, x + 1, x + 2, x - 1], rf"Multiply by $x(x + {d})$: ${a}(x + {d}) - {a}x = {k if k > 1 else ''}x(x + {d})$, so $x^2 + {d if d > 1 else ''}x - {p} = 0$ and $(x - {x})(x + {x + d}) = 0$.")
@tpl("es_rectdiag", 3)
def _(R):
    a, b = R.randint(2, 15), R.randint(2, 15); w = R.choice([0, 1])
    if a <= b: return None
    st = f"A rectangle has a perimeter of {2 * (a + b)} cm and an area of {a * b} cm². "
    if w: return five(st + "How much longer is its length than its width?", a - b, [a, b if b != a - b else a + b, a - b + 1, a - b + 2, a - b - 1], rf"$l + w = {a + b}$ and $lw = {a * b}$. $(l - w)^2 = {a + b}^2 - 4 \cdot {a * b} = {(a - b) ** 2}$.", " cm")
    s = lambda n: f"${sq(n)}$ cm"
    return mc(st + "How long is its diagonal?", s(a * a + b * b), [s(n) for n in ((a + b) ** 2, (a + b) ** 2 - a * b, 2 * a * b, abs(a * a - b * b), (a + b) ** 2 + 2 * a * b) if n > 0], rf"$l + w = {a + b}$, so $l^2 + w^2 = {a + b}^2 - 2 \cdot {a * b} = {a * a + b * b}$.")
@tpl("es_sector", 2)
def _(R):
    r, t = R.choice([3, 4, 5, 6, 8, 9, 10, 12, 15, 18]), R.choice([30, 40, 45, 60, 72, 90, 120, 135, 150, 240]); w = R.choice([0, 1, 2]); arc, ar = F(2 * r * t, 360), F(r * r * t, 360)
    pi = lambda q: (rf"{fr(q)}" if q != 1 else "") + r"\pi"
    if arc.denominator > 2 or ar.denominator > 2: return None
    if w == 0: return mc(f"A sector of a circle has a radius of {r} cm and an angle of {t}°. What is its perimeter?", f"${2 * r} + {pi(arc)}$ cm", [f"${pi(arc)}$ cm", f"${r} + {pi(arc)}$ cm", f"${2 * r} + {pi(ar)}$ cm", f"${2 * r} + {pi(arc / 2)}$ cm", f"${2 * r} + {pi(arc * 2)}$ cm"], rf"The arc is $\frac{{{t}}}{{360}} \cdot 2\pi \cdot {r} = {pi(arc)}$ cm, and there are two radii.")
    if w == 1: return five(f"The area of a sector with a radius of {r} cm is ${pi(ar)}$ cm². What is the angle of the sector, in degrees?", t, [F(t, 2), 2 * t if t < 180 else 360 - t, 360 - t, t + 15], rf"$\frac{{\theta}}{{360}} \cdot \pi \cdot {r}^2 = {pi(ar)}$.")
    b = F(r * t, 360)
    return five(f"A sector with a radius of {r} cm and an angle of {t}° is bent into a cone without overlap. What is the radius of the base of the cone?", b, [r, 2 * b, b / 2, r - b], rf"The arc of the sector becomes the circumference of the base: $2\pi b = \frac{{{t}}}{{360}} \cdot 2\pi \cdot {r}$.", " cm") if ok(b) else None
@tpl("es_chainratio", 2)
def _(R):
    a, b, c, d = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9), R.randint(2, 9)
    if a == b or c == d or b == c or math.gcd(a, b) > 1 or math.gcd(c, d) > 1: return None
    x, y = a * c, b * d; g = math.gcd(x, y); S = lambda p, q: f"${p // math.gcd(p, q)} : {q // math.gcd(p, q)}$"; w = R.choice([0, 1])
    if x == y: return None
    l_ = b * c // math.gcd(b, c); A, B, C = a * l_ // b, l_, d * l_ // c; n = R.choice([1, 2, 3, 4, 5, 10]); T = (A + B + C) * n
    if w and T < 400: return five(f"Ann, Ben, and Cara share ${T}. The ratio of Ann's share to Ben's is {a} : {b}, and the ratio of Ben's share to Cara's is {c} : {d}. How much does Cara get?".replace("$", "£"), C * n, [A * n, B * n, C * n * 2 if C * 2 < A + B + C else C * n // 2, F(T, 3)], rf"The shares are in the ratio ${A} : {B} : {C}$, so one part is £{n}.", " pounds")
    return mc(f"The ratio $p : q$ is ${a} : {b}$, and the ratio $q : r$ is ${c} : {d}$. What is the ratio $p : r$?", S(x, y), [S(a, d), S(a * d, b * c), S(y, x), S(a + c, b + d), S(a * b, c * d), S(d, a)], rf"$\frac pr = \frac pq \cdot \frac qr = \frac{{{a}}}{{{b}}} \cdot \frac{{{c}}}{{{d}}} = {fr(F(x, y))}$.")
@tpl("es_twospeed", 2)
def _(R):
    u, v = R.choice([20, 30, 40, 50, 60, 80, 90, 100, 120]), R.choice([20, 30, 40, 50, 60, 80, 90, 100, 120]); w = R.choice([0, 1])
    if u == v: return None
    if w: t1, t2 = R.choice([1, 2, 3]), R.choice([1, 2, 3, 4]); m = F(u * t1 + v * t2, t1 + t2); return five(f"A driver travels for {t1} {'hour' if t1 == 1 else 'hours'} at {u} km/h and then for {t2} {'hour' if t2 == 1 else 'hours'} at {v} km/h. What is the average speed for the whole journey?", m, [F(u + v, 2), F(2 * u * v, u + v), F(u * t2 + v * t1, t1 + t2), max(u, v)], rf"The distance is ${u} \cdot {t1} + {v} \cdot {t2} = {u * t1 + v * t2}$ km, and the time is {t1 + t2} h.", " km/h") if ok(m) and t1 != t2 else None
    m = F(2 * u * v, u + v)
    return five(f"A bus goes from one town to another at {u} km/h and comes back along the same road at {v} km/h. What is its average speed for the whole trip?", m, [F(u + v, 2), F(u * v, u + v), F(u + v, 2) + 5, max(u, v)], rf"For a road of length $d$ the time is $\frac{{d}}{{{u}}} + \frac{{d}}{{{v}}}$. The average speed is $\frac{{2 \cdot {u} \cdot {v}}}{{{u} + {v}}} = {n_(m)}$ km/h.", " km/h") if ok(m) else None
@tpl("es_subject", 3)
def _(R):
    a, b, c, d = R.randint(1, 7), R.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]), R.randint(1, 5), R.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    if a * d == b * c or math.gcd(math.gcd(a, b), math.gcd(c, d)) > 1 or a == c: return None
    t = lambda p, q, v="x": f"{q} - {poly([-p, 0], v)}" if p < 0 < q else poly([p, q], v);
    # y(cx + d) = ax + b, x(cy - a) = b - dy
    num, den = t(-d, b, "y"), t(c, -a, "y"); f = lambda p, q: rf"$x = \frac{{{p}}}{{{q}}}$"
    return mc(rf"$y = \frac{{{t(a, b)}}}{{{t(c, d)}}}$. Which formula gives $x$ in terms of $y$?", f(num, den), [f(num, t(c, a, "y")), f(t(d, b, "y"), den), f(t(d, -b, "y"), t(c, a, "y")), f(t(c, d, "y"), t(a, b, "y")), f(t(-b, d, "y"), t(-a, c, "y"))], rf"$y({t(c, d)}) = {t(a, b)}$. Collect the terms with $x$: $x({den}) = {num}$.")
@tpl("es_quadseq", 2)
def _(R):
    a, b, c = R.choice([1, 2, 3]), R.randint(-4, 5), R.randint(-5, 6); u = [a * n * n + b * n + c for n in range(1, 5)]; w = R.choice([0, 1]); k = R.choice([10, 12, 15, 20])
    if b == 0 and w == 0 and c == 0: return None
    st = f"The first four terms of a quadratic sequence are {', '.join(f'${x}$' for x in u)}. "; why = rf"The second difference is {2 * a}, so the sequence begins with ${a if a > 1 else ''}n^2$. What is left is ${poly([b, c], 'n') if b else c}$. The $n$th term is ${poly([a, b, c], 'n')}$."
    if w: v = a * k * k + b * k + c; return five(st + f"What is the {k}th term?", v, [v - b - a, v + a + b, a * k * k + b * k, u[3] + (k - 4) * (u[3] - u[2]), v + a * k], why) if v > 0 else None
    P = lambda *q: f"${poly(list(q), 'n')}$"
    return mc(st + "What is the $n$th term?", P(a, b, c), [P(2 * a, b, c), P(a, c, b) if c != b and c else P(a, b + 1, c - 1), P(a, b - 1, c + 1), P(a, -b if b else 2, c), P(a, b, c + a)], why)
@tpl("es_cubediag", 2)
def _(R):
    a = R.randint(2, 12); w = R.choice([0, 1, 2]); S = 6 * a * a; s = lambda n: f"${sq(n)}$ cm"
    if w == 0: return mc(f"The surface area of a cube is {S} cm². What is the length of its longest diagonal, from corner to corner?", s(3 * a * a), [s(2 * a * a), s(a * a), s(6 * a * a), s(9 * a * a)], rf"Each face has an area of {a * a} cm², so the edge is {a} cm. The diagonal is $\sqrt{{{a}^2 + {a}^2 + {a}^2}} = {sq(3 * a * a)}$ cm.")
    if w == 1: return five(f"The surface area of a cube is {S} cm². What is its volume?", a ** 3, [a * a, S * a, 6 * a if 6 * a != a ** 3 else a + 6, a ** 3 * 2], rf"Each face has an area of {a * a} cm², so the edge is {a} cm.", " cm³")
    p, q, r = R.choice([(1, 2, 2), (2, 3, 6), (1, 4, 8), (4, 4, 7), (2, 6, 9), (6, 6, 7), (2, 4, 4), (2, 10, 11), (4, 6, 12), (3, 4, 12)]); d = math.isqrt(p * p + q * q + r * r)
    return five(f"A box measures {p} cm by {q} cm by {r} cm inside. What is the length of the longest straight rod that fits into it?", d, [p + q + r, r, q + r if q + r != d else d + 2, d + 1], rf"$\sqrt{{{p}^2 + {q}^2 + {r}^2}} = {d}$.", " cm")
@tpl("es_bagback", 3)
def _(R):
    r, b = R.randint(2, 7), R.randint(1, 9); n = r + b; P = F(r * (r - 1), n * (n - 1)); hits = [m for m in range(r, 60) if F(r * (r - 1), m * (m - 1)) == P]
    if len(hits) != 1: return None
    return five(f"A bag contains {r} red balls and some blue balls. Two balls are taken out at random without putting the first one back. The probability that both are red is ${fr(P)}$. How many blue balls were in the bag?", b, [n, b + 1, b + 2, b - 1, b + 3], rf"For $n$ balls in all $\frac{{{r} \cdot {r - 1}}}{{n(n - 1)}} = {fr(P)}$, so $n(n - 1) = {n * (n - 1)}$ and $n = {n}$. Blue: ${n} - {r} = {b}$.")
@tpl("es_ineqq", 3)
def _(R):
    p, q = R.randint(-7, 3), R.randint(1, 9)
    if q - p < 3 or p == 0 or p + q == 0: return None
    w = R.choice([0, 1]); st = f"${poly([1, -(p + q), p * q])} {'<' if w else r'\le'} 0$"; n = q - p - 1 if w else q - p + 1
    return five(f"How many integers satisfy the inequality {st}?", n, [n + 1, n - 1, n + 2, n - 2], rf"$(x {sg(-p)})(x {sg(-q)}) {'<' if w else r'\le'} 0$ for ${p} {'<' if w else r'\le'} x {'<' if w else r'\le'} {q}$.")
@tpl("es_mixpct", 2)
def _(R):
    p, q = R.choice([5, 10, 15, 20, 25, 30]), R.choice([35, 40, 45, 50, 60, 70, 80]); m, n = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4, 5, 6]); k = R.choice([10, 20, 50, 100]); v = F(p * m + q * n, m + n); w = R.choice([0, 1])
    if m == n or not ok(v): return None
    if w and v.denominator == 1: return five(f"A {p}% salt solution is mixed with {n * k} g of a {q}% salt solution. The result is a {v}% solution. What was the mass of the {p}% solution?", m * k, [n * k, (m + n) * k, F(n * k * p, q), F(n * k * q, p)], rf"$\frac{{{p}x + {q} \cdot {n * k}}}{{x + {n * k}}} = {v}$, so ${v - p}x = {q - v} \cdot {n * k}$.", " g")
    return five(f"{m * k} g of a {p}% salt solution is mixed with {n * k} g of a {q}% salt solution. What is the concentration of the mixture?", v, [F(p + q, 2), F(p * n + q * m, m + n), p + q if p + q <= 100 else None, q - p], rf"The salt: ${n_(F(p, 100))} \cdot {m * k} + {n_(F(q, 100))} \cdot {n * k} = {n_(F((p * m + q * n) * k, 100))}$ g in {(m + n) * k} g of solution.", "%")
@tpl("es_triarea", 2)
def _(R):
    a, b, t = R.randint(3, 16), R.randint(3, 16), R.choice([30, 45, 60, 120, 135, 150]); s2 = {30: 1, 150: 1, 45: 2, 135: 2, 60: 3, 120: 3}[t]; o = {1: 3, 2: 1, 3: 1}[s2]
    def v(x, n):
        q = F(x, 4)
        if n == 1: return f"${fr(q)}$ cm²"
        return f"${(str(q.numerator) if q.numerator != 1 else '')}\\sqrt{{{n}}}$ cm²" if q.denominator == 1 else rf"$\frac{{{q.numerator if q.numerator != 1 else ''}\sqrt{{{n}}}}}{{{q.denominator}}}$ cm²"
    return mc(f"Two sides of a triangle are {a} cm and {b} cm long, and the angle between them is {t}°. What is the area of the triangle?", v(a * b, s2), [v(2 * a * b, s2), v(a * b, o), v(2 * a * b, 1) if s2 != 1 else v(4 * a * b, 1), v(2 * a * b, o), v(a * b, 2 if s2 != 2 else 3)], rf"$S = \frac12 \cdot {a} \cdot {b} \cdot \sin {t}^\circ$, and $\sin {t}^\circ = {['', r'\frac12', r'\frac{\sqrt2}{2}', r'\frac{\sqrt3}{2}'][s2]}$.")
@tpl("es_inscribed", 3)
def _(R):
    r = R.randint(2, 12); w = R.choice([0, 1, 2, 3])
    if w == 0: return mc(f"A square is drawn inside a circle with a radius of {r} cm so that its corners lie on the circle. What is the area inside the circle but outside the square?", f"${r * r}\\pi - {2 * r * r}$ cm²", [f"${r * r}\\pi - {4 * r * r}$ cm²", f"${r * r}\\pi - {r * r}$ cm²", f"${4 * r * r} - {r * r}\\pi$ cm²", f"${2 * r}\\pi - {2 * r * r}$ cm²"], rf"The diagonal of the square is {2 * r} cm, so its area is $\frac12 \cdot {2 * r}^2 = {2 * r * r}$ cm².")
    h = F(3 * r * r, 2)
    if w == 1: return mc(f"A regular hexagon is drawn inside a circle with a radius of {r} cm so that its corners lie on the circle. What is the area of the hexagon?", f"${fr(h) if h != 1 else ''}\\sqrt{{3}}$ cm²", [f"${fr(x) if x != 1 else ''}\\sqrt{{3}}$ cm²" for x in (F(r * r, 4), 3 * r * r, F(3 * r * r, 4), 6 * r * r)], rf"It consists of six equilateral triangles with side {r} cm: $6 \cdot \frac{{\sqrt3}}{{4}} \cdot {r}^2$.")
    if w == 2: return mc(f"A circle touches all three sides of an equilateral triangle and has a radius of {r} cm. What is the side of the triangle?", f"${2 * r}\\sqrt{{3}}$ cm", [f"${r if r > 1 else ''}\\sqrt{{3}}$ cm", f"${3 * r}$ cm", f"${3 * r}\\sqrt{{3}}$ cm", f"${2 * r}$ cm"], rf"The center divides the height in the ratio 2 : 1, so the height is {3 * r} cm. The side is $\frac{{2 \cdot {3 * r}}}{{\sqrt3}} = {2 * r}\sqrt3$ cm.")
    return mc(f"The perimeter of a square is equal to the circumference of a circle with a radius of {r} cm. What is the area of the square?", (lambda q: f"${q.numerator if q.numerator > 1 else ''}\\pi^2$ cm²" if q.denominator == 1 else rf"$\frac{{{q.numerator if q.numerator > 1 else ''}\pi^2}}{{{q.denominator}}}$ cm²")(F(r * r, 4)), [f"${r * r}\\pi$ cm²", f"${r * r}\\pi^2$ cm²", f"${4 * r * r}$ cm²", f"${2 * r * r}\\pi^2$ cm²"], rf"The side is $\frac{{2\pi \cdot {r}}}{{4}} = {(fr(F(r, 2)) if r != 2 else '')}\pi$ cm.")
@tpl("es_hist", 2)
def _(R):
    a, k1, k2 = R.choice([0, 10, 20, 30, 40, 50]), R.choice([5, 10, 15, 20]), R.choice([5, 10, 15, 20, 25, 30]); d1, d2 = R.choice([F(2, 5), F(3, 5), F(4, 5), 1, F(6, 5), F(8, 5), 2, F(12, 5), 3]), R.choice([F(2, 5), F(3, 5), F(4, 5), 1, F(6, 5), F(8, 5), 2, F(12, 5), 3]); n1, n2 = k1 * d1, k2 * d2
    if k1 == k2 or d1 == d2 or F(n1).denominator > 1 or F(n2).denominator > 1: return None
    return five(f"In a histogram the bar for ${a} \\le x < {a + k1}$ has a height (frequency density) of {n_(d1)} and stands for {n_(n1)} values. The bar for ${a + k1} \\le x < {a + k1 + k2}$ has a height of {n_(d2)}. How many values are in this class?", n2, [n1 * d2 / d1, d2 * k1, n1, d2 * (k1 + k2)], rf"The frequency is the area of the bar: ${k2} \cdot {n_(d2)} = {n_(n2)}$.")
