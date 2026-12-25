class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        if not words:
            return []

        result = [words[0]]
        for i in range(1, len(words)):
            if sorted(words[i]) != sorted(result[-1]):
                result.append(words[i])

        return result
