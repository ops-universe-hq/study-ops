class Solution:
    def smallestRepunitDivByK(self, k):
        r = 0
        for size in range(1,k+1):
            r = (r*10+1)%k
            if r == 0:
                return size
        return -1
