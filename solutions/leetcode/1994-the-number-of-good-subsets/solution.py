class Solution:
    def numberOfGoodSubsets(self, nums):
        from collections import Counter
        freq = Counter(nums)
        primes = [2,3,5,7,11,13,17,19,23,29]
        mod = 1000000007
        dp = {0:1}
        for x,c in freq.items():
            if x==1 or any(x%(p*p)==0 for p in primes):
                continue
            mask = sum(1<<i for i,p in enumerate(primes) if x%p==0)
            for k,v in list(dp.items()):
                if not mask&k:
                    dp[k|mask] = (dp.get(k|mask,0)+v*c)%mod
        return (sum(dp.values())-1)*pow(2,freq[1],mod)%mod
