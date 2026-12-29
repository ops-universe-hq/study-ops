class Solution:
    def lexicographicallySmallestArray(self, nums, limit):
        order = sorted(range(len(nums)),key=nums.__getitem__)
        ans = nums[:]
        i = 0
        while i<len(nums):
            j = i+1
            while j<len(nums) and nums[order[j]]-nums[order[j-1]]<=limit:
                j += 1
            group = order[i:j]
            for dest,src in zip(sorted(group),group):
                ans[dest] = nums[src]
            i = j
        return ans
