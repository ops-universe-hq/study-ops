import math

class Solution:
    def jugglerSequence(self, n: int) -> list[int]:
        res = [n]
        while n != 1:
            if n % 2 == 0:
                n = int(math.floor(n ** 0.5))
            else:
                n = int(math.floor(n ** 1.5))
            res.append(n)
        return res
