class Solution:
    def findLargest(self, n: int, s: int) -> str:
        if s > 9 * n or (s < 0):
            return "-1"
        if n == 1 and s == 0:
            return "0"
        if s == 0:
            return "-1"

        res = []
        for i in range(n):
            if s >= 9:
                res.append('9')
                s -= 9
            else:
                res.append(str(s))
                s = 0

        return "".join(res)
