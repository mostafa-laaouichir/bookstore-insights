# Data model and relationship diagram

[Executive summary](../README.md#executive-summary) · [Business findings](analysis.md) · [Technical methodology](methodology.md)

## Relationship diagram

This diagram is derived from the existing [TMDL relationship definitions](../Bookstore%20Insights.SemanticModel/definition/relationships.tmdl). It documents the implementation rather than proposing a different schema. Physical identifiers are retained so a reviewer can trace a relationship back to the model.

```mermaid
erDiagram
    Sales_2026 }o--|| Calendar : "Date"
    Sales_2025 }o--|| Calendar : "Date"
    Budget_2026 }o--|| Calendar : "Date"
    Sales_2025 }o--|| SalesRepresentatives : "Commercial"
    SalesRepBudget }o--|| SalesRepresentatives : "COMMERCIAL"
    Sales_2026 }o--|| SalesRepresentatives : "Commercial"
    Sales_2026 }o--|| Products : "Code_barres"
    Sales_2025 }o--|| Products : "BARCODE"
    OpenOrders }o--|| Products : "Code-barres"
    Inventory }o--|| Products : "Produit/Code-barres"
    Sales_2026 }o--|| CustomerSegments : "Segment (English)"
    Sales_2025 }o--|| CustomerSegments : "Segment (English)"
    Sales_2026 }o--|| Collections : "Code_barres"
    Sales_2025 }o--|| Collections : "BARCODE"
    OpenOrders }o--|| Collections : "Code-barres"
    Inventory }o--|| Collections : "Produit/Code-barres"
```

The diagram shows **16 business relationships**. **5 automatic date-support relationships** are omitted, as are disconnected measure/selector tables. Entity names are normalized for diagram syntax. Cardinality comes from the model metadata; the ERD does not imply that every business entity has many rows in the current demonstration snapshot.

## Relationship details

| From column | To column | Cardinality | Cross-filter setting | Active |
| --- | --- | --- | --- | --- |
| `Sales_2026[Date]` | `Calendar[Date]` | many → one | One direction | Yes |
| `Sales_2025[Date]` | `Calendar[Date]` | many → one | One direction | Yes |
| `Budget_2026[Date]` | `Calendar[Date]` | many → one | One direction | Yes |
| `Sales_2025[Commercial]` | `SalesRepresentatives[Commercial]` | many → one | Both directions | Yes |
| `SalesRepBudget[COMMERCIAL]` | `SalesRepresentatives[Commercial]` | many → one | One direction | Yes |
| `Sales_2026[Commercial]` | `SalesRepresentatives[Commercial]` | many → one | One direction | Yes |
| `Sales_2026[Code_barres]` | `Products[Code-barres]` | many → one | One direction | Yes |
| `Sales_2025[BARCODE]` | `Products[Code-barres]` | many → one | One direction | Yes |
| `OpenOrders[Code-barres]` | `Products[Code-barres]` | many → one | One direction | Yes |
| `Inventory[Produit/Code-barres]` | `Products[Code-barres]` | many → one | One direction | Yes |
| `Sales_2026[Segment (English)]` | `CustomerSegments[Segment]` | many → one | One direction | Yes |
| `Sales_2025[Segment (English)]` | `CustomerSegments[Segment]` | many → one | One direction | Yes |
| `Sales_2026[Code_barres]` | `Collections[CodeBarre]` | many → one | One direction | Yes |
| `Sales_2025[BARCODE]` | `Collections[CodeBarre]` | many → one | One direction | Yes |
| `OpenOrders[Code-barres]` | `Collections[CodeBarre]` | many → one | One direction | Yes |
| `Inventory[Produit/Code-barres]` | `Collections[CodeBarre]` | many → one | One direction | Yes |

The ERD describes cardinality, not filter direction or query-time DAX behavior. The table above exposes bidirectional and inactive relationships explicitly. [Table and measure definitions](../Bookstore%20Insights.SemanticModel/definition/tables) provide the remaining implementation detail.

## Grain, measures and initial checks

The [analysis](analysis.md#data-structure-and-initial-checks) explains source grains and the checks used before interpreting the findings. The [methodology](methodology.md) defines the measures, units, period rules and preparation workflow. See the linked native DAX checks and recorded validations there for the existing model reconciliation.
