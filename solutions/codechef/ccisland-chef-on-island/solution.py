for _ in range(int(input())):
    a,b,c,d,n=map(int,input().split())
    print("YES" if a>=c*n and b>=d*n else "NO")
