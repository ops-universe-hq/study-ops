class Solution:
    def lenLongestFibSubseq(self,arr):
        index={v:i for i,v in enumerate(arr)}
        dp={}
        ans=0
        for j,b in enumerate(arr):
            for k in range(j+1,len(arr)):
                a=arr[k]-b
                if a>=b: break
                if a in index:
                    dp[j,k]=dp.get((index[a],j),2)+1
                    ans=max(ans,dp[j,k])
        return ans
