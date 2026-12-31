class Solution:
    def transform(self, s1, s2):
        from collections import Counter
        if Counter(s1)!=Counter(s2):
            return -1
        j = len(s2)-1
        for c in reversed(s1):
            if c==s2[j]:
                j -= 1
        return j+1
