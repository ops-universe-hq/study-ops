class Solution:
    def sumOfPowers(self, nums, k):
        from bisect import bisect_right
        nums.sort()
        n = len(nums)
        gaps = sorted({y-x for x in nums for y in nums if x<y})
        ans = prev = 0
        for g in gaps:
            idx = [bisect_right(nums,v-g) for v in nums]
            dp = list(range(n+1))
            for _ in range(k-1):
                nxt = [0]
                for j in idx:
                    nxt.append(nxt[-1]+dp[j])
                dp = nxt
                if not dp[-1]:
                    break
            if not dp[-1]:
                break
            ans += (g-prev)*dp[-1]
            prev = g
        return ans%1000000007
