class Solution:
    def minDeletion(self, nums: list[int]) -> int:
        kept=[];deleted=0
        for x in nums:
            if len(kept)%2 and kept[-1]==x:deleted+=1
            else:kept.append(x)
        return deleted+(len(kept)%2)
