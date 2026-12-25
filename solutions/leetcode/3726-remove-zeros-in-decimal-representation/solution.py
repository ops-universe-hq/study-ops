class Solution:
    def removeZeros(self, n: int) -> int:
        s = str(n).replace('0', '')
        return int(s)
