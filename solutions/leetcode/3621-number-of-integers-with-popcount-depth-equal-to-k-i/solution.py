class Solution:
    def popcountDepth(self,n,k):
        if k==0: return 1
        @cache
        def depth(x):
            return 0 if x==1 else 1+depth(x.bit_count())
        ans=0
        ones=0
        for i in reversed(range(n.bit_length())):
            if n>>i&1:
                for j in range(i+1):
                    if ones+j and depth(ones+j)==k-1:
                        ans+=comb(i,j)
                ones+=1
        return ans+(depth(ones)==k-1)-(k==1)
