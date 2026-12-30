class Solution:
    def maxAlternatingSum(self,nums,k):
        m=max(nums)+1
        a=[0]*m
        b=[0]*m
        def update(t,i,v):
            while i<m:
                if t[i]>=v: break
                t[i]=v
                i+=i&-i
        def query(t,i):
            best=0
            while i:
                best=max(best,t[i])
                i&=i-1
            return best
        up=[]
        down=[]
        for i,x in enumerate(nums):
            if i>=k:
                y=nums[i-k]
                update(a,y,down[i-k])
                update(b,m-y,up[i-k])
            up.append(x+query(a,x-1))
            down.append(x+query(b,m-x-1))
        return max(max(up),max(down))
