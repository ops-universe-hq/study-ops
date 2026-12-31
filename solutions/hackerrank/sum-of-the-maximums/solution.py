import sys
read=sys.stdin.buffer.readline
n,q=map(int,read().split())
a=list(map(int,read().split()))
def build(arr):
    dp=[0]*(n+1)
    acc=[0]*(n+1)
    st=[]
    for i,x in enumerate(arr):
        while st and arr[st[-1]]<=x:
            st.pop()
        j=st[-1] if st else -1
        dp[i]=dp[j]+(i-j)*x
        acc[i]=acc[i-1]+dp[i]
        st.append(i)
    return dp,acc
end,pref=build(a)
start,suff=build(a[::-1])
start=start[:-1][::-1]
suff=suff[:-1][::-1]
rmq=[list(range(n))]
step=1
while step*2<=n:
    z=rmq[-1]
    rmq.append([i if a[i]>=a[j] else j for i,j in zip(z,z[step:])])
    step*=2
out=[]
for _ in range(q):
    l,r=map(int,read().split())
    l-=1
    b=(r-l).bit_length()-1
    row=rmq[b]
    i,j=row[l],row[r-(1<<b)]
    m=i if a[i]>=a[j] else j
    left=suff[l]-suff[m]-(m-l)*start[m]
    right=pref[r-1]-pref[m]-(r-1-m)*end[m]
    out.append(left+right+(m-l+1)*(r-m)*a[m])
print(*out,sep='\n')
