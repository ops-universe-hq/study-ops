class Solution:
    def primeList(self, head):
        from bisect import bisect_left
        if not hasattr(Solution,'primes'):
            sieve = [False,False]+[True]*10010
            for i in range(2,101):
                if sieve[i]:
                    for j in range(i*i,len(sieve),i):
                        sieve[j] = False
            Solution.primes = [x for x,v in enumerate(sieve) if v]
        p = self.primes
        cur = head
        while cur:
            x = cur.data
            j = bisect_left(p,x)
            cur.data = p[j-1] if j and x-p[j-1]<=p[j]-x else p[j]
            cur = cur.next
        return head
