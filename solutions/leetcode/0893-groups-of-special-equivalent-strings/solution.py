class Solution:
    def numSpecialEquivGroups(self, words: list[str]) -> int:
        unique_groups = set()
        for word in words:
            even_chars = sorted(word[0::2])
            odd_chars = sorted(word[1::2])
            unique_groups.add((tuple(even_chars), tuple(odd_chars)))
        return len(unique_groups)
