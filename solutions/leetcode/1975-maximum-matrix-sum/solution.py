class Solution:
    def maxMatrixSum(self, matrix):
        total = negatives = 0
        smallest = float('inf')
        for row in matrix:
            for x in row:
                negatives += x < 0
                total += abs(x)
                smallest = min(smallest,abs(x))
        return total - 2*smallest*(negatives%2)
