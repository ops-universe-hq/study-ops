class Solution:
    def longestSubsequence(self, nums):
        from bisect import bisect_left
        tails = {}
        best = 0
        for x in nums:
            v = x
            while v:
                bit = v & -v
                v -= bit
                row = tails.setdefault(bit,[])
                i = bisect_left(row,x)
                if i==len(row):
                    row.append(x)
                else:
                    row[i] = x
                best = max(best,len(row))
        return best
