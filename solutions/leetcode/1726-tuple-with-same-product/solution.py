from collections import defaultdict

class Solution:
    def tupleSameProduct(self, nums: list[int]) -> int:
        product_counts = defaultdict(int)
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                product_counts[nums[i] * nums[j]] += 1

        total_tuples = 0
        for count in product_counts.values():
            if count > 1:
                total_tuples += 8 * (count * (count - 1) // 2)

        return total_tuples
