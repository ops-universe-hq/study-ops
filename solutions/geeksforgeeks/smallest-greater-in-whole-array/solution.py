class Solution:
    def greaterElement(self, arr):
        a = sorted(set(arr))
        d = dict(zip(a,a[1:]+[-10000000]))
        return [d[x] for x in arr]
