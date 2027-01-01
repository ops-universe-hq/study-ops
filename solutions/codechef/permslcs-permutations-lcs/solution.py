import sys
input=sys.stdin.buffer.readline
def solve(n,a,b,c,output):
    if b+c-a>n or a*b*c<n:
        print('NO')
        return
    print('YES')
    if not output:return
    d=max(0,(a+b+c-n-1)//2)
    a-=d
    b-=d
    c-=d
    n-=d
    pre=list(range(1,d+1))
    if a*b*c<n:
        pre.pop()
        tail=list(range(d+3,d+n+1))
        print(*pre,d,d+1,d+2,*tail)
        print(*pre,*tail[::-1],d+1,d,d+2)
        print(*pre,*tail[::-1],d,d+2,d+1)
        return
    pts=[(i,0,0) for i in range(a)]+[(0,j,0) for j in range(1,b)]+[(0,0,k) for k in range(1,c)]
    for i in range(a):
        if len(pts)==n:break
        for j in range(b):
            if len(pts)==n:break
            for k in range(c):
                if len(pts)==n:break
                if (i!=0)+(j!=0)+(k!=0)>1:pts.append((i,j,k))
    ids={p:i+d+1 for i,p in enumerate(pts)}
    for s,t,r in [(1,1,1),(1,-1,-1),(-1,1,-1)]:
        print(*pre,*(ids[p] for p in sorted(pts,key=lambda x:(s*x[0],t*x[1],r*x[2]))))
for _ in range(int(input())):
    solve(*map(int,input().split()))
