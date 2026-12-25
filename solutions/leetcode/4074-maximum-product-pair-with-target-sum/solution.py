class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        best_product = float('-inf')
        best_pair = [-1, -1]

        n = len(nums)
        for i in range(n):
            for j in range(n):
                if i != j and nums[i] + nums[j] == target and nums[i] > nums[j]:
                    prod = nums[i] * nums[j]
                    if prod > best_product:
                        best_product = prod
                        best_pair = [i, j]

        return best_pair
