class Solution:
    def coordinatesSort(self, arr):
        arr.sort(key=lambda p: (p.x,p.y))
