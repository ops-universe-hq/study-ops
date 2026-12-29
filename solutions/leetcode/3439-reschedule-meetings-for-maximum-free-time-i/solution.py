class Solution:
    def maxFreeTime(self, eventTime, k, startTime, endTime):
        gaps = [b-a for a,b in zip([0]+endTime,startTime+[eventTime])]
        total = best = sum(gaps[:k+1])
        for i in range(k+1,len(gaps)):
            total += gaps[i]-gaps[i-k-1]
            best = max(best,total)
        return best
