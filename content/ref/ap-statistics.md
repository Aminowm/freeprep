**Data**

$$\bar{x} = \frac{\sum x_i}{n} \qquad s_x = \sqrt{\frac{\sum(x_i - \bar{x})^2}{n - 1}} \qquad \hat{y} = a + bx \qquad \bar{y} = a + b\bar{x}$$

$$r = \frac{1}{n - 1}\sum\left(\frac{x_i - \bar{x}}{s_x}\right)\left(\frac{y_i - \bar{y}}{s_y}\right) \qquad b = r\frac{s_y}{s_x}$$

**Probability**

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

$$P(A|B) = \frac{P(A \cap B)}{P(B)}$$

$$\mu_X = \sum x_iP(x_i) \qquad \sigma_X = \sqrt{\sum(x_i - \mu_X)^2P(x_i)}$$

- Binomial: $P(X = x) = \binom{n}{x}p^x(1 - p)^{n - x}$, $\mu = np$, $\sigma = \sqrt{np(1 - p)}$.
- Geometric: $P(X = x) = (1 - p)^{x - 1}p$, $\mu = \frac{1}{p}$, $\sigma = \frac{\sqrt{1 - p}}{p}$.

**Inference**

- Test statistic: (statistic − parameter) : (standard error). Interval: statistic ± (critical value) · (standard error).

| what is estimated | standard deviation of the statistic | standard error |
|---|---|---|
| proportion $p$ | $\sqrt{\frac{p(1 - p)}{n}}$ | $\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$ |
| difference $p_1 - p_2$ | $\sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}}$ | $\sqrt{\frac{\hat{p}_1(1 - \hat{p}_1)}{n_1} + \frac{\hat{p}_2(1 - \hat{p}_2)}{n_2}}$ |
| mean $\mu$ | $\frac{\sigma}{\sqrt{n}}$ | $\frac{s}{\sqrt{n}}$ |
| difference $\mu_1 - \mu_2$ | $\sqrt{\frac{\sigma_1^2}{n_1} + \frac{\sigma_2^2}{n_2}}$ | $\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$ |

- For a test of $p_1 = p_2$ the pooled proportion is $\hat{p}_c = \frac{x_1 + x_2}{n_1 + n_2}$.
- $\chi^2 = \sum\frac{(\text{observed} - \text{expected})^2}{\text{expected}}$

**Critical values of $z$ and $t$ for confidence intervals**

| df | 90% | 95% | 98% | 99% |
|---|---|---|---|---|
{tstar}

**Critical values of $\chi^2$**

| $p$ | $df = 1$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
{chi}
