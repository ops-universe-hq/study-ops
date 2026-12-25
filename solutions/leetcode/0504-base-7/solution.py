class Solution:
    def convertToBase7(self, num: int) -> str:
        if num==0:return '0'
        sign='-' if num<0 else '';num=abs(num);digits=''
        while num:digits=str(num%7)+digits;num//=7
        return sign+digits
