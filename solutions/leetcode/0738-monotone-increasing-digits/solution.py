class Solution:
    def monotoneIncreasingDigits(self,n):
        a=list(str(n))
        j=len(a)
        for i in range(len(a)-1,0,-1):
            if a[i]<a[i-1]:
                a[i-1]=str(int(a[i-1])-1)
                j=i
        return int(''.join(a[:j])+'9'*(len(a)-j))
