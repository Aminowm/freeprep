## 1.1
The average rate of change of $f$ on $[a, b]$ is the slope of the line through two points of the graph:

$$\frac{f(b) - f(a)}{b - a}$$

| The rate of change is | The graph is |
|---|---|
| positive | increasing |
| negative | decreasing |
| increasing | concave up |
| decreasing | concave down |

For equal steps in $x$: a linear function has constant first differences, a quadratic function constant second differences, a cubic function constant third differences.

? $f(1) = 3$, $f(2) = 7$, $f(3) = 13$. The differences are 4 and 6. They grow, so the graph is concave up.

! Put the units in your answer: units of $f$ **per** unit of $x$.
## 1.2
If $p(a) = 0$, then $(x - a)$ is a factor of $p(x)$.

- Zero with an **odd** multiplicity: the graph crosses the $x$-axis.
- Zero with an **even** multiplicity: the graph touches the axis and turns back.
- A polynomial of degree $n$ has exactly $n$ complex zeros, counted with multiplicity.
- With real coefficients, $a + bi$ comes together with $a - bi$.

**Even function:** $f(-x) = f(x)$, symmetric about the $y$-axis. **Odd function:** $f(-x) = -f(x)$, symmetric about the origin.

? $(x + 1)(x - 3)^2 > 0$. The sign changes only at $-1$. The solution is $x > -1$, $x \ne 3$.

! To solve an inequality, do not divide by an expression with $x$. Mark the zeros and check the signs.
## 1.3
Only the term with the highest power decides what happens far to the left and to the right.

| Leading term | $x \to -\infty$ | $x \to \infty$ |
|---|---|---|
| even degree, $a > 0$ | $\infty$ | $\infty$ |
| even degree, $a < 0$ | $-\infty$ | $-\infty$ |
| odd degree, $a > 0$ | $-\infty$ | $\infty$ |
| odd degree, $a < 0$ | $\infty$ | $-\infty$ |

For a rational function compare the degrees. Top smaller: $y = 0$. Equal: the quotient of the leading coefficients. Top larger by 1: a slant asymptote, found by division.

? $\lim_{x \to -\infty} (5x^2 - 2x^3) = \infty$, because $-2x^3$ is positive for negative $x$.

! On the exam write limits: $\lim_{x \to \infty} f(x) = -\infty$. “It goes down” is not enough.
## 1.4
Factor the top and the bottom first.

- The factor is only in the top: a **zero**.
- The factor is only in the bottom: a **vertical asymptote**.
- The factor is in both and cancels: a **hole**. Put $x$ into the simplified function to get its height.

? $r(x) = \frac{(x - 2)(x + 1)}{(x - 2)(x - 5)}$ has a hole at $x = 2$ with the height $\frac{3}{-3} = -1$, a zero at $x = -1$ and an asymptote $x = 5$.

Near an asymptote check the sign on each side: $\lim_{x \to 5^+} r(x) = \infty$, $\lim_{x \to 5^-} r(x) = -\infty$.

! If the factor is repeated more times in the bottom than in the top, there is an asymptote and not a hole.
## 2.1
**Arithmetic:** equal differences. $a_n = a_k + d(n - k)$. It behaves like a linear function.

**Geometric:** equal ratios. $g_n = g_k \cdot r^{n - k}$. It behaves like an exponential function.

You can start from any known term, not only from the first one.

? $g_2 = 6$, $g_5 = 48$: $r^3 = 8$, $r = 2$, $g_n = 6 \cdot 2^{n - 2}$.

! A sequence is a set of separate points. Do not connect them with a line.
## 2.2
$$f(x) = ab^x$$

$a$ is the value at $x = 0$. $b > 1$ means growth, $0 < b < 1$ means decay. Over equal steps in $x$, the values are multiplied by the same number.

- Growth of 4% per year: $b = 1.04$. Loss of 4%: $b = 0.96$.
- The amount doubles every 5 hours: $a \cdot 2^{t/5}$.
- $b^{x + c} = b^c \cdot b^x$ is a vertical stretch. $b^{kx} = (b^k)^x$ changes the base.

? The graph goes through $(1, 6)$ and $(3, 54)$: $b^2 = 9$, $b = 3$, $a = 2$.

! An exponential graph with $a > 0$ is always concave up, in growth and in decay.
## 2.3
$\log_b c = a$ means $b^a = c$. The argument $c$ must be positive.

$$\log_b (xy) = \log_b x + \log_b y \qquad \log_b \frac{x}{y} = \log_b x - \log_b y \qquad \log_b x^n = n\log_b x$$

Change of base: $\log_b x = \frac{\ln x}{\ln b}$.

? $\log_2 x + \log_2 (x - 2) = 3$: $x(x - 2) = 8$, $x = 4$ or $x = -2$. Only $x = 4$ is allowed.

! Always check the solutions in the original equation. And $\log_b (x + y)$ has no formula.
## 2.4
The inverse function swaps the input and the output: $f(a) = b$ means $f^{-1}(b) = a$. The graphs are mirror images in the line $y = x$.

To find a formula: write $y = f(x)$, solve for $x$, swap the letters. The domain of $f^{-1}$ is the range of $f$.

$b^x$ and $\log_b x$ are inverses, so $\log_b (b^x) = x$ and $b^{\log_b x} = x$.

**Composition.** $f(g(x))$: first $g$, then $f$.

? $f(x) = 2 \cdot 3^x - 4$. $y + 4 = 2 \cdot 3^x$, so $f^{-1}(x) = \log_3 \frac{x + 4}{2}$.

! $f^{-1}(x)$ is not $\frac{1}{f(x)}$. A function has an inverse only if no value is repeated.
## 2.5
On a **semi-log plot** the vertical axis is logarithmic. Equal distances on it mean equal **ratios**.

If $y = ab^x$, then

$$\log_{10} y = \log_{10} a + x\log_{10} b$$

This is a line with the slope $\log_{10} b$ and the intercept $\log_{10} a$. So exponential data look linear on a semi-log plot.

? The line $\log_{10} y = 2 + 0.3x$ means $y = 100 \cdot (10^{0.3})^x \approx 100 \cdot 2^x$.

**Residual** = observed value $-$ predicted value. If the residuals have no pattern, the model is suitable.

! The height on the line is $\log_{10} y$, not $y$. Go back with a power of 10.
## 3.1
On a circle with the radius $r$, the angle $\theta$ gives the point $(r\cos\theta, r\sin\theta)$.

| $\theta$ | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ |
|---|---|---|---|---|---|
| $\sin\theta$ | $0$ | $\frac{1}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ | $1$ |
| $\cos\theta$ | $1$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ | $0$ |

Sine is positive in quadrants I and II, cosine in I and IV, tangent in I and III.

The graphs of sine and cosine are concave down above the midline and concave up below it.

? $\cos\frac{2\pi}{3} = -\cos\frac{\pi}{3} = -\frac{1}{2}$.

! Check that your calculator is in radian mode. On this exam it must be.
## 3.2
$$f(x) = a\sin(b(x + c)) + d$$

- amplitude $|a|$ = (maximum $-$ minimum) : 2
- midline $y = d$ = (maximum $+$ minimum) : 2
- period $\frac{2\pi}{b}$
- shift: $c$ units to the left if $c > 0$

Start at a maximum: use cosine. Start at a minimum: $-$cosine. Start on the midline going up: sine.

? Between 2 m and 10 m, period 12 h, highest at $t = 0$: $h(t) = 4\cos\left(\frac{\pi}{6}t\right) + 6$.

! From a maximum to the next minimum is only **half** a period. And take out $b$ before you read the shift.
## 3.3
$$\tan\theta = \frac{\sin\theta}{\cos\theta} \quad \sec\theta = \frac{1}{\cos\theta} \quad \csc\theta = \frac{1}{\sin\theta} \quad \cot\theta = \frac{\cos\theta}{\sin\theta}$$

- The period of tangent and cotangent is $\pi$. The period of secant and cosecant is $2\pi$.
- Tangent and secant have vertical asymptotes where $\cos\theta = 0$, cotangent and cosecant where $\sin\theta = 0$.
- $\tan\theta$ is the slope of the terminal ray.

$$\sin^2\theta + \cos^2\theta = 1 \qquad 1 + \tan^2\theta = \sec^2\theta \qquad 1 + \cot^2\theta = \csc^2\theta$$

? $\sec\theta - \sin\theta\tan\theta = \frac{1 - \sin^2\theta}{\cos\theta} = \cos\theta$.

! If you do not see the way, write everything with sine and cosine.
## 3.4
1. Get $\sin$, $\cos$ or $\tan$ alone.
2. Find all angles in one full turn on the unit circle.
3. Add $2\pi n$ (for tangent $\pi n$) if all solutions are needed.

The inverse functions give only one angle: $\arcsin$ from $-\frac{\pi}{2}$ to $\frac{\pi}{2}$, $\arccos$ from $0$ to $\pi$, $\arctan$ between $-\frac{\pi}{2}$ and $\frac{\pi}{2}$.

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta \qquad \cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$$

? $2\sin\theta + 1 = 0$ on $[0, 2\pi)$: $\sin\theta = -\frac{1}{2}$, so $\theta = \frac{7\pi}{6}$ or $\theta = \frac{11\pi}{6}$.

! Do not divide by $\sin\theta$ or $\cos\theta$: you lose solutions. Factor instead.
## 3.5
$$x = r\cos\theta \qquad y = r\sin\theta \qquad r^2 = x^2 + y^2$$

One point has many names: $(r, \theta)$, $(r, \theta + 2\pi)$ and $(-r, \theta + \pi)$ are the same.

- $r = a$: a circle about the origin.
- $r = 2a\cos\theta$ and $r = 2a\sin\theta$: circles through the origin.
- $r = a\cos n\theta$: a rose with $n$ petals for odd $n$ and $2n$ petals for even $n$.

The distance from the origin is $|r|$. If $r$ is positive and increasing, or negative and decreasing, the point moves away from the origin.

? $(-1, \sqrt{3})$: $r = 2$, the point is in quadrant II, so $\theta = \frac{2\pi}{3}$.

! Look at the quadrant before you write the angle. $\arctan\frac{y}{x}$ alone can give the wrong one.
## 4.1
The position depends on time: $(x(t), y(t))$. Each coordinate is an ordinary function.

- $x(t)$ increasing: the point moves to the right. $y(t)$ increasing: it moves up.
- The highest point of the path is the maximum of $y(t)$.
- From $(x_1, y_1)$ to $(x_2, y_2)$ for $0 \le t \le 1$: $x = x_1 + (x_2 - x_1)t$, $y = y_1 + (y_2 - y_1)t$.
- A circle with the center $(h, k)$: $x = h + r\cos t$, $y = k + r\sin t$.

? $x = t - 1$, $y = t^2$: $t = x + 1$, so the path is $y = (x + 1)^2$.

! This unit is taught in many schools but is not on the AP Exam.
## 4.2
The vector from $P$ to $Q$ has the components $\langle x_Q - x_P, y_Q - y_P \rangle$.

- Length: $|\vec{v}| = \sqrt{a^2 + b^2}$.
- Unit vector: $\frac{\vec{v}}{|\vec{v}|}$.
- Dot product: $\vec{u} \cdot \vec{v} = a_1 b_1 + a_2 b_2 = |\vec{u}||\vec{v}|\cos\theta$.
- Perpendicular vectors have the dot product 0.

? $\langle 3, 4 \rangle$ has the length 5. Its unit vector is $\langle \frac{3}{5}, \frac{4}{5} \rangle$.

! The dot product is a number, not a vector.
## 4.3
Each entry of $AB$ is a row of $A$ times a column of $B$. The number of columns of $A$ must equal the number of rows of $B$.

$$\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc \qquad \begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

If the determinant is 0, there is no inverse. $|\det|$ is the area of the parallelogram built on the two rows (or columns).

? $\det\begin{bmatrix} 3 & 1 \\ 4 & 2 \end{bmatrix} = 6 - 4 = 2$.

! In general $AB \ne BA$.
## 4.4
A linear transformation is multiplication by a matrix. Its columns are the images of $\langle 1, 0 \rangle$ and $\langle 0, 1 \rangle$.

- Rotation by $\theta$ counterclockwise: $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$.
- First $A$, then $B$: the matrix is $BA$.
- Areas are multiplied by $|\det|$.
- The inverse matrix goes back.

A **transition matrix** shows which part of each group stays or moves in one step. The next state is the matrix times the present state.

? $\langle 1, 0 \rangle \to \langle 2, 1 \rangle$ and $\langle 0, 1 \rangle \to \langle -1, 3 \rangle$: the matrix is $\begin{bmatrix} 2 & -1 \\ 1 & 3 \end{bmatrix}$.

! Write the images as columns, not as rows.
