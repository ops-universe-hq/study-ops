class Solution:
    def findAllConcatenatedWordsInADict(self, words):
        known = set()
        ans = []
        for w in sorted(words,key=len):
            dp = {0}
            for j in range(1,len(w)+1):
                if any(w[i:j] in known for i in dp):
                    dp.add(j)
            if w and len(w) in dp:
                ans.append(w)
            known.add(w)
        return ans
