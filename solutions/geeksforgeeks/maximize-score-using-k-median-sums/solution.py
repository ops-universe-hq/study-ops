class Solution:

    def maximumScore(self, arr: list[int], k: int, x: int) -> int:
        n = len(arr)
        # To compute the median for all subarrays efficiently,
        # but since n can be up to standard limits, let's see.
        # Wait, if n is large, $O(n^2 \log n)$ or $O(n^2)$ is needed.
        # Let's implement the median sum calculation.
        # For each subarray size i from 1 to n:
        # We need the sum of medians of all subarrays of size i.

        medians_sums = []

        # Optimized or direct computation depending on constraints.
        # Usually n <= 3000 for this kind of problem in GFG hard,
        # let's write an efficient way or direct simulation.
        # Actually, let's sort the array first for each size or use efficient sliding window.
        # Since median definition: "In case of even size, the median is the first mid (or smaller)."
        # Index of median in sorted subarray of size i is (i - 1) // 2 (0-indexed).

        # Let's compute median sums for each size 1 to n.
        # For a fixed size len_sub from 1 to n:
        # We can collect all medians.

        for length in range(1, n + 1):
            # To find medians of all subarrays of length 'length':
            # We can use a sorted list or multiset equivalent, or just generate and sort.
            # If n is up to 3000, n^2 log n might TLE if not careful, but let's optimize.
            # Wait, can we use Fenwick tree or similar?
            # Or since it's Python, let's check if n is small. Usually n <= 3000.
            current_medians = []
            # Using a sliding window with SortedList if available, or just standard approach:
            # Actually, let's just compute for each starting point.
            # To optimize, maintain a window of size `length`.
            from sortedcontainers import SortedList
            sl = SortedList(arr[:length])
            mid_idx = (length - 1) // 2
            current_medians.append(sl[mid_idx])

            for i in range(length, n):
                sl.remove(arr[i - length])
                sl.add(arr[i])
                current_medians.append(sl[mid_idx])

            medians_sums.append(sum(current_medians))

        # Now we have medians_sums of size n.
        # We need to choose exactly k values from medians_sums,
        # compute their bitwise AND, and then OR with x.
        # We want to MAXIMIZE ( (AND of k chosen elements) | x ).

        # Standard bit-mask DP / greedy for max OR with bitwise AND:
        # We can iterate from the highest bit (e.g., 30 down to 0).
        # Maintain a list of possible numbers. At each bit, we try to see if we can keep numbers that have this bit set.
        # But wait, we need to choose *exactly* k values.

        # Let's use backtracking / DP or bit-by-bit greedy.
        # Since we want to maximize the result bit by bit:
        candidates = medians_sums
        ans = x

        # We can use a bit-by-bit approach from MSB to LSB.
        # Let's consider bits from 29 down to 0.
        current_candidates = list(candidates)
        for bit in range(30, -1, -1):
            if not ((x >> bit) & 1):
                # Try to see if we can form an AND of k elements which has the `bit` set.
                # If we filter candidates that have `bit` set, do we have at least k of them?
                # And among those, does their intersection (or can we pick k elements whose AND has this bit set) work?
                # Wait, the condition is that the *AND* of the k chosen elements has this bit set.
                # This means *all* k chosen elements must have this bit set!
                next_candidates = [c for c in current_candidates if (c >> bit) & 1]
                if len(next_candidates) >= k:
                    ans |= (1 << bit)
                    current_candidates = next_candidates

        return ans

import sys
# Increase recursion depth just in case
sys.setrecursionlimit(2000)
from sortedcontainers import SortedList
