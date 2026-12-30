import sys
read=sys.stdin.buffer.readline
n,c=map(int,read().split())
pairs=[]
for _ in range(n):
    x,y=sorted(map(int,read().split()))
    pairs.append((min(y-x,c-y+x),x,y))
def build(a):
    x0=min(t[1] for t in a)
    x1=max(t[1] for t in a)
    y0=min(t[2] for t in a)
    y1=max(t[2] for t in a)
    cap=max(a)[0]
    if len(a)<=12: return cap,x0,x1,y0,y1,a,None
    k=1 if x1-x0>=y1-y0 else 2
    a.sort(key=lambda t:t[k])
    m=len(a)//2
    return cap,x0,x1,y0,y1,build(a[:m]),build(a[m:])
tree=build(pairs)
best=0
pairs.sort(reverse=True)
for limit,x,y in pairs:
    if limit<=best or best==c//4: break
    stack=[tree]
    while stack and best<limit:
        cap,l,r,u,v,a,b=stack.pop()
        if cap<=best: continue
        d=best+1
        if l>x-d and r<x+d or u>x-d and v<x+d: continue
        if l>y-d and r<y+d or u>y-d and v<y+d: continue
        if v<y-c+d or l>x+c-d: continue
        if r<y-c+d or u>x+c-d: continue
        if d*2>y-x and (l>x-d and r<y+d or u>x-d and v<y+d): continue
        if b:
            stack.extend((a,b))
        else:
            for z,i,j in a:
                t=min(limit,z,abs(i-x),abs(j-y),abs(i-y),abs(j-x),c-j+x,c-y+i)
                if t>best: best=t
print(best)
