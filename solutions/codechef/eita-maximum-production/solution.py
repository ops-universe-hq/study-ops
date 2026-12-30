for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(max(7*b,a*c+(7-a)*d))
