for _ in range(int(input())):
    a,b=map(int,input().split())
    p=list(map(int,input().split()))
    v=list(map(int,input().split()))
    print(max((v[i]+v[j] for i in range(a) for j in range(i) if p[i]+p[j]-min(100,max(p[i],p[j])//2)<=b),default=0))
