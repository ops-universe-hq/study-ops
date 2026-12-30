class Solution:
    def subarrayMajority(self,nums,queries):
        from sortedcontainers import SortedList
        n=len(nums)
        block=isqrt(n)+1
        buckets=defaultdict(list)
        for i,x in enumerate(nums): buckets[x].append(i)
        top=[]
        for l in range(0,n,block):
            freq=defaultdict(int)
            best=(0,0)
            row=[]
            for j in range(l,n):
                x=nums[j]
                freq[x]+=1
                best=min(best,(-freq[x],x))
                if (j+1)%block==0: row.append(best[1])
            top.append(row)
        ans=[]
        for l,r,t in queries:
            i=(l+block-1)//block
            j=(r+1)//block
            if i>=j:
                candidates=set(nums[l:r+1])
            else:
                candidates=set(nums[l:i*block]+nums[j*block:r+1])
                candidates.add(top[i][j-i-1])
            score=-t
            val=inf
            for x in candidates:
                b=buckets[x]
                if len(b)<-score: continue
                f=bisect_left(b,l)-bisect_right(b,r)
                if f<score or f==score and x<val:
                    score,val=f,x
            ans.append(val if val!=inf else -1)
        return ans
