class Solution:
    def countElements(self, a, b, query):
        from bisect import bisect_right
        b.sort()
        return [bisect_right(b,a[i]) for i in query]
