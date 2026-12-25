import heapq
from typing import List
from collections import defaultdict

class Solution:
    def mostFrequentIDs(self, nums: List[int], freq: List[int]) -> List[int]:
        counts = defaultdict(int)
        heap = []
        ans = []

        for num, f in zip(nums, freq):
            counts[num] += f
            current_count = counts[num]
            heapq.heappush(heap, (-current_count, num))

            while heap:
                neg_count, num_val = heap[0]
                if counts[num_val] == -neg_count:
                    ans.append(-neg_count)
                    break
                else:
                    heapq.heappop(heap)
            else:
                ans.append(0)

        return ans
