class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        num_set = set(nums)
        for x in nums:
            rev_x = int(str(x)[::-1])
            if rev_x not in num_set:
                return x
        return -1
