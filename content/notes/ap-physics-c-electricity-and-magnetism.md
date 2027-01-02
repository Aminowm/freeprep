## 1.1
$$F = \frac{k|q_1q_2|}{r^2} \qquad k = \frac{1}{4\pi\varepsilon_0} \approx 9 \times 10^9\ \text{N·m}^2/\text{C}^2$$

Like charges repel, unlike charges attract. The forces of several charges add up as vectors:

$$\vec{F} = \sum \frac{kq_0q_i}{r_i^2}\hat{r}_i$$

- Find the size of each force from the absolute values of the charges.
- Find the direction from a drawing, not from the signs in the formula.
- Use symmetry: often one component cancels.

? Charges $q$ and $4q$ are 30 cm apart. A third charge is in equilibrium between them where $\frac{q}{x^2} = \frac{4q}{(30 - x)^2}$, so $30 - x = 2x$ and $x = 10$ cm.

! The two charges pull each other with equal forces, even if one charge is much greater.
## 1.2
Divide the charge into small pieces $dq$, write the field of one piece and integrate:

$$E = \int \frac{k\,dq}{r^2} \qquad dq = \lambda\,dx = \sigma\,dA = \rho\,dV$$

| Charge | Field |
|---|---|
| ring, on the axis | $\frac{kQx}{(R^2 + x^2)^{3/2}}$ |
| rod, on its line, $d$ from the end | $\frac{kQ}{d(d + L)}$ |
| half ring, at the center | $\frac{2k\lambda}{R}$ |
| disk, on the axis | $\frac{\sigma}{2\varepsilon_0}\left(1 - \frac{x}{\sqrt{x^2 + R^2}}\right)$ |

A plan:

- Draw $dq$ and the small field $dE$.
- Look which component cancels by symmetry.
- Write $r$ and the angle with one variable, and then integrate.

? A rod has $\lambda = 6x$ from 0 to 2 m. Its charge is $\int_0^2 6x\,dx = 12$ units.

! Far away every charged body looks like a point charge. Check your answer: for $x \gg R$ it must become $\frac{kQ}{x^2}$.
## 1.3
The electric flux shows how much field passes through a surface:

$$\Phi = \int \vec{E} \cdot d\vec{A} = EA\cos\theta \quad \text{(uniform field, flat surface)}$$

$\theta$ is the angle between the field and the **normal** to the surface.

- For a closed surface the normal points outward. Flux that goes out is positive, flux that goes in is negative.
- If there is no charge inside, the total flux is zero.
- The flux through a curved surface can be found from a flat one with the same edge.

? A half sphere of radius $R$ is open toward a uniform field along its axis. Its flux is $E \cdot \pi R^2$, as for its flat edge.

! If the field makes an angle of 30° with the surface itself, then $\theta = 60^\circ$.
## 1.4
$$\oint \vec{E} \cdot d\vec{A} = \frac{Q_{in}}{\varepsilon_0}$$

The law is always true. It helps to find $E$ only if there is enough symmetry.

| Charge | Surface | Field |
|---|---|---|
| sphere, outside | sphere | $\frac{kQ}{r^2}$ |
| uniform ball, inside | sphere | $\frac{kQr}{R^3}$ |
| long line | cylinder | $\frac{\lambda}{2\pi\varepsilon_0r}$ |
| large plane | box | $\frac{\sigma}{2\varepsilon_0}$ |
| surface of a conductor | box | $\frac{\sigma}{\varepsilon_0}$ |

If the density changes, integrate: $Q_{in} = \int_0^r \rho(r) \cdot 4\pi r^2\,dr$.

? $\rho = br$ in a ball. $Q_{in} = \pi br^4$, so $E = \frac{br^2}{4\varepsilon_0}$.

! Charges outside the surface do not change the total flux, but they do change the field at its points.
## 2.1
The energy of two point charges (zero far away):

$$U = \frac{kq_1q_2}{r}$$

Here the signs count: unlike charges have negative energy. For several charges add up all the **pairs**. Three charges have three pairs, four charges have six.

- Work of an outside force at constant speed: $W = \Delta U$.
- Work of the field: $W = -\Delta U$.
- Energy is conserved: $K_1 + U_1 = K_2 + U_2$.
- $F = -\frac{dU}{dr}$.

? A particle flies straight at a fixed like charge. At the nearest point $\frac{mv^2}{2} = \frac{kqQ}{r}$.

! If both particles can move, use the conservation of momentum too. The lighter one gets more of the energy.
## 2.2
$$V = \frac{U}{q} \qquad V = \int \frac{k\,dq}{r} \qquad V_B - V_A = -\int_A^B \vec{E} \cdot d\vec{r} \qquad E_x = -\frac{dV}{dx}$$

The potential is a number, so there are no components. That is why it is often easier to find $V$ first and then $E$.

- Ring, on the axis: $V = \frac{kQ}{\sqrt{R^2 + x^2}}$.
- On the graph of $V(x)$ the field is minus the slope.
- On the graph of $E(x)$ the change of $V$ is minus the area.

? $V = 3x^2 - 2x$. Then $E_x = -6x + 2$, and at $x = 1$ m it is $-4$ V/m.

! $V = 0$ does not mean $E = 0$. In the middle between $+q$ and $-q$ the potential is zero, and the field is not.
## 2.3
All points of an equipotential have the same $V$.

- The field is perpendicular to equipotentials and points to lower $V$.
- Where the lines are closer together, the field is stronger: $E \approx \frac{|\Delta V|}{\Delta s}$.
- No work is needed to move a charge along an equipotential.
- Around a point charge they are spheres, in a uniform field they are planes.

The work of the field on the way from $A$ to $B$ is $q(V_A - V_B)$ for any path.

? The lines for 20 V and 15 V are 1 cm apart. The field there is about $\frac{5}{0.01} = 500$ V/m.

! A positive charge that is released goes to lower potential, a negative one to higher. Both go to lower potential **energy**.
## 3.1
In a conductor where charges do not move:

- the field inside the metal is zero;
- all the metal has one potential;
- the extra charge is only on the surface;
- just outside $E = \frac{\sigma}{\varepsilon_0}$, perpendicular to the surface.

If there is a charge $q$ in a hole inside the metal, the inner surface gets $-q$, and the outer surface gets $Q + q$.

Two spheres that are far apart and joined by a wire have equal potentials: $\frac{Q_1}{R_1} = \frac{Q_2}{R_2}$.

? Spheres with radii of 2 and 6 cm share 8 nC: the small one gets 2 nC, the large one 6 nC.

! Equal potentials do not mean equal fields. The field is stronger on the smaller sphere, which is why sparks start at sharp points.
## 3.2
$$C = \frac{Q}{V} \qquad C = \frac{\varepsilon_0A}{d} \qquad U = \frac{QV}{2} = \frac{CV^2}{2} = \frac{Q^2}{2C}$$

To find $C$ for another shape: put $\pm Q$ on the plates, find $E$ with Gauss's law, integrate to get $V$, and divide.

| Shape | Capacitance |
|---|---|
| single sphere | $4\pi\varepsilon_0R$ |
| two spheres | $\frac{4\pi\varepsilon_0ab}{b - a}$ |
| coaxial cylinders | $\frac{2\pi\varepsilon_0L}{\ln(b/a)}$ |

- In parallel: equal $V$, and $C = C_1 + C_2$.
- In series: equal $Q$, and $\frac{1}{C} = \frac{1}{C_1} + \frac{1}{C_2}$.
- Energy in every cubic meter of a field: $u = \frac{\varepsilon_0E^2}{2}$.
- Force between the plates: $F = \frac{Q^2}{2\varepsilon_0A}$.

! When you change something, first ask: does $Q$ stay the same (the battery is disconnected) or $V$ (it is connected)?
## 3.3
A dielectric is polarized and weakens the field of the same charges $\kappa$ times. So $C = \kappa C_0$.

| The slab goes in | $Q$ | $V$ | $E$ | $U$ |
|---|---|---|---|---|
| battery disconnected | same | $\div\kappa$ | $\div\kappa$ | $\div\kappa$ |
| battery connected | $\times\kappa$ | same | same | $\times\kappa$ |

If the slab fills only a part:

- a part of the **area**: capacitors in parallel;
- a part of the **distance**: capacitors in series.

? Half of the area is filled with $\kappa = 3$: $C = \frac{C_0}{2} + \frac{3C_0}{2} = 2C_0$.

! In both cases the field pulls the slab in. With a battery the energy grows, because the battery does work.
## 4.1
$$I = \frac{dq}{dt} = nqv_dA \qquad J = \frac{I}{A} = \frac{E}{\rho} \qquad R = \frac{\rho L}{A}$$

If the shape or the material changes along the way, add thin slices in series: $R = \int \frac{\rho\,dx}{A(x)}$. If the current density changes over the cross-section, $I = \int J\,dA$, and for a round wire $dA = 2\pi r\,dr$.

Power: $P = IV = I^2R = \frac{V^2}{R}$.

? $I = 6t + 2$. In 3 s the charge is $\int_0^3 (6t + 2)\,dt = 33$ C.

! Electrons drift slowly, less than a millimeter per second. The field that moves them appears in the whole circuit almost at once.
## 4.2
- **Junction rule**: the sum of the currents into a point is equal to the sum of the currents out of it. This is conservation of charge.
- **Loop rule**: the sum of all changes of the potential around a closed loop is zero. This is conservation of energy.

Signs on your way around the loop:

- through a resistor along the current: $-IR$, against it: $+IR$;
- through a battery from minus to plus: $+\mathcal{E}$.

A real battery: $V = \mathcal{E} - Ir$. It gives the greatest power to a resistor $R = r$: $P_{max} = \frac{\mathcal{E}^2}{4r}$.

? $\mathcal{E}_1 = 9$ V with 2 Ω and $\mathcal{E}_2 = 2$ V with 3 Ω feed one resistor of 5 Ω. The equations give 2 A, $-1$ A and 1 A.

! A minus sign in the answer is not a mistake. The current flows against the direction that you chose.
## 4.3
Charging: $\mathcal{E} - R\frac{dq}{dt} - \frac{q}{C} = 0$. The solution is

$$q = C\mathcal{E}\left(1 - e^{-t/RC}\right) \qquad I = \frac{\mathcal{E}}{R}e^{-t/RC}$$

Discharging: $q = Q_0e^{-t/RC}$.

| Moment | An empty capacitor acts like |
|---|---|
| $t = 0$ | a wire |
| long after | a broken circuit |

- After one $\tau = RC$: 63% charged, or 37% left.
- Half of the change takes $RC\ln 2$.

? 20 kΩ and 100 μF: $\tau = 2$ s. The voltage falls 10 times in $2\ln 10 \approx 4.6$ s.

! While a battery charges a capacitor, half of its work becomes heat, whatever the resistance is.
## 5.1
$$\vec{F} = q\vec{v} \times \vec{B} \qquad d\vec{F} = I\,d\vec{l} \times \vec{B}$$

The force is perpendicular to the velocity. It changes the direction, but it does no work.

- Circle: $r = \frac{mv}{qB}$, $T = \frac{2\pi m}{qB}$. The period does not depend on the speed.
- No deflection in crossed fields: $v = \frac{E}{B}$.
- Torque on a coil: $\vec{\tau} = \vec{\mu} \times \vec{B}$ with $\mu = NIA$, and $U = -\vec{\mu} \cdot \vec{B}$.
- Hall voltage: $V = v_dBd$.

? A wire in the form of a half circle in a uniform field feels the same force as the straight line between its ends: $2RIB$.

! For a negative charge turn the direction from the right-hand rule around.
## 5.2
$$d\vec{B} = \frac{\mu_0}{4\pi}\frac{I\,d\vec{l} \times \hat{r}}{r^2}$$

Parts of the wire that point straight at the point give no field.

| Current | Field |
|---|---|
| center of a circle | $\frac{\mu_0I}{2R}$ |
| center of an arc with the angle $\varphi$ | $\frac{\mu_0I\varphi}{4\pi R}$ |
| axis of a circle | $\frac{\mu_0IR^2}{2(R^2 + x^2)^{3/2}}$ |
| long straight wire | $\frac{\mu_0I}{2\pi d}$ |

Parallel wires with currents in the same direction attract: $\frac{F}{L} = \frac{\mu_0I_1I_2}{2\pi d}$.

? A half circle with $R = 10$ cm and 2 A: $B = \frac{\mu_0I}{4R} = 2\pi \times 10^{-6}$ T.

! Far away on the axis the field of a loop falls as $\frac{1}{x^3}$, not as $\frac{1}{x^2}$.
## 5.3
$$\oint \vec{B} \cdot d\vec{l} = \mu_0I_{in}$$

It is useful when $B$ is the same along the chosen path.

| Current | Field |
|---|---|
| long wire, outside | $\frac{\mu_0I}{2\pi r}$ |
| long wire, inside | $\frac{\mu_0Ir}{2\pi R^2}$ |
| long solenoid | $\mu_0nI$, outside about 0 |
| toroid | $\frac{\mu_0NI}{2\pi r}$ |
| large sheet, $K$ amperes per meter | $\frac{\mu_0K}{2}$ |

If $J$ depends on $r$: $I_{in} = \int_0^r J \cdot 2\pi r\,dr$.

? In a coaxial cable with equal and opposite currents the field outside is zero.

! In $\mu_0nI$ the letter $n$ is the number of turns **per meter**. 500 turns on 20 cm give $n = 2500$.
## 6.1
$$\Phi = \int \vec{B} \cdot d\vec{A} \qquad \mathcal{E} = \oint \vec{E} \cdot d\vec{l} = -N\frac{d\Phi}{dt}$$

The minus sign is Lenz's law: the induced current acts against the **change** of the flux.

- Rod that moves across the field: $\mathcal{E} = BLv$.
- Coil that turns: $\mathcal{E} = NBA\omega\sin\omega t$.
- Charge through the circuit: $q = \frac{N\,\Delta\Phi}{R}$, for any speed.
- Rod on rails: the braking force is $\frac{B^2L^2v}{R}$, so the speed falls exponentially.

? Near a long wire the field is not uniform: $\Phi = \frac{\mu_0Ib}{2\pi}\ln\frac{r_2}{r_1}$.

! A large flux gives no EMF by itself. Only a change of the flux does.
## 6.2
$$L = \frac{N\Phi}{I} \qquad \mathcal{E} = -L\frac{dI}{dt} \qquad U = \frac{LI^2}{2}$$

- Long solenoid: $L = \frac{\mu_0N^2A}{l}$.
- Energy in every cubic meter of a magnetic field: $u = \frac{B^2}{2\mu_0}$.
- Two coils: $\mathcal{E}_2 = -M\frac{dI_1}{dt}$.

A coil does not let the current jump. It acts against growth, and it also acts against a fall.

? 50 mH, and the current grows from 0 to 4 A in 0.1 s: $\mathcal{E} = 0.05 \cdot 40 = 2$ V.

! $L$ does not depend on the current. Twice as many turns on the same length give 4 times the inductance.
## 6.3
**LR circuit**: $\mathcal{E} - IR - L\frac{dI}{dt} = 0$, so

$$I = \frac{\mathcal{E}}{R}\left(1 - e^{-Rt/L}\right) \qquad \tau = \frac{L}{R}$$

| Moment | A coil acts like |
|---|---|
| $t = 0$ | a broken circuit |
| long after | a wire |

**LC circuit**: $\frac{d^2q}{dt^2} = -\frac{q}{LC}$. The charge oscillates like a body on a spring:

$$q = Q\cos\omega t \qquad \omega = \frac{1}{\sqrt{LC}} \qquad \frac{q^2}{2C} + \frac{LI^2}{2} = \frac{Q^2}{2C}$$

? 4 mH and 40 μF: $\sqrt{LC} = 4 \times 10^{-4}$ s, so $\omega = 2500$ rad/s.

! In $\tau = \frac{L}{R}$ a greater resistance makes the process **faster**. In $\tau = RC$ it makes it slower.
