for _ in range(int(input())):
    a,b=map(int,input().split())
    k=5*((b+3)//4)-b
    print(k if k<=a else -1)
