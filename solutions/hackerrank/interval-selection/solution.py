for _ in range(int(input())):
    n=int(input())
    intervals=[]
    for i in range(n):
        l,r=map(int,input().split())
        intervals.append((r,l))
    a=b=-10**30
    ans=0
    for r,l in sorted(intervals):
        if a<l:
            ans+=1
            if b<l: b=r
            else: a,b=b,r
    print(ans)
