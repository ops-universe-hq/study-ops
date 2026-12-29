for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(sum(b<=v<=c for v in map(int,input().split())))
