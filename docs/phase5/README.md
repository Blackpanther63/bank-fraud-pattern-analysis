# Bank fraud | Where to focus the next review hour

Personal portfolio project using public data. [Notebook](../../notebooks/05_analysis.ipynb) · [Sources](../SOURCE_LOG.md) · [Definitions and caveats](../CLEANING_LOG.md)

## India | Review large advances first

Start with high-value lending cases and request recovery timelines. Maharashtra merits a separate portfolio review. The national category and state tables cannot identify which states account for the lending amounts.

### Why volume and value moved apart

| RBI reporting FY | Reported cases | Involved (₹ crore) | Mean per case (₹ lakh) |
|---|---:|---:|---:|
| 2023–24 | 35,800 | 11,013 | 30.76 |
| 2024–25 | 23,722 | 32,803 | 138.28 |
| 2025–26 | 10,114 | 48,021 | 474.80 |

The count fell 57.36% while mean size rose 243.36%. Their combined effect was a 46.39% increase in reported amount. The following changes reconcile to the annual movement.

| RBI VI.3 category | Change in reports | Change in involved amount (₹ crore) |
|---|---:|---:|
| Card / Internet / Digital Payments | −13,039 | −488 |
| Advances | +716 | +10,407 |
| Others | −362 | +5,092 |
| Remaining seven categories | −923 | +207 |
| **Net** | **−13,608** | **+15,218** |

RBI annual tables cover amounts of ₹1 lakh or more. Earlier cases classified afresh contributed ₹30,199 crore across 314 cases, or 62.89% of the current amount. This overlaps the categories above. Reporting rules and classification timing limit comparisons of underlying fraud incidence. The operation breakdown does not allocate those 314 cases.

[Annual figures](rbi_trend.csv) · [Operation breakdown](rbi_mix.csv) · **Notebook evidence**

### How much is linked with lending and digital payments?

RBI VI.3 attributes 84.91% of reported amount to Advances and 0.060% to Card/Internet/Digital Payments. For recovery, use the separate Q2460 type table below. Advances represents lending and Card / Internet is a limited proxy for digital activity.

| Q2460 FY 2025–26 | Involved ₹ cr | Recovered ₹ cr | Recovery | Difference ₹ cr | Share of difference |
|---|---:|---:|---:|---:|---:|
| Advances | 40,739.74 | 2,787.90 | 6.84% | 37,951.84 | 84.33% |
| Card / Internet | 35.85 | 10.11 | 28.20% | 25.74 | 0.057% |
| All types | 47,910.05 | 2,905.97 | 6.07% | 45,004.08 | 100% |

The difference is involved minus reported recovery. Realized loss cannot be calculated. Q2432 reports ₹35.86 crore for digital payments. Keep the ₹0.01 crore difference visible and use Q2460 consistently for the recovery ratio.

Maharashtra reported ₹24,164.49 crore involved and ₹793.67 crore recovered (3.28%). West Bengal reported ₹5,479.89 crore and ₹723.47 crore (13.20%). Compare case age and mix before judging recovery performance. Type totals exceed state totals by 18 cases, ₹36.84 crore involved and ₹0.07 crore recovered. Missing values remain excluded.

[Types](types.csv) · [States](states.csv) · **Recovery evidence**

## Europe | September 2013

**Do not automate blocking from these rules.** If the objective is to review high amounts, investigate R3 in a limited pilot after confirming capacity. Its 17 caught labels represented 15,410.97 of 26,888.86 fraud-marked units (57.31%). That figure measures transaction value covered. Prevented loss is unknown. R1 caught more labels but covered just 15.05 units.

The first 86,400 elapsed seconds contained 144,786 transactions and 281 flags. The next 86,393 observed seconds contained 140,021 transactions and 211 flags. The baseline fraud rate moved from 0.1941% to 0.1507%. Alerts/day scales observed alerts by 86,400 / 86,393.

| Fixed rule | Alerts | Caught | False alerts | Precision | Recall | Alerts/day |
|---|---:|---:|---:|---:|---:|---:|
| R1 amount below 1 | 8,563 | 40 | 8,523 | 0.47% | 18.96% | 8,563.69 |
| R2 amount exactly 1 | 6,487 | 30 | 6,457 | 0.46% | 14.22% | 6,487.53 |
| R3 amount at least 500 | 4,510 | 17 | 4,493 | 0.38% | 8.06% | 4,510.37 |
| R4 elapsed hours 0–5 | 0 | 0 | 0 | Undefined | 0% | 0 |
| R5 R4 and amount ≤1 | 0 | 0 | 0 | Undefined | 0% | 0 |

The Phase 4 SQL time filters expire after the first six hours. Their zero counts reflect the definition. R2 recall fell from 29.54% to 14.22%. These results cover one later period in Europe, with no direct evidence for Indian deployment.

### Separate sensitivity checks

Using the first six hours of **each** 24-hour block, S4 caught 69 labels from 11,594 alerts (11,525 false, 0.60% precision, 32.70% recall). Adding amount ≤1 gave S5 with 22 caught from 1,146 alerts (1,124 false, 1.92% precision, 10.43% recall). These are elapsed blocks, not local times. Excluding subsequent exact repeats reduced the later fraud count to 201 and S5 catches to 19. Keep repeats in the primary analysis because IDs are unavailable. Rules can overlap.

[All rule results](rules.csv) · [Independent recount](verify.py)

Run all cells from the project root or notebooks folder. Then run `python docs/phase5/verify.py` from the root to check counts and amounts directly from elapsed seconds and decimal amounts.
