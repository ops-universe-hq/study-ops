import sys
n,*a=map(int,sys.stdin.buffer.read().split())
N=1<<16
f=[0]*N
x=0
f[0]=1
for v in a:
    x^=v
    f[x]+=1
def transform(f):
    h=1
    while h<N:
        for i in range(0,N,2*h):
            for j in range(i,i+h):
                u,v=f[j],f[j+h]
                f[j]=u+v
                f[j+h]=u-v
        h*=2
transform(f)
f=[y*y for y in f]
transform(f)
f[0]-=(n+1)*N
best=max(f)
print(f.index(best),best//(2*N))
