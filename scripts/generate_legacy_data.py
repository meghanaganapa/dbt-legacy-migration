"""Creates SYNTHETIC 'legacy reporting database' extracts as dbt seeds.
Deliberately messy: duplicates, mixed-case status, text dates, missing region.
Also writes legacy_monthly_report.csv = what the OLD report showed (cleaned the old way),
so the new dbt report can be reconciled against it."""
import csv, random, datetime as dt
random.seed(42)
regions=["VIC","NSW","QLD","WA",""]  # "" = missing in legacy
cust=[(i,f"Customer {i}",random.choice(regions)) for i in range(1,61)]
prod=[(i,f"Product {i}",random.choice(["Hardware","Software","Services"]),round(random.uniform(10,500),2)) for i in range(1,26)]
orders=[];lines=[];lid=1
for oid in range(1000,1400):
    c=random.choice(cust)[0]
    d=dt.date(2026,1,1)+dt.timedelta(days=random.randint(0,270))
    ds=d.strftime("%d/%m/%Y") if oid%7 else d.isoformat()   # two legacy date formats
    st=random.choice(["Shipped","SHIPPED","shipped","Cancelled","CANCELLED","Open"])
    orders.append((oid,c,ds,st))
    for _ in range(random.randint(1,4)):
        p=random.choice(prod);q=random.randint(1,10)
        lines.append((lid,oid,p[0],q,p[3])); lid+=1
orders.append(orders[5])            # exact duplicate order row (legacy bug)
def w(name,hdr,rows):
    with open(f"seeds/{name}.csv","w",newline="") as f:
        cw=csv.writer(f);cw.writerow(hdr);cw.writerows(rows)
w("legacy_customers",["customer_id","customer_name","region"],cust)
w("legacy_products",["product_id","product_name","category","unit_price"],prod)
w("legacy_orders",["order_id","customer_id","order_date","status"],orders)
w("legacy_order_lines",["line_id","order_id","product_id","quantity","unit_price"],lines)
# OLD report logic: de-dup orders, exclude cancelled, missing region -> 'Unknown', sum qty*price by month+region
seen=set();om={}
for o in orders:
    if o[0] in seen: continue
    seen.add(o[0]);om[o[0]]=o
cm={c[0]:c for c in cust};agg={}
for l in lines:
    o=om[l[1]]
    if o[3].lower()=="cancelled": continue
    ds=o[2];d=dt.datetime.strptime(ds,"%d/%m/%Y").date() if "/" in ds else dt.date.fromisoformat(ds)
    k=(d.strftime("%Y-%m"),cm[o[1]][2] or "Unknown");agg[k]=round(agg.get(k,0)+l[3]*l[4],2)
w("legacy_monthly_report",["sales_month","region","total_sales"],[(m,r,round(v,2)) for (m,r),v in sorted(agg.items())])
print("orders",len(orders),"lines",len(lines),"report rows",len(agg))
