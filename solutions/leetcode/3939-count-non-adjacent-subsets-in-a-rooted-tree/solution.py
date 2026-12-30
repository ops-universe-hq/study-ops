class Solution:
    def countValidSubsets(self,parent,nums,k):
        mod=10**9+7
        n=len(nums)
        a=[[1]+[0]*(k-1) for _ in nums]
        b=[[0]*k for _ in nums]
        for i,x in enumerate(nums): b[i][x%k]=1
        def conv(x,y):
            z=[0]*(2*k)
            for i,v in enumerate(x):
                if v:
                    for j,w in enumerate(y): z[i+j]+=v*w
            return [(z[i]+z[i+k])%mod for i in range(k)]
        for i in range(n-1,0,-1):
            p=parent[i]
            b[p]=conv(b[p],a[i])
            a[p]=conv(a[p],[v+w for v,w in zip(a[i],b[i])])
        return (a[0][0]+b[0][0]-1)%mod
