n,m,k=map(int,input().split())
cells={}
for i in range(1,n+1):
    for j,v in enumerate(input(),1):
        if v!='#': cells[i,j]=v
        if v=='A': start=(i,j)
jump={}
for _ in range(k):
    a,b,c,d=map(int,input().split())
    jump[a,b]=(c,d)
    jump[c,d]=(a,b)
rev={x:[] for x in cells}
edges={}
q=[]
for x,v in cells.items():
    if v=='%': q.append(x)
    if v not in 'AO': continue
    i,j=x
    edges[x]=[]
    for y in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
        if y in cells:
            z=jump.get(y,y)
            edges[x].append(z)
            rev[z].append(x)
good=set(q)
for x in q:
    for y in rev[x]:
        if y not in good:
            good.add(y)
            q.append(y)
if start not in good:
    print(0)
    raise SystemExit
nodes=[x for x in edges if x in good and x!=start]+[start]
ids={x:i for i,x in enumerate(nodes)}
rows=[]
for i,x in enumerate(nodes):
    r={i:float(len(edges[x])),-1:0.0}
    for y in edges[x]:
        if cells[y]=='%': r[-1]+=1
        elif y in ids:
            j=ids[y]
            r[j]=r.get(j,0)-1
    rows.append(r)
for i,r in enumerate(rows[:-1]):
    pivot=r.pop(i)
    for a in rows[i+1:]:
        if i in a:
            f=a.pop(i)/pivot
            for j,v in r.items(): a[j]=a.get(j,0)-v*f
print(rows[-1][-1]/rows[-1][len(rows)-1])
