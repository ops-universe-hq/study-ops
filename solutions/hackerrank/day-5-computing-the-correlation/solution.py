import sys
read=sys.stdin.buffer.readline
n=int(read())
m=p=c=mm=pp=cc=mp=pc=cm=0
for _ in range(n):
    x,y,z=map(int,read().split())
    m+=x
    p+=y
    c+=z
    mm+=x*x
    pp+=y*y
    cc+=z*z
    mp+=x*y
    pc+=y*z
    cm+=z*x
def corr(a,b,aa,bb,ab):
    norm=((n*aa-a*a)*(n*bb-b*b))**0.5
    print(f'{(n*ab-a*b)/norm:.2f}' if norm else '0.00')
corr(m,p,mm,pp,mp)
corr(p,c,pp,cc,pc)
corr(c,m,cc,mm,cm)
