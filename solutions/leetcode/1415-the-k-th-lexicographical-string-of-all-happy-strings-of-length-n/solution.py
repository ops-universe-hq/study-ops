class Solution:
    def getHappyString(self, n, k):
        a=''
        for i in range(n-1,-1,-1):
            choices=[c for c in 'abc' if c!=a[-1:]]
            j,r=divmod(k-1,1<<i)
            if j>=len(choices): return ''
            a+=choices[j]
            k=r+1
        return a
