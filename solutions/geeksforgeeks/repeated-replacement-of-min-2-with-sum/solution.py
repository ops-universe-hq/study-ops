import heapq

class Solution:
    def minOperations(self, arr: list[int], k: int) -> int:
        heapq.heapify(arr)
        operations = 0

        while arr and arr[0] < k:
            if len(arr) < 2:
                return -1

            first = heapq.heappop(arr)
            second = heapq.heappop(arr)

            new_val = first + second
            heapq.heappush(arr, new_val)
            operations += 1

        return operations
