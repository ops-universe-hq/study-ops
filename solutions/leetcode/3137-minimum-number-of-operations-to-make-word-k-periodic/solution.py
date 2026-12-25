class Solution:
    def minimumOperationsToMakeKPeriodic(self, word: str, k: int) -> int:
        n = len(word)
        num_blocks = n // k
        counts = {}

        for i in range(0, n, k):
            block = word[i:i+k]
            counts[block] = counts.get(block, 0) + 1

        max_freq = max(counts.values())
        return num_blocks - max_freq
