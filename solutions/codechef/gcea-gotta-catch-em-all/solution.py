for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(sum(min(b*x,c) for x in map(int,input().split())))
