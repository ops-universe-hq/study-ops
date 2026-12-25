class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        target = sum(nums) % p

        if target == 0:
            return 0

        n = len(nums)
        prefix = 0
        result = n
        seen = {0: -1}

        for i, num in enumerate(nums):
            prefix = (prefix + num) % p
            needed = (prefix - target) % p

            if needed in seen:
                result = min(result, i - seen[needed])

            seen[prefix] = i

        return result if result < n else -1
