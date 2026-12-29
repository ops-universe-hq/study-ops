for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(("Draw","Bob","Alice")[(a,b,c).index(min(a,b,c))])
