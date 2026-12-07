"""Recompute the published case-study findings from the synthetic CSV extracts.
Run: python scripts/analyze_portfolio.py [--write]
Amounts are MAD; source financial fields are parsed with Decimal.
"""

from pathlib import Path
from decimal import Decimal
from collections import defaultdict
import argparse, csv, hashlib, json

ROOT = Path(__file__).resolve().parents[1]
D = Decimal

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def total(rows, field):
    return sum((D(str(r[field])) for r in rows), D(0))

def number(value, digits=6):
    return float(round(value, digits))

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""): h.update(block)
    return h.hexdigest()

def emit(result, write):
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if write:
        (ROOT / "checks/portfolio-insights.json").write_text(text, encoding="utf-8", newline="\n")
    print(text, end="")

def analyze():
    data = ROOT / "data"
    sales = read_csv(data / "Sales_2026.csv")
    budgets = read_csv(data / "Budget_2026.csv")
    inventory = read_csv(data / "Inventory.csv")
    orders = read_csv(data / "OpenOrders.csv")
    cutoff = max(r["Date"] for r in sales)
    month = int(cutoff[5:7])
    revenue = total(sales, "Montant")
    budget = total([r for r in budgets if int(r["NUMERO_DU_MOIS"]) <= month], "BUDGET")
    monthly = defaultdict(lambda: D(0))
    categories = defaultdict(lambda: D(0))
    for r in sales:
        monthly[r["Date"][:7]] += D(r["Montant"])
        categories[r["Catégorie"]] += D(r["Montant"])
    peak = sum((monthly[f"2026-{m:02}"] for m in [7, 8, 9]), D(0))
    available = {r["Produit/Code-barres"]: D(r["Quantité disponible"]) for r in inventory}
    blocked = [r for r in orders if D(r["Quantité"]) > 0 and available[r["Code-barres"]] <= 0]
    return {
        "classification": "synthetic demonstration; no measured business impact",
        "cutoff": cutoff,
        "budgetBasis": "full monthly budgets January through October; not daily prorata",
        "metrics": {
            "revenueMad": number(revenue, 2),
            "budgetMad": number(budget, 2),
            "budgetAttainmentPct": number(revenue / budget * 100),
            "budgetRemainingMad": number(budget - revenue, 2),
            "julyToSeptemberRevenueMad": number(peak, 2),
            "julyToSeptemberSharePct": number(peak / revenue * 100),
            "inventoryAtCostMad": number(total(inventory, "Valeur"), 2),
            "openOrderSellingValueMad": number(total(orders, "Valeur"), 2),
            "openOrderProductsWithNoAvailableStock": len({r["Code-barres"] for r in blocked}),
            "openOrderValueWithNoAvailableStockMad": number(total(blocked, "Valeur"), 2),
        },
        "monthlyRevenueMad": {k:number(v, 2) for k,v in sorted(monthly.items())},
        "categoryRevenueMad": {k:number(v, 2) for k,v in sorted(categories.items())},
        "sourcesSha256": {p.name:digest(p) for p in [data/n for n in ["Sales_2026.csv", "Budget_2026.csv", "Inventory.csv", "OpenOrders.csv"]]},
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    emit(analyze(), parser.parse_args().write)
