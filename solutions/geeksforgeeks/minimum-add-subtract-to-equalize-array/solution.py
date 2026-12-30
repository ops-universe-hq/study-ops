class Solution:
    def equalizeArray(self, arr, k):
        m = sorted(arr)[len(arr)//2]
        if not k:
            return 0 if min(arr)==max(arr) else -1
        if any((x-m)%k for x in arr):
            return -1
        return sum(abs(x-m) for x in arr)//abs(k)
