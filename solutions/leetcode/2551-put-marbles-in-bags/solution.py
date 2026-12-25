import heapq

class Solution:
    def putMarbles(self, weights: list[int], k: int) -> int:
        n = len(weights)
        if k == 1 or k == n:
            return 0

        pair_weights = [weights[i] + weights[i+1] for i in range(n - 1)]
        pair_weights.sort()

        # To get the maximum score, we need the largest k-1 pair weights
        # To get the minimum score, we need the smallest k-1 pair weights
        # The base sum of weights[0] + weights[n-1] is common to both max and min scores,
        # so it cancels out in the difference.

        max_sum = sum(pair_weights[-(k-1):])
        min_sum = sum(pair_weights[:k-1])

        return max_sum - min_sum
