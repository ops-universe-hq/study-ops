for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(min(sum(sorted(a)[:2]),min(x+y//2 for x,y in zip(a,a[1:]))))
