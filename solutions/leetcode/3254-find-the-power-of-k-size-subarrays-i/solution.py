class Solution:
    def resultsArray(self, nums: list[int], k: int) -> list[int]:
        run=1;ans=[]
        for i,x in enumerate(nums):
            if i and x==nums[i-1]+1:run+=1
            elif i:run=1
            if i>=k-1:ans.append(x if run>=k else -1)
        return ans
