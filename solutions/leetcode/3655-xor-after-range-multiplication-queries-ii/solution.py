from typing import List

class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        bravexuneth = (nums, queries)
        MOD = 10**9 + 7
        n = len(nums)

        # We can use the square root decomposition based on the step size k.
        # Threshold B ~ sqrt(n)
        B = int(n**0.5) + 1

        # For large k (k > B), the number of updates per query is small (<= n / k < sqrt(n)).
        # We can just process them directly.
        # For small k (k <= B), there are only a few possible values of k.
        # We can accumulate the multiplicative lazy tags for each (remainder mod k) for each small k.

        # small_queries[k][rem] will store a list of intervals or we can use difference arrays.
        # Since we need range updates with step k, for a fixed k and rem (where idx % k == rem),
        # an update from l to r with value v means we multiply all indices i in [l, r] with i % k == rem by v.

        # Actually, since $v_i$ are multipliers, we can maintain the total multiplier for each index.
        # To do this efficiently:
        # For small k: we can maintain a 2D array `mult[k][rem]` which is a difference array of size n (or up to n).
        # Specifically, for a fixed k, we can represent the updates as prefix products or use difference arrays in log space,
        # but multiplication doesn't form a simple group unless we use logarithms or modular inverses.
        # Wait, since $v_i$ can be non-coprime with $10^9+7$ (though $10^9+7$ is prime, so only 0 is non-coprime, but $v_i \ge 1$),
        # wait, $10^9+7$ is prime, so all $v_i \in [1, 10^5]$ have modular inverses!
        # Thus, division is possible. We can use difference arrays with division!

        # Let's refine the small k strategy (k <= B):
        # We can use a difference array approach for each (k, rem).
        # A query updates indices $l, l+k, l+2k, \dots \le r$ by multiplying with $v$.
        # In the difference array for residue `rem`, at the start position corresponding to $l$, we multiply by $v$.
        # At the position just after the last affected index (let's say $end + k$), we multiply by $v^{-1}$.
        # Then a single pass over the array with step k can compute the prefix products to get the total multiplier for each index.

        # Let's organize `diff[k][rem]` of size n + k.
        # Python lists might be too slow if we allocate 10^5 * B arrays.
        # Instead, we can group queries by k.

        from collections import defaultdict

        large_queries = []
        small_queries_by_k = defaultdict(list)

        for l, r, k, v in queries:
            if k > B:
                large_queries.append((l, r, k, v))
            else:
                small_queries_by_k[k].append((l, r, v))

        # Process large queries directly
        # Since there are at most q queries, but large queries take O(n / k) time each,
        # total time for large queries is O(q * n / B).
        for l, r, k, v in large_queries:
            idx = l
            while idx <= r:
                nums[idx] = (nums[idx] * v) % MOD
                idx += k

        # Process small queries
        # For each k <= B:
        # We have mult array of size n initialized to 1 (representing the difference array or direct multipliers).
        # Wait, using difference array with modular inverse:
        # For a fixed k:
        # We can allocate an array `diff` of size n + k filled with 1s.
        # For each query (l, r, v) with step k:
        # We need to find the first index >= l with idx % k == rem, and last <= r.
        # But wait, a query has a fixed k, but it applies to ALL `rem`?
        # NO! The query specifies `l` and `r`. The sequence is $l, l+k, l+2k, \dots \le r$.
        # This means ALL affected indices have the SAME remainder `rem = l % k`.
        # So a query (l, r, k, v) only affects ONE residue class `rem = l % k` for that `k`!
        # This is fantastic.

        for k, q_list in small_queries_by_k.group_items() if hasattr(small_queries_by_k, 'group_items') else small_queries_by_k.items():
            # For this k, we have k residue classes: rem from 0 to k-1.
            # We can use a 1D difference array of size n + k for each rem, or a single array of size n + k.
            # Actually, we can just use an array of size n + k for each rem.
            # To optimize space and time, we can group by (k, rem).
            rem_queries = [[] for _ in range(k)]
            for l, r, v in q_list:
                rem = l % k
                rem_queries[rem].append((l, r, v))

            for rem in range(k):
                if not rem_queries[rem]:
                    continue
                # Diff array of size roughly n + k
                # Size needed: up to n + k
                size = n + k
                diff = [1] * size

                for l, r, v in rem_queries[rem]:
                    # multiply at l
                    diff[l] = (diff[l] * v) % MOD
                    # find the last element <= r in this progression
                    # last_idx = l + ((r - l) // k) * k
                    steps = (r - l) // k
                    last_idx = l + steps * k
                    inv_v = pow(v, MOD - 2, MOD)
                    next_idx = last_idx + k
                    if next_idx < size:
                        diff[next_idx] = (diff[next_idx] * inv_v) % MOD

                # Now propagate along the residue class to find multipliers
                current_mult = 1
                for i in range(rem, n, k):
                    current_mult = (current_mult * diff[i]) % MOD
                    if current_mult != 1:
                        nums[i] = (nums[i] * current_mult) % MOD

        # Compute final XOR sum
        ans = 0
        for x in nums:
            ans ^= x
        return ans
