class Solution:
    def baseNeg2(self,n):
        out=''
        while n:
            bit=n&1
            out=str(bit)+out
            n=(bit-n)//2
        return out or '0'
