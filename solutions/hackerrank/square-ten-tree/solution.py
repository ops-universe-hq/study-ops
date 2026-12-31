from decimal import Decimal,getcontext
a=input().strip()
b=input().strip()
ctx=getcontext()
ctx.prec=4*len(b)+20
ctx.Emax=ctx.prec+100
a=str(Decimal(a)-1)
left=[]
right=[]
level=0
width=1
while a!=b:
    u=str(Decimal(a[:-width] or '0')+int(bool(a[-width:].strip('0'))))
    v=b[:-width] or '0'
    if len(u)>len(v) or (len(u)==len(v) and u>=v):
        left.append((level,str(Decimal(b)-Decimal(a))))
        break
    x=a[-width:].lstrip('0')
    y=b[-width:].lstrip('0')
    if x: left.append((level,str(Decimal('1'+'0'*width)-Decimal(x))))
    if y: right.append((level,y))
    a,b=u,v
    if level: width*=2
    level+=1
print(len(left)+len(right))
for i,x in left+right[::-1]: print(i,x)
