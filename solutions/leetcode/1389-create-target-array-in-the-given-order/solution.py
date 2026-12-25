class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        target = []
        for n, i in zip(nums, index):
            target.insert(i, n)
        return target
