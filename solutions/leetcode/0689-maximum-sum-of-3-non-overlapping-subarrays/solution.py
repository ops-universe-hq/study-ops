class Solution:
    def maxSumOfThreeSubarrays(self, nums, k):
        from itertools import accumulate
        p = list(accumulate(nums,initial=0))
        w = [p[i+k]-p[i] for i in range(len(nums)-k+1)]
        right = list(range(len(w)))
        for i in range(len(w)-2,-1,-1):
            if w[i]<w[right[i+1]]:
                right[i] = right[i+1]
        a = best = 0
        for b in range(k,len(w)-k):
            if w[b-k]>w[a]:
                a = b-k
            c = right[b+k]
            total = w[a]+w[b]+w[c]
            if total>best:
                best = total
                ans = [a,b,c]
        return ans
