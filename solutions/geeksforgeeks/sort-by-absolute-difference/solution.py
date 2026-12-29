class Solution:
    def rearrange(self, arr, x):
        arr.sort(key=lambda v:abs(v-x))
        return arr
