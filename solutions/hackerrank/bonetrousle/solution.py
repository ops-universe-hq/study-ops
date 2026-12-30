for _ in range(int(input())):
    n,k,b=map(int,input().split())
    extra=n-b*(b+1)//2
    if not 0<=extra<=b*(k-b):
        print(-1)
        continue
    q,r=divmod(extra,b)
    print(*(i+q+(i>b-r) for i in range(1,b+1)))
