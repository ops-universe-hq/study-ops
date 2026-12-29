class Solution:
    def minDifference(self, nums):
        low = high = None
        gaps = []
        last = -1
        best = 0
        for i,x in enumerate(nums):
            if x==-1:
                continue
            if i and nums[i-1]==-1 or i+1<len(nums) and nums[i+1]==-1:
                low = x if low is None else min(low,x)
                high = x if high is None else max(high,x)
            if last>=0:
                if last==i-1:
                    best = max(best,abs(nums[last]-x))
                else:
                    gaps.append((min(nums[last],x),max(nums[last],x),i-last>2))
            last = i
        if low is None:
            return best
        if nums[0]==-1:
            first = next(x for x in nums if x!=-1)
            gaps.append((first,first,False))
        if nums[-1]==-1:
            gaps.append((nums[last],nums[last],False))
        def ok(d):
            x,y = low+d,high-d
            if x>=y:
                return True
            for a,b,multi in gaps:
                if b>x+d and a<y-d and not (multi and y-x<=d):
                    return False
            return True
        l,r = best,max(best,high-low)
        while l<r:
            mid = (l+r)//2
            if ok(mid):
                r = mid
            else:
                l = mid+1
        return l
