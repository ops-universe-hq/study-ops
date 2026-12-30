class Solution:
    def maximumSum(self, nums):
        groups = [[],[],[]]
        for x in sorted(nums,reverse=True):
            groups[x%3].append(x)
        best = max((sum(g[:3]) for g in groups if len(g)>=3),default=0)
        if all(groups):
            best = max(best,sum(g[0] for g in groups))
        return best
