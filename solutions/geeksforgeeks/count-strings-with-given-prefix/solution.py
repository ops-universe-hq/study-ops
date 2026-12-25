class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0

class Solution:
    def prefCount(self, s, q):
        root = TrieNode()
        for word in s:
            curr = root
            for char in word:
                if char not in curr.children:
                    curr.children[char] = TrieNode()
                curr = curr.children[char]
                curr.count += 1

        res = []
        for query in q:
            curr = root
            possible = True
            for char in query:
                if char in curr.children:
                    curr = curr.children[char]
                else:
                    possible = False
                    break
            if possible:
                res.append(curr.count)
            else:
                res.append(0)

        return res
