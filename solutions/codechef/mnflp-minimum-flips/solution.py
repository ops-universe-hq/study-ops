for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(-1 if len(a)%2 else abs(sum(a))//2)
