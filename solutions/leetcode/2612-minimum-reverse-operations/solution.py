import bisect
from collections import deque
from typing import List

class Solution:
    def minReverseOperations(self, n: int, p: int, banned: List[int], k: int) -> List[int]:
        ans = [-1] * n
        ans[p] = 0

        banned_set = set(banned)
        banned_set.add(p)

        unvisited = [set(), set()]
        for i in range(n):
            if i not in banned_set:
                unvisited[i % 2].add(i)

        # We need to maintain sorted lists for efficient range queries and removals
        # Using two sorted lists, one for even indices and one for odd indices.
        sorted_unvisited = [sorted(list(unvisited[0])), sorted(list(unvisited[1]))]

        def remove_val(val):
            parity = val % 2
            lst = sorted_unvisited[parity]
            idx = bisect.bisect_left(lst, val)
            if idx < len(lst) and lst[idx] == val:
                lst.pop(idx)

        def get_in_range(L, R, parity):
            lst = sorted_unvisited[parity]
            left_idx = bisect.bisect_left(lst, L)
            right_idx = bisect.bisect_right(lst, R)
            return lst[left_idx:right_idx]

        queue = deque([p])

        while queue:
            curr = queue.popleft()

            # When we reverse a subarray of size k starting at index `i` and ending at `i + k - 1`,
            # an element at `curr` moves to `i + (i + k - 1) - curr = 2*i + k - 1 - curr`.
            # Also, `curr` must satisfy:
            # max(0, curr - k + 1) <= i <= min(curr, n - k)

            min_i = max(0, curr - k + 1)
            max_i = min(curr, n - k)

            min_target = 2 * min_i + k - 1 - curr
            max_target = 2 * max_i + k - 1 - curr

            L = min(min_target, max_target)
            R = max(min_target, max_target)

            parity = (k - 1) % 2 ^ (curr % 2)

            to_remove = get_in_range(L, R, parity)
            for nxt in to_remove:
                ans[nxt] = ans[curr] + 1
                queue.append(nxt)
                remove_val(nxt)

        return ans
