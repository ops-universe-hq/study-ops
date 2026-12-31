class Solution:
    def findLargest(self, arr):
        from functools import cmp_to_key
        def compare(a,b):
            return (a+b<b+a)-(a+b>b+a)
        return ''.join(sorted(map(str,arr),key=cmp_to_key(compare))).lstrip('0') or '0'
