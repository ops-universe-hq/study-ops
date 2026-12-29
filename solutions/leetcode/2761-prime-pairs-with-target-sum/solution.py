class Solution:
    def findPrimePairs(self, n):
        prime = bytearray([1])*(n+1)
        prime[:2] = bytes(2)
        for i in range(2,int(n**0.5)+1):
            if prime[i]:
                prime[i*i::i] = bytes((n-i*i)//i+1)
        return [[x,n-x] for x in range(2,n//2+1) if prime[x] and prime[n-x]]
