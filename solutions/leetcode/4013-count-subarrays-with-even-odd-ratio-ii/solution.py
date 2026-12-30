class Solution:
    def countRatioSubarrays(self,nums,a,b):
        from sortedcontainers import SortedList
        seen=SortedList([0])
        ans=s=0
        for x in nums:
            s+=a if x%2 else -b
            ans+=seen.bisect_right(s)
            seen.add(s)
        return ans
