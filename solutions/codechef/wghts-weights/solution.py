for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print("YES" if a in (b,c,d,b+c,b+d,c+d,b+c+d) else "NO")
