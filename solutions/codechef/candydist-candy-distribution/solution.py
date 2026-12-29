for _ in range(int(input())):
    a,b=map(int,input().split())
    print("YES" if a%(2*b)==0 else "NO")
