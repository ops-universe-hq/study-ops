for _ in range(int(input())):
    v=sorted(map(int,input().split()))
    print(100*next(i for i in range(6) if 10*i+sum(v[i:])>=35))
