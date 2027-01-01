for _ in range(int(input())):
    a,b=map(int,input().split())
    print("YES" if abs(a-2*b)<=1 else "NO")
