class Solution:
    def areKAnagrams(self, s1, s2, k):
        from collections import Counter
        return len(s1)==len(s2) and sum((Counter(s1)-Counter(s2)).values())<=k
