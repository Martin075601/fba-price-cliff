"""Check the calculator's numbers. Every line item is rounded to the cent, like a bill."""
import json
from decimal import Decimal as D, ROUND_HALF_UP
# tier | weight | under-$10, $10-$50 and above-$50 base fees, each 2026 then 2027
R = """S|<=2oz|2.43 2.64 3.32 3.75 3.58 4.31
S|2-4oz|2.49 2.72 3.42 3.78 3.68 4.34
S|4-6oz|2.56 2.80 3.45 3.92 3.71 4.47
S|6-8oz|2.66 2.83 3.54 3.97 3.80 4.53
S|8-10oz|2.77 2.87 3.68 4.06 3.94 4.62
S|10-12oz|2.82 2.92 3.78 4.16 4.04 4.73
S|12-14oz|2.92 2.96 3.91 4.30 4.17 4.85
S|14-16oz|2.95 2.99 3.96 4.32 4.22 4.88
L|<=4oz|2.91 2.91 3.73 3.79 3.99 4.35
L|4-8oz|3.13 3.13 3.95 4.01 4.21 4.57
L|8-12oz|3.38 3.38 4.20 4.26 4.46 4.83
L|12-16oz|3.78 3.78 4.60 4.67 4.86 5.23
L|1-1.25lb|4.22 4.22 5.04 5.19 5.30 5.75
L|1.25-1.5lb|4.60 4.60 5.42 5.57 5.68 6.14
L|1.5-1.75lb|4.75 4.75 5.57 5.72 5.83 6.29
L|1.75-2lb|5.00 5.00 5.82 5.98 6.08 6.54
L|2-2.25lb|5.10 5.10 5.92 6.08 6.18 6.64
L|2.25-2.5lb|5.28 5.28 6.10 6.26 6.36 6.83
L|2.5-2.75lb|5.44 5.44 6.26 6.42 6.52 6.99
L|2.75-3lb|5.85 5.85 6.67 6.85 6.93 7.41
L|3lb base|6.15 6.15 6.97 7.16 7.23 7.73"""
q=lambda x:D(x).quantize(D('.01'),ROUND_HALF_UP)
K=('lo26','lo27','mid26','mid27','hi26','hi27')
rows=[dict(tier=l.split('|')[0],w=l.split('|')[1],**dict(zip(K,l.split('|')[2].split()))) for l in R.splitlines()]
def band(p): return 'lo' if D(p)<10 else 'mid' if D(p)<=50 else 'hi'
def bill(r,p,y,ref='.15'):
    p=D(p); f=D(r[band(p)+y]); a=q(p*D(ref)); b=q(f*D('1.035')); return dict(price=p,ref=a,fee=f,ful=b,net=p-a-b)
def catch(r,base,start,y,ref='.15'):
    """first price from which every higher price in the band nets at least the base"""
    t=bill(r,base,y,ref)['net']; last=None
    p=D(start)
    while p<D(start)+4:
        if bill(r,p,y,ref)['net']<t: last=p
        p+=D('.01')
    return last+D('.01') if last is not None else D(start)
out=[]
for ref in ('.15','.08'):
    c={'26':[0,0,0],'27':[0,0,0]}; ds=[]
    for r in rows:
        d={y:bill(r,'10.99',y,ref)['net']-bill(r,'9.99',y,ref)['net'] for y in('26','27')}
        for y in d: c[y][0 if d[y]<=D('-.02') else 1 if abs(d[y])<=D('.01') else 2]+=1
        o=dict(tier=r['tier'],w=r['w'],d26=str(d['26']),d27=str(d['27']),c26=str(catch(r,'9.99','10.00','26',ref)),c27=str(catch(r,'9.99','10.00','27',ref)),c50=str(catch(r,'50.00','50.01','27',ref)),step10=str(D(r['mid27'])-D(r['lo27'])),step50=str(D(r['hi27'])-D(r['mid27'])))
        ds.append(o)
        if ref=='.15': out.append({**r,**o})
        print(ref,*o.values())
    print(ref,'[less, within 1c, more]',c)
r=rows[1]
for y in('26','27'):
    for p in('9.99','10.00','10.99','11.99','50.00','50.01','50.99'): print(y,p,{k:str(v) for k,v in bill(r,p,y).items()})
print('11.99 beats 9.99 in',sum(bill(r,'11.99','27')['net']>bill(r,'9.99','27')['net'] for r in rows),'/21; min gain',min(bill(r,'11.99','27')['net']-bill(r,'9.99','27')['net'] for r in rows))
curve=[[float(D(c)/100),float(bill(r,D(c)/100,'27')['net'])] for r in [rows[1]] for c in range(850,1301)]
json.dump(dict(rows=out,curve=curve),open('facts.json','w'))
