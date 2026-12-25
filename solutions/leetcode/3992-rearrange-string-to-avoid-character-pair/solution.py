class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        from collections import Counter

        count = Counter(s)
        result = []

        # Place all occurrences of y first
        for _ in range(count[y]):
            result.append(y)

        # Place remaining characters (excluding y) in any order
        for char, freq in count.items():
            if char != y:
                result.extend([char] * freq)

        return "".join(result)
