for _ in range(int(input())):
    v=list(map(int,input().split()))
    x,y=sum(v[::2]),sum(v[1::2])
    print(0 if x==y else 1 if x>y else 2)
