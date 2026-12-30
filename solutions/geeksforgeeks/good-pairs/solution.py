class Solution:
    def solve(self, arr):
        from collections import Counter
        n = len(arr)
        return (n*n-sum(c*c for c in Counter(arr).values()))//2 % 1000000007
