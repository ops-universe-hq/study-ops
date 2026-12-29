class Solution:
    def sortIt(self, arr):
        arr.sort(key=lambda v: -v if v%2 else v)
        return arr
