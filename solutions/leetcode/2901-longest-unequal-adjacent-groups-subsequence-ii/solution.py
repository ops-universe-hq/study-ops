class Solution:
    def getWordsInLongestSubsequence(self, words, groups):
        n = len(words)
        dp = [1]*n
        prev = [-1]*n
        for i,a in enumerate(words):
            for j in range(i):
                b = words[j]
                if dp[j]>=dp[i] and groups[i]!=groups[j] and len(a)==len(b) and sum(x!=y for x,y in zip(a,b))==1:
                    dp[i] = dp[j]+1
                    prev[i] = j
        i = dp.index(max(dp))
        ans = []
        while i>=0:
            ans.append(words[i])
            i = prev[i]
        return ans[::-1]
