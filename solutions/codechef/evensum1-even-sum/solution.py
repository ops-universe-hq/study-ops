for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    s=sum(a)
    print("YES" if any((s-x)%2==0 for x in a) else "NO")
