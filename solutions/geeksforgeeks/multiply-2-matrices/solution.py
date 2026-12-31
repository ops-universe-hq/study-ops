class Solution:
    def multiply(self, mat1, mat2):
        from operator import mul
        cols = list(zip(*mat2))
        return [[sum(map(mul,r,c)) for c in cols] for r in mat1]
