class Solution:
    def countStaircase(self,nums):
        n=len(nums)
        pos=defaultdict(list)
        for i in range(n-1,-1,-1): pos[nums[i]].append(i)
        from collections import OrderedDict
        first=OrderedDict()
        offset=Counter()
        ans=0
        for i in range(n-1,-1,-1):
            x=nums[i]
            first[x]=i
            first.move_to_end(x,last=False)
            offset[x]+=1
            low=i
            high=n
            end=i-1
            for k,(v,start) in enumerate(first.items(),1):
                if end<start and end>=low: ans+=1
                end+=k
                if end>=high: break
                t=offset[v]-k
                if t<0: break
                a=pos[v]
                low=max(low,a[t])
                if t: high=min(high,a[t-1])
                if low>=high or end>=high: break
            else:
                if low<=end<high: ans+=1
        return ans
