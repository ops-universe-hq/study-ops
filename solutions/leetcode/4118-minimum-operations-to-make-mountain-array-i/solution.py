class Solution:
    def minOperations(self, nums):
        if len(nums)<3:
            return -1
        from itertools import accumulate
        m = max(nums)+len(nums)
        inf = 10**12
        up = [inf]+[abs(nums[0]-j) for j in range(1,m+1)]
        down = [inf]*(m+1)
        for i,x in enumerate(nums[1:],1):
            if i>=2:
                suffix = list(accumulate(map(min,up[::-1],down[::-1]),min))
                down = [inf]+[suffix[m-j-1]+abs(j-x) for j in range(1,m)]+[inf]
            pref = list(accumulate(up,min))
            up = [inf]+[pref[j-1]+abs(j-x) for j in range(1,m+1)]
        return min(down)
