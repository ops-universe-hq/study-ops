class Solution:
    def numOfUnplacedFruits(self, fruits, baskets):
        n=1
        while n<len(baskets): n*=2
        tree=[0]*(2*n)
        tree[n:n+len(baskets)]=baskets
        for i in range(n-1,0,-1):
            tree[i]=max(tree[i*2],tree[i*2+1])
        ans=0
        for x in fruits:
            if tree[1]<x:
                ans+=1
                continue
            i=1
            while i<n:
                i*=2
                if tree[i]<x: i+=1
            tree[i]=0
            while i>1:
                i//=2
                tree[i]=max(tree[2*i],tree[2*i+1])
        return ans
