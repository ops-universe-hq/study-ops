class Solution:
    def minEnergy(self, n, brightness, intervals):
        end = -1
        duration = 0
        for a,b in sorted(intervals):
            duration += max(0,b-max(a-1,end))
            end = max(end,b)
        return duration*((brightness+2)//3)
