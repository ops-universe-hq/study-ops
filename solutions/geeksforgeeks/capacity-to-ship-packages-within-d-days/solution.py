class Solution:
    def leastWeightCapacity(self, arr, d):
        l,r = max(arr),sum(arr)
        while l < r:
            m = (l+r)//2
            days,load = 1,0
            for w in arr:
                if load+w > m:
                    days += 1
                    load = 0
                load += w
            if days <= d:
                r = m
            else:
                l = m+1
        return l
