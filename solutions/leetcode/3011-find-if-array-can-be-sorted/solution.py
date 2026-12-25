class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
        prev_max = 0
        i = 0
        n = len(nums)
        while i < n:
            bits = nums[i].bit_count()
            j = i
            mn = mx = nums[i]
            while j < n and nums[j].bit_count() == bits:
                mn = min(mn, nums[j]); mx = max(mx, nums[j]); j += 1
            if mn < prev_max: return False
            prev_max = mx
            i = j
        return True
