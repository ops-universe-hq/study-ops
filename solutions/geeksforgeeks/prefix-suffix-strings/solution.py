class Solution:
    def countPrefixSuffix(self, s1: list[str], s2: list[str]) -> int:
        prefixes = set()
        suffixes = set()
        for word in s1:
            for i in range(1, len(word) + 1):
                prefixes.add(word[:i])
                suffixes.add(word[-i:])

        count = 0
        for word in s2:
            if word in prefixes or word in suffixes:
                count += 1
        return count
