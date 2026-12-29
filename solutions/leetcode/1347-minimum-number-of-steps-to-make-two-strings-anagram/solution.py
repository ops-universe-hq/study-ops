class Solution:
    def minSteps(self,s,t):
        from collections import Counter
        return sum((Counter(s)-Counter(t)).values())
