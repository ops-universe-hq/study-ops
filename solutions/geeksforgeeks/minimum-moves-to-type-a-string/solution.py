class Solution:
    def minMoves(self, s):
        r = c = 0
        ans = len(s)
        for ch in s:
            i,j = divmod(ord(ch)-97,5)
            ans += abs(i-r)+abs(j-c)
            r,c = i,j
        return ans
