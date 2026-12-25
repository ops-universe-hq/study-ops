class Solution:
    def nthSuperUglyNumber(self,n,primes):
        from heapq import heapify,heapreplace
        nums=[1]
        h=[(p,p,0) for p in primes]
        heapify(h)
        while len(nums)<n:
            x,p,i=h[0]
            if x!=nums[-1]: nums.append(x)
            heapreplace(h,(p*nums[i+1],p,i+1))
        return nums[-1]
