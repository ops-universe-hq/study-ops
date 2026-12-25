class Solution:
    def smallestDistancePair(self, nums, k):
        nums.sort()
        lo, hi = 0, nums[-1]-nums[0]
        while lo < hi:
            mid = (lo+hi)//2
            j = count = 0
            for i,x in enumerate(nums):
                while x-nums[j] > mid:
                    j += 1
                count += i-j
            if count >= k:
                hi = mid
            else:
                lo = mid+1
        return lo
