class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        from collections import defaultdict, deque
        patterns = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                patterns[word[:i]+'*'+word[i+1:]].append(word)
        q = deque([(beginWord,1)])
        seen = {beginWord}
        while q:
            word, d = q.popleft()
            if word == endWord:
                return d
            for i in range(len(word)):
                for v in patterns.pop(word[:i]+'*'+word[i+1:], ()):
                    if v not in seen:
                        seen.add(v)
                        q.append((v,d+1))
        return 0
