class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        total_ones = sum(nums)
        n = len(nums)
        if total_ones == 0 or total_ones == n:
            return 0

        extended_nums = nums + nums
        current_ones = sum(extended_nums[:total_ones])
        max_ones = current_ones

        for i in range(total_ones, len(extended_nums)):
            current_ones += extended_nums[i] - extended_nums[i - total_ones]
            if current_ones > max_ones:
                max_ones = current_ones

        return total_ones - max_ones
