class Solution:
    def minOperations(self,nums,k):
        n=len(nums)
        if 2*k>n: return -1
        cost=[max(0,max(nums[i-1],nums[(i+1)%n])+1-x) for i,x in enumerate(nums)]
        l=[(i-1)%n for i in range(n)]
        r=[(i+1)%n for i in range(n)]
        q=[(x,i) for i,x in enumerate(cost)]
        heapify(q)
        ans=0
        for step in range(k):
            while True:
                x,i=heappop(q)
                if x==cost[i]: break
            ans+=x
            if step+1==k: break
            a,b=l[i],r[i]
            cost[i]=cost[a]+cost[b]-x
            cost[a]=cost[b]=-1
            l[i],r[i]=l[a],r[b]
            r[l[i]]=l[r[i]]=i
            heappush(q,(cost[i],i))
        return ans
