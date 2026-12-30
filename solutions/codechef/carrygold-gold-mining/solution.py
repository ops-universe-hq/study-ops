for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if (a+1)*c>=b else "NO")
