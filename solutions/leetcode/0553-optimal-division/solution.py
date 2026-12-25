class Solution:
    def optimalDivision(self, nums: list[int]) -> str:
        if len(nums) == 1:
            return str(nums[0])
        if len(nums) == 2:
            return f"{nums[0]}/{nums[1]}"

        res = f"{nums[0]}/(" + "/".join(map(str, nums[1:])) + ")"
        return res
