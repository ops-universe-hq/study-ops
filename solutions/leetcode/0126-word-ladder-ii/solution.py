class Solution:
    def findLadders(self, beginWord, endWord, wordList):
        words = set(wordList)
        if endWord not in words:
            return []
        from collections import defaultdict
        parents = defaultdict(list)
        level = {beginWord}
        while level and endWord not in level:
            words -= level
            nxt = set()
            for w in level:
                for i in range(len(w)):
                    for c in 'abcdefghijklmnopqrstuvwxyz':
                        v = w[:i]+c+w[i+1:]
                        if v in words:
                            parents[v].append(w)
                            nxt.add(v)
            level = nxt
        ans = []
        def visit(w,path):
            if w == beginWord:
                ans.append(path[::-1])
            for p in parents[w]:
                visit(p,path+[p])
        visit(endWord,[endWord])
        return ans
