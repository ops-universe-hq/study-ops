class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0] * n
        left = 0
        right = n - 1
        pos = n - 1

        while left <= right:
            l_val = nums[left] * nums[left]
            r_val = nums[right] * nums[right]

            if l_val > r_val:
                res[pos] = l_val
                left += 1
            else:
                res[pos] = r_val
                right -= 1
            pos -= 1

        return res
