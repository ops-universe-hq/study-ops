class Solution:
    def groupAnagrams(self, strs):
        groups = {}
        for word in strs:
            groups.setdefault(tuple(sorted(word)), []).append(word)
        return list(groups.values())
