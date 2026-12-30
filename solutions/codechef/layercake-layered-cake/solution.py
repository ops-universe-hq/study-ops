from bisect import bisect_left
for _ in range(int(input())):
    a,b=map(int,input().split())
    x=list(map(int,input().split()))
    y=list(map(int,input().split()))
    y.sort()
    print(sum(bisect_left(y,v) for v in x))
