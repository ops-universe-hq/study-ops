class Solution:
    def combinationSum4(self,nums,target):
        d=[1]
        for i in range(1,target+1):
            d.append(sum(d[i-x] for x in nums if x<=i))
        return d[-1]
