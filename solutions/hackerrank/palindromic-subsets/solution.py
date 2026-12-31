import sys
read=sys.stdin.buffer.readline
n,q=map(int,read().split())
N=1<<(n-1).bit_length()
tree=[0]*(2*N)
lazy=tree.copy()
mask=(1<<26)-1
for i,x in enumerate(read().strip()): tree[N+i]=1<<(x-97)
for j in range(N-1,0,-1): tree[j]=tree[2*j]|tree[2*j+1]
def rotate(x,d):
    if not d:return x
    return ((x<<d)&mask)|(x>>(26-d))
def update(j,l,r):
    if a<=l and r<=b:
        lazy[j]=(lazy[j]+delta)%26
        tree[j]=rotate(tree[j],delta)
        return
    mid=(l+r)//2
    if a<=mid: update(2*j,l,mid)
    if b>mid: update(2*j+1,mid+1,r)
    tree[j]=rotate(tree[j*2]|tree[j*2+1],lazy[j])
def query(j,l,r):
    if a<=l and r<=b:return tree[j]
    mid=(l+r)//2
    z=0
    if a<=mid: z=query(2*j,l,mid)
    if b>mid: z|=query(2*j+1,mid+1,r)
    return rotate(z,lazy[j])
P=1000000007
out=[]
for _ in range(q):
    t,a,b,*x=map(int,read().split())
    if t==1:
        delta=x[0]%26
        update(1,0,N-1)
    else:
        d=query(1,0,N-1).bit_count()
        out.append(str(((d+1)*pow(2,b-a+1-d,P)-1)%P))
print('\n'.join(out))
