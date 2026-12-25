import collections

class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def digit_sum(x):
            s = 0
            while x > 0:
                s += x % 10
                x //= 10
            return s

        groups = collections.defaultdict(list)
        for idx, val in enumerate(nums):
            groups[digit_sum(val)].append(idx)

        total_pairs = 0
        for ds, indices in groups.items():
            k = len(indices)
            if k < 2:
                continue

            # We want to count pairs (indices[a], indices[b]) with a < b such that indices[b] - indices[a] >= d
            # Equivalently, indices[b] - d >= indices[a]

            # Using a Fenwick tree or two pointers because indices are sorted
            # Since k can be up to 10^5, but sum of k over all digit sums is n <= 10^5,
            # we can use a Fenwick tree for each group or a two-pointer approach since indices are strictly increasing.

            # Two pointer approach:
            # For each b from 0 to k-1, we want to find how many a < b satisfy indices[b] - indices[a] >= d
            # i.e., indices[a] <= indices[b] - d

            left = 0
            for right in range(k):
                while left < right and indices[right] - indices[left] >= d:
                    left += 1
                total_pairs += left

        return total_pairs
