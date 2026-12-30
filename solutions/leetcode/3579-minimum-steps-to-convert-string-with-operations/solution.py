class Solution:
    def minOperations(self,word1,word2):
        def cost(a,b):
            cnt=Counter()
            ans=0
            for x,y in zip(a,b):
                if x==y: continue
                if cnt[y,x]: cnt[y,x]-=1
                else:
                    cnt[x,y]+=1
                    ans+=1
            return ans
        dp=[0]
        for j in range(1,len(word1)+1):
            best=j
            for i in range(j):
                a,b=word1[i:j],word2[i:j]
                best=min(best,dp[i]+min(cost(a,b),1+cost(a[::-1],b)))
            dp.append(best)
        return dp[-1]
