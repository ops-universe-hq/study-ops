class Solution:
    def powerfulInteger(self, arr, k):
        from collections import Counter
        events = Counter()
        for a,b in arr:
            events[a] += 1
            events[b+1] -= 1
        active = 0
        ans = -1
        for x in sorted(events):
            if active>=k:
                ans = x-1
            active += events[x]
        return ans
