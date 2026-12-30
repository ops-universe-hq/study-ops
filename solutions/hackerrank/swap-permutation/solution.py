n,k=map(int,input().split())
M=1000000007
a=[1]+[0]*k
b=a.copy()
for i in range(2,n+1):
    s=0
    t=[0]*(k+1)
    for j in range(k+1):
        s+=a[j]
        if j>=i: s-=a[j-i]
        t[j]=s%M
    a=t
    for j in range(min(k,i-1),0,-1):
        b[j]=(b[j]+(i-1)*b[j-1])%M
print(sum(a[k%2::2])%M,sum(b)%M)
