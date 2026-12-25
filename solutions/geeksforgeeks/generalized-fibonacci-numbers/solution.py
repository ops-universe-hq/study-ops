import numpy as np

class Solution:
    def genFibNum(self, a: int, b: int, c: int, n: int, m: int) -> int:
        if n <= 2:
            return 1 % m

        # Matrix exponentiation for g(n) = a*g(n-1) + b*g(n-2) + c
        # Vector: [g(n), g(n-1), 1]^T
        # Transition matrix T:
        # [ a  b  c ]
        # [ 1  0  0 ]
        # [ 0  0  1 ]

        def multiply(A, B, mod):
            return np.dot(A, B) % mod

        def power(A, p, mod):
            res = np.identity(3, dtype=object)
            base = A.copy()
            while p > 0:
                if p % 2 == 1:
                    res = (res @ base) % mod
                base = (base @ base) % mod
                p //= 2
            return res

        T = np.array([
            [a, b, c],
            [1, 0, 0],
            [0, 0, 1]
        ], dtype=object)

        T_pow = power(T, n - 2, m)

        # Initial vector [g(2), g(1), 1]^T = [1, 1, 1]^T
        init = np.array([1, 1, 1], dtype=object)

        ans = (T_pow @ init) % m
        return int(ans[0] % m)
