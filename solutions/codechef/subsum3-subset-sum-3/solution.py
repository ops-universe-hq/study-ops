for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print("YES" if len(a)>=3 or sum(a)%3==0 or any(x%3==0 for x in a) else "NO")
