class Solution:
    def sortArray(self, a, b):
        return [c for _,c in sorted(zip(a,b))]
