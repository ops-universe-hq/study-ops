class Solution:
    def rotatedDigits(self,n):
        total=0
        for x in range(1,n+1):
            digits=set(str(x))
            if not digits.intersection('347') and digits.intersection('2569'):
                total+=1
        return total
