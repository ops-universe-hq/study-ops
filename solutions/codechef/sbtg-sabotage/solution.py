for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(1+max(0,sum(x>b+100*c for x in map(int,input().split()))-c))
