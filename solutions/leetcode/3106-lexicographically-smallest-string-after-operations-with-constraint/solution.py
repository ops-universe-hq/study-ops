class Solution:
    def getSmallestString(self, s, k):
        ans = []
        for c in s:
            x = ord(c)-97
            cost = min(x,26-x)
            if k>=cost:
                ans.append('a')
                k -= cost
            else:
                ans.append(chr(ord(c)-k))
                k = 0
        return ''.join(ans)
