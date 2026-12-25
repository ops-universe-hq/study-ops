class Solution:
    def maxOccurringChar(self, s: str) -> str:
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1

        max_freq = max(freq.values())

        best_char = '{'  # '{' is ASCII 123, which is greater than 'z' (122)
        for char, count in freq.items():
            if count == max_freq:
                if char < best_char:
                    best_char = char

        return best_char
