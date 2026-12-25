class Solution:
    def totalNQueens(self, n: int) -> int:
        full = (1 << n) - 1
        def count(cols, left, right):
            if cols == full:
                return 1
            available = full & ~(cols | left | right)
            total = 0
            while available:
                bit = available & -available
                available -= bit
                total += count(cols | bit, ((left | bit) << 1) & full, (right | bit) >> 1)
            return total
        return count(0, 0, 0)
