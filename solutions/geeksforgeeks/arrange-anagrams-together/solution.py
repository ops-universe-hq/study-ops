class Solution:
    def anagrams(self, arr):
        groups = {}
        for s in arr:
            groups.setdefault(''.join(sorted(s)),[]).append(s)
        return list(groups.values())
