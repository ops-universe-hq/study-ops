class Solution:
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:
        import bisect
        heaters.sort();ans=0
        for h in houses:
            i=bisect.bisect_left(heaters,h)
            ans=max(ans,min(abs(heaters[j]-h) for j in (i-1,i) if 0<=j<len(heaters)))
        return ans
