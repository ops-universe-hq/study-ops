class Solution:
    def firstElementKTime(self, arr, k):
        seen = {}
        for x in arr:
            seen[x] = seen.get(x,0)+1
            if seen[x]==k:
                return x
        return -1
