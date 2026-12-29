class Solution:
    def makeTheIntegerZero(self, num1, num2):
        for k in range(1,61):
            value = num1-k*num2
            if value>=k and value.bit_count()<=k:
                return k
        return -1
