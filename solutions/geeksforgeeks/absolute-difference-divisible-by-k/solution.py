class Solution:
    def countPairs(self, arr, k):
        from collections import Counter
        return sum(v*(v-1)//2 for v in Counter(x%k for x in arr).values())
