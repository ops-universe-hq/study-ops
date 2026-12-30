for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    b=map(int,input().split())
    print(sum(x<=2*y and y<=2*x for x,y in zip(a,b)))
