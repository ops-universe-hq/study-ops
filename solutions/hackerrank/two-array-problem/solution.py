import sys,random
read=sys.stdin.buffer.readline
import math
n,q=map(int,read().split())
values=[0]+list(map(int,read().split()))+list(map(int,read().split()))
n*=2
L=[0]*(n+1)
R=L.copy()
P=L.copy()
S=L.copy()
F=L.copy()
W=[random.random() for i in L]
def push(u):
    if F[u]:
        L[u],R[u]=R[u],L[u]
        F[L[u]]^=1
        F[R[u]]^=1
        F[u]=0
def split(u,k):
    if not u:return 0,0
    push(u)
    l=L[u]
    if k<=S[l]:
        a,b=split(l,k)
        L[u]=b

        S[u]-=k
        return a,u
    a,b=split(R[u],k-S[l]-1)
    R[u]=a

    S[u]=k
    return u,b
def merge(a,b):
    if not a or not b:return a or b
    if W[a]>W[b]:
        push(a)
        S[a]+=S[b]
        R[a]=merge(R[a],b)

        return a
    push(b)
    S[b]+=S[a]
    L[b]=merge(a,L[b])

    return b

def extract(u,l,r,out):
    if not u:return
    push(u)
    k=S[L[u]]+1
    if l<k:extract(L[u],l,r,out)
    if l<=k<=r:out.append(values[u])
    if r>k:extract(R[u],l-k,r-k,out)
rows=[0,0]
for i in range(1,n+1):
    S[i]=1
    j=int(i>n//2)
    rows[j]=merge(rows[j],i)
def circle(points):
    random.shuffle(points)
    x=y=0
    r=-1
    for i,(u,v) in enumerate(points):
        if (u-x)*(u-x)+(v-y)*(v-y)<=r:continue
        x,y,r=u,v,0
        for j in range(i):
            w,z=points[j]
            if (w-x)*(w-x)+(z-y)*(z-y)<=r:continue
            x,y=(w+u)/2,(z+v)/2
            dx,dy=w-u,z-v
            d=dx*dx+dy*dy
            r=d/4
            for k in range(j):
                h,t=points[k]
                if (h-x)*(h-x)+(t-y)*(t-y)<=r+1e-8:continue
                tx,ty=h-u,t-v
                det=2*(dx*ty-dy*tx)
                if not det:continue
                s=tx*tx+ty*ty
                x=u+(d*ty-s*dy)/det
                y=v+(s*dx-d*tx)/det
                r=((x-u)**2+(y-v)**2)*(1+1e-14)
    return x,y,r
def radius(points):
    if len(points)<16:return math.sqrt(circle(points)[2])
    basis=[min(points),max(points)]
    while True:
        x,y,r=circle(basis)
        far=None
        best=r+1e-8
        for u,v in points:
            a=u-x
            b=v-y
            d=a*a+b*b
            if d>best:
                best=d
                far=(u,v)
        if far is None:return math.sqrt(r)
        if far in basis or len(basis)>=20:return math.sqrt(circle(points)[2])
        basis.append(far)
out=[]
for _ in range(q):
    op,*args=map(int,read().split())
    if op==1:
        i,l,r=args
        a,c=split(rows[i],r)
        a,b=split(a,l-1)
        F[b]^=1
        rows[i]=merge(merge(a,b),c)
    elif op==2:
        i,l,r,s,t=args
        a,e=split(rows[i],t)
        a,d=split(a,s-1)
        a,c=split(a,r)
        a,b=split(a,l-1)
        rows[i]=merge(merge(a,d),merge(c,merge(b,e)))
    elif op==3:
        l,r=args
        a,c=split(rows[0],r)
        a,b=split(a,l-1)
        d,f=split(rows[1],r)
        d,e=split(d,l-1)
        rows[0]=merge(merge(a,e),c)
        rows[1]=merge(merge(d,b),f)
    else:
        l,r=args
        x=[]
        y=[]
        extract(rows[0],l,r,x)
        extract(rows[1],l,r,y)
        out.append('%.2f'%radius(list(zip(x,y))))
print(*out,sep='\n')
