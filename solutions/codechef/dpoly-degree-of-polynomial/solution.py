for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(max(i for i,x in enumerate(a) if x))
