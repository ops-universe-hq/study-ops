class Solution:
    def occurrencesOfElement(self, nums, queries, x):
        pos = [i for i,v in enumerate(nums) if v==x]
        return [pos[k-1] if k<=len(pos) else -1 for k in queries]
