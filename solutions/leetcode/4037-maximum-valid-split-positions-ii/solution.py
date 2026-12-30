class Solution:
    def maxValidSplits(self,nums):
        n=len(nums)
        def score(a):
            p=list(accumulate(a,gcd))
            s=list(accumulate(reversed(a),gcd))
            return max(0,len(a)-1-p.index(p[-1])-s.index(s[-1]))
        ans=score(nums)
        p=list(accumulate(nums,gcd,initial=0))
        s=list(accumulate(reversed(nums),gcd,initial=0))[::-1]
        for i in range(n):
            if gcd(p[i],s[i+1])!=p[n]:
                ans=max(ans,score(nums[:i]+nums[i+1:]))
        return ans
