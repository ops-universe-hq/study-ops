class Solution:
    def countBSTs(self, arr):
        n = len(arr)
        catalan = [0] * (n + 1)
        catalan[0] = 1
        for size in range(1, n + 1):
            catalan[size] = sum(catalan[i] * catalan[size - 1 - i] for i in range(size))
        rank = {value: i for i, value in enumerate(sorted(arr))}
        return [catalan[rank[value]] * catalan[n - rank[value] - 1] for value in arr]
