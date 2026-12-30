class Solution:
    def maxXor(self,nums,k):
        last=[-1]*65536
        low,high=deque(),deque()
        l=x=ans=0
        for i,v in enumerate(nums):
            t=32768+x
            while t:
                last[t]=i
                t//=2
            x^=v
            while low and nums[low[-1]]>=v: low.pop()
            while high and nums[high[-1]]<=v: high.pop()
            low.append(i)
            high.append(i)
            while nums[high[0]]-nums[low[0]]>k:
                if low[0]==l: low.popleft()
                if high[0]==l: high.popleft()
                l+=1
            t=1
            for j in range(14,-1,-1):
                t=2*t+1-(x>>j&1)
                if last[t]<l: t^=1
            ans=max(ans,x^(t-32768))
        return ans
