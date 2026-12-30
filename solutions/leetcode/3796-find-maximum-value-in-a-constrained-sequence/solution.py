class Solution:
    def findMaxVal(self, n, restrictions, diff):
        cap = [float('inf')]*n
        cap[0] = 0
        for i,v in restrictions:
            cap[i] = min(cap[i],v)
        for i,d in enumerate(diff):
            cap[i+1] = min(cap[i+1],cap[i]+d)
        for i in reversed(range(n-1)):
            cap[i] = min(cap[i],cap[i+1]+diff[i])
        return max(cap)
