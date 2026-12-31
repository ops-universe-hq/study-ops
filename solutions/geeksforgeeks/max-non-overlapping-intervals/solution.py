class Solution:
    def maxNonOverlapping(self, ranges):
        end = -float('inf')
        count = 0
        for a,b in sorted(ranges,key=lambda r:(r[1],r[0])):
            if a>=end:
                count += 1
                end = b
        return count
