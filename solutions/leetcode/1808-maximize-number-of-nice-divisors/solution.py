class Solution:
    def maxNiceDivisors(self, primeFactors):
        n = primeFactors
        if n<=3:
            return n
        a,b = divmod(n,3)
        if b==1:
            a,b = a-1,4
        return pow(3,a,1000000007)*(b or 1)%1000000007
