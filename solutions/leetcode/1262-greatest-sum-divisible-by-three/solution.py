class Solution:
    def maxSumDivThree(self,nums):
        d=[0,-1,-1]
        for x in nums:
            for v in d[:]:
                if v>=0:
                    y=v+x
                    d[y%3]=max(d[y%3],y)
        return d[0]
