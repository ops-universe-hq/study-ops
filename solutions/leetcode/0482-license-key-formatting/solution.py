class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        chars = s.replace("-", "").upper()
        first = len(chars) % k or k
        return "-".join([chars[:first]] + [chars[i:i+k] for i in range(first, len(chars), k)])
