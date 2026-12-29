class Solution:
    def maxUniqueSum(self, a, b):
        last = {}
        left = total = best = 0
        for i, x in enumerate(a):
            stop = last.get(x, -1)
            while left <= stop:
                total -= b[left]
                left += 1
            last[x] = i
            total += b[i]
            best = max(best, total)
        return best
