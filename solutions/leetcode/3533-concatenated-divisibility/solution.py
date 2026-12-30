class Solution:
    def concatenatedDivisibility(self,nums,k):
        nums.sort()
        mul = [pow(10,len(str(x)),k) for x in nums]
        @cache
        def find(mask,r):
            if not mask: return () if r==0 else None
            for i,x in enumerate(nums):
                if mask>>i&1:
                    tail = find(mask^(1<<i),(r*mul[i]+x)%k)
                    if tail is not None: return (x,)+tail
        return list(find((1<<len(nums))-1,0) or ())
