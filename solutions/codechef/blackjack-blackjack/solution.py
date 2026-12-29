for _ in range(int(input())):
    a,b=map(int,input().split())
    print(21-a-b if a+b>=11 else -1)
