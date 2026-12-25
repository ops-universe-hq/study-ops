from collections import Counter
from typing import List

class Solution:
    def minCost(self, basket1: List[int], basket2: List[int]) -> int:
        count1 = Counter(basket1)
        count2 = Counter(basket2)

        total_count = count1 + count2
        min_element = min(total_count.keys())

        diff = Counter()
        for k, v in total_count.items():
            if v % 2 != 0:
                return -1
            c1 = count1[k]
            c2 = count2[k]
            if (c1 - c2) % 2 != 0:
                return -1

            diff[k] = (c1 - c2) // 2

        swap_list = []
        for k, v in diff.items():
            if v > 0:
                for _ in range(v):
                    swap_list.append(k)
            elif v < 0:
                for _ in range(-v):
                    swap_list.append(k)

        swap_list.sort()
        m = len(swap_list) // 2

        ans = 0
        for i in range(m):
            ans += min(swap_list[i], 2 * min_element)

        return ans
