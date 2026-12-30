class Solution:
    def countStableSubarrays(self,nums,queries):
        n=len(nums)
        end=[n]*n
        for i in range(n-2,-1,-1):
            end[i]=end[i+1] if nums[i]<=nums[i+1] else i+1
        pref=list(accumulate((x-i for i,x in enumerate(end)),initial=0))
        ans=[]
        for l,r in queries:
            j=bisect_right(end,r,l,r+1)
            t=r+1-j
            ans.append(pref[j]-pref[l]+t*(t+1)//2)
        return ans
