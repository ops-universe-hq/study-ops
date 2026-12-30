for _ in range(int(input())):
    a,b=map(int,input().split())
    print(1+sum(a+b>k for k in (2,10,60)))
