for _ in range(int(input())):
    n,m,s=map(int,input().split())
    if n<=2:
        print(s)
        continue
    k=n-1
    last=max(1,m-k*(k-1)//2)
    q,r=divmod(s,k)
    ans=min(m+(s-k)*last,q*m+r*last)
    if r and last>1:
        ans=min(ans,(q+1)*m-(k-r)*(k-r+1)//2)
    print(ans)
