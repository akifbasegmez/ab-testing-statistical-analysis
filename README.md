# A/B Testing — Statistical Analysis

A product analytics case study evaluating subscription paywall messaging.


![Project overview](assets/conversion-comparison.svg)

## Business question
Does presenting a $4.99 subscription with a “50% off” message improve install-to-payment conversion compared with the standard offer?

## Experiment results

**Study period:** July 3–25, 2023 (23 calendar days)  
**Total sample:** 19,998 unique users

| Metric | A — Control | B — Treatment |
| --- | ---: | ---: |
| Users | 10,013 | 9,985 |
| Conversions | 611 | 889 |
| Conversion rate | 6.10% | 8.90% |
| 95% confidence interval | 5.63–6.57% | 8.34–9.46% |

| Effect and inference | Result |
| --- | ---: |
| Absolute lift | +2.80 percentage points |
| Relative lift | +45.9% |
| Two-proportion z-statistic | 7.52 |
| One-sided p-value | 2.75 × 10⁻¹⁴ |
| 95% confidence interval for difference | +2.07 to +3.53 pp |

## Methodology
- Null hypothesis: pA = pB; directional alternative: pB > pA.
- One-sided two-proportion z-test with a significance level of 0.05.
- Pooled standard error for hypothesis testing; unpooled Wald intervals for effect estimates.
- Conversion rates and absolute/relative lift calculated from aggregate counts.

## Conclusion and recommendation
Reject the null hypothesis. The treatment delivered a statistically significant increase in install-to-payment conversion. The analysis supports a conditional rollout, assuming no deterioration in guardrail metrics. In production, validate revenue, cancellations, refunds and retention before scaling, and ensure that any discount claim is truthful and substantiated.

## Limitations
- July 25 is a partial day; daily conversion rates should be interpreted cautiously.
- Guardrail stability is a scenario assumption, not a verified result.
- The experiment design measures paywall-to-purchase conversion; this analysis measures install-to-payment conversion. Their baselines are therefore not directly comparable.
- Raw user-level data is not included. The CSV contains only two aggregate rows from the case study.

## Repository contents
- [Full analysis report](report.md)
- [Aggregate experiment data](experiment-summary.csv)
- [Python analysis script](analysis.py) — run `python analysis.py` (Python 3.8+, no external dependencies).
- [Jupyter notebook](analysis.ipynb) — open in Jupyter from the repository directory.
- [Conversion comparison chart](assets/conversion-comparison.svg)

## Related project
[A/B Testing — Experiment Design](https://github.com/akifbasegmez/ab-testing-experiment-design)

## Skills demonstrated
A/B testing · Hypothesis testing · Two-proportion z-test · Confidence intervals · Conversion analysis · Effect size · Product decision-making

This is a portfolio case study; no live deployment is claimed.
