for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if max(a,c)<=b else "NO")
