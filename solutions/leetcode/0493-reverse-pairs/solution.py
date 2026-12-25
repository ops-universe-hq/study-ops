class Solution:
    def reversePairs(self, nums):
        def count(l,r):
            if r-l<2: return 0
            m=(l+r)//2
            ans=count(l,m)+count(m,r)
            j=m
            for i in range(l,m):
                while j<r and nums[i]>2*nums[j]:
                    j+=1
                ans+=j-m
            nums[l:r]=sorted(nums[l:r])
            return ans
        return count(0,len(nums))
