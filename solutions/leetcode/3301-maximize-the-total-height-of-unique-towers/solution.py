class Solution:
    def maximumTotalSum(self, maximumHeight):
        prev = float('inf')
        total = 0
        for h in sorted(maximumHeight,reverse=True):
            prev = min(prev-1,h)
            if prev<=0:
                return -1
            total += prev
        return total
