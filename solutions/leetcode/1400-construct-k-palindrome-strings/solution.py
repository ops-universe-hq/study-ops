class Solution:
    def canConstruct(self,s,k):
        from collections import Counter
        return sum(v%2 for v in Counter(s).values())<=k<=len(s)
