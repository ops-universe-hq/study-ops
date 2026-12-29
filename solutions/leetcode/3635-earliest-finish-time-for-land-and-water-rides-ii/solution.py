class Solution:
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        def finish(a,b,c,d):
            t = min(x+y for x,y in zip(a,b))
            return min(max(t,x)+y for x,y in zip(c,d))
        return min(finish(landStartTime,landDuration,waterStartTime,waterDuration),finish(waterStartTime,waterDuration,landStartTime,landDuration))
