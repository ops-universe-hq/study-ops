class Solution:
    def subsets(self,nums):
        ans=[[]]
        for x in nums:
            ans += [a+[x] for a in ans]
        return ans
