class Solution:
    def isValid(self, s: str) -> bool:
        parts = s.split('.')
        if len(parts) != 4:
            return False

        for part in parts:
            if not part:
                return False
            if not part.isdigit():
                return False
            if len(part) > 1 and part[0] == '0':
                return False
            if not (0 <= int(part) <= 255):
                return False

        return True
