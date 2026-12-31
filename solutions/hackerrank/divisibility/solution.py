import sys
read=sys.stdin.buffer.readline
p,q=map(int,read().split())
s=[c-48 for c in read().strip()]
n=len(s)
m=p
d=0
while m%2==0 or m%5==0:
    if m%2==0:m//=2
    if m%5==0:m//=5
    d+=1
qs=[tuple(map(int,read().split())) for _ in range(q)]
out=[0]*q
f=p//m
if m==1 and d==1:
    a=[0]
    b=[0]
    for i,x in enumerate(s,1):
        t=int(x%p==0)
        a.append(a[-1]+t)
        b.append(b[-1]+i*t)
    for i,(l,r) in enumerate(qs):
        l-=1
        out[i]=b[r]-b[l]-l*(a[r]-a[l])
else:
    vals=[0]*(n+1)
    ids={0:0}
    v=0
    w=1
    for i in range(n-1,-1,-1):
        v=(v+s[i]*w)%m
        vals[i]=ids.setdefault(v,len(ids))
        w=w*10%m
    B=int(1.7*n/q**0.5)+1
    jobs=[]
    for i,(l,r) in enumerate(qs):
        l-=1
        if r-l>=d:
            b=l//B
            jobs.append((b,r if b%2==0 else -r,l,i))
    jobs.sort()
    def run():
        l=0
        r=-1
        t=0
        a=vals
        c=[0]*(len(ids)+1)
        if d==0:
            for b,y,x,i in jobs:
                y=abs(y)
                while r<y:
                    r+=1
                    z=a[r]
                    t+=c[z]
                    c[z]+=1
                while l>x:
                    l-=1
                    z=a[l]
                    t+=c[z]
                    c[z]+=1
                while r>y:
                    z=a[r]
                    c[z]-=1
                    t-=c[z]
                    r-=1
                while l<x:
                    z=a[l]
                    c[z]-=1
                    t-=c[z]
                    l+=1
                out[i]=t
            return
        e=c.copy()
        ends=[]
        v=0
        for j,h in enumerate(s,1):
            v=(v*10+h)%f
            if j>=d:ends.append(a[j] if not v else -1)
        for b,y,x,i in jobs:
            y=abs(y)-d
            while r<y:
                r+=1
                c[a[r]]+=1
                z=ends[r]
                t+=c[z]
                e[z]+=1
            while l>x:
                l-=1
                e[ends[l]]+=1
                z=a[l]
                t+=e[z]
                c[z]+=1
            while r>y:
                z=ends[r]
                e[z]-=1
                t-=c[z]
                c[a[r]]-=1
                r-=1
            while l<x:
                z=a[l]
                c[z]-=1
                t-=e[z]
                e[ends[l]]-=1
                l+=1
            out[i]=t
    run()
    for k in range(1,min(d,n+1)):
        acc=[0]
        v=0
        w=10**k
        for j,h in enumerate(s):
            v=(v*10+h)%w
            acc.append(acc[-1]+(v%p==0))
        for i,(l,r) in enumerate(qs):
            if r-l+1>=k:out[i]+=acc[r]-acc[l+k-2]
print(*out,sep='\n')
