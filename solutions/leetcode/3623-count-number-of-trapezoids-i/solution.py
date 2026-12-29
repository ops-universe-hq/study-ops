class Solution:
    def countTrapezoids(self, points):
        from collections import Counter
        total = ans = 0
        for n in Counter(y for x,y in points).values():
            pairs = n*(n-1)//2
            ans += pairs*total
            total += pairs
        return ans%1000000007
