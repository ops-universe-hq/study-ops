for _ in range(int(input())):
    v=list(map(int,input().split()))
    print(1 if sum(v[:3])>sum(v[3:]) else 2)
