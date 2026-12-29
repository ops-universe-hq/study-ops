for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(1+sum(x!=y for x,y in zip(a,a[1:]))-len(set(a)))
