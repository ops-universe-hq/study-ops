from collections import Counter


class Solution:
    def sortByFreq(self, arr: list[int]) -> list[int]:
        counts = Counter(arr)
        ordered_values = sorted(counts, key=lambda value: (-counts[value], value))
        result = []
        for value in ordered_values:
            result.extend([value] * counts[value])
        return result
