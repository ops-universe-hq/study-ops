class Solution:
    def earliestSecondToMarkIndices(self, nums, changeIndices):
        n,m = len(nums),len(changeIndices)
        def possible(t):
            last = [-1]*n
            for i in range(t):
                last[changeIndices[i]-1] = i
            if -1 in last:
                return False
            free = 0
            for i in range(t):
                j = changeIndices[i]-1
                if last[j]==i:
                    free -= nums[j]
                    if free<0:
                        return False
                else:
                    free += 1
            return True
        lo,hi = 0,m+1
        while lo+1<hi:
            mid = (lo+hi)//2
            if possible(mid):
                hi = mid
            else:
                lo = mid
        return hi if hi<=m else -1
