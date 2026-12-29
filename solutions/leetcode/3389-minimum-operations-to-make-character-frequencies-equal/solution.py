class Solution:
    def makeStringGood(self, s):
        from collections import Counter
        freq = Counter(s)
        a = [freq[chr(97+i)] for i in range(26)]
        ans = len(s)
        for k in range(1,max(a)+1):
            dp = [0]*28
            for i in range(25,-1,-1):
                x = a[i]
                dp[i] = min(x,abs(k-x))+dp[i+1]
                if i<25 and a[i+1]<k:
                    excess = x-k if x>=k else x
                    pair = max(excess,k-a[i+1])
                    dp[i] = min(dp[i],pair+dp[i+2])
            ans = min(ans,dp[0])
        return ans
