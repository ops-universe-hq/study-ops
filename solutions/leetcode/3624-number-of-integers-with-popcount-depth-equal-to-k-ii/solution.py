from typing import List

class Solution:
    def popcountDepth(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        # Precompute the popcount depth for all numbers up to 10^15.
        # Wait, nums[i] <= 10^15 < 2^50.
        # The popcount of any number <= 10^15 is <= 50.
        # The popcount of any number <= 50 is <= 6.
        # Popcount depth of 1 is 0.
        # For x > 1, depth(x) = depth(popcount(x)) + 1.

        depth = [0] * 65
        depth[1] = 0
        for i in range(2, 65):
            depth[i] = depth[i.bit_count()] + 1

        def get_depth(x: int) -> int:
            if x == 1:
                return 0
            return depth[x.bit_count()] + 1

        n = len(nums)
        # We need to maintain counts of depths for range queries.
        # Since k is between 0 and 5, max depth is at most 5 (actually max depth for 10^15 is small: 10^15 -> popcount <= 50 -> max 6).
        # Constraints say 0 <= k <= 5.
        # Let's precompute depths for all initial nums.

        current_depths = [get_depth(x) for x in nums]

        # Fenwick trees (Binary Indexed Trees) for each depth from 0 to 5.
        # Since max k is 5, we can use 6 BITs.
        MAX_K = 6
        bit = [[0] * (n + 1) for _ in range(MAX_K)]

        def add(k_val: int, idx: int, delta: int):
            idx += 1
            while idx <= n:
                bit[k_val][idx] += delta
                idx += idx & (-idx)

        def query_bit(k_val: int, idx: int) -> int:
            s = 0
            while idx > 0:
                s += bit[k_val][idx]
                idx -= idx & (-idx)
            return s

        # Initialize BITs
        for i, d in enumerate(current_depths):
            if 0 <= d < MAX_K:
                add(d, i, 1)

        ans = []
        for q in queries:
            if q[0] == 1:
                _, l, r, k = q
                if k >= MAX_K:
                    ans.append(0)
                else:
                    res = query_bit(k, r + 1) - query_bit(k, l)
                    ans.append(res)
            else:
                _, idx, val = q
                old_d = current_depths[idx]
                new_d = get_depth(val)
                if old_d < MAX_K:
                    add(old_d, idx, -1)
                current_depths[idx] = new_d
                if new_d < MAX_K:
                    add(new_d, idx, 1)

        return ans
