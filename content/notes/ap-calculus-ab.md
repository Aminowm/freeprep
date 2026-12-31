## 1.1
$\lim_{x \to a} f(x) = L$ means that $f(x)$ comes as close to $L$ as we like when $x$ is close to $a$. The value $f(a)$ itself does not matter.

The two-sided limit exists only if both one-sided limits exist and are equal:

$$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L$$

! A hole in the graph does not destroy a limit. A jump does.
## 1.2
Try direct substitution first. If you get $\frac{0}{0}$, simplify and try again.

- Factor and cancel.
- Multiply by the conjugate if there is a square root.
- Combine fractions inside a fraction.

? $\lim_{x \to 4} \frac{\sqrt{x} - 2}{x - 4} = \lim_{x \to 4} \frac{1}{\sqrt{x} + 2} = \frac{1}{4}$.

! $\frac{0}{0}$ is not an answer. It means that there is more work to do.
## 1.3
$$\lim_{x \to 0} \frac{\sin x}{x} = 1 \qquad \lim_{x \to 0} \frac{1 - \cos x}{x} = 0$$

Make the angle and the denominator the same: $\frac{\sin 5x}{x} = 5 \cdot \frac{\sin 5x}{5x} \to 5$.

**Squeeze theorem.** If $g(x) \le f(x) \le h(x)$ near $a$, and $g$ and $h$ both approach $L$, then $f$ approaches $L$.

? $-x^2 \le x^2 \sin\frac{1}{x} \le x^2$, so $\lim_{x \to 0} x^2 \sin\frac{1}{x} = 0$.
## 1.4
$f$ is continuous at $a$ when three things are true: $f(a)$ exists, $\lim_{x \to a} f(x)$ exists, and they are equal.

**Intermediate value theorem.** If $f$ is continuous on $[a, b]$ and $N$ is between $f(a)$ and $f(b)$, then $f(c) = N$ for some $c$ in $(a, b)$.

? $f$ is continuous, $f(1) = -2$, $f(3) = 5$. Then $f$ has a zero between 1 and 3.

! On the exam, always write that $f$ is continuous before you use the theorem.
## 1.5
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
## 2.3
$$(fg)' = f'g + fg' \qquad \left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}$$

? $\left(\frac{x^2}{x + 1}\right)' = \frac{2x(x + 1) - x^2}{(x + 1)^2} = \frac{x^2 + 2x}{(x + 1)^2}$.

! $(fg)'$ is not $f'g'$. In the quotient rule the order matters: start with the derivative of the top.
## 2.4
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
## 3.4
The second derivative is the derivative of the derivative: $f''$, $y''$ or $\frac{d^2y}{dx^2}$. It shows how fast the slope changes.

In motion: position, then velocity, then acceleration.

! In an implicit problem, replace $\frac{dy}{dx}$ with its expression after you differentiate again.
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
Near $a$, the curve is close to its tangent line:

$$f(x) \approx f(a) + f'(a)(x - a)$$

? $\sqrt{26} \approx 5 + \frac{1}{10} \cdot 1 = 5.1$.

If $f'' > 0$, the curve lies above its tangent, so the approximation is too small. If $f'' < 0$, it is too large.
## 4.4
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
## 5.3
$f'' > 0$: concave up. $f'' < 0$: concave down. A **point of inflection** is where concavity changes.

**Second derivative test.** If $f'(c) = 0$ and $f''(c) > 0$, there is a local minimum at $c$. If $f''(c) < 0$, a local maximum.

! $f''(c) = 0$ is not enough for an inflection point. Check that the sign changes.
## 5.4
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
## 6.3
$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \ (n \ne -1) \qquad \int \frac{1}{x}\,dx = \ln|x| + C \qquad \int e^x\,dx = e^x + C$$
$$\int \cos x\,dx = \sin x + C \qquad \int \sin x\,dx = -\cos x + C \qquad \int \sec^2 x\,dx = \tan x + C$$

! Check by differentiating your answer. Do not forget $C$.
## 6.4
Use substitution when you see a function and its derivative together.

? $\int x e^{x^2}\,dx$: let $u = x^2$, $du = 2x\,dx$. The integral becomes $\frac{1}{2}\int e^u\,du = \frac{1}{2}e^{x^2} + C$.

! In a definite integral, change the limits to values of $u$, or go back to $x$ before you substitute.
## 7.1
A slope field draws the slope $\frac{dy}{dx}$ at many points. To match an equation, check simple places:

- where the slopes are 0
- whether slopes depend only on $x$ (columns look the same) or only on $y$ (rows look the same)

To test a solution, put $y$ and $y'$ into the equation.
## 7.2
1. Put all $y$ with $dy$ and all $x$ with $dx$.
2. Integrate both sides, with $+C$ on one side.
3. Use the starting point to find $C$.
4. Solve for $y$.

? $\frac{dy}{dx} = \frac{x}{y}$, $y(0) = 2$: $\frac{y^2}{2} = \frac{x^2}{2} + 2$, so $y = \sqrt{x^2 + 4}$.

! On the exam, no separation means no points for the whole problem.
## 7.3
If a rate is proportional to the amount:

$$\frac{dy}{dt} = ky \quad \Rightarrow \quad y = y_0 e^{kt}$$

Doubling time: $\frac{\ln 2}{k}$. Half-life: $\frac{\ln 2}{|k|}$ with $k < 0$.

? If an amount doubles in 6 hours, $k = \frac{\ln 2}{6}$.
## 8.1
$$f_{\text{avg}} = \frac{1}{b - a}\int_a^b f(x)\,dx$$

It is the height of a rectangle with the same area.

! The average value of $f$ is not the average rate of change of $f$, which is $\frac{f(b) - f(a)}{b - a}$.
## 8.2
$$\text{displacement} = \int_a^b v(t)\,dt \qquad \text{total distance} = \int_a^b |v(t)|\,dt$$

$$s(b) = s(a) + \int_a^b v(t)\,dt$$

! For the distance, find where $v = 0$ and split the integral there.
## 8.3
$$A = \int_a^b (\text{top} - \text{bottom})\,dx$$

Find where the curves meet to get the limits. If they cross, split the integral. Sometimes it is easier to integrate with respect to $y$: right minus left.

! If your area is negative, you subtracted in the wrong order.
## 8.4
**Disks:** $V = \pi\int_a^b [R(x)]^2\,dx$

**Washers:** $V = \pi\int_a^b \left([R(x)]^2 - [r(x)]^2\right)dx$

**Known cross sections:** $V = \int_a^b A(x)\,dx$, where $A$ is the area of the slice. For squares, $A = (\text{top} - \text{bottom})^2$.

! Square each radius separately. $R^2 - r^2$ is not $(R - r)^2$.
