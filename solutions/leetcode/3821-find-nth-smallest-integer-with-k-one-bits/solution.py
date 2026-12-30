class Solution:
    def nthSmallest(self,n,k):
        ans=0
        for bit in reversed(range(50)):
            count=comb(bit,k)
            if n>count:
                n-=count
                k-=1
                ans|=1<<bit
        return ans
