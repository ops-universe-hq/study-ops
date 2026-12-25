class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        memo = {1: 0}

        def get_power(x: int) -> int:
            if x in memo:
                return memo[x]
            if x % 2 == 0:
                memo[x] = 1 + get_power(x // 2)
            else:
                memo[x] = 1 + get_power(3 * x + 1)
            return memo[x]

        elements = []
        for x in range(lo, hi + 1):
            elements.append((get_power(x), x))

        elements.sort()
        return elements[k - 1][1]
