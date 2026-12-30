for _ in range(int(input())):
    a,b,c=map(int,input().split())
    v=list(map(int,input().split()))
    print(max(sum(v[:b-1]),sum(v[c:])))
