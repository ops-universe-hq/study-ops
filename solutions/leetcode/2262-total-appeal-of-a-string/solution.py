class Solution:
    def appealSum(self, s: str) -> int:
        ans = 0
        last = {}
        current_appeal = 0
        for i, char in enumerate(s):
            # For each character at index i, it contributes to the appeal
            # of all substrings ending at i.
            # The previous occurrences of `char` stop contributing
            # starting from `last[char] + 1` up to `i`.
            prev_idx = last.get(char, -1)
            current_appeal += (i - prev_idx)
            ans += current_appeal
            last[char] = i
        return ans
