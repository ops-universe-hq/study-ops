class Solution:
    def minRotations(self, n, s):
        def dist(a,b):
            d = abs(a-b)
            return min(d,10-d)
        prev = total = saved = 0
        last = int(s[-1])
        for x in map(int,s):
            cost = dist(prev,x)
            total += cost
            saved = max(saved,cost-dist(prev,last))
            prev = x
        return total-saved
