class Solution:
    def findSubseq(self, s):
        a = set()
        for c in s:
            a.update({v+c for v in a})
            if c in 'aeiou':
                a.add(c)
        return sorted(v for v in a if v[-1] not in 'aeiou')
