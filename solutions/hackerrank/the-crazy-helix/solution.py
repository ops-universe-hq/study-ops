import sys,random
read=sys.stdin.buffer.readline
n,q=map(int,read().split())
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
        P[b]=u
        S[u]-=k
        return a,u
    a,b=split(R[u],k-S[l]-1)
    R[u]=a
    P[a]=u
    S[u]=k
    return u,b
def merge(a,b):
    if not a or not b:return a or b
    if W[a]>W[b]:
        push(a)
        S[a]+=S[b]
        R[a]=merge(R[a],b)
        P[R[a]]=a
        return a
    push(b)
    S[b]+=S[a]
    L[b]=merge(a,L[b])
    P[L[b]]=b
    return b
stack=[]
for i in range(1,n+1):
    last=0
    while stack and W[stack[-1]]<W[i]:
        last=stack.pop()
        S[last]=S[L[last]]+S[R[last]]+1
    if stack:
        R[stack[-1]]=i
        P[i]=stack[-1]
    L[i]=last
    P[last]=i
    stack.append(i)
root=stack[0]
for i in reversed(stack):S[i]=S[L[i]]+S[R[i]]+1
out=[]
for _ in range(q):
    t,x,*args=map(int,read().split())
    if t==1:
        a,c=split(root,args[0])
        a,b=split(a,x-1)
        F[b]^=1
        root=merge(merge(a,b),c)
        P[root]=0
    elif t==2:
        i=x
        k=S[L[i]]+1
        while True:
            if F[i]:k=S[i]+1-k
            j=P[i]
            if not j:break
            if i==R[j]:k+=S[L[j]]+1
            i=j
        out.append(f'element {x} is at position {k}')
    else:
        u=root
        k=x
        while True:
            push(u)
            v=S[L[u]]+1
            if k==v:break
            if k<v:u=L[u]
            else:
                k-=v
                u=R[u]
        out.append(f'element at position {x} is {u}')
print(*out,sep='\n')
