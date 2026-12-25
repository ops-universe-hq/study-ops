class Solution:
    def findTargetSumWays(self, nums, target):
        from collections import Counter
        counts={0:1}
        for x in nums:
            nxt=Counter()
            for s,c in counts.items():
                nxt[s+x]+=c
                nxt[s-x]+=c
            counts=nxt
        return counts[target]
