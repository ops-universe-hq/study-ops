class Solution:
    def maximumCount(self,nums,queries):
        from sortedcontainers import SortedList
        m=max(max(nums),max(v for i,v in queries))+1
        prime=bytearray([1])*m
        prime[0]=prime[1]=0
        for x in range(2,isqrt(m-1)+1):
            if prime[x]:
                prime[x*x:m:x]=bytes((m-1-x*x)//x+1)
        pos=defaultdict(SortedList)
        size=1<<len(nums).bit_length()
        sums=[0]*(2*size)
        best=sums[:]
        def point(i,d):
            i+=size
            sums[i]+=d
            best[i]=max(0,sums[i])
            while i>1:
                i//=2
                j=i*2
                sums[i]=sums[j]+sums[j+1]
                best[i]=max(best[j],sums[j]+best[j+1])
        def update(x,i,add):
            if not prime[x]: return
            a=pos[x]
            l,r=(a[0],a[-1]) if a else (None,None)
            if add: a.add(i)
            else: a.remove(i)
            u,v=(a[0],a[-1]) if a else (None,None)
            if not a: del pos[x]
            if l!=u:
                if l!=None: point(l,-1)
                if u!=None: point(u,1)
            if r!=v:
                if r!=None: point(r,1)
                if v!=None: point(v,-1)
        for i,x in enumerate(nums):
            if prime[x]: pos[x].add(i)
        for a in pos.values():
            if len(a)>1:
                point(a[0],1)
                point(a[-1],-1)
        ans=[]
        for i,v in queries:
            update(nums[i],i,False)
            nums[i]=v
            update(v,i,True)
            ans.append(len(pos)+best[1])
        return ans
