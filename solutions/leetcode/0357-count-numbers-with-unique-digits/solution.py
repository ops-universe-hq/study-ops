class Solution:
    def countNumbersWithUniqueDigits(self,n):
        if n==0: return 1
        total,ways=10,9
        for i in range(2,n+1):
            ways*=11-i
            total+=ways
        return total
