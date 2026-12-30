for _ in range(int(input())):
    a,b=map(int,input().split())
    v=set(map(int,input().split()))
    x=max(b,min(v)+1)
    while x in v: x+=1
    print(x-b)
