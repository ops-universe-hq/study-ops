from decimal import Decimal,getcontext
getcontext().prec=6000000
getcontext().Emax=6000000
r,c=map(int,input().split())
a=[[int(x)+20 for x in input().split()] for _ in range(r)]
h,w=map(int,input().split())
b=[[int(x)+20 for x in input().split()] for _ in range(h)]
def pack(g):
    return Decimal(''.join(str(x).zfill(9) for row in g for x in row))
x=pack(a)
y=pack([row[::-1]+[0]*(c-w) for row in b[::-1]])
s=str(x*y).zfill(9*((r+h)*c-1))
p=[[0]*(c+1)]
for row in a:
    z=0
    t=[0]
    for j,v in enumerate(row,1):
        z+=v*v
        t.append(z+p[-1][j])
    p.append(t)
base=sum(v*v for row in b for v in row)
best=10**18
for i in range(r-h+1):
    for j in range(c-w+1):
        k=9*((i+h-1)*c+j+w-1)
        score=base+p[i+h][j+w]-p[i][j+w]-p[i+h][j]+p[i][j]-2*int(s[k:k+9])
        if score<best:
            best=score
            ans=i+1,j+1
print(best)
print(*ans)
