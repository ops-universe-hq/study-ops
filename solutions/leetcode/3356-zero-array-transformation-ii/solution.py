class Solution:
    def minZeroArray(self, nums, queries):
        diff = [0]*(len(nums)+1)
        total = j = 0
        for i,x in enumerate(nums):
            total += diff[i]
            while total<x:
                if j==len(queries):
                    return -1
                a,b,v = queries[j]
                j += 1
                if b<i:
                    continue
                if a<=i:
                    total += v
                else:
                    diff[a] += v
                diff[b+1] -= v
        return j
