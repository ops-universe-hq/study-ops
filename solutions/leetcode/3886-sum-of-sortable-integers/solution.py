class Solution:
    def sortableIntegers(self,nums):
        n=len(nums)
        drops=[0]
        for a,b in pairwise(nums): drops.append(drops[-1]+int(a>b))
        target=sorted(nums)
        def valid(k):
            for l in range(0,n,k):
                r=l+k-1
                if drops[r]-drops[l]+(nums[r]>nums[l])>1: return False
                if min(nums[l:r+1])!=target[l] or max(nums[l:r+1])!=target[r]: return False
            return True
        return sum(k for k in range(1,n+1) if n%k==0 and valid(k))
