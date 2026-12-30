n,r,s=map(int,input().split())
a=list(map(int,input().split()))
if (r+s)%2 or r<s:
    print(0)
    raise SystemExit
u,v=(r+s)//2,(r-s)//2
mod=1000000007
d=[{} for _ in range(n+1)]
d[0][0]=1
for i,x in enumerate(a):
    for j in range(i+1,0,-1):
        row=d[j]
        for y,c in d[j-1].items():
            if y+x<=u: row[y+x]=(row.get(y+x,0)+c)%mod
print(sum(row.get(u,0)*row.get(v,0) for row in d[1:])%mod)
