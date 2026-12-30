class Solution:
    def arrangeString(self, s):
        total = sum(int(c) for c in s if c.isdigit())
        return ''.join(sorted(filter(str.isalpha,s)))+(str(total) if total else '')
