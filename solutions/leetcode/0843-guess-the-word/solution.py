class Solution:
    def findSecretWord(self, words, master):
        from collections import Counter
        score = [[sum(x==y for x,y in zip(a,b)) for b in words] for a in words]
        left = set(range(len(words)))
        unused = left.copy()
        while left:
            def key(i):
                bins = Counter(score[i][j] for j in left)
                return max(bins.values()),i not in left,sum(v*v for v in bins.values()),i
            i = min(unused,key=key)
            k = master.guess(words[i])
            if k==6:
                return
            unused.remove(i)
            left = {j for j in left if score[i][j]==k}
