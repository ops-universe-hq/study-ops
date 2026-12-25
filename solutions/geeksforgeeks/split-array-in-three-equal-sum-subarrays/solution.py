class Solution:
    def findSplit(self, arr: list[int]) -> list[int]:
        total_sum = sum(arr)
        if total_sum % 3 != 0:
            return [-1, -1]

        target = total_sum // 3
        current_sum = 0
        i = -1
        j = -1

        for idx in range(len(arr)):
            current_sum += arr[idx]
            if current_sum == target and i == -1:
                i = idx
                current_sum = 0 # reset for the next part, but wait, the logic needs to check correctly.
            elif current_sum == target and i != -1:
                j = idx
                # We found both i and j
                # Check if we have at least one element in the third part
                if j < len(arr) - 1:
                    return [i, j]
                else:
                    return [-1, -1]

        return [-1, -1]
