class Solution:
    def greaterLesser(self, arr: list[int]) -> list[int]:
        n = len(arr)
        if n == 0:
            return []

        import bisect

        left_counts = [0] * n
        sorted_left = []
        for i in range(n):
            val = arr[i]
            idx = bisect.bisect_right(sorted_left, val)
            count_greater = len(sorted_left) - idx
            left_counts[i] = count_greater
            bisect.insort(sorted_left, val)

        right_counts = [0] * n
        sorted_right = []
        for i in range(n - 1, -1, -1):
            val = arr[i]
            idx = bisect.bisect_left(sorted_right, val)
            count_smaller = idx
            right_counts[i] = count_smaller
            bisect.insort(sorted_right, val)

        result = [abs(left_counts[i] - right_counts[i]) for i in range(n)]
        return result
