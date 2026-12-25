class Solution:
    def countWays(self, s):
        mod = 10**9 + 7
        n = (len(s) + 1) // 2
        true = [[0] * n for _ in range(n)]
        false = [[0] * n for _ in range(n)]
        for i in range(n):
            if s[2 * i] == 'T':
                true[i][i] = 1
            else:
                false[i][i] = 1
        for length in range(2, n + 1):
            for left in range(n - length + 1):
                right = left + length - 1
                tways = fways = 0
                for k in range(left, right):
                    op = s[2 * k + 1]
                    lt, lf = true[left][k], false[left][k]
                    rt, rf = true[k + 1][right], false[k + 1][right]
                    if op == '&':
                        tways += lt * rt
                        fways += lt * rf + lf * rt + lf * rf
                    elif op == '|':
                        tways += lt * rt + lt * rf + lf * rt
                        fways += lf * rf
                    else:
                        tways += lt * rf + lf * rt
                        fways += lt * rt + lf * rf
                true[left][right] = tways % mod
                false[left][right] = fways % mod
        return true[0][n - 1]
