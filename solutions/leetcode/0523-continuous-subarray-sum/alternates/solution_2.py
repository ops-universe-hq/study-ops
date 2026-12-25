class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        seen={0:-1};total=0
        for i,x in enumerate(nums):
            total+=x;key=total%k if k else total
            if key in seen:
                if i-seen[key]>=2:return True
            else:seen[key]=i
        return False
