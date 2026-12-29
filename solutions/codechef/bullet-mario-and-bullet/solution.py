for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(max(0,c-b//a))
