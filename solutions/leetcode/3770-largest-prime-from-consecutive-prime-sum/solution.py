class Solution:
    def largestPrime(self, n):
        if n<2:
            return 0
        prime = bytearray([1])*(n+1)
        for i in range(2,int(n**0.5)+1):
            if prime[i]:
                prime[i*i::i] = bytes((n-i*i)//i+1)
        total = best = 0
        for i in range(2,n+1):
            if prime[i]:
                total += i
                if total>n:
                    break
                if prime[total]:
                    best = total
        return best
