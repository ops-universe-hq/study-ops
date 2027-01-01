for _ in range(int(input())):
    a,b=map(int,input().split())
    v=[x for x in map(int,input().split()) if x!=b]
    print("YES" if v==v[::-1] else "NO")
