class Solution:
    def oddString(self, words: list[str]) -> str:
        diffs = []
        for word in words:
            diff = tuple(ord(word[i+1]) - ord(word[i]) for i in range(len(word) - 1))
            diffs.append(diff)

        # The odd one out must be one of the first two
        if diffs[0] != diffs[1] and diffs[0] != diffs[2]:
            return words[0]

        common = diffs[0]
        for i in range(1, len(words)):
            if diffs[i] != common:
                return words[i]

        return ""
