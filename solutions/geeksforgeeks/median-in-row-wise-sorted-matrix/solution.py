import bisect

class Solution:
    def median(self, mat: list[list[int]]) -> int:
        r = len(mat)
        c = len(mat[0])

        low = 1
        high = 2000000000

        desired = (r * c) // 2

        while low <= high:
            mid = low + (high - low) // 2

            place = 0
            for i in range(r):
                place += bisect.bisect_right(mat[i], mid)

            if place <= desired:
                low = mid + 1
            else:
                high = mid - 1

        return low
