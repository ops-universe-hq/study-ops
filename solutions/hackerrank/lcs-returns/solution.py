a,b=input(),input()
def masks(s):
    m={}
    for j,c in enumerate(s): m[c]=m.get(c,0)|(1<<j)
    return m
def step(d,c,m):
    x=d|m.get(c,0)
    return x & ~(x-((d<<1)|1))
m=masks(b)
rev=masks(b[::-1])
p=[0]
for c in a: p.append(step(p[-1],c,m))
target=p[-1].bit_count()
suffix=total=0
n=len(b)
for i in range(len(a),-1,-1):
    f=bin(p[i])[2:].zfill(n)[::-1]
    g=bin(suffix)[2:].zfill(n)
    score=suffix.bit_count()
    seen=set()
    for j,c in enumerate(b):
        score-=g[j]=='1'
        if score==target: seen.add(c)
        score+=f[j]=='1'
    total+=len(seen)
    if i: suffix=step(suffix,a[i-1],rev)
print(total)
