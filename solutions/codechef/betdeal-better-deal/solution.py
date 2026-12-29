for _ in range(int(input())):
    a,b=map(int,input().split())
    x,y=100-a,200-2*b
    print("BOTH" if x==y else "FIRST" if x<y else "SECOND")
