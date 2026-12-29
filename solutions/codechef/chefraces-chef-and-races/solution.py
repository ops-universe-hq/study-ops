for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(len({a,b}-{c,d}))
