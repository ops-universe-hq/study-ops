for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    x,y=a.count(1),a.count(2)
    print(x*(x-1)//2+y*(len(a)-y))
