class Solution:
    def countWays(self, ranges):
        end = -1
        groups = 0
        for a,b in sorted(ranges):
            if a>end:
                groups += 1
            end = max(end,b)
        return pow(2,groups,1000000007)
