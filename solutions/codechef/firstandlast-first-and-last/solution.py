for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(max(x+a[i-1] for i,x in enumerate(a)))
