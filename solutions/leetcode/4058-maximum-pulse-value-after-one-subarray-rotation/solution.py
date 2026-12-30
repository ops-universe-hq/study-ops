class Solution:
    def maxValue(self, nums):
        pref = gain = 0
        best = [-float('inf')]*2
        for i,x in enumerate(nums):
            sign = 1 if i%2 == 0 else -1
            pref += sign*x
            for j,s in enumerate((1,-1)):
                best[j] = max(best[j],2*pref+(s-sign)*x)
            gain = max(gain,best[i%2]-2*pref)
        return pref+gain
