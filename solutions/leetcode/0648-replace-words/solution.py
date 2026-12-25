class Solution:
    def replaceWords(self,dictionary,sentence):
        roots=set(dictionary)
        def short(w):
            for i in range(1,len(w)):
                if w[:i] in roots: return w[:i]
            return w
        return ' '.join(map(short,sentence.split()))
