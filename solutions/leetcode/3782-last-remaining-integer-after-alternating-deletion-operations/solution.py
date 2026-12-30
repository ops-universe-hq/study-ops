class Solution:
    def lastInteger(self,n):
        start=step=1
        right=False
        while n>1:
            if right and n%2==0: start+=step
            step*=2
            right=not right
            n=(n+1)//2
        return start
