class Solution:
    def maxIndexDifference(self, s):
        start = s.find('a')
        if start<0:
            return -1
        seen = set()
        ans = 0
        for i,c in enumerate(s):
            if c=='a':
                seen.add(c)
            elif chr(ord(c)-1) in seen:
                seen.add(c)
                ans = i-start
        return ans
