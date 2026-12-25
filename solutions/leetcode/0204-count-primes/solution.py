class Solution:
    def countPrimes(self, n):
        if n < 3:
            return 0
        prime = bytearray([1])*n
        prime[:2] = bytes(2)
        for p in range(2,int(n**0.5)+1):
            if prime[p]:
                prime[p*p:n:p] = bytes(len(range(p*p,n,p)))
        return sum(prime)
