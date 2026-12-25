class Solution:
    def maxHeight(self, cuboids):
        a = sorted(map(sorted,cuboids))
        dp = []
        for i,(x,y,z) in enumerate(a):
            best = 0
            for j in range(i):
                if a[j][1]<=y and a[j][2]<=z:
                    best = max(best,dp[j])
            dp.append(best+z)
        return max(dp)
