class Solution:
    def countPairs(self, nums, low, high):
        from collections import Counter
        def below(k):
            freq = Counter(nums)
            ans = 0
            while k:
                if k&1:
                    for x,v in freq.items():
                        ans += v*freq[x^(k-1)]
                nxt = Counter()
                for x,v in freq.items():
                    nxt[x>>1] += v
                freq = nxt
                k >>= 1
            return ans
        return (below(high+1)-below(low))//2
