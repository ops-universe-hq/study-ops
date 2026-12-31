import sys
n,k,*a=map(int,sys.stdin.buffer.read().split())
P=1000000007
dp=[1]+[0]*k
real=(1,1,0,-1,-1,-1,0,1)
for i,x in enumerate(a,1):
    u=pow(2,x//2,P)
    ways=(u*u*(1+(x&1))+2*real[x%8]*u)*250000002%P
    for j in range(min(i,k),0,-1):
        dp[j]=(dp[j]+ways*dp[j-1])%P
print(dp[k])
