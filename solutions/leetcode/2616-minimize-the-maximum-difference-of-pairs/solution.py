class Solution:
    def minimizeMax(self, nums, p):
        nums.sort()
        lo,hi = 0,nums[-1]-nums[0]
        while lo<hi:
            mid = (lo+hi)//2
            pairs = 0
            i = 1
            while i<len(nums):
                if nums[i]-nums[i-1]<=mid:
                    pairs += 1
                    i += 1
                i += 1
            if pairs>=p:
                hi = mid
            else:
                lo = mid+1
        return lo
