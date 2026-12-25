class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        digits = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            a = ord(num1[i]) - ord("0")
            for j in range(n - 1, -1, -1):
                b = ord(num2[j]) - ord("0")
                total = digits[i + j + 1] + a * b
                digits[i + j + 1] = total % 10
                digits[i + j] += total // 10

        result = "".join(map(str, digits)).lstrip("0")
        return result or "0"
