import bisect
from typing import List

class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)

    def add(self, i, delta):
        while i <= self.size:
            self.tree[i] += delta
            i += i & (-i)

    def query(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)
        return s

class Solution:
    def minInversionCount(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if k <= 1:
            return 0

        # Coordinate compression
        sorted_unique = sorted(list(set(nums)))
        def get_rank(val):
            return bisect.bisect_left(sorted_unique, val) + 1

        m = len(sorted_unique)
        ft = FenwickTree(m)

        current_inversions = 0

        # Initialize the first window
        for i in range(k):
            val = nums[i]
            rank = get_rank(val)
            # Count elements currently in FT that are strictly greater than rank
            current_inversions += ft.query(m) - ft.query(rank)
            ft.add(rank, 1)

        min_inv = current_inversions

        # Slide the window
        for i in range(k, n):
            # Remove nums[i - k]
            rem_val = nums[i - k]
            rem_rank = get_rank(rem_val)
            ft.add(rem_rank, -1)
            # Elements strictly smaller than rem_rank that are still in the window
            current_inversions -= ft.query(rem_rank - 1)

            # Add nums[i]
            add_val = nums[i]
            add_rank = get_rank(add_val)
            # Elements strictly greater than add_rank currently in the window
            current_inversions += ft.query(m) - ft.query(add_rank)
            ft.add(add_rank, 1)

            if current_inversions < min_inv:
                min_inv = current_inversions

        return min_inv
