## 1.1
Describe a distribution in four words: **shape, center, spread, unusual values**. Always name the variable and its units.

| Measure | Resistant to outliers? |
|---|---|
| median, IQR | yes |
| mean, standard deviation, range | no |

- Long tail to the right: the mean is greater than the median.
- Long tail to the left: the mean is less than the median.
- **Outlier rule:** below $Q_1 - 1.5 \cdot \text{IQR}$ or above $Q_3 + 1.5 \cdot \text{IQR}$.
- Add $b$ to every value: the mean grows by $b$, the spread does not change.
- Multiply every value by $a$: the mean is multiplied by $a$, the standard deviation by $|a|$.

? $Q_1 = 20$, $Q_3 = 32$. $\text{IQR} = 12$, $1.5 \cdot 12 = 18$. Outliers are below 2 or above 50.

! When you compare two groups, use words like “greater than”. Two separate lists of numbers are not a comparison.
## 1.2
The **z-score** counts standard deviations from the mean:

$$z = \frac{x - \mu}{\sigma}$$

**The 68–95–99.7 rule:** in a normal distribution about 68% of the values lie within $1\sigma$ of the mean, 95% within $2\sigma$, 99.7% within $3\sigma$.

- Find a probability: value → $z$ → area under the curve.
- Find a value: percentile → $z$ → $x = \mu + z\sigma$.

? Masses are normal with $\mu = 500$, $\sigma = 4$. $P(X > 506)$: $z = 1.5$, the area to the right is about 0.0668.

! Draw the curve and shade the area first. Then you will not mix up the left and the right side.
## 1.3
A **parameter** describes the population, a **statistic** describes the sample.

| Method | How it works |
|---|---|
| Simple random | every group of $n$ has the same chance |
| Stratified | groups of similar individuals, some from **each** group |
| Cluster | mixed groups, **everyone** in a few chosen groups |
| Systematic | a random start, then every $k$th |

**Bias** is an error in one direction:

- **Undercoverage:** a part of the population cannot be chosen.
- **Nonresponse:** chosen people do not answer.
- **Response bias:** the question or the interviewer changes the answers.
- **Voluntary response:** people choose themselves.

? A poll on a website is voluntary response. People with strong opinions answer more often.

! A larger sample does not remove bias. It only makes the random variation smaller.
## 1.4
In an **experiment** the researcher gives the treatments. In an **observational study** the researcher only watches.

Four parts of a good experiment: **comparison, random assignment, enough units, control** of other variables.

- **Blocks:** put similar units together and assign the treatments at random inside each block. This reduces variation.
- **Confounding:** another variable is mixed with the treatment.
- **Placebo and blinding:** expectations do not change the result.

| | Random assignment | No random assignment |
|---|---|---|
| **Random sample** | cause, for the population | association, for the population |
| **No random sample** | cause, for units like these | association, for units like these |

? 60 volunteers get numbers from 1 to 60. A computer chooses 30 different numbers for treatment A, and the others get B.

! Random **assignment** is for a cause. Random **selection** is for the population. Do not mix them up.
## 2.1
$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

- **Independent:** $P(A \cap B) = P(A) \cdot P(B)$, or $P(A \mid B) = P(A)$.
- **Mutually exclusive:** $P(A \cap B) = 0$.
- At least one: $1 - P(\text{none})$.

? 2% of parts are bad. A scanner marks 90% of the bad ones and 5% of the good ones. Marked: $0.02 \cdot 0.9 + 0.98 \cdot 0.05 = 0.067$. A marked part is bad with the probability $\frac{0.018}{0.067} \approx 0.27$.

! Mutually exclusive events with positive probabilities are never independent: if one happens, the other cannot.
## 2.2
$$\mu = \sum x \cdot P(x) \qquad \sigma^2 = \sum (x - \mu)^2 \cdot P(x)$$

| New variable | Mean | Standard deviation |
|---|---|---|
| $aX + b$ | $a\mu + b$ | $\lvert a \rvert\sigma$ |
| $X + Y$ | $\mu_X + \mu_Y$ | $\sqrt{\sigma_X^2 + \sigma_Y^2}$ |
| $X - Y$ | $\mu_X - \mu_Y$ | $\sqrt{\sigma_X^2 + \sigma_Y^2}$ |

The last two standard deviations are for **independent** variables.

? $\sigma_X = 3$, $\sigma_Y = 4$. For $X - Y$: $\sqrt{9 + 16} = 5$.

! Variances add, standard deviations do not. They add even for a difference.
## 2.3
A variable is **binomial** if there is a fixed number $n$ of trials, each has two results, the probability $p$ is the same, and the trials are independent.

$$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$$

$$\mu = np \qquad \sigma = \sqrt{np(1 - p)}$$

- “At least 1” is $1 - P(X = 0)$.
- “At most 2” is $P(0) + P(1) + P(2)$.

? $n = 5$, $p = 0.2$: $P(X = 1) = 5 \cdot 0.2 \cdot 0.8^4 \approx 0.41$.

! In a free response write $n$, $p$ and what you look for. A calculator command alone does not get full points.
## 2.4
A **sampling distribution** shows the values of a statistic for all possible samples of one size.

| Statistic | Center | Spread | Normal when |
|---|---|---|---|
| $\hat{p}$ | $p$ | $\sqrt{\frac{p(1 - p)}{n}}$ | $np \ge 10$, $n(1 - p) \ge 10$ |
| $\bar{x}$ | $\mu$ | $\frac{\sigma}{\sqrt{n}}$ | the population is normal or $n \ge 30$ |

The second case for $\bar{x}$ is the **central limit theorem**.

The formulas for the spread need a sample of at most 10% of the population.

? $\sigma = 12$, $n = 36$: the standard deviation of $\bar{x}$ is $\frac{12}{6} = 2$.

! To make the spread half as large, take a sample **four** times as large.
## 3.1
$$\hat{p} \pm z^*\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$$

| Confidence | 90% | 95% | 99% |
|---|---|---|---|
| $z^*$ | 1.645 | 1.960 | 2.576 |

**Conditions:** random sample, at most 10% of the population, at least 10 successes and 10 failures.

**How to write it:** “We are 95% confident that the interval from … to … contains the proportion of all …”.

**What the level means:** about 95% of the intervals from many samples would contain the true value.

Sample size for a margin of error $m$: $n \ge \left(\frac{z^*}{m}\right)^2 p(1 - p)$. If $p$ is unknown, take 0.5. Round up.

? 120 of 200 say yes. $0.6 \pm 1.96\sqrt{\frac{0.6 \cdot 0.4}{200}} = 0.6 \pm 0.068$.

! Do not write “the probability that $p$ is in this interval is 95%”.
## 3.2
Five steps of a test:

- **Hypotheses:** $H_0: p = p_0$ and $H_a$ with $>$, $<$ or $\ne$. Define $p$.
- **Conditions:** random, 10%, $np_0 \ge 10$ and $n(1 - p_0) \ge 10$.
- **Statistic:** $z = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}}$
- **P-value:** the probability of such a result or a more extreme one, if $H_0$ is true.
- **Conclusion:** compare with $\alpha$ and write about the population.

| | $H_0$ is true | $H_0$ is false |
|---|---|---|
| We reject $H_0$ | Type I error ($\alpha$) | right (power) |
| We do not reject $H_0$ | right | Type II error |

Power grows with a larger $n$, a larger $\alpha$ and a true value farther from $p_0$.

? $H_0: p = 0.5$, $\hat{p} = 0.58$, $n = 100$: $z = \frac{0.08}{0.05} = 1.6$. For $H_a: p > 0.5$ the P-value is about 0.055.

! Never write “we accept $H_0$”. Write “there is no convincing evidence that…”.
## 3.3
**Interval** (not pooled):

$$(\hat{p}_1 - \hat{p}_2) \pm z^*\sqrt{\frac{\hat{p}_1(1 - \hat{p}_1)}{n_1} + \frac{\hat{p}_2(1 - \hat{p}_2)}{n_2}}$$

**Test** of $H_0: p_1 = p_2$ (pooled):

$$\hat{p}_c = \frac{x_1 + x_2}{n_1 + n_2} \qquad z = \frac{\hat{p}_1 - \hat{p}_2}{\sqrt{\hat{p}_c(1 - \hat{p}_c)\left(\frac{1}{n_1} + \frac{1}{n_2}\right)}}$$

- The whole interval is above 0: $p_1$ is greater.
- The whole interval is below 0: $p_2$ is greater.
- 0 is inside: no convincing evidence of a difference.

? 30 of 100 and 50 of 100: $\hat{p}_c = 0.4$, $SE = \sqrt{0.4 \cdot 0.6 \cdot 0.02} \approx 0.069$, $z \approx -2.89$.

! Say which group is number 1. The sign of the answer depends on it.
## 3.4
$$\chi^2 = \sum \frac{(O - E)^2}{E}$$

| Test | Data | Degrees of freedom |
|---|---|---|
| Goodness of fit | one variable, a given distribution | groups $- 1$ |
| Homogeneity | several samples, one variable | $(r - 1)(c - 1)$ |
| Independence | one sample, two variables | $(r - 1)(c - 1)$ |

Expected count in a table: $\frac{\text{row total} \cdot \text{column total}}{\text{grand total}}$.

**Conditions:** random data, 10%, all expected counts at least 5.

? A row total of 40, a column total of 60, 200 in all: $E = \frac{40 \cdot 60}{200} = 12$.

! Use counts, never percents. And check the **expected** counts, not the observed ones.
## 4.1
We do not know $\sigma$ and use $s$ instead. Then the critical value comes from the **t-distribution** with $df = n - 1$:

$$\bar{x} \pm t^* \cdot \frac{s}{\sqrt{n}}$$

- The t-distribution is symmetric about 0 and has thicker tails than the normal one.
- With more degrees of freedom it comes closer to the normal distribution.

**Conditions:** random sample, 10%, and a normal population, $n \ge 30$, or a small sample without strong skewness and outliers.

? $n = 16$, $\bar{x} = 20$, $s = 4$, $t^* = 2.131$: $20 \pm 2.131 \cdot 1 = (17.87, 22.13)$.

! The interval is about the **mean**, not about single values.
## 4.2
$$t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} \qquad df = n - 1$$

- Hypotheses are about $\mu$, never about $\bar{x}$.
- For $H_a: \mu \ne \mu_0$ take both tails.
- A two-sided test with $\alpha = 0.05$ and a 95% interval give the same answer: $H_0$ is rejected if $\mu_0$ is outside.

? $n = 25$, $\bar{x} = 52$, $s = 5$, $H_0: \mu = 50$: $t = \frac{2}{1} = 2$ with $df = 24$.

! “Statistically significant” does not mean “large” or “important”. With a huge sample even a tiny difference is significant.
## 4.3
Two **independent** groups:

$$t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}}$$

$$(\bar{x}_1 - \bar{x}_2) \pm t^*\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$$

Take the degrees of freedom from the calculator. Do not pool the variances.

**Conditions:** two independent random samples or random assignment, 10% for samples, and both groups large or without strong skewness.

? $s_1 = 6$, $n_1 = 36$, $s_2 = 8$, $n_2 = 64$: $SE = \sqrt{1 + 1} \approx 1.41$.

! First ask: are the values connected in pairs? If yes, this is the wrong test.
## 4.4
The same person before and after, twins, two halves of one field: these are **pairs**. Take the differences and use them as **one** sample:

$$t = \frac{\bar{d}}{s_d/\sqrt{n}} \qquad df = n - 1$$

Here $n$ is the number of pairs.

- $H_0: \mu_d = 0$, where $\mu_d$ is the mean difference.
- Write the order of the subtraction, for example “after $-$ before”.
- The **differences** should be roughly normal, not the two lists.

? 9 pairs, $\bar{d} = 2$, $s_d = 3$: $t = \frac{2}{3/3} = 2$, $df = 8$.

! Equal sample sizes do not make pairs. There must be a reason why one value belongs to another.
## 5.1
Describe a scatterplot with **direction, form, strength** and unusual points, in context.

The **correlation** $r$:

- is between $-1$ and $1$;
- measures only a **linear** association;
- has no units and does not change if the units change;
- is the same if $x$ and $y$ change places;
- is not resistant: one point can change it a lot.

? $r = -0.9$ is stronger than $r = 0.6$: compare the absolute values.

! Correlation is not a cause. And $r$ near 0 does not mean “no relation”: the points may follow a curve.
## 5.2
$$\hat{y} = a + bx \qquad b = r\frac{s_y}{s_x} \qquad a = \bar{y} - b\bar{x}$$

The line goes through $(\bar{x}, \bar{y})$ and has the smallest sum of squared residuals.

- **Slope:** “For each additional unit of $x$, the **predicted** $y$ changes by $b$.”
- **Intercept:** the predicted $y$ when $x = 0$.
- **$r^2$:** the part of the variation in $y$ that is explained by the linear relation with $x$.

? $r = 0.8$, $s_x = 2$, $s_y = 5$: $b = 0.8 \cdot \frac{5}{2} = 2$.

! Do not use the line far outside the data. This is **extrapolation**.
## 5.3
$$\text{residual} = y - \hat{y} = \text{observed} - \text{predicted}$$

- Positive: the point is above the line, the prediction was too low.
- The sum of the residuals is 0.
- $s$, the standard deviation of the residuals, is the typical prediction error.

| Residual plot | Meaning |
|---|---|
| no pattern | a line is suitable |
| a curve | a line is not suitable |
| a fan | the error grows with $x$ |

**High leverage:** an unusual $x$. **Influential:** the line changes a lot without this point.

? $\hat{y} = 3 + 2x$, the point $(4, 10)$: $\hat{y} = 11$, the residual is $-1$.

! Observed minus predicted, in this order.
## 5.4
The line from a sample has the slope $b$. The line of the population has the unknown slope $\beta$.

$$t = \frac{b}{SE_b} \qquad b \pm t^* \cdot SE_b \qquad df = n - 2$$

$H_0: \beta = 0$ means “no linear relation”.

**Conditions:** linear relation (residual plot), independent data, residuals roughly normal, the same spread for all $x$, random data.

? A computer output gives for $x$: coefficient 1.8, standard error 0.6. $t = \frac{1.8}{0.6} = 3$.

! In the output use the row of the **variable**, not the row of the constant.
