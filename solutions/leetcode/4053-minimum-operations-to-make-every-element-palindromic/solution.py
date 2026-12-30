class Solution:
    def minOperations(self, nums):
        from bisect import bisect_left
        if not hasattr(Solution,'pals'):
            pals = [[],[]]
            for i in range(1,100000):
                s = str(i)
                for p in (int(s+s[-2::-1]),int(s+s[::-1])):
                    pals[p%2].append(p)
            for a in pals:
                a.sort()
            Solution.pals = pals
        ans = 0
        for x in nums:
            a = self.pals[x%2]
            j = bisect_left(a,x)
            delta = a[j]-x
            if j:
                delta = min(delta,x-a[j-1])
            ans += delta//2
        return ans
