class Solution:
    def findLongestWord(self, s, d):
        from collections import defaultdict
        from bisect import bisect_right
        pos = defaultdict(list)
        for i,c in enumerate(s):
            pos[c].append(i)
        for w in sorted(d,key=lambda x:(-len(x),x)):
            j = -1
            for c in w:
                a = pos[c]
                k = bisect_right(a,j)
                if k==len(a):
                    break
                j = a[k]
            else:
                return w
        return ''
