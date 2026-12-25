class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            x = 0
            y = 0
            for j in range(i, n):
                if nums[j] % 2 == 0:
                    x += 1
                else:
                    y += 1
                if y > 0 and x * b <= a * y:
                    ans += 1
        return ans
