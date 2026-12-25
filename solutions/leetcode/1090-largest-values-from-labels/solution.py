from collections import defaultdict

class Solution:
    def largestValsFromLabels(self, values: list[int], labels: list[int], numWanted: int, useLimit: int) -> int:
        items = sorted(zip(values, labels), key=lambda x: x[0], reverse=True)

        label_counts = defaultdict(int)
        total_sum = 0
        count = 0

        for val, label in items:
            if count == numWanted:
                break
            if label_counts[label] < useLimit:
                label_counts[label] += 1
                total_sum += val
                count += 1

        return total_sum
