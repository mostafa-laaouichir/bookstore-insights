"""Generate the independent Bookstore Insights demo. No business database is read."""
from pathlib import Path
from datetime import date,timedelta
import random,json,csv,zlib,base64,hashlib,re,sys,calendar

SEED=20261206
REPS=['Alex Morgan','Jamie Ellis','Sam Carter','Robin Hayes','Taylor Reed','Modern Trade','Other Accounts']
SEGMENTS=['Wholesalers','Bookstores A','Bookstores B','Bookstores C','Modern Trade','B2B','Agency Network','Public Procurement','Other']
COLLECTIONS=['Studio Arts','Letter Trails','Skills Handbook','Skills Workshop','Number Lab','Science Lab','English Horizons','Digital Makers','Mila and Leo','Story Mix','Discovery Workbook','Meadow Readers']
SEASON=[.20,.22,.27,.25,.32,.52,1.30,1.62,1.13,.19,.28,.25]
CATS=['Domestic Schoolbooks','Imported Schoolbooks','Core Curriculum','General Books','School Supplies - Notebooks','School Supplies - Pens']

def generate(seed=SEED):
    rng=random.Random(seed);products=[]
    def add(label,collection,category,price,publisher='Northline Books'):
        i=len(products)+1
        products.append({'Barcode':f'BK-DEMO-{i:04d}','Product':label,'Collection':collection,'Category':category,'GlobalCategory':'School Supplies (Notebooks, Pens and Paper)' if category.startswith('School Supplies') else 'Schoolbooks' if 'Schoolbooks' in category else category,'Price':price,'Publisher':publisher})
    for coll in COLLECTIONS:
        for level in range(1,5):add(f'{coll} - Level {level}',coll,CATS[0],rng.randrange(34,96))
    for publisher in ['Maple Bridge','Cedar Lane']:
        for level in range(1,7):add(f'{publisher} - Learning Series {level}',publisher,CATS[1],rng.randrange(72,160),publisher)
    for level in range(1,9):add(f'Core Curriculum - Workbook {level}','Core Curriculum',CATS[2],rng.randrange(29,69))
    for i,title in enumerate(['A World of Stories','The Curious Reader','Everyday Discovery','Learning Together','The Quiet Library','New Horizons','The Story Garden','An Atlas of Ideas']):add(title,'Reading Room',CATS[3],rng.randrange(65,145))
    for size in ['A4','A5','B5']:
        for ruling in ['Ruled','Squared','Plain','Wide Ruled']:add(f'Notebook {size} - {ruling}','Everyday Notes',CATS[4],rng.randrange(8,26),'Everyday Stationery')
    for ink in ['Blue','Black','Red','Green']:
        for tip in ['0.5 mm','0.7 mm']:add(f'Pen {ink} - {tip}','Everyday Writing',CATS[5],rng.randrange(3,10),'Everyday Stationery')
    customers=[]
    adjectives=['Willow','Cedar','Seabrook','Meadow','Linden','Westbridge','Silverleaf','Oakfield','Brightwater','Elmwood','Clover','Northgate','Maple','Greenhill','Bluebird','Pinecrest']
    kinds=['Books','Learning','Education','Stationery','Bookshop','School Network','Reading House','Learning Hub','Academy','Community Books']
    for i in range(160):customers.append({'CustomerID':f'CUST-{i+1:04d}','Customer':adjectives[i%16]+' '+kinds[i//16],'Segment':SEGMENTS[(i*7)%9],'SalesRep':REPS[(i*5)%7]})
    tables={k:[] for k in ['Sales_2026','Sales_2025','Inventory','OpenOrders','Budget_2026','SalesRepBudget']}
    def sale_row(p,c,dt,invoice,qty,price,previous=False):
        discount=rng.choice([0,0,.025,.05]);net=round(price*(1-discount),2);value=round(qty*net,2)
        if previous:
            return {'Catégorie':p['Category'],'Catégorie_globale':p['GlobalCategory'],'CODE_CLI':c['CustomerID'],'Commercial':c['SalesRep'],'Segment':c['Segment'],'CLIENT':c['Customer'],'NO_FACT':invoice,'SKU':p['Barcode'].replace('BK-','SKU-'),'BARCODE':p['Barcode'],'Coran':'No','Arriyada':'Yes' if p['Category']==CATS[2] else 'No','Date':dt.isoformat(),'Mois':dt.month,'TITRE':p['Product'],'EDITEUR':p['Publisher'],'FOURNISSEUR_PRINCIPAL':p['Publisher'],'CMP':round(price*.54,2),'QUANTITE':qty,'PRIX':price,'REMISE':discount,'PRIX_NET':net,'TOTAL_HT':value,'TAUX_TVA':0,'TOT_COUTS':round(qty*price*.54,2),'TOT_COUTS_MOYENS':round(qty*price*.54,2),'Catégorie 1':p['Category'],'COLLECTION':p['Collection']}
        return {'Catégorie':p['Category'],'Catégorie_globale':p['GlobalCategory'],'Code_Client':c['CustomerID'],'Commercial':c['SalesRep'],'Segment':c['Segment'],'Code_barres':p['Barcode'],'Coran':'No','Date':dt.isoformat(),'Mois':dt.month,'Numéro':invoice,'Partenaire':c['Customer'],'Prix_unitaire':str(price),'Produit':p['Product'],'Remise':f'{discount:.1%}','Statut':'posted','Taxes':'0%','Arriyada':'Yes' if p['Category']==CATS[2] else 'No','Quantité':qty,'Montant':value,'Catégorie 1':p['Category'],'Client':c['Customer'],'Titre':p['Product'],'COLLECTION':p['Collection']}
    for year in [2025,2026]:
        seq=0
        for month in range(1,13 if year==2025 else 11):
            days=[2,6,10,14,18,22,26] if month!=10 or year==2025 else [2,6]
            for day in days:
                for inv in range(8):
                    seq+=1;c=rng.choice(customers[:140] if year==2025 else customers)
                    invoice=f'INV-{year}-{seq:05d}'
                    for p in rng.sample(products,rng.randint(5,9)):
                        scale=SEASON[month-1]*(.88 if year==2025 else 1.10)
                        qty=max(1,round(rng.randint(30,650)*scale*(2 if p['Category'].startswith('School Supplies') else 1)))
                        if rng.random()<.015:qty=-max(1,qty//6)
                        price=round(p['Price']*(.96 if year==2025 else 1),2)
                        tables[f'Sales_{year}'].append(sale_row(p,c,date(year,month,day),invoice,qty,price,year==2025))
        # One reproducible invoice guarantees all products appear in both years.
        anchor=date(year,10,6) if year==2026 else date(year,12,31)
        for p in products:tables[f'Sales_{year}'].append(sale_row(p,customers[0],anchor,f'INV-{year}-BULK',rng.randint(30,160),p['Price'],year==2025))
    for i,p in enumerate(products):
        stock=rng.randint(90,3200);reserved=rng.randint(0,max(1,stock//3))
        if i%23==0:stock=0;reserved=0
        cost=round(p['Price']*.54,2)
        tables['Inventory'].append({'Catégorie de produits':p['Category'],'Quantité disponible':stock-reserved,'Valeur':round(stock*cost,2),'Produit/Genre pour facturation':p['GlobalCategory'],'Quantité inventoriée':stock,'Emplacement_1':'Central Warehouse','Produit/Code-barres':p['Barcode'],'Produit':p['Product'],'Emplacement_2':'Main Rack','Quantité réservée':reserved,"Date d'entrée":(date(2026,10,7)-timedelta(days=rng.randint(7,270))).isoformat(),'Produit/Prix de vente_1':p['Price'],'Produit/Prix de vente_2':p['Price'],'Produit/Coût':cost,'Produit/Fournisseurs':p['Publisher'],'Produit/Editeur':p['Publisher'],'Produit/Département':p['Category'],'Produit/ID':f'PROD-{i+1:04d}','Collection':p['Collection']})
        if i%3!=0:
            c=rng.choice(customers);qty=rng.randint(20,700);when=date(2026,10,6)-timedelta(days=rng.randint(1,65))
            tables['OpenOrders'].append({'Adresse de destination':'Demo fulfilment destination','Code client':c['CustomerID'],'Code-barres':p['Barcode'],'Date Commande':when.isoformat(),'Date de disponibilité':'2026-10-07','Demande':qty,'Département':p['Category'],'Editeur':p['Publisher'],'En Stock':stock-reserved,'Prix de vente':p['Price'],'Quantité':qty,'Réservé par':c['Customer'],'Transfert':'No','Valeur':round(qty*p['Price'],2),'Collection':p['Collection'],'Statut':'Open','Statut_Source':'confirmed','Statut_Code':'OPEN'})
    # Target values are generated from the demo sales scenario, never from original results.
    by_month_cat={}
    for r in tables['Sales_2026']:
        k=(r['Mois'],r['Catégorie 1']);by_month_cat[k]=by_month_cat.get(k,0)+r['Montant']
    for month in range(1,13):
        for cat in CATS:
            amount=by_month_cat.get((month,cat),by_month_cat.get((5,cat),1)*SEASON[month-1]/SEASON[4])
            if month==10:amount*=4.1
            budget=round(amount*rng.uniform(.91,1.34),2)
            tables['Budget_2026'].append({'DEPARTEMENT':cat,'MOIS':calendar.month_name[month],'BUDGET':budget,'NUMERO_DU_MOIS':month,'CATEGORIE':cat})
    for rep in REPS:
        for cat in CATS:
            actual=sum(r['Montant'] for r in tables['Sales_2026'] if r['Commercial']==rep and r['Catégorie 1']==cat)
            tables['SalesRepBudget'].append({'DEPARTEMENT':cat,'COMMERCIAL':rep,'BUDGET':round(actual*rng.uniform(1.02,1.33),2),'CATEGORIE':cat})
    return {'seed':seed,'products':products,'customers':customers,'tables':tables}

def m_expression(rows,schema):
    names=[x['name'] for x in schema]
    payload=[[row.get(n,None) for n in names] for row in rows]
    blob=base64.b64encode(zlib.compress(json.dumps(payload,ensure_ascii=False,separators=(',',':')).encode('utf-8'))[2:-4]).decode()
    chunks=',\n'.join('"'+blob[i:i+3000]+'"' for i in range(0,len(blob),3000))
    ms={'String':'type text','Int64':'Int64.Type','Double':'type number','DateTime':'type datetime','Decimal':'type number','Boolean':'type logical'}
    types=', '.join('{"'+x['name'].replace('"','""')+'", '+ms.get(x['type'],'type text')+'}' for x in schema)
    cols=', '.join('"'+n.replace('"','""')+'"' for n in names)
    return 'let\n    Payload = Text.Combine({'+chunks+'}),\n    Rows = Json.Document(Binary.Decompress(Binary.FromText(Payload, BinaryEncoding.Base64), Compression.Deflate)),\n    Source = Table.FromRows(Rows, {'+cols+'}),\n    Typed = Table.TransformColumnTypes(Source, {'+types+'}, "en-US")\nin\n    Typed'

def replace_partition(file,expr):
    t=file.read_text(encoding='utf-8-sig')
    match=re.search(r'(^\tpartition [^\n]+\n\t\tmode: import\n\t\tsource =)[^\n]*(?:\n\t{3,}[^\n]*|\n(?=\n))*',t,re.M)
    if not match:raise RuntimeError('Partition not found: '+str(file))
    block=match[1]+' ```\n'+'\n'.join('\t\t\t'+line for line in expr.splitlines())+'\n\t\t\t```\n'
    file.write_text(t[:match.start()]+block+t[match.end():],encoding='utf-8')

def write_project(root,seed=SEED):
    root=Path(root);data=root/'data';data.mkdir(parents=True,exist_ok=True)
    schema=json.loads((data/'schema.json').read_text(encoding='utf-8-sig'))
    demo=generate(seed)
    model=root/'Bookstore Insights.SemanticModel/definition/tables'
    for name,rows in demo['tables'].items():
        fields=[c['name'] for c in schema[name]]
        with (data/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
            writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
        replace_partition(model/(name+'.tmdl'),m_expression(rows,schema[name]))
    domestic=[p for p in demo['products'] if p['Category']=='Domestic Schoolbooks']
    entries=',\n'.join('{'+', '.join('"'+p[k].replace('"','""')+'"' for k in ['Barcode','Product','Collection'])+'}' for p in domestic)
    replace_partition(model/'Collections.tmdl','DATATABLE("CodeBarre", STRING, "Titre", STRING, "Collection", STRING, {\n'+entries+'\n})')
    (data/'catalog.json').write_text(json.dumps(demo['products'],ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    sales=demo['tables']['Sales_2026'];previous=demo['tables']['Sales_2025'];last=max(r['Date'] for r in sales)
    validation={'seed':seed,'dataClassification':'independently generated synthetic data','reportDate':last,'productCount':len(demo['products']),'customerCount':len(demo['customers']),'rows':{k:len(v) for k,v in demo['tables'].items()},'totals':{'revenue':round(sum(r['Montant'] for r in sales),2),'units':sum(r['Quantité'] for r in sales),'customersServed':len({r['Code_Client'] for r in sales}),'previousYearRevenueToDate':round(sum(r['TOTAL_HT'] for r in previous if r['Date']<='2025-10-06'),2),'previousYearRevenueThroughReportingMonth':round(sum(r['TOTAL_HT'] for r in previous if r['Mois']<=10),2),'budgetToDate':round(sum(r['BUDGET'] for r in demo['tables']['Budget_2026'] if r['NUMERO_DU_MOIS']<=10),2),'inventoryValue':round(sum(r['Valeur'] for r in demo['tables']['Inventory']),2),'openOrderValue':round(sum(r['Valeur'] for r in demo['tables']['OpenOrders']),2)},'files':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(data.glob('*.csv'))}}
    checks=root/'checks';checks.mkdir(exist_ok=True)
    (checks/'synthetic-data-validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
    return validation

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    if len(sys.argv)>1:root=Path(sys.argv[1])
    print(json.dumps(write_project(root),indent=2))
