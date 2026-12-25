class Solution:
    def minimumDifference(self, nums):
        from itertools import combinations
        from bisect import bisect_left
        n = len(nums)//2
        total = sum(nums)
        ans = abs(total-2*sum(nums[:n]))
        for i in range(n+1):
            a = sorted(map(sum,combinations(nums[:n],i)))
            for group in combinations(nums[n:],n-i):
                v = total-2*sum(group)
                j = bisect_left(a,(v+1)//2)
                if j<len(a):
                    ans = min(ans,abs(v-2*a[j]))
                if j:
                    ans = min(ans,abs(v-2*a[j-1]))
        return ans
