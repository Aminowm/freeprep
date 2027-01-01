## 1.1
Velocity and acceleration are derivatives, and the way back is an integral:

$$v = \frac{dx}{dt} \qquad a = \frac{dv}{dt} = \frac{d^2x}{dt^2} \qquad \Delta x = \int v\,dt \qquad \Delta v = \int a\,dt$$

The formula $v = v_0 + at$ works only for constant $a$. If $a$ depends on time, integrate.

If $a$ or $v$ depends on the position, use $a = v\frac{dv}{dx}$.

? $v = 3x$. Then $a = v\frac{dv}{dx} = 3x \cdot 3 = 9x$.

! Average velocity is $\frac{\Delta x}{\Delta t}$. It is equal to $\frac{v_1 + v_2}{2}$ only for constant acceleration.
## 1.2
Work with the components. Each one has its own derivative: for $\vec{r} = x\hat{i} + y\hat{j}$ the velocity is $\vec{v} = \frac{dx}{dt}\hat{i} + \frac{dy}{dt}\hat{j}$.

| Product | Formula | Where it is used |
|---|---|---|
| dot, a number | $A_xB_x + A_yB_y = AB\cos\theta$ | work, power |
| cross, a vector | $(A_xB_y - A_yB_x)\hat{k}$, size $AB\sin\theta$ | torque, angular momentum |

? $\vec{r} = 3t\hat{i} + 2t^2\hat{j}$. At $t = 1$ s: $\vec{v} = 3\hat{i} + 4\hat{j}$, and the speed is 5 m/s.

! $\vec{A} \times \vec{B} = -\vec{B} \times \vec{A}$. The order matters.
## 1.3
Without air the acceleration is $-g\hat{j}$ all the time. For a launch from level ground:

$$t = \frac{2v_0\sin\theta}{g} \qquad h = \frac{v_0^2\sin^2\theta}{2g} \qquad R = \frac{v_0^2\sin 2\theta}{g}$$

- The range is greatest at 45°.
- The angles $\theta$ and $90^\circ - \theta$ give the same range.
- At the top the speed is $v_0\cos\theta$, not zero.

! These three formulas need equal heights at the start and the end. For a launch from a roof go back to $y = v_{0y}t - \frac{1}{2}gt^2$.
## 2.1
$$\sum \vec{F} = m\vec{a} = m\frac{d\vec{v}}{dt}$$

A plan that always works:

- Draw every object separately with all its forces.
- Choose axes along the acceleration.
- Write one equation for each object and each axis.
- Add a link between the objects: one rope means one $a$.

If the force depends on time, $\Delta v = \frac{1}{m}\int F\,dt$.

? Two masses on a rope over a light pulley: $a = \frac{(M - m)g}{M + m}$.
## 2.2
Drag acts against the velocity and grows with it: $bv$ for slow motion in a liquid, $cv^2$ for fast motion in air.

Fall with the drag $bv$ (down is positive):

$$m\frac{dv}{dt} = mg - bv \qquad v_t = \frac{mg}{b} \qquad v = v_t\left(1 - e^{-bt/m}\right)$$

To solve it, separate the variables: $\frac{dv}{g - \frac{b}{m}v} = dt$, and integrate both sides.

With $cv^2$ the terminal speed is $v_t = \sqrt{\frac{mg}{c}}$.

? A boat without an engine and with the drag $bv$: $v = v_0e^{-bt/m}$. It goes the distance $\frac{mv_0}{b}$.

! At the terminal speed the acceleration is zero, but the object still moves.
## 2.3
There can be two parts of the acceleration at once:

$$a_c = \frac{v^2}{r} = \omega^2r \quad \text{(to the center)} \qquad a_t = \frac{dv}{dt} \quad \text{(along the path)}$$

The total is $\sqrt{a_c^2 + a_t^2}$.

- Bottom of a vertical circle: $T - mg = \frac{mv^2}{r}$.
- Top on a string: $T + mg = \frac{mv^2}{r}$. The slowest possible speed there is $\sqrt{gr}$.
- Banked curve without friction: $\tan\theta = \frac{v^2}{rg}$.

! “Centripetal force” is not one more force. It is the sum of the real forces along the radius.
## 2.4
$$F = \frac{GMm}{r^2} \qquad g = \frac{GM}{r^2}$$

- Outside a sphere: as if all the mass were in the center.
- Inside a thin shell: zero.
- Inside a uniform solid sphere: $g = \frac{GMr}{R^3}$, proportional to $r$.

? At the distance $2R$ from the center of a planet $g$ is 4 times smaller than at its surface.

! $r$ is measured from the center. The height $R$ above the surface means $r = 2R$.
## 3.1
Work of a force that changes:

$$W = \int \vec{F} \cdot d\vec{r} = \int_{x_1}^{x_2} F\,dx$$

It is the area under the graph of $F$ against $x$. The work of the **net** force is the change of the kinetic energy: $W = \frac{mv_2^2}{2} - \frac{mv_1^2}{2}$.

? $F = 6x$ from 0 to 2 m: $W = \left[3x^2\right]_0^2 = 12$ J.

! Do not multiply the last force by the distance. That works only for a constant force.
## 3.2
For a conservative force:

$$F = -\frac{dU}{dx} \qquad U(x_2) - U(x_1) = -\int_{x_1}^{x_2} F\,dx$$

On the graph of $U$ the force is minus the slope. It pushes toward smaller $U$.

| Place on the graph | Equilibrium |
|---|---|
| minimum, $\frac{d^2U}{dx^2} > 0$ | stable |
| maximum, $\frac{d^2U}{dx^2} < 0$ | unstable |

The particle can be only where $U \le E$. Where $U = E$, it turns back.

? $U = x^2 - 6x$. $F = -2x + 6$ is zero at $x = 3$ m, a stable equilibrium.
## 3.3
$$P = \frac{dW}{dt} = \vec{F} \cdot \vec{v} \qquad W = \int P\,dt$$

- Average power is $\frac{W}{t}$.
- With constant power from rest: $Pt = \frac{mv^2}{2}$, so $v$ grows as $\sqrt{t}$, and the acceleration $\frac{P}{mv}$ becomes smaller.
- At a constant speed against the drag $cv^2$ the power is $cv^3$.

? Double speed against the drag $cv^2$ needs 8 times more power.
## 4.1
$$x_{cm} = \frac{\sum m_ix_i}{\sum m_i} = \frac{\int x\,dm}{\int dm}$$

For a rod with the linear density $\lambda$: $dm = \lambda\,dx$.

$$\vec{F}_{ext} = M\vec{a}_{cm} \qquad \vec{p} = M\vec{v}_{cm}$$

Internal forces never move the center of mass. If a person walks on a boat at rest, the boat moves back so that the center of mass stays in place.

? $\lambda = 2x$ from 0 to 3 m. $M = 9$ kg, $\int x\lambda\,dx = 18$, so $x_{cm} = 2$ m.
## 4.2
$$\vec{J} = \int \vec{F}\,dt = \Delta\vec{p}$$

It is the area under the graph of force against time. The average force is $\frac{J}{\Delta t}$.

For a rocket the thrust is $u\frac{dm}{dt}$, where $u$ is the speed of the gas relative to the rocket.

? A 2 kg ball turns from 3 m/s east to 4 m/s north. $|\Delta \vec{v}| = 5$ m/s, so the impulse is 10 N·s.

! Momentum is a vector. A ball that bounces back changes its momentum by $m(v_1 + v_2)$.
## 4.3
| Collision | Momentum | Kinetic energy |
|---|---|---|
| elastic | conserved | conserved |
| inelastic | conserved | partly lost |
| objects stick together | conserved | the greatest loss |

Head-on elastic collision with an object at rest: $v_1' = \frac{m_1 - m_2}{m_1 + m_2}v_1$ and $v_2' = \frac{2m_1}{m_1 + m_2}v_1$.

A bullet in a hanging block has two steps. First the hit: momentum. Then the rise: energy.

! Do not use conservation of energy for the whole path. Most of it turns into heat in the hit.
## 5.1
$$\vec{\tau} = \vec{r} \times \vec{F} \qquad \tau = rF\sin\theta \qquad \sum\tau = I\alpha$$

A rope on a pulley with mass: write $ma$ for the block, $I\alpha$ for the pulley, and $a = \alpha R$. The tension is not equal to the weight.

? A rod on a pivot at its end is released from the horizontal position: $Mg\frac{L}{2} = \frac{ML^2}{3}\alpha$, so $\alpha = \frac{3g}{2L}$.

! If the pulley has mass, the tensions on its two sides are different.
## 5.2
$$I = \sum mr^2 = \int r^2\,dm$$

| Object | $I$ about the center |
|---|---|
| thin hoop | $MR^2$ |
| solid disk, cylinder | $\frac{1}{2}MR^2$ |
| solid sphere | $\frac{2}{5}MR^2$ |
| rod | $\frac{1}{12}ML^2$ |
| rod about its end | $\frac{1}{3}ML^2$ |

For a rod $dm = \lambda\,dx$. For a disk cut it into rings: $dm = \sigma \cdot 2\pi r\,dr$.

? $\lambda = 4x$ from 0 to 1 m, axis at $x = 0$: $I = \int_0^1 4x^3\,dx = 1$ kg·m².
## 5.3
$$I = I_{cm} + Md^2$$

$d$ is the distance between the axis through the center of mass and a parallel axis.

- Disk about its edge: $\frac{1}{2}MR^2 + MR^2 = \frac{3}{2}MR^2$.
- Hoop about a point on it: $2MR^2$.
- Rod about its end: $\frac{1}{12}ML^2 + M\left(\frac{L}{2}\right)^2 = \frac{1}{3}ML^2$.

The smallest rotational inertia is always about the axis through the center of mass.

! The theorem starts only from the center of mass. To go from one axis to another, first go back to $I_{cm}$.
## 6.1
Rolling without slipping means $v = \omega R$ and $a = \alpha R$.

$$K = \frac{mv^2}{2} + \frac{I\omega^2}{2}$$

For $I = \beta mR^2$, down a slope:

$$v = \sqrt{\frac{2gh}{1 + \beta}} \qquad a = \frac{g\sin\theta}{1 + \beta}$$

The mass and the radius do not matter, only the shape. A solid sphere is faster than a disk, and a disk is faster than a hoop.

! Static friction makes the object turn, but it does no work, because the point of contact is at rest.
## 6.2
$$\vec{L} = \vec{r} \times \vec{p} \qquad L = I\omega \qquad \sum\vec{\tau} = \frac{d\vec{L}}{dt}$$

If there is no external torque, $L$ is constant: $I_1\omega_1 = I_2\omega_2$.

A particle on a straight line also has angular momentum: $mvr_\perp$.

? Clay hits the end of a hanging rod and sticks to it: $mvL = \left(\frac{ML^2}{3} + mL^2\right)\omega$.

! In this hit linear momentum is not conserved, because the pivot pushes the rod.
## 6.3
Circular orbit:

$$v = \sqrt{\frac{GM}{r}} \qquad T^2 = \frac{4\pi^2r^3}{GM} \qquad E = -\frac{GMm}{2r}$$

- $U = -\frac{GMm}{r}$, $K = -\frac{U}{2}$.
- Escape speed: $\sqrt{\frac{2GM}{r}}$.
- On an ellipse energy and angular momentum are constant: $v_1r_1 = v_2r_2$ at the nearest and the farthest points.

? A satellite goes from the radius $r$ to $2r$. It needs the energy $\frac{GMm}{4r}$.

! In a higher orbit a satellite is slower, but its total energy is greater.
## 7.1
Every motion with the equation

$$\frac{d^2x}{dt^2} = -\omega^2x$$

is harmonic: $x = A\cos(\omega t + \varphi)$, $T = \frac{2\pi}{\omega}$. For a spring $\omega = \sqrt{\frac{k}{m}}$.

$$v = \omega\sqrt{A^2 - x^2} \qquad v_{max} = \omega A \qquad a_{max} = \omega^2A$$

Near a minimum of any $U(x)$ use $k = \frac{d^2U}{dx^2}$.

? $\frac{d^2x}{dt^2} = -9x$ gives $\omega = 3$ rad/s and $T = \frac{2\pi}{3}$ s.

! The period does not depend on the amplitude.
## 7.2
An object that swings about an axis at the distance $d$ from its center of mass:

$$I\frac{d^2\theta}{dt^2} = -mgd\,\theta \qquad T = 2\pi\sqrt{\frac{I}{mgd}}$$

Use the parallel axis theorem to find $I$ about the axis.

| Pendulum | Period |
|---|---|
| simple, length $L$ | $2\pi\sqrt{\frac{L}{g}}$ |
| rod about its end | $2\pi\sqrt{\frac{2L}{3g}}$ |
| hoop on a nail | $2\pi\sqrt{\frac{2R}{g}}$ |
| disk on a wire (torsion) | $2\pi\sqrt{\frac{I}{\kappa}}$ |

! The formula needs small angles, because it uses $\sin\theta \approx \theta$.
