class Solution:
    def largestNumber(self,nums):
        from functools import cmp_to_key
        def cmp(a,b): return (a+b<b+a)-(a+b>b+a)
        return ''.join(sorted(map(str,nums),key=cmp_to_key(cmp))).lstrip('0') or '0'
