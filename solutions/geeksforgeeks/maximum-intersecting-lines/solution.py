class Solution:
    def maxIntersections(self, lines):
        from collections import defaultdict
        events = defaultdict(int)
        for l,r in lines:
            events[l] += 1
            events[r+1] -= 1
        best = active = 0
        for x in sorted(events):
            active += events[x]
            best = max(best,active)
        return best
