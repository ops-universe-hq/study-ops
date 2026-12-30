for _ in range(int(input())):
    a,b=map(int,input().split())
    print("%.6f"%(a*b*9/10 if a>1000 else a*b))
