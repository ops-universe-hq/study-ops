class Solution:
    def countTriplet(self, arr):
        from collections import Counter
        f = Counter(arr)
        a = sorted(f)
        return sum(x+y in f for i,x in enumerate(a) for y in a[i+(f[x]==1):])
