n,c=map(int,input().split())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
if sum(a)<sum(b):
    print(0)
    raise SystemExit
need=ans=0
for j in range(2*n-1,-1,-1):
    i=j%n
    if need+b[i]>c:
        print(0)
        raise SystemExit
    need=max(0,need+b[i]-a[i])
    if j<n and need==0: ans+=1
print(ans)
