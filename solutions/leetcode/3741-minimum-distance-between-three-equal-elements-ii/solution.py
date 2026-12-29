class Solution:
    def minimumDistance(self, nums):
        from collections import defaultdict
        pos = defaultdict(list)
        best = float('inf')
        for i,x in enumerate(nums):
            pos[x].append(i)
            if len(pos[x])>=3:
                best = min(best,2*(i-pos[x][-3]))
        return -1 if best==float('inf') else best
