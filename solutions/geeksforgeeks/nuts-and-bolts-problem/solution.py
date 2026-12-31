class Solution:
    def matchPairs(self, nuts, bolts):
        symbols = set(nuts)
        nuts[:] = [c for c in '!#$%&*?@^' if c in symbols]
        bolts[:] = nuts
