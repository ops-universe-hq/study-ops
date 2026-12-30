class Solution:
    def maxXorSubsequences(self,nums):
        basis={}
        for x in nums:
            while x:
                j=x.bit_length()
                if j not in basis:
                    basis[j]=x
                    break
                x^=basis[j]
        ans=0
        for j in sorted(basis,reverse=True):
            ans=max(ans,ans^basis[j])
        return ans
