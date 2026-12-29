for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    a.sort()
    print(min(a[-1]-a[1],a[-2]-a[0]) if len(a)>1 else 0)
