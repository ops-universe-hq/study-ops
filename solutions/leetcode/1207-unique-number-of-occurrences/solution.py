class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        from collections import Counter
        counts = Counter(arr).values()
        return len(counts) == len(set(counts))
