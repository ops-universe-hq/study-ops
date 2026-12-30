n=int(input())
a=list(map(int,input().split()))
M=1000000007
f=[1]
for i in range(1,n+1): f.append(f[-1]*i%M)
k=a.count(0)
missing=[1]*(n+1)
missing[0]=0
for x in a: missing[x]=0
for i in range(1,n+1): missing[i]+=missing[i-1]
bit=[0]*(n+1)
z=0
total=k*(k-1)//2
for x in a:
    if x: total+=k-missing[x]
ans=f[k]
for i,x in enumerate(a):
    if x:
        j=x
        smaller=x-1
        while j:
            smaller-=bit[j]
            j&=j-1
        value=smaller*f[k]-z*missing[x]*f[k-1]
        j=x
        while j<=n:
            bit[j]+=1
            j+=j&-j
        total-=k-missing[x]
    else:
        value=total*f[k-1]-z*f[k]*500000004
        z+=1
    ans=(ans+value*f[n-i-1])%M
print(ans)
