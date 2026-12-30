for _ in range(int(input())):
    n,m=map(int,input().split())
    lo,hi=1,n+1
    while lo<hi:
        k=(lo+hi)//2
        q,r=divmod(n,k)
        edges=(n*n-r*(q+1)**2-(k-r)*q*q)//2
        if edges>=m: hi=k
        else: lo=k+1
    print(lo)
