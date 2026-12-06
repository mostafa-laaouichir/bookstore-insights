# Bookstore Insights

### Sales, budget and inventory intelligence

A Power BI reporting experience for a fictional book distributor. It connects revenue, customer demand, product performance, stock and open orders, with native charts and custom DAX-driven HTML visuals.

**Power BI · SQL Server · Power Query · DAX · HTML/CSS/SVG · Python**

[Download the project](https://github.com/mostafa-laaouichir/bookstore-insights/releases/latest) · [Dashboard PDF](docs/Bookstore-Insights-Dashboard.pdf) · [Dashboard gallery](#dashboard-gallery) · [Open the project](#open-the-project)

**All commercial data, product names, customers and sales representatives are fictional. The demo is independently generated and contains no employer financial inputs, credentials or live database connection.**

![Bookstore Insights welcome page with reporting context and links to six analysis views](docs/landing.png)

## Business context

A sales total does not explain which products drive growth, whether that growth meets budget, or whether inventory can cover demand. Bookstore Insights brings those questions into one report, with a consistent reporting cutoff and detailed views for collections, school supplies, customer segments and the sales team.

| At a glance | |
| --- | --- |
| Reporting period | 1 January - 6 October 2026; comparison bases documented below |
| Demo scope | 96 products, 160 fictional customer accounts and 7 sales-representative groups |
| Delivery | Editable Power BI Project, five selected dashboard views and complete dashboard PDF |
| Data generation | Python standard library; reproducible seed **20261206** |

## Business questions

| Question | Analysis |
| --- | --- |
| How are sales tracking against budget and last year? | Overview: revenue, units, customers, monthly performance, category mix and contributors |
| Which schoolbook collections need attention? | Domestic Schoolbooks: daily and cumulative sales, prior-year sales, stock and unfulfilled orders |
| How are notebooks and pens performing? | School Supplies: product detail with the correct Notebook and Pen labels |
| Where does customer demand come from? | Segments: revenue and unit contribution, trends and year-on-year comparisons |
| Which representatives and categories drive performance? | Sales Team: sales, targets, variance and contribution |
| How do the main publisher portfolios compare? | Publisher Analysis: product-level sales, inventory and order coverage |

## Dashboard gallery

Five selected views: Welcome (above), Overview, School Supplies, Segments and Sales Team.

### Overview

Review revenue, units and customers, compare actuals with budget, and identify leading customers, products and invoices.

![Overview with budget performance, category mix, top customers, top products and key invoices](docs/overview.png)

### School Supplies

Compare notebooks and pens using product labels that reflect their category.

![School supplies matrix with Notebook and Pen product labels](docs/school-supplies.png)

### Customer Segments

Compare revenue and volume by customer segment, with monthly patterns and prior-year comparisons.

![Customer segment performance and monthly patterns](docs/segments.png)

### Sales Team

Review sales-representative contribution and budget attainment across product categories.

![Sales team performance, budget and category detail](docs/sales-team.png)

## Data preparation and modeling

The original client implementation started with **manual ERP/data-system extracts** for three operational datasets: **Sales_2026, Inventory and OpenOrders**. I used **SQL Server BULK INSERT** to automate loading the extracted files into fact tables, then built SQL views to consolidate data, join reference information with **INNER JOIN**, and apply data-cleaning functions before loading the model into Power BI in **Import mode**.

The analytical model connects sales, stock and outstanding demand through shared product dimensions, with calendar, customer-segment and sales-representative dimensions supporting comparisons and drill-down. DAX supplies the measures; native charts and custom HTML/CSS/SVG provide the reporting layer.

This repository is the **portable portfolio edition**: independently generated fictional records replace the client extracts. Embedded Import partitions make it refreshable without the original ERP or SQL Server. The included Python generator and validation scripts reproduce the demo; they are separate from the original SQL ingestion workflow.

```mermaid
flowchart LR
  A[Manual ERP extracts: Sales, Inventory, OpenOrders] --> B[SQL Server BULK INSERT]
  B --> C[SQL views: consolidate, clean and join]
  C --> D[Power BI Import model]
  D --> E[DAX analysis and report]
```

The diagram describes the original delivery. No client extracts, production SQL connection or credentials are published.

## Analytical approach

- **Explicit prior-year basis.** The revenue KPI compares current sales through 6 October with prior-year sales through the end of October. This preserves the report's monthly cumulative basis; the two periods have different day coverage. Customer-count comparisons use the equivalent day cutoff.
- **Explicit budget basis.** The revenue budget comparison includes the full monthly budgets through the selected reporting month. October's full budget is not prorated to six days.
- **Consistent product identity.** A shared product dimension connects current sales, prior-year sales, inventory and open orders. Notebook and Pen names remain consistent across those sources.
- **Separate financial concepts.** Revenue is a period flow. Inventory and open orders are snapshot balances and should not be added to revenue. Inventory value uses cost; order value uses the demo selling price.
- **Readable detail.** Compact HTML tables combine values, variance indicators and sparklines. Overview leaderboards show their complete Top 5 without internal scrolling; detailed product matrices scroll intentionally.

The default scenario includes seasonality, returns, zero-stock items and unfulfilled demand. It is designed to exercise the analysis, not represent a real distributor or estimate business impact.

## Validation

The model contains **19 tables, 21 relationships and 126 measures**, including six hidden date-support tables. Loaded Power BI totals were reconciled to independent CSV aggregations.

| Recorded native Power BI check | Default demo result |
| --- | ---: |
| Revenue | 54,558,217.85 MAD |
| Units sold | 1,044,490 |
| Customers served | 152 |
| Budget through October | 65,750,293.69 MAD |
| Inventory value | 5,375,482.38 MAD |
| Open-order value | 1,354,621.00 MAD |

The project validator checks extract hashes, embedded payloads, aggregates, product keys, Notebook/Pen labels and page definitions. All seven pages were inspected in Power BI and exported to the PDF. See [native model validation](checks/native-model-validation.json) and [repeatable project checks](checks/project-validation.json).

## Open the project

1. Download and extract the [latest release](https://github.com/mostafa-laaouichir/bookstore-insights/releases/latest).
2. Keep `Bookstore Insights.pbip` beside its `.Report` and `.SemanticModel` folders.
3. Open the `.pbip` file in a current version of **Power BI Desktop** with Power BI Project support.
4. Select **Home > Refresh** to load the embedded demo data. No SQL Server, local source path or credentials are required.
5. Start on **Welcome** and use **Explore dashboard** or the page tabs. In Desktop authoring mode, native navigation buttons use **Ctrl+click**.

The report uses the **HTML Content** custom visual. Power BI may need internet access to retrieve that visual. If your environment blocks custom visuals, the PNG gallery and PDF provide a static alternative.

## Reproduce the demo

```bash
python scripts/generate_demo.py
python scripts/validate_project.py
```

The generator rewrites the six CSV extracts, demo catalog, embedded Power Query payloads and expected totals. Refresh Power BI after regeneration. The model reads its embedded payloads; editing a CSV alone will not change the report.

See the [methodology and data dictionary](docs/methodology.md), [expected demo totals](checks/synthetic-data-validation.json) and [repeatable DAX checks](checks/model-smoke-test.dax).

## Project structure

```text
Bookstore Insights.pbip              Power BI project entry point
Bookstore Insights.Report/           Page layouts, bookmarks and visual bindings
Bookstore Insights.SemanticModel/    TMDL model, DAX and embedded Power Query data
data/                               Synthetic CSV extracts, catalog and schema
scripts/                            Reproducible generation and validation
checks/                             Expected totals and model checks
docs/                               Screenshots, PDF and methodology
```

Report design and implementation by **Mostafa Laaouichir**. Third-party components are identified in [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt).
