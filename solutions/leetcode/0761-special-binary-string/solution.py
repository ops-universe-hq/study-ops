class Solution:
    def makeLargestSpecial(self, s):
        parts = []
        depth = start = 0
        for i, c in enumerate(s):
            depth += 1 if c == '1' else -1
            if not depth:
                middle = self.makeLargestSpecial(s[start+1:i])
                parts.append('1' + middle + '0')
                start = i+1
        return ''.join(sorted(parts, reverse=True))
