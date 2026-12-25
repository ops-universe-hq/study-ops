class Solution:
    def threeEqualParts(self, arr: list[int]) -> list[int]:
        total_ones = arr.count(1)
        if total_ones % 3 != 0:
            return [-1, -1]

        if total_ones == 0:
            return [0, len(arr) - 1]

        k = total_ones // 3

        # Find the start index of the 1st, 2nd, and 3rd parts
        ones_indices = [i for i, x in enumerate(arr) if x == 1]

        i1 = ones_indices[0]
        i2 = ones_indices[k]
        i3 = ones_indices[2 * k]

        n = len(arr)
        # Length of the suffix (3rd part including its trailing zeros)
        length = n - i3

        # Check if the parts match
        if i1 + length <= i2 and i2 + length <= i3:
            for idx in range(length):
                if arr[i1 + idx] != arr[i2 + idx] or arr[i1 + idx] != arr[i3 + idx]:
                    return [-1, -1]
            return [i1 + length - 1, i2 + length]

        return [-1, -1]
