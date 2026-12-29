class Solution:
    def totalCuts(self, a, k):
        from itertools import accumulate
        mins = list(accumulate(reversed(a), min))
        return sum(x + mins[-i-2] >= k for i,x in enumerate(accumulate(a[:-1],max)))
