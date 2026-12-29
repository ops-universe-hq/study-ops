class Solution:
    def compute(self, n, x, a, b):
        return sum(p for f,p in zip(a,b) if f>=x)
