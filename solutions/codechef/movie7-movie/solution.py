for _ in range(int(input())):
    n,m,a,b,c=map(int,input().split())
    print(n*a+m*b-min(n,m)*(a+b-c))
