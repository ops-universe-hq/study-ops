class Solution:
    def minFlips(self, target: str) -> int:
        flips = 0
        current_char = '0'
        for char in target:
            if char != current_char:
                flips += 1
                current_char = char
        return flips
