for _ in range(int(input())):
    d,x,a,b,c=map(int,input().split())
    s=d*x
    print(c if s>=42 else b if s>=21 else a if s>=10 else 0)
