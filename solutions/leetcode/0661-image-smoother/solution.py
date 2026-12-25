class Solution:
    def imageSmoother(self, img):
        def smooth(i, j):
            values = [x for row in img[max(i-1, 0):i+2] for x in row[max(j-1, 0):j+2]]
            return sum(values) // len(values)
        return [[smooth(i, j) for j in range(len(row))] for i, row in enumerate(img)]
