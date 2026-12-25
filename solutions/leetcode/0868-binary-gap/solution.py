class Solution:
    def binaryGap(self, n: int) -> int:
        last = -1
        max_dist = 0
        for i in range(32):
            if (n >> i) & 1:
                if last != -1:
                    max_dist = max(max_dist, i - last)
                last = i
        return max_dist
