class Solution:
    def beautifulSubstrings(self, s, k):
        from collections import Counter
        step = 1
        while step*step%k:
            step += 1
        freq = Counter({(0,0):1})
        balance = ans = 0
        for i,c in enumerate(s,1):
            balance += 1 if c in 'aeiou' else -1
            key = balance,i%(2*step)
            ans += freq[key]
            freq[key] += 1
        return ans
