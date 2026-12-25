class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        return duration+sum(min(duration,timeSeries[i]-timeSeries[i-1]) for i in range(1,len(timeSeries)))
