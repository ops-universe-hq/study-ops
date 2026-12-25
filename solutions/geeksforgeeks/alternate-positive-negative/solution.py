class Solution:
    def rearrange(self, arr):
        pos = [x for x in arr if x >= 0]
        neg = [x for x in arr if x < 0]

        i, j = 0, 0
        res = []

        while i < len(pos) and j < len(neg):
            res.append(pos[i])
            i += 1
            res.append(neg[j])
            j += 1

        while i < len(pos):
            res.append(pos[i])
            i += 1

        while j < len(neg):
            res.append(neg[j])
            j += 1

        for k in range(len(arr)):
            arr[k] = res[k]
