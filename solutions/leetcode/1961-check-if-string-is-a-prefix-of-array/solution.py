class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = ""
        for word in words:
            curr += word
            if curr == s:
                return True
            if len(curr) > len(s):
                return False
        return False
