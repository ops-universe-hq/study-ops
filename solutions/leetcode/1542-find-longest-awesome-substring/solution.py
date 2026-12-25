class Solution:
    def longestAwesome(self, s):
        first = {0:-1}
        mask = best = 0
        for i,c in enumerate(s):
            mask ^= 1<<int(c)
            best = max(best,i-first.setdefault(mask,i))
            for j in range(10):
                best = max(best,i-first.get(mask^(1<<j),i))
        return best
