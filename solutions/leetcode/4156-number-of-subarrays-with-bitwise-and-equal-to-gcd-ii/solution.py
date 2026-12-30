class Solution:
    def countSubarrays(self,nums,queries):
        n=len(nums)
        by=[[] for _ in nums]
        for j,(l,r) in enumerate(queries): by[r].append((j,l))
        bit=[0]*(n+1)
        weighted=bit[:]
        def add(i,v):
            w=i*v
            i+=1
            while i<=n:
                bit[i]+=v
                weighted[i]+=w
                i+=i&-i
        def prefix(i):
            j=i
            ans=0
            while j:
                ans+=i*bit[j]-weighted[j]
                j&=j-1
            return ans
        dp={}
        ans=[0]*len(queries)
        total=0
        for i,x in enumerate(nums):
            nxt={(x,x):i}
            for (a,g),l in dp.items():
                v=a&x
                if v==0: break
                nxt[v,gcd(g,x)]=l
            dp=nxt
            end=i+1
            for (a,g),l in dp.items():
                if a==g:
                    add(l,1)
                    add(end,-1)
                    total+=end-l
                end=l
            for j,l in by[i]: ans[j]=total-prefix(l)
        return ans
