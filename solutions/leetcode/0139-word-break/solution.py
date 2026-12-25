class Solution:
    def wordBreak(self, s, wordDict):
        words=set(wordDict)
        lengths={len(w) for w in words}
        dp=[True]+[False]*len(s)
        for i in range(1,len(s)+1):
            dp[i]=any(k<=i and dp[i-k] and s[i-k:i] in words for k in lengths)
        return dp[-1]
