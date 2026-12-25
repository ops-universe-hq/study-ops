class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        lo=0;hi=sum(candies)//k
        while lo<hi:
            mid=(lo+hi+1)//2
            if sum(x//mid for x in candies)>=k:lo=mid
            else:hi=mid-1
        return lo
