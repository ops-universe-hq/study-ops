for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(0 if a*b<=c*c else 1 if min(a,b)<=c*c else 2)
