for _ in range(int(input())):
    a,b=map(int,input().split())
    print(sorted(map(int,input().split()))[-b]-1)
