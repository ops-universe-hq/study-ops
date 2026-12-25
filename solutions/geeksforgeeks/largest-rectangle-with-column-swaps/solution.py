class Solution:
    def maxArea(self, mat: list[list[int]]) -> int:
        if not mat or not mat[0]:
            return 0

        R = len(mat)
        C = len(mat[0])

        # Count consecutive ones ending at each cell (histogram heights)
        hist = [[0] * C for _ in range(R)]
        for j in range(C):
            count = 0
            for i in range(R):
                if mat[i][j] == 1:
                    count += 1
                else:
                    count = 0
                hist[i][j] = count

        max_area = 0

        for i in range(R):
            # Get the row heights and sort them in descending order
            row = sorted(hist[i], reverse=True)

            # Calculate maximum rectangle area for this row's histogram
            for j in range(C):
                if row[j] == 0:
                    break
                area = row[j] * (j + 1)
                if area > max_area:
                    max_area = area

        return max_area
