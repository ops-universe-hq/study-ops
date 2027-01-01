import sys
input=sys.stdin.buffer.readline
P=998244353
fact=[1]
for i in range(1,5002):fact.append(fact[-1]*i%P)
def solve():
    n,m=map(int,input().split())
    parent=list(range(n+1))
    side=[0]*(n+1)
    diff=[1]*(n+1)
    size=[1]*(n+1)
    def root(x):
        v=0
        while parent[x]!=x:
            v^=side[x]
            x=parent[x]
        return x,v
    f=[1]
    for i in range(n):
        f.append(f[-1]*(n-i)*pow(i+1,P-2,P)%P)
    mul=pow(fact[n+1],P-2,P)
    half=(P+1)//2
    out=[]
    ans=1
    for _ in range(m):
        u,v=map(int,input().split())
        if not mul:
            out.append(0)
            continue
        a,x=root(u)
        b,y=root(v)
        flip=x^y^1
        if a==b:
            if flip:mul=ans=0
        else:
            if size[a]<size[b]:a,b=b,a
            parent[b]=a
            side[b]=flip
            size[a]+=size[b]
            for d in (abs(diff[a]),abs(diff[b])):
                if d:
                    for i in range(d,len(f)-d):
                        f[i]=(f[i]-f[i-d])%P
                    del f[-d:]
                else:mul=mul*half%P
            diff[a]+=(-1 if flip else 1)*diff[b]
            d=abs(diff[a])
            if d:
                f.extend([0]*d)
                for i in range(len(f)-1,d-1,-1):
                    f[i]=(f[i]+f[i-d])%P
            else:mul=mul*2%P
            offset=(n+1-len(f))//2
            val=0
            for i in range(len(f)):
                j=i+offset
                val+=f[i]*(fact[j]*fact[n-j]%P)
            ans=val%P*mul%P
        out.append(ans)
    print(*out,sep='\n')
for _ in range(int(input())):solve()
