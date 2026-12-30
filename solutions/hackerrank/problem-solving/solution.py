import sys
read=sys.stdin.buffer.readline
for _ in range(int(read())):
    n,k=map(int,read().split())
    a=list(map(int,read().split()))
    g=[[j for j in range(i+1,n) if abs(a[i]-a[j])>=k] for i in range(n)]
    match=[-1]*n
    seen=[-1]*n
    def visit(i):
        for j in g[i]:
            if seen[j]==turn: continue
            seen[j]=turn
            if match[j]<0 or visit(match[j]):
                match[j]=i
                return 1
        return 0
    ans=n
    for turn in range(n-1,-1,-1): ans-=visit(turn)
    print(ans)
