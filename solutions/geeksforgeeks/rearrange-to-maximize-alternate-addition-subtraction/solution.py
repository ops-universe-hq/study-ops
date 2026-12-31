class Solution:
    def rearrange(self, arr):
        a = sorted(arr)
        return [a[-1-i//2] if i%2==0 else a[i//2] for i in range(len(a))]
