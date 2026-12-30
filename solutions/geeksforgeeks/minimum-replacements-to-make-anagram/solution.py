class Solution:
    def makeAnagram(self, s1, s2):
        from collections import Counter
        return sum((Counter(s1)-Counter(s2)).values())
