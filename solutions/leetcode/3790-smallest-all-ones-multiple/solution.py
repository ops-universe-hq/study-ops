class Solution:
    def minAllOneMultiple(self, k):
        if k%2==0 or k%5==0:
            return -1
        rem = 0
        for size in range(1,k+1):
            rem = (10*rem+1)%k
            if not rem:
                return size
        return -1
