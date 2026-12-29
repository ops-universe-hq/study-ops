class Solution:
    def isPossible(self, k, a, b):
        return all(x+y>=k for x,y in zip(sorted(a),sorted(b,reverse=True)))
