for _ in range(int(input())):
    a,b=map(int,input().split())
    s=a+b
    while a!=b:
        a,b=max(a,b)//2,min(a,b)
    print(s-a-b)
