for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(sum(max(x,y) for x,y in zip(a[:len(a)//2],reversed(a))))
