for _ in range(int(input())):
    movies=[tuple(map(int,input().split())) for i in range(int(input()))]
    print(min((p for r,p in movies if r>=7),default=-1))
