for _ in range(int(input())):
    a,b=map(int,input().split())
    print(max(0,(b-a+7)//8))
