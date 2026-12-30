class Solution:
    def sumOfAncestors(self,n,edges,nums):
        m=max(nums)
        key=list(range(m+1))
        for x in range(2,isqrt(m)+1):
            sq=x*x
            for v in range(sq,m+1,sq):
                while key[v]%sq==0: key[v]//=sq
        g=[[] for _ in nums]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        stack=[(0,-1)]
        freq=Counter()
        ans=0
        while stack:
            u,p=stack.pop()
            if u<0:
                freq[p]-=1
                continue
            k=key[nums[u]]
            ans+=freq[k]
            freq[k]+=1
            stack.append((-1,k))
            for v in g[u]:
                if v!=p: stack.append((v,u))
        return ans
