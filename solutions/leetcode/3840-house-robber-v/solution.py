class Solution:
    def rob(self, nums, colors):
        prev = best = 0
        for i,x in enumerate(nums):
            base = prev if i and colors[i]==colors[i-1] else best
            prev,best = best,max(best,base+x)
        return best
