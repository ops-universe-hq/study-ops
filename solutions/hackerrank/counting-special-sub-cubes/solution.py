import sys
read=sys.stdin.readline
for _ in range(int(read())):
    n=int(read())
    a=list(map(int,read().split()))
    ans=[a.count(1)]
    for s in range(n,1,-1):
        p=s*s
        b=[]
        for i in range(s-1):
            for j in range(s-1):
                start=i*p+j*s
                for k in range(start,start+s-1):
                    h=k+p
                    b.append(max(a[k],a[k+1],a[k+s],a[k+s+1],
                                 a[h],a[h+1],a[h+s],a[h+s+1]))
        a=b
        ans.append(a.count(n-s+2))
    print(*ans)
