## 1.1
TMUA has no calculator and no formula sheet, so look for the shortest way: a substitution, a square, a graph.

$$D = b^2 - 4ac \qquad x_1 + x_2 = -\frac{b}{a} \qquad x_1x_2 = \frac{c}{a}$$

- $ax^2 + bx + c > 0$ for all $x$: $a > 0$ **and** $D < 0$.
- Remainder theorem: $f(x)$ divided by $(x - p)$ leaves the remainder $f(p)$. If $f(p) = 0$, then $(x - p)$ is a factor.
- $a^{2x} + pa^x + q$: put $t = a^x$ and remember that $t > 0$.
- $\log_a b + \log_a c = \log_a bc$ and $\log_{a^n} b = \frac{1}{n}\log_a b$.

? The least value of $4^x - 6 \cdot 2^x + 11$: with $t = 2^x$ it is $(t - 3)^2 + 2$, so the answer is 2. It is reached, because $t = 3$ is possible.

! After a substitution check which values the new letter can take. For $4^x + 6 \cdot 2^x + 11$ the lowest point of the parabola is at $t = -3$, and that is impossible.
## 1.2
| Sequence | Term | Sum |
|---|---|---|
| arithmetic | $a + (n - 1)d$ | $\frac{n}{2}(2a + (n - 1)d)$ |
| geometric | $ar^{n - 1}$ | $\frac{a(1 - r^n)}{1 - r}$, and $\frac{a}{1 - r}$ to infinity for $-1 < r < 1$ |

- Given $S_n$: the term is $S_n - S_{n - 1}$.
- A rule such as $u_{n+1} = \frac{1}{1 - u_n}$ can repeat. Write the first few terms and look for the period.
- $(1 + x)^n = 1 + nx + \frac{n(n - 1)}{2}x^2 + \ldots$

? $\frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \ldots + \frac{1}{9 \cdot 10}$: each term is a difference $\frac{1}{r} - \frac{1}{r + 1}$, so almost everything cancels and $\frac{9}{10}$ is left.

! The sum to infinity of the squares has the ratio $r^2$ and the first term $a^2$.
## 1.3
$$\sin^2 x + \cos^2 x = 1 \qquad \tan x = \frac{\sin x}{\cos x}$$

| Angle | $30^\circ$ | $45^\circ$ | $60^\circ$ |
|---|---|---|---|
| sin | $\frac{1}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ |
| cos | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ |
| tan | $\frac{\sqrt{3}}{3}$ | 1 | $\sqrt{3}$ |

- To count the solutions of $\sin 3x = a$, first find the interval of $3x$, then count on the graph.
- With $\sin^2 x$ and $\cos x$ together, change the square and solve a quadratic equation.
- A sector has the area $\frac{1}{2}r^2\theta$, a triangle $\frac{1}{2}ab\sin C$. The angle $\theta$ is in radians.

? The greatest value of $\sin^2 x + 2\cos x$: with $u = \cos x$ it is $2 - (u - 1)^2$, so it is 2 at $u = 1$.

! $\sin C = \frac{3}{5}$ gives two angles: one acute and one obtuse. Check both.
## 1.4
$$(x^n)' = nx^{n - 1} \qquad \int x^n\,dx = \frac{x^{n + 1}}{n + 1} + C$$

- $f'(x) > 0$: the function grows. $f'(x) = 0$ with a change of sign: a maximum or a minimum.
- A cubic equation $f(x) = k$ has three solutions when $k$ is between the local minimum and the local maximum of $f$.
- The area between two curves is the integral of the upper one minus the lower one.
- The trapezium rule gives too much when the curve bends up, and too little when it bends down.

? $f(x) = 3x^2 + 2\int_0^1 f(t)\,dt$. The integral is a number, call it $I$. Integrate both sides from 0 to 1: $I = 1 + 2I$, so $I = -1$ and $f(x) = 3x^2 - 2$.

! An integral below the axis is negative. For a total area, split at the zeros and add the sizes.
## 1.5
| Change | New equation |
|---|---|
| move by $a$ to the right | $y = f(x - a)$ |
| move by $b$ up | $y = f(x) + b$ |
| stretch by $k$ along the $x$-axis | $y = f\left(\frac{x}{k}\right)$ |
| stretch by $k$ along the $y$-axis | $y = kf(x)$ |
| mirror in the $x$-axis, in the $y$-axis | $y = -f(x)$, $y = f(-x)$ |

- The order matters: each change acts on the letter $x$ itself, not on the whole bracket.
- A circle: complete the squares to get $(x - a)^2 + (y - b)^2 = r^2$.
- Line and circle: compare the distance from the center with the radius.

? $\sin x = \frac{x}{10}$: the line stays between $-1$ and 1 only for $|x| \le 10$. Draw both graphs there and count the common points.

! At a squared factor $(x - a)^2$ the graph touches the axis and turns back. At a simple factor it crosses.
## 2.1
| Statement | Negation |
|---|---|
| every A is B | there is an A that is not B |
| there is an A that is B | no A is B |
| P and Q | not P, or not Q |
| P or Q | not P, and not Q |
| if P, then Q | P is true, and Q is false |

From “if P, then Q” we can make:

- the **converse**: if Q, then P. It can be false even when the statement is true.
- the **contrapositive**: if not Q, then not P. It is always true together with the statement.

? “If it rains, the match is cancelled.” The match was not cancelled, so it did not rain. But if the match was cancelled, we do not know if it rained.

! “For every $x$ there is a greater $y$” is true: take $y = x + 1$. “There is a $y$ that is greater than every $x$” is false. The order of the words changes the meaning.
## 2.2
| Words | Meaning |
|---|---|
| P is **sufficient** for Q | if P, then Q |
| P is **necessary** for Q | if Q, then P |
| P only if Q | if P, then Q |
| P if Q | if Q, then P |
| P if and only if Q | both |

- Draw the two sets on a number line. If the set of P lies inside the set of Q, then P is sufficient. If it covers the set of Q, then P is necessary.
- To show “not sufficient”, give one case where P is true and Q is false.

? $x > 5$ is sufficient for $x^2 > 25$. It is not necessary, because $x = -6$ also fits.

! Check both directions every time. One true direction does not say anything about the other.
## 2.3
Most wrong proofs have one of these mistakes:

- dividing by something that can be zero, so a solution is lost
- multiplying an inequality by something that can be negative
- $\sqrt{x^2} = x$ in place of $|x|$
- squaring and not checking the solutions
- $\sin A = \sin B$, so $A = B$
- one letter for two different numbers
- a few examples in place of a proof
- starting from what must be proved

? $x^2 = 5x$, so $x = 5$. The division by $x$ has lost the solution $x = 0$.

! Ask about every line: does it follow from the line above **for all** values? Even when the answer is correct, the argument can be wrong.
## 2.4
| Method | How it works |
|---|---|
| direct | from known facts to the result |
| by cases | split all possibilities into groups and check each |
| by contradiction | suppose the negation and come to something impossible |
| by the contrapositive | prove “if not Q, then not P” |
| counterexample | one case is enough to show that a general statement is false |

- Even numbers are $2k$, odd numbers are $2k + 1$. Two different numbers need two letters.
- To study squares and remainders by 3, check $n = 3k$, $3k + 1$, $3k + 2$.

? Is $n^2 + n + 41$ always prime? It is for $n$ from 1 to 39. But for $n = 40$ it is $40 \cdot 41 + 41 = 41^2$.

! A counterexample must make the first part true and the second one false. A case where the first part is false shows nothing.
