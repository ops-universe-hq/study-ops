class Solution:
    def searchMatrix(self, mat, x):
        if not mat or not mat[0]:
            return False

        n = len(mat)
        m = len(mat[0])

        low = 0
        high = n * m - 1

        while low <= high:
            mid = (low + high) // 2
            mid_value = mat[mid // m][mid % m]

            if mid_value == x:
                return True
            elif mid_value < x:
                low = mid + 1
            else:
                high = mid - 1

        return False
