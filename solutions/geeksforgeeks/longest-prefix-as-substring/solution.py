class Solution:
    def longestCommonPrefix(self, s1, s2):
        lo,hi = 0,len(s1)
        while lo<hi:
            mid = (lo+hi+1)//2
            if s1[:mid] in s2:
                lo = mid
            else:
                hi = mid-1
        return lo
