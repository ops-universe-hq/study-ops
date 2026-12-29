for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    x=max(0,50*(len(a)+1)-sum(a))
    print(x if x<=100 else -1)
