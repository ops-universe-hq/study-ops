for _ in range(int(input())):
    a,b=map(int,input().split())
    print("YES" if -1<=b-a<=2 else "NO")
