class Solution:
    def countPairs(self, a, b):
        from bisect import bisect_right
        from collections import Counter
        freq = Counter(b)
        b.sort()
        ans = 0
        for x in a:
            if x==0: continue
            ans += freq[0]
            if x==1: continue
            ans += freq[1]+len(b)-bisect_right(b,x)
            if x==2:
                ans -= freq[3]+freq[4]
            if x==3:
                ans += freq[2]
        return ans
