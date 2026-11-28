# A/B Testing — Statistical Analysis
## Mobile Subscription Paywall Optimization

### Executive summary
This case study evaluates whether presenting a $4.99 premium subscription with a “50% off” message improves install-to-payment conversion. The analysis covers 19,998 unique users from July 3 to July 25, 2023. Treatment conversion was 8.90%, compared with 6.10% in the control, yielding a statistically significant improvement.

### 1. Experiment results

| Metric | A (Control) | B (Treatment) |
| --- | ---: | ---: |
| Users | 10,013 | 9,985 |
| Conversions | 611 | 889 |
| Conversion rate | 6.10% | 8.90% |
| 95% confidence interval | 5.63–6.57% | 8.34–9.46% |

- Absolute lift: **+2.80 percentage points**.
- Relative lift: **+45.9%**.
- Study duration: 23 calendar days.

### 2. Hypothesis testing
H0: pA = pB. H1: pB > pA. A one-sided two-proportion z-test is used with a significance level of 0.05 because the hypothesis is directional.

| Statistic | Value |
| --- | ---: |
| Pooled conversion estimate | 7.50% |
| z-statistic | 7.52 |
| One-sided p-value | 2.75 × 10^-14 |
| 95% CI for absolute difference | +2.07 to +3.53 pp |

The null hypothesis is rejected. Under the null hypothesis and test assumptions, a difference at least as large as the observed difference is extremely unlikely. Group intervals use the Wald normal approximation; the difference interval uses an unpooled standard error.

### 3. Business recommendation
The observed conversion lift supports a conditional rollout of the treatment. The case study assumes no material deterioration in secondary metrics; this has not been independently verified. Validate net revenue, refund and cancellation rates, and retention before expanding exposure. Ensure that the discount claim is accurate and substantiated.

### 4. Conversion over time
The source report states that B outperformed A on 22 of the 23 calendar days. July 25 is a partial day, so its daily rate is less stable. The daily data is unavailable here; this observation cannot be independently reproduced from the aggregate counts.

### 5. Limitations and reproducibility
- Preserve user-level randomization and avoid stopping tests based on interim significance.
- The planning case study uses paywall-to-purchase conversion; the results here use install-to-payment conversion. Do not compare their baseline percentages directly.
- The included CSV contains aggregate group counts only, not user-level data.
- Run `python analysis.py` to reproduce conversion rates, effect sizes, the z-test and the confidence interval for the difference.

This is a portfolio case study; no production rollout is claimed.
