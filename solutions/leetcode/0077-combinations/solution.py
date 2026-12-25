class Solution:
    def combine(self, n, k):
        from itertools import combinations
        return [list(group) for group in combinations(range(1,n+1),k)]
