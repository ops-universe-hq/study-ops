class Solution:
    def getSumAbsoluteDifferences(self,nums):
        total=sum(nums)
        left=0
        out=[]
        for i,x in enumerate(nums):
            out.append(total-2*left+(2*i-len(nums))*x)
            left+=x
        return out
