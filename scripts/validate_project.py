"""Check demo extracts, embedded Power Query data and report resources."""
from pathlib import Path
import base64, csv, hashlib, json, re, zlib
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]

def validate():
    expected = json.loads((ROOT/'checks/synthetic-data-validation.json').read_text())
    schema = json.loads((ROOT/'data/schema.json').read_text(encoding='utf-8'))
    counts, extracts = {}, {}
    for name, columns in schema.items():
        path = ROOT/'data'/f'{name}.csv'
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected['files'][path.name], path.name
        with path.open(encoding='utf-8-sig', newline='') as stream:
            rows = list(csv.DictReader(stream))
        counts[name] = len(rows)
        extracts[name] = rows
        assert len(rows) == expected['rows'][name], name
        tmdl = (ROOT/'Bookstore Insights.SemanticModel/definition/tables'/f'{name}.tmdl').read_text(encoding='utf-8')
        payload = re.search(r'Payload = Text.Combine\(\{(.*?)\}\)', tmdl, re.S)[1]
        embedded = json.loads(zlib.decompress(base64.b64decode(''.join(re.findall(r'"([A-Za-z0-9+/=]+)"', payload))), -15))
        names = [c['name'] for c in columns]
        assert len(embedded) == len(rows), name
        for source, loaded in zip(rows, embedded):
            for column, value in zip(names, loaded):
                assert source[column] == str(value if value is not None else ''), (name, column)
    sales = extracts['Sales_2026']
    def total(table, column, predicate=lambda row: True):
        return float(sum((Decimal(row[column]) for row in extracts[table] if predicate(row)), Decimal(0)))
    totals = {
        'revenue': total('Sales_2026', 'Montant'),
        'units': total('Sales_2026', 'Quantité'),
        'customersServed': len({row['Code_Client'] for row in sales if Decimal(row['Quantité']) > 0}),
        'previousYearRevenueToDate': total('Sales_2025', 'TOTAL_HT', lambda row: row['Date'] <= '2025-10-06'),
        'previousYearRevenueThroughReportingMonth': total('Sales_2025', 'TOTAL_HT', lambda row: int(row['Mois']) <= 10),
        'budgetToDate': total('Budget_2026', 'BUDGET', lambda row: int(row['NUMERO_DU_MOIS']) <= 10),
        'inventoryValue': total('Inventory', 'Valeur'),
        'openOrderValue': total('OpenOrders', 'Valeur'),
    }
    for name, value in totals.items():
        assert abs(value - expected['totals'][name]) < .005, name
    catalog = json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'))
    product_keys = {row['Barcode'] for row in catalog}
    assert len(product_keys) == 96
    assert {row['Code_barres'] for row in sales} == product_keys
    for row in sales:
        if 'Notebooks' in row['Catégorie 1']: assert row['Produit'].startswith('Notebook ')
        if 'Pens' in row['Catégorie 1']: assert row['Produit'].startswith('Pen ')
    report = ROOT/'Bookstore Insights.Report/definition'
    for path in report.rglob('*.json'):
        json.loads(path.read_text(encoding='utf-8-sig'))
    order = json.loads((report/'pages/pages.json').read_text())['pageOrder']
    assert len(order) == 7
    for page in order:
        assert (report/'pages'/page/'page.json').exists()
    for path in (ROOT/'Bookstore Insights.SemanticModel/definition').rglob('*.tmdl'):
        text = path.read_text(encoding='utf-8')
        assert 'Sql.Database(' not in text and 'localhost' not in text, path.name
    result = {'status':'passed', 'extractRows':counts, 'embeddedPayloadsMatchCsv':True,
              'reportJsonParses':True, 'pages':len(order), 'liveSqlConnections':0,
              'independentCsvTotals':totals, 'productKeysAndSupplyLabels':'passed'}
    (ROOT/'checks/project-validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__ == '__main__':
    validate()
