class Solution:
    def matchingStrings(self, d, pat):
        def form(s):
            ids = {}
            return [ids.setdefault(c,len(ids)) for c in s]
        key = form(pat)
        return [s for s in d if form(s)==key]
