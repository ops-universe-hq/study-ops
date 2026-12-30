for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if a%c==b%c==0 else "NO")
