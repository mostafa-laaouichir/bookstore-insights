# Bookstore Insights — evidence and decisions

[Executive summary](../README.md#executive-summary) · [Gallery](gallery.md) · [Technical methodology](methodology.md) · [Computed evidence](../checks/portfolio-insights.json)

All findings describe synthetic seed **20261206**. Sales run through **6 October 2026**; inventory is a **7 October** snapshot. The analysis demonstrates the management review, not actual client results.

## 1. Interpret the budget gap before acting

Revenue is **MAD 54,558,217.85**, compared with **MAD 65,750,293.69** of budget through October: **83.0% attained**, with **MAD 11,192,075.84** remaining. The budget includes the entire October allocation, while actual sales include only its first six days.

**Decision:** a controller should review completed months and the October forecast before describing the cumulative gap as a final miss. The report supports that investigation; it does not forecast the closing result or prove why the gap exists.

![Sales overview with revenue, budget and customer/product contribution](overview.png)

## 2. Plan for the concentration in July–September

Those three months contribute **MAD 36,925,777.14**, or **67.7%** of current-year revenue. August is the highest month in this generated scenario, at **MAD 14.90M**. Domestic and imported schoolbooks can be reviewed separately from notebooks and pens.

**Decision:** align assortment availability and commercial planning with the concentrated demand window. The pattern is deliberately built into the fictional scenario; it is not evidence of a causal marketing effect or a forecast of future seasonality.

## 3. Join inventory to open demand

The inventory snapshot totals **MAD 5.38M at cost**, while open orders total **MAD 1.35M at selling value**. Joining both extracts by product key identifies **3 products with positive open demand and no available stock**, representing **MAD 60,206** of open-order value.

**Decision:** check those products' stock records and fulfilment options first. This is an exception list, not an estimate of lost sales. Do not offset inventory at cost directly against orders at selling price.

![School supplies detail with consistent Notebook and Pen identities](school-supplies.png)

## Data structure and initial checks

| Source | Grain | Analytical purpose |
| --- | --- | --- |
| Current/prior sales | Invoice/product line | Revenue, units, customers and time comparisons |
| Inventory | Product snapshot | Available units and stock at cost |
| Open orders | Product/customer order | Unfulfilled demand and selling value |
| Budgets | Month/category or representative/category | Revenue targets |

Shared product keys connect sales, inventory and orders. The validation checks embedded data against CSVs, source hashes, totals and product identities. [Actual relationship diagram](data-model.md) · [Existing native model reconciliation](../checks/native-model-validation.json).

## Assumptions and caveats

- The revenue KPI's prior-year comparison extends through the end of October; its current-year month is partial. The headline findings above therefore avoid treating that KPI as a like-for-like growth rate.
- Budget is full-month cumulative, not reporting-day prorata. Returns remain negative sales lines.
- Inventory and open orders are snapshots; they are not additional revenue. Customer accounts served differ from the full generated account list.
- Recommendations are proposed investigations; no measured financial improvement is claimed.

## Reproduce the findings

```bash
python scripts/analyze_portfolio.py
```

Run from the project checkout. Add `--write` to update `checks/portfolio-insights.json`; the script reads the CSVs and does not change the report, model or data. The JSON records source hashes, period definitions and unrounded calculations behind the displayed results.
