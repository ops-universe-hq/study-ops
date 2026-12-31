import sys
it=iter(map(int,sys.stdin.buffer.read().split()))
n,m=next(it),next(it)
p=[0,0]+[next(it) for _ in range(n-1)]
kids=[[] for _ in p]
for i in range(2,n+1):kids[p[i]].append(i)
cost={}
for _ in range(m):
    price,k=next(it),next(it)
    cost[k]=cost.get(k,0)+price
order=[1]
for i in order:order.extend(kids[i])
idx=[0]*len(p)
chains=[]
for i in reversed(order):
    if len(kids[i])==1:
        idx[i]=idx[kids[i][0]]
        chains[idx[i]][0]+=1
    else:
        idx[i]=len(chains)
        chains.append([1,[idx[x] for x in kids[i]]])
def groups(k):
    lengths=[]
    ans=0
    for size,children in chains:
        best=k
        for j in children:
            x=lengths[j]
            if x<best:best=x
        full,rem=divmod(best+size-1,k)
        ans+=full
        lengths.append(rem+1)
    return ans
keys=sorted(cost)
sums=[0]
for i in keys:sums.append(sums[-1]+cost[i])
def calc(l,r,hi,lo):
    if r<=l:return 0
    if hi==lo:return hi*(sums[r]-sums[l])
    j=(l+r)//2
    v=groups(keys[j])
    return v*cost[keys[j]]+calc(l,j,hi,v)+calc(j+1,r,v,lo)
print(calc(0,len(keys),n,sum(not kids[i] for i in order))%1000000007)
