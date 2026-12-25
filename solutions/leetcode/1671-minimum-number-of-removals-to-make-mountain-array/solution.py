class Solution:
    def minimumMountainRemovals(self, nums):
        from bisect import bisect_left
        def lengths(a):
            tails = []
            out = []
            for x in a:
                j = bisect_left(tails,x)
                tails[j:j+1] = [x]
                out.append(j+1)
            return out
        pairs = zip(lengths(nums),lengths(nums[::-1])[::-1])
        return len(nums)-max(a+b-1 for a,b in pairs if min(a,b)>1)
