class Solution:
    def squareFreeSubsets(self, nums):
        from collections import Counter
        mod = 1000000007
        counts = Counter(nums)
        dp = {0:1}
        primes = [2,3,5,7,11,13,17,19,23,29]
        for x,freq in counts.items():
            if x==1 or any(x%(p*p)==0 for p in primes):
                continue
            mask = sum(1<<i for i,p in enumerate(primes) if x%p==0)
            for used,ways in list(dp.items()):
                if not used&mask:
                    key = used|mask
                    dp[key] = (dp.get(key,0)+ways*freq)%mod
        return (sum(dp.values())*pow(2,counts[1],mod)-1)%mod
