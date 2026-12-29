for _ in range(int(input())):
    a,b=map(int,input().split())
    print(a+max(0,a-b))
