class Solution:
    def numOfSubsequences(self, s):
        right = s.count('T')
        left = lc = ct = total = mid = 0
        for c in s:
            if c=='L':
                left += 1
            elif c=='C':
                lc += left
                ct += right
                total += left*right
            elif c=='T':
                right -= 1
            mid = max(mid,left*right)
        return total+max(mid,lc,ct)
