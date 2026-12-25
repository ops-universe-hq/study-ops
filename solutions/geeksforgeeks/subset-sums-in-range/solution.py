from bisect import bisect_left, bisect_right

class Solution:
    def countSubsets(self, arr, l, r):
        n = len(arr)
        mid = n // 2
        left_arr = arr[:mid]
        right_arr = arr[mid:]

        def get_sums(a):
            sums = [0]
            for x in a:
                new_sums = [s + x for s in sums]
                sums.extend(new_sums)
            return sums

        left_sums = get_sums(left_arr)
        right_sums = get_sums(right_arr)

        right_sums.sort()

        count = 0
        for s in left_sums:
            low = l - s
            high = r - s
            idx1 = bisect_left(right_sums, low)
            idx2 = bisect_right(right_sums, high)
            count += (idx2 - idx1)

        return count
