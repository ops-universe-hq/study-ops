class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        max_val = ""
        for i in range(len(number)):
            if number[i] == digit:
                candidate = number[:i] + number[i+1:]
                if max_val == "" or candidate > max_val:
                    max_val = candidate
        return max_val
