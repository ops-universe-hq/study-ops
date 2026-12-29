for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if b*c<a else "NO")
