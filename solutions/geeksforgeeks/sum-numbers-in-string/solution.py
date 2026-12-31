class Solution:
    def findSum(self, s):
        import re
        return sum(map(int,re.findall('[0-9]+',s)))
