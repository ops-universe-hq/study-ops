class Solution:
    def isFit(self, a, b):
        return all(x<=y for x,y in zip(sorted(a),sorted(b)))
