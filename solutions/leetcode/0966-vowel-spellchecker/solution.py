class Solution:
    def spellchecker(self,wordlist,queries):
        def key(w):
            return ''.join('*' if c in 'aeiou' else c for c in w.lower())
        exact=set(wordlist)
        lower={}
        vowels={}
        for w in wordlist:
            lower.setdefault(w.lower(),w)
            vowels.setdefault(key(w),w)
        def fix(w):
            if w in exact: return w
            return lower.get(w.lower(),vowels.get(key(w),''))
        return list(map(fix,queries))
