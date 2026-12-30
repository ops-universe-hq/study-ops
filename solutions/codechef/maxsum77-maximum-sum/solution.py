for _ in range(int(input())):
    a,b=map(int,input().split())
    v=list(map(int,input().split()))
    m=a-b
    best=s=sum(v[:m])
    for i in range(m,a):
        s+=v[i]-v[i-m]
        best=max(best,s)
    print(best)
