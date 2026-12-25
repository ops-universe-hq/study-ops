class Solution:
    def closestPrimes(self, left, right):
        prime = bytearray([1])*(right+1)
        for p in range(2,int(right**0.5)+1):
            if prime[p]:
                prime[p*p::p] = bytes(len(range(p*p,right+1,p)))
        ans = [-1,-1]
        gap = right+1
        prev = None
        for x in range(max(2,left),right+1):
            if prime[x]:
                if prev is not None and x-prev < gap:
                    ans = [prev,x]
                    gap = x-prev
                prev = x
        return ans
