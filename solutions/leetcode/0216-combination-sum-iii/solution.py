class Solution:
    def combinationSum3(self,k,n):
        from itertools import combinations
        return [list(c) for c in combinations(range(1,10),k) if sum(c)==n]
