class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        out=[]
        for i in range(0,len(nums),2): out.extend([nums[i+1]]*nums[i])
        return out
