for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if c<=a*b and c%b==0 else "NO")
