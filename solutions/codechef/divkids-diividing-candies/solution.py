for _ in range(int(input())):
    a,b=map(int,input().split())
    print(max((x for x in map(int,input().split()) if x%b==0),default=0))
