class Solution:
    def dominantIndices(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        suffix_sum = 0

        for i in range(n - 2, -1, -1):
            suffix_sum += nums[i + 1]
            count_elements = n - 1 - i
            if nums[i] * count_elements > suffix_sum:
                count += 1

        return count
