class Solution:
    def wordBreak(self, s, dictionary):
        trie = {}
        for word in dictionary:
            node = trie
            for ch in word:
                node = node.setdefault(ch, {})
            node[None] = True

        reachable = [False] * (len(s) + 1)
        reachable[0] = True
        for start in range(len(s)):
            if not reachable[start]:
                continue
            node = trie
            for end in range(start, len(s)):
                node = node.get(s[end])
                if node is None:
                    break
                if None in node:
                    reachable[end + 1] = True
        return reachable[-1]
