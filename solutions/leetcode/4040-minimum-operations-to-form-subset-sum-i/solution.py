class Solution:
    def minOperations(self, nums, sum):
        dp = [0]+[10000]*sum
        for x in nums:
            nxt = dp.copy()
            choices = []
            v,c = x,0
            while v:
                if v <= sum:
                    choices.append((v,c))
                v //= 2
                c += 1
            v,c = x*2,1
            while v <= sum:
                choices.append((v,c))
                v *= 2
                c += 1
            for v,c in choices:
                for j in range(v,sum+1):
                    val = dp[j-v]+c
                    if val < nxt[j]:
                        nxt[j] = val
            dp = nxt
            if dp[sum]==0:
                return 0
        return -1 if dp[sum]==10000 else dp[sum]
