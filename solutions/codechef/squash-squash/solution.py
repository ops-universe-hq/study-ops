for _ in range(int(input())):
    a,b=map(int,input().split())
    s=input().strip()
    print("YES" if 1+sum(x!=y for x,y in zip(s,s[1:]))<=b<=a else "NO")
