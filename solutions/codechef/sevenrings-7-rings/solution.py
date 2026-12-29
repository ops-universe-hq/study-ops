for _ in range(int(input())):
    a,b=map(int,input().split())
    print("YES" if 10000<=a*b<100000 else "NO")
