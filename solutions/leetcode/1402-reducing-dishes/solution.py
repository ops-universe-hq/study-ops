class Solution:
    def maxSatisfaction(self, satisfaction):
        ans = s = 0
        for v in sorted(satisfaction,reverse=True):
            s += v
            if s<=0:
                break
            ans += s
        return ans
