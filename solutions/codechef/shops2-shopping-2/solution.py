for _ in range(int(input())):
    a,b=map(int,input().split())
    x=list(map(int,input().split()))
    y=list(map(int,input().split()))
    print(b+min(sum(x),sum(y),b+sum(map(min,x,y))))
