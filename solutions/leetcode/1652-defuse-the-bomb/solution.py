class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n = len(code)
        res = [0] * n
        if k == 0:
            return res

        for i in range(n):
            current_sum = 0
            if k > 0:
                for j in range(1, k + 1):
                    current_sum += code[(i + j) % n]
            else:
                for j in range(1, -k + 1):
                    current_sum += code[(i - j) % n]
            res[i] = current_sum
        return res
