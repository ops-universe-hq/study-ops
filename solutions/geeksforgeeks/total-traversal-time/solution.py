class Solution:
    def totalTime(self, arr, penalty):
        from collections import Counter
        return sum(1+(k-1)*penalty[x] for x,k in Counter(arr).items())
