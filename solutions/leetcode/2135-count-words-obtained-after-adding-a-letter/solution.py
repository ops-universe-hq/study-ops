class Solution:
    def wordCount(self, startWords, targetWords):
        def mask(word):
            return sum(1<<(ord(c)-97) for c in word)
        starts = {mask(word) for word in startWords}
        total = 0
        for word in targetWords:
            key = mask(word)
            total += any((key^(1<<(ord(c)-97))) in starts for c in word)
        return total
