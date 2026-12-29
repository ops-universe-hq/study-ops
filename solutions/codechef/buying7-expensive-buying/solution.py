for _ in range(int(input())):
    a,b=map(int,input().split())
    print(sum(sorted(map(int,input().split()),reverse=True)[:b]))
