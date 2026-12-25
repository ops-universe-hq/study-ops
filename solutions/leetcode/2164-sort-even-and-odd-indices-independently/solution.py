class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        even = sorted(nums[0::2])
        odd = sorted(nums[1::2], reverse=True)

        result = [0] * len(nums)
        result[0::2] = even
        result[1::2] = odd

        return result
