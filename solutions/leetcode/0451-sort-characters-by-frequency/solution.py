class Solution:
    def frequencySort(self,s):
        from collections import Counter
        return ''.join(c*n for c,n in Counter(s).most_common())
