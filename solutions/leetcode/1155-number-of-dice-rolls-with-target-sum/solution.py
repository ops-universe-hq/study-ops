class Solution:
    def numRollsToTarget(self,n,k,target):
        d=[1]+[0]*target
        for _ in range(n):
            r=[0]*(target+1)
            window=0
            for i in range(1,target+1):
                window+=d[i-1]
                if i>k: window-=d[i-k-1]
                r[i]=window%1000000007
            d=r
        return d[target]
