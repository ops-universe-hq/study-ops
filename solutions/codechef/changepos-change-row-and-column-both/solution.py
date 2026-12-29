for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(0 if (a,b)==(c,d) else 1 if a!=c and b!=d else 2)
