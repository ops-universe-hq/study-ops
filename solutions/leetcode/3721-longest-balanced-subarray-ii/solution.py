class Solution:
    def longestBalanced(self,nums):
        size=1<<len(nums).bit_length()
        lo=[0]*(size*2)
        hi=lo[:]
        lazy=lo[:]
        def add(i,l,r,a,b,v):
            if a<=l and r<=b:
                lazy[i]+=v
                lo[i]+=v
                hi[i]+=v
                return
            m=(l+r)//2
            j=2*i
            if a<m: add(j,l,m,a,b,v)
            if b>m: add(j+1,m,r,a,b,v)
            lo[i]=lazy[i]+min(lo[j],lo[j+1])
            hi[i]=lazy[i]+max(hi[j],hi[j+1])
        last={}
        ans=0
        for r,x in enumerate(nums,1):
            add(1,0,size,last.get(x,0),r,1-2*(x%2))
            last[x]=r
            i=1
            target=0
            while i<size:
                target-=lazy[i]
                i*=2
                if not lo[i]<=target<=hi[i]: i+=1
            ans=max(ans,r-(i-size))
        return ans
