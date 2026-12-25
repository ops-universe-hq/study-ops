class Solution:
    def getMaximumXor(self, nums: list[int], maximumBit: int) -> list[int]:
        n = len(nums)
        max_val = (1 << maximumBit) - 1

        current_xor = 0
        for num in nums:
            current_xor ^= num

        ans = []
        for i in range(n - 1, -1, -1):
            ans.append(current_xor ^ max_val)
            current_xor ^= nums[i]

        return ans
