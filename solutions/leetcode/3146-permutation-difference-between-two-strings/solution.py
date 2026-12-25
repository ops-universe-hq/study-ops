class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        s_indices = {char: i for i, char in enumerate(s)}
        t_indices = {char: i for i, char in enumerate(t)}

        total_diff = 0
        for char in s_indices:
            total_diff += abs(s_indices[char] - t_indices[char])

        return total_diff
