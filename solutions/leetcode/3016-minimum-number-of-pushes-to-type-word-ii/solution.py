from collections import Counter
class Solution:
    def minimumPushes(self, word: str) -> int:
        return sum(v*(i//8+1) for i,v in enumerate(sorted(Counter(word).values(),reverse=True)))
