class Solution:
    def clumsy(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2 * 1 // 1 # 2 * 1 = 2
        if n == 3:
            return 3 * 2 // 1 # 6
        if n == 4:
            return 4 * 3 // 2 + 1 # 7

        rem = n % 4
        if rem == 0:
            return n + 1
        elif rem == 1 or rem == 2:
            return n + 2
        else:
            return n - 1
