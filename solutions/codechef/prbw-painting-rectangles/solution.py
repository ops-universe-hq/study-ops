import sys
input=sys.stdin.buffer.readline
def solve():
    n,q=map(int,input().split())
    rect=[tuple(map(int,input().split())) for _ in range(n)]
    ops=[]
    for _ in range(q):
        a=list(map(int,input().split()))
        if a[0]==1:ops.append((a[1]-1,a[2]))
        else:
            ops.append((a[1]-1,len(rect)+2))
            rect.append(tuple(a[2:]))
    m=len(rect)
    ys=sorted(set(y for _,l,_,r in rect for y in (l,r)))
    rank={y:i for i,y in enumerate(ys)}
    events=[]
    for i,(x,y,u,v) in enumerate(rect):
        events.append((x,i))
        events.append((u,~i))
    events.sort()
    owner=[m]*len(ys)
    chunks=[0]*(1+len(ys)//256)
    mask=0
    children=[[] for _ in range(m+1)]
    for x,t in events:
        i=t if t>=0 else ~t
        l=rank[rect[i][1]]
        r=rank[rect[i][3]]
        if t>=0:
            b=l>>8
            z=chunks[b]&((1<<(l&255))-1)
            if not z:
                b=(mask&((1<<b)-1)).bit_length()-1
                if b>=0:z=chunks[b]
            parent=owner[256*b+z.bit_length()-1] if b>=0 else m
            children[parent].append(i)
            owner[l]=i
            owner[r]=parent
        for y in (l,r):
            b=y>>8
            if not chunks[b]:mask|=1<<b
            chunks[b]^=1<<(y&255)
            if not chunks[b]:mask^=1<<b
    tin=[0]*m
    tout=[0]*m
    stack=children[m]
    size=1<<((m-1).bit_length())
    active=[0]*(2*size)
    blue=[0]*(2*size)
    lazy=[-1]*(2*size)
    j=0
    while stack:
        t=stack.pop()
        if t<0:
            tout[~t]=j
        else:
            tin[t]=j
            active[size+j]=int(t<n)
            j+=1
            stack.append(~t)
            stack.extend(children[t])
    for k in range(size-1,0,-1):
        active[k]=active[2*k]+active[2*k+1]
    def update(k,l,r,a,b,c):
        if a<=l and r<=b:
            if c>=2:
                active[k]=c-2
                blue[k]=0
            else:
                blue[k]=active[k]*c
                lazy[k]=c
            return
        h=(l+r)//2
        j=2*k
        z=lazy[k]
        if z>=0:
            lazy[k]=-1
            lazy[j]=lazy[j+1]=z
            blue[j]=active[j]*z
            blue[j+1]=active[j+1]*z
        if a<h:update(j,l,h,a,b,c)
        if b>h:update(j+1,h,r,a,b,c)
        blue[k]=blue[j]+blue[j+1]
        active[k]=active[j]+active[j+1]
    ids=list(range(n))
    out=[]
    for i,c in ops:
        u=ids[i]
        if c<2:
            update(1,0,size,tin[u],tout[u],c)
        else:
            update(1,0,size,tin[u],tin[u]+1,2)
            ids[i]=v=c-2
            update(1,0,size,tin[v],tin[v]+1,3)
        out.append(blue[1])
    print(*out,sep='\n')
for _ in range(int(input())):
    solve()
