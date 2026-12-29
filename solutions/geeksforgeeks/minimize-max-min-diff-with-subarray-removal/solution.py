class Solution:
    def minDiff(self, k, arr):
        n = len(arr)
        if n-k<=1: return 0
        from itertools import accumulate
        lo = list(accumulate(arr[::-1],min))[::-1]
        hi = list(accumulate(arr[::-1],max))[::-1]
        ans = hi[k]-lo[k]
        low = high = arr[0]
        for i in range(n-k):
            low,high = min(low,arr[i]),max(high,arr[i])
            j = i+1+k
            diff = max(high,hi[j])-min(low,lo[j]) if j<n else high-low
            ans = min(ans,diff)
        return ans
