for _ in range(int(input())):
    a,b=map(int,input().split())
    d=a-b
    print(-d if d<=0 else (d+1)//2+d%2)
