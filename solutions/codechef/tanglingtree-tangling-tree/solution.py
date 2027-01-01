import sys
from heapq import heappush,heappop
input=sys.stdin.buffer.readline
class Bag:
    def __init__(self):
        self.d={}
        self.lo=[]
        self.hi=[]
        self.sign=1
        self.offset=self.mass=self.total=0

    def add(self,x,w):
        k=(x-self.offset)*self.sign
        if k not in self.d:
            heappush(self.lo,k)
            heappush(self.hi,-k)
            self.d[k]=0
        self.d[k]+=w
        self.mass+=w
        self.total+=x*w

    def flip(self,r):
        self.sign=-self.sign
        self.offset=r-self.offset
        self.total=r*self.mass-self.total

    def trim(self,w):
        h=self.hi if self.sign==1 else self.lo
        while self.mass>w:
            k=-h[0]*self.sign
            if k not in self.d:
                heappop(h)
                continue
            take=min(self.d[k],self.mass-w)
            self.total-=take*(self.offset+self.sign*k)
            self.mass-=take
            self.d[k]-=take
            if not self.d[k]:
                del self.d[k]
                heappop(h)

def solve():
    n=int(input())
    weights=list(map(int,input().split()))
    g=[[] for _ in range(n)]
    for _ in range(n-1):
        u,v,r=map(int,input().split())
        u-=1
        v-=1
        g[u].append((v,r))
        g[v].append((u,r))
    order=[0]
    parent=[-1]*n
    for u in order:
        for v,r in g[u]:
            if v!=parent[u]:
                parent[v]=u
                order.append(v)
    bags=[None]*n
    ans=0
    for u in reversed(order):
        b=Bag()
        cap=10**10
        for v,r in g[u]:
            cap=min(cap,r)
            if v==parent[u]:
                continue
            c=bags[v]
            bags[v]=None
            c.flip(r)
            if len(c.d)>len(b.d):
                b,c=c,b
            for k,w in c.d.items():
                b.add(c.offset+c.sign*k,w)
        b.add(cap,weights[u])
        b.trim(weights[u])
        ans+=b.total
        bags[u]=b
    print(ans)
for _ in range(int(input())):
    solve()
