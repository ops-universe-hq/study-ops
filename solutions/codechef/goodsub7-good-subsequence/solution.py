for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(1+sum((x+y)%2 for x,y in zip(a,a[1:])))
