class Solution:
    def subsetsWithDup(self,nums):
        out=[[]]
        start=0
        for i,x in enumerate(sorted_nums:=sorted(nums)):
            k=len(out)
            if not i or sorted_nums[i-1]!=x: start=0
            out.extend([a+[x] for a in out[start:]])
            start=k
        return out
