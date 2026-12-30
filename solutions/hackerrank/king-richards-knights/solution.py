import sys
read=sys.stdin.buffer.readline
n=int(read())
m=int(read())
x=y=1
ops=[]
for _ in range(m):
    a,b,d=map(int,read().split())
    ops.append((a,b,d,x,y))
    x,y=y+a-b,a+b+d-x
ops.append((0,0,0,x,y))
for _ in range(int(read())):
    r,c=divmod(int(read()),n)
    rows=(r,c,-r,-c)
    cols=(c,-r,-c,r)
    l,h=0,m
    while l<h:
        i=(l+h)//2
        a,b,d,x,y=ops[i]
        if 0<=rows[i%4]+x-a<=d and 0<=cols[i%4]+y-b<=d:
            l=i+1
        else: h=i
    _,_,_,x,y=ops[l]
    print(rows[l%4]+x,cols[l%4]+y)
