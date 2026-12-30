class Solution:
    def filterOccupiedIntervals(self, occupiedIntervals, freeStart, freeEnd):
        merged = []
        for a,b in sorted(occupiedIntervals):
            if merged and a <= merged[-1][1]+1:
                merged[-1][1] = max(merged[-1][1],b)
            else:
                merged.append([a,b])
        result = []
        for a,b in merged:
            if a < freeStart:
                result.append([a,min(b,freeStart-1)])
            if b > freeEnd:
                result.append([max(a,freeEnd+1),b])
        return result
