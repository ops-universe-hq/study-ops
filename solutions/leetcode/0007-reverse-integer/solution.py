class Solution:
    def reverse(self, x):
        digits = str(x).lstrip('-')[::-1].lstrip('0') or '0'
        limit = '2147483648' if x < 0 else '2147483647'
        if len(digits) == 10 and digits > limit:
            return 0
        return int(('-' if x < 0 else '') + digits)
