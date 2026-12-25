from typing import List

class Solution:
    def lengthAfterTransformations(self, s: str, t: int, nums: List[int]) -> int:
        MOD = 10**9 + 7

        # Build the transition matrix
        # M[j][i] will represent how many characters 'j' is produced by character 'i' in one step.
        # But for matrix exponentiation, it's easier to define M such that:
        # v_{t} = M^t * v_0
        # where v_t is a column vector of length 26 representing counts of each char.
        # When character i transforms, it produces characters from (i + 1) to (i + nums[i]) inclusive, modulo 26.

        M = [[0] * 26 for _ in range(26)]
        for i in range(26):
            count = nums[i]
            for step in range(1, count + 1):
                target = (i + step) % 26
                M[target][i] = (M[target][i] + 1) % MOD

        def matrix_mult(A, B):
            C = [[0] * 26 for _ in range(26)]
            for i in range(26):
                for k in range(26):
                    if A[i][k] == 0:
                        continue
                    for j in range(26):
                        C[i][j] = (C[i][j] + A[i][k] * B[k][j]) % MOD
            return C

        def matrix_pow(A, p):
            res = [[1 if i == j else 0 for j in range(26)] for i in range(26)]
            base = A
            while p > 0:
                if p % 2 == 1:
                    res = matrix_mult(res, base)
                base = matrix_mult(base, base)
                p //= 2
            return res

        # Compute M^t
        Mt = matrix_pow(M, t)

        # Initial counts of characters in s
        v = [0] * 26
        for ch in s:
            v[ord(ch) - ord('a')] += 1

        # Multiply Mt * v
        ans_v = [0] * 26
        for i in range(26):
            s_val = 0
            for j in range(26):
                s_val = (s_val + Mt[i][j] * v[j]) % MOD
            ans_v[i] = s_val

        return sum(ans_v) % MOD
