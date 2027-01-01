## 1.1
$\lim_{x \to a} f(x) = L$ means that $f(x)$ comes as close to $L$ as we like when $x$ is close to $a$. The value $f(a)$ itself does not matter.

The two-sided limit exists only if both one-sided limits exist and are equal:

$$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L$$

! A hole in the graph does not destroy a limit. A jump does.

Try direct substitution first. If you get $\frac{0}{0}$, simplify and try again.

- Factor and cancel.
- Multiply by the conjugate if there is a square root.
- Combine fractions inside a fraction.

? $\lim_{x \to 4} \frac{\sqrt{x} - 2}{x - 4} = \lim_{x \to 4} \frac{1}{\sqrt{x} + 2} = \frac{1}{4}$.

! $\frac{0}{0}$ is not an answer. It means that there is more work to do.

$$\lim_{x \to 0} \frac{\sin x}{x} = 1 \qquad \lim_{x \to 0} \frac{1 - \cos x}{x} = 0$$

Make the angle and the denominator the same: $\frac{\sin 5x}{x} = 5 \cdot \frac{\sin 5x}{5x} \to 5$.

**Squeeze theorem.** If $g(x) \le f(x) \le h(x)$ near $a$, and $g$ and $h$ both approach $L$, then $f$ approaches $L$.

? $-x^2 \le x^2 \sin\frac{1}{x} \le x^2$, so $\lim_{x \to 0} x^2 \sin\frac{1}{x} = 0$.
## 1.2
$f$ is continuous at $a$ when three things are true: $f(a)$ exists, $\lim_{x \to a} f(x)$ exists, and they are equal.

**Intermediate value theorem.** If $f$ is continuous on $[a, b]$ and $N$ is between $f(a)$ and $f(b)$, then $f(c) = N$ for some $c$ in $(a, b)$.

? $f$ is continuous, $f(1) = -2$, $f(3) = 5$. Then $f$ has a zero between 1 and 3.

! On the exam, always write that $f$ is continuous before you use the theorem.
## 1.3
**Vertical asymptote** at $x = a$: the function goes to $\pm\infty$ as $x \to a$.

**Horizontal asymptote** $y = L$: $\lim_{x \to \pm\infty} f(x) = L$. For a rational function, compare degrees:

| Degree of top and bottom | Limit at infinity |
|---|---|
| Top smaller | $0$ |
| Equal | ratio of leading coefficients |
| Top larger | $\pm\infty$ |

! Growth order: logarithms, then powers, then exponentials. $\lim_{x \to \infty} \frac{x^{100}}{e^x} = 0$.
## 2.1
$$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h} = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$

The derivative is the slope of the tangent line and the instantaneous rate of change. The tangent line at $a$ is $y = f(a) + f'(a)(x - a)$.

If a limit looks like the definition, find $f$ and $a$ and use the rules.

! Differentiable means continuous, but not the other way round: $|x|$ is continuous and has a corner at 0.
## 2.2
$$\frac{d}{dx} x^n = nx^{n-1} \qquad \frac{d}{dx} c = 0 \qquad (af + bg)' = af' + bg'$$

Rewrite roots and fractions as powers first: $\sqrt{x} = x^{1/2}$, $\frac{1}{x^3} = x^{-3}$.

? $\frac{d}{dx}\left(4\sqrt{x} - \frac{2}{x}\right) = \frac{2}{\sqrt{x}} + \frac{2}{x^2}$.

$$(fg)' = f'g + fg' \qquad \left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}$$

? $\left(\frac{x^2}{x + 1}\right)' = \frac{2x(x + 1) - x^2}{(x + 1)^2} = \frac{x^2 + 2x}{(x + 1)^2}$.

! $(fg)'$ is not $f'g'$. In the quotient rule the order matters: start with the derivative of the top.
## 2.3
$$(\sin x)' = \cos x \qquad (\cos x)' = -\sin x \qquad (\tan x)' = \sec^2 x$$
$$(\sec x)' = \sec x\tan x \qquad (e^x)' = e^x \qquad (a^x)' = a^x \ln a \qquad (\ln x)' = \frac{1}{x}$$

! All the “co-” functions have a minus sign in the derivative. Angles are always in radians.
## 3.1
$$\frac{d}{dx} f(g(x)) = f'(g(x)) \cdot g'(x)$$

Differentiate the outside and keep the inside, then multiply by the derivative of the inside.

? $\left(\cos^3 2x\right)' = 3\cos^2 2x \cdot (-\sin 2x) \cdot 2 = -6\cos^2 2x \sin 2x$.

! Count the layers. Each layer gives one factor.
## 3.2
When $y$ is not alone, differentiate both sides with respect to $x$ and write $\frac{dy}{dx}$ each time you differentiate $y$. Then solve for $\frac{dy}{dx}$.

? $x^2 + y^2 = 25$: $2x + 2y\frac{dy}{dx} = 0$, so $\frac{dy}{dx} = -\frac{x}{y}$.

! The product $xy$ needs the product rule: $y + x\frac{dy}{dx}$.
## 3.3
If $g$ is the inverse of $f$:

$$g'(b) = \frac{1}{f'(g(b))}$$

$$(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}} \qquad (\arctan x)' = \frac{1}{1 + x^2} \qquad (\arccos x)' = -\frac{1}{\sqrt{1 - x^2}}$$

! First find $g(b)$: ask which $x$ gives $f(x) = b$.
## 4.1
$$v(t) = s'(t) \qquad a(t) = v'(t) \qquad \text{speed} = |v(t)|$$

- At rest: $v = 0$
- Moving right: $v > 0$
- Speeding up: $v$ and $a$ have the same sign
- Slowing down: opposite signs

! Changing direction needs a change of sign of $v$, not only $v = 0$.
## 4.2
1. Draw a picture and name the quantities.
2. Write an equation that connects them.
3. Differentiate with respect to $t$. Each variable gives its own rate.
4. Substitute the numbers and solve.

? A 5 m ladder: $x^2 + y^2 = 25$, so $x\frac{dx}{dt} + y\frac{dy}{dt} = 0$.

! Substitute the numbers only **after** you differentiate.
## 4.3
If the limit has the form $\frac{0}{0}$ or $\frac{\infty}{\infty}$:

$$\lim_{x \to a} \frac{f(x)}{g(x)} = \lim_{x \to a} \frac{f'(x)}{g'(x)}$$

! Differentiate the top and the bottom **separately**. This is not the quotient rule. On free-response questions, show that both limits are 0 (or infinite) first.
## 5.1
**Mean value theorem.** If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, there is a $c$ with

$$f'(c) = \frac{f(b) - f(a)}{b - a}$$

**Extreme value theorem.** A continuous function on a closed interval has a maximum and a minimum. To find them, compare $f$ at the critical points and at both ends.

! Always check the ends of the interval.
## 5.2
$f' > 0$ means that $f$ increases. $f' < 0$ means that it decreases. A **critical point** is where $f' = 0$ or does not exist.

**First derivative test.** If $f'$ changes from $+$ to $-$, there is a local maximum. From $-$ to $+$, a local minimum.

! No change of sign means no extremum. For $f(x) = x^3$, $f'(0) = 0$, and there is no maximum or minimum.

$f'' > 0$: concave up. $f'' < 0$: concave down. A **point of inflection** is where concavity changes.

**Second derivative test.** If $f'(c) = 0$ and $f''(c) > 0$, there is a local minimum at $c$. If $f''(c) < 0$, a local maximum.

! $f''(c) = 0$ is not enough for an inflection point. Check that the sign changes.
## 5.3
1. Write the quantity you want to make largest or smallest.
2. Use the condition to leave one variable.
3. Find where the derivative is 0.
4. Prove that it is a maximum or a minimum, and answer the question asked.

? Two numbers have the sum 10. The product $x(10 - x)$ is largest at $x = 5$.

! Check that your $x$ makes sense: a length cannot be negative.
## 6.1
A definite integral adds up thin rectangles. Left, right and midpoint sums differ in where the height is taken. A trapezoid uses the average of two heights:

$$T = \frac{f(x_0) + f(x_1)}{2} \cdot \Delta x + \dots$$

For an increasing function, a left sum is too small and a right sum is too large.

! With a table, the widths may be different. Use the width of each interval.
## 6.2
$$\int_a^b f(x)\,dx = F(b) - F(a) \qquad \frac{d}{dx}\int_a^x f(t)\,dt = f(x)$$

If the upper limit is a function, multiply by its derivative:

$$\frac{d}{dx}\int_a^{u(x)} f(t)\,dt = f(u(x)) \cdot u'(x)$$

! The integral of a rate is the **total change**: $f(b) = f(a) + \int_a^b f'(x)\,dx$.

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \ (n \ne -1) \qquad \int \frac{1}{x}\,dx = \ln|x| + C \qquad \int e^x\,dx = e^x + C$$
$$\int \cos x\,dx = \sin x + C \qquad \int \sin x\,dx = -\cos x + C \qquad \int \sec^2 x\,dx = \tan x + C$$

! Check by differentiating your answer. Do not forget $C$.

Use substitution when you see a function and its derivative together.

? $\int x e^{x^2}\,dx$: let $u = x^2$, $du = 2x\,dx$. The integral becomes $\frac{1}{2}\int e^u\,du = \frac{1}{2}e^{x^2} + C$.

! In a definite integral, change the limits to values of $u$, or go back to $x$ before you substitute.
## 6.3
$$\int u\,dv = uv - \int v\,du$$

Choose as $u$ the factor that becomes simpler when you differentiate it. A good order of choice: logarithm, power of $x$, exponential or trig function.

| Integral | $u$ | $dv$ |
|---|---|---|
| $\int x e^{x}\,dx$ | $x$ | $e^{x}\,dx$ |
| $\int x^2 \sin x\,dx$ | $x^2$ (two steps) | $\sin x\,dx$ |
| $\int \ln x\,dx$ | $\ln x$ | $dx$ |

? $\int x\cos x\,dx = x\sin x - \int \sin x\,dx = x\sin x + \cos x + C$.

! With limits, the part $uv$ must be evaluated too: $\int_a^b u\,dv = \left[uv\right]_a^b - \int_a^b v\,du$.
## 6.4
If the denominator has different linear factors, split the fraction:

$$\frac{px + q}{(x - a)(x - b)} = \frac{A}{x - a} + \frac{B}{x - b}$$

Multiply by the denominator and put $x = a$, then $x = b$. Each part gives a logarithm.

? $\frac{5x - 1}{(x - 1)(x + 1)}$: $5x - 1 = A(x + 1) + B(x - 1)$. $x = 1$ gives $A = 2$, $x = -1$ gives $B = 3$. The integral is $2\ln|x - 1| + 3\ln|x + 1| + C$.

! If the degree of the top is not smaller than the degree of the bottom, divide first.
## 6.5
Replace the bad limit by a letter and take a limit:

$$\int_a^{\infty} f(x)\,dx = \lim_{b \to \infty} \int_a^b f(x)\,dx$$

If the limit is a number, the integral **converges**. If not, it **diverges**.

- $\int_1^{\infty} \frac{1}{x^p}\,dx$ converges only for $p > 1$, and then it equals $\frac{1}{p - 1}$.
- $\int_0^1 \frac{1}{x^p}\,dx$ converges only for $p < 1$.

? $\int_0^{\infty} e^{-2x}\,dx = \lim_{b \to \infty}\left(\frac{1}{2} - \frac{1}{2}e^{-2b}\right) = \frac{1}{2}$.

! Look for a point inside the interval where the function is not defined. Then the integral is improper, even if both limits are numbers.
## 7.1
A slope field draws the slope $\frac{dy}{dx}$ at many points. To match an equation, check simple places:

- where the slopes are 0
- whether slopes depend only on $x$ (columns look the same) or only on $y$ (rows look the same)

To test a solution, put $y$ and $y'$ into the equation.
## 7.2
Euler's method walks along short tangent lines:

$$y_{new} = y + \frac{dy}{dx} \cdot \Delta x$$

Calculate the slope at the **old** point, make the step, and repeat.

? $\frac{dy}{dx} = x + y$, $y(0) = 1$, step 0.5. The slope at $(0, 1)$ is 1, so $y(0.5) \approx 1.5$. The slope at $(0.5, 1.5)$ is 2, so $y(1) \approx 2.5$.

- If the solution is concave up, the estimate is too small.
- If the solution is concave down, the estimate is too large.

! Write a small table with $x$, $y$, slope and step. Most lost points are arithmetic.
## 7.3
1. Put all $y$ with $dy$ and all $x$ with $dx$.
2. Integrate both sides, with $+C$ on one side.
3. Use the starting point to find $C$.
4. Solve for $y$.

? $\frac{dy}{dx} = \frac{x}{y}$, $y(0) = 2$: $\frac{y^2}{2} = \frac{x^2}{2} + 2$, so $y = \sqrt{x^2 + 4}$.

! On the exam, no separation means no points for the whole problem.

If a rate is proportional to the amount:

$$\frac{dy}{dt} = ky \quad \Rightarrow \quad y = y_0 e^{kt}$$

Doubling time: $\frac{\ln 2}{k}$. Half-life: $\frac{\ln 2}{|k|}$ with $k < 0$.

? If an amount doubles in 6 hours, $k = \frac{\ln 2}{6}$.
## 7.4
$$\frac{dP}{dt} = kP\left(1 - \frac{P}{M}\right)$$

- $M$ is the carrying capacity. If $P(0) > 0$, then $\lim_{t \to \infty} P(t) = M$.
- The population grows fastest at $P = \frac{M}{2}$. This is also the point of inflection.
- The solution is $P = \frac{M}{1 + Ce^{-kt}}$.

? $\frac{dP}{dt} = 0.2P - 0.001P^2 = 0.2P\left(1 - \frac{P}{200}\right)$. The capacity is 200, the fastest growth is at $P = 100$.

! Often you do not need to solve the equation. Read $k$ and $M$ from its form.
## 8.1
$$A = \int_a^b (\text{top} - \text{bottom})\,dx$$

Find where the curves meet to get the limits. If they cross, split the integral. Sometimes it is easier to integrate with respect to $y$: right minus left.

! If your area is negative, you subtracted in the wrong order.
## 8.2
**Disks:** $V = \pi\int_a^b [R(x)]^2\,dx$

**Washers:** $V = \pi\int_a^b \left([R(x)]^2 - [r(x)]^2\right)dx$

**Known cross sections:** $V = \int_a^b A(x)\,dx$, where $A$ is the area of the slice. For squares, $A = (\text{top} - \text{bottom})^2$.

! Square each radius separately. $R^2 - r^2$ is not $(R - r)^2$.
## 8.3
$$L = \int_a^b \sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$$

For a parametric curve:

$$L = \int_{t_1}^{t_2} \sqrt{\left(\frac{dx}{dt}\right)^2 + \left(\frac{dy}{dt}\right)^2}\,dt$$

? $y = \frac{2}{3}x^{3/2}$ on $[0, 3]$: $\frac{dy}{dx} = \sqrt{x}$, $L = \int_0^3 \sqrt{1 + x}\,dx = \frac{2}{3}(8 - 1) = \frac{14}{3}$.

! Square the derivative, not the function. And keep the 1.
## 9.1
$$\frac{dy}{dx} = \frac{dy/dt}{dx/dt} \qquad \frac{d^2y}{dx^2} = \frac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{dx/dt}$$

- Horizontal tangent: $\frac{dy}{dt} = 0$ and $\frac{dx}{dt} \ne 0$.
- Vertical tangent: $\frac{dx}{dt} = 0$ and $\frac{dy}{dt} \ne 0$.

? $x = t^2$, $y = t^3$: $\frac{dy}{dx} = \frac{3t^2}{2t} = \frac{3t}{2}$, and $\frac{d^2y}{dx^2} = \frac{3/2}{2t} = \frac{3}{4t}$.

! The second derivative is **not** $\frac{y''(t)}{x''(t)}$.
## 9.2
If the position is $\langle x(t), y(t) \rangle$, then

- velocity: $\langle x'(t), y'(t) \rangle$
- acceleration: $\langle x''(t), y''(t) \rangle$
- speed: $\sqrt{x'(t)^2 + y'(t)^2}$
- total distance: $\int_a^b \sqrt{x'(t)^2 + y'(t)^2}\,dt$
- position: $x(b) = x(a) + \int_a^b x'(t)\,dt$, and the same for $y$

? Velocity $\langle 3, 4t \rangle$, position $(1, 2)$ at $t = 0$. At $t = 2$ it is $(1 + 6, 2 + 8) = (7, 10)$, and the speed is $\sqrt{9 + 64} = \sqrt{73}$.

! Distance is one number, displacement is a vector.
## 9.3
$$x = r\cos\theta \qquad y = r\sin\theta \qquad A = \frac{1}{2}\int_{\alpha}^{\beta} r^2\,d\theta$$

Between two curves: $A = \frac{1}{2}\int_{\alpha}^{\beta} \left(r_{out}^2 - r_{in}^2\right) d\theta$. Find the limits from $r_{out} = r_{in}$ or from $r = 0$.

The slope of a polar curve is $\frac{dy/d\theta}{dx/d\theta}$.

? One petal of $r = \cos 2\theta$: $r = 0$ at $\theta = \pm\frac{\pi}{4}$, so $A = \frac{1}{2}\int_{-\pi/4}^{\pi/4} \cos^2 2\theta\,d\theta = \frac{\pi}{8}$.

! $r_{out}^2 - r_{in}^2$ is not $(r_{out} - r_{in})^2$.
## 10.1
First look at the terms. If $a_n$ does not go to 0, the series $\sum a_n$ diverges.

| Series | Converges when |
|---|---|
| Geometric $\sum ar^n$ | $\lvert r \rvert < 1$, sum $\frac{\text{first term}}{1 - r}$ |
| $p$-series $\sum \frac{1}{n^p}$ | $p > 1$ |
| Alternating $\sum (-1)^n b_n$ | $b_n$ decreases to 0 |
| Ratio test | $\lim \left\lvert \frac{a_{n+1}}{a_n} \right\rvert < 1$ |

To compare, keep the strongest powers: $\frac{n}{n^3 + 1}$ behaves like $\frac{1}{n^2}$.

**Absolutely** convergent: $\sum |a_n|$ converges. **Conditionally** convergent: only the series with signs converges, like $\sum \frac{(-1)^n}{n}$.

! $a_n \to 0$ alone proves nothing: $\sum \frac{1}{n}$ diverges. If the ratio test gives 1, use another test.
## 10.2
$$P_n(x) = f(a) + f'(a)(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(x - a)^n$$

The coefficient of $(x - a)^k$ is $\frac{f^{(k)}(a)}{k!}$. To get the derivative back, multiply by $k!$.

? $f(2) = 3$, $f'(2) = -1$, $f''(2) = 4$: $P_2(x) = 3 - (x - 2) + 2(x - 2)^2$, and $f(2.1) \approx 3 - 0.1 + 0.02 = 2.92$.

! Do not forget to divide by the factorial. It is the most common mistake.
## 10.3
**Alternating series.** If the terms change sign and decrease to 0, the error is not greater than the first term that you left out.

**Lagrange error bound.**

$$|f(x) - P_n(x)| \le \frac{M}{(n + 1)!}|x - a|^{n + 1}$$

$M$ is the greatest value of $|f^{(n + 1)}|$ between $a$ and $x$.

? $\sin 0.5 \approx 0.5 - \frac{0.5^3}{6}$. The next term is $\frac{0.5^5}{120} \approx 0.00026$, so the error is smaller than that.

! In the Lagrange formula use the derivative with the number $n + 1$, not $n$.
## 10.4
Learn four series:

$$\frac{1}{1 - x} = \sum_{n=0}^{\infty} x^n \quad (|x| < 1) \qquad e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!}$$

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots \qquad \cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$$

Get new ones by substitution, multiplication, differentiation or integration, term by term.

**Interval of convergence.** Use the ratio test to find the radius $R$. Then test both endpoints separately.

? $\sum \frac{(x - 1)^n}{n \cdot 2^n}$: the ratio gives $\frac{|x - 1|}{2} < 1$, so $-1 < x < 3$. At $x = -1$ it is an alternating series and converges. At $x = 3$ it is $\sum \frac{1}{n}$ and diverges. The interval is $[-1, 3)$.

! The radius does not change when you differentiate or integrate a series, but the endpoints can.
