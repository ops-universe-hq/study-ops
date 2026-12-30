class Solution:
    def reverseSort(self, s):
        return ''.join(sorted(s,reverse=True))
