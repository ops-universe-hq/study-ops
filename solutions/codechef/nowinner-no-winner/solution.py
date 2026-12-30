for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print("YES" if min(abs(a-b),abs(b-c),abs(c-a))<=d else "NO")
