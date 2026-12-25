class Solution:
    def findNthDigit(self,n):
        width=start=1
        while n>9*start*width:
            n-=9*start*width
            start*=10
            width+=1
        i,j=divmod(n-1,width)
        return int(str(start+i)[j])
