class Solution:
    def maxTotalFruits(self, fruits, startPos, k):
        i = ans = total = 0
        for j,(r,v) in enumerate(fruits):
            total += v
            while i<=j:
                l = fruits[i][0]
                if r-l+min(abs(startPos-l),abs(startPos-r))<=k:
                    break
                total -= fruits[i][1]
                i += 1
            ans = max(ans,total)
        return ans
