for _ in range(int(input())):
    a,b,c=map(int,input().split())
    points=(map(int,input().split()) for i in range(a))
    print(min(abs(x-b)+abs(y-c) for x,y in points))
