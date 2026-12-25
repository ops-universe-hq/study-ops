class Solution:
    def count(self, n: int) -> int:
        if n % 2 != 0:
            return 0

        k = n // 2

        # Catalan number C_k = (2k)! / ((k + 1)! * k!)

        def factorial(num):
            res = 1
            for i in range(2, num + 1):
                res *= i
            return res

        c = factorial(2 * k) // (factorial(k + 1) * factorial(k))
        return c
