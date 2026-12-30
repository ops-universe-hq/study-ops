for _ in range(int(input())):
    a,b=map(int,input().split())
    q,r=divmod(b,2*a)
    print(q*(b+r+1)+r)
