class SubrectangleQueries:
    def __init__(self, rectangle):
        self.rows = rectangle

    def updateSubrectangle(self, row1, col1, row2, col2, newValue):
        values = [newValue] * (col2 - col1 + 1)
        for r in range(row1, row2 + 1):
            self.rows[r][col1:col2 + 1] = values

    def getValue(self, row, col):
        return self.rows[row][col]
