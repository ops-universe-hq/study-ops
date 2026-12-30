class Solution:
    def check(self, a, b):
        a,b = a.lstrip('0'),b.lstrip('0')
        if a==b:
            return 3
        return 1 if (len(a),a)<(len(b),b) else 2
