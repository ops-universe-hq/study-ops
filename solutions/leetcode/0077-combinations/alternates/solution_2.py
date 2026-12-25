class Solution:
    def combine(self, n, k):
        from itertools import combinations
        return list(map(list,combinations(range(1,n+1),k)))
