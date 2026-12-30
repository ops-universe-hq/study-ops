for _ in range(int(input())):
    a,b,c=map(int,input().split())
    lo=hi=h=0
    for x in map(int,input().split()):
        h+=1 if b<=x<=c else -1
        lo=min(lo,h)
        hi=max(hi,h)
    print(hi,lo)
