class Solution:
    def minChanges(self, nums, k):
        n = len(nums)//2
        exact = [0]*(k+1)
        limits = [0]*(k+1)
        for i in range(n):
            a,b = sorted((nums[i],nums[-1-i]))
            exact[b-a] += 1
            limits[max(b,k-a)] += 1
        extra = 0
        best = n
        for d in range(k+1):
            best = min(best,n+extra-exact[d])
            extra += limits[d]
        return best
