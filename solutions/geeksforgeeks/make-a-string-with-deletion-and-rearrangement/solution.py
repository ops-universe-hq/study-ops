class Solution:
    def canFormAnagram(self, a, b):
        from collections import Counter
        return not (Counter(a)-Counter(b))
