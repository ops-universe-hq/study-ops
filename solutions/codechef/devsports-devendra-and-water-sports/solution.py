for _ in range(int(input())):
    z,*costs=map(int,input().split())
    print("YES" if z>=sum(costs) else "NO")
