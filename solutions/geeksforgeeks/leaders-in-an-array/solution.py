class Solution:
    def leaders(self, arr: list[int]) -> list[int]:
        n = len(arr)
        if n == 0:
            return []

        leaders_list = []
        max_from_right = arr[-1]
        leaders_list.append(max_from_right)

        for i in range(n - 2, -1, -1):
            if arr[i] >= max_from_right:
                max_from_right = arr[i]
                leaders_list.append(max_from_right)

        return leaders_list[::-1]
