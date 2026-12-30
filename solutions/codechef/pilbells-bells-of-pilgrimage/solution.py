for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(d+5*(c+min(b,c))+20*(a==c))
