for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print("YES" if a*a*d**3==b*b*c**3 else "NO")
