class Solution:
    def countWords(self, List):
        from collections import Counter
        return sum(v==2 for v in Counter(List).values())
