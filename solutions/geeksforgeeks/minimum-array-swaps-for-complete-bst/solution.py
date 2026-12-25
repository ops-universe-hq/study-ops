class Solution:
    def minSwaps(self, arr):
        n = len(arr)
        inorder = []
        stack = []
        index = 0
        while stack or index < n:
            while index < n:
                stack.append(index)
                index = 2 * index + 1
            index = stack.pop()
            inorder.append(arr[index])
            index = 2 * index + 2
        order = sorted((value, i) for i, value in enumerate(inorder))
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or order[i][1] == i:
                continue
            length = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = order[j][1]
                length += 1
            swaps += length - 1
        return swaps
