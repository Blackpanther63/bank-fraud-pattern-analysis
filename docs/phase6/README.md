# FY 2025–26 | How much more might be recovered?

**₹1,707.23 crore of estimated additional gross recovery** if the combined rate moves halfway from 6.0700% to the 13.2023% benchmark. This is a hypothetical comparison across reporting institutions. No saving has been demonstrated for any bank.

## From the source to the benchmark

[Lok Sabha Q2460, Annex 2, pp. 4–5](../SOURCE_LOG.md) covers scheduled commercial banks excluding regional rural banks, plus all India financial institutions. Use only the state/UT table. The type and state series differ by ₹36.84 crore involved and ₹0.07 crore recovered. The RBI annual report has a different scope.

- Of 36 state/UT rows, 35 have both monetary values. Lakshadweep is missing. Two reported zero amounts contribute zero to totals and have no defined individual rate.
- The combined rate is ₹2,905.90 crore recovered divided by ₹47,873.21 crore involved across 23,351 reported cases. This weights each rupee equally.
- Define large by amount involved to avoid selecting high percentages on tiny amounts. Rank the 28 states by that amount, excluding UTs only for peer selection. The [top five](peers.csv) account for 73.37% of combined exposure. West Bengal leads those five by recovery rate, ₹723.47 crore divided by ₹5,479.89 crore. Its spaced case count does not enter the ratio.

## Calculation

Let A be the aggregate involved amount, R the reported recovery, b the benchmark ratio and f the assumed fraction of the gap closed.

**Additional recovery = f × max(0, A × b − R)**

For example, 0.50 × (47,873.21 × 723.47 ÷ 5,479.89 − 2,905.90) = ₹1,707.23 crore. Rates stay unrounded until presentation. The target applies to the aggregate. No individual jurisdiction needs to reduce its rate.

| Alternative | Gap closed | Combined rate | Extra ₹ crore | Total recovery ₹ crore |
|---|---:|---:|---:|---:|
| Observed | 0% | 6.0700% | 0.00 | 2,905.90 |
| Low | 25% | 7.8531% | 853.61 | 3,759.51 |
| Middle | 50% | 9.6361% | 1,707.23 | 4,613.13 |
| High | 100% | 13.2023% | 3,414.45 | 6,320.35 |

## What could change the estimate?

The assumed fractions illustrate progress. They have no probabilities attached. Exposure, reporting scope, case mix and observation horizon are held fixed for the calculation. Comparable recovery timing, legal status, collateral and collection feasibility across states are unverified. Costs, time value, new frauds and victim refunds are outside the calculation. Actual additional recovery could be zero.

West Bengal also leads the top three and top ten by exposure. Using second-ranked Tamil Nadu's 12.1406% rate gives ₹2,906.20 crore at full convergence. West Bengal's pooled three-year rate gives ₹4,816.44 crore, but combines different reporting years. Neither replaces the same-year benchmark.

**Review priority** — Start by comparing Maharashtra and West Bengal cases of similar age, type and collateral. At half the local gap, Maharashtra alone would show ₹1,198.30 crore of illustrative additional recovery. This is a separate exercise on overlapping records. Never add it to the combined estimate. Check collection cost and actual incremental recoveries in a pilot before setting a target.

[Notebook](../../notebooks/06_impact.ipynb) · [Scenarios](scenarios.csv) · [Sensitivity](sensitivity.csv) · [Maharashtra](maharashtra.csv)

Personal portfolio analysis of public data.
