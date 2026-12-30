class Solution:
    def shortestDistance(self, s, word1, word2):
        a = b = -1
        ans = len(s)
        for i,w in enumerate(s):
            if w == word1:
                a = i
            if w == word2:
                b = i
            if min(a,b)>=0:
                ans = min(ans,abs(a-b))
        return ans if ans<len(s) else -1
