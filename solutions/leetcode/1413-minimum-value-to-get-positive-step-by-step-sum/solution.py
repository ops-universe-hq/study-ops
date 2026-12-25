class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        min_sum = 0
        current_sum = 0
        for num in nums:
            current_sum += num
            if current_sum < min_sum:
                min_sum = current_sum
        return 1 - min_sum if min_sum < 0 else 1
