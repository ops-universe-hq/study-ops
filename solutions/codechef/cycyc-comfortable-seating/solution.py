for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print("YES" if a.count(min(a))>=2 else "NO")
