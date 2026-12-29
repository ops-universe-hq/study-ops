class Solution:
    def minDaysBloom(self, arr, k, m):
        if k*m > len(arr):
            return -1
        l,r = min(arr),max(arr)
        while l < r:
            mid = (l+r)//2
            run = count = 0
            for day in arr:
                run = run+1 if day <= mid else 0
                if run == k:
                    count += 1
                    run = 0
            if count >= m:
                r = mid
            else:
                l = mid+1
        return l
