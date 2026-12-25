class Solution:
    def compareVersion(self,version1,version2):
        from itertools import zip_longest
        for x,y in zip_longest(map(int,version1.split('.')),map(int,version2.split('.')),fillvalue=0):
            if x!=y: return 1 if x>y else -1
        return 0
