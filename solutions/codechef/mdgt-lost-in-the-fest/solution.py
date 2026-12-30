for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(len(a)-1-next(i for i,x in enumerate(a) if x>=a[-1]))
