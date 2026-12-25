class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        def sub(w):
            it=iter(s)
            return all(any(c==x for x in it) for c in w)
        return min((w for w in dictionary if sub(w)),key=lambda w:(-len(w),w),default='')
