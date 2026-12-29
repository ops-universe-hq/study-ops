class Solution:
    def minOperations(self, grid, x):
        values = sorted(v for row in grid for v in row)
        mid = values[len(values)//2]
        steps = 0
        for v in values:
            d,r = divmod(abs(v-mid),x)
            if r:
                return -1
            steps += d
        return steps
