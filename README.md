# Bookstore Insights

**Which sales gaps need action—and can inventory cover customer demand?**

A sales and fulfilment case study for commercial managers and financial controllers. I connect sales, budget, inventory and open orders so a review can move from a headline gap to a product-level action.

[Executive summary](#executive-summary) · [Recommendations](#recommendations) · [Dashboard PDF](docs/Bookstore-Insights-Dashboard.pdf) · [Technical methodology](docs/methodology.md)

## Project background

The original reporting workflow started with manual ERP extracts for **Sales_2026, Inventory and OpenOrders**. I automated file loading with SQL Server BULK INSERT, prepared consolidated SQL views, and built the Power BI Import model and report.

This public edition uses **independently generated fictional commercial data**. Sales run through **6 October 2026**; stock uses a **7 October** snapshot. Findings describe the demo, not client results or measured business improvements.

## Executive summary

The scenario has **MAD 54.56M revenue** against **MAD 65.75M** of full monthly budget through October. Sales are concentrated in July–September, while a small set of open orders has no available stock. A useful review therefore combines the remaining-month forecast with specific fulfilment exceptions.

| Finding | Why it matters |
| --- | --- |
| **83.0% of budget reached; MAD 11.19M remaining** | October contains only six days of sales, but the budget includes the full month. Use a forecast before calling the gap a final miss. |
| **67.7% of revenue falls in July–September** | The seasonal concentration makes product availability and commercial planning in that window especially important. |
| **3 products have open demand and no available stock**, worth **MAD 60,206** at selling value | A positive network inventory balance does not establish that the right products are available. |

## Dashboard preview

![Welcome page: reporting context and entry points to the bookstore analysis](docs/landing.png)

[See the five selected dashboard views](docs/gallery.md) · [Read the evidence and analysis](docs/analysis.md)

## Recommendations

- **Commercial controller:** review the October forecast against the remaining MAD 11.19M budget requirement, keeping completed months separate from the partial month.
- **Sales and supply teams:** use the July–September concentration to plan category availability and track demand before the peak window.
- **Fulfilment team:** verify stock records and replenishment options for the three products with uncovered open demand before making a broad inventory purchase.

These are proposed actions for the fictional scenario; no resulting revenue or savings are claimed.

## My contribution

- Prepared the original SQL ingestion and cleaning workflow, then connected sales, stock and orders through shared product keys.
- Defined revenue, budget, contribution and stock measures with explicit comparison periods and valuation bases.
- Built native and custom HTML visuals, corrected Notebook/Pen identities across sources, and reconciled the demo to independent CSV totals.

**Tools:** SQL Server, Power BI, Power Query, DAX, HTML/CSS/SVG and Python.

## Explore the evidence

- [Detailed findings, assumptions and decision logic](docs/analysis.md)
- [Data model and relationship diagram](docs/data-model.md)
- [Preparation, metric definitions and project setup](docs/methodology.md)
- [Recompute the published findings](scripts/analyze_portfolio.py) · [Recorded results](checks/portfolio-insights.json)

## Open the project

[Download the editable Power BI project](https://github.com/mostafa-laaouichir/bookstore-insights/releases/latest), extract it, open `Bookstore Insights.pbip`, and select **Home → Refresh**. The public model uses embedded Import data; SQL Server is not required. [Full setup instructions](docs/methodology.md#open-the-project).

Report and analysis by **[Mostafa Laaouichir](https://github.com/mostafa-laaouichir)**. [Component notices](THIRD_PARTY_NOTICES.txt).
