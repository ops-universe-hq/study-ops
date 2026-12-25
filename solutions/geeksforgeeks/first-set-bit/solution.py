import math

class Solution:
    def getFirstSetBit(self,n):
        if n == 0:
            return 0
        return int(math.log2(n & -n)) + 1
