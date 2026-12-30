for _ in range(int(input())):
    a,b=map(int,input().split())
    print(1+sum(a>=b*b*k for k in (19,25,30)))
