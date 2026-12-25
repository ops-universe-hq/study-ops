class Solution:
    def findMaximumXOR(self, nums):
        ans=0
        for bit in range(30,-1,-1):
            ans<<=1
            prefixes={x>>bit for x in nums}
            trial=ans+1
            if any((trial^p) in prefixes for p in prefixes):
                ans=trial
        return ans
