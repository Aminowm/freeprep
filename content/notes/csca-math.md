## 1.1
$A \cap B$ contains the common elements, $A \cup B$ contains everything from both sets, and $\complement_U A$ contains the elements of $U$ that are not in $A$.

A set with $n$ elements has $2^n$ subsets and $2^n - 1$ proper subsets.

? $A = \{x \mid x^2 < 9\} = (-3, 3)$ and $B = \{0, 2, 4\}$. Then $A \cap B = \{0, 2\}$.

! The empty set is a subset of every set. If $A \subseteq B$ and $A$ depends on a parameter, check the case $A = \varnothing$.
## 1.2
**Quadratic inequality.** Find the roots, then look at the parabola. With $a > 0$, the expression is negative between the roots and positive outside.

**Rational inequality.** Move everything to one side and study the signs. Never multiply by an expression with an unknown sign.

**Inequality of means** for $a, b > 0$:

$$a + b \ge 2\sqrt{ab}$$

with equality when $a = b$.

! For the inequality of means, check three things: the numbers are positive, the product (or sum) is constant, and equality is possible.
## 2.1
**Domain.** The denominator is not 0, the expression under an even root is $\ge 0$, and the argument of a logarithm is $> 0$.

**Even** function: $f(-x) = f(x)$, symmetric about the $y$-axis. **Odd** function: $f(-x) = -f(x)$, symmetric about the origin. If an odd function is defined at 0, then $f(0) = 0$.

**Period.** $f(x + T) = f(x)$.

? $f(x) = x^2 - 2ax$ increases on $[a, +\infty)$.

! If the domain is not symmetric about 0, the function is neither odd nor even.
## 2.2
$$a^m a^n = a^{m+n} \qquad \log_a(MN) = \log_a M + \log_a N \qquad \log_a M^n = n\log_a M \qquad \log_a b = \frac{\log_c b}{\log_c a}$$

If $a > 1$, both $a^x$ and $\log_a x$ increase. If $0 < a < 1$, both decrease. $\lg$ means base 10 and $\ln$ means base $e$.

To compare numbers, compare them with 0 and 1 first.

! $\log_a(M + N)$ is not $\log_a M + \log_a N$.
## 2.3
$$\sin^2\alpha + \cos^2\alpha = 1 \qquad \tan\alpha = \frac{\sin\alpha}{\cos\alpha} \qquad \sin 2\alpha = 2\sin\alpha\cos\alpha \qquad \cos 2\alpha = 1 - 2\sin^2\alpha$$

For $y = A\sin(\omega x + \varphi)$, the largest value is $|A|$ and the period is $\frac{2\pi}{|\omega|}$.

**Triangles:** $\frac{a}{\sin A} = \frac{b}{\sin B} = 2R$ and $a^2 = b^2 + c^2 - 2bc\cos A$.

! Decide the sign from the quadrant. In the second quadrant, sine is positive and cosine is negative.
## 2.4
| | Arithmetic | Geometric |
|---|---|---|
| Term | $a_n = a_1 + (n-1)d$ | $a_n = a_1q^{n-1}$ |
| Sum | $S_n = \frac{n(a_1 + a_n)}{2}$ | $S_n = \frac{a_1(1 - q^n)}{1 - q}$, $q \ne 1$ |

If $m + n = p + q$, then $a_m + a_n = a_p + a_q$ in an arithmetic sequence, and $a_ma_n = a_pa_q$ in a geometric one.

! From $S_n$ you get $a_n = S_n - S_{n-1}$ only for $n \ge 2$. Check $a_1 = S_1$ separately.
## 2.5
$$(x^n)' = nx^{n-1} \quad (\sin x)' = \cos x \quad (e^x)' = e^x \quad (\ln x)' = \frac{1}{x} \quad (uv)' = u'v + uv'$$

The slope of the tangent at $x_0$ is $f'(x_0)$. Where $f' > 0$ the function increases. At a local extremum, $f'$ changes sign.

For the largest value on $[a, b]$, compare the values at the critical points and at the ends.

? $f(x) = x^3 - 3x$: $f' = 3(x-1)(x+1)$, a maximum at $-1$ and a minimum at $1$.
## 3.1
Slope: $k = \frac{y_2 - y_1}{x_2 - x_1} = \tan\alpha$. Parallel: $k_1 = k_2$. Perpendicular: $k_1k_2 = -1$.

Distance from $(x_0, y_0)$ to $Ax + By + C = 0$:

$$d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$$

Circle: $(x - a)^2 + (y - b)^2 = r^2$. A line cuts the circle if $d < r$, touches it if $d = r$ and misses it if $d > r$. The length of a chord is $2\sqrt{r^2 - d^2}$.
## 3.2
| Curve | Equation | Relation | Eccentricity |
|---|---|---|---|
| Ellipse | $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ | $c^2 = a^2 - b^2$ | $e = \frac{c}{a} < 1$ |
| Hyperbola | $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ | $c^2 = a^2 + b^2$ | $e = \frac{c}{a} > 1$ |
| Parabola | $y^2 = 2px$ | focus $\left(\frac{p}{2}, 0\right)$ | $1$ |

For a point on the ellipse, the distances to the foci add up to $2a$. The asymptotes of the hyperbola are $y = \pm\frac{b}{a}x$.

! In an ellipse the larger denominator is $a^2$, even if it is under $y^2$.
## 3.3
For $\vec a = (x_1, y_1)$ and $\vec b = (x_2, y_2)$:

$$\vec a \cdot \vec b = x_1x_2 + y_1y_2 = |\vec a||\vec b|\cos\theta \qquad |\vec a| = \sqrt{x_1^2 + y_1^2}$$

Perpendicular: $x_1x_2 + y_1y_2 = 0$. Parallel: $x_1y_2 = x_2y_1$.

$$|\vec a - \vec b|^2 = |\vec a|^2 - 2\vec a \cdot \vec b + |\vec b|^2$$
## 3.4
$z = a + bi$ with $i^2 = -1$. The conjugate is $\bar z = a - bi$, the modulus is $|z| = \sqrt{a^2 + b^2}$, and $z\bar z = |z|^2$.

To divide, multiply the top and the bottom by the conjugate of the bottom:

$$\frac{1}{1 + i} = \frac{1 - i}{2}$$

Powers of $i$ repeat with period 4: $i, -1, -i, 1$.

! The imaginary part of $3 - 2i$ is $-2$, not $-2i$.
## 3.5
$$V_{\text{prism}} = Sh \quad V_{\text{pyramid}} = \tfrac{1}{3}Sh \quad V_{\text{sphere}} = \tfrac{4}{3}\pi R^3 \quad S_{\text{sphere}} = 4\pi R^2 \quad S_{\text{cone, side}} = \pi rl$$

A box with edges $a, b, c$ has a circumscribed sphere with $2R = \sqrt{a^2 + b^2 + c^2}$. The inscribed sphere of a cube has $r = \frac{a}{2}$.

! In a cone, the height, the radius and the slant height form a right triangle: $l^2 = r^2 + h^2$.
## 4.1
$$P(A) = \frac{m}{n} \qquad P(\bar A) = 1 - P(A)$$

Arrangements (order matters): $A_n^k = \frac{n!}{(n-k)!}$. Combinations (order does not matter): $C_n^k = \frac{n!}{k!(n-k)!}$.

Binomial theorem: the general term of $(a + b)^n$ is $C_n^k a^{n-k}b^k$.

? For “at least one”, count the opposite: $1 - P(\text{none})$.
## 4.2
$$\bar x = \frac{x_1 + \dots + x_n}{n} \qquad s^2 = \frac{(x_1 - \bar x)^2 + \dots + (x_n - \bar x)^2}{n}$$

If every value becomes $ax + b$, the mean becomes $a\bar x + b$ and the variance becomes $a^2s^2$.

! The standard deviation is the square root of the variance. Read which one the question asks for.
## 4.3
A normal distribution $N(\mu, \sigma^2)$ is symmetric about $\mu$, so $P(X < \mu) = 0.5$ and

$$P(X > \mu + k) = P(X < \mu - k)$$

About 68% of values lie within $\sigma$ of the mean, 95% within $2\sigma$ and 99.7% within $3\sigma$.

? $N(5, \sigma^2)$ and $P(X > 8) = 0.1$. Then $P(2 < X < 8) = 1 - 0.2 = 0.8$.
