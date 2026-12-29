for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(sum(a)-min(x+y for x,y in zip(a,a[1:]))//2)
