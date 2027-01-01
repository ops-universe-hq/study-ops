P=998244353
n=int(input())
inv=[0,1]+[0]*(n-1)
for i in range(2,n+1):
    inv[i]=P-P//i*inv[P%i]%P
a,b,c=1,0,0
ic=1
out=[]
for k in range(n):
    x=(13*k*k+(2-10*n)*k+4*n*n-n)%P
    y=((-39*(k-1)+48*n+6)*(k-1)-21*n*n-3*n)%P
    z=27*(k-2-n)**2%P
    t=(x*a+y*b+z*c)%P
    a,b,c=t*inv[k+1]%P*inv[k+1]%P,a,b
    ic=ic*(k+1)%P*inv[n-k]%P
    out.append(a*ic%P*ic%P)
print(*out)
