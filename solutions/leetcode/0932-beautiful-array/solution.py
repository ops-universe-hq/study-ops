class Solution:
    def beautifulArray(self, n):
        a = [1]
        while len(a)<n:
            odds = [2*x-1 for x in a if 2*x-1<=n]
            a = odds + [2*x for x in a if 2*x<=n]
        return a
